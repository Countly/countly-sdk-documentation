---
title: "iOS, watchOS, tvOS & macOS (20.11.3) > Integration"
id: 4410229126809
url: https://support.countly.com/hc/en-us/articles/4410229126809-iOS-watchOS-tvOS-macOS-20-11-3
section: "SDK Archive"
edited_at: 2026-06-12T20:54:05Z
page: ../ios-watchos-tvos-macos-20-11-3.md
---

## Integration

To integrate the Countly iOS SDK into your application, please follow these steps:

**1.** Download the [Countly iOS SDK](https://www.github.com/countly/countly-sdk-ios) (or clone it in your project as a Git submodule, or use [CocoaPods](../ios-watchos-tvos-macos-20-11-3.md#cocoapods) or [Swift Package Manager (SPM)](../ios-watchos-tvos-macos-20-11-3.md#swift-package-manager-spm) or [Carthage](../ios-watchos-tvos-macos-20-11-3.md#carthage)).

**2.** Add all files in `countly-ios-sdk` to your project on Xcode.

You can delete `README.md` and `CHANGELOG.md` from your project or remove them from `Target` > `Build Phases` > `Compile Sources` to avoid compiler warnings.

**3.** In your application delegate, import `Countly.h`, add the following lines at the beginning inside`application:didFinishLaunchingWithOptions:`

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

**4.** Set your app key and host on the `CountlyConfig` object. Make sure to use the **App Key** (under top right cog > Management > Applications), not the API Key or App ID.

If you are using Countly Enterprise trial servers, the `host` should be `https://try.count.ly`, `https://us-try.count.ly` or `https://asia-try.count.ly`. Stated simply, it should be the domain from which you are accessing your trial dashboard.

**5.** You can run your project and see the first session data immediately displayed on your Countly Server dashboard.
