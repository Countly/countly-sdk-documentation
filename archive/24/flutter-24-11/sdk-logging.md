---
title: "Flutter (24.11) > SDK Logging"
id: 18335589589532
url: https://support.countly.com/hc/en-us/articles/18335589589532-Flutter-24-11
section: "SDK Archive"
edited_at: 2026-11-03T19:15:33Z
page: ../flutter-24-11.md
---

## SDK Logging

If logging is enabled, then our SDK will print out debug messages about its internal state and encountered problems.

We advise doing this while implementing Countly features in your application.

```dart
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setLoggingEnabled(true);
```

For more information on where to find the SDK logs you can check the documentation [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#h_01HABSX9KXC5S8Q1NQWDZ33HXC).
