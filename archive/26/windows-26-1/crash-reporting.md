---
title: "Windows (26.1) > Crash Reporting"
id: 32244401711516
url: https://support.countly.com/hc/en-us/articles/32244401711516-Windows-26-1
section: "SDK Archive"
edited_at: 2026-12-01T10:09:41Z
page: ../windows-26-1.md
---

## Crash Reporting

The Countly SDK for Windows can collect [Crash Reports](https://support.countly.com/hc/en-us/articles/4404213566105-Crashes-Errors), which you may examine and resolve later on the server.

### Automatic Crash Handling

Windows SDK does not have a built in automatic crash handling logic as it tries to be platform agnostic. However automatic crash handling is possible if the project type / platform target supports an unhandled exception handler.

In that case you would subscribe to that handler and report the received crash to the SDK with the handled exception method `RecordException` given below by providing the `unhandled` parameter as `true`. This way the crash details and device properties would be saved and sent to the server on the next app launch.

You can check some platform specific recommendations from [here](../windows-26-1.md#automatic-crash-handling-recommendations).

### Handled Exceptions

You might catch an exception or similar error during your app's runtime. You may also log these handled exceptions to monitor how and when they are happening. To log exceptions you can use the `RecordException` method:

```csharp
Dictionary<string, string> customInfo = new Dictionary<string, string>{
  { "customData", "customValue" }
};

try {
  throw new Exception("It is an exception");
} catch (Exception ex) {
  Countly.RecordException(ex.Message, ex.StackTrace, customInfo, false);
}
```

Parameters it takes are:

- **error -** A string that contains a detailed description of the exception.
- **stackTrace -** A string that describes the contents of the call stack.
- **customInfo -** A Dictionary with string key/value pairs to be reported with the crash.
- **unhandled -** A bool value indicating if the crash was fatal or not.

If `unhandled` is set to `true` the crash report will be saved and sent at the next app start.

If you have handled an exception and it turns out to be fatal to your app, you may use the following shorthand method:

```csharp
Countly.RecordUnhandledException(ex.Message, ex.StackTrace);
```

### Crash Breadcrumbs

Throughout your app, you can record string values (crash breadcrumbs) that could describe previous steps that were taken in your app before the crash. After a crash happens, they will be sent together with the crash report.

The following command adds a crash breadcrumb:

```csharp
Countly.Instance.AddCrashBreadCrumb("breadcrumb");
```

### Consent

This feature uses `Crashes` consent. No additional crash logs will be recorded if consent is required and not given.
