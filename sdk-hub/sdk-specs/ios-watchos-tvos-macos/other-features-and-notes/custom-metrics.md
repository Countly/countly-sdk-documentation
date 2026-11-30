---
title: "iOS, watchOS, tvOS & macOS > Other Features and Notes > Custom Metrics"
id: 360037753511
url: https://support.countly.com/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS
section: "SDK Specs"
edited_at: 2026-11-30T13:15:28Z
page: ../../ios-watchos-tvos-macos.md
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
