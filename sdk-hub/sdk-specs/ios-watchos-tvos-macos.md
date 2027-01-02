---
title: "iOS, watchOS, tvOS & macOS"
id: 360037753511
url: https://support.countly.com/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS
section: "SDK Specs"
edited_at: 2026-12-28T10:32:37Z
---

# iOS, watchOS, tvOS & macOS

This documentation is for the Countly iOS SDK version 26.8.X. The SDK source code repository can be found [here](https://github.com/Countly/countly-sdk-ios).

> [!NOTE]
> **Building with Swift or SwiftUI? Try the Countly Swift SDK.** It runs on the same platforms as this SDK and adds a Swift API grouped by feature, a SwiftUI modifier for view tracking, several instances in one app (each with its own app key and server), and a request queue kept in SQLite, so a crash or a forced quit loses nothing. Moving to it keeps your device ID, cached remote config, and queued requests. Read the [Swift SDK documentation](https://support.countly.com/hc/en-us/articles/31734326636572), or [compare the two SDKs](https://support.countly.com/hc/en-us/articles/900000908046#h_01M7794GFXTTVXW06201Y2YPS1) first.

The Countly iOS SDK supports minimum `Deployment Target` **iOS 15.0** (watchOS 9.0, tvOS 15.0, macOS 12.0, visionOS 1.0).

Integrating with Swift Package Manager requires **Xcode 15.0+**, because the package manifest declares `swift-tools-version:5.9`. The other integration options (CocoaPods, Carthage, and adding the source files directly) require Xcode 13.0+.

To examine the example integrations please have a look [here](#example-integrations).

## Adding the SDK to the project

To add the Countly iOS SDK into your project, you can choose one of the following options:

- Download the Countly iOS SDK source files directly from [GitHub](https://www.github.com/countly/countly-sdk-ios), add all `.h` and `.m` files in the `countly-ios-sdk` folder of your project on Xcode.

- Clone the Countly iOS SDK [repo](https://github.com/Countly/countly-sdk-ios.git) as a Git submodule.

- Using [Swift Package Manager (SPM)](#swift-package-manager-spm)

- Using [Carthage](#carthage)

- Using [CocoaPods](#cocoapods)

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
> Automatic view tracking is not part of `features`. Turn it on with `config.enableAutomaticViewTracking`, see [Automatic Views](#automatic-views). It is available on iOS and tvOS.

### SDK Data Storage

The Countly iOS SDK uses `NSUserDefaults` and a simple data file named `Countly.dat` under `NSApplicationSupportDirectory` (`NSCachesDirectory` for tvOS). On macOS the file is placed in a subdirectory named after your app's bundle identifier.

> [!NOTE]
> **Countly Code Generator**
>
> [The Countly Code Generator](https://countly.github.io/countly-code-generator/) can be used to generate Countly iOS SDK code snippets effortlesly. You can provide values for your events, user profiles, or just start with basic integration. It will generate the necessary code for you.

## SDK Logging / Debug Mode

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

For more information on where to find the SDK logs you can check the documentation [here](https://support.countly.com/hc/en-us/articles/21273428876700#h_01HABSX9KXC5S8Q1NQWDZ33HXC).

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

The delegate is called on whichever thread the SDK logs from, sometimes while the SDK holds one of its internal locks. Keep it quick, do not call back into the SDK from it, and do not wait for the main thread in it.

### SDK Log Gathering

If a user reports a problem you cannot reproduce, you can ask the SDK on that user's device to send its own log lines to your Countly server. Start log gathering for the user from their profile on your dashboard (Open SDK Debugger in the profile's menu) and pick the log levels to collect. The request reaches the SDK with the SDK behavior settings, so gathering starts the next time the SDK fetches them on that device, at start or when the app becomes active after the settings refresh interval. Stopping works the same way.

While gathering is on, the SDK uploads the lines in batches: when a batch is full, with every session update, and when the app goes to the background or terminates. Log gathering works whether `enableDebug` is set or not, also in release builds.

When consent is required, a line is sent only once the consent of the feature it comes from is given, for example `CLYConsentEvents` for the lines of `recordEvent:`. Lines that belong to no single feature, such as those of the SDK's start, need both the `CLYConsentEvents` and the `CLYConsentUserDetails` consent. Lines without their consent wait in memory until it is given. A device ID change without merge ends the gathering of the previous user.

> [!NOTE]
> Log lines can contain what the SDK processes, such as event segmentation, user details and the device ID. Nothing is gathered unless someone starts log gathering for that user on your dashboard. Log gathering needs Countly server 26.01.8 or later.

### Connection Test

When data from a user does not reach your server, a connection test shows which Countly endpoints that user's device can reach. Request it from the user's profile on your dashboard (Open SDK Debugger, then Connection test). The request expires after 60 minutes, and the SDK picks it up with its next SDK behavior settings fetch on that device.

The SDK then makes a short series of requests to your Countly server, one after another, and reports for each endpoint whether it answered, with the HTTP status and the response time. These requests carry no app key, device ID or user data, so most of them get an HTTP 400 answer, which counts as reachable, and they need no consent. A path that a proxy or a firewall blocks shows as failed in the result. Connection tests need Countly server 26.01.8 or later.

To turn off log gathering and connection tests, together with all other SDK behavior settings, set `disableSDKBehaviorSettingsUpdates` on the `CountlyConfig` object.

## Crash Reporting

### Automatic Crash Handling

For Countly Crash Reporting, you'll need to specify `CLYCrashReporting` in `features` array on the `CountlyConfig` object before starting Countly.

**Objective-C**

```objectivec
config.features = @[CLYCrashReporting];
```

**Swift**

```swift
config.features = [CLYCrashReporting]
```

With this feature, the Countly iOS SDK will generate a crash report if your application crashes due to an exception and send it to the Countly Server for further inspection. If a crash report cannot be delivered to the server (e.g. no internet connection, unavailable server) at the time of the crash, the Countly iOS SDK will then store the crash report locally in order to make another attempt at a later time.

SDK behavior settings can turn automatic crash reporting off, or on for an app that does not list `CLYCrashReporting` in `features`. Crash consent still applies.

The SDK's crash handlers pass a crash on to the handlers they replaced, and a crash reporting tool installed after the SDK is left in place. Signals your app ignores, and a `SIGPIPE` your app handles itself, are left alone. A `SIGPIPE` your app neither ignores nor handles ends the app after it is reported, as it would without the SDK, so if your app has to survive a broken pipe, ignore or handle `SIGPIPE` before starting the SDK.

### Handled Exceptions

The SDK provides functionality to manually report exceptions:

**Objective-C**

```objectivec
NSException* myException = [NSException exceptionWithName:@"MyException" reason:@"MyReason" userInfo:@{@"key":@"value"}];

[Countly.sharedInstance recordException:myException];
```

**Swift**

```swift
let myException : NSException = NSException.init(name:NSExceptionName(rawValue: "MyException"), reason:"MyReason", userInfo:["key":"value"])

Countly.sharedInstance().record(myException)
```

By default, the reported exception will be marked as "fatal". Though you may want to override it and record a non fatal exception:

**Objective-C**

```objectivec
NSException* myException = [NSException exceptionWithName:@"MyException" reason:@"MyReason" userInfo:@{@"key":@"value"}];

[Countly.sharedInstance recordException:myException isFatal:NO];
```

**Swift**

```swift
let myException : NSException = NSException.init(name:NSExceptionName(rawValue: "MyException"), reason:"MyReason", userInfo:["key":"value"])

Countly.sharedInstance().record(myException, isFatal: false)
```

There is also an extended call where you can pass the fatality information, stack trace and segmentation:

**Objective-C**

```objectivec
NSException* myException = [NSException exceptionWithName:@"MyException" reason:@"MyReason" userInfo:@{@"key":@"value"}];

NSDictionary* segmentation = @{@"country": @"Germany", @"app_version": @"1.0", @"arrayKey": @[@"one", @2, @3.14], @"int": @5, @"bool": @YES, @"double": @3.14, @"intArr": @[@4, @5, @6]};

[Countly.sharedInstance recordException:myException isFatal:YES stackTrace:[NSThread callStackSymbols] segmentation:segmentation];
```

**Swift**

```swift
let myException : NSException = NSException.init(name:NSExceptionName(rawValue: "MyException"), reason:"MyReason", userInfo:["key":"value"])

let segmentation : Dictionary<String, Any> = ["country": "Germany", "app_version": "1.0", "arrayKey": ["one", 2, 3.14], "int": 5, "bool": true, "double": 3.14, "intArr": [4, 5, 6]]

Countly.sharedInstance().record(myException, isFatal: true, stackTrace: Thread.callStackSymbols, segmentation: segmentation)
```

### Record Swift Error

The SDK offers a call to record swift errors:

**Objective-C**

```objectivec
[Countly.sharedInstance recordError:@"ERROR_NAME" stackTrace:[NSThread callStackSymbols]];
```

**Swift**

```swift
Countly.sharedInstance().recordError("ERROR_NAME", stackTrace: Thread.callStackSymbols)
```

There is also an extended version where you can pass fatality information, stack trace and segmentation:

**Objective-C**

```objectivec
NSDictionary* segmentation = @{@"country":@"Germany", @"app_version":@"1.0", @"arrayKey": @[@"one", @2, @3.14], @"int": @5, @"bool": @YES, @"double": @3.14, @"intArr": @[@4, @5, @6]};

[Countly.sharedInstance recordError:@"ERROR_NAME" isFatal:YES stackTrace:[NSThread callStackSymbols] segmentation:segmentation];
```

**Swift**

```swift
let myException : NSException = NSException.init(name:NSExceptionName(rawValue: "MyException"), reason:"MyReason", userInfo:["key":"value"])

let segmentation : Dictionary<String, Any> = ["country": "Germany", "app_version": "1.0", "arrayKey": ["one", 2, 3.14], "int": 5, "bool": true, "double": 3.14, "intArr": [4, 5, 6]]

Countly.sharedInstance().recordError("ERROR_NAME", isFatal: true, stackTrace: Thread.callStackSymbols, segmentation:segmentation)
```

### Crash Breadcrumbs

You can use the `recordCrashLog:` method to receive custom logs with the crash reports. Logs generated by the `recordCrashLog:`method are stored in a non-persistent structure and are delivered to the Countly Server only for a crash.

**Objective-C**

```objectivec
[Countly.sharedInstance recordCrashLog:@"This is a custom crash log."];
```

**Swift**

```swift
Countly.sharedInstance().recordCrashLog("This is a custom crash log.")
```

There is a limit for the number of crash logs to be stored on the device. Have a look [here](#always-using-the-post-method) to configure its limit.

### Crash Report Contents

A crash report includes the following information:

#### Default Crash Report Information

```bash
- Exception Info:
  * Exception Name
  * Exception Description
  * Stack Trace
  * Binary Images

- Device Static Info:
  * Device Type
  * Device Architecture
  * Resolution
  * Total RAM
  * Total Disk

- Device Dynamic Info:
  * Used RAM
  * Used Disk
  * Battery Level
  * Connection Type
  * Device Orientation

- OS Info:
  * OS Name
  * OS Version
  * OpenGL ES Version
  * Jailbrake State

- App Info:
  * App Version
  * App Build Number
  * Executable Name
  * Time Since App Launch
  * Background State

- Custom Info:
  * Crash logs recorded using `recordCrashLog:` method
  * Crash segmentation specified in `crashSegmentation` property
```

#### Custom Crash Segmentation

If you would like to use custom crash segmentation, you can set the optional `crashSegmentation` dictionary on the `CountlyConfig` object.

**Objective-C**

```objectivec
config.crashSegmentation = @{@"key": @"value", @"arrayKey": @[@"one", @2, @3.14], @"int": @5, @"bool": @YES, @"double": @3.14, @"intArr": @[@4, @5, @6]};
```

**Swift**

```swift
config.crashSegmentation = ["key": "value", "arrayKey": ["one", 2, 3.14], "int": 5, "bool": true, "double": 3.14, "intArr": [4, 5, 6]]
```

### Crash Filtering

There might be cases where a crash could contain sensitive information. For such situations, there is a crash filtering option that can discard or modify a crash.

To filter a crash you should provide a callback to the config object using the `crashes.setCrashFilterCallback` method during initialization. This callback will be called every time a crash is recorded.

The callback receives a `CountlyCrashData` object, which contains all the information about the crash that would be sent to the server:

```objectivec
@interface CountlyCrashData : NSObject

@property (nonatomic, copy, nonnull) NSString *stackTrace;
@property (nonatomic, copy, nonnull) NSString *name;
@property (nonatomic, copy, nonnull) NSString *crashDescription;
@property (nonatomic, assign) BOOL fatal;
@property (nonatomic, copy, nonnull) NSMutableArray<NSString *> *breadcrumbs;
@property (nonatomic, copy, nonnull) NSMutableDictionary<NSString *, id> *crashSegmentation;
@property (nonatomic, copy, nonnull) NSMutableDictionary<NSString *, id> *crashMetrics;

@end
```

- **stackTrace**: Concatenated stack trace with new lines.

- **name**: Reason of the crash. (used for grouping)

- **crashDescription**: Dev provided name or captured description of the crash.

- **crashSegmentation**: Combination of automatic crash report segmentation and segmentation given while recording the crash.

- **breadcrumbs**: List of recorded breadcrumbs.

- **fatal**: Indicates whether or not a crash is unhandled.

- **crashMetrics**: Crash related [metrics](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HJ5V4WX0XFP7FC8ETDC3B96M) recorded by the SDK.

You can modify or filter the crash using the getter and setter methods provided by the CountlyCrashData. For example, setting `fatal` changes whether the crash is marked as fatal. After modifying the crash, to send the crash to the server, you should return 'false.' If the callback returns 'true' the crash will be discarded.

This example masks a secret in the stack trace, in the crash description, and in the crash segmentation:

**Objective-C**

```objectivec
#import "Countly.h"

- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary *)launchOptions
{
  CountlyConfig *config = CountlyConfig.new;
  config.appKey         = @"YOUR_APP_KEY";
  config.host           = @"https://YOUR_COUNTLY_SERVER";

  [config.crashes setCrashFilterCallback:^BOOL(CountlyCrashData *crash) {
    // Mask the secret wherever the stack trace or the description shows it
    crash.stackTrace = [crash.stackTrace stringByReplacingOccurrencesOfString:@"secret" withString:@"*****"];
    crash.crashDescription = [crash.crashDescription stringByReplacingOccurrencesOfString:@"secret" withString:@"*****"];

    // Mask the value of the "secret" key in the crash segmentation
    NSMutableDictionary *crashSegmentation = [crash.crashSegmentation mutableCopy];
    if (crashSegmentation[@"secret"])
    {
      crashSegmentation[@"secret"] = @"*****";
    }
    crash.crashSegmentation = crashSegmentation;

    // Send the crash
    return NO;
  }];

  [Countly.sharedInstance startWithConfig:config];

  return YES;
}
```

**Swift**

```swift
import Countly

func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey: Any]?) -> Bool
{
  let config: CountlyConfig = CountlyConfig()
  config.appKey = "YOUR_APP_KEY"
  config.host = "https://YOUR_COUNTLY_SERVER"

  config.crashes().crashFilterCallback = { crash in
    guard let crash = crash else {
      return false
    }

    // Mask the secret wherever the stack trace or the description shows it
    crash.stackTrace = crash.stackTrace.replacingOccurrences(of: "secret", with: "*****")
    crash.crashDescription = crash.crashDescription.replacingOccurrences(of: "secret", with: "*****")

    // Mask the value of the "secret" key in the crash segmentation
    let crashSegmentation = NSMutableDictionary(dictionary: crash.crashSegmentation)
    if crashSegmentation["secret"] != nil {
      crashSegmentation["secret"] = "*****"
    }
    crash.crashSegmentation = crashSegmentation

    // Send the crash
    return false
  }

  Countly.sharedInstance().start(with: config)

  return true
}
```

This example sends crashes only from one device model and discards all others. Use it only while testing, not in the app you release:

**Objective-C**

```objectivec
[config.crashes setCrashFilterCallback:^BOOL(CountlyCrashData *crash) {
  // "_device" holds the hardware model. Replace "iPhone17,1" with the model of your test device
  return ![crash.crashMetrics[@"_device"] isEqual:@"iPhone17,1"];
}];
```

**Swift**

```swift
config.crashes().crashFilterCallback = { crash in
  // "_device" holds the hardware model. Replace "iPhone17,1" with the model of your test device
  return crash?.crashMetrics["_device"] as? String != "iPhone17,1"
}
```

### PLCrashReporter

As an alternative to Countly iOS SDK's own exception and signal handling mechanism based on `NSSetUncaughtExceptionHandler()` and `signal()` functions, you can optionally use the more advanced [PLCrashReporter](https://github.com/microsoft/plcrashreporter) as well.

For using PLCrashReporter instead of default crash handling mechanism you can set `shouldUsePLCrashReporter` flag on the `CountlyConfig` object.

If set, Countly iOS SDK will be using PLCrashReporter dependency for creating crash reports.

**Objective-C**

```objectivec
config.shouldUsePLCrashReporter = YES;
```

**Swift**

```swift
config.shouldUsePLCrashReporter = true
```

And PLCrashReporter framework dependency should be added to your project manually from [its GitHub releases page](https://github.com/microsoft/plcrashreporter/releases) or via CocoaPods using `Countly-PL.podspec` instead of default `Countly.podspec`.

Existence of PLCrashReporter dependency will be checked using `__has_include(<CrashReporter/CrashReporter.h>)` preprocessor macro.

**Note:** `Countly-PL.podspec`automatically manages the PLCrashReporter dependencies. However, if you encounter an error related to PLCrashReporter when using CocoaPods, you can resolve it by adding the following to your Podfile:

```bash
post_install do |installer|
 installer.pods_project.targets.each do |target|
  target.build_configurations.each do |config|
   if target.name == "Countly"
       config.build_settings['OTHER_LDFLAGS'] ||= ['$(inherited)']
       config.build_settings['OTHER_LDFLAGS'] << '-framework "CrashReporter"'

       config.build_settings['LIBRARY_SEARCH_PATHS'] ||= ['$(inherited)']
       config.build_settings['LIBRARY_SEARCH_PATHS'] << "${PODS_XCFRAMEWORKS_BUILD_DIR}/PLCrashReporter"
       config.build_settings['FRAMEWORK_SEARCH_PATHS'] ||= ['$(inherited)']
       config.build_settings['FRAMEWORK_SEARCH_PATHS'] << "${PODS_XCFRAMEWORKS_BUILD_DIR}/PLCrashReporter"
     end
   end
 end
end
```

**Note:** PLCrashReporter option is available only for iOS apps.

**Note:** Currently, tested and supported PLCrashReporter version is 1.5.1.

#### PLCrashReporter Signal Handler Type

PLCrashReporter has two different signal handling implementations with different traits:

1) BSD: `PLCrashReporterSignalHandlerTypeBSD`

2) Mach: `PLCrashReporterSignalHandlerTypeMach`

For more information about PLCrashReporter please see: https://github.com/microsoft/plcrashreporter

By default, BSD type will be used. For using Mach type signal handler with PLCrashReporter you can set `shouldUseMachSignalHandler` flag on the `CountlyConfig` object.

**Objective-C**

```objectivec
config.shouldUseMachSignalHandler = YES;
```

**Swift**

```swift
config.shouldUseMachSignalHandler = true
```

> [!WARNING]
> **Apple Enhanced Security**
>
> The Mach type signal handler is not compatible with Apple's Enhanced Security capability when its additional runtime platform restrictions are enabled, which Xcode does by default. PLCrashReporter sets its Mach exception port in a way these restrictions do not allow, so on a device the system terminates the app with an `EXC_GUARD` exception (`SET_EXCEPTION_BEHAVIOR`) as soon as the SDK starts crash reporting: in `startWithConfig:`, or later when crash reporting consent is given or SDK behavior settings enable it. The Simulator does not enforce these restrictions, so the crash appears only on a device.
>
> If your app adopts Enhanced Security, do not set `shouldUseMachSignalHandler` and keep the default BSD type signal handler.

#### PLCrashReporter Callback Blocks

There is a `crashOccuredOnPreviousSessionCallback` block to be executed when the app is launched again following a crash which is detected by PLCrashReporter on the previous session. It has an `NSDictionary` parameter that represents crash report object. If `shouldUsePLCrashReporter` flag is not set on initial config, this block will never be executed. You can set it on the `CountlyConfig` object:

**Objective-C**

```objectivec
config.crashOccuredOnPreviousSessionCallback = ^(NSDictionary * crashReport)
{  
  NSLog(@"crash report: %@", crashReport);
};
```

**Swift**

```swift
config.crashOccuredOnPreviousSessionCallback =
{
  (crashReport: [AnyHashable: Any]) in print("crash report: \(crashReport)")
}
```

There is also another `shouldSendCrashReportCallback` block to be executed to decide whether the crash report detected by PLCrashReporter on the previous session should be sent to Countly Server or not. If not set, crash report will be sent to Countly Server by default. If set, crash report will be sent to Countly Server only if `YES` is returned. It has an `NSDictionary` parameter that represents crash report object. If `shouldUsePLCrashReporter` flag is not set on initial config, this block will never be executed. You can set it on the `CountlyConfig` object:

**Objective-C**

```objectivec
config.shouldSendCrashReportCallback = ^(NSDictionary * crashReport)
{                                                                                                                              NSLog(@"crash report: %@", crashReport);
  return YES;    //NO;
};
```

**Swift**

```swift
config.shouldSendCrashReportCallback =
{
  (crashReport: [AnyHashable: Any]) in print("crash report: \(crashReport)")
  return true    //false
}
```

### Symbolication

> [!NOTE]
> **Enterprise Edition Feature**
>
> This feature is only available with an [Enterprise Edition](https://countly.com/enterprise) and built-in [Flex](https://countly.com/flex).

Symbolication is the process of converting stack trace memory addresses in crash reports into human-readable, useful information, such as class/method names, file names, and line numbers.

In order to symbolicate memory addresses, the dSYM files for each build need to be uploaded to the Countly Server.

#### Automatic dSYM Uploading

For Automatic dSYM Uploading, you can use the `countly_dsym_uploader` script in the Countly iOS SDK.

To do so, go to the `Build Phases` section of your app target and click on the plus ( + ) icon on the top left, then choose `New Run Script Phase`from the list.

Then, add the following snippet:

```bash
COUNTLY_DSYM_UPLOADER=$(/usr/bin/find $SRCROOT -name "countly_dsym_uploader.sh" | head -n 1)
sh "$COUNTLY_DSYM_UPLOADER" "https://YOUR_COUNTLY_SERVER" "YOUR_APP_KEY"
```

Next, select the checkbox `For install builds only`.

Starting from **Xcode 15** you would need to add an `Input Files` entry to the `Run Script` section like this:

```bash
${DWARF_DSYM_FOLDER_PATH}/${DWARF_DSYM_FILE_NAME}/Contents/Resources/DWARF/${PRODUCT_NAME}
```

This will make sure the symbolication folder is usable for the script.

![The Run Script phase on the Build Phases tab with the uploader script, For install builds only checked, and the dSYM path under Input Files](https://support.countly.com/hc/article_attachments/32878669984540)

**Note:** Do not forget to replace your server and app key.

By default, Xcode will generate dSYM files for the Release build configuration, and the `countly_dsym_uploader` script will handle the uploading automatically. You can check for the results on the Report Navigator within Xcode. If the dSYM upload has completed successfully, you will see the`[Countly] dSYM upload successfully completed.`message.

If there are any errors while uploading the dSYM file, you can see these error messages in the Report Navigator. Some of the possible error reasons include: the dSYM file not being created due to build configurations, the dSYM file being created at a non-default location, wrong App ID and/or Countly Server address, or network unavailability.

#### Manual dSYM Uploading

In case of an error with Automatic dSYM Uploading, or if you would like to upload your dSYM files manually, you can use our guide for Manual dSYM Uploading [here](https://support.countly.com/hc/en-us/articles/21316747100953) (Countly 26.01 and earlier) [here](https://support.countly.com/hc/en-us/articles/30337636385180) (Countly 27.0 and later). You will also need to use Manual dSYM Uploading if Bitcode is enabled while uploading your app to App Store Connect.

#### Bitcode Enabled Apps

If Bitcode is enabled in your project while uploading your app to App Store Connect, Apple re-compiles your app to optimize it for specific devices. When Apple re-compiles your app, a new dSYM file is generated for the new build, and the dSYM file on your machine will not work for symbolication. So, you will need to receive this new dSYM file manually, then upload it to the Countly Server. In order to get the new dSYM file, you can use App Store Connect or Xcode Organizer.

Using App Store Connect: 1. Login to `App Store Connect`. 2. Go to the `Activity`tab. 3. Select your app's `Version` and `Build` 4. Under `General Information` click on `Download dSYM`. 5. If the downloaded file does not have any extension, add `.zip` and unarchive to see its content.

Using Xcode: 1. Open `Organizer` in Xcode. 2. Go to the `Archives` tab. 3. Select your app from the list on the left and select the archive. 4. Click on `Download dSYMs...`. 5. Xcode inserts the downloaded .dSYM files into the selected archive.

For more information regarding downloading dSYM files from Apple, please see Apple's documentation [here](https://help.apple.com/xcode/mac/current/#/devef5928039).

After you receive your dSYM file from Apple, you can use our Manual dSYM Uploading [guide](https://support.countly.com/hc/en-us/articles/21316747100953) (Countly 26.01 and earlier) [guide](https://support.countly.com/hc/en-us/articles/30337636385180) (Countly 27.0 and later).

#### How to Use Symbolication

Once your dSYM file has been uploaded to the Countly Server, you can symbolicate your crash reports coming from that build on the `Crashes`panel of your Countly Server.

A crash report symbolicated stack trace appears as follows:

Before symbolication:

```bash
YourAppName                               0x000000010006e174 YourAppName + 156020
YourAppName                               0x000000010006d060 YourAppName + 151648
YourAppName                               0x000000010006ad34 YourAppName + 142644
```

After symbolication:

```bash
-[MHViewController countlyProductionTest] (in YourAppName) (MHViewController.m:620)
-[MHViewController transitionToMahya] (in YourAppName) (MHViewController.m:443)
-[MHViewController textFieldShouldReturn:] (in YourAppName) (MHViewController.m:210)
```

For more information about how to use the Symbolication feature on the Countly Server, please see our Symbolication documentation [here](https://support.countly.com/hc/en-us/articles/21316747100953) (Countly 26.01 and earlier) [here](https://support.countly.com/hc/en-us/articles/30337636385180) (Countly 27.0 and later).

## Events

Here is a quick summary on how to use event recording methods:

### Recording Events

We have recorded an event named **purchase** with different scenarios in the examples below:

- **purchase** event occurred **1** time

**Objective-C**

```objectivec
[Countly.sharedInstance recordEvent:@"purchase"];
```

**Swift**

```swift
Countly.sharedInstance().recordEvent("purchase")
```

- **purchase** event occurred **3** times

**Objective-C**

```objectivec
[Countly.sharedInstance recordEvent:@"purchase" count:3];
```

**Swift**

```swift
Countly.sharedInstance().recordEvent("purchase", count:3)
```

- **purchase** event occurred **1** times with the total amount of **3.33**

**Objective-C**

```objectivec
[Countly.sharedInstance recordEvent:@"purchase" sum:3.33];
```

**Swift**

```swift
Countly.sharedInstance().recordEvent("purchase", sum:3.33)
```

- **purchase** event occurred **3** times with the total amount of **9.99**

**Objective-C**

```objectivec
[Countly.sharedInstance recordEvent:@"purchase" count:3 sum:9.99];
```

**Swift**

```swift
Countly.sharedInstance().recordEvent("purchase", count:3, sum:3.33)
```

- **purchase** event occurred **1** time from **country** : **Germany**, on **app_version** : **1.0**

**Objective-C**

```objectivec
NSDictionary* dict = @{@"country":@"Germany", @"app_version":@"1.0", @"arrayKey": @[@"one", @2, @3.14], @"int": @5, @"bool": @YES, @"double": @3.14, @"intArr": @[@4, @5, @6]};

[Countly.sharedInstance recordEvent:@"purchase" segmentation:dict];
```

**Swift**

```swift
let dict : Dictionary<String, Any> = ["country":"Germany", "app_version":"1.0", "arrayKey": ["one", 2, 3.14], "int": 5, "bool": true, "double": 3.14, "intArr": [4, 5, 6]]

Countly.sharedInstance().recordEvent("purchase", segmentation:dict)
```

- **purchase** event occurred **2** times from **country** : **Germany**, on **app_version** : **1.0**

**Objective-C**

```objectivec
NSDictionary* dict = @{@"country": @"Germany", @"app_version": @"1.0", @"arrayKey": @[@"one", @2, @3.14], @"int": @5, @"bool": @YES, @"double": @3.14, @"intArr": @[@4, @5, @6]};

[Countly.sharedInstance recordEvent:@"purchase" segmentation:dict count:2];
```

**Swift**

```swift
let dict : Dictionary<String, Any> = ["country": "Germany", "app_version": "1.0", "arrayKey": ["one", 2, 3.14], "int": 5, "bool": true, "double": 3.14, "intArr": [4, 5, 6]]

Countly.sharedInstance().recordEvent("purchase", segmentation:dict, count:2)
```

- **purchase** event occurred **2** times with the total amount of **6.66**, from **country**: **Germany**, on **app_version** : **1.0**

**Objective-C**

```objectivec
NSDictionary* dict = @{@"country": @"Germany", @"app_version": @"1.0", @"arrayKey": @[@"one", @2, @3.14], @"int": @5, @"bool": @YES, @"double": @3.14, @"intArr": @[@4, @5, @6]};

[Countly.sharedInstance recordEvent:@"purchase" segmentation:dict count:2 sum:6.66];
```

**Swift**

```swift
let dict : Dictionary<String, Any> = ["country": "Germany", "app_version": "1.0", "arrayKey": ["one", 2, 3.14], "int": 5, "bool": true, "double": 3.14, "intArr": [4, 5, 6]]

Countly.sharedInstance().recordEvent("purchase", segmentation:dict, count:2, sum:6.66)
```

### Timed Events

In the examples below, we recorded a timed event called **level24** to track how long it takes to complete:

- **level24** started

**Objective-C**

```objectivec
[Countly.sharedInstance startEvent:@"level24"];
```

**Swift**

```swift
Countly.sharedInstance().startEvent("level24")
```

- **level24** ended

**Objective-C**

```objectivec
[Countly.sharedInstance endEvent:@"level24"];
```

**Swift**

```swift
Countly.sharedInstance().endEvent("level24")
```

Additionally, you can provide more information, such as the segmentation, count, and sum while ending an event.

- **level24** ended *1* time with the total point of **34578**, from **country** : **Germany**, on **app_version** : **1.0**

**Objective-C**

```objectivec
NSDictionary* dict = @{@"country": @"Germany", @"app_version": @"1.0", @"arrayKey": @[@"one", @2, @3.14], @"int": @5, @"bool": @YES, @"double": @3.14, @"intArr": @[@4, @5, @6]};

[Countly.sharedInstance endEvent:@"level24" segmentation:dict count:1 sum:34578];
```

**Swift**

```swift
let dict : Dictionary<String, Any> = ["country": "Germany", "app_version": "1.0", "arrayKey": ["one", 2, 3.14], "int": 5, "bool": true, "double": 3.14, "intArr": [4, 5, 6]]

Countly.sharedInstance().endEvent("level24", segmentation:dict, count:1, sum:34578)
```

The duration of the event will be calculated automatically when the `endEvent` method is called.

You can also cancel a started timed event using `cancelEvent` method:

Objective-C Swift

Or, if you are measuring the duration of an event yourself, you can record it directly as follows:

- **level24** took 344 seconds to complete:

**Objective-C**

```objectivec
[Countly.sharedInstance recordEvent:@"level24" duration:344];
```

**Swift**

```swift
Countly.sharedInstance().recordEvent("level24", duration:344)
```

Additionally, you can provide more information such as the segmentation, count, and sum.

- **level24** took 344 seconds to complete **2** times with the total point of **34578**, from **country** : **Germany**, on **app_version** : **1.0**

**Objective-C**

```objectivec
NSDictionary* dict = @{@"country": @"Germany", @"app_version": @"1.0", @"arrayKey": @[@"one", @2, @3.14], @"int": @5, @"bool": @YES, @"double": @3.14, @"intArr": @[@4, @5, @6]};

[Countly.sharedInstance recordEvent:@"level24" segmentation:dict count:2 sum:34578 duration:344];
```

**Swift**

```swift
let dict : Dictionary<String, Any> = ["country": "Germany", "app_version": "1.0", "arrayKey": ["one", 2, 3.14], "int": 5, "bool": true, "double": 3.14, "intArr": [4, 5, 6]]

Countly.sharedInstance().recordEvent("level24", segmentation:dict, count:2, sum:34578, duration:344)
```

> [!WARNING]
> **Event Names and Segmentation**
>
> Event names must be non-zero length valid `NSString` and segmentation must be an `NSDictionary` which **does not contain any custom objects**, as it will be converted to JSON.

## Sessions

### Automatic Session Tracking

By default, the Countly iOS SDK tracks sessions automatically and sends the `begin_session`request upon initialization, the `end_session` request when the app goes to the background, and the `begin_session` request again when the app comes back to the foreground. In addition, the Countly iOS SDK automatically sends a periodical (60 sec by default) update session request while the app is in the foreground.

How this maps onto each platform:

- **iOS, tvOS and visionOS**: fully automatic. The SDK observes the application background, foreground, activation and termination notifications.
- **macOS**: macOS has no background state, so the SDK does not end the session when your app loses focus. The session begins when the app starts and is active, is kept alive by update session requests, and is flushed when the app terminates. If your app is launched while not active (as a login item, hidden, or opened by another app), the session begins the first time the app becomes active.
- **watchOS**: the SDK observes no lifecycle notifications. Your extension delegate must call `suspend` and `resume`, as described in [watchOS Integration](#watchos-integration).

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

## Content Zone

The Content Zone feature enhances user engagement by delivering various types of content blocks, such as in-app messaging, ads, or user engagement prompts by utilizing Journeys. These content blocks are dynamically served from the content builder on the server, ensuring that users receive relevant and up-to-date information.

> [!NOTE]
> For learning how you can use Journeys & Content Builder to create In-App messages you can check [this](https://support.countly.com/hc/en-us/articles/18995770340380) article.

Only thing you need to do to enable the this feature and start fetching content from the server according to your Journeys, use the following method:

**Objective-C**

```objectivec
[Countly.sharedInstance.content enterContentZone];
```

**Swift**

```swift
Countly.sharedInstance().content().enterContentZone();
```

This call will retrieve and display any available content for the user. It will also regularly check if a new content is available, and if it is, will fetch and show it to the user.

You can also enter the content zone without code, with the Content Zone setting in SDK Manager (Enable Content Zone in Countly versions before 27.0). The SDK applies this setting only when it starts, and on the very first start, when the first SDK behavior settings arrive. A change of the setting while the app runs takes effect at the next start, so the setting never exits a content zone that your app entered.

### Fine Tuning Content

Content checks happen every 30 seconds by default. This can be configured while initializing the SDK. Values of 15 seconds or less are ignored.

**Objective-C**

```objectivec
[config.content setZoneTimerInterval:60];
```

**Swift**

```swift
config.content().setZoneTimerInterval(60)
```

If you need to trigger a Journey and display its content after a specific user action you can use the method below to fasten the process:

**Objective-C**

```objectivec
[Countly.sharedInstance.content refreshContentZone];
```

**Swift**

```swift
Countly.sharedInstance().content().refreshContentZone();
```

When you want to exit from content zone and stop SDK from checking for available content you can use this method:

**Objective-C**

```objectivec
[Countly.sharedInstance.content exitContentZone];
```

**Swift**

```swift
Countly.sharedInstance().content().exitContentZone();
```

To get informed when a user closes a content you can register a global content callback during SDK initialization:

**Objective-C**

```objectivec
[config.content setGlobalContentCallback:^(ContentStatus contentStatus, NSDictionary<NSString *,id> * _Nonnull contentData) {
      // do sth
    }];
```

**Swift**

```swift
config.content().setGlobalContentCallback { contentStatus, contentData in
      // do something
    }
```

The `contentStatus` will indicate either `COMPLETED` or `CLOSED`.

### Content Triggers

From version 26.8.1, with Countly 27.0.1 or later, the SDK shows the content of a journey or a campaign right after the action that starts it. The server sends the list of these actions, the content triggers, with the SDK behavior settings. When your app records one of them while the content zone is entered, the SDK sends its queued data and asks for the content at once, instead of waiting for the next content check.

A content trigger can be:

- an event, by its key,
- a view, when it starts or when it ends,
- the start of a session,
- a change of user properties,
- a recorded exception,
- a change of consent.

For the same content trigger, the SDK asks for content at most once in 10 seconds. When a journey starts on any view, any user property change or any error, this limit is 60 seconds. If none of the queued requests can be sent for 2.5 seconds, for example while the backoff mechanism holds them back, the SDK does not ask for the content, and the next regular content check gets it. If the server has no content yet, the SDK asks again after 1 second, up to 3 requests in total.

Content triggers arrive with the SDK behavior settings, so they need the settings updates to be on. With an older server, or when you turn content triggers off, only the event keys and view names in the Journey Trigger Events and Journey Trigger Views settings of SDK Manager make the SDK ask for content in this way. Countly 27.0.1 marks these two settings as deprecated.

To turn content triggers off:

**Objective-C**

```objectivec
[config.content disableAutoContentTriggers];
```

**Swift**

```swift
config.content().disableAutoContentTriggers()
```

This call is experimental, and it can change in a future release.

### Deep Links

You can create deep links with content buttons on Journey creation screen:

![](https://support.countly.com/hc/article_attachments/24857129098780)

This will work on the same principles with Push Notifications so you can check out our [documentation below](#deep-links-1) to see what you need (like a **URL scheme.**) In addition to that, if you would like the content to be closed during linking you can add `&close=1` to the end of your deep links.

### Custom Link Handler

You can provide a handler that is called when a link is opened from the content web view, letting your app route its own deep links instead of the SDK opening the system browser. The handler receives the URL and should return `YES` if your app handled it, or `NO` to let the SDK open it in the system browser as before. It is called on the main thread.

**Objective-C**

```objectivec
[config.content setContentURLHandler:^BOOL(NSURL *url) {
    if ([self canHandleDeepLink:url]) {
        [self routeDeepLink:url];
        return YES; // the app handled the link
    }
    return NO; // let the SDK open it in the system browser
}];
```

**Swift**

```swift
config.content().setContentURLHandler { url in
    if self.canHandleDeepLink(url) {
        self.routeDeepLink(url)
        return true // the app handled the link
    }
    return false // let the SDK open it in the system browser
}
```

If you want to navigate through your app views, you need to make sure view/window objects must be referenced from a window context, such as SceneDelegate for UIKit apps (UIWindowSceneDelegate).

### Display Options

SDK offers two distinct ways for you to display your content. Immersive mode is used by default which avoids cutouts but if you find it too aggressive you can switch to safe area mode during SDK initialization to also avoid navigation bar and status bar:

**Objective-C**

```objectivec
// IMMERSIVE OR SAFE_AREA
[config.content setWebviewDisplayOption:SAFE_AREA];
```

**Swift**

```swift
// IMMERSIVE OR SAFE_AREA
config.content().setWebviewDisplayOption(SAFE_AREA)
```

![](https://support.countly.com/hc/article_attachments/25475531592860)

### Reloading Content on Stall

You can have the SDK reload the content web view when its load stalls instead of closing it. A reload reuses the already-warm connection and cached assets, which recovers loads that would otherwise fail when a server or edge drops the initial burst of parallel resource connections. This is disabled by default and, once enabled, stays enabled.

**Objective-C**

```objectivec
[config.content enableContentReloadOnStall];
```

**Swift**

```swift
config.content().enableContentReloadOnStall()
```

You can also adjust how long a load may stall before the SDK reloads it, in milliseconds (default: 1000). This is only used when reload on stall is enabled:

**Objective-C**

```objectivec
[config.content setContentReloadOnStallTimeout:2000];
```

**Swift**

```swift
config.content().setContentReloadOnStallTimeout(2000)
```

### Disabling Zoom

You can disable user pinch zoom in the content web view. The page's own viewport width and initial scale are preserved, so only zooming is turned off. This is disabled by default and, once enabled, stays enabled.

**Objective-C**

```objectivec
[config.content disableZoom];
```

**Swift**

```swift
config.content().disableZoom()
```

### Disabling Rotation

You can pin displayed content to the portrait layout. The content is placed with the portrait dimensions whatever the device orientation is, and it is not placed again when the device is rotated. By default, content follows the device orientation. This is disabled by default and, once enabled, stays enabled. It applies to content only, and never to feedback widgets.

**Objective-C**

```objectivec
[config.content disableRotation];
```

**Swift**

```swift
config.content().disableRotation()
```

> [!WARNING]
> This option is intended for applications that lock their own orientation. In an application that does rotate, the content keeps its portrait placement, which can position it outside the visible area of a landscape window.

### Global Content Segmentation

You can add a segmentation to every event that content and feedback widgets record, for example to tell which part of your app they were shown in. This is an experimental feature.

**Objective-C**

```objectivec
[Countly.sharedInstance.content setGlobalContentSegmentation:@{@"app_section": @"store", @"plan": @"pro"}];
```

**Swift**

```swift
Countly.sharedInstance().content().setGlobalContentSegmentation(["app_section": "store", "plan": "pro"])
```

Each call replaces the previous segmentation, and `nil` or an empty dictionary removes it. Values can be strings, numbers, booleans or arrays of these, and the SDK's internal limits for keys and values apply. The segmentation is kept in memory for as long as the app runs, also when a session ends and a new one starts, and it is not restored after an app restart.

It is added to the events of content (content zone and journey content) and to the events and answers of NPS, survey and rating widgets presented or reported through `CountlyFeedbackWidget`. The legacy `presentRatingWidgetWithID:` and `recordRatingWidgetWithID:` calls do not get it. When an event already has a key of the same name, the event's own value is kept. Keys the server reads on widget events, such as `rating`, `comment`, `closed`, `shown`, `widget_id` and keys starting with `answ-`, are left out of feedback widget events.

## View Tracking

### Automatic Views

To enable automatic view tracking, you will need to set the `enableAutomaticViewTracking` flag on the `CountlyConfig` object before starting Countly.

**Objective-C**

```objectivec
config.enableAutomaticViewTracking = YES;
```

**Swift**

```swift
config.enableAutomaticViewTracking = true
```

After this step, the Countly iOS SDK will automatically track views by simply intercepting the `viewDidAppear:` method of the `UIViewController`class and reporting which view is displayed with the view name and duration. If the view controller's `title` property is set, it would be reported as the view name. Otherwise, the view name will be the view controller's class name.

Each automatic view ends when the next screen appears, so every screen reports its own duration. This includes the screen already on top when automatic view tracking starts. The SDK's own content and feedback widget screens are not tracked.

SDK behavior settings can turn automatic view tracking on or off, also for an app that does not set `enableAutomaticViewTracking`.

#### Automatic View Exceptions

##### Default Exceptions for Automatic View Tracking

Following system view controllers will be excluded by default from automatic view tracking, as they are not visible to the user but rather structural controllers:

```bash
UINavigationController
UIAlertController
UIPageViewController
UITabBarController
UIReferenceLibraryViewController
UISplitViewController
UIInputViewController
UISearchController
UISearchContainerViewController
UIApplicationRotationFollowingController
MFMailComposeInternalViewController
MFMailComposeInternalViewController
MFMailComposePlaceholderViewController
UIInputWindowController
_UIFallbackPresentationViewController
UIActivityViewController
UIActivityGroupViewController
_UIActivityGroupListViewController
_UIActivityViewControllerContentController
UIKeyboardCandidateRowViewController
UIKeyboardCandidateGridCollectionViewController
UIPrintMoreOptionsTableViewController
UIPrintPanelTableViewController
UIPrintPanelViewController
UIPrintPaperViewController
UIPrintPreviewViewController
UIPrintRangeViewController
UIDocumentMenuViewController
UIDocumentPickerViewController
UIDocumentPickerExtensionViewController
UIInterfaceActionGroupViewController
UISystemInputViewController
UIRecentsInputViewController
UICompatibilityInputViewController
UIInputViewAnimationControllerViewController
UISnapshotModalViewController
UIMultiColumnViewController
UIKeyCommandDiscoverabilityHUDViewController
```

##### Custom Exceptions for Automatic View Tracking

In addition to these default exceptions, you can manually set an exclusion list of the view controllers you don't want to track by using the `automaticViewTrackingExclusionList` array on the `CountlyConfig` object before starting Countly

**Objective-C**

```objectivec
config.automaticViewTrackingExclusionList = @[NSStringFromClass(MyViewController.class), @"MyViewControllerName"];
```

**Swift**

```swift
config.automaticViewTrackingExclusionList = [NSStringFromClass(MyViewController.class), "MyViewControllerName"];
```

View controller class names or titles from this list will be ignored by automatic view tracking and their appearances will not be reported. Adding an already excluded view controller class name or title a second time will have no effect.

##### Customizing Auto View Tracking View Names

You can utilize `CountlyAutoViewTrackingName` protocol to customize view names used by Auto View Tracking.

**Objective-C**

```objectivec
//Make your view controller to conform CountlyAutoViewTrackingName protocol.
@interface MyViewController : UIViewController @end 
//and implement countlyAutoViewTrackingName method to return custom view name to be used by Auto View Tracking.
- (NSString *)countlyAutoViewTrackingName { return @"This is overridden custom view name"; }
```

**Swift**

```swift
//Make your view controller to conform CountlyAutoViewTrackingName protocol. 
class MyViewController: UIViewController, CountlyAutoViewTrackingName 
//and implement countlyAutoViewTrackingName function to return custom view name to be used by Auto View Tracking.
func countlyAutoViewTrackingName() -> String { return "This is overridden custom view name" }
```

### Manual View Recording

> [!WARNING]
> Please be aware that if auto view tracking is enabled, manual view tracking will not be taken into account.

If you want to have full control over your view tracking you can use manual view recording methods.

#### Auto Stopped Views

A view initiated with auto stopped view method is designed to be automatically stopped when this method is called again. You should use `startAutoStoppedView:`method with a view name. This method begins tracking a view and returns a unique identifier.

**Objective-C**

```objectivec
[Countly.sharedInstance.views startAutoStoppedView:@"MyView"];
```

**Swift**

```swift
Countly.sharedInstance().views().startAutoStoppedView("MyView")
```

You can also specify the custom segmentation key-value pairs while starting views:

**Objective-C**

```objectivec
[Countly.sharedInstance.views startAutoStoppedView:@"MyView" segmentation:@{@"key": @"value", @"arrayKey": @[@"one", @2, @3.14], @"int": @5, @"bool": @YES, @"double": @3.14, @"intArr": @[@4, @5, @6]}];
```

**Swift**

```swift
Countly.sharedInstance().views().startAutoStoppedView("MyView", segmentation: ["key": "value", "arrayKey": ["one", 2, 3.14], "int": 5, "bool": true, "double": 3.14, "intArr": [4, 5, 6]])
```

#### Regular Views

Opposed to "auto stopped views", with regular views you can have multiple of them started at the same time, and then you can control them independently. You can manually start a view using the `startView:`method with a view name. This will start tracking a view and return a unique identifier, and the view will remain active until explicitly stopped using `stopViewWithName:` or `stopViewWithID:`

**Objective-C**

```objectivec
[Countly.sharedInstance.views startView:@"MyView"];
```

**Swift**

```swift
Countly.sharedInstance().views().startView("MyView")
```

You can also specify the custom segmentation key-value pairs while starting views:

**Objective-C**

```objectivec
[Countly.sharedInstance.views startView:@"MyView" segmentation:@{@"key": @"value", @"arrayKey": @[@"one", @2, @3.14], @"int": @5, @"bool": @YES, @"double": @3.14, @"intArr": @[@4, @5, @6]}];
```

**Swift**

```swift
Countly.sharedInstance().views().startView("MyView", segmentation: ["key": "value", "arrayKey": ["one", 2, 3.14], "int": 5, "bool": true, "double": 3.14, "intArr": [4, 5, 6]])
```

#### Stopping Views

If there are multiple views with the same name (they would have different identifiers) but if you try to stop one with that name the SDK would close one of those randomly.

You can stop view tracking by its name using `stopViewWithName:`

**Objective-C**

```objectivec
[Countly.sharedInstance.views stopViewWithName:@"MyView"];
```

**Swift**

```swift
Countly.sharedInstance().views().stopView(withName: "MyView")
```

This function allows you to manually stop the tracking of a view identified by its name.
You can also specify the custom segmentation key-value pairs while stopping views:

**Objective-C**

```objectivec
[Countly.sharedInstance.views stopViewWithName:@"MyView" segmentation:@{@"key": @"value", @"arrayKey": @[@"one", @2, @3.14], @"int": @5, @"bool": @YES, @"double": @3.14, @"intArr": @[@4, @5, @6]}];
```

**Swift**

```swift
Countly.sharedInstance().views().stopView(withName: "MyView", segmentation: ["key": "value", "arrayKey": ["one", 2, 3.14], "int": 5, "bool": true, "double": 3.14, "intArr": [4, 5, 6]])
```

You can also stop view tracking by its unique idetifier using `stopViewWithID:`

**Objective-C**

```objectivec
[Countly.sharedInstance.views stopViewWithID:@"VIEW_ID"];
```

**Swift**

```swift
Countly.sharedInstance().views().stopView(withID: "VIEW_ID")
```

This function allows you to manually stop the tracking of a view identified by its unique identifier.
You can also specify the custom segmentation key-value pairs while stopping views:

**Objective-C**

```objectivec
[Countly.sharedInstance.views stopViewWithID:@"VIEW_ID" segmentation:@{@"key": @"value", @"arrayKey": @[@"one", @2, @3.14], @"int": @5, @"bool": @YES, @"double": @3.14, @"intArr": @[@4, @5, @6]}];
```

**Swift**

```swift
Countly.sharedInstance().views().stopView(withID: "VIEW_ID", segmentation: ["key": "value", "arrayKey": ["one", 2, 3.14], "int": 5, "bool": true, "double": 3.14, "intArr": [4, 5, 6]])
```

You can stop all views tracking using `stopAllViews:`

**Objective-C**

```objectivec
[Countly.sharedInstance.views stopAllViews:@{@"key": @"value"}];
```

**Swift**

```swift
Countly.sharedInstance().views().stopAllViews(["key": "value"])
```

This function stops the tracking of all views.

#### Pausing and Resuming Views

The iOS SDK allows you to start multiple views at the same time. If you are starting multiple views at the same time it might be necessary for you to pause some views while others are still continuing. This can be achieved by using the unique identifier you get while starting a view.

You can pause view tracking by its unique identifier using `pauseViewWithID:`

**Objective-C**

```objectivec
[Countly.sharedInstance.views pauseViewWithID:@"VIEW_ID"];
```

**Swift**

```swift
Countly.sharedInstance().views().pauseView(withID: "VIEW_ID")
```

This function temporarily pauses the tracking of a view identified by its unique identifier.

You can resume view tracking by its unique identifier using `resumeViewWithID:`

**Objective-C**

```objectivec
[Countly.sharedInstance.views resumeViewWithID:@"VIEW_ID"];
```

**Swift**

```swift
Countly.sharedInstance().views().resumeView(withID: "VIEW_ID")
```

This function resumes the tracking of a previously paused view identified by its unique identifier.

#### Adding Segmentation to Started Views

You can also add segmentation to already started views using view name or view ID:

**Objective-C**

```objectivec
NSString * viewID = [Countly.sharedInstance.views startView:@"VIEW_NAME"];
[Countly.sharedInstance.views addSegmentationToViewWithID:viewID segmentation:@{@"key": @"value", @"arrayKey": @[@"one", @2, @3.14], @"int": @5, @"bool": @YES, @"double": @3.14, @"intArr": @[@4, @5, @6]}];
      
[Countly.sharedInstance.views addSegmentationToViewWithName:@"VIEW_NAME" segmentation:@{@"key": @"value", @"arrayKey": @[@"one", @2, @3.14], @"int": @5, @"bool": @YES, @"double": @3.14, @"intArr": @[@4, @5, @6]}];
```

**Swift**

```swift
let viewID = Countly.sharedInstance().views().startView("MyView");
Countly.sharedInstance().views().addSegmentationToView(withID: viewID, segmentation: ["key": "value", "arrayKey": ["one", 2, 3.14], "int": 5, "bool": true, "double": 3.14, "intArr": [4, 5, 6]])
      
Countly.sharedInstance().views().addSegmentationToView(withName: "MyView", segmentation: ["key": "value", "arrayKey": ["one", 2, 3.14], "int": 5, "bool": true, "double": 3.14, "intArr": [4, 5, 6]])
```

### Global View Segmentation

You can set global segmentation for views by using `setGlobalViewSegmentation:`

**Objective-C**

```objectivec
[Countly.sharedInstance.views setGlobalViewSegmentation:@{@"key": @"value"}];
```

**Swift**

```swift
Countly.sharedInstance().views().setGlobalViewSegmentation(["key": "value"])
```

You can also update global segmentation values for views by using `updateGlobalViewSegmentation:`

**Objective-C**

```objectivec
[Countly.sharedInstance.views updateGlobalViewSegmentation:@{@"key": @"value", @"arrayKey": @[@"one", @2, @3.14], @"int": @5, @"bool": @YES, @"double": @3.14, @"intArr": @[@4, @5, @6]}];
```

**Swift**

```swift
Countly.sharedInstance().views().updateGlobalViewSegmentation(["key": "value", "arrayKey": ["one", 2, 3.14], "int": 5, "bool": true, "double": 3.14, "intArr": [4, 5, 6]])
```

## Device ID Management

It is a persistently stored random `NSUUID` string.

If you would like to use a custom device ID, you can set the `deviceID` property on the `CountlyConfig` object. If the `deviceID` property is not set explicitly, a default device ID will be used depending on the platform.

**Objective-C**

```objectivec
config.deviceID = @"customDeviceID";  //Optional custom device ID
```

**Swift**

```swift
config.deviceID = "customDeviceID"  //Optional custom device ID
```

**Note:** Once set, the device ID will be persistently stored on the device after the first app launch, and the `deviceID` property will be ignored on the following app launches, until the app is deleted and re-installed or a `resetStoredDeviceID` flag is set. For further details, please check the [Resetting Stored Device ID](#resetting-stored-device-id) section below.

### Changing Device ID

> [!WARNING]
> If you need a more complicated logic or using the SDK version 24.7.0 and below then you will need to use this method mentioned [here](#extended-device-id-management)

You can change the device ID on runtime **after you start Countly**. You can either allow the device to be counted as a new device or merge existing data on the server.

To set a new device ID based on the current device ID type, use the `setID:` method. If the current device ID type is `CLYDeviceIDTypeCustom`, it will be counted as a new device; otherwise, it will merge existing data on the server. With `setID:`, the SDK will automatically handle whether to merge the device ID or not.

**Objective-C**

```objectivec
//Automatically handle whether to merge the device ID or not.
[Countly.sharedInstance setID:@"new_device_id"];
```

**Swift**

```swift
//Automatically handle whether to merge the device ID or not.
Countly.sharedInstance().setID("new_device_id")
```

Passing `nil`, an empty string or `CLYDefaultDeviceID` to `setID:`, `changeDeviceIDWithMerge:` or `changeDeviceIDWithoutMerge:` is ignored, and the SDK keeps the current device ID. To leave temporary device ID mode, pass a real device ID.

> [!WARNING]
> **Consent Reset on Device ID Change**
>
> If device ID is changed again from a developer provided ID and `requiresConsent` flag was enabled, all previously given consents will be removed. This means that all features will cease to function until new consent has been given again for the new device ID.

### Temporary Device ID

> [!WARNING]
> If you need a more complicated logic or using the SDK version 24.7.0 and below then you will need to use this method mentioned [here](#temporary-device-id-1)

You can use temporary device ID mode for keeping all requests on hold until the real device ID is set later. You can enable it by calling `enableTemporaryDeviceIDMode` on initial configuration:

**Objective-C**

```objectivec
[config enableTemporaryDeviceIDMode];
```

**Swift**

```swift
config.enableTemporaryDeviceIDMode();
```

Or by calling`enableTemporaryDeviceIDMode`any time:

**Objective-C**

```objectivec
[Countly.sharedInstance enableTemporaryDeviceIDMode];
```

**Swift**

```swift
Countly.sharedInstance().enableTemporaryDeviceIDMode()
```

As long as the SDK is in temporary device ID mode, all requests will be on hold but they will be persistently stored.

When in temporary device ID mode, method calls for presenting feedback widgets and updating remote config will be ignored.

Later, when the real device ID is set using `setID:` method, all requests which have been kept on hold until that point will start with the real device ID:

**Objective-C**

```objectivec
[Countly.sharedInstance setID:@"new_device_id"];
```

**Swift**

```swift
Countly.sharedInstance().setID("new_device_id")
```

> [!WARNING]
> **Consent Reset on Temporary Device ID Mode**
>
> If the SDK goes into Temporary Device ID mode and `requiresConsent` flag was enabled, all previously given consents will be removed. Therefore after entering the Temporary Device ID mode, you should reestablish consent again.

### Retrieving Current Device ID

You can use `deviceID`method to get current device ID:

**Objective-C**

```objectivec
[Countly.sharedInstance deviceID];
```

**Swift**

```swift
Countly.sharedInstance().deviceID()
```

It can be used for handling data export and/or removal requests as part of your app's data privacy compliance.

You can use `deviceIDType` method which returns a `CLYDeviceIDType` to get current device ID type:

**Objective-C**

```objectivec
[Countly.sharedInstance deviceIDType];
```

**Swift**

```swift
Countly.sharedInstance().deviceIDType()
```

Device ID type can be one of the following:
`CLYDeviceIDTypeCustom` : Custom device ID set by app developer.
`CLYDeviceIDTypeTemporary` : Temporary device ID.
`CLYDeviceIDTypeIDFV` : Default device ID type used by the SDK on iOS, tvOS and visionOS.
`CLYDeviceIDTypeNSUUID` : Default device ID type used by the SDK on watchOS and macOS.

### Resetting Stored Device ID

In order to handle device ID changes for logged-in and logged-out users, the device ID specified in the `CountlyConfig` object of the `deviceID` property (or the default device ID, if not specified) will be persistently stored as well as the device ID passed to the `changeDeviceIDWithMerge:` or `changeDeviceIDWithoutMerge:` method at any time upon the first app launch. By this point, until you delete and re-install the app, the Countly iOS SDK will continue to use the stored device ID and ignore the `deviceID` property. So, if you set the `deviceID` property to something different upon future app launches during development, it will have no effect. In this case, you can set the `resetStoredDeviceID` flag on the `CountlyConfig` object in order to reset the stored device ID. This will reset the initially stored device ID and the Countly iOS SDK will work as if it is the first app launch.

**Objective-C**

```objectivec
config.resetStoredDeviceID = YES;
```

**Swift**

```swift
config.resetStoredDeviceID = true
```

After you start Countly once with the `resetStoredDeviceID` flag while developing, you can remove that line. The `resetStoredDeviceID` flag is not meant for production. It is only for debugging purposes while performing development and not being able to delete and re-install the app.

## Push Notifications

Countly gives you the ability to send Push Notifications to your users using your app with the iOS SDK integration. For more information on how to best use this feature you can check [this](https://support.countly.com/hc/en-us/articles/26328315198620) article.

To make this feature work you will need to make some configurations both in your app and at your Countly server.

**First, you will need to acquire Push Notification credentials from Apple. (If you don't have them you can check** [**this**](#acquiring-credentials) **article to learn how you can do it.)**

Then you would need to upload these credentials to your Countly server. You can refer to [this](#setting-up-the-dashboard) article for learning how you can do that.

Lastly you will need to integrate and enable the feature in your SDK as explained below.

### Integration

Using Countly Push Notifications on iOS apps is pretty straightforward. First, integrate the Countly iOS SDK as usual, if you still have yet to do so.

Then, open the **Signing & Capabilities** tab of your target in Xcode. Add **Push Notifications** and **Background Modes**, and check **Remote notifications** under **Background Modes**:

![The Signing and Capabilities tab with Push Notifications added, and Remote notifications checked under Background Modes](https://support.countly.com/hc/article_attachments/32878669798172)

### Enabling Push

Now, start Countly in the `application:didFinishLaunchingWithOptions:` method of your app with the following configuration. Do not forget to specify `CLYPushNotifications` in the `features` array on the `CountlyConfig` object. Then you'll need to ask for user's permission for push notifications using the Countly `askForNotificationPermission` method at any point in the app. The Countly iOS SDK will automatically handle the rest. No need to call any other method for registering when a device token is generated, or a push notification is received.

**Objective-C**

```objectivec
#import "Countly.h"

- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary *)launchOptions
{
  //Start Countly with CLYPushNotifications feature as follows
  CountlyConfig* config = CountlyConfig.new;
  config.appKey = @"YOUR_APP_KEY";
  config.host = @"https://YOUR_COUNTLY_SERVER";
  config.features = @[CLYPushNotifications];
  //config.pushTestMode = CLYPushTestModeDevelopment;
  [Countly.sharedInstance startWithConfig:config];

  //Ask for user's permission for Push Notifications (not necessarily here)
  //You can do this later at any point in the app after starting Countly
  [Countly.sharedInstance askForNotificationPermission];

  // your code

  return YES;
}
```

**Swift**

```swift
func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplicationLaunchOptionsKey: Any]?) -> Bool
{
  //Start Countly with CLYPushNotifications feature as follows
  let config: CountlyConfig = CountlyConfig()
  config.appKey = "YOUR_APP_KEY"
  config.host = "https://YOUR_COUNTLY_SERVER"
  config.features = [CLYPushNotifications]
  //config.pushTestMode = CLYPushTestModeDevelopment
  Countly.sharedInstance().start(with: config)

  //Ask for user's permission for Push Notifications (not necessarily here)
  //You can do this later at any point in the app after starting Countly
  Countly.sharedInstance().askForNotificationPermission()

  // your code

  return true
}
```

**Note:** Ensure you code-sign your application using the **explicit Provisioning Profile** specific to your **app's bundleID** with an aps-environment key in it. You can get it from the [**iOS Provisioning Profiles**](https://developer.apple.com/account/ios/profile/landing) section of the Apple Developer website. Be advised, wildcard (*) profiles or profiles `aps-environment` key do not work with APNs, and the device can not receive a push token.

**Note:** Please make sure you **do not set** `UNUserNotificationCenter.currentNotificationCenter`'s delegate manually, as Countly iOS SDK will be acting as the delegate.

**Note:** To see how to send push notifications using the Countly Server, please check our [Push Notifications documentation](https://support.countly.com/hc/en-us/articles/26412512035484).

### Removing Push

To disable push notifications in your app and avoid App Store Connect warnings, you can define the macro "COUNTLY_EXCLUDE_PUSHNOTIFICATIONS" in your project's preprocessor macros setting. The location of this setting will vary depending on the development environment you are using.

For example, in Xcode, you can define this macro by navigating to the project settings, selecting the build target, and then selecting the "Build Settings" tab. Under the "Apple LLVM - Preprocessing" section, you will find the "Preprocessor Macros" where you can add the macro "COUNTLY_EXCLUDE_PUSHNOTIFICATIONS" to the Debug and/or Release fields. This will exclude push notifications from the build and avoid the App Store Connect warnings.

### Deep links

When you send a push notification with custom actions buttons, you can redirect users to any custom page or view in your app by specifying deep links as custom actions button URLs. To do so, you will first need to create a URL scheme (e.g. : `myapp://`) in your project.

To do so, select your app target in Xcode and open the `Info` tab. Then, open the `URL Types` section by clicking the horizontal arrow, and click the plus `+` sign there.

Enter an identifier (preferably in reverse domain format) into the `Identifier` field and enter your app's URL scheme (without `://`part) into the `URL Schemes` field. Optionally, you can set an `Icon`. You can leave the `Role` field as whatever its default value is. When you are done, you can confirm that your new URL scheme has been added to your app's `Info.plist` file.

![The URL Types section on the Info tab with com.example.myapp as the identifier and myapp as the URL scheme](https://support.countly.com/hc/article_attachments/32878707191452)

After setting up the URL scheme, you should add the `application:openURL:options:` method to your app delegate:

**Objective-C**

```objectivec
- (BOOL)application:(UIApplication *)app openURL:(NSURL *)url options:(NSDictionary<UIApplicationOpenURLOptionsKey, id> *)options
{
  //handle URL here to navigate to custom views

  return YES;
}
```

**Swift**

```swift
func application(_ app: UIApplication, open url: URL, options: [UIApplicationOpenURLOptionsKey : Any] = [:]) -> Bool
{
  //handle URL here to navigate to custom views

  return true
}
```

If your app's deployment target is lower than iOS9, you should add the `application:openURL:sourceApplication:annotation:` method instead:

**Objective-C**

```objectivec
- (BOOL)application:(UIApplication *)application openURL:(NSURL *)url sourceApplication:(nullable NSString *)sourceApplication annotation:(id)annotation
{
  //handle URL here to navigate to custom views

  return YES;
}
```

**Swift**

```swift
func application(_ application: UIApplication, open url: URL, sourceApplication: String?, annotation: Any) -> Bool
{
  //handle URL here to navigate to custom views

  return true
}
```

Then in this method, you can check the passed `url` for custom view navigation using the`scheme` and `host` properties. For example, if you set the custom action button URLs as `countly://productA` and `countly://productB`, you can use something similar to this snippet:

**Objective-C**

```objectivec
if ([url.scheme isEqualToString: @"countly"])
{
  if ([url.host isEqualToString: @"productA"])
  {
    // present view controller for Product A;
  }
  else if ([url.host isEqualToString: @"productB"])
  {
    // present view controller for Product B;
  }

 // or you can use host property directly
}
```

**Swift**

```swift
if (url.scheme == "countly")
{
  if (url.host == "productA")
  {
    // present view controller for Product A;
  }
  else if (url.host == "productB")
  {
    // present view controller for Product B;
  }

  // or you can use host property directly
}
```

When users tap on the custom action buttons, the Countly iOS SDK will open the specified URLs with your app's scheme. Following this, the related method you added to your app's delegate will be called.

### Rich Media

Rich push notifications allow you to send image, video, or audio attachments as well as customized action buttons on iOS10+. You will need to set up the Notification Service Extension to use it.

In Xcode, go to **File > New > Target** and add a **Notification Service Extension** target.

Use the `Product Name` field of the Notification Service Extension target as you wish (for example: CountlyNSE) and ensure the `Team` is also selected.

**Note:** If Xcode asks a question about activating the scheme for a newly added Notification Service Extension target, you can select `Cancel`.

![The Notification Service Extension template selected for a new target, then the options with CountlyNSE as the product name and a team selected](https://support.countly.com/hc/article_attachments/32878700480156)

Under the `Build Phases` > `Compile Sources` section of a newly added extension target, click the`+` sign.

Select `CountlyNotificationService.m` from the list.

**Note:** If you cannot see the `CountlyNotificationService.m` file because you are using CocoaPods or Carthage for integration, please locate it yourself (probably under the `Pods` folder) and add it to your project manually.

With Swift Package Manager, the file is not in the list either. Download `CountlyNotificationService.h` and `CountlyNotificationService.m` from the [Countly iOS SDK repository](https://github.com/Countly/countly-sdk-ios), from the tag of the version you use, and add both files to the extension target.

![Compile Sources of the CountlyNSE target with CountlyNotificationService.m added with the plus button](https://support.countly.com/hc/article_attachments/32878706761372)

Then find the `NotificationService.m` file (`NotificationService.swift` in Swift projects) in the extension target. It is a default template file added automatically by Xcode. Import `CountlyNotificationService.h` inside this file.

**Objective-C**

```objectivec
#import "CountlyNotificationService.h"
```

**Swift**

```swift
// No need to import files for Swift projects
```

Then add the following line at the end of the `didReceiveNotificationRequest:withContentHandler:` method as shown below:

**Objective-C**

```objectivec
- (void)didReceiveNotificationRequest:(UNNotificationRequest *)request withContentHandler:(void (^)(UNNotificationContent * _Nonnull))contentHandler
{
  self.contentHandler = contentHandler;
  self.bestAttemptContent = [request.content mutableCopy];

  //delete existing template code, and add this line
  [CountlyNotificationService didReceiveNotificationRequest:request withContentHandler:contentHandler];
}
```

**Swift**

```swift
override func didReceive(_ request: UNNotificationRequest, withContentHandler contentHandler: @escaping (UNNotificationContent) -> Void)
{
  self.contentHandler = contentHandler
  bestAttemptContent = (request.content.mutableCopy() as? UNMutableNotificationContent)

  //delete existing template code, and add this line
  CountlyNotificationService.didReceive(request, withContentHandler: contentHandler);
}
```

**Note:** Please ensure you also configure the `App Transport Security` setting in the extension's `Info.plist` file just as with the main application. Otherwise, media attachments from non-https sources cannot be loaded.

**Note:** Please ensure you check that the `Deployment Target` version of the extension target is `10`, not 10.3 (or whatever minor version Xcode set automatically). Otherwise, users running iOS versions lower than the `Deployment Target` value will not be able to get rich push notifications.

### Provisional Permission for Push Notifications (iOS 12+ only)

iOS12 has a new feature called Provisional Permission for push notifications, and it is granted by default for all users. Without showing the notification permission dialog and without requiring users to accept anything, it allows you to send notifications to the users.

However, these notifications vary slightly, they do not actually notify the users. There are no alerts, no banners, no sounds, no badges. Nothing informing the users at the moment of notification delivery. Instead, these notifications go directly to the Notification Center and they silently pile up in the list. Only when the user goes to the Notification Center and checks the list, the user becomes aware of them.

To utilize Provisional Permission for push notifications (while requesting for notification permission types), you pass a new type, called `UNAuthorizationOptionProvisional`.

**Objective-C**

```objectivec
UNAuthorizationOptions authorizationOptions = UNAuthorizationOptionProvisional;

[Countly.sharedInstance askForNotificationPermissionWithOptions:authorizationOptions completionHandler:^(BOOL granted, NSError *error)
{
  NSLog(@"granted: %d", granted);
  NSLog(@"error: %@", error);
}];
```

**Swift**

```swift
let authorizationOptions : UNAuthorizationOptions = [.provisional]

Countly.sharedInstance().askForNotificationPermission(options: authorizationOptions, completionHandler:
{ (granted : Bool, error : Error?) in
  print("granted: \(granted)")
  print("error: \(error)")
})
```

If this is the only notification permission type for which you ask, there will be no permission dialog and it will be granted by default. Then, later on, the Notification Center users can swipe on these provisional notifications and cancel the provisional permission anytime they please. The notification permission level then changes to the `UNAuthorizationStatusDenied` from the `UNAuthorizationStatusProvisional` state. This functions is a kind of opt-out.

### How Push Notifications Work in Countly

When a push notification is received, the Countly iOS SDK handles everything automatically.

First, it checks if the notification payload has the Countly specific dictionary (`c` key) and the notification ID inside it (`i`key). If the Countly specific dictionary is present, it processes the notification. Otherwise, it does nothing. In both cases, the Countly iOS SDK forwards the notification to the default application delegate implementation for manual handling.

The processing of the notification payload depends on the application’s status (background or foreground) at the time of notification reception, and the notification payload's content.

If there is a media attachment or custom action buttons, the Notification Service Extension handles everything automatically. Users can view these notifications via their device’s 3D Touch or by swiping up on older devices.

When the app is not in the foreground, it waits for the user's interaction (e.g. tapping the actual notification or one of the custom action buttons). After the user's interaction, it automatically records the action, with the index of the button if the user tapped a custom action button, and opens the URL specified for that action.

When the app is in the foreground, the SDK shows the notification as a banner. To turn this off, set `doNotShowAlertForNotifications` on the `CountlyConfig` object.

This chart shows the flow:

![A notification sent by Countly gets its media and buttons from the service extension, is shown by iOS or as a banner by the SDK, and the SDK records the tap and opens the link. Other notifications go to your app](https://support.countly.com/hc/article_attachments/32878669915676)

### Advanced Setup

#### Test Mode

For Development builds (where the project is code signed with an iOS Development Provisioning Profile), you should set `pushTestMode`as `CLYPushTestModeDevelopment`on `CountlyConfig` object.

**Objective-C**

```objectivec
config.pushTestMode = CLYPushTestModeDevelopment;
```

**Swift**

```swift
config.pushTestMode = CLYPushTestModeDevelopment
```

For TestFlight or AdHoc Distribution builds (where the project is code signed with an iOS Distribution Provisioning Profile), you should set `pushTestMode`as `CLYPushTestModeTestFlightOrAdHoc`on `CountlyConfig` object.

**Objective-C**

```objectivec
config.pushTestMode = CLYPushTestModeTestFlightOrAdHoc;
```

**Swift**

```swift
config.pushTestMode = CLYPushTestModeTestFlightOrAdHoc
```

So, you can send test push notifications to test devices on Countly Server Create Message screen.

**Note:** For App Store production builds, no need to set `pushTestMode`on `CountlyConfig` object at all.

#### Disabling Alerts Shown by Notifications

To disable messages from automatically being shown by the `CLYPushNotifications` feature while the app is in the foreground, you can set the `doNotShowAlertForNotifications` flag on the `CountlyConfig` object. If set, no message will be displayed by using the default system UI in the app, but push-open events will be recorded automatically.

**Objective-C**

```objectivec
config.doNotShowAlertForNotifications = YES;
```

**Swift**

```swift
config.doNotShowAlertForNotifications = true
```

#### Manually Handling Notifications

If you would like to do additional custom work when a push notification is received, all you need to do is implement the default push-related methods in your application delegate (e.g. `AppDelegate.m`). After finishing its internal work, the Countly iOS SDK will push forward the related method calls to the default implementations on the application delegate.

Please ensure you **do not set** the`UNUserNotificationCenter.currentNotificationCenter`'s delegate manually, as the Countly iOS SDK will be acting as the delegate. All you need to do is directly add the`UNUserNotificationCenterDelegate` methods to your application delegate class.

Inside the push notification `userInfo`dictionary you can find all the necessary information under the Countly Payload dictionary specified by the `c` (`kCountlyPNKeyCountlyPayload`) key. The array of the custom action buttons is specified by the`b` (`kCountlyPNKeyButtons`) key here, and each custom action button's title and action URL is specified by the`t` (`kCountlyPNKeyActionButtonTitle`) and `l` (`kCountlyPNKeyActionButtonURL`) keys, respectively. Here is an example of the Countly Push Notification Payload:

```json
{
  "aps":
  {
    "alert": "this is notification text",
    //or     {"title": "title string", "body": "message string"}, //if title is set separately
        "sound": "sound_name", //if sound is set
        "badge": 123, //if badge is set
        "content-available": 1, //if data only flag is set
        "mutable-content": 1, //if buttons or media attachment is set
  },

  "c":
  {
    "i": "100001", //notification ID
    "l": "https://example.com/defaultlink", //if default link is set
        "a": "https://rich.media.url.jpg", //if media attachment is  set
    "b": //if buttons is set
    [
      {
        "t": "Custom Action Button Title 1", //button title
        "l": "https://example.com/test1", //button link
      },
      {
        "t": "Custom Action Button Title 2",
        "l": "https://example.com/test2",
      },
    ],
  },

  //any other custom data if set
}
```

You can create your own custom UI to display notification messages and custom action buttons according to your needs, along with URLs to redirect users when action is taken. Once users take action by clicking your custom buttons, you will need to manually report this event using this method:

**Objective-C**

```objectivec
NSDictionary* userInfo;     // notification dictionary
NSInteger buttonIndex = 1;  // clicked button index
                            // 1 for first action button
                            // 2 for second action button
                            // 0 for default action
[Countly.sharedInstance recordActionForNotification:userInfo clickedButtonIndex:buttonIndex];
```

**Swift**

```swift
let userInfo : Dictionary<String, AnyObject> = Dictionary() // notification dictionary
let buttonIndex : Int = 1  // clicked button index
                           // 1 for first action button
                           // 2 for second action button
                           // 0 for default action

Countly.sharedInstance().recordAction(forNotification:userInfo, clickedButtonIndex:buttonIndex)
```

#### Always Sending Push Tokens

Thanks to iOS’ Remote Notification Background Mode, silent push notifications can be sent to users who have not given notification permission. However, the Countly iOS SDK does not send push tokens to the server by default from users who have not given permission for notifications. You can change this by setting the `sendPushTokenAlways` flag on the `CountlyConfig` object. If set, push tokens from all users, regardless of their notification permission status, will be sent to the Countly Server and these users will be listed as possible recipients on the **Create Message** screen of the Countly Dashboard. Be advised; these users can not be notified by an alert, sound, or badge. This is useful only for sending data via silent notifications.

**Objective-C**

```objectivec
config.sendPushTokenAlways = YES;
```

**Swift**

```swift
config.sendPushTokenAlways = true
```

#### Notification Permission with Preferred Types and Callback

As asking for users’ permission for push notifications differ by iOS versions, the Countly iOS SDK has a one-liner convenience method, `askForNotificationPermission`, which does this for both iOS10 and older versions. It simply asks for a user's permission for all available notification types. However, if you need to specify which notification types your app will use (alert, badge, sound) or if you need a callback to see a user's response to the permission dialog, you can use the`askForNotificationPermissionWithOptions:completionHandler:` method.

**Objective-C**

```objectivec
UNAuthorizationOptions authorizationOptions = UNAuthorizationOptionBadge | UNAuthorizationOptionSound | UNAuthorizationOptionAlert;

[Countly.sharedInstance askForNotificationPermissionWithOptions:authorizationOptions completionHandler:^(BOOL granted, NSError *error)
{
  NSLog(@"granted: %d", granted);
  NSLog(@"error: %@", error);
}];
```

**Swift**

```swift
let authorizationOptions : UNAuthorizationOptions = [.badge, .alert, .sound]

Countly.sharedInstance().askForNotificationPermission(options: authorizationOptions, completionHandler:
{ (granted : Bool, error : Error?) in
  print("granted: \(granted)")
  print("error: \(error)")
})
```

#### Custom Alert Sounds

The playing of notification sounds is handled by iOS, so all limitations would also be dictated by it. At the time of writing, audio data formats supported by iOS are: Linear PCM, MA4 (IMA/ADPCM), µLaw, aLaw. And that data needs to be packaged in aiff, wav, or caf file formats.

More information can be found [here](https://developer.apple.com/library/archive/documentation/NetworkingInternet/Conceptual/RemoteNotificationsPG/SupportingNotificationsinYourApp.html#//apple_ref/doc/uid/TP40008194-CH4-SW1) under "Preparing Custom Alert Sounds" section.

You have to add that audio file to your application target. If you have added an audio file called "exampleSound.wav" to your project, when sending a push notification, you should enter "exampleSound.wav" inside the "Send sound" field on Countly Server push notifications dashboard.

#### macOS launchNotification

`launchNotification` property on initial configuration needs to be set in `applicationDidFinishLaunching:` method of macOS apps that use `CLYPushNotifications` feature, in order to handle app launches by push notification click.

**Objective-C**

```objectivec
config.launchNotification = notification;
```

**Swift**

```swift
config.launchNotification = notification
```

### Setting up Credentials

#### **Acquiring Credentials**

**There are two ways you can acquire Push Notification credentials from Apple:**

- APNs Auth Key (preferred method)
- Universal (Sandbox + Production) Certificate

##### Getting an APNs Auth Key

APNs Auth Key is the preferred authentication method on APNs for a number of reasons, including less issues faced during configuration and the fact that it can reuse the same connection with multiple apps.

To create the key on the Apple Developer website:

1. Go to [Keys](https://developer.apple.com/account/resources/authkeys/list) in **Certificates, Identifiers & Profiles**, and click the add button (+).
2. Enter a name for the key, and select the checkbox next to **Apple Push Notifications service (APNs)**.
3. Click **Configure** next to it, and choose the environment and the type of the key. A **Team Scoped** key is not limited to certain apps.
4. Click **Continue**, review the key, then click **Confirm**.

Then download your key and store it in a safe place, you won't be able to download it again.
You'll also need some identifiers to upload a key file to Countly:

- `Key ID` (filled automatically if you kept the original Auth Key filename, otherwise visible on the key details panel)
- `Team ID` (see [Membership](https://developer.apple.com/account/#/membership/) section)
- `Bundle ID` (see [App IDs](https://developer.apple.com/account/ios/identifier/bundle) section)

##### Getting APNs Universal (Sandbox + Production) Certificate

Please go to the **Certificates** section on the [**Certificates, Identifiers & Profiles**](https://developer.apple.com/account/ios/certificate/) page on the Apple Developer website. Click the plus sign and select the **Apple Push Notification service SSL (Sandbox & Production)** type. Follow the instructions. Once you are done, download it and double click to add it to your Keychain.

Next, you'll need to export your push certificate into **p12** format. Please open the **Keychain Access** app, select the **login** keychain, and the **My Certificates** category. Search for your app ID and find the certificate starting with the **Apple Push Services**. Select both the certificate and its private key as shown in the screenshot below. Right click and choose **Export 2 items...** and save it. You're free to name the p12 file as you wish and to set up a passphrase or leave it empty.

![Keychain Access with the login keychain and My Certificates open, the Apple Push Services certificate and its private key selected, and Export 2 items in the menu](https://support.countly.com/hc/article_attachments/32878700326556)

#### Setting up the Dashboard

Once you’ve downloaded **your Auth Key** or exported **your certificate**, you will need to upload it to your Countly Server:

Go to **Management > Applications** and select your app. Under **App settings**, open **Push Notifications**, fill in the fields under **iOS settings**, then select **Save changes**.

Go to **Manage > General > Projects**, select your project, and open **Push Settings**. Select **Configure** next to **iOS**, fill in the fields, then select **Save credentials**.

![The fields for an Auth key are the key file, Key ID, Team ID and Bundle ID. The fields for a certificate are the certificate file and its password](https://support.countly.com/hc/article_attachments/32878669858460)

Countly will check the validity of the credentials by initiating a test connection to the APNs.

## User Location

> [!NOTE]
> **Enterprise Edition Feature**
>
> This feature is only available with an [Enterprise Edition](https://countly.com/enterprise) and built-in [Flex](https://countly.com/flex).

### Setting Location

Countly allows you to send GeoLocation-based push notifications to your users. By default, the Countly Server uses the GeoIP database to deduce a user's location. However, if your app has a better mean of detecting location, you can send this information to the Countly Server by using the initial configuration properties or relevant methods.

Initial configuration properties can be set on the `CountlyConfig` object to be sent upon SDK initialization. These include:

- `location`: a CLLocationCoordinate2D struct specifying latitude and longitude
- `ISOCountryCode` an NSString in ISO 3166-1 alpha-2 format country code
- `city` an NSString specifying city name
- `IP` an NSString specifying an IP address in IPv4 or IPv6 format

**Objective-C**

```objectivec
config.location = (CLLocationCoordinate2D){35.6895,139.6917};

config.city = @"Tokyo";

config.ISOCountryCode = @"JP";

config.IP = @"255.255.255.255";
```

**Swift**

```swift
config.location = CLLocationCoordinate2D(latitude:35.6895, longitude: 139.6917)

config.city = "Tokyo"

config.isoCountryCode = "JP"

config.ip = "255.255.255.255"
```

GeoLocation info recording methods can also be called at any time after the Countly iOS SDK has started. Values recorded using these methods will override the values specified upon initial configuration.

**Objective-C**

```objectivec
[Countly.sharedInstance recordLocation:(CLLocationCoordinate2D){35.6895,139.6917} city:@"Tokyo" ISOCountryCode:@"JP" IP:@"255.255.255.255"];
```

**Swift**

```swift
Countly.sharedInstance().recordLocation(CLLocationCoordinate2D(latitude:33.6895, longitude:139.6917), city:"Tokyo", ISOCountryCode:"JP", IP:"255.255.255.255");
```

Preferably you should use either location coordinate or city and country code pair.

### Disabling Location

Also during init, you can disable location:

**Objective-C**

```objectivec
config.disableLocation = YES;
```

**Swift**

```swift
config.disableLocation = true
```

GeoLocation info can also be disabled after init:

**Objective-C**

```objectivec
[Countly.sharedInstance disableLocationInfo];
```

**Swift**

```swift
Countly.sharedInstance().disableLocationInfo()
```

Once disabled, you can re-enable GeoLocation info by calling the `recordLocation:` method.

## Remote Config

Remote config allows you to modify how your app functions or looks by requesting key-value pairs from your Countly server. The returned values may be modified based on the user properties. For more details, please see the [Remote Config documentation](https://support.countly.com/hc/en-us/articles/9895605514009).

Once downloaded, Remote config values will be saved persistently and available on your device between app restarts unless they are erased.

The two ways of acquiring remote config data are enabling automatic download triggers or manual requests.

If a full download of remote config values is performed, the previous list of values is replaced with the new one. If a partial download is performed, only the retrieved keys are updated, and values that are not part of that download stay as they were. A previously valid key may return no value after a full download.

### Downloading Values

#### Automatic Remote Config Triggers

Automatic remote config triggers have been turned off by default; therefore, no remote config values will be requested without developer intervention.

The automatic download triggers that would trigger a full value download are:

- when the SDK has finished initializing
- after the device ID is changed without merging
- when user gets out of temp ID mode
- when 'remote-config' consent is given after it had been removed before (if consents are enabled)

To enable the automatic triggers, you have to call `enableRemoteConfigAutomaticTriggers` on the configuration object you will provide during init.

**Objective-C**

```objectivec
config.enableRemoteConfigAutomaticTriggers = YES;
```

**Swift**

```swift
config.enableRemoteConfigAutomaticTriggers = true
```

Another thing you can do is to enable value caching with the `enableRemoteConfigValueCaching` flag. If all values were not updated, you would have metadata indicating if a value belongs to the old or current user.

**Objective-C**

```objectivec
config.enableRemoteConfigValueCaching = YES;
```

**Swift**

```swift
config.enableRemoteConfigValueCaching = true
```

#### Manual Calls

There are three ways to trigger remote config value download manually:

- Manually downloading all keys
- Manually downloading specific keys
- Manually downloading, omitting (everything except) keys.

Each of these calls also has an optional parameter that you can provide a RCDownloadCallback to, which would be triggered when the download attempt has finished.

`downloadKeys` is the same as the automatically triggered update - it replaces all stored values with the ones from the server (all locally stored values are deleted and replaced with new ones).

**Objective-C**

```objectivec
[Countly.sharedInstance.remoteConfig downloadKeys:^(CLYRequestResult _Nonnull response, NSError * _Nonnull error, BOOL fullValueUpdate, NSDictionary<NSString *,CountlyRCData *> * _Nonnull downloadedValues) {
   //...
}];
```

**Swift**

```swift
Countly.sharedInstance().remoteConfig().downloadKeys { response, error, fullValueUpdate, downloadedValues in
   //...
}
```

Or you might only want to update specific key values. To do so, you will need to call `downloadSpecificKeys` to downloads new values for the wanted keys. Those are provided with a String array.

**Objective-C**

```objectivec
[Countly.sharedInstance.remoteConfig downloadSpecificKeys:NSArray *keys completionHandler:^(CLYRequestResult _Nonnull response, NSError * _Nonnull error, BOOL fullValueUpdate, NSDictionary<NSString *,CountlyRCData *> * _Nonnull downloadedValues) {
   //...
}];
```

**Swift**

```swift
Countly.sharedInstance().remoteConfig().downloadSpecificKeys(keys, completionHandler: { response, error, fullValueUpdate, downloadedValues in
   //...
})
```

Or you might want to update all the values except a few defined keys. To do so, call `downloadOmittingKeys` would update all values except the provided keys. The keys are provided with a String array.

**Objective-C**

```objectivec
[Countly.sharedInstance.remoteConfig downloadOmittingKeys:NSArray *omitKeys completionHandler:^(CLYRequestResult _Nonnull response, NSError * _Nonnull error, BOOL fullValueUpdate, NSDictionary<NSString *,CountlyRCData *> * _Nonnull downloadedValues) {
   //...
}];
```

**Swift**

```swift
Countly.sharedInstance.remoteConfig.downloadOmittingKeys(omitKeys, completionHandler: { response, error, fullValueUpdate, downloadedValues in
   //...
})
```

When making requests with an "inclusion" or "exclusion" array, if those arrays are empty or null, they will function the same as an update all request and will update all the values. This means it will also erase all keys not returned by the server.

### Accessing Values

To get a stored value, call `getValue` with the specified key. This returns an CountlyRCData object that contains the value of the key and the metadata about that value's owner. If value in CountlyRCData was `null` then no value was found or the value was `null`.

**Objective-C**

```objectivec
id value_1 = [Countly.sharedInstance.remoteConfig getValue:@"key_1"].value;
id value_2 = [Countly.sharedInstance.remoteConfig getValue:@"key_2"].value;
id value_3 = [Countly.sharedInstance.remoteConfig getValue:@"key_3"].value;
id value_4 = [Countly.sharedInstance.remoteConfig getValue:@"key_4"].value;

int intValue = [value_1 isKindOfClass:[NSNumber class]] ? [(NSNumber *)value_1 intValue] : 0;
double doubleValue = [value_2 isKindOfClass:[NSNumber class]] ? [(NSNumber *)value_2 doubleValue] : 0.0;
NSArray *jArray = [value_3 isKindOfClass:[NSArray class]] ? (NSArray*)value_3 : @[];
NSDictionary *jObj = [value_4 isKindOfClass:[NSDictionary class]] ? (NSDictionary*)value_4 : @{};
```

**Swift**

```swift
let value_1 = Countly.sharedInstance().remoteConfig().getValue("key_1")?.value
let value_2 = Countly.sharedInstance().remoteConfig().getValue("key_2")?.value
let value_3 = Countly.sharedInstance().remoteConfig().getValue("key_3")?.value
let value_4 = Countly.sharedInstance().remoteConfig().getValue("key_4")?.value

let intValue = value_1 as? Int ?? 0
let doubleValue = value_2 as? Double ?? 0.0
let jArray = value_3 as? [Any] ?? []
let jObj = value_4 as? [String: Any] ?? [:]
```

If you want to get all values together you can use `getAllValues` which returns an NSDictionary\<NSString *, CountlyRCData*>. The SDK does not know the returned value type, so, it will return the `Any`. The developer then needs to cast it to the appropriate type. The returned values may also be `JSONArray`, `JSONObject`, or just a simple value, such as `NSNumber`.

**Objective-C**

```objectivec
NSDictionary<NSString*, CountlyRCData*> *allValues = [Countly.sharedInstance.remoteConfig getAllValues];

int intValue = [(NSNumber *)allValues[@"key_1"] intValue];
double doubleValue = [(NSNumber *)allValues[@"key_2"] doubleValue];
NSArray*jArray = (NSArray *)allValues[@"key_3"];
NSDictionary*jObj = (NSDictionary *)allValues[@"key_4"];
```

**Swift**

```swift
let allValues = Countly.sharedInstance().remoteConfig().getAllValues()

let intValue = (allValues["key_1"] as? NSNumber)?.intValue ?? 0
let doubleValue = (allValues["key_2"] as? NSNumber)?.doubleValue ?? 0.0
let jArray = allValues["key_3"] as? [Any] ?? []
let jObj = allValues["key_4"] as? [String: Any] ?? [:]
```

CountlyRCData object has two keys: value (Any) and isCurrentUsersData (Bool). Value holds the data sent from the server for the key that the CountlyRCData object belongs to. The isCurrentUsersData is only false when there was a device ID change, but somehow (or intentionally) a remote config value was not updated.

**Objective-C**

```objectivec
@interface CountlyRCData : NSObject

@property (nonatomic) id value;
@property (nonatomic) BOOL isCurrentUsersData;

@end
```

**Swift**

```swift
class CountlyRCData {
  var value: Any
  var isCurrentUsersData: Bool
}
```

### Clearing Stored Values

At some point, you might like to erase all the values downloaded from the server. You will need to call one function to do so.

**Objective-C**

```objectivec
[Countly.sharedInstance.remoteConfig clearAll];
```

**Swift**

```swift
Countly.sharedInstance().remoteConfig().clearAll()
```

### Global Download Callbacks

Also, you may provide callback functions to be informed when the request is finished with `remoteConfigRegisterGlobalCallback`method during SDK initialization:

**Objective-C**

```objectivec
[config remoteConfigRegisterGlobalCallback:^(CLYRequestResult _Nonnull response, NSError * _Nonnull error, BOOL fullValueUpdate, NSDictionary<NSString *,CountlyRCData *> * _Nonnull downloadedValues) {
    // ...
}]
```

**Swift**

```swift
config.remoteConfigRegisterGlobalCallback { response, error, fullValueUpdate, downloadedValues in
    // ...
}
```

RCDownloadCallback is called when the remote config download request is finished, and it would have the following parameters:

- `response`: CLYRequestResult Enum (either CLYResponseError, CLYResponseSuccess or CLYResponseNetworkIssue)
- `error`: NSError (error message. "null" if there is no error)
- `fullValueUpdate`: BOOL ("true" - all values updated, "false" - a subset of values updated)
- `downloadedValues`: NSDictionary\<NSString *,CountlyRCData*> (the whole downloaded remote config values)

**Objective-C**

```objectivec
typedef void (^RCDownloadCallback)(CLYRequestResult response, NSError *_Nullable error, BOOL fullValueUpdate, NSDictionary<NSString*, CountlyRCData *>* downloadedValues);
```

**Swift**

```swift
typealias RCDownloadCallback = (CLYRequestResult, Error?, Bool, [String: CountlyRCData]?) -> Void
```

`downloadedValues` would be the downloaded remote config data where the keys are remote config keys, and their value is stored in CountlyRCData class with metadata showing to which user data belongs. The data owner will always be the current user if caching is not enabled.

You can also register (or remove) RCDownloadCallbacks to do different things after the SDK initialization. You can register callbacks multiple times:

**Objective-C**

```objectivec
// register a callback
[Countly.sharedInstance.remoteConfig registerDownloadCallback:^(CLYRequestResult _Nonnull response, NSError *_Nonnull error, BOOL fullValueUpdate, NSDictionary<NSString *,CountlyRCData*> * _Nonnull downloadedValues) {
   //...
}];

// remove a callback
[Countly.sharedInstance.remoteConfig removeDownloadCallback:^(CLYRequestResult _Nonnull response, NSError *_Nonnull error, BOOL fullValueUpdate, NSDictionary<NSString *,CountlyRCData*> * _Nonnull downloadedValues) {
   //...
}];
```

**Swift**

```swift
// register a callback
Countly.sharedInstance().remoteConfig().removeDownloadCallback{ response, error, fullValueUpdate, downloadedValues in
   //...
}

// remove a callback
Countly.sharedInstance().remoteConfig().removeDownloadCallback{ response, error, fullValueUpdate, downloadedValues in
   //...
}
```

### A/B Testing

You can enroll your users into into A/B tests for certain keys or remove them from some or all existing A/B tests available.

#### Enrollment on Download

You can enroll to available experiments when downloading the Remote Config values automatically. To do this you should call `enrollABOnRCDownload` method on the configuration object you pass for the initialization:

```objectivec
config.enrollABOnRCDownload= YES;
```

#### Enrollment on Access

You can also enroll to A/B tests while getting RC values from storage. You can use `getValueAndEnroll` while getting a single value and `getAllValuesAndEnroll` while getting all values to enroll to the keys that exist. If no value was stored for those keys these functions would not enroll the user. Both of these functions works the same way with their non-enrolling variants, namely; `getValue` and `getAllValues`.

#### Enrollment on Action

To enroll a user into the A/B tests for the given keys you use the following method:

**Objective-C**

```objectivec
[Countly.sharedInstance.remoteConfig enrollIntoABTestsForKeys:NSArray *keys];
```

**Swift**

```swift
Countly.sharedInstance().remoteConfig().enrollIntoABTests(forKeys: keys as [String])
```

Here the keys array is the mandatory parameter for this method to work.

#### Exiting A/B Tests

If you want to remove users from A/B tests of certain keys you can use the following function:

**Objective-C**

```objectivec
[Countly.sharedInstance.remoteConfig exitABTestsForKeys:NSArray *keys];
```

**Swift**

```swift
Countly.sharedInstance().remoteConfig().exitABTests(forKeys: keys as [String])
```

Here if no keys are provided it would remove the user from all A/B tests instead.

## User Feedback

There are two ways to receive user feedback: the Star Rating Dialog and the Feedback Widgets (Survey, NPS, Rating).

The Star Rating Dialog allows users to give feedback as a rating from 1 to 5. Feedback Widgets allow for even more textual feedback from users.

### Star Rating Dialog

Optionally, you can set the Countly iOS SDK to automatically ask users for a 1 to 5-star rating, depending on the app launch count for each version. To do so, you will need to set the `starRatingSessionCount` property on the `CountlyConfig` object. When the total number of sessions reaches the `starRatingSessionCount`, an alert view asking for a 1 to 5-star rating will be displayed automatically, once for each new version of the app.

![](https://archive.count.ly/images/guide/0df53f4-rating-detail-white.png)

**Objective-C**

```objectivec
config.starRatingSessionCount = 10;
```

**Swift**

```swift
config.starRatingSessionCount = 10
```

If you would like the star-rating dialog to only be displayed once per app lifetime, instead of for each new version, you can set the `starRatingDisableAskingForEachAppVersion` flag on the `CountlyConfig` object.

**Objective-C**

```objectivec
config.starRatingDisableAskingForEachAppVersion = YES;
```

**Swift**

```swift
config.starRatingDisableAskingForEachAppVersion = true
```

Additionally, you can customize the star-rating dialog message using the `starRatingMessage` property on the `CountlyConfig`object. If you do not explicitly specify this property, the message will read, "*How would you rate the app?*" or a corresponding localized version depending on the device language. Currently supported localizations: English, Turkish, Japanese, Chinese, Russian, Czech, Latvian, and Bengali.

**Objective-C**

```objectivec
config.starRatingMessage = @"Please rate our app?";
```

**Swift**

```swift
config.starRatingMessage = "Please rate our app?"
```

Additionally, you can set the `starRatingCompletion`block property on the `CountlyConfig`object to be executed after the star-rating dialog has been automatically shown. The completion block has a single NSInteger parameter that indicates the 1 to 5-star rating given by the user. If the user dismissed the dialog without giving a rating, the value for this rating will be 0, and it will not be reported to the server.

**Objective-C**

```objectivec
config.starRatingCompletion = ^(NSInteger rating)
{
  NSLog(@"rating %d",(int)rating);
};
```

**Swift**

```swift
config.starRatingCompletion = { (rating : Int) in print("rating \(rating)") }
```

Additionally, you can use the `askForStarRating:` method to ask for a star rating anytime you would like. It displays the 1 to 5-star rating dialog manually and executes the completion block after the user's action. The completion block takes a single NSInteger parameter that indicates the 1 to 5-star rating given by the user. If the user dismissed the dialog without giving a rating, the value for this rating will be 0, and it will not be reported to the server. Manually asking for a star rating does not affect the automatically requested nature of the star rating.

**Objective-C**

```objectivec
[Countly.sharedInstance askForStarRating:^(NSInteger rating)
{
  NSLog(@"rating %li",(long)rating);
}];
```

**Swift**

```swift
Countly.sharedInstance().ask(forStarRating:{ (rating : Int) in print("rating \(rating)") })
```

### Feedback Widget

> [!NOTE]
> Feedback Widgets is a [Countly Enterprise](https://countly.com/enterprise) plugin.

It is possible to display 3 kinds of feedback widgets: [NPS](https://support.countly.com/hc/en-us/articles/4652903481753#h_01HAY62C2QB9K7CRDJ90DSDM0D) (Countly 26.01 and earlier) [NPS](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later), [Survey](https://support.countly.com/hc/en-us/articles/4652903481753#h_01HAY62C2Q965ZDAK31TJ6QDRY) (Countly 26.01 and earlier) [Survey](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later) and [Rating](https://support.countly.com/hc/en-us/articles/4652903481753#h_01HAY62C2R4S05V7WJC5DEVM0N) (Countly 26.01 and earlier) [Rating](https://support.countly.com/hc/en-us/articles/30535855337756) (Countly 27.0 and later). All widgets are shown as webviews and should be approached using the same methods.

For more detailed information about Feedback Widgets, you can refer to [here](https://support.countly.com/hc/en-us/articles/4652903481753) (Countly 26.01 and earlier) [here](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later).

> [!WARNING]
> Before any feedback widget can be shown, you need to create them in your Countly dashboard.

After you have created widgets on your dashboard, you can reach the methods to show them from the feedback interface of your Countly instance:

**Objective-C**

```objectivec
[Countly.sharedInstance feedback];
```

**Swift**

```swift
Countly.sharedInstance().feedback()
```

You can display a random active widget for the widget type you want with one of these methods:

**Objective-C**

```objectivec
[presentNPS]
[presentSurvey]
[presentRating]
// Example:
[Countly.sharedInstance.feedback presentNPS];
```

**Swift**

```swift
.presentNPS()
.presentSurvey()
.presentRating()
// Example:
Countly.sharedInstance().feedback().presentNPS()
```

If you want to show a specific widget according to its name, ID or one of its tags then you can use these methods:

If an empty nameIDorTag is provided it will show the first feedback widget by its type.

If you need to know when the widget is appeared or closed you can use these methods to provide a callback which will be called when the widget appeared/closes:

`widgetState` enum has two values `WIDGET_APPEARED` and `WIDGET_CLOSED`, on the basis of widget state you know about whether widget is appeared or closed.

For more in-depth information on retrieving feedback widgets, understanding object structures, or presenting them yourself, please refer to the following [resource](https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-concepts#h_01HABT18WTFWFNKVPJJ6G6DEM4).

#### Manual Reporting

Optionally you can fetch feedback widget data and create your own UI using:

**Objective-C**

```objectivec
[Countly.sharedInstance.feedback getAvailableFeedbackWidgets:^(NSArray * feedbackWidgets, NSError * error)
{
  if (error)
  {
    NSLog(@"Getting widgets list failed. Error: %@", error);
  }
  else
  {
    CountlyFeedbackWidget * aFeedbackWidget = feedbackWidgets.firstObject; //assuming we want to display the first one in the list
    [aFeedbackWidget getWidgetData:^(NSDictionary * widgetData, NSError * error)
    {
      if (error)
      {
        NSLog(@"Getting widget data failed. Error: %@", error);
      }
      else
      {
        NSLog(@"Getting widget data successfully completed. %@", [widgetData description]);
      }
    }];
  }
}];
```

**Swift**

```swift
Countly.sharedInstance().feedback().getAvailableFeedbackWidgets
{ (feedbackWidgets: [CountlyFeedbackWidget], error) in
  if (error != nil)
  {
    print("Getting widgets list failed. \n \(error!.localizedDescription) \n \((error! as NSError).userInfo)")
  }
  else
  {
    let aFeedbackWidget : CountlyFeedbackWidget? = feedbackWidgets?.first //assuming we want to display the first one in the list
    aFeedbackWidget?.getData
    { (widgetData: [AnyHashable: Any]?, error: Error?) in
      if (error != nil)
      {
        print("Getting widget data failed. Error \(error.debugDescription)")
      }
      else
      {
        print("Getting widget data successfully completed. \(String(describing: widgetData))")
      }
    }
  }
}
```

And once you are done with your custom feedback widget UI you can record the result:

**Objective-C**

```objectivec
[aFeedbackWidget recordResult:resultDictionary];
// or
[aFeedbackWidget recordResult:nil]; // if user dismissed the feedback widget without completing it
```

**Swift**

```swift
aFeedbackWidget.recordResult(resultDictionary)
// or
aFeedbackWidget.recordResult(nil) // if user dismissed the feedback widget without completing it
```

For more information regarding how to structure the result dictionary, you would look [here](https://support.countly.com/hc/en-us/articles/9290669873305).

## User Profiles

> [!NOTE]
> **Enterprise Edition Feature**
>
> This feature is only available with an [Enterprise Edition](https://countly.com/enterprise) and built-in [Flex](https://countly.com/flex).

You can see detailed user information under the User Profiles section of the Countly Dashboard by recording user properties.

Note: If a property is set as an empty string, it will be deleted from the user on the server side.

### Default User Properties

You can record user properties through the `Countly.sharedInstance.userProfile` accessor, using `setProperty:value:` for a single property or `setProperties:` for several at once. Predefined keys (`name`, `username`, `email`, `organization`, `phone`, `gender`, `picture`, `picturePath`, `byear`) are routed to the matching profile fields, and any other key is stored as a custom user property. Call `save` to send the changes to the Countly Server.

**Objective-C**

```objectivec
CountlyUserDetails *userProfile = Countly.sharedInstance.userProfile;

//set a single property
[userProfile setProperty:@"name" value:@"John Doe"];

//set multiple predefined and custom properties at once
[userProfile setProperties:@{
    @"name": @"John Doe",
    @"username": @"johndoe",
    @"email": @"john@doe.com",
    @"byear": @1970,
    @"organization": @"United Nations",
    @"gender": @"M",
    @"phone": @"+0123456789",
    @"picture": @"https://example.com/pictures/john.jpg", //publicly accessible URL, or use "picturePath" for a local image
    @"customKey": @"customValue"                          //custom property
}];

//pass an empty string to clear a predefined field on the server
[userProfile setProperty:@"phone" value:@""];

//save
[userProfile save];
```

**Swift**

```swift
let userProfile = Countly.sharedInstance().userProfile()

//set a single property
userProfile.setProperty("name", value: "John Doe")

//set multiple predefined and custom properties at once
userProfile.setProperties([
    "name": "John Doe",
    "username": "johndoe",
    "email": "john@doe.com",
    "byear": 1970,
    "organization": "United Nations",
    "gender": "M",
    "phone": "+0123456789",
    "picture": "https://example.com/pictures/john.jpg", //publicly accessible URL, or use "picturePath" for a local image
    "customKey": "customValue"                          //custom property
])

//pass an empty string to clear a predefined field on the server
userProfile.setProperty("phone", value: "")

//save
userProfile.save()
```

You can also discard all pending, unsaved changes with `clear`, and check whether there are queued changes still awaiting a `save` with `hasUnsyncedChanges`.

> [!WARNING]
> **Deprecated Methods**
>
> The following ways of setting user properties are deprecated in favor of `setProperty:value:` and `setProperties:` on `Countly.sharedInstance.userProfile`:
>
> - The direct property setters: `name`, `username`, `email`, `organization`, `phone`, `gender`, `pictureURL`, `pictureLocalPath`, `birthYear`, and `custom`.
> - The `set:value:`, `set:numberValue:`, and `set:boolValue:` modifiers.
> - The `unSet:` modifier. Pass an empty string `@""` to `setProperty:value:` to clear a property instead.
> - The `Countly.user` accessor. Use `Countly.sharedInstance.userProfile` instead.

**Note:** Local images specified on the `picturePath` property will not be persisted exclusively. If a request fails and is retried later, the local image is expected to still be present on the exact same path. Otherwise, the upload will be aborted.

### Custom User Properties

You can record custom user detail properties by adhering to the following:

**Objective-C**

```objectivec
//custom properties
[Countly.sharedInstance.userProfile setProperties:@{@"testkey1": @"testvalue1", @"testkey2": @"testvalue2"}];

//save
[Countly.sharedInstance.userProfile save];
```

**Swift**

```swift
//custom properties
Countly.sharedInstance().userProfile().setProperties(["testkey1": "testvalue1", "testkey2": "testvalue2"])

//save
Countly.sharedInstance().userProfile().save()
```

### Custom User Property Modifiers

Also, you can use custom user property modifiers, such as the following:

**Objective-C**

```objectivec
CountlyUserDetails *userProfile = Countly.sharedInstance.userProfile;

[userProfile setProperty:@"key101" value:@"value101"];
[userProfile setOnce:@"key101" value:@"value101"];
[userProfile setProperty:@"key101" value:@""]; //clear the property on the server

[userProfile increment:@"key102"];
[userProfile incrementBy:@"key102" value:5];
[userProfile multiply:@"key102" value:2];

[userProfile max:@"key102" value:30];
[userProfile min:@"key102" value:20];

[userProfile push:@"key103" value:@"singlevalue"];
[userProfile push:@"key103" values:@[@"a",@"b",@"c",@"d"]];
[userProfile pull:@"key103" value:@"b"];
[userProfile pull:@"key103" values:@[@"a",@"d"]];

[userProfile pushUnique:@"key104" value:@"uniqueValue"];
[userProfile pushUnique:@"key104" values:@[@"uniqueValue2",@"uniqueValue3"]];

//save
[userProfile save];
```

**Swift**

```swift
let userProfile = Countly.sharedInstance().userProfile()

userProfile.setProperty("key101", value:"value101")
userProfile.setOnce("key101", value:"value101")
userProfile.setProperty("key101", value:"") //clear the property on the server

userProfile.increment("key102")
userProfile.increment(by:"key102", value:5)
userProfile.multiply("key102", value:2)

userProfile.max("key102", value:30)
userProfile.min("key102", value:20)

userProfile.push("key103", value:"singlevalue")
userProfile.push("key103", values:["a","b","c","d"])
userProfile.pull("key103", value:"b")
userProfile.pull("key103", values:["a","d"])

userProfile.pushUnique("key104", value:"uniqueValue")
userProfile.pushUnique("key104", values:["uniqueValue2","uniqueValue3"])

//save
userProfile.save()
```

**Note:**Once saved, all properties on `Countly.sharedInstance.userProfile` will be cleared.

### Providing Initial User Properties

You can supply an initial set of user properties on the `CountlyConfig` object before starting the SDK. The properties in `providedUserProperties` are applied and saved automatically right after `start`, which is equivalent to calling `setProperties:` followed by `save` once the SDK has started. Predefined keys are routed to the matching profile fields, and any other key is stored as a custom user property.

**Objective-C**

```objectivec
config.providedUserProperties = @{
    @"name": @"John Doe",
    @"email": @"john@doe.com",
    @"customKey": @"customValue"
};
```

**Swift**

```swift
config.providedUserProperties = [
    "name": "John Doe",
    "email": "john@doe.com",
    "customKey": "customValue"
]
```

### Orientation Tracking

You can set the `enableOrientationTracking` flag on the`CountlyConfig` object before starting Countly. This flag is used for enabling automatic user interface orientation tracking. If set, user interface orientation tracking feature will be enabled and an event will be sent whenever user interface orientation changes. Orientation event will not be sent if consent for `CLYConsentUserDetails` is not given while `requiresConsent` flag is set on initial configuration. Automatic user interface orientation tracking is enabled by default. For disabling it, please set this flag to `NO.`

**Objective-C**

```objectivec
config.enableOrientationTracking = YES;
```

**Swift**

```swift
config.enableOrientationTracking = true
```

## Application Performance Monitoring

Performance Monitoring feature allows you to analyze your application's performance on various aspects. For more details please see [Performance Monitoring documentation](https://support.countly.com/hc/en-us/articles/4734457847705).

Here is how you can utilize Performance Monitoring feature in your iOS apps:

### App Background and Foreground Time

You need to enable App Background and Foreground Time tracking feature on the initial configuration:

**Objective-C**

```objectivec
config.apm.enableForegroundBackgroundTracking = YES;
```

**Swift**

```swift
config.apm().enableForegroundBackgroundTracking = true
```

With this, Countly iOS SDK will start measuring the app foreground time, app background time.

### App Start Time

Currently iOS SDK support manual app start time tracking. For the app start time to be recorded, you need to set `enableAppStartTimeTracking` and `enableManualAppLoadedTrigger` on the initial configuration:

**Objective-C**

```objectivec
config.apm.enableAppStartTimeTracking = YES;
config.apm.enableManualAppLoadedTrigger = YES;
```

**Swift**

```swift
config.apm().enableAppStartTimeTracking = true
config.apm().enableManualAppLoadedTrigger = true
```

And then you need to call `appLoadingFinished` method.

It calculates and records the app launch time for performance monitoring.
It should be called when the app is loaded and it successfully displayed its first user-facing view. E.g. `viewDidAppear:` method of the root view controller or whatever place is suitable for the app's flow. Time passed since the app has started to launch will be automatically calculated and recorded for performance monitoring. App launch time can be recorded only once per app launch. So, the second and following calls to this method will be ignored.

**Objective-C**

```objectivec
[Countly.sharedInstance appLoadingFinished];
```

**Swift**

```swift
Countly.sharedInstance().appLoadingFinished()
```

If you also want to manipulate the app launch starting time instead of using the SDK calculated value then you will need to call a third method on the config object with the timestamp (in milliseconds) of that time you want:

**Objective-C**

```objectivec
long long timestamp = floor(NSDate.date.timeIntervalSince1970 * 1000) - 500;
[config.apm setAppStartTimestampOverride:timestamp];
```

**Swift**

```swift
long long timestamp = floor(NSDate.date.timeIntervalSince1970 * 1000) - 500;
config.apm().setAppStartTimestampOverride(timestamp)
```

### Manual Network Traces

You can record manual network traces using the`recordNetworkTrace:requestPayloadSize:responsePayloadSize:responseStatusCode:startTime:endTime:` method.

A network trace is a collection of measured information about a network request.
When a network request is completed, a network trace can be recorded manually to be analyzed in the Performance Monitoring feature later with the following parameters:

- `traceName`: A non-zero length valid string
- `requestPayloadSize`: Size of the request's payload in bytes
- `responsePayloadSize`: Size of the received response's payload in bytes
- `responseStatusCode`: HTTP status code of the received response
- `startTime`: UNIX time stamp in milliseconds for the starting time of the request
- `endTime`: UNIX time stamp in milliseconds for the ending time of the request

**Objective-C**

```objectivec
[Countly.sharedInstance recordNetworkTrace:@"/test/endpoint" requestPayloadSize:3445 responsePayloadSize:1290 responseStatusCode:200 startTime:1593418666954 endTime:1593418667384];
```

**Swift**

```swift
Countly.sharedInstance().recordNetworkTrace("/test/api", requestPayloadSize:3445, responsePayloadSize:1290, responseStatusCode:200, startTime:1593418666954, endTime:1593418667384)
```

### Custom Traces

You can also measure any operation you want and record it using custom traces. First, you need to start a trace by using the `startCustomTrace` method:

**Objective-C**

```objectivec
[Countly.sharedInstance startCustomTrace:@"unzipping_saved_files"];
```

**Swift**

```swift
Countly.sharedInstance().startCustomTrace("unzipping_saved_files")
```

Then you can end it using the `endCustomTrace:metrics:`method, optionally passing any metrics as key-value pairs:

**Objective-C**

```objectivec
[Countly.sharedInstance endCustomTrace:@"unzipping_saved_files" metrics:@{@"total_file_size": @1655700}];
```

**Swift**

```swift
Countly.sharedInstance().endCustomTrace("unzipping_saved_files", metrics:["total_file_size": 1655700])
```

The duration of the custom trace will be automatically calculated on ending. Trace names should be non-zero length valid strings. Trying to start a custom trace with the already started name will have no effect. Trying to end a custom trace with already ended (or not yet started) name will have no effect.

You can also cancel any custom trace you started, using `cancelCustomTrace:`method:

**Objective-C**

```objectivec
[Countly.sharedInstance cancelCustomTrace:@"unzipping_saved_files"];
```

**Swift**

```swift
Countly.sharedInstance().cancelCustomTrace("unzipping_saved_files")
```

Additionally, if you need you can cancel all custom traces you started, using the `clearAllCustomTraces`method:

## User Consent

For compatibility with data protection regulations, such as GDPR, the Countly iOS SDK allows developers to enable/disable any feature at any time depending on user consent.

More information about GDPR can be found [here](https://medium.com/countly/countly-the-gdpr-how-worlds-leading-mobile-and-web-analytics-platform-can-help-organizations-5015042fab27).

### Feature Names

Currently, available features with consent control are as follows:

```bash
CLYConsentSessions

CLYConsentEvents

CLYConsentUserDetails

CLYConsentCrashReporting

CLYConsentPushNotifications

CLYConsentLocation

CLYConsentViewTracking

CLYConsentAttribution

CLYConsentPerformanceMonitoring

CLYConsentFeedback

CLYConsentRemoteConfig

CLYConsentContent

CLYConsentMetrics
```

### Setup During Init

The requirement for consent is disabled by default. To enable it, you will have to set the `requiresConsent` flag `true` upon initial configuration to utilize consents.

**Objective-C**

```objectivec
config.requiresConsent = YES;
```

**Swift**

```swift
config.requiresConsent = true
```

With this flag set, the Countly iOS SDK will not automatically collect or send any data and will ignore all manual calls. Until explicit consent is given for a feature, it will remain inactive. After consent for a feature is given, it will launch immediately and will remain active.
You can provide specific consents during initialization by using the `consents` array on the `CountlyConfig` object before starting Countly

**Objective-C**

```objectivec
config.consents = @[CLYConsentSessions, CLYConsentEvents];
```

**Swift**

```swift
config.consents = [CLYConsentSessions, CLYConsentEvents];
```

Or, if you would like to give consent for all the features during initialization, you can set `enableAllConsents` flag:

You can also change the consents after initializing the SDK.
To give consent for a feature, you can use the `giveConsentForFeature:`method by passing the feature name:

**Objective-C**

```objectivec
[Countly.sharedInstance giveConsentForFeature:CLYConsentSessions];
[Countly.sharedInstance giveConsentForFeature:CLYConsentEvents];
```

**Swift**

```swift
Countly.sharedInstance().giveConsent(forFeature: CLYConsentSessions)
Countly.sharedInstance().giveConsent(forFeature: CLYConsentEvents)
```

Or, you can give consent for more than one feature at a time using the `giveConsentForFeatures:`method or `consents` property on the `CountlyConfig` object, by passing the feature names as an `NSArray`:

**Objective-C**

```objectivec
[Countly.sharedInstance giveConsentForFeatures:@[CLYConsentSessions, CLYConsentEvents];
```

**Swift**

```swift
Countly.sharedInstance().giveConsent(forFeatures: [CLYConsentSessions, CLYConsentEvents])
```

Or, if you would like to give consent for all the features, you can use the `giveAllConsents`convenience method:

**Objective-C**

```objectivec
[Countly.sharedInstance giveAllConsents];
```

**Swift**

```swift
Countly.sharedInstance().giveAllConsents()
```

The Countly iOS SDK does not persistently store the status of given consents. You are expected to handle receiving consent from end-users using proper UIs depending on your app's context. You are also expected to store them either locally or remotely. Following this step, you will need to call the ‘giving consent’ methods on each app launch, right after starting the Countly iOS SDK depending on the permissions you managed to get from the end-users.

If the end-user changes his/her mind about consents at a later time, you will need to reflect this in the Countly iOS SDK using the `cancelConsentForFeature:`method:

**Objective-C**

```objectivec
[Countly.sharedInstance cancelConsentForFeature:CLYConsentSessions];
[Countly.sharedInstance cancelConsentForFeature:CLYConsentEvents];
```

**Swift**

```swift
Countly.sharedInstance().cancelConsent(forFeature: CLYConsentSessions)
Countly.sharedInstance().cancelConsent(forFeature: CLYConsentEvents)
```

Or, you can cancel consent for more than one feature at a time using the `cancelConsentForFeatures:`method by passing the feature names as an `NSArray`:

**Objective-C**

```objectivec
[Countly.sharedInstance cancelConsentForFeatures:@[CLYConsentSessions, CLYConsentEvents];
```

**Swift**

```swift
Countly.sharedInstance().cancelConsent(forFeatures: [CLYConsentSessions, CLYConsentEvents])
```

Or, if you would like to cancel consent for all the features, you can use the `cancelConsentForAllFeatures`convenience method:

**Objective-C**

```objectivec
[Countly.sharedInstance cancelConsentForAllFeatures];
```

**Swift**

```swift
Countly.sharedInstance().cancelConsentForAllFeatures()
```

Once consent for a feature has been cancelled, that feature is stopped immediately and kept inactive from that point onward.

The Countly iOS SDK reports consent changes to the Countly Server, so that the Countly Server can make preparations, or clean-up on the server side as well.

## Security and Privacy

You can specify extra security features on the `CountlyConfig` object:

### Parameter Tamper Protection

You can set the optional `secretSalt` to be used for calculating the checksum of the request data which will be sent with each request using the `&checksum256` field. You will need to set the exact same `secretSalt`on the Countly Server. If the `secretSalt`on the Countly Server is set, all requests would be checked for validity of the `&checksum256`field before being processed.

**Objective-C**

```objectivec
config.secretSalt = @"mysecretsalt";
```

**Swift**

```swift
config.secretSalt = "mysecretsalt"
```

### SSL Certificate Pinning

You can use optional `pinnedCertificates` on the `CountlyConfig` object for specifying bundled certificates to be used for public key pinning. Certificates from your Countly Server must be DER encoded and should have a `.der`, `.cer` or `.crt` extension. They must also be added to your project and be included in the Copy Bundles Resources.

**Objective-C**

```objectivec
config.pinnedCertificates = @[@"mycertificate.cer"];
```

**Swift**

```swift
config.pinnedCertificates = ["mycertificate.cer"]
```

### Using a Self Signed-Server Certificate

You can set the `shouldIgnoreTrustCheck` flag on the`CountlyConfig` object before starting Countly.

This flag is used for ignoring all SSL trust check for pinned certificates by setting server trust as an exception.

It can be used for self-signed certificates and works only for Development environment where `DEBUG` flag is set in target's build settings.

**Objective-C**

```objectivec
config.shouldIgnoreTrustCheck = YES;
```

**Swift**

```swift
config.shouldIgnoreTrustCheck = true
```

## Other Features and Notes

### SDK Config Parameters Explained

These are the methods that lets you set values in your Countly config object:

- **disableViewRestartForManualRecording** - To disable auto close/restart behavior of manual views on app background/foreground actions.

  **Objective-C**

  ```objectivec
  config.disableViewRestartForManualRecording = YES;
  ```

  **Swift**

  ```swift
  config.disableViewRestartForManualRecording = true
  ```
- **setWebviewDisplayOption: WebViewDisplayOption** - to control how Content and Feedback Widgets are presented.

  - **IMMERSIVE** mode (default): Full-screen display (except cutouts).
  - **SAFE_AREA** mode: Omits status bar, navigation bar and cutouts when displaying WebView.

  **Objective-C**

  ```objectivec
  [config.content setWebviewDisplayOption:SAFE_AREA];
  ```

  **Swift**

  ```swift
  config.content().setWebviewDisplayOption(SAFE_AREA)
  ```
- **enableRequestCompression** - Sends request bodies gzip-compressed to servers that accept them. For more information on this, see Request Compression.

  **Objective-C**

  ```objectivec
  config.enableRequestCompression = YES;
  ```

  **Swift**

  ```swift
  config.enableRequestCompression = true
  ```
- **disableHealthCheck** - Stops the health check request that the SDK sends once per start. For more information on this, see Health Check.

  **Objective-C**

  ```objectivec
  config.disableHealthCheck = YES;
  ```

  **Swift**

  ```swift
  config.disableHealthCheck = true
  ```

### Changing Host and App Key

#### App Key

##### Changing App Key

You can configure the current app key after you started the SDK using `setNewAppKey:`method:

**Objective-C**

```objectivec
[Countly.sharedInstance setNewAppKey:@"NewAppKey"];
```

**Swift**

```swift
Countly.sharedInstance().setNewAppKey("NewAppKey")
```

The new app key will be used for all the new requests after setting it. Requests already queued previously, will keep using the old app key. Before switching to new app key, this method suspends the SDK and resumes it immediately after the new key is set. The new app key needs to be a non-zero length string, otherwise the method call is ignored. `recordPushNotificationToken` and `[remoteConfig downloadKeys:]` methods may need to be manually called again after the app key change.

##### Replacing App Keys in Queue

You can replace different app keys in the request queue with the current app key using `replaceAllAppKeysInQueueWithCurrentAppKey`method:

**Objective-C**

```objectivec
[Countly.sharedInstance replaceAllAppKeysInQueueWithCurrentAppKey];
```

**Swift**

```swift
Countly.sharedInstance().replaceAllAppKeysInQueueWithCurrentAppKey()
```

In request queue, if there are any request whose app key is different than the current app key, these requests' app key will be replaced with the current app key.

##### Removing App Keys from Queue

You can remove requests whose app key is different than the current app key in the request queue using `removeDifferentAppKeysFromQueue`method:

**Objective-C**

```objectivec
[Countly.sharedInstance removeDifferentAppKeysFromQueue];
```

**Swift**

```swift
Countly.sharedInstance().removeDifferentAppKeysFromQueue()
```

#### Host

##### Changing Host

You can configure the host even after you started the SDK using `setNewHost:`method:

**Objective-C**

```objectivec
[Countly.sharedInstance setNewHost:@"https://example.com"];
```

**Swift**

```swift
Countly.sharedInstance().setNewHost("https://example.com")
```

Requests that are already queued before changing the host will also be using the new host. The new host needs to be a non-zero length string, otherwise it is ignored. `recordPushNotificationToken` and `[remoteConfig downloadKeys:]` methods may need to be manually called again after the host change.

You can further specify your optional settings on the `CountlyConfig`:

### Example Integrations

The Countly iOS example integrations are located [here](https://github.com/Countly/countly-sample-ios).

[ios-swift](https://github.com/Countly/countly-sample-ios/tree/master/ios-swift) project is written in Swift and covers basic functionalities.

[ios](https://github.com/Countly/countly-sample-ios/tree/master/ios) project is written in Objective-C and covers most of the functionalities

[macos](https://github.com/Countly/countly-sample-ios/tree/master/macos) project is written in Objective-C and covers basic functionalities.

[tvos](https://github.com/Countly/countly-sample-ios/tree/master/tvos) project is written in Objective-C and covers basic functionalities.

[watchos](https://github.com/Countly/countly-sample-ios/tree/master/watchos) project is written in Objective-C and covers basic functionalities.

### Event Send Threshold

You can specify the `eventSendThreshold` on the `CountlyConfig` object before starting Countly. It is used to send **events** requests to the server when the number of recorded events reaches the threshold without waiting for the next update session request. If the `eventSendThreshold` is not explicitly set, the default setting will be at **100** on every platform.

**Objective-C**

```objectivec
config.eventSendThreshold = 5;
```

**Swift**

```swift
config.eventSendThreshold = 5
```

### Setting Maximum Request Queue Size

You can specify the `storedRequestsLimit` on the `CountlyConfig` object before starting Countly. It is used to limit the number of requests in the request queue when there is a Countly Server connection problem. If your Countly Server is down, queued requests can reach excessive numbers, causing delivery problems to the server and requests stored on the device. To prevent this from happening, the Countly iOS SDK will only store requests up to the `storedRequestsLimit`. If the number of stored requests reaches the `storedRequestsLimit`, the Countly iOS SDK will start to drop the oldest requests, storing the newest ones in their place. If the `storedRequestsLimit` is not explicitly set, the default setting will be at **1,000**.

**Objective-C**

```objectivec
config.storedRequestsLimit = 5000;
```

**Swift**

```swift
config.storedRequestsLimit = 5000
```

### Always using the POST method

You can set the `alwaysUsePOST` flag on the`CountlyConfig` object before starting Countly. This flag is used for sending all requests using the HTTP POST method, regardless of their data size. If set, all requests will be sent using the HTTP POST method. Otherwise, only the requests with a file upload or data size of more than 2,048 bytes will be sent using the HTTP POST method.

**Objective-C**

```objectivec
config.alwaysUsePOST = YES;
```

**Swift**

```swift
config.alwaysUsePOST = true
```

### Request Compression

From version 26.8.1, the SDK can send request bodies gzip-compressed, so that devices upload less data. Compression is off by default. To turn it on:

**Objective-C**

```objectivec
config.enableRequestCompression = YES;
```

**Swift**

```swift
config.enableRequestCompression = true
```

The SDK compresses requests only after the SDK behavior settings answer of your server says that the server accepts compressed requests. Countly 27.0.1 and later do. Older servers keep getting plain requests, so you can turn compression on before you upgrade your server. Because the permission comes with the SDK behavior settings, compression needs the settings updates to be on.

The SDK compresses only the bodies of HTTP POST requests from 1 KB to 1 MB, and only when the compressed body is smaller. It sends requests of more than 2,048 characters with HTTP POST, or every request when you set `alwaysUsePOST`. File uploads, such as a profile picture, are never compressed.

If the server, or a proxy in front of it, does not accept a compressed request, the SDK sends plain requests until the next SDK behavior settings answer allows compression again.

### Request Timeout Duration

The request timeout duration can be adjusted to accommodate different network conditions. The minimum allowed value is 1 second, and the default is 30 seconds.

**Objective-C**

```objectivec
config.requestTimeoutDuration = 60;
```

**Swift**

```swift
config.requestTimeoutDuration = 60
```

### Custom URLSessionConfiguration

For additional networking settings, you can optionally set a custom `URLSessionConfiguration` on the `CountlyConfig` object, to be used with all requests sent to Countly Server.

If `URLSessionConfiguration` is not set, `NSURLSessionConfiguration`'s `defaultSessionConfiguration` will be used by default.

**Objective-C**

```objectivec
config.URLSessionConfiguration = NSURLSessionConfiguration.ephemeralSessionConfiguration;
```

**Swift**

```swift
config.urlSessionConfiguration = URLSessionConfiguration.ephemeral
```

In addition to the initial configuration, you can also change URLSessionConfiguration later using:

**Objective-C**

```objectivec
[Countly.sharedInstance setNewURLSessionConfiguration:newURLSessionConfiguration];
```

**Swift**

```swift
Countly.sharedInstance().setNewURLSessionConfiguration(newURLSessionConfiguration)
```

### Custom Metrics

For overriding default metrics or adding extra ones that are sent with `begin_session` requests, you can use `customMetrics`dictionary on the `CountlyConfig` object.

Custom metrics should be an `NSDictionary`, with keys and values are both `NSString` 's only.

**Objective-C**

```objectivec
config.customMetrics = @{@"key": @"value"};
```

**Swift**

```swift
config.customMetrics = ["key": "value"];
```

For overriding default metrics, keys should be one of the `CLYMetricKey` 's:

```bash
CLYMetricKeyDevice
CLYMetricKeyOS
CLYMetricKeyOSVersion
CLYMetricKeyAppVersion
CLYMetricKeyCarrier
CLYMetricKeyResolution
CLYMetricKeyDensity
CLYMetricKeyLocale
CLYMetricKeyHasWatch
CLYMetricKeyInstalledWatchApp
```

**Objective-C**

```objectivec
config.customMetrics = @{CLYMetricKeyAppVersion: @"1.2.3"};
```

**Swift**

```swift
config.customMetrics = [CLYMetricKeyAppVersion: "1.2.3"];
```

### SDK Internal Limits

Countly SDKs have internal limits to prevent users from unintentionally sending large amounts of data to the server. If these limits are exceeded, the data will be truncated to keep it within the limit. You can check the exact parameters these limits effect from [here](https://support.countly.com/hc/en-us/articles/9290669873305#sdk_internal_limits).

#### Key Length

Limits the maximum size of all user set keys (default: 128 chars):

**Objective-C**

```objectivec
[config.sdkInternalLimits setMaxKeyLength:150];
```

**Swift**

```swift
config.sdkInternalLimits().setMaxKeyLength(150);
```

#### Value Size

Limits the size of all user set string segmentation (or their equivalent) values (default: 256 chars):

**Objective-C**

```objectivec
[config.sdkInternalLimits setMaxValueSize:200];
```

**Swift**

```swift
config.sdkInternalLimits().setMaxValueSize(200);
```

#### Picture Value Size

This limits the size of user profile picture URLs and picture paths independently of the general value size limit (default: 4096 chars):

**Objective-C**

```objectivec
[config.sdkInternalLimits setMaxValueSizePicture:2048];
```

**Swift**

```swift
config.sdkInternalLimits().setMaxValueSizePicture(2048);
```

#### Segmentation Values

Limits the amount of user set segmentation key-value pairs (default: 100 entries):

**Objective-C**

```objectivec
[config.sdkInternalLimits setMaxSegmentationValues:120];
```

**Swift**

```swift
config.sdkInternalLimits().setMaxSegmentationValues(120);
```

#### Breadcrumb Count

Limits the amount of user set breadcrumbs that can be recorded (default: 100 entries, exceeding this deletes the oldest one):

**Objective-C**

```objectivec
[config.sdkInternalLimits setMaxBreadcrumbCount:120];
```

**Swift**

```swift
config.sdkInternalLimits().setMaxBreadcrumbCount(120);
```

#### Stack Trace Lines Per Thread

Limits the stack trace lines that would be recorded per thread (default: 30 lines):

**Objective-C**

```objectivec
[config.sdkInternalLimits setMaxStackTraceLinesPerThread:50];
```

**Swift**

```swift
config.sdkInternalLimits().setMaxStackTraceLinesPerThread(50);
```

#### Stack Trace Line Length

Limits the characters that are allowed per stack trace line (default: 200 chars):

**Objective-C**

```objectivec
[config.sdkInternalLimits setMaxStackTraceLineLength:300];
```

**Swift**

```swift
config.sdkInternalLimits().setMaxStackTraceLineLength(300);
```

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

### Attribution

#### Direct Attribution

You can record direct attribution with campaign type and data.
Currently supported campaign types are `countly` and `_special_test`.
Campaign data has to be JSON string in `{"cid":"CAMPAIGN_ID", "cuid":"CAMPAIGN_USER_ID"}` format.
Calls to this method will be ignored if consent for `CLYConsentAttribution` is not given, while `requiresConsent` flag is set on initial configuration.

**Objective-C**

```objectivec
NSString* campaignData = @"{\"keyA\":\"valueA\",\"keyB\":\"valueB\"}";
[Countly.sharedInstance recordDirectAttributionWithCampaignType:@"countly" andCampaignData:campaignData];
```

**Swift**

```swift
let campaignData = "{\"keyA\":\"valueA\",\"keyB\":\"valueB\"}"
Countly.sharedInstance().recordDirectAttribution(withCampaignType: "countly", andCampaignData: campaignData)
```

#### Indirect Attribution

You can record indirect attribution with given key-value pairs.
Keys could be a predefined `CLYAttributionKeyIDFA` or `CLYAttributionKeyADID` or any non-zero length valid string.
Calls to this method will be ignored if consent for `CLYConsentAttribution` is not given, while `requiresConsent` flag is set on initial configuration.

**Objective-C**

```objectivec
[Countly.sharedInstance recordIndirectAttribution:@{CLYAttributionKeyADID: @"value", @"key1": @"value1", @"key2": @"value2"}];
```

**Swift**

```swift
Countly.sharedInstance().recordIndirectAttribution([CLYAttributionKey.ADID.rawValue: "value", "key1": "value1", "key2": "value2"])
```

For obtaining IDFA please see: [https://developer.apple.com/documentation/adsupport/asidentifiermanager/1614151-advertisingidentifier?language=objc](https://developer.apple.com/documentation/adsupport/asidentifiermanager/1614151-advertisingidentifier?language=objc)

And for App Tracking Transparency permission required on iOS 14.5+ please see: [https://developer.apple.com/documentation/apptrackingtransparency?language=objc](https://developer.apple.com/documentation/apptrackingtransparency?language=objc)

### Interacting with the Internal Request Queue

When recording events or user activities, requests are not always sent to the server immediately. They may be batched together for efficiency or delayed due to lack of network connectivity.

Currently, there are two ways to interact with this internal request queue:

You can force the SDK to try to send the requests immediately:

**Objective-C**

```objectivec
[Countly.sharedInstance attemptToSendStoredRequests];
```

**Swift**

```swift
Countly.sharedInstance().attemptToSendStoredRequests()
```

This approach bypasses the SDK’s internal scheduling mechanisms and initiates an immediate attempt to send all queued requests.

In certain situations, you may need to delete all stored requests from the queue. To do so, invoke the following method:

**Objective-C**

```objectivec
[Countly.sharedInstance flushQueues];
```

**Swift**

```swift
Countly.sharedInstance().flushQueues()
```

### Backoff Mechanism

The SDK includes a backoff mechanism that temporarily pauses sending requests when the server is slow or unresponsive. This helps reduce server load and avoid unnecessary retries. It’s enabled by default but can be disabled if needed.

**Objective-C**

```objectivec
CountlyConfig* config = CountlyConfig.new;
config.appKey = @"YOUR_APP_KEY";
config.host = @"https://YOUR_COUNTLY_SERVER";
config.disableBackoffMechanism = YES;
[Countly.sharedInstance startWithConfig:config];
```

**Swift**

```swift
let config: CountlyConfig = CountlyConfig()
config.appKey = "YOUR_APP_KEY"
config.host = "https://YOUR_COUNTLY_SERVER"
config.disableBackoffMechanism = true
Countly.sharedInstance().start(with: config)
```

For a detailed explanation of how the backoff mechanism works and when it triggers, see the [full documentation here](https://support.countly.com/hc/en-us/articles/9290669873305#h_05JJ9EJ330VBFVZRZEWZYSZT30).

### Health Check

Once per start, the SDK sends a health check request to the Countly server. It reports the SDK's error and warning counts, its log codes, the status code and error of the last failed request, the backoff counts, and how often the app calls the SDK's session, event, view and crash methods. With the metrics consent, it also sends the app version. While consent is required, the calls of a feature are counted only with that feature's consent. When the SDK starts in temporary device ID mode, it sends the health check once that mode ends.

From version 26.8.1, you can disable the health check:

**Objective-C**

```objectivec
config.disableHealthCheck = YES;
```

**Swift**

```swift
config.disableHealthCheck = true
```

The SDK then keeps counting, but it does not send the health check.

### Direct Request

The `addDirectRequest` method allows you to send custom key/value pairs directly to your Countly server. This method accepts a dictionary with string key/value pairs as its parameter. In order to use this method effectively, you will need to convert any data that you wish to send (such as dictionaries or arrays) into a URL encoded string before passing it to the method.

Here is a detailed example usage of `addDirectRequest`:

**Objective-C**

```objectivec
- (void) sendDirectRequest {
  NSMutableDictionary *requestMap = [[NSMutableDictionary alloc] init];
  requestMap[@"city"] = @"Istanbul";
  requestMap[@"country_code"] = @"TR";
  requestMap[@"ip_address"] = @"41.0082,28.9784";

  NSMutableDictionary *event = [[NSMutableDictionary alloc] init];
  event[@"key"] = @"test";
  event[@"count"] = @"201";
  event[@"sum"] =  @"2010";
  event[@"dur"] = @"2010";

  NSMutableDictionary *ffJson = [[NSMutableDictionary alloc] init];
  ffJson[@"type"] = @"FF";
  ffJson[@"start_time"] = [NSNumber numberWithInt:123456789];
  ffJson[@"end_time"] = [NSNumber numberWithInt:123456789];

  NSMutableDictionary *skipJson = [[NSMutableDictionary alloc] init];
  skipJson[@"type"] = @"skip";
  skipJson[@"start_time"] = [NSNumber numberWithInt:123456789];
  skipJson[@"end_time"] = [NSNumber numberWithInt:123456789];

  NSMutableDictionary *resumeJson = [[NSMutableDictionary alloc] init];
  resumeJson[@"type"] = @"resume_play";
  resumeJson[@"start_time"] = [NSNumber numberWithInt:123456789];
  resumeJson[@"end_time"] = [NSNumber numberWithInt:123456789];

  NSMutableArray *trickPlay = [[NSMutableArray alloc] init];
  [trickPlay addObject:ffJson];
  [trickPlay addObject:skipJson];
  [trickPlay addObject:resumeJson];

  NSMutableDictionary *segmentation = [[NSMutableDictionary alloc] init];
  segmentation[@"trickplay"] =  trickPlay;
  event[@"segmentation"] = segmentation;

  NSMutableArray *events = [[NSMutableArray alloc] init];
  [events addObject:event];

  NSString *eventsString = [self toString:events];

  requestMap[@"events"]  = eventsString.cly_URLEscaped;
  [Countly.sharedInstance addDirectRequest:requestMap];   
}

- (NSString *) toString: (id) dictionaryOrArrayToOutput  {
  NSError *error;
  NSData *jsonData = [NSJSONSerialization dataWithJSONObject:dictionaryOrArrayToOutput
                                                     options:0
                                                       error:&error];
  NSString *jsonString = @"";
  if (! jsonData) {
    NSLog(@"Got an error: %@", error);

  } else {
    jsonString = [[NSString alloc] initWithData:jsonData encoding:NSUTF8StringEncoding];
  }
  return jsonString;
}
```

**Swift**

```swift
func sendDirectRequest() {
    var requestMap = [String: String]()
    requestMap["city"] = "Istanbul"
    requestMap["country_code"] = "TR"
    requestMap["ip_address"] = "41.0082,28.9784"

    var event = [String: Any]()
    event["key"] = "test"
    event["count"] = "201"
    event["sum"] =  "2010"
    event["dur"] = "2010"

    var ffJson = [String: Any]()
    ffJson["type"] = "FF"
    ffJson["start_time"] = NSNumber(value: 123456789)
    ffJson["end_time"] = NSNumber(value: 123456789)

    var skipJson = [String: Any]()
    skipJson["type"] = "skip"
    skipJson["start_time"] = NSNumber(value: 123456789)
    skipJson["end_time"] = NSNumber(value: 123456789)

    var resumeJson = [String: Any]()
    resumeJson["type"] = "resume_play"
    resumeJson["start_time"] = NSNumber(value: 123456789)
    resumeJson["end_time"] = NSNumber(value: 123456789)

    var trickPlay = [[String: Any]]()
    trickPlay.append(ffJson)
    trickPlay.append(skipJson)
    trickPlay.append(resumeJson)

    var segmentation = [String: Any]()
    segmentation["trickplay"] =  trickPlay
    event["segmentation"] = segmentation

    var events = [[String: Any]]()
    events.append(event)

    let eventsString = toString(dictionaryOrArrayToOutput: events)

    if let eventsEscaped = eventsString.addingPercentEncoding(withAllowedCharacters: .urlQueryAllowed) {
        requestMap["events"] = eventsEscaped
        Countly.sharedInstance().addDirectRequest(requestMap)
    }
}

func toString(dictionaryOrArrayToOutput: Any) -> String {
    var jsonString = ""
    do {
        let jsonData = try JSONSerialization.data(withJSONObject: dictionaryOrArrayToOutput, options: [])
        jsonString = String(data: jsonData, encoding: .utf8) ?? ""
    } catch let error {
        print("Got an error: \(error)")
    }
    return jsonString
}
```

### Record Metrics

Sends a manual metrics request, allowing users to define and send custom metric data and send metrics when needed.

**Objective-C**

```objectivec
NSMutableDictionary *metricsOverride = [NSMutableDictionary dictionary];
metricsOverride[@"_app_version"] = @"5.0";
metricsOverride[@"_os"] = @"CustomOS";

[Countly.sharedInstance recordMetrics:metricsOverride];
// or
[Countly.sharedInstance recordMetrics:nil];
```

**Swift**

```swift
var metricsOverride = [String: String]()
metricsOverride["_app_version"] = "5.0"
metricsOverride["_os"] = "CustomOS"

Countly.sharedInstance().recordMetrics(metricsOverride)
// or
Countly.sharedInstance().recordMetrics(nil)
```

#### Consent

If consents are enabled, this function is controlled by 'CLYConsentMetrics' consent. This consent does not affect any other metrics included in requests sent by the SDK.

### watchOS Integration

Just like iPhones and iPads, collecting and analyzing usage statistics and analytics data from an Apple Watch is the key for offering a better experience. Fortunately, the Countly iOS SDK has watchOS support. Here you can find out how to use the Countly iOS SDK in your watchOS apps:

**1.** Open a new or existing Xcode project and add a **Watch App** target. Since Xcode 14 a watch app is a single target, so there is no separate WatchKit Extension to configure. Skip to step 3 if your project already has one.

**2.** If Xcode asks whether you would like to activate the Watch App scheme, click Activate.

**3.** Add the Countly iOS SDK to the Watch App target using one of the options in [Adding the SDK to the project](#adding-the-sdk-to-the-project). Swift Package Manager and CocoaPods both work, and if you add the source files directly, make sure the Watch App target is selected along with the **Copy items if needed** checkbox.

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

### tvOS Integration

tvOS is set up exactly like iOS. Analytics, custom events, user profiles, crash reporting, automatic and manual view tracking, remote config, A/B testing, application performance monitoring and user location are all available. Push notifications, feedback widgets, the star rating dialog and the content zone are not available on tvOS.

**1.** Add the SDK to your tvOS app target using any of the options in [Adding the SDK to the project](#adding-the-sdk-to-the-project).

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

### macOS Integration

Analytics, custom events, user profiles, crash reporting, push notifications, manual view recording, remote config, A/B testing, application performance monitoring and user location are available on macOS. Automatic view tracking, feedback widgets, the star rating dialog and the content zone are not available on macOS.

**1.** Add the SDK to your macOS app target using any of the options in [Adding the SDK to the project](#adding-the-sdk-to-the-project).

**2.** Start the SDK in `applicationDidFinishLaunching:`. If you use the `CLYPushNotifications` feature, also set `launchNotification` there so app launches from a notification click are attributed correctly. See [macOS launchNotification](#macos-launchnotification).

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

### Automatic Reference Counting (ARC)

The Countly iOS SDK uses Automatic Reference Counting (ARC). If you are integrating the Countly iOS SDK into a non-ARC project, you should add the`-fobjc-arc` compiler flag to all Countly iOS SDK implementation (`*.m`) files found under `Target` > `Build Phases` > `Compile Sources`.

### App Transport Security (ATS)

With **App Transport Security** introduced in iOS 9, connections to non-HTTPS servers which does not meet some requirements will fail with the following error: `Error: Error Domain=NSURLErrorDomain Code=-1022 "The resource could not be loaded because the App Transport Security policy requires the use of a secure connection."`. You can see details of the requirements [here](https://developer.apple.com/library/prerelease/ios/releasenotes/General/WhatsNewIniOS/Articles/iOS9.html#//apple_ref/doc/uid/TP40016198-SW14). If your Countly Server instance does not meet these requirements, you can need to add the `NSAppTransportSecurity` key into your targets' `Info.plist` files, with `NSAllowsArbitraryLoads` or `NSExceptionDomains` as the value, to communicate with your Countly Server.

### Swift Projects

For using Countly on Swift based projects, please ensure your Bridging Header File is configured properly for each target. Then import the `Countly.h` file into the Bridging Header file, after which you can seamlessly use the Countly methods in your Swift projects.

For Notification Service Extension targets, import `CountlyNotificationService.h` into the Bridging Header file.

You can view more details on how to create a Bridging Header file [here](https://developer.apple.com/library/content/documentation/Swift/Conceptual/BuildingCocoaApps/MixandMatch.html#//apple_ref/doc/uid/TP40014216-CH10-ID126).

### Updating the Countly iOS SDK

Before upgrading to a new version of the Countly iOS SDK, do not forget to remove the existing files from your project first. Then, while adding the new Countly iOS SDK files again, please ensure you have chosen the targets correctly and select the "Copy items if needed" checkbox.

### CocoaPods

> [!WARNING]
> **CocoaPods Support**
>
> CocoaPods is now obsolete. The last Countly iOS SDK version published to CocoaPods is 26.1.0. For newer versions, we recommend switching to Swift Package Manager or Git-based dependency resolution.

You can integrate the Countly iOS SDK using CocoaPods. For more information, please see the [Countly CocoaPods page](https://cocoapods.org/pods/Countly). Please ensure you have the latest version of CocoaPods and your local spec repo is updated. For Notification Service Extension targets, please ensure your Podfile uses something similar to the following sub specs:

```ruby
# The Git source also gets the versions newer than the last one on CocoaPods (26.1.0).
# Keep :tag to pin a version, or remove it to follow the master branch.
countly = { :git => 'https://github.com/Countly/countly-sdk-ios.git', :tag => '26.8.1' }

target 'MyMainApp' do
  platform :ios,'15.0'
  pod 'Countly', countly
end

target 'CountlyNSE' do
  platform :ios,'15.0'
  pod 'Countly/NotificationService', countly
end
```

For Swift projects with Notification Service Extension, please see: [https://github.com/Countly/countly-sample-ios/issues/13#issuecomment-408652426](https://github.com/Countly/countly-sample-ios/issues/13#issuecomment-408652426)

For Crash Reporting automatic dSYM uploading, please manually add the [dSYM uploader script](https://github.com/Countly/countly-sdk-ios/blob/master/countly_dsym_uploader.sh) to your project.

### Carthage

You can integrate the Countly iOS SDK using Carthage, just add the following to your project's Cartfile:

```text
github "Countly/countly-sdk-ios"
```

Or, you can lock the version to the latest:

```text
github "Countly/countly-sdk-ios" == 26.8.1
```

### Swift Package Manager (SPM)

You can integrate the Countly iOS SDK with Swift Package Manager (SPM) using https://github.com/Countly/countly-sdk-ios.git repository URL. Open your XCode and go to File > Add Packages and enter the URL into the search bar. From here you can add the package by targeting the `master` branch or you can lock to the latest version `26.8.1`.

### Experimental Config

The ConfigExperimental interface provides experimental configuration options for enabling advanced features like view name recording and visibility tracking. These features are currently in a testing phase and might change in future versions.

This class allows enabling two experimental features:

- Previous Name Recording
- Visibility Tracking

When you enable previous name recording, it will add previous view name to the view segmentations (cly_pvn) and previous event name to the event segmentations (cly_pen).

**Objective-C**

```objectivec
config.experimental.enablePreviousNameRecording = YES;
```

**Swift**

```swift
config.experimental().enablePreviousNameRecording = true;
```

When you enable visibility tracking, it will add a parameter (cly_v) to each recorded event's segmentation about the visibility of the app at the time of its recording.

**Objective-C**

```objectivec
config.experimental.enableVisibiltyTracking = YES;
```

**Swift**

```swift
config.experimental().enableVisibiltyTracking = true;
```

### A/B Testing Variant Information

You can access all the A/B test variants for your Countly application within your mobile app. This information can be useful while testing your app with different variants. There are four calls you can use for fetching, accessing, and enrolling for your variants.

#### Fetching Test Variants

You can fetch a map of all A/B testing parameters (keys) and variants associated with it:

**Objective-C**

```objectivec
[Countly.sharedInstance.remoteConfig testingDownloadVariantInformation:^(CLYRequestResult _Nonnull response, NSError *_Nonnull error) {
   // do sth
}];
```

**Swift**

```swift
Countly.sharedInstance().remoteConfig().testingDownloadVariantInformation({ response, error in
   // do something
})
```

You must provide a callback to be called when the fetching process ends. Depending on the situation, this would return a RequestResponse Enum (Success, NetworkIssue, or Error) as the first parameter and a String error as the second parameter if there was an error ("null" otherwise).

#### Accessing Fetched Test Variants

When test variants are fetched, they are stored in memory. As it is not stored persistently if the memory is erased (like in the case of an app restart), you must fetch the variants again. So a common flow is to use the fetched values right after fetching them. To access all fetched values, you can use:

**Objective-C**

```objectivec
NSDictionary*allVariants = [Countly.sharedInstance.remoteConfig testingGetAllVariants];
```

**Swift**

```swift
let allVariants = Countly.sharedInstance().remoteConfig().testingGetAllVariants()
```

This would return a dictionary where a test's parameter is associated with all variants under that parameter. The parameter would be the key, and its value would be a String Array of variants. For example:

```json
{
  "key_1" : ["variant_1", "variant_2"],
  "key_2" : ["variant_3"]
}
```

Or instead you can get the variants of a specific key:

**Objective-C**

```objectivec
NSArray* variants = [Countly.sharedInstance.remoteConfig testingGetVariantsForKey:key];
```

**Swift**

```swift
let variants = Countly.sharedInstance().remoteConfig().testingGetVariants(for: key) as NSArray
```

This would only return a String array of variants for that specific key. If no variants were present for a key, it would return an empty array. A typical result would look like this:

```json
["variant_1", "variant_2"]
```

#### Enrolling For a Variant

After fetching A/B testing parameters and variants from your server, you next would like to enroll the user to a specific variant. To do this, you can use the following method:

**Objective-C**

```objectivec
[Countly.sharedInstance.remoteConfig testingEnrollIntoVariant:key variantName:variantName completionHandler:^(CLYRequestResult _Nonnull response, NSError *_Nonnull error) {
   // do sth
}];
```

**Swift**

```swift
Countly.sharedInstance().remoteConfig().testingEnroll(intoVariant: key, variantName: variantName) { response, error in
   // do sth
}
```

Here the 'valueKey' would be the parameter of your A/B test, and 'variantName' is the variant you have fetched and selected to enroll for. The callback function is mandatory and works the same way as explained above in the Fetching Test Variants section.

### Drop Old Requests

If you are concerned about your app being used sparsely over a long time frame, old requests inside the request queue might not be important. If, for any reason, you don't want to get data older than a certain timeframe, you can configure the SDK to drop old requests:

**Objective-C**

```objectivec
config.requestDropAgeHours = 10;
```

**Swift**

```swift
config.requestDropAgeHours = 10
```

By setting the `requestDropAgeHours` property while configuring the SDK initialization options, you can set a timeframe (in hours) after which the requests would be removed from the request queue. For example, by setting this option to 10, the SDK would ensure that no request older than 10 hours would be sent to the server.

### Extended Device ID Management

You can use the `changeDeviceIDWithMerge:` or `changeDeviceIDWithoutMerge:` method to change the device ID on runtime **after you start Countly**. You can either allow the device to be counted as a new device or merge existing data on the server.

With this method `changeDeviceIDWithMerge:` the old device ID on the server will be replaced with the new one, and data associated with the old device ID will be merged automatically.
With `changeDeviceIDWithoutMerge:` a new device ID created on the server.

> [!WARNING]
> **Performance risk.** Changing device id with server merging results in huge load on server as it is rewriting all the user history. This should be done only once per user.

**Objective-C**

```objectivec
//change and merge on server
[Countly.sharedInstance changeDeviceIDWithMerge:@"new_device_id"];

//no replace and merge on server, device will be counted as new
[Countly.sharedInstance changeDeviceIDWithoutMerge:@"new_device_id"];
```

**Swift**

```swift
//replace and merge on server
Countly.sharedInstance().changeDeviceID(withMerge: "new_device_id")

//no replace and merge on server, device will be counted as new
Countly.sharedInstance().changeDeviceIDWithoutMerge("new_device_id")
```

#### Temporary Device ID

You can use temporary device ID mode for keeping all requests on hold until the real device ID is set later. It can be enabled by setting `deviceID` on initial configuration as`CLYTemporaryDeviceID`:

**Objective-C**

```objectivec
config.deviceID = CLYTemporaryDeviceID;
```

**Swift**

```swift
config.deviceID = CLYTemporaryDeviceID
```

Or by passing as an argument for `deviceID` parameter on `changeDeviceIDWithoutMerge:`any time:

**Objective-C**

```objectivec
[Countly.sharedInstance changeDeviceIDWithoutMerge:CLYTemporaryDeviceID];
```

**Swift**

```swift
Countly.sharedInstance().changeDeviceIDWithoutMerge(CLYTemporaryDeviceID)
```

As long as the device ID value is `CLYTemporaryDeviceID`, the SDK will be in temporary device ID mode and all requests will be on hold, but they will be persistently stored.

Later, when the real device ID is set using `changeDeviceIDWithMerge:` or `changeDeviceIDWithoutMerge:` method, all requests which have been kept on hold until that point will start with the real device ID:

**Objective-C**

```objectivec
[Countly.sharedInstance changeDeviceIDWithMerge:@"new_device_id"];

[Countly.sharedInstance changeDeviceIDWithoutMerge:@"new_device_id"];
```

**Swift**

```swift
Countly.sharedInstance().changeDeviceID(withMerge: "new_device_id")

Countly.sharedInstance().changeDeviceIDWithoutMerge("new_device_id")
```

**Note:** When setting real device ID while the current device ID is `CLYTemporaryDeviceID`, with merge or without merge does not matter.

## FAQ

This section highlights the most frequently asked questions and any troubleshooting queries you may face while integrating the Countly iOS SDK into your iOS, watchOS, tvOS, macOS, or visionOS applications.

### What platforms does Countly iOS SDK support?

Even though its official name is Countly iOS SDK, it supports all Apple platforms (macOS, tvOS, watchOS, and visionOS), in addition to iOS. You can use the same SDK for all kinds of projects with different sets of features available for each platform. You can also see how to integrate it into your projects by [checking our sample apps here](https://github.com/Countly/countly-sample-ios).

### Which features are available for each platform?

Analytics, Custom Events, User Profiles, Manual View Tracking, Crash Reporting, Remote Config, A/B Testing, Application Performance Monitoring and User Location are available on every platform. Availability of the remaining features is as follows:

- iOS
  `Analytics`, `Custom Events`, `User Profiles`, `Manual View Tracking`, `Crash Reporting`, `Remote Config`, `A/B Testing`, `Application Performance Monitoring`, `User Location`, `Consents`, `Server Configuration`, `Push Notifications`, `Automatic View Tracking`, `Feedback Widgets`, `Star Rating`, `Content Zone`, `Orientation Tracking`
- visionOS
  `Analytics`, `Custom Events`, `User Profiles`, `Manual View Tracking`, `Crash Reporting`, `Remote Config`, `A/B Testing`, `Application Performance Monitoring`, `User Location`, `Consents`, `Server Configuration`, `Push Notifications`, `Feedback Widgets`, `Star Rating`, `Content Zone`
- macOS
  `Analytics`, `Custom Events`, `User Profiles`, `Manual View Tracking`, `Crash Reporting`, `Remote Config`, `A/B Testing`, `Application Performance Monitoring`, `User Location`, `Consents`, `Server Configuration`, `Push Notifications`
- tvOS
  `Analytics`, `Custom Events`, `User Profiles`, `Manual View Tracking`, `Crash Reporting`, `Remote Config`, `A/B Testing`, `Application Performance Monitoring`, `User Location`, `Consents`, `Server Configuration`, `Automatic View Tracking`
- watchOS
  `Analytics`, `Custom Events`, `User Profiles`, `Manual View Tracking`, `Crash Reporting`, `Remote Config`, `A/B Testing`, `Application Performance Monitoring`, `User Location`, `Consents`, `Server Configuration`

### Can I integrate Countly iOS SDK using CocoaPods?

We keep our `Countly.podspec` file up-to-date, so you can integrate Countly iOS SDK using CocoaPods. But, please make sure you [read our notes](#cocoapods) to avoid issues.

### How can I tell which Countly iOS SDK version I am using?

You can check for `kCountlySDKVersion` constant in Countly iOS SDK source. It is defined as `NSString* const kCountlySDKVersion = @"18.08";`

### What is the difference between Default properties and Custom properties of User Profiles?

User Profiles *(only available in Enterprise Edition)* has two kinds of properties: Default properties and Custom properties.

Default properties are predefined fields like `name`, `username`, `email`, `birth year`, `organization`, `gender`, `phone number` and `profile picture`. They are displayed in their own place in User Profiles section. You can set them using default properties on `Countly.user` singleton ( Ex: `Countly.user.email = @"john@doe.com";` ) and record them using `[Countly.user save];` method.

Custom properties are custom defined key-value pairs. You can set them using `Countly.user.custom` dictionary ( Ex: `Countly.user.custom = @{@"testkey1":@"testvalue1", @"testkey2":@"testvalue2"};` ) and record them using `[Countly.user save];` method as well.

In addition to this, you can use Custom Property Modifiers to set, unset or modify Custom Properties and record your changes using `[Countly.user save];` method again.

For details please see [User Profiles documentation](#user-profiles).

### How can I handle logged in and logged out users?

When a user logs in on your app and you have a uniquely identifiable string for that user (like user ID or email address), you can use it instead of device ID to track all info afterwards, without losing all the data generated by that user so far. You can use `changeDeviceIDWithMerge:`method ( Ex: `[Countly.sharedInstance changeDeviceIDWithMerge:@"user123@example.com"];` ). This will replace previously used device ID on device, and merge all existing data on server.

### Why are events not displayed on Countly Server dashboard?

Events are queued but not sent to server until next `updateSessionPeriod` (60 seconds by default) or `eventSendThreshold` (100 by default) is reached. So, a little delay may be expecting in displaying events on Countly Server dashboard, while still seeing session data immediately.

In addition to this, Countly iOS SDK sends previously stored requests, if any, followed by a `begin_session` request, when it starts. If your app records any events meanwhile, these events will be queued and sent to server when all previously queued requests are successfully completed.

### Is it possible to use Countly iOS SDK with another crash SDK?

The Countly iOS SDK passes a crash on to the handlers it replaced and leaves a crash reporting tool installed after it in place, so it can work next to another crash SDK that does the same. iOS gives a crashing app little time before it terminates, so the handlers that run last may not finish their work. If crash reports matter most, use one crash reporter.

### Why are my test crashes not reported?

If you are running your app with Xcode debugger attached while forcing a test crash, Countly iOS SDK cannot handle the crash as debugger will be intercepting. Please make sure you run your app without Xcode debugger attached.

### How can I manually record push notification custom button actions?

If you have set `doNotShowAlertForNotifications` flag on initial configuration object to handle push notifications manually, you can create your own custom UI to show notification message and action buttons. For this, just implement `- (void) application:(UIApplication *)application didReceiveRemoteNotification:(NSDictionary *)userInfo fetchCompletionHandler:(void (^)(UIBackgroundFetchResult))completionHandler` method in your application's delegate. For details of handling notification manually, please see [Handling Notifications Manually](#manually-handling-notifications) section.

### How can I get rid of compiler warning "No rule to process file"?

If you get `Warning: no rule to process file '../countly-sdk-ios/README.md' of type net.daringfireball.markdown for architecture arm64` in Xcode, it means `README.md` (and/or `CHANGELOG.md`) file is added to `Build Phases > Compile Sources` in your target. Please remove `README.md` from `Compile Sources` list.

### How is Countly affected by Apple's App Tracking Transparency changes?

As Countly is not and has never been doing any tracking, it is not affected by Apple's App Tracking Transparency changes.

Definition of "tracking" by Apple's User Privacy and Data Use guidelines:

“Tracking” refers to linking data collected from your app about a particular end-user or device, such as a user ID, device ID, or profile, with Third-Party Data for targeted advertising or advertising measurement purposes, or sharing data collected from your app about a particular end-user or device with a data broker.

For further information please see [App Privact Details section on Apple Developer website.](https://developer.apple.com/app-store/app-privacy-details/)

### What is the average data size of a Countly iOS SDK request sent to Countly Server?

While there are several types of requests that Countly iOS SDK sends to Countly Server, the most common ones are:

- Begin Session Request: It is sent on every app launch (and session start after coming back from the background), and it includes basic metrics.
  An example Begin Session request (`498 bytes`) :

```bash
http://mycountlyserver.com/i?app_key=0000000000000000000000000000000000000000
&device_id=00000000-0000-0000-0000-000000000000
&timestamp=1534402860000&hour=16&dow=5&tz=540
&sdk_version=18.08&sdk_name=objc-native-ios
&begin_session=1
&metrics=%7B%22_device%22%3A%22iPhone9%2C1%22%2C%22_os%22%3A%22iOS%22%2C%22_os_version%22%3A%2211.4.1%22%2C%22_locale%22%3A%22en_JP%22%2C%22_density%22%3A%22%402x%22%2C%22_resolution%22%3A%22750x1334%22%2C%22_app_version%22%3A%221.0%22%2C%20%22_carrier%22%3A%22NTT%22%7D
```

- Update Session Request: It is sent every 60 seconds by default, but it depends on Countly iOS SDK initial configuration.
  An example Update Session request (`233 bytes`) :

```bash
http://mycountlyserver.com/i?app_key=0000000000000000000000000000000000000000
&device_id=00000000-0000-0000-0000-000000000000
&timestamp=1534402920000&hour=16&dow=5&tz=540
&sdk_version=18.08&sdk_name=objc-native-ios
&session_duration=60
```

- End Session Request: It is sent at the end of a session, when the app goes to background or terminates.
  An example End Session request (`247 bytes`) :

```bash
http://mycountlyserver.com/i?app_key=0000000000000000000000000000000000000000
&device_id=00000000-0000-0000-0000-000000000000
&timestamp=1534402956000&hour=16&dow=5&tz=540
&sdk_version=18.08&sdk_name=objc-native-ios
&session_duration=36
&end_session=1
```

- Other Requests For Events, User Details, Push Notifications, Crash Reporting, View Tracking, Feedbacks, Consents, and some other features: Countly iOS SDK sends various requests with various data sizes. Frequency and size of these requests depend on Countly iOS SDK initial configuration and your app's use cases, as well as the end user.

### What Information is Collected by the SDK?

The following description mentions data that is collected by SDK's to perform their functions and implement the required features. Before any of it is sent to the server, it is stored locally. For further information please have a look to the [collected informations](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HJ5MD0WB97PA9Z04NG2G0AKC) for all SDKs.

### Can I Use the Countly iOS SDK in an App Extension?

No. The Countly iOS SDK does not support widget, share, keyboard, or other app extensions. On iOS, tvOS, and visionOS it calls `UIApplication.sharedApplication`, which Apple does not offer in app extensions, so its source files do not compile in an extension target. The Swift package and the framework can still build there, but the App Store can reject such an app.

The one exception is rich push. `CountlyNotificationService.m` compiles in a Notification Service Extension, so you can use it there as described in [Rich Media](#rich-media).

To track a widget or another extension, pass its data to your app, for example through an app group, and record it there. For the trade-offs, see [widgets and watches](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HABSX9KXYEPGX1AJ5F61Q18D) in A Deeper Look at SDK Concepts.

Apple Watch apps are supported. To set one up, see [watchOS Integration](#watchos-integration).

### What Should I Add to My Privacy Manifest?

Since version 26.8.0, the Countly iOS SDK brings its own privacy manifest, `PrivacyInfo.xcprivacy`, in the Swift package, the CocoaPods pods, and the framework. Xcode adds it to your app's privacy report, so your app's manifest does not repeat what the SDK declares for itself. Your app's manifest still has to declare the APIs and the data that your own code uses.

If you add the SDK's source files to your own target, no manifest comes with them. In that case, your app's manifest also has to declare the entries below.

The SDK's manifest declares the following:

- Device ID (`NSPrivacyCollectedDataTypeDeviceID`), linked to the user, for analytics.
- Performance Data (`NSPrivacyCollectedDataTypePerformanceData`), not linked to the user, for analytics.
- Crash Data (`NSPrivacyCollectedDataTypeCrashData`), not linked to the user, for analytics.
- Other Diagnostic Data (`NSPrivacyCollectedDataTypeOtherDiagnosticData`), linked to the user, for app functionality.
- No tracking and no tracking domains.
- Two required reason APIs: user defaults (`CA92.1`) and disk space (`7D9E.1`).

Performance Data and Crash Data are declared as not linked to the user, because the default device ID does not identify a person. If you set your own user ID or an email address as the device ID, or fill in a user profile, Countly ties this data to that person. In that case, also declare the types you use in your app's manifest, as linked to the user.

The data your app sends through the SDK is yours to declare. Use this table to find the Apple data type for each feature you use:

| Feature | Apple data type |
|---|---|
| Name in a user profile | Name (`NSPrivacyCollectedDataTypeName`) |
| Email in a user profile | Email Address (`NSPrivacyCollectedDataTypeEmailAddress`) |
| Phone number in a user profile | Phone Number (`NSPrivacyCollectedDataTypePhoneNumber`) |
| Picture in a user profile | Photos or Videos (`NSPrivacyCollectedDataTypePhotosorVideos`) |
| Username in a user profile, or your own user ID as the device ID | User ID (`NSPrivacyCollectedDataTypeUserID`) |
| An email address as the device ID, or an email address sent with a rating | Email Address (`NSPrivacyCollectedDataTypeEmailAddress`) |
| Other user properties | The type that matches the value, or Other Data Types (`NSPrivacyCollectedDataTypeOtherDataTypes`) when none does |
| Location as coordinates | Precise Location (`NSPrivacyCollectedDataTypePreciseLocation`), or Coarse Location (`NSPrivacyCollectedDataTypeCoarseLocation`) when your app only has the approximate location or rounds the coordinates to fewer than three decimal places |
| Location as city and country | Coarse Location (`NSPrivacyCollectedDataTypeCoarseLocation`) |
| Location from the IP address, which Countly looks up by default unless you [disable location](#disabling-location) | Coarse Location (`NSPrivacyCollectedDataTypeCoarseLocation`) |
| Events, views, and sessions | Product Interaction (`NSPrivacyCollectedDataTypeProductInteraction`) |
| Events that record a purchase | Purchase History (`NSPrivacyCollectedDataTypePurchaseHistory`), in addition to Product Interaction |
| Ratings and feedback widgets | Other User Content (`NSPrivacyCollectedDataTypeOtherUserContent`) |
| Push notifications | Device ID (`NSPrivacyCollectedDataTypeDeviceID`) for the push token, with app functionality or marketing as the purpose |
| The advertising identifier (IDFA) in indirect attribution | Device ID (`NSPrivacyCollectedDataTypeDeviceID`), with advertising as the purpose |

Each entry in your manifest needs these values:

- **Linked** (`NSPrivacyCollectedDataTypeLinked`): true for data that identifies a person, such as a name or an email address. For other data, true when you set your own user ID or an email address as the device ID, or fill in a user profile. Apple also names the device as a way to link data to a user, so choose true when you are not sure.

- **Tracking** (`NSPrivacyCollectedDataTypeTracking`): false, unless your app uses the data for tracking.

- **Purposes** (`NSPrivacyCollectedDataTypePurposes`): usually analytics (`NSPrivacyCollectedDataTypePurposeAnalytics`), plus any other purpose your app has.

You, as the app's developer, decide what to declare. For the format of the manifest, see Apple's [Describing data use in privacy manifests](https://developer.apple.com/documentation/bundleresources/describing-data-use-in-privacy-manifests). For the meaning of each data type, see [NSPrivacyCollectedDataType](https://developer.apple.com/documentation/bundleresources/app-privacy-configuration/nsprivacycollecteddatatypes/nsprivacycollecteddatatype).

### Why are push notification action events not reported?

Notification action event is recorded when a user interacts with the notification and system calls `didReceiveNotificationResponse:` method.

If you tap on the notification, but still do not get any action events, please check for the following possible problem points:

1. You are setting `UNUserNotificationCenter.currentNotificationCenter`'s delegate manually at some point, so Countly iOS SDK can not handle the notification.
2. `requiresConsent` Flag is enabled on initial config, but consent for Push Notifications feature is not granted (Note that this has nothing to do with iOS notification permission).
3. Notification is not coming from Countly and it does not have any value for `kCountlyPNKeyNotificationID = @"i"` key in it
