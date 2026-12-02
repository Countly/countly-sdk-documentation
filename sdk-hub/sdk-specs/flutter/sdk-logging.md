---
title: "Flutter > SDK Logging"
id: 360037944212
url: https://support.countly.com/hc/en-us/articles/360037944212-Flutter
section: "SDK Specs"
edited_at: 2026-12-02T01:37:51Z
page: ../flutter.md
---

## SDK Logging

If logging is enabled, then our SDK will print out debug messages about its internal state and encountered problems.

We advise doing this while implementing Countly features in your application.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setLoggingEnabled(true);
```

For more information on where to find the SDK logs you can check the documentation [here](https://support.countly.com/hc/en-us/articles/21273428876700#h_01HABSX9KXC5S8Q1NQWDZ33HXC).

In Android, to keep the console logs of the SDK off in release builds, even when logging is enabled, use:

```java
config.disableSDKLoggingInProduction();
```

This affects only the console output. A log listener keeps receiving the messages.

### Log Listener

To receive the log messages of the SDK in your app, for example to forward them to your own logging, set a log listener during initialization. The listener gets every log message and its level, also when logging is disabled. On the web, it gets only the messages of the Flutter layer, not the messages of the Web SDK.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setLogListener((String message, LogLevel level) {
  // forward the message to your own logging
});
```

The SDK calls the listener inside its own calls. Return quickly from the listener, and do not call the SDK from it.
