---
title: "iOS, watchOS, tvOS & macOS (26.1) > Other Features and Notes > macOS Integration"
id: 31218713837468
url: https://support.countly.com/hc/en-us/articles/31218713837468-iOS-watchOS-tvOS-macOS-26-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:23Z
page: ../../ios-watchos-tvos-macos-26-1.md
---

### macOS Integration

Analytics, custom events, user profiles, crash reporting, push notifications, manual view recording, remote config, A/B testing, application performance monitoring and user location are available on macOS. Automatic view tracking, feedback widgets, the star rating dialog and the content zone are not available on macOS.

**1.** Add the SDK to your macOS app target using any of the options in [Adding the SDK to the project](../../ios-watchos-tvos-macos-26-1.md#adding-the-sdk-to-the-project).

**2.** Start the SDK in `applicationDidFinishLaunching:`. If you use the `CLYPushNotifications` feature, also set `launchNotification` there so app launches from a notification click are attributed correctly. See [macOS launchNotification](../../ios-watchos-tvos-macos-26-1.md#macos-launchnotification).

**Objective-C**

```objectivec
#import "Countly.h"

- (void)applicationDidFinishLaunching:(NSNotification *)notification
{
  CountlyConfig* config = CountlyConfig.new;
  config.appKey = @"YOUR_APP_KEY";
  config.host = @"https://YOUR_COUNTLY_SERVER";
  config.features = @[CLYCrashReporting, CLYPushNotifications];
  config.launchNotification = notification;
  [Countly.sharedInstance startWithConfig:config];
}
```

**Swift**

```swift
func applicationDidFinishLaunching(_ notification: Notification)
{
  let config: CountlyConfig = CountlyConfig()
  config.appKey = "YOUR_APP_KEY"
  config.host = "https://YOUR_COUNTLY_SERVER"
  config.features = [CLYCrashReporting, CLYPushNotifications]
  config.launchNotification = notification
  Countly.sharedInstance().start(with: config)
}
```

**3.** If you use the `CLYCrashReporting` feature, set `NSPrincipalClass` in your app's `Info.plist` to `CLYExceptionHandlingApplication`. macOS routes main thread and UI event exceptions through `NSApplication` rather than the uncaught exception handler, so without this the SDK cannot record them.

**4.** Nothing else is required for sessions. macOS has no background state, so the SDK does not end the session when your app stops being the frontmost app. The session begins when the app starts, is kept alive by update session requests, and everything queued is flushed when the app terminates.

> [!NOTE]
> If your app can be launched while it is not active, for example as a login item, hidden, or opened by another app, the session begins the first time the app becomes active rather than at `startWithConfig:`. If you need the session to start immediately regardless of activation state, use `manualSessionHandling` and call `beginSession` yourself.
