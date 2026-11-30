---
title: "Java > Other Features and Notes > Backoff Mechanism"
id: 360037813891
url: https://support.countly.com/hc/en-us/articles/360037813891-Java
section: "SDK Specs"
edited_at: 2026-11-30T13:35:26Z
page: ../../java.md
---

### Backoff Mechanism

The SDK includes a backoff mechanism that temporarily pauses sending requests when the server is slow, which gives a busy server room to recover. It is enabled by default. When the server takes 10 seconds or longer to answer a request, the request is not older than 24 hours, and at most half of the request queue size is still queued, the SDK pauses sending for 60 seconds. The SDK behavior settings can change these values and turn the mechanism on or off. It does not apply in backend mode.

To disable it:

```java
config.disableBackoffMechanism();
```

For a detailed explanation of how the backoff mechanism works and when it triggers, see the [full documentation here](https://support.countly.com/hc/en-us/articles/9290669873305#h_05JJ9EJ330VBFVZRZEWZYSZT30).
