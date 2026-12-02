---
title: "iOS, watchOS, tvOS & macOS > Crash Reporting"
id: 360037753511
url: https://support.countly.com/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS
section: "SDK Specs"
edited_at: 2026-12-02T01:37:49Z
page: ../ios-watchos-tvos-macos.md
---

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

There is a limit for the number of crash logs to be stored on the device. Have a look [here](../ios-watchos-tvos-macos.md#always-using-the-post-method) to configure its limit.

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

- **crashMetric**: Crash related [metrics](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HJ5V4WX0XFP7FC8ETDC3B96M) recorded by the SDK.

You can modify or filter the crash using the getter and setter methods provided by the CountlyCrashData. After modifying the crash, to send the crash to the server, you should return 'false.' If the callback returns 'true' the crash will be discarded:

**Objective-C**

```objectivec
#import "Countly.h"

- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary *)launchOptions
{
  CountlyConfig *config = CountlyConfig.new;
  config.appKey         = @"YOUR_APP_KEY";
  config.host           = @"https://YOUR_COUNTLY_SERVER";

  [config.crashes setCrashFilterCallback:^BOOL(CountlyCrashData *crash) {
    if (!crash)
    {
      return NO;
    }

    // You may want to omit a secret from the stack trace to protect it
    NSString *stackTrace = crash.stackTrace;
    stackTrace           = [stackTrace stringByReplacingOccurrencesOfString:@"secret" withString:@"*****"];
    crash.stackTrace     = stackTrace;

    // Or if crash segmentation contains a secret key, it can be omitted
    NSMutableDictionary *crashSegmentation = [crash.crashSegmentation mutableCopy];
    if (crashSegmentation[@"secret"])
    {
      // You can change if a crash is handled or not
      crash.fatal = NO;
      // The secret value could be overridden easily to protect it
      crashSegmentation[@"secret"] = @"*****";
    }
    crash.crashSegmentation = crashSegmentation;

    // Maybe when reporting crashes, only a device permitted to report the crashes for testing or debugging
    NSDictionary *crashMetrics = crash.crashMetrics;
    NSString     *device       = crashMetrics[@"_device"];
    if ([device isKindOfClass:[NSString class]])
    {
      // If metrics has a device other than an iOS, discard crash
      return ![device isEqualToString:@"iOS"];
    }
    else
    {
      // If value not found or not a string, discard the crash
      return YES;
    }
  }];

  [Countly.sharedInstance startWithConfig:config];

  return YES;
}
```

**Swift**

```swift
import Countly

func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplicationLaunchOptionsKey: Any]?) - Bool
{
  let config: CountlyConfig = CountlyConfig()
  config.appKey = "YOUR_APP_KEY"
  config.host = "https://YOUR_COUNTLY_SERVER"
  
  let crashFilterBlock: (CountlyCrashData?) - Bool = { crash in
    guard let crash = crash else { 
      return false 
    }
   
    // You may want to omit a secret from the stack trace to protect it
    var stackTrace = crash.stackTrace 
    stackTrace = stackTrace.replacingOccurrences(of: "secret", with: "*****") 
    crash.stackTrace = stackTrace
  
    // or if crash segmentation contains a secret key, it can be omitted
    var crashSegmentation = crash.crashSegmentation 
    if crashSegmentation["secret"] != nil {
      // You can change if a crash is handled or not crash.fatal = false
      // The secret value could be overridden easily to protect it
      crashSegmentation["secret"] = "*****"
    }
  
    // Maybe when reporting crashes, only a device permitted to report the crashes for testing or debugging
    let crashMetrics = crash.crashMetrics
    if let device = crashMetrics["_device"] as? String {
      // if metrics has a device other than an iOS, discard crash
      return device != "iOS" 
    } else {
        // if value not found or not a string, discard the crash
        return true
    }
  }
  
  config.crashes().crashFilterCallback = crashFilterBlock
  Countly.sharedInstance().start(with: config)

  return true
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

![](https://archive.count.ly/images/guide/6dcebf7-Screen_Shot_2017-09-11_at_12.23.12.png)

Then, add the following snippet:

```bash
COUNTLY_DSYM_UPLOADER=$(/usr/bin/find $SRCROOT -name "countly_dsym_uploader.sh" | head -n 1)
sh "$COUNTLY_DSYM_UPLOADER" "https://YOUR_COUNTLY_SERVER" "YOUR_APP_KEY"
```

Starting from **Xcode 15** you would need to add an `Input Files` entry to the `Run Script` section like this:

```bash
${DWARF_DSYM_FOLDER_PATH}/${DWARF_DSYM_FILE_NAME}/Contents/Resources/DWARF/${PRODUCT_NAME}
```

This will make sure the symbolication folder is usable for the script.

Next, select the checkbox`Run script only when installing`.

![](https://archive.count.ly/images/guide/2e1174c-db851a5-Screen_Shot_2017-09-11_at_12.31.14.png)

**Note:** Do not forget to replace your server and app key.

By default, Xcode will generate dSYM files for the Release build configuration, and the `countly_dsym_uploader` script will handle the uploading automatically. You can check for the results on the Report Navigator within Xcode. If the dSYM upload has completed successfully, you will see the`[Countly] dSYM upload successfully completed.`message.

![](https://archive.count.ly/images/guide/4ac2acd-update-img.png)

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
