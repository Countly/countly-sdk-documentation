---
title: "Java > SDK Logging Mode"
id: 360037813891
url: https://support.countly.com/hc/en-us/articles/360037813891-Java
section: "SDK Specs"
edited_at: 2026-12-28T09:26:53Z
page: ../java.md
---

## SDK Logging Mode

The first thing you should do while integrating our SDK is enable logging. If logging is enabled, the Countly Java SDK will print out debug messages about its internal state and encountered problems. The SDK will print these debug messages to the console.

Set `setLoggingLevel` on the config object to enable logging:

```java
File targetFolder = new File("d:\\__COUNTLY\\java_test\\");
targetFolder.mkdirs();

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
