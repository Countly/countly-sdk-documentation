---
title: "Android (26.1) > Other Features and Notes > Custom Metrics"
id: 31949019678108
url: https://support.countly.com/hc/en-us/articles/31949019678108-Android-26-1
section: "SDK Archive"
edited_at: 2026-11-19T10:08:37Z
page: ../../android-26-1.md
---

### Custom Metrics

During some specific circumstances, like beginning a session or requesting remote config, the SDK is sending device metrics.

It is possible for you to either override the sent metrics (like the application version for some specific variant) or provide either your own custom metrics. If you are providing your own custom metrics, you would need your own custom plugin server-side which would interpret it appropriately. If there is no plugin to handle those custom values, they will be ignored. You can set these custom metrics while initializing the Countly SDK.

```java
//provide custom metric values
CountlyConfig config = ... // configuration related to implementation

Map<String, String> metricOverride = new HashMap<>();
metricOverride.put("SomeKey", "123");
metricOverride.put("_app_version", "custom_version-123");

config.setMetricOverride(metricOverride);
```

For more information on the specific metric keys used by Countly, check [here](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HABT18WWYQ2QYPZY3GHZBA9B).
