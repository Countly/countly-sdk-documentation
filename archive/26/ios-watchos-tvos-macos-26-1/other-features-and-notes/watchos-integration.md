---
title: "iOS, watchOS, tvOS & macOS (26.1) > Other Features and Notes > watchOS Integration"
id: 31218713837468
url: https://support.countly.com/hc/en-us/articles/31218713837468-iOS-watchOS-tvOS-macOS-26-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:23Z
page: ../../ios-watchos-tvos-macos-26-1.md
---

### watchOS Integration

Just like iPhones and iPads, collecting and analyzing usage statistics and analytics data from an Apple Watch is the key for offering a better experience. Fortunately, the Countly iOS SDK has watchOS support. Here you can find out how to use the Countly iOS SDK in your watchOS apps:

**1.** Open a new or existing Xcode project and add a **Watch App** target. Since Xcode 14 a watch app is a single target, so there is no separate WatchKit Extension to configure. Skip to step 3 if your project already has one.

**2.** If Xcode asks whether you would like to activate the Watch App scheme, click Activate.

**3.** Add the Countly iOS SDK to the Watch App target using one of the options in [Adding the SDK to the project](../../ios-watchos-tvos-macos-26-1.md#adding-the-sdk-to-the-project). Swift Package Manager and CocoaPods both work, and if you add the source files directly, make sure the Watch App target is selected along with the **Copy items if needed** checkbox.

> [!NOTE]
> If your project also has an iPhone app target, add the SDK to both targets. The watch app and the phone app are separate installations and report their own sessions and device IDs.

**4.** Import `Countly.h` into your delegate. In an Objective-C project this is `ExtensionDelegate.m`. In a SwiftUI project, create a class conforming to `WKApplicationDelegate` and attach it with `@WKApplicationDelegateAdaptor`.

**Objective-C**

```objectivec
#import "Countly.h"
```

**Swift**

```swift
// No need to import files for Swift projects
```

**5.** Add the Countly starting code into the `applicationDidFinishLaunching` method of your delegate.

**Objective-C**

```objectivec
CountlyConfig* config = CountlyConfig.new;
config.appKey = @"YOUR_APP_KEY";
config.host = @"https://YOUR_COUNTLY_SERVER";
[Countly.sharedInstance startWithConfig:config];
```

**Swift**

```swift
let config: CountlyConfig = CountlyConfig()
config.appKey = "YOUR_APP_KEY"
config.host = "https://YOUR_COUNTLY_SERVER"
Countly.sharedInstance().start(with: config)
```

**6.** Add suspend code into the `applicationWillResignActive` method of your delegate. The SDK observes no lifecycle notifications on watchOS, so this call is what ends the session and flushes recorded events.

**Objective-C**

```objectivec
[Countly.sharedInstance suspend];
```

**Swift**

```swift
Countly.sharedInstance().suspend()
```

**7.** Add resume code into the `applicationDidBecomeActive` method of your delegate. The first `resume` call after launch is skipped on purpose, so it does not duplicate the session that `startWithConfig:` already began.

**Objective-C**

```objectivec
[Countly.sharedInstance resume];
```

**Swift**

```swift
Countly.sharedInstance().resume()
```

**8.** After adding these three lines of code into the related delegate methods, try building the project. If you run the watchOS app, you can see the session on your Countly dashboard.

> [!NOTE]
> If you use SwiftUI without a delegate, call `suspend` and `resume` from an `onChange(of: scenePhase)` handler instead: `resume` on `.active` and `suspend` on `.inactive` or `.background`.

Now you are ready to track your watchOS app with Countly.

By the way, the session concept on watchOS is slightly different than the one on the iOS, as watchOS apps are intended for brief user interaction. So, there are two values you might need to adjust depending on your watch apps’ use cases.

- The first value is `updateSessionPeriod`. Its default value is **20** seconds for watchOS and **60** seconds for iOS. This value determines how often session updating requests will be sent to the server while the app is in use.
- The second value is `eventSendThreshold`, which defaults to **100** on every platform, watchOS included. The Countly iOS SDK waits for the number of recorded events to reach this threshold to deliver them to the server before the next session update kicks in. Considering that Apple Watch is designed to be used for short sessions, lowering it is often worthwhile so events are not left behind when the app is suspended.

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
