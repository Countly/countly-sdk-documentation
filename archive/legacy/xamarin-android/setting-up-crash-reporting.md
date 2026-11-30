---
title: "Xamarin (Android) > Setting up crash reporting"
id: 360037813691
url: https://support.countly.com/hc/en-us/articles/360037813691-Xamarin-Android
section: "SDK Archive"
edited_at: 2026-05-19T10:46:19Z
page: ../xamarin-android.md
---

## Setting up crash reporting

Countly SDK for Android has an ability to collect [crash reports](http://resources.count.ly/docs/introduction-to-crash-reporting-and-analytics) which you can examine and resolve later on the server.

### Enabling crash reporting

Following function enables crash reporting, that will automatically catch uncaught Java exceptions.

```java
Countly.SharedInstance().EnableCrashReporting();
```

### Adding a custom key-value segment to a crash report

You can add a key/value segments to crash report, like for example, which specific library or framework version you used in your app, so you can figure out if there is any correlation between specific library or other segment and crash reports.

Use the following function for this purpose:

```csharp
Countly.SharedInstance().SetCustomCrashSegments(Dictionary<String, String> segments);
```

### Adding breadcrumbs

Following command adds crash breadcrumb like log record to the log that will be send together with crash report.

```csharp
Countly.SharedInstance().AddCrashLog(String record);
```

### Logging handled exceptions

You can also log handled exceptions on monitor how and when they are happening with the following command:

```csharp
Countly.SharedInstance().LogException(Exception exception);
```
