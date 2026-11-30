---
title: "iOS, watchOS, tvOS & macOS (25.1) > Other Features and Notes > Event Send Threshold"
id: 19627972441500
url: https://support.countly.com/hc/en-us/articles/19627972441500-iOS-watchOS-tvOS-macOS-25-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:32Z
page: ../../ios-watchos-tvos-macos-25-1.md
---

### Event Send Threshold

You can specify the `eventSendThreshold` on the `CountlyConfig` object before starting Countly. It is used to send **events** requests to the server when the number of recorded events reaches the threshold without waiting for the next update session request. If the `eventSendThreshold` is not explicitly set, the default setting will be at **10** for iOS, tvOS & macOS, and **3** for watchOS.

**Objective-C**

```objectivec
config.eventSendThreshold = 5;
```

**Swift**

```swift
config.eventSendThreshold = 5
```
