---
title: "iOS, watchOS, tvOS & macOS (26.1) > Other Features and Notes > tvOS Integration"
id: 31218713837468
url: https://support.countly.com/hc/en-us/articles/31218713837468-iOS-watchOS-tvOS-macOS-26-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:23Z
page: ../../ios-watchos-tvos-macos-26-1.md
---

### tvOS Integration

tvOS is set up exactly like iOS. Analytics, custom events, user profiles, crash reporting, automatic and manual view tracking, remote config, A/B testing, application performance monitoring and user location are all available. Push notifications, feedback widgets, the star rating dialog and the content zone are not available on tvOS.

**1.** Add the SDK to your tvOS app target using any of the options in [Adding the SDK to the project](../../ios-watchos-tvos-macos-26-1.md#adding-the-sdk-to-the-project).

**2.** Start the SDK at the beginning of `application:didFinishLaunchingWithOptions:`.

**Objective-C**

```objectivec
#import "Countly.h"

- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary *)launchOptions
{
  CountlyConfig* config = CountlyConfig.new;
  config.appKey = @"YOUR_APP_KEY";
  config.host = @"https://YOUR_COUNTLY_SERVER";
  config.features = @[CLYCrashReporting];
  config.enableAutomaticViewTracking = YES;
  [Countly.sharedInstance startWithConfig:config];

  return YES;
}
```

**Swift**

```swift
func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey: Any]?) -> Bool
{
  let config: CountlyConfig = CountlyConfig()
  config.appKey = "YOUR_APP_KEY"
  config.host = "https://YOUR_COUNTLY_SERVER"
  config.features = [CLYCrashReporting]
  config.enableAutomaticViewTracking = true
  Countly.sharedInstance().start(with: config)

  return true
}
```

**3.** Nothing else is required. The SDK observes the tvOS application lifecycle notifications, so sessions and views are ended when your app goes to the background and restarted when it returns to the foreground.

> [!NOTE]
> tvOS has no Application Support directory, so the SDK stores its request queue in `NSCachesDirectory`. tvOS can purge cached files when the device is low on storage, which may discard requests that have not been sent yet. Keep `eventSendThreshold` and `updateSessionPeriod` low if losing queued data matters for your use case.
