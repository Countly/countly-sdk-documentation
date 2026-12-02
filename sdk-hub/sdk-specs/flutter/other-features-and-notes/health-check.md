---
title: "Flutter > Other Features and Notes > Health Check"
id: 360037944212
url: https://support.countly.com/hc/en-us/articles/360037944212-Flutter
section: "SDK Specs"
edited_at: 2026-12-02T01:37:51Z
page: ../../flutter.md
---

### Health Check

Once per initialization, the SDK sends a health check request to the Countly Server. It reports the error and warning counts of the SDK, its log codes, the status code and error of the last failed request, the backoff counts, and which SDK features the app uses. To disable the health check in Android and iOS:

```java
config.disableHealthCheck();
```
