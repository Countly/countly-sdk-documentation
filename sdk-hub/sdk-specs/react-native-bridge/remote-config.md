---
title: "React Native (Bridge) > Remote Config"
id: 360037813231
url: https://support.countly.com/hc/en-us/articles/360037813231-React-Native-Bridge
section: "SDK Specs"
edited_at: 2026-11-30T13:15:36Z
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

These calls are async. Normal runtime issues are logged by the SDK and do not throw back into your app code.

```javascript
await Countly.remoteConfig.update();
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
