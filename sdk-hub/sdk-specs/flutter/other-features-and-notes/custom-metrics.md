---
title: "Flutter > Other Features and Notes > Custom Metrics"
id: 360037944212
url: https://support.countly.com/hc/en-us/articles/360037944212-Flutter
section: "SDK Specs"
edited_at: 2026-12-02T01:37:51Z
page: ../../flutter.md
---

### Custom Metrics

When a session begins, the SDK sends device metrics. In Android and iOS, you can override the sent metrics, for example the application version for a specific variant, or add your own custom metrics. If you add custom metrics, you need your own server-side plugin that reads them. Without such a plugin, the server ignores them.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setMetricOverride({"SomeKey": "123", "_app_version": "custom_version-123"});
```

An overridden `_app_version` applies to every request in Android, and only to the session metrics in iOS. For the metric keys that Countly uses, see [here](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HABT18WWYQ2QYPZY3GHZBA9B).
