---
title: "Flutter (20.04.2) > Crash reporting"
id: 900005264923
url: https://support.countly.com/hc/en-us/articles/900005264923-Flutter-20-04-2
section: "SDK Archive"
edited_at: 2026-05-19T16:04:48Z
page: ../flutter-20-04-2.md
---

## Crash reporting

This feature allows the Countly SDK to record crash reports of either encountered issues of exceptions which cause your application to crash. Those reports will be sent to your Countly server for further inspection.

If a crash report can not be delivered to the server (e.g. no internet connection, unavailable server), then SDK stores the crash report locally in order to try again later.

### Enabling crash reporting

If you want to enable automatic unhandled crash reporting, you need to call this before init:

```
Countly.enableCrashReporting()
```

By doing that it will automatically catch all errors that are thrown from within the Flutter framework.

If you want to catch Dart errors, run your app inside a Zone and supply `Countly.recordDartError` to the `onError` parameter:

> [!NOTE]
> **Minimum Countly SDK Version**
>
> This feature is only supported by the minimum SDK version 20.04.1.

```
void main() {
  runZonedGuarded<Future<void>>(() async {
    runApp(MyApp());
  }, Countly.recordDartError);
}
```

### Adding a custom key-value segment to a crash report

You may add a key/value segment to crash reports. For example, you could set which specific library or framework version you used in your app. You may then figure out if there is any correlation between the specific library or another segment and the crash reports.

> [!NOTE]
> **Minimum Countly SDK Version**
>
> This feature is only supported by the minimum SDK version 20.04.1.

The following call will add the provided segmentation to all recorded crashes. Use the following function for this purpose:

```
Countly.setCustomCrashSegment(Map<String, Object> segments);
```

### Adding breadcrumbs

Throughout your app, you can leave crash breadcrumbs which would describe previous steps that were taken in your app before the crash. After a crash happens, they will be sent together with the crash report.

Following the command adds crash breadcrumb:

```
Countly.addCrashLog(String logs)
```

### Logging an exceptions

There are multiple ways you could report a handled exception/error to Countly.

This call does not add a stacktrace automatically if it's needed, it should already be added to the exception variable, a potential use case would be to provide `exception.toString()`

```
Countly.logException(String exception, bool nonfatal, [Map<String, Object> segmentation])
```

> [!NOTE]
> **Minimum Countly SDK Version**
>
> The following calls are only supported starting from the SDK version 20.04.1.

The issue is recorded with a provided Exception object. If no stacktrace is set,`StackTrace.current` will be used.

```
Countly.logExceptionEx(Exception exception, bool nonfatal, {StackTrace stacktrace, Map<String, Object> segmentation})
```

The exception/error is recorded through a string message. If no stack trace is provided, `StackTrace.current` will be used.

```
Countly.logExceptionManual(String message, bool nonfatal, {StackTrace stacktrace, Map<String, Object> segmentation})
```
