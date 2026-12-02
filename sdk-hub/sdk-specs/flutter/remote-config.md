---
title: "Flutter > Remote Config"
id: 360037944212
url: https://support.countly.com/hc/en-us/articles/360037944212-Flutter
section: "SDK Specs"
edited_at: 2026-12-02T01:37:51Z
page: ../flutter.md
---

## Remote Config

Remote config allows you to modify how your app functions or looks by requesting key-value pairs from your Countly server. The returned values may be modified based on the user properties. For more details, please see the [Remote Config documentation](https://support.countly.com/hc/en-us/articles/9895605514009).

Once downloaded, Remote config values will be saved persistently and available on your device between app restarts unless they are erased.

The two ways of acquiring remote config data are enabling automatic download triggers or manual requests.

If a full download of remote config values is performed, the previous list of values is replaced with the new one. If a partial download is performed, only the retrieved keys are updated, and values that are not part of that download stay as they were. A previously valid key may return no value after a full download.

### Downloading Values

#### Automatic Remote Config Triggers

> [!NOTE]
> **Platform Info**
> The caching is not supported in the Web platform.

Automatic remote config triggers have been turned off by default; therefore, no remote config values will be requested without developer intervention.

The automatic download triggers that would trigger a full value download are:

- when the SDK has finished initializing
- after the device ID is changed without merging
- when user gets out of temp ID mode
- when `CountlyConsent.remoteConfig` consent is given after it had been removed before (if consents are enabled)

To enable the automatic triggers, you have to call `enableRemoteConfigAutomaticTriggers` on the configuration object you will provide during init.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY)
  ..enableRemoteConfigAutomaticTriggers(); // necessary to enable the feature
```

Another thing you can do is to enable value caching with the `enableRemoteConfigValueCaching` flag. If all values were not updated, you would have metadata indicating if a value belongs to the old or current user.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY)
  ..enableRemoteConfigValueCaching();
```

#### Manually Calls

There are three ways to trigger remote config value download manually:

- Manually downloading all keys
- Manually downloading specific keys
- Manually downloading, omitting (everything except) keys.

Each of these calls also has an optional parameter that you can provide a RCDownloadCallback to, which would be triggered when the download attempt has finished.

`dowloadAllKeys` is the same as the automatically triggered update - it replaces all stored values with the ones from the server (all locally stored values are deleted and replaced with new ones).

Or you might only want to update specific key values. To do so, you will need to call `downloadSpecificKeys` to downloads new values for the wanted keys. Those are provided with a String array.

Or you might want to update all the values except a few defined keys. To do so, call `downloadOmittingKeys` would update all values except the provided keys. The keys are provided with a String array.

**All Keys**

```java
Countly.instance.remoteConfig.downloadAllKeys((rResult, error, fullValueUpdate, downloadedValues) {
  if (rResult == RequestResult.success) {
    // do sth
  } else {
    // do sth
  }
});
```

**Certain Keys**

```java
Countly.instance.remoteConfig.downloadSpecificKeys(List<String> keysToInclude, (rResult, error, fullValueUpdate, downloadedValues) {
  if (rResult == RequestResult.success) {
    // do sth
  } else {
    // do sth
  }
});
```

**Omit Keys**

```java
Countly.instance.remoteConfig.downloadOmittingKeys(List<String> keysToExclude, (rResult, error, fullValueUpdate, downloadedValues) {
  if (rResult == RequestResult.success) {
    // do sth
  } else {
    // do sth
  }
});
```

When making requests with an "inclusion" or "exclusion" array, if those arrays are empty or null, they will function the same as a `dowloadAllKeys` request and will update all the values. This means it will also erase all keys not returned by the server.

### Accessing Values

To get a stored value, call `getValue` with the specified key. This returns an Future\<RCData> object that contains the value of the key and the metadata about that value's owner. If value in RCData was `null` then no value was found or the value was `null`.

```java
RCData data1 = await Countly.instance.remoteConfig.getValue("key_1");
RCData data2 = await Countly.instance.remoteConfig.getValue("key_2");
RCData data3 = await Countly.instance.remoteConfig.getValue("key_3");
RCData data4 = await Countly.instance.remoteConfig.getValue("key_4");

int intValue = data1.value as int;
double doubleValue = data2.value as double;
List<dynamic> listValue = data3.value as List<dynamic>;
Map<dynamic, dynamic> mapValue = data4.value as Map<dynamic, dynamic>;
```

If you want to get all values together you can use `getAllValues` which returns a Future\<Map\<String, RCData>>. The SDK does not know the returned value type, so, it will return the `Object`. The developer then needs to cast it to the appropriate type. A JSON array is returned as a `List`, a JSON object as a `Map`, and other values as simple values, such as `int`.

```java
Map<String, RCData> allValues = await Countly.instance.remoteConfig.getAllValues();

int intValue = allValues["key_1"]?.value as int;
double doubleValue = allValues["key_2"]?.value as double;
List<dynamic> listValue = allValues["key_3"]?.value as List<dynamic>;
Map<dynamic, dynamic> mapValue = allValues["key_4"]?.value as Map<dynamic, dynamic>;
```

RCData object has two keys: value (Object) and isCurrentUsersData (Boolean). Value holds the data sent from the server for the key that the RCData object belongs to. The isCurrentUsersData is only false when there was a device ID change, but somehow (or intentionally) a remote config value was not updated.

```java
class RCData {
  Object? value;
  bool isCurrentUsersData;
}
```

### Clearing Stored Values

> [!NOTE]
> **Platform Info**
> This feature is not supported in the Web platform.

At some point, you might like to erase all the values downloaded from the server. You will need to call one function to do so.

```java
Countly.instance.remoteConfig.clearAll();
```

### Global Download Callbacks

Also, you may provide a global callback function to be informed when the remote config download request is finished with `remoteConfigRegisterGlobalCallback` during the SDK initialization:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY)
  ..remoteConfigRegisterGlobalCallback((rResult, error, fullValueUpdate, downloadedValues) {
    if (error != null) {
      // do sth
    }
  })
```

RCDownloadCallback is called when the remote config download request is finished, and it would have the following parameters:

- `rResult`: RequestResult enum (either `error`, `success` or `networkIssue`)
- `error`: String (error message. "null" if there is no error)
- `fullValueUpdate`: boolean ("true" - all values updated, "false" - a subset of values updated)
- `downloadedValues`: Map\<String, RCData> (the whole downloaded remote config values)

```java
RCDownloadCallback {
  void callback(RequestResult rResult, String error, boolean fullValueUpdate, Map<String, RCData> downloadedValues)
}
```

`downloadedValues` would be the downloaded remote config data where the keys are remote config keys, and their value is stored in RCData class with metadata showing to which user data belongs. The data owner will always be the current user.

You can also register (or remove) callbacks to do different things after the SDK initialization. You can register these callbacks multiple times:

```java
// register a callback
Countly.instance.remoteConfig.registerDownloadCallback((rResult, error, fullValueUpdate, downloadedValues) {
  // do sth
});

// remove a callback
Countly.instance.remoteConfig.removeDownloadCallback((rResult, error, fullValueUpdate, downloadedValues) {
  // do sth
});
```

### A/B Testing

You can enroll your users into into A/B tests for certain keys or remove them from some or all existing A/B tests available.

#### Enrollment on Download

You can enroll into the A/B tests automatically whenever you download RC values from the server. To do so you have to set the following flag at the config object during initialization:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY)
..enrollABOnRCDownload();
```

#### Enrollment on Access

You can also enroll to A/B tests while getting RC values from storage. You can use `getValueAndEnroll` while getting a single value and `getAllValuesAndEnroll` while getting all values to enroll to the keys that exist. If no value was stored for those keys these functions would not enroll the user. Both of these functions works the same way with their non-enrolling variants, namely; `getValue` and `getAllValues`.

#### Enrollment on Action

To enroll a user into the A/B tests for the given keys you use the following method:

```java
Countly.instance.remoteConfig.enrollIntoABTestsForKeys(List<String> keys);
```

Here the keys array is the mandatory parameter for this method to work.

#### Exiting A/B Tests

> [!NOTE]
> **Platform Info**
> This feature is not supported in the Web platform.

If you want to remove users from A/B tests of certain keys you can use the following function:

```java
Countly.instance.remoteConfig.exitABTestsForKeys(List<String> keys);
```

Here if no keys are provided it would remove the user from all A/B tests instead.
