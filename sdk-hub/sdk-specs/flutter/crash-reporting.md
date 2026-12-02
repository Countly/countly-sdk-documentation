---
title: "Flutter > Crash Reporting"
id: 360037944212
url: https://support.countly.com/hc/en-us/articles/360037944212-Flutter
section: "SDK Specs"
edited_at: 2026-12-02T01:37:51Z
page: ../flutter.md
---

## Crash Reporting

This feature allows the Countly SDK to record crash reports of either encountered issues or exceptions which cause your application to crash. Those reports will be sent to your Countly server for further inspection.

If a crash report can not be delivered to the server (e.g. no internet connection, unavailable server), then SDK stores the crash report locally in order to try again later.

### Automatic Crash Handling

If you want to enable automatic unhandled crash reporting, you need to call this before init:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.enableCrashReporting()
```

By doing that it will automatically catch all errors that are thrown from within the Flutter framework. The SDK records the errors that reach `FlutterError.onError` and `PlatformDispatcher.instance.onError`. The handlers that your app set before init keep working: the SDK calls them after it records the error. If your app sets one of these handlers after init, your handler replaces the handler of the SDK. Then report the errors from your handler with `Countly.recordDartError(error, stackTrace)`.

In iOS, the SDK also passes crashes on to the crash handlers that were installed before it, and crash tools installed after it keep working. With crash reporting enabled, a SIGPIPE signal that your app neither ignores nor handles ends the app after the SDK reports it. If your app must survive a broken pipe, ignore or handle SIGPIPE before init.

In Android, you can add the stack traces of all Java threads to the recorded crashes, the errors reported from Dart included:

```java
config.enableRecordAllThreadsWithCrash();
```

### Automatic Crash Report Segmentation

You may add a key/value segment to crash reports. For example, you could set which specific library or framework version you used in your app. You may then figure out if there is any correlation between the specific library or another segment and the crash reports.

The following call will add the provided segmentation to all recorded crashes. Use the following function for this purpose:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setCustomCrashSegment(Map<String, Object> segments);
```

### Handled Exceptions

There are multiple ways you could report a handled exception/error to Countly.

This call does not add a stacktrace automatically. If it is required, it should be provided to the function. A potential use case would be to `exception.toString()`

```java
Countly.logException(String exception, bool nonfatal, [Map<String, Object> segmentation])
```

The issue is recorded with a provided Exception object. If no stacktrace is set,`StackTrace.current` will be used.

```java
Countly.logExceptionEx(Exception exception, bool nonfatal, {StackTrace? stacktrace, Map<String, Object>? segmentation})
```

The exception/error is recorded through a string message. If no stack trace is provided, `StackTrace.current` will be used.

```java
Countly.logExceptionManual(String message, bool nonfatal, {StackTrace? stacktrace, Map<String, Object>? segmentation})
```

Below are some examples that how to log handled/nonfatal and unhandled/fatal exceptions manually.

**1. Manually report exception**

```java
bool nonfatal = true; // Set it false in case of fatal exception
// With Exception object
Countly.logExceptionEx(EXCEPTION_OBJECT, nonfatal);

// With String message
Countly.logExceptionManual("MESSAGE_STRING", nonfatal);
```

**2. Manually report exception with stack trace**

```java
bool nonfatal = true; // Set it false in case of fatal exception
// With Exception object
Countly.logExceptionEx(EXCEPTION_OBJECT, nonfatal, stacktrace: STACK_TRACE_OBJECT);

// With String message
Countly.logExceptionManual("MESSAGE_STRING", nonfatal, stacktrace: STACK_TRACE_OBJECT);
```

**3. Manually report exception with segmentation**

```java
bool nonfatal = true; // Set it false in case of fatal exception
// With Exception object
Countly.logExceptionEx(EXCEPTION_OBJECT, nonfatal, segmentation: {"_facebook_version": "0.0.1"});

// With String message
Countly.logExceptionManual("MESSAGE_STRING", nonfatal, segmentation: {"_facebook_version": "0.0.1"});
```

**4. Manually report exception with stack trace and segmentation**

```java
bool nonfatal = true; // Set it false in case of fatal exception
// With Exception object
Countly.logExceptionEx(EXCEPTION_OBJECT, nonfatal, stacktrace: STACK_TRACE_OBJECT, segmentation: {"_facebook_version": "0.0.1"});

// With String message
Countly.logExceptionManual("MESSAGE_STRING", nonfatal, stacktrace: STACK_TRACE_OBJECT, segmentation: {"_facebook_version": "0.0.1"});
```

### Crash Breadcrumbs

Throughout your app, you can leave crash breadcrumbs which would describe previous steps that were taken in your app before the crash. After a crash happens, they will be sent together with the crash report.

The following function call adds a crash breadcrumb:

```java
Countly.addCrashLog(String logs)
```
