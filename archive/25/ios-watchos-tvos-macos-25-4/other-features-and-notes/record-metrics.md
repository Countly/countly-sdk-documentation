---
title: "iOS, watchOS, tvOS & macOS (25.4) > Other Features and Notes > Record Metrics"
id: 25602113670044
url: https://support.countly.com/hc/en-us/articles/25602113670044-iOS-watchOS-tvOS-macOS-25-4
section: "SDK Archive"
edited_at: 2026-11-03T19:15:27Z
page: ../../ios-watchos-tvos-macos-25-4.md
---

### Record Metrics

Sends a manual metrics request, allowing users to define and send custom metric data and send metrics when needed.

**Objective-C**

```objectivec
NSMutableDictionary *metricsOverride = [NSMutableDictionary dictionary];
metricsOverride[@"_app_version"] = @"5.0";
metricsOverride[@"_os"] = @"CustomOS";

[Countly.sharedInstance recordMetrics:metricsOverride];
// or
[Countly.sharedInstance recordMetrics:nil];
```

**Swift**

```swift
var metricsOverride = [String: String]()
metricsOverride["_app_version"] = "5.0"
metricsOverride["_os"] = "CustomOS"

Countly.sharedInstance().recordMetrics(metricsOverride)
// or
Countly.sharedInstance().recordMetrics(nil)
```

#### Consent

If consents are enabled, this function is controlled by 'CLYConsentMetrics' consent. This consent does not affect any other metrics included in requests sent by the SDK.
