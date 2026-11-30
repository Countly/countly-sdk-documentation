---
title: "iOS, watchOS, tvOS & macOS > Other Features and Notes > Custom URLSessionConfiguration"
id: 360037753511
url: https://support.countly.com/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS
section: "SDK Specs"
edited_at: 2026-11-30T13:15:28Z
page: ../../ios-watchos-tvos-macos.md
---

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
