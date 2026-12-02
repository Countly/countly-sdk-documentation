---
title: "Flutter (26.1) > SDK Logging"
id: 32257913509404
url: https://support.countly.com/hc/en-us/articles/32257913509404-Flutter-26-1
section: "SDK Archive"
edited_at: 2026-12-01T16:18:37Z
page: ../flutter-26-1.md
---

## SDK Logging

If logging is enabled, then our SDK will print out debug messages about its internal state and encountered problems.

We advise doing this while implementing Countly features in your application.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setLoggingEnabled(true);
```

For more information on where to find the SDK logs you can check the documentation [here](https://support.countly.com/hc/en-us/articles/21273428876700#h_01HABSX9KXC5S8Q1NQWDZ33HXC).
