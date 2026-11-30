---
title: "C++ (26.1) > Remote Config"
id: 29703740642716
url: https://support.countly.com/hc/en-us/articles/29703740642716-C-26-1
section: "SDK Archive"
edited_at: 2026-08-19T13:41:45Z
page: ../cpp-26-1.md
---

## Remote Config

Available in the Enterprise Edition, Remote Config allows you to modify how your app functions or looks by requesting key-value pairs from your Countly server. The returned values may be modified based on the user profile. For more details, please see the [Remote Config documentation](https://resources.count.ly/docs/remote-config).

### Enabling Remote Config

Before using Remote Config, you need to enable it. Call `enableRemoteConfig()` before starting the SDK:

```cpp
cly::Countly::getInstance().enableRemoteConfig();
cly::Countly::getInstance().start("YOUR_APP_KEY", "https://try.count.ly", 443, true);
```

### Manual Remote Config

To download Remote Config, call `updateRemoteConfig()`.

```cpp
cly::Countly::getInstance().updateRemoteConfig();
```

If you only want to update specific keys, you can use:

```cpp
std::string keys[] = {"key1", "key2"};
cly::Countly::getInstance().updateRemoteConfigFor(keys, 2);
```

Or if you want to update all keys except specific ones:

```cpp
std::string excludeKeys[] = {"key1", "key2"};
cly::Countly::getInstance().updateRemoteConfigExcept(excludeKeys, 2);
```

### Accessing Remote Config Values

To access the stored config, call `cly::Countly::getInstance().getRemoteConfigValue(const std::string& key)`. It will return `null` if there isn't any config stored.

```cpp
cly::Countly::getInstance().getRemoteConfigValue("Key");
```

It returns a value of the type `json`.
