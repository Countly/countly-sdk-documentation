---
title: "Flutter (24.4) > SDK Logging"
id: 34539364044697
url: https://support.countly.com/hc/en-us/articles/34539364044697-Flutter-24-4
section: "SDK Archive"
edited_at: 2024-07-02T12:10:12Z
page: ../flutter-24-4.md
---

## SDK Logging

If logging is enabled, then our SDK will print out debug messages about its internal state and encountered problems.

We advise doing this while implementing Countly features in your application.

```dart
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setLoggingEnabled(true);
```

For more information on where to find the SDK logs you can check the documentation [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#h_01HABSX9KXC5S8Q1NQWDZ33HXC).
