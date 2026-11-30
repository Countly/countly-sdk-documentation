---
title: "iOS, watchOS, tvOS & macOS (23.06) > SDK Integration"
id: 23224275572121
url: https://support.countly.com/hc/en-us/articles/23224275572121-iOS-watchOS-tvOS-macOS-23-06
section: "SDK Archive"
edited_at: 2023-09-30T15:47:59Z
page: ../ios-watchos-tvos-macos-23-06.md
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

Set your app key and host on the `CountlyConfig` object. Please check [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#acquiring-your-application-key-and-server-url) for more information about acquiring application key (APP_KEY) and server URL.

If you are using Countly Enterprise trial servers, the `host` should be `https://try.count.ly`, `https://us-try.count.ly` or `https://asia-try.count.ly`. Stated simply, it should be the domain from which you are accessing your trial dashboard.

You can run your project and see the first session data immediately displayed on your Countly Server dashboard.

> [!NOTE]
> If you are in doubt about the correctness of your Countly SDK integration, you can learn about the verification methods from [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#how-to-validate-your-countly-integration).

### Additional Features

If you would like to use additional features, such as **PushNotifications**, **CrashReporting,** and **AutoViewTracking,** you can specify them in the `features` array on the `CountlyConfig` object before you start:

**Objective-C**

```objectivec
- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary *)launchOptions
{
    CountlyConfig* config = CountlyConfig.new;
    config.appKey = @"YOUR_APP_KEY";
    config.host = @"https://YOUR_COUNTLY_SERVER";

    //You can specify additional features you want here
    config.features = @[CLYPushNotifications, CLYCrashReporting, CLYAutoViewTracking];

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
    config.features = [CLYPushNotifications, CLYCrashReporting, CLYAutoViewTracking]

    Countly.sharedInstance().start(with: config)

    // your code

    return true
}
```

Available additional features per platform:

```
iOS
  CLYPushNotifications
  CLYCrashReporting
  CLYAutoViewTracking

watchOS
  CLYCrashReporting

tvOS
  CLYCrashReporting
  CLYAutoViewTracking

macOS
  CLYPushNotifications
  CLYCrashReporting
```

### Debug Mode

If you would like to enable the Countly iOS SDK to debug mode, which logs internal info, errors, and warnings into your console, you can set the `enableDebug` flag on the `CountlyConfig` object before starting Countly.

**Objective-C**

```objectivec
config.enableDebug = YES;
```

**Swift**

```swift
config.enableDebug = true
```

Internal logging works only for Development environment where `DEBUG` flag is set in target's Build settings. But if you still can not see the SDK logs you have to make sure your XCode is configured correctly by going to Product > Scheme > Edit Scheme in your XCode and selecting Run from the menu at the left-hand side. There you should click on Arguments tab and make sure "OS_ACTIVITY_MODE" argument is set to "disable".

For more information on where to find the SDK logs you can check the documentation [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#finding-sdk-logs).

#### Logger Delegate

For receiving the Countly iOS SDK's internal logs even in production builds, you can set `loggerDelegate` property on the `CountlyConfig` object. If set, the Countly iOS SDK will forward its internal logs to this delegate object regardless of `enableDebug` initial config value.

**Objective-C**

```objectivec
config.loggerDelegate = self; //or any other object to act as CountlyLoggerDelegate
```

**Swift**

```swift
config.loggerDelegate = self //or any other object to act as CountlyLoggerDelegate
```

`internalLog:` method declared as `required` in `CountlyLoggerDelegate` protocol will be called with log `NSString`.

**Objective-C**

```objectivec
// CountlyLoggerDelegate protocol method
- (void)internalLog:(NSString *)log
{

}
```

**Swift**

```swift
// CountlyLoggerDelegate protocol method
func internalLog(_ log: String)
{

}
```

### Device ID

#### Default Device ID

On iOS, iPadOS, and tvOS, the default device ID is the Identifier For Vendor (IDFV). On watchOS and macOS, it is a persistently stored random `NSUUID` string.

You can configure the device ID using the `CountlyConfig` object and helper methods:

#### Using a Custom Device ID

If you would like to use a custom device ID, you can set the `deviceID` property on the `CountlyConfig` object. If the `deviceID` property is not set explicitly, a [default device ID](https://support.count.ly/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS#default-device-id) will be used depending on the platform.

**Objective-C**

```objectivec
config.deviceID = @"customDeviceID";  //Optional custom device ID
```

**Swift**

```swift
config.deviceID = "customDeviceID"  //Optional custom device ID
```

**Note:** Once set, the device ID will be persistently stored on the device after the first app launch, and the `deviceID` property will be ignored on the following app launches, until the app is deleted and re-installed or a `resetStoredDeviceID` flag is set. For further details, please check the [Resetting Stored Device ID](https://support.count.ly/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS#resetting-stored-device-id) section.

### SDK Data Storage

The Countly iOS SDK uses `NSUserDefaults` and a simple data file named `Countly.dat` under `NSApplicationSupportDirectory` (`NSCachesDirectory` for tvOS).

> [!NOTE]
> **Countly Code Generator**
>
> [The Countly Code Generator](https://code.count.ly) can be used to generate Countly iOS SDK code snippets effortlesly. You can provide values for your events, user profiles, or just start with basic integration. It will generate the necessary code for you.
