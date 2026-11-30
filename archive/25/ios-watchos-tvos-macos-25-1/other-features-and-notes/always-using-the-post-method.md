---
title: "iOS, watchOS, tvOS & macOS (25.1) > Other Features and Notes > Always using the POST method"
id: 19627972441500
url: https://support.countly.com/hc/en-us/articles/19627972441500-iOS-watchOS-tvOS-macOS-25-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:32Z
page: ../../ios-watchos-tvos-macos-25-1.md
---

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
