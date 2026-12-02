---
title: "iOS, watchOS, tvOS & macOS > Other Features and Notes > Request Timeout Duration"
id: 360037753511
url: https://support.countly.com/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS
section: "SDK Specs"
edited_at: 2026-12-02T01:37:49Z
page: ../../ios-watchos-tvos-macos.md
---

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
