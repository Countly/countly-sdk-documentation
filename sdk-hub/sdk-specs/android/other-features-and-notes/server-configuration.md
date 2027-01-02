---
title: "Android > Other Features and Notes > Server Configuration"
id: 360037754031
url: https://support.countly.com/hc/en-us/articles/360037754031-Android
section: "SDK Specs"
edited_at: 2026-12-28T10:31:45Z
page: ../../android.md
---

### Server Configuration

Server Configuration is enabled by default. Changes that you make on **Utilities > SDK Manager > SDK Behavior Settings****Manage > General > SDKs > Behavior settings** on your server affect the SDK directly.

In all cases, the configuration may not be applied during the app’s first run. If this is a security sensitive case for the situations, you can provide the server config to the SDK during initialization.

```java
config.setSDKBehaviorSettings("json server config");
```

If you want to disable automatic config updates from the server, you can prevent the SDK from making server configuration fetch requests. This is useful if you're trying to reduce network traffic or control request counts.

```java
config.disableSDKBehaviorSettingsUpdates();
```

Content triggers and request compression also depend on the SDK behavior settings answer, so they do not work while the updates are disabled.

When a setting is removed in SDK Manager, the SDK goes back to the value that you set with its `CountlyConfig` call, or to its default. A value given with `setSDKBehaviorSettings` is not used for this.

#### Log Gathering

The Countly Server can ask the SDK to send its own log lines, for example while you investigate an issue on a device. When it asks, the SDK uploads its log lines, even when logging is disabled in the config. While consent is required, each line waits for the consent of the feature it belongs to, or for both the "events" and the "users" consents when it belongs to no single feature.

> [!NOTE]
> Gathered lines can contain whole requests and server replies, including the device ID and recorded data. Until the SDK knows whether the server asks for them, it holds its log lines in memory. Consider this in your privacy disclosures.

#### Connection Test

The Countly Server can also ask the SDK to run a connection test. The SDK then checks that it can reach every endpoint it uses and reports the results to the server. The report needs no consent and, like every request, carries the device ID.

Both features are started only by the SDK behavior settings, so neither runs when you disable the server configuration updates.
