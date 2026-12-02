---
title: "iOS, watchOS, tvOS & macOS > SDK Integration"
id: 360037753511
url: https://support.countly.com/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS
section: "SDK Specs"
edited_at: 2026-12-02T01:37:49Z
page: ../ios-watchos-tvos-macos.md
---

## SDK Integration

### Minimal Setup

In your application delegate, import `Countly.h`, and add the following lines at the beginning inside`application:didFinishLaunchingWithOptions:`

**Objective-C**

```objectivec
#import "Countly.h"

- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary *)launchOptions
{
  CountlyConfig* config = CountlyConfig.new;
  config.appKey = @"YOUR_APP_KEY";
  config.host = @"https://YOUR_COUNTLY_SERVER";
  [Countly.sharedInstance startWithConfig:config];

  // your code

  return YES;
}
```

**Swift**

```swift
func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplicationLaunchOptionsKey: Any]?) -> Bool
{
  let config: CountlyConfig = CountlyConfig()
  config.appKey = "YOUR_APP_KEY"
  config.host = "https://YOUR_COUNTLY_SERVER"
  Countly.sharedInstance().start(with: config)
  
  // your code

  return true
}
```

**Note:** Make sure you start Countly iOS SDK on the main thread.

Set your app key and host on the `CountlyConfig` object. Please check [here](https://support.countly.com/hc/en-us/articles/900000908046#h_01HABSX9KX44C9SF48WRPQNCP3) for more information about acquiring application key (APP_KEY) and server URL.

You can run your project and see the first session data immediately displayed on your Countly Server dashboard.

> [!NOTE]
> If you are in doubt about the correctness of your Countly SDK integration, you can learn about the verification methods from [here](https://support.countly.com/hc/en-us/articles/21273428876700).

### Additional Features

If you would like to use additional features, such as **PushNotifications** and **CrashReporting**, you can specify them in the `features` array on the `CountlyConfig` object before you start:

**Objective-C**

```objectivec
- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary *)launchOptions
{
  CountlyConfig* config = CountlyConfig.new;
  config.appKey = @"YOUR_APP_KEY";
  config.host = @"https://YOUR_COUNTLY_SERVER";

  //You can specify additional features you want here
  config.features = @[CLYPushNotifications, CLYCrashReporting];

  [Countly.sharedInstance startWithConfig:config];

  // your code

  return YES;
}
```

**Swift**

```swift
func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplicationLaunchOptionsKey: Any]?) -> Bool
{
  let config: CountlyConfig = CountlyConfig()
  config.appKey = "YOUR_APP_KEY"
  config.host = "https://YOUR_COUNTLY_SERVER"

  //You can specify additional features you want here
  config.features = [CLYPushNotifications, CLYCrashReporting]

  Countly.sharedInstance().start(with: config)

  // your code

  return true
}
```

Available additional features per platform:

```bash
iOS
  CLYPushNotifications
  CLYCrashReporting

visionOS
  CLYPushNotifications
  CLYCrashReporting

watchOS
  CLYCrashReporting

tvOS
  CLYCrashReporting

macOS
  CLYPushNotifications
  CLYCrashReporting
```

> [!NOTE]
> Automatic view tracking is not part of `features`. Turn it on with `config.enableAutomaticViewTracking`, see [Automatic Views](../ios-watchos-tvos-macos.md#automatic-views). It is available on iOS and tvOS.

### SDK Data Storage

The Countly iOS SDK uses `NSUserDefaults` and a simple data file named `Countly.dat` under `NSApplicationSupportDirectory` (`NSCachesDirectory` for tvOS). On macOS the file is placed in a subdirectory named after your app's bundle identifier.

> [!NOTE]
> **Countly Code Generator**
>
> [The Countly Code Generator](https://countly.github.io/countly-code-generator/) can be used to generate Countly iOS SDK code snippets effortlesly. You can provide values for your events, user profiles, or just start with basic integration. It will generate the necessary code for you.
