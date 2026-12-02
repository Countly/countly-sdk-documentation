---
title: "iOS, watchOS, tvOS & macOS > SDK Logging / Debug Mode"
id: 360037753511
url: https://support.countly.com/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS
section: "SDK Specs"
edited_at: 2026-12-02T01:37:49Z
page: ../ios-watchos-tvos-macos.md
---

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
