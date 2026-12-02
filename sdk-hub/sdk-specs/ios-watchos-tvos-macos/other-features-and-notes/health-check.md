---
title: "iOS, watchOS, tvOS & macOS > Other Features and Notes > Health Check"
id: 360037753511
url: https://support.countly.com/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS
section: "SDK Specs"
edited_at: 2026-12-02T01:37:49Z
page: ../../ios-watchos-tvos-macos.md
---

### Health Check

Once per start, the SDK sends a health check request to the Countly server. It reports the SDK's error and warning counts, its log codes, the status code and error of the last failed request, the backoff counts, and how often the app calls the SDK's session, event, view and crash methods. With the metrics consent, it also sends the app version. While consent is required, the calls of a feature are counted only with that feature's consent. When the SDK starts in temporary device ID mode, it sends the health check once that mode ends.

From version 26.8.1, you can disable the health check:

**Objective-C**

```objectivec
config.disableHealthCheck = YES;
```

**Swift**

```swift
config.disableHealthCheck = true
```

The SDK then keeps counting, but it does not send the health check.
