---
title: "Android (26.1) > SDK Logging"
id: 31949019678108
url: https://support.countly.com/hc/en-us/articles/31949019678108-Android-26-1
section: "SDK Archive"
edited_at: 2026-11-19T10:08:37Z
page: ../android-26-1.md
---

## SDK Logging

The first thing you should do while integrating our SDK is enable logging. If logging is enabled, then our SDK will print out debug messages about its internal state and encountered problems. Those messages may be screened in logcat and may use Android's internal log calls.

Call `setLoggingEnabled` on the config class to enable logging:

```java
CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
config.setLoggingEnabled(true);
```

For more information on where to find the SDK logs you can check the documentation [here](https://support.countly.com/hc/en-us/articles/900000908046#h_01HABSX9KXC5S8Q1NQWDZ33HXC).

If you want to make sure the SDK keeps its console (logcat) logging disabled in production builds, even when logging is enabled through `setLoggingEnabled`, call this on the config object:

```java
config.disableSDKLoggingInProduction();
```

A production build is detected as one that is not flagged debuggable in its application info. This only affects console output. A log listener provided through `setLogListener` keeps receiving logs.
