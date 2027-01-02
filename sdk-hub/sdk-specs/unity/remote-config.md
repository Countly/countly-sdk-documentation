---
title: "Unity > Remote Config"
id: 360037813851
url: https://support.countly.com/hc/en-us/articles/360037813851-Unity
section: "SDK Specs"
edited_at: 2026-12-28T10:31:56Z
page: ../unity.md
---

## Remote Config

Available in the Enterprise Edition, Remote Config allows you to modify how your app functions or looks by requesting key-value pairs from your Countly server. The returned values may be modified based on the user profile. For more details, please see the [Remote Config documentation](https://resources.count.ly/docs/remote-config).

### Downloading Values

There are two ways to download the values: the SDK can do it by itself, or you call it when you need them.

#### Automatic Remote Config Triggers

With automatic triggers, the SDK downloads all values at the end of the initialization, when the remote config consent is given, and after a change of the device ID, the app key or the server URL:

```csharp
config.EnableRemoteConfigAutomaticTriggers();
```

After a device ID change, the stored values are deleted, as they belong to the earlier user. With value caching, they stay until new ones are downloaded. `IsCurrentUsersData` of such a value is false:

```csharp
config.EnableRemoteConfigValueCaching();
```

#### Manual Calls

You can download all values, only some of them, or all except some:

```csharp
// all values, they replace the stored ones
Countly.Instance.RemoteConfigs.DownloadAllKeys((result, error, fullValueUpdate, downloadedValues) => {
  if (result == RequestResult.Success) {
    // the new values can be read now
  }
});

// only these keys, the other stored values stay
Countly.Instance.RemoteConfigs.DownloadSpecificKeys(new[] { "level_speed", "welcome" }, null);

// all keys except these
Countly.Instance.RemoteConfigs.DownloadOmittingKeys(new[] { "welcome" }, null);
```

The callback is optional. It runs on the main thread and gets:

- **result** - `Success`, `NetworkIssue` when the server could not be reached, or `Error`.
- **error** - (string) what went wrong, or null.
- **fullValueUpdate** - (bool) whether all values were downloaded.
- **downloadedValues** - (Dictionary\<string, RCData>) the downloaded values.

`await Countly.Instance.RemoteConfigs.Update()` still works, and does the same as `DownloadAllKeys`.

### Accessing Values

The SDK keeps the downloaded values on the device, also for the next start:

```csharp
// one value
RCData speed = Countly.Instance.RemoteConfigs.GetValue("level_speed");
if (speed.Value != null) {
  long levelSpeed = (long)speed.Value;
}

// all values
Dictionary<string, RCData> all = Countly.Instance.RemoteConfigs.GetValues();
```

`Value` is a `string`, `long`, `double` or `bool`, or a `JObject` or `JArray` for a value with parts. It is null when there is no value for the key.

### Clearing Stored Values

To delete all stored values, call:

```csharp
Countly.Instance.RemoteConfigs.ClearAll();
```

### Global Download Callbacks

You can register callbacks that are called for every download, also for the automatic ones. During configuration:

```csharp
config.RemoteConfigRegisterGlobalCallback((result, error, fullValueUpdate, downloadedValues) => {
  // called after every download
});
```

Or after initialization:

```csharp
RCDownloadCallback callback = (result, error, fullValueUpdate, downloadedValues) => { };

Countly.Instance.RemoteConfigs.RegisterDownloadCallback(callback);
Countly.Instance.RemoteConfigs.RemoveDownloadCallback(callback);
```

### A/B Testing

A download of remote config values does not make a user part of an A/B test. You decide when the user takes part.

#### Enrollment on Download

If everyone who downloads the values also sees what you test, the SDK can enroll the user with every download:

```csharp
config.EnrollABOnRCDownload();
```

#### Enrollment on Access

The user can take part when your app reads a value:

```csharp
RCData color = Countly.Instance.RemoteConfigs.GetValueAndEnroll("button_color");

Dictionary<string, RCData> all = Countly.Instance.RemoteConfigs.GetAllValuesAndEnroll();
```

Every call sends a request to the server, so call it when you use the value, and not in every frame.

#### Enrollment on Action

You can also enroll the user without reading a value:

```csharp
Countly.Instance.RemoteConfigs.EnrollIntoABTestsForKeys(new[] { "button_color" });
```

#### Exiting A/B Tests

To take the user out of the A/B tests again, call:

```csharp
// the A/B tests of these keys
Countly.Instance.RemoteConfigs.ExitABTestsForKeys(new[] { "button_color" });

// all A/B tests
Countly.Instance.RemoteConfigs.ExitABTestsForKeys(null);
```

### Consent

This feature requires`RemoteConfig` consent. If consent is required and not given, no remote config information will be downloaded and stored.

If consent was given and then is removed, the stored values stay, and no new ones are downloaded.
