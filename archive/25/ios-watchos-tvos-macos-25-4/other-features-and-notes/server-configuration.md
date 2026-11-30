---
title: "iOS, watchOS, tvOS & macOS (25.4) > Other Features and Notes > Server Configuration"
id: 25602113670044
url: https://support.countly.com/hc/en-us/articles/25602113670044-iOS-watchOS-tvOS-macOS-25-4
section: "SDK Archive"
edited_at: 2026-11-03T19:15:27Z
page: ../../ios-watchos-tvos-macos-25-4.md
---

### Server Configuration

Server Configuration is enabled by default. Changes made on SDK Manager SDK Configuration on your server will affect SDK behavior directly.

In all cases, the configuration may not be applied during the app’s first run. If this is a security sensitive case for the situations, you can provide the server config to the SDK during initialization.

**Objective-C**

```objectivec
config.sdkBehaviorSettings = @"json server config";
```

**Swift**

```swift
config.sdkBehaviorSettings = "json server config";
```

If you want to disable automatic config updates from the server, you can prevent the SDK from making server configuration fetch requests. This is useful if you're trying to reduce network traffic or control request counts.

**Objective-C**

```objectivec
config.disableSDKBehaviorSettingsUpdates = YES;
```

**Swift**

```swift
config.disableSDKBehaviorSettingsUpdates = true
```
