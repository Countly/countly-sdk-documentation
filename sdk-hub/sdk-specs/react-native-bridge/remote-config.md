---
title: "React Native (Bridge) > Remote Config"
id: 360037813231
url: https://support.countly.com/hc/en-us/articles/360037813231-React-Native-Bridge
section: "SDK Specs"
edited_at: 2026-12-02T05:24:20Z
page: ../react-native-bridge.md
---

## Remote Config

Remote config allows you to modify how your app functions or looks by requesting key-value pairs from your Countly server. The returned values may be modified based on the user profile. For more details, please see the [Remote Config documentation](https://support.countly.com/hc/en-us/articles/9895605514009-Remote-Config).

In the React Native bridge, Remote Config is exposed through the async `Countly.remoteConfig` interface.

### Manual Remote Config Download

There are three ways for manually requesting a remote config update:

- Manually updating everything
- Manually updating specific keys
- Manually updating everything except specific keys.

These calls are async. Normal runtime issues are logged by the SDK and do not throw back into your app code. Each call resolves with a result: `success` is `true` when new values were downloaded, and `error` tells why no values were downloaded (`null` on success).

```javascript
const result = await Countly.remoteConfig.update();
if (!result.success) {
  console.log("Remote config update failed: " + result.error);
}
await Countly.remoteConfig.updateForKeysOnly(["aa", "bb"]);
await Countly.remoteConfig.updateExceptKeys(["aa", "bb"]);
```

### Getting Remote Config Values

To request a stored value, call `Countly.remoteConfig.getValue` with the specified key.

```javascript
const data = await Countly.remoteConfig.getValue("KeyName");
```

If the key does not exist or the value cannot be resolved, this call returns `null`.

### Clearing Stored Remote Config Values

At some point, you might like to erase all the values downloaded from the server. Use:

```javascript
await Countly.remoteConfig.clearValues();
```

### Automatic Downloads and Caching

By default, the SDK downloads remote config values only when you call the update methods. To let the SDK download all values by itself, enable the automatic triggers during initialization. The SDK then downloads all values when it has finished initializing, after the device ID changes without merge, when the SDK leaves temporary device ID mode, and when the `remote-config` consent is given after it had been removed.

```javascript
countlyConfig.enableRemoteConfigAutomaticTriggers();
```

When the device ID changes without merge, the SDK clears the downloaded values. To keep them readable until the next download replaces them, enable value caching:

```javascript
countlyConfig.enableRemoteConfigValueCaching();
```

### Global Download Callbacks

To learn when a download ends, also an automatic one, register a callback during initialization. You can register several callbacks:

```javascript
countlyConfig.remoteConfigRegisterGlobalCallback((requestResult, error, fullValueUpdate, downloadedValues) => {
  if (requestResult === "SUCCESS") {
    // downloadedValues is an object like { key: { value, isCurrentUsersData } }
  }
});
```

The callback gets these parameters:

- `requestResult`: `"SUCCESS"`, `"NETWORK_ISSUE"` when the server could not be reached, or `"ERROR"` for every other failure.
- `error`: the error message, or `null`.
- `fullValueUpdate`: `true` when all values were downloaded, `false` for a download of some keys.
- `downloadedValues`: the values this download returned. Each one has the `value` and `isCurrentUsersData`, which is `false` for a value that was downloaded for an earlier device ID.

### A/B Testing

From version 26.8.0, a remote config download does not enroll the user in A/B tests. To enroll the user in the A/B tests of the downloaded keys with every download, as earlier versions did, use this config option:

```javascript
countlyConfig.enrollABOnRCDownload();
```
