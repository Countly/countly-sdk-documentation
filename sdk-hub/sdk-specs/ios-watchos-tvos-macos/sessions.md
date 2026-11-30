---
title: "iOS, watchOS, tvOS & macOS > Sessions"
id: 360037753511
url: https://support.countly.com/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS
section: "SDK Specs"
edited_at: 2026-11-30T13:15:28Z
page: ../ios-watchos-tvos-macos.md
---

## Sessions

### Automatic Session Tracking

By default, the Countly iOS SDK tracks sessions automatically and sends the `begin_session`request upon initialization, the `end_session` request when the app goes to the background, and the `begin_session` request again when the app comes back to the foreground. In addition, the Countly iOS SDK automatically sends a periodical (60 sec by default) update session request while the app is in the foreground.

How this maps onto each platform:

- **iOS, tvOS and visionOS**: fully automatic. The SDK observes the application background, foreground, activation and termination notifications.
- **macOS**: macOS has no background state, so the SDK does not end the session when your app loses focus. The session begins when the app starts and is active, is kept alive by update session requests, and is flushed when the app terminates. If your app is launched while not active (as a login item, hidden, or opened by another app), the session begins the first time the app becomes active.
- **watchOS**: the SDK observes no lifecycle notifications. Your extension delegate must call `suspend` and `resume`, as described in [watchOS Integration](../ios-watchos-tvos-macos.md#watchos-integration).

### Manual Sessions

You can set the `manualSessionHandling` flag on the `CountlyConfig` object before starting Countly to handle sessions manually.

**Objective-C**

```objectivec
config.manualSessionHandling = YES;
```

**Swift**

```swift
config.manualSessionHandling = true
```

If the `manualSessionHandling` flag is set, the Countly iOS SDK does not send the previously mentioned requests automatically, meaning you will need to manually call the `beginSession`, `updateSession` and `endSession` methods after you start Countly, depending on your own definition of a session.

> [!NOTE]
> SDK behavior settings can turn automatic session tracking on or off, which overrides `manualSessionHandling`. While automatic session tracking is on, the manual session methods are ignored.

**Objective-C**

```objectivec
[Countly.sharedInstance beginSession];
[Countly.sharedInstance updateSession];
[Countly.sharedInstance endSession];
```

**Swift**

```swift
Countly.sharedInstance().beginSession()
Countly.sharedInstance().updateSession()
Countly.sharedInstance().endSession()
```

### Update Session Period

You can specify the `updateSessionPeriod` on the `CountlyConfig` object before starting Countly. It is used for session updating and periodically sending queued events to the server. If the `updateSessionPeriod` is not explicitly set, the default setting will be at **60 seconds** for iOS, tvOS & macOS, and **20 seconds** for watchOS.

**Objective-C**

```objectivec
config.updateSessionPeriod = 300;
```

**Swift**

```swift
config.updateSessionPeriod = 300
```
