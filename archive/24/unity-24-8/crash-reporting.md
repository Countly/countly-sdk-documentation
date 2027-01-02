---
title: "Unity (24.8) > Crash Reporting"
id: 32872509785116
url: https://support.countly.com/hc/en-us/articles/32872509785116-Unity-24-8
section: "SDK Archive"
edited_at: 2026-12-27T20:14:43Z
page: ../unity-24-8.md
---

## Crash Reporting

The Countly SDK for Unity can collect [Crash Reports](http://resources.count.ly/docs/introduction-to-crash-reporting-and-analytics), which you may examine and resolve later on the server.

In the SDK all crash-related functionalities can be browsed from the returned interface on:

```csharp
Countly.Instance.CrashReports
```

### Automatic Crash Handling

The Unity SDK can automatically report uncaught exceptions/crashes in the application to the Countly server. This feature is enabled by default. In order to, stop reporting uncaught exceptions/crashes automatically, call **DisableAutomaticCrashReporting()**, in the SDK configuration.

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

### Consent

This feature uses `Crashes` consent. No additional crash logs will be recorded if consent is required and not given.
