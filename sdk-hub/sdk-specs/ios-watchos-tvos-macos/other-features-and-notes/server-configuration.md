---
title: "iOS, watchOS, tvOS & macOS > Other Features and Notes > Server Configuration"
id: 360037753511
url: https://support.countly.com/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS
section: "SDK Specs"
edited_at: 2026-11-30T13:15:28Z
page: ../../ios-watchos-tvos-macos.md
---

### Server Configuration

SDK behavior settings are enabled by default. Changes made in SDK Manager on your server affect the SDK directly, the next time it fetches the settings: at start, and when the app becomes active after the settings refresh interval (4 hours by default). They also apply to the running session, for example a running automatic session ends when automatic session tracking is turned off.

Next to the tracking switches, limits and filters, the settings can control:

- automatic session tracking, which overrides `manualSessionHandling`,
- automatic view tracking, which overrides `enableAutomaticViewTracking`,
- automatic crash reporting, which can be turned on also for an app that does not list `CLYCrashReporting` in `features` (crash consent still applies),
- the Journey Trigger Events and Views, which make the SDK ask for content right away. With Countly 27.0.1 or later, content triggers take their place (see Content Triggers),
- the consent requirement. The settings can require consent, but they never lift a requirement set with `requiresConsent`.

In all cases, the settings may not be applied during the app's first run. If this is a security sensitive case, you can provide the settings to the SDK during initialization.

**Objective-C**

```objectivec
config.sdkBehaviorSettings = @"json server config";
```

**Swift**

```swift
config.sdkBehaviorSettings = "json server config";
```

The provided settings apply only while no settings from the server are stored, so on the first run. The first answer from the server replaces them as a whole, so a setting the server does not send goes back to its value in the configuration given at start. A consent requirement that has to hold in any case belongs in `requiresConsent`.

If you want to disable automatic config updates from the server, you can prevent the SDK from making server configuration fetch requests. This is useful if you're trying to reduce network traffic or control request counts.

**Objective-C**

```objectivec
config.disableSDKBehaviorSettingsUpdates = YES;
```

**Swift**

```swift
config.disableSDKBehaviorSettingsUpdates = true
```

Content triggers and request compression also depend on the SDK behavior settings answer, so they do not work while the updates are disabled.
