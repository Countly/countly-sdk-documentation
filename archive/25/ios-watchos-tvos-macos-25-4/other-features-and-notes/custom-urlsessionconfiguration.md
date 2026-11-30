---
title: "iOS, watchOS, tvOS & macOS (25.4) > Other Features and Notes > Custom URLSessionConfiguration"
id: 25602113670044
url: https://support.countly.com/hc/en-us/articles/25602113670044-iOS-watchOS-tvOS-macOS-25-4
section: "SDK Archive"
edited_at: 2026-11-03T19:15:27Z
page: ../../ios-watchos-tvos-macos-25-4.md
---

### Custom URLSessionConfiguration

For additional networking settings, you can optionally set a custom `URLSessionConfiguration` on the `CountlyConfig` object, to be used with all requests sent to Countly Server.

If `URLSessionConfiguration` is not set, `NSURLSessionConfiguration`'s `defaultSessionConfiguration` will be used by default.

**Objective-C**

```objectivec
config.URLSessionConfiguration = NSURLSessionConfiguration.ephemeralSessionConfiguration;
```

**Swift**

```bash
config.URLSessionConfiguration = URLSessionConfiguration.ephemeral
```

In addition to the initial configuration, you can also change URLSessionConfiguration later using:

**Objective-C**

```objectivec
[Countly.sharedInstance setNewURLSessionConfiguration:newURLSessionConfiguration];
```

**Swift**

```bash
Countly.sharedInstance().setNewURLSessionConfiguration(newURLSessionConfiguration)
```
