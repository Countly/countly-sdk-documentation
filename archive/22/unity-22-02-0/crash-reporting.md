---
title: "Unity (22.02.0) > Crash reporting"
id: 13578391556121
url: https://support.countly.com/hc/en-us/articles/13578391556121-Unity-22-02-0
section: "SDK Archive"
edited_at: 2026-05-19T16:10:27Z
page: ../unity-22-02-0.md
---

## Crash reporting

The Countly SDK for Unity can collect [Crash Reports](http://resources.count.ly/docs/introduction-to-crash-reporting-and-analytics), which you may examine and resolve later on the server.

In the SDK all crash-related functionalities can be browsed from the returned interface on:

```
countly.CrashReports.
```

### Automatic crash handling

The Unity SDK can automatically report uncaught exceptions/crashes in the application to the Countly server. To report uncaught exceptions/crashes automatically, enable **enableAutomaticCrashReporting** in the SDK configuration.

### Handled exceptions

You might catch an exception or similar error during your app’s runtime.You may also log these handled exceptions to monitor how and when they are happening. To log exception use the following code snippet:

```
await countly.CrashReports.SendCrashReportAsync(ex.Message, ex.StackTrace, LogType.Exception, null, false);
```

Here is the detail of the parameters:

- **message -** (Mandatory, string) a string that contains a detailed description of the exception.
- **stackTrace -** (Mandatory, string) A string that describes the contents of the call stack.
- **type -** (Mandatory, LogType) The type of the log message.
- **segments -** (Optional, ) Custom key/values to be reported.
- **nonfatal -** (Optional, bool) Set false if the error is fatal.

Example:

```
try
 {
    throw new DivideByZeroException();
 }
 catch (Exception ex)
 {
    await countly.CrashReports.SendCrashReportAsync(ex.Message, ex.StackTrace, LogType.Exception); 
 }
```

You can also send a segmentation with an exception.

```
Dictionary<string, object> segmentation = new Dictionary<string, object>{
{ "Action", "click"}
};

try
{
 throw new DivideByZeroException();
}
catch (Exception ex)
{
await countly.CrashReports.SendCrashReportAsync(ex.Message, ex.StackTrace, LogType.Exception, segmentation, true); 
}
```

If you have handled an exception and it turns out to be fatal to your app, you may use the following calls:

```
await countly.CrashReports.SendCrashReportAsync(ex.Message, ex.StackTrace, LogType.Exception, null, false);
```

```
Dictionary<string, object> segmentation = new Dictionary<string, object>{
{ "Action", "click"}
};

await countly.CrashReports.SendCrashReportAsync(ex.Message, ex.StackTrace, LogType.Exception, segmentation, false);
```

### Crash breadcrumbs

Throughout your app, you can leave crash breadcrumbs. They are shory logs that would describe the previous steps that were taken in your app before the crash. After a crash happens, they will be sent together with the crash report.

The following command adds a crash breadcrumb:

```
countly.CrashReports.AddBreadcrumbs("breadcrumb");
```

### Consent

This feature uses `Crashes` consent. No additinal crash logs will be recorded if consent is required and not given.
