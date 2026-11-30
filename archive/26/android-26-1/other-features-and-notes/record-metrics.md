---
title: "Android (26.1) > Other Features and Notes > Record Metrics"
id: 31949019678108
url: https://support.countly.com/hc/en-us/articles/31949019678108-Android-26-1
section: "SDK Archive"
edited_at: 2026-11-19T10:08:37Z
page: ../../android-26-1.md
---

### Record Metrics

Sends a manual metrics request, allowing users to define and send custom metric data and send metrics when needed.

```java
Map<String, String> metricsOverride = new ConcurrentHashMap<String, String>();
metricsOverride.put("_app_version", "5.0");
metricsOverride.put("_os", "CustomOS");

Countly.sharedInstance().requestQueue().recordMetrics(metricsOverride);
// or
Countly.sharedInstance().requestQueue().recordMetrics(null);
```

#### Consent

If consents are enabled, this function is controlled by 'metrics' consent. This consent does not affect any other metrics included in requests sent by the SDK.
