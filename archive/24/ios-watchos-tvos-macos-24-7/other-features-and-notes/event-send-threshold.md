---
title: "iOS, watchOS, tvOS & macOS (24.7) > Other Features and Notes > Event Send Threshold"
id: 18155738523292
url: https://support.countly.com/hc/en-us/articles/18155738523292-iOS-watchOS-tvOS-macOS-24-7
section: "SDK Archive"
edited_at: 2026-11-03T19:15:35Z
page: ../../ios-watchos-tvos-macos-24-7.md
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
