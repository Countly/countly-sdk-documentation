---
title: "Java (26.8) > SDK Logging Mode"
id: 32219264374812
url: https://support.countly.com/hc/en-us/articles/32219264374812-Java-26-8
section: "SDK Archive"
edited_at: 2026-11-30T13:34:18Z
page: ../java-26-8.md
---

## SDK Logging Mode

The first thing you should do while integrating our SDK is enable logging. If logging is enabled, the Countly Java SDK will print out debug messages about its internal state and encountered problems. The SDK will print these debug messages to the console.

Set `setLoggingLevel` on the config object to enable logging:

```java
File targetFolder = new File("d:\\__COUNTLY\\java_test\\");

Config config = new Config("http://YOUR.SERVER.COM", "YOUR_APP_KEY", targetFolder)
  .setLoggingLevel(Config.LoggingLevel.DEBUG);
```

This logging level would not influence the log listener. That will always receive all the printed logs event if the logging level is "OFF."

### Log Listener

To listen to the SDK's internal logs, you can call `setLogListener` on the `Config` Object. If set, SDK will forward its internal logs to this listener regardless of SDK's `loggingLevel` .

```java
config.setLogListener((logMessage, logLevel) -> {
  //print log
});
```
