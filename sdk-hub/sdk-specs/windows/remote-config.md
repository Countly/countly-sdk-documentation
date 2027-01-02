---
title: "Windows > Remote Config"
id: 360037754691
url: https://support.countly.com/hc/en-us/articles/360037754691-Windows
section: "SDK Specs"
edited_at: 2026-12-28T09:27:00Z
page: ../windows.md
---

## Remote Config

Remote Config allows you to modify how your app functions or looks by requesting key-value pairs from your Countly server. The returned values may be modified based on the user profile. For more details please see the [Remote Config documentation](https://support.countly.com/hc/en-us/articles/9895605514009).

The feature is accessible through the `Countly.Instance.RemoteConfig()` interface. It uses `RemoteConfig` consent: if consent is required and not given, the returned interface performs no actions.

### Downloading Values

To download the remote config values from the server, use `DownloadKeys`. You can download all keys, only specific keys, or everything except the given keys:

```csharp
//download all keys for the current user
await Countly.Instance.RemoteConfig().DownloadKeys();

//download only the given keys
await Countly.Instance.RemoteConfig().DownloadKeys(new List<string> { "button_color", "banner_text" });

//download all keys except the given ones
await Countly.Instance.RemoteConfig().DownloadKeys(null, new List<string> { "secret_experiment" });
```

You can also let the SDK download the values automatically by enabling the automatic triggers during init. When enabled, a download is started after initialization finishes, after `RemoteConfig` consent is given, and after the device ID is changed to a different user:

```csharp
//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "COUNTLY_SERVER_URL";
cc.appKey = "COUNTLY_APP_KEY";
cc.appVersion = "1.2.3";

//enable automatic remote config download triggers
cc.EnableRemoteConfigAutomaticTriggers();

//initialize the SDK with your preferences
Countly.Instance.Init(cc);
```

### Accessing Values

Downloaded values are held in memory. A download of all keys replaces the stored values, while a download with keys to include or omit replaces only the values the server returns, and the other stored values stay. Every entry is returned as an `RCData` object, which contains the value itself and a flag showing whether the value was calculated for the current user:

```csharp
//access a single value
RCData data = Countly.Instance.RemoteConfig().GetValue("button_color");
if (data != null && data.Value != null) {
    string buttonColor = data.Value.ToString();
}

//access all values
IDictionary<string, RCData> allValues = Countly.Instance.RemoteConfig().GetValues();
```

### A/B Testing

By default, downloading remote config values automatically opts the user into the A/B tests of the downloaded keys. If you want to control enrollment yourself, disable the automatic opt-in during init:

```csharp
//disable automatic A/B test enrollment during downloads
cc.DisableAutoEnrollInABTesting();
```

You can then manage enrollment manually at any time:

```csharp
//enroll the user into the A/B tests of the given keys
await Countly.Instance.RemoteConfig().EnrollIntoABTestsForKeys(new List<string> { "button_color" });

//exit the A/B tests of the given keys
await Countly.Instance.RemoteConfig().ExitABTestsForKeys(new List<string> { "button_color" });

//exit all A/B tests
await Countly.Instance.RemoteConfig().ExitABTestsForKeys();
```
