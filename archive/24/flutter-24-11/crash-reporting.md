---
title: "Flutter (24.11) > Crash Reporting"
id: 18335589589532
url: https://support.countly.com/hc/en-us/articles/18335589589532-Flutter-24-11
section: "SDK Archive"
edited_at: 2026-11-03T19:15:33Z
page: ../flutter-24-11.md
---

## Crash Reporting

This feature allows the Countly SDK to record crash reports of either encountered issues or exceptions which cause your application to crash. Those reports will be sent to your Countly server for further inspection.

If a crash report can not be delivered to the server (e.g. no internet connection, unavailable server), then SDK stores the crash report locally in order to try again later.

### Automatic Crash Handling

If you want to enable automatic unhandled crash reporting, you need to call this before init:

```dart
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.enableCrashReporting()
```

By doing that it will automatically catch all errors that are thrown from within the Flutter framework.

> [!WARNING]
> **Important:** If you are using SDK version 24.7.1 or earlier, you must use `runZonedGuarded` to catch asynchronous Dart errors, as shown below:
>
> ```dart
> void main() {
>   runZonedGuarded<Future<void>>(() async {
>     runApp(MyApp());
>   }, Countly.recordDartError);
> }
> ```

### Automatic Crash Report Segmentation

You may add a key/value segment to crash reports. For example, you could set which specific library or framework version you used in your app. You may then figure out if there is any correlation between the specific library or another segment and the crash reports.

The following call will add the provided segmentation to all recorded crashes. Use the following function for this purpose:

```dart
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setCustomCrashSegment(Map<String, Object> segments);
```

### Handled Exceptions

There are multiple ways you could report a handled exception/error to Countly.

This call does not add a stacktrace automatically. If it is required, it should be provided to the function. A potential use case would be to `exception.toString()`

```dart
Countly.logException(String exception, bool nonfatal, [Map<String, Object> segmentation])
```

The issue is recorded with a provided Exception object. If no stacktrace is set,`StackTrace.current` will be used.

```dart
Countly.logExceptionEx(Exception exception, bool nonfatal, {StackTrace stacktrace, Map<String, Object> segmentation})
```

The exception/error is recorded through a string message. If no stack trace is provided, `StackTrace.current` will be used.

```dart
Countly.logExceptionManual(String message, bool nonfatal, {StackTrace stacktrace, Map<String, Object> segmentation})
```

Below are some examples that how to log handled/nonfatal and unhandled/fatal exceptions manually.

**1. Manually report exception**

```dart
bool nonfatal = true; // Set it false in case of fatal exception
// With Exception object
Countly.logExceptionEx(EXCEPTION_OBJECT, nonfatal);

// With String message
Countly.logExceptionManual("MESSAGE_STRING", nonfatal);
```

**2. Manually report exception with stack trace**

```dart
bool nonfatal = true; // Set it false in case of fatal exception
// With Exception object
Countly.logExceptionEx(EXCEPTION_OBJECT, nonfatal, stacktrace: STACK_TRACE_OBJECT);

// With String message
Countly.logExceptionManual("MESSAGE_STRING", nonfatal, stacktrace: STACK_TRACE_OBJECT);
```

**3. Manually report exception with segmentation**

```dart
bool nonfatal = true; // Set it false in case of fatal exception
// With Exception object
Countly.logExceptionEx(EXCEPTION_OBJECT, nonfatal, segmentation: {"_facebook_version": "0.0.1"});

// With String message
Countly.logExceptionManual("MESSAGE_STRING", nonfatal, segmentation: {"_facebook_version": "0.0.1"});
```

**4. Manually report exception with stack trace and segmentation**

```dart
bool nonfatal = true; // Set it false in case of fatal exception
// With Exception object
Countly.logExceptionEx(EXCEPTION_OBJECT, nonfatal, STACK_TRACE_OBJECT, {"_facebook_version": "0.0.1"});

// With String message
Countly.logExceptionManual("MESSAGE_STRING", nonfatal, STACK_TRACE_OBJECT, {"_facebook_version": "0.0.1"});
```

### Crash Breadcrumbs

Throughout your app, you can leave crash breadcrumbs which would describe previous steps that were taken in your app before the crash. After a crash happens, they will be sent together with the crash report.

The following function call adds a crash breadcrumb:

```dart
Countly.addCrashLog(String logs)
```
