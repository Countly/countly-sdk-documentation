---
title: "iOS, watchOS, tvOS & macOS (26.1) > Other Features and Notes > Request Timeout Duration"
id: 31218713837468
url: https://support.countly.com/hc/en-us/articles/31218713837468-iOS-watchOS-tvOS-macOS-26-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:23Z
page: ../../ios-watchos-tvos-macos-26-1.md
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
