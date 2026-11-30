---
title: "iOS, watchOS, tvOS & macOS (20.11.3) > watchOS Integration"
id: 4410229126809
url: https://support.countly.com/hc/en-us/articles/4410229126809-iOS-watchOS-tvOS-macOS-20-11-3
section: "SDK Archive"
edited_at: 2026-06-12T20:54:05Z
page: ../ios-watchos-tvos-macos-20-11-3.md
---

## watchOS Integration

Just like iPhones and iPads, collecting and analyzing usage statistics and analytics data from an Apple Watch is the key for offering a better experience. Fortunately, the Countly iOS SDK has watchOS support. Here you can find out how to use the Countly iOS SDK in your watchOS apps:

**1.** First, open a new or your existing Xcode project and add a new target by clicking the + icon at the bottom of the Projects and Targets List. (You can skip to the step 4 if your project already has a Watch App, or you can visit [https://apple.co/1PnD1uT](https://apple.co/1PnD1uT) for more information)

**2.** Select the target template WatchKit App under the watchOS > Application section. Do not choose the WatchKit App for watchOS 1. In order to keep things simple, do not include the Notification scene, Glance scene, or Complication.

**3.** If Xcode asks whether you would like to activate the WatchKit App scheme, click Activate.

**4.** Now it is time to add the Countly iOS SDK to your project. After cloning the Countly iOS SDK anywhere you would like, Drag&Drop the `countly-sdk-ios` folder into your Xcode project, and in the following dialog, please ensure the iPhone app target and **WatchKit Extension** target (not WatchKit App) have been selected as well as the **Copy items if needed** checkbox.

![](https://count.ly/images/guide/SvLcZmJTQPKXYWtkXdLn_hcHj93L.png)

**5.** Import `Countly.h` into `ExtensionDelegate.m`

**Objective-C**

```objectivec
#import "Countly.h"
```

**Swift**

```swift
// No need to import files for Swift projects
```

**6.** Add the Countly starting code into the `applicationDidFinishLaunching` method of`ExtensionDelegate.m`

**Objective-C**

```objectivec
CountlyConfig* config = CountlyConfig.new;
config.appKey = @"YOUR_APP_KEY";
config.host = @"https://YOUR_COUNTLY_SERVER";
config.enableAppleWatch = YES;
[Countly.sharedInstance startWithConfig:config];
```

**Swift**

```swift
let config: CountlyConfig = CountlyConfig()
config.appKey = "YOUR_APP_KEY"
config.host = "https://YOUR_COUNTLY_SERVER"
config.enableAppleWatch = true
Countly.sharedInstance().start(with: config)
```

**NOTE:** `config.enableAppleWatch` flag should not be set on independent watchOS apps.

**7.** Add suspend code into the `applicationWillResignActive` method of `ExtensionDelegate.m`

**Objective-C**

```objectivec
[Countly.sharedInstance suspend];
```

**Swift**

```swift
Countly.sharedInstance().suspend()
```

**8.** Add resume code into the `applicationDidBecomeActive` method of `ExtensionDelegate.m`

**Objective-C**

```objectivec
[Countly.sharedInstance resume];
```

**Swift**

```swift
Countly.sharedInstance().resume()
```

**9.** After adding these three lines of code into the related extension delegate methods, try building the project. Everything should be OK now. If you run the watchOS app, you can see the session on your Countly dashboard.

Now you are ready to track your watchOS app with Countly.

By the way, the session concept on watchOS is slightly different than the one on the iOS, as watchOS apps are intended for brief user interaction. So, there are two values you might need to adjust depending on your watch apps’ use cases.

- The first value is `updateSessionPeriod`. Its default value is **20** seconds for watchOS and **60** seconds for iOS. This value determines how often session updating requests will be sent to the server while the app is in use.
- The second value is `eventSendThreshold`, which is **3** for watchOS and **10** for iOS by default. The Countly iOS SDK waits for the number of recorded unique events to reach this threshold to deliver them to the server until the next session updating kicks in. Considering the fact that Apple Watch is designed to be used for short sessions, these values generally seem appropriate. However, you can change them depending on your watchOS app’s scenario.

**Objective-C**

```objectivec
config.updateSessionPeriod = 15;
config.eventSendThreshold = 1;
```

**Swift**

```swift
config.updateSessionPeriod = 15
config.eventSendThreshold = 1
```

**Do not forget** to set the `enableAppleWatch` flag on the `CountlyConfig`object on your watch app's iOS counterpart:

**Objective-C**

```objectivec
config.enableAppleWatch = YES;
```

**Swift**

```swift
config.enableAppleWatch = true
```

With this setting, your watchOS app iOS counterpart will also report the paired Apple Watch's information to the server.
