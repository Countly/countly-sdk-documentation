---
title: "Android (20.04) > Crash reporting"
id: 900004313263
url: https://support.countly.com/hc/en-us/articles/900004313263-Android-20-04
section: "SDK Archive"
edited_at: 2026-12-01T10:10:32Z
page: ../android-20-04.md
---

## Crash reporting

The Countly SDK for Android has the ability to collect [crash reports](http://resources.count.ly/docs/introduction-to-crash-reporting-and-analytics), which you may examine and resolve later on the server.

### Enabling automatic crash reporting

To enable automatic crash reporting, call the following function on the config object. After init, this will enable crash reporting, which will automatically catch uncaught Java exceptions. They will be sent to the dashboard once the app is launched again and the SDK is initiated.

```java
config.enableCrashReporting();
```

### Adding a custom key-value segment to a crash report

You may add a key/value segment to crash reports. For example, you could set which specific library or framework version you used in your app. You may then figure out if there is any correlation between the specific library or another segment and the crash reports.

Use the following function for this purpose:

```java
config.setCustomCrashSegment(Map<String, String> segments)
```

### Accessing crash-related functionality

In the SDK all crash-related functionality can be browsed from the returned interface on:

```java
Countly.sharedInstance().crashes()
```

### Adding breadcrumbs

Throughout your app you can leave crash breadcrumbs which would describe previous steps that were taken in your app before the crash. After a crash happens, they will be sent together with the crash report.

Following the command adds crash breadcrumb:

```java
Countly.sharedInstance().crashes().addCrashBreadcrumb(String record)
```

### Logging handled exceptions

You might catch an exception or similar error during your app’s runtime.

You may also log these handled exceptions to monitor how and when they are happening with the following command:

```java
Countly.sharedInstance().crashes().recordHandledException(Exception exception);
```

If you have handled an exception and it turns out to be fatal to your app, you may use this call:

```java
Countly.sharedInstance().crashes().recordUnhandledException(Exception exception);
```

### Recording all threads

If you would like to record the state of all other threads during an uncaught exception or during the recording of a handled exception, you can call this during init:

```
config.setRecordAllThreadsWithCrash();
```

### Crash filtering

There might be cases where a crash could contain sensitive information. For such situations, there is a crash filtering option. You can provide a callback which will be called every time a crash is recorded. It gets the string value of the crash, which would be sent to the server, and should return "true" if the crash should not be sent to the server:

```
config.setCrashFilterCallback(new CrashFilterCallback() {
    @Override
    public boolean filterCrash(String crash) {
        //returns true if the crash should be ignored
        return crash.contains("secret");
    }
})
```
