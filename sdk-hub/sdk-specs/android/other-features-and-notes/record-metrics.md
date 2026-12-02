---
title: "Android > Other Features and Notes > Record Metrics"
id: 360037754031
url: https://support.countly.com/hc/en-us/articles/360037754031-Android
section: "SDK Specs"
edited_at: 2026-12-02T01:37:46Z
page: ../../android.md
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
