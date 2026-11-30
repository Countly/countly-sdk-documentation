---
title: "Java (24.1) > Crash Reporting"
id: 30154812116508
url: https://support.countly.com/hc/en-us/articles/30154812116508-Java-24-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:25Z
page: ../java-24-1.md
---

## Crash Reporting

The Countly Java SDK has the ability to collect [crash reports](https://support.countly.com/hc/en-us/articles/4404213566105), which you may examine and resolve later on the server. The SDK can collect unhandled exceptions by default if the consent for crash reporting is given. You can reach all crash-related functionality from the returned interface on:

```java
Countly.instance().crashes()
```

### Automatic Crash Handling

Automatic crash handling is enabled by default. To disable it call this method on the config object during initialization:

```java
config.disableUnhandledCrashReporting();
```

### Handled Exceptions

You might catch an exception or similar error during your app’s runtime. To report them use the following method:

```java
Countly.instance().crashes().recordHandledException(Throwable t);

// Or you can also add segment to be recorded with the error
Countly.instance().crashes().recordHandledException(Throwable t, Map<String, Object> segment);
```

If you have handled an exception and it turns out to be fatal to your app, you may use this call:

```java
Countly.instance().crashes().recordUnhandledException(Throwable t);

// Or you can also add segment to be recorded with the error
Countly.instance().crashes().recordUnhandledException(Throwable t, Map<String, Object> segment);
```

### Crash Breadcrumbs

Throughout your app you can leave crash breadcrumbs which would describe previous steps that were taken in your app before the crash. After a crash happens, they will be sent together with the crash report.

Following command adds crash breadcrumb:

```java
Countly.instance().crashes().addCrashBreadcrumb(String record);
```

The maximum breadcrumb limit is 100. To change the maximum limit use this method during initialization:

```java
config.setMaxBreadcrumbCount(int maxBreadcrumbCount);
```
