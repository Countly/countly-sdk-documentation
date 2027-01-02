---
title: "Unity > Crash Reporting"
id: 360037813851
url: https://support.countly.com/hc/en-us/articles/360037813851-Unity
section: "SDK Specs"
edited_at: 2026-12-28T10:31:56Z
page: ../unity.md
---

## Crash Reporting

The Countly SDK for Unity can collect [Crash Reports](http://resources.count.ly/docs/introduction-to-crash-reporting-and-analytics), which you may examine and resolve later on the server.

In the SDK all crash-related functionalities can be browsed from the returned interface on:

```csharp
Countly.Instance.CrashReports
```

### Automatic Crash Handling

The Unity SDK can automatically report uncaught exceptions/crashes in the application to the Countly server. This feature is enabled by default. In order to, stop reporting uncaught exceptions/crashes automatically, call **DisableAutomaticCrashReporting()**, in the SDK configuration.

The SDK reports the exceptions that Unity logs, on all threads. When the same exception is thrown again and again, for example on every frame, it is reported once per minute.

### Handled Exceptions

You might catch an exception or similar error during your app’s runtime. You may also log these handled exceptions to monitor how and when they are happening. To log exception use the following code snippet:

```csharp
await Countly.Instance.CrashReports.SendCrashReportAsync(ex.Message, ex.StackTrace, null, false);
```

Here is the detail of the parameters:

- **message -** (Mandatory, string) a string that contains a detailed description of the exception.
- **stackTrace -** (Mandatory, string) a string that describes the contents of the call stack.
- **segments -** (Optional, IDictionary\<string, object>) custom key/values to be reported.
- **nonfatal -** (Optional, bool) set false if the error is fatal.

Example:

```csharp
try {
  throw new DivideByZeroException();
} catch (Exception ex) {
  await Countly.Instance.CrashReports.SendCrashReportAsync(ex.Message, ex.StackTrace);
}
```

You can also send a segmentation with an exception.

```csharp
Dictionary<string, object> segmentation = new Dictionary<string, object>();
segmentation.Add("Action", "click");
try {
  throw new DivideByZeroException();
} catch (Exception ex) {
  await Countly.Instance.CrashReports.SendCrashReportAsync(ex.Message, ex.StackTrace, segmentation, true);
}
```

If you have handled an exception and it turns out to be fatal to your app, you may use the following calls:

```csharp
await Countly.Instance.CrashReports.SendCrashReportAsync(ex.Message, ex.StackTrace, null, false);
```

```csharp
Dictionary<string, object> segmentation = new Dictionary<string, object>();
segmentation.Add("Action", "click");
await Countly.Instance.CrashReports.SendCrashReportAsync(ex.Message, ex.StackTrace, segmentation, false);
```

### Crash Breadcrumbs

Throughout your app, you can leave crash breadcrumbs. They are short logs that would describe the previous steps that were taken in your app before the crash. After a crash happens, they will be sent together with the crash report.

The following command adds a crash breadcrumb:

```csharp
Countly.Instance.CrashReports.AddBreadcrumbs("breadcrumb");
```

### Crash Filtering

You can look at every crash before its report is sent, change it, or drop it. For example, you can remove personal data from a report:

```csharp
config.SetGlobalCrashFilterCallback(crash => {
  crash.CrashMetrics.Remove("_device");
  crash.Description = crash.Description.Replace(userName, "[user]");

  // true drops the crash
  return crash.StackTrace.Contains("KnownProblem");
});
```

The callback gets a `CrashData` object with these properties:

- **Description** - (string) the title of the crash, usually the message of the exception.
- **StackTrace** - (string) the stack trace. It is empty when there is none. The report then has the description in its place.
- **CrashSegmentation** - (Dictionary\<string, object>) the segmentation that you gave with the crash.
- **Breadcrumbs** - (List\<string>) the crash breadcrumbs, the oldest first.
- **CrashMetrics** - (Dictionary\<string, object>) the details of the device and the app.
- **Fatal** - (bool) whether the crash ended the app. It is false for an exception that Unity caught, as the app goes on after it.

The callback runs on the main thread. When it throws an exception, the crash is dropped.

### Consent

This feature uses `Crashes` consent. No additional crash logs will be recorded if consent is required and not given.
