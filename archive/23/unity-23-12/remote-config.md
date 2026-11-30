---
title: "Unity 23.12 > Remote Config"
id: 15318025956508
url: https://support.countly.com/hc/en-us/articles/15318025956508-Unity-23-12
section: "SDK Archive"
edited_at: 2024-08-08T12:31:07Z
page: ../unity-23-12.md
---

## Remote Config

Available in the Enterprise Edition, Remote Config allows you to modify how your app functions or looks by requesting key-value pairs from your Countly server. The returned values may be modified based on the user profile. For more details, please see the [Remote Config documentation](https://resources.count.ly/docs/remote-config).

### Manual Remote Config

To download Remote Config, call `Countly.Instance.RemoteConfigs.Update()`. After the successful download, the SDK stores the updated config locally.

```
await Countly.Instance.RemoteConfigs.Update();
```

### Accessing Remote Config Values

To access the stored config, call `Countly.Instance.RemoteConfigs.Configs`. It will return `null` if there isn't any config stored.

```
Dictionary<string, object> config = Countly.Instance.RemoteConfigs.Configs;
```

The `Dictionary<string, object>` returns a value of the type `object` against a key. The developer then needs to cast it to the appropriate type.

### Consent

This feature requires`RemoteConfig` consent. If consent is required and not given, no remote config information will be downloaded and stored.

If consent was given and then is removed, locally stored remote config information will be cleared.
