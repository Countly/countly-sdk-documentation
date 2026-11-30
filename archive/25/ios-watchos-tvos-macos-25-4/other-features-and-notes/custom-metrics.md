---
title: "iOS, watchOS, tvOS & macOS (25.4) > Other Features and Notes > Custom Metrics"
id: 25602113670044
url: https://support.countly.com/hc/en-us/articles/25602113670044-iOS-watchOS-tvOS-macOS-25-4
section: "SDK Archive"
edited_at: 2026-11-03T19:15:27Z
page: ../../ios-watchos-tvos-macos-25-4.md
---

### Custom Metrics

For overriding default metrics or adding extra ones that are sent with `begin_session` requests, you can use `customMetrics`dictionary on the `CountlyConfig` object.

Custom metrics should be an `NSDictionary`, with keys and values are both `NSString` 's only.

**Objective-C**

```objectivec
config.customMetrics = @{@"key": @"value"};
```

**Swift**

```swift
config.customMetrics = ["key": "value"];
```

For overriding default metrics, keys should be one of the `CLYMetricKey` 's:

```bash
CLYMetricKeyDevice
CLYMetricKeyOS
CLYMetricKeyOSVersion
CLYMetricKeyAppVersion
CLYMetricKeyCarrier
CLYMetricKeyResolution
CLYMetricKeyDensity
CLYMetricKeyLocale
CLYMetricKeyHasWatch
CLYMetricKeyInstalledWatchApp
```

**Objective-C**

```objectivec
config.customMetrics = @{CLYMetricKeyAppVersion: @"1.2.3"};
```

**Swift**

```swift
config.customMetrics = [CLYMetricKeyAppVersion: "1.2.3"];
```
