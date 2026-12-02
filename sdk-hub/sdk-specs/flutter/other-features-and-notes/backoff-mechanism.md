---
title: "Flutter > Other Features and Notes > Backoff Mechanism"
id: 360037944212
url: https://support.countly.com/hc/en-us/articles/360037944212-Flutter
section: "SDK Specs"
edited_at: 2026-12-02T01:37:51Z
page: ../../flutter.md
---

### Backoff Mechanism

The SDK includes a backoff mechanism that temporarily pauses sending requests when the server is slow or unresponsive. This helps reduce server load and avoid unnecessary retries. It’s enabled by default but can be disabled if needed.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.disableBackoffMechanism();
```

For a detailed explanation of how the backoff mechanism works and when it triggers, see the [full documentation here](https://support.countly.com/hc/en-us/articles/9290669873305#h_05JJ9EJ330VBFVZRZEWZYSZT30).
