---
title: "Android > Other Features and Notes > Health Check"
id: 360037754031
url: https://support.countly.com/hc/en-us/articles/360037754031-Android
section: "SDK Specs"
edited_at: 2026-11-30T13:15:31Z
page: ../../android.md
---

### Health Check

Once per initialization, the SDK sends a health check request to the Countly Server. It reports the SDK's error and warning counts, its log codes, the last failed request's status code and error, the backoff counts, and which SDK features the app uses. With the metrics consent, it also sends the device metrics. While consent is required, the calls of a feature are counted only with that feature's consent. To disable the health check:

```java
config.disableHealthCheck();
```
