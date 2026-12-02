---
title: "iOS, watchOS, tvOS & macOS > Other Features and Notes > Always using the POST method"
id: 360037753511
url: https://support.countly.com/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS
section: "SDK Specs"
edited_at: 2026-12-02T01:37:49Z
page: ../../ios-watchos-tvos-macos.md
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
