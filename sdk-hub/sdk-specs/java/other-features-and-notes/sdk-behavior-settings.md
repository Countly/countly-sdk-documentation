---
title: "Java > Other Features and Notes > SDK Behavior Settings"
id: 360037813891
url: https://support.countly.com/hc/en-us/articles/360037813891-Java
section: "SDK Specs"
edited_at: 2026-11-30T13:35:26Z
page: ../../java.md
---

### SDK Behavior Settings

From version 26.12.0, SDK behavior settings are enabled by default. The SDK fetches them from the server at initialization and every 4 hours by default, so changes made in SDK Manager on your server affect the SDK behavior directly. They are not used in backend mode.

The settings can control:

- switches for tracking, networking, sessions, views, custom events, crash reporting, automatic crash reporting, location, and console logging,
- the event queue size, the request queue size, the session update interval, and the settings refresh interval,
- the consent requirement, applied on the next initialization,
- the SDK internal limits for key length, value size, segmentation value count, stack trace lines per thread, stack trace line length, and breadcrumb count,
- listing filters (blacklist and whitelist) for events, segmentation keys, event specific segmentation keys, and user properties, plus a user property cache limit,
- entering the content zone at initialization, refreshing it, and its fetch interval, plus Journey Trigger Events and Journey Trigger Views,
- the backoff mechanism,
- dropping requests older than a given age.

The settings may not be applied during the first run of your application, before the first answer of the server arrives. If this matters for your case, you can provide the settings during initialization, in the same JSON format that the server sends:

```java
config.setSdkBehaviorSettings("SDK_BEHAVIOR_SETTINGS_JSON");
```

The provided settings are used only while the SDK has no stored settings, and the first answer of the server replaces them. A consent requirement given this way can be lifted by that answer, so use `setRequiresConsent(true)` for a requirement that must hold.

If you want to disable the settings updates from the server, you can prevent the SDK from making these requests. Provided or previously stored settings still apply at initialization:

```java
config.disableSdkBehaviorSettingsUpdates();
```

Content triggers, request compression, log gathering, and the connection test also depend on the SDK behavior settings answer, so they do not work while the updates are disabled.

When a setting is removed in SDK Manager, the SDK goes back to the value that you set with its `Config` call, or to its default. A value given with `setSdkBehaviorSettings` is not used for this.

#### Log Gathering

The Countly Server can ask the SDK to send its own log lines, for example while you investigate an issue on a device. When it asks, the SDK uploads its log lines, even when logging is disabled in the config. While consent is required, each line waits for the consent of the feature it belongs to, or for both the `Config.Feature.Events` and the `Config.Feature.UserProfiles` consents when it belongs to no single feature.

> [!NOTE]
> Gathered lines can contain whole requests and server replies, including the device ID and recorded data. Until the SDK knows whether the server asks for them, it holds its log lines in memory. Consider this in your privacy disclosures.

#### Connection Test

The Countly Server can also ask the SDK to run a connection test. The SDK then checks that it can reach every endpoint it uses and reports the results to the server. The report needs no consent and, like every request, carries the device ID. The test does not run while the SDK behavior settings turn networking off.

Both features are started only by the SDK behavior settings, so neither runs when you disable the settings updates, or in backend mode.
