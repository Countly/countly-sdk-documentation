---
title: "iOS, watchOS, tvOS & macOS > Other Features and Notes > Event Send Threshold"
id: 360037753511
url: https://support.countly.com/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS
section: "SDK Specs"
edited_at: 2026-11-30T13:15:28Z
page: ../../ios-watchos-tvos-macos.md
---

### Event Send Threshold

You can specify the `eventSendThreshold` on the `CountlyConfig` object before starting Countly. It is used to send **events** requests to the server when the number of recorded events reaches the threshold without waiting for the next update session request. If the `eventSendThreshold` is not explicitly set, the default setting will be at **100** on every platform.

**Objective-C**

```objectivec
config.eventSendThreshold = 5;
```

**Swift**

```swift
config.eventSendThreshold = 5
```
