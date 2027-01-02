---
title: "Unity (24.8) > Remote Config"
id: 32872509785116
url: https://support.countly.com/hc/en-us/articles/32872509785116-Unity-24-8
section: "SDK Archive"
edited_at: 2026-12-27T20:14:43Z
page: ../unity-24-8.md
---

## Remote Config

Available in the Enterprise Edition, Remote Config allows you to modify how your app functions or looks by requesting key-value pairs from your Countly server. The returned values may be modified based on the user profile. For more details, please see the [Remote Config documentation](https://resources.count.ly/docs/remote-config).

### Manual Remote Config

To download Remote Config, call `Countly.Instance.RemoteConfigs.Update()`. After the successful download, the SDK stores the updated config locally.

```csharp
await Countly.Instance.RemoteConfigs.Update();
```

> [!NOTE]
> The Unity SDK uses the legacy remote config request (`fetch_remote_config`). As a result, calling `Update()` also **automatically enrolls the user into any eligible A/B test experiments** for the downloaded keys. The Unity SDK currently provides no way to download remote config without enrolling, and no dedicated A/B testing API (explicit variant enrollment/exit).

### Accessing Remote Config Values

To access the stored config, call `Countly.Instance.RemoteConfigs.Configs`. It will return `null` if there isn't any config stored.

```csharp
Dictionary<string, object> config = Countly.Instance.RemoteConfigs.Configs;
```

The `Dictionary<string, object>` returns a value of the type `object` against a key. The developer then needs to cast it to the appropriate type.

### Consent

This feature requires`RemoteConfig` consent. If consent is required and not given, no remote config information will be downloaded and stored.

If consent was given and then is removed, locally stored remote config information will be cleared.
