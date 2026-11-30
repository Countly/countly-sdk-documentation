---
title: "Java (23.10) > Crash Reporting"
id: 28213661170073
url: https://support.countly.com/hc/en-us/articles/28213661170073-Java-23-10
section: "SDK Archive"
edited_at: 2026-11-03T19:15:41Z
page: ../java-23-10.md
---

## Crash Reporting

The Countly Java SDK has the ability to collect [crash reports](https://support.count.ly/hc/en-us/articles/4404213566105), which you may examine and resolve later on the server. The SDK can collect unhandled exceptions by default if the consent for crash reporting is given.

### Handled Exceptions

You may catch an exception during application runtime. You might report with these functions:

```java
Countly.instance().addCrashReport(Throwable t, boolean fatal);
```

If you want to add additional information like segmentation, logs, or names of exceptions to inspect it in a detailed way later on, you can use the below function.

```java
Countly.instance().addCrashReport(Throwable t, boolean fatal, String name, Map<String, String> segments, String... logs);
```
