---
title: "iOS, watchOS, tvOS & macOS (25.1) > SDK Logging / Debug Mode"
id: 19627972441500
url: https://support.countly.com/hc/en-us/articles/19627972441500-iOS-watchOS-tvOS-macOS-25-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:32Z
page: ../ios-watchos-tvos-macos-25-1.md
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

For more information on where to find the SDK logs you can check the documentation [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#h_01HABSX9KXC5S8Q1NQWDZ33HXC).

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
