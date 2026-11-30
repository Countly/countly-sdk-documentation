---
title: "Windows (23.12) > Crash Reporting"
id: 27983325097241
url: https://support.countly.com/hc/en-us/articles/27983325097241-Windows-23-12
section: "SDK Archive"
edited_at: 2024-01-24T08:12:45Z
page: ../windows-23-12.md
---

## Crash Reporting

The Countly SDK for Windows can collect [Crash Reports](http://resources.count.ly/docs/introduction-to-crash-reporting-and-analytics), which you may examine and resolve later on the server.

### Automatic Crash Handling

Automatic crash handling is possible if the project type / platform target supports a unhandled exception handler.

In that case you would subscribe to that and report the collected errors/exception to the Countly SDK.

Exception details and device properties would be sent on the next app launch.

### Handled Exceptions

You might catch an exception or similar error during your app’s runtime. You may also log these handled exceptions to monitor how and when they are happening. To log exceptions use the following code snippet:

```
Dictionary<string, string> customInfo = new Dictionary<string, string>
{
{ "customData", "importantStuff" }
};

try {
    throw new Exception("It is an exception");
} catch (Exception ex) {
    Countly.RecordException(ex.Message, ex.StackTrace, customInfo, false);
}
```

Here is the detail of the parameters:

- **error -** A string that contains a detailed description of the exception.
- **stackTrace -** A string that describes the contents of the call stack.
- **customInfo -** Custom key/values to be reported.
- **unhandled -** (bool) Set false if the error is fatal.

If you have handled an exception and it turns out to be fatal to your app, you may use the following calls:

```
Countly.RecordUnhandledException(ex.Message, ex.StackTrace, customInfo, true);
```

### Crash Breadcrumbs

Throughout your app, you can leave crash breadcrumbs Mandatory that would describe previous steps that were taken in your app before the crash. After a crash happens, they will be sent together with the crash report.

The following command adds a crash breadcrumb:

```
Countly.Instance.AddCrashBreadCrumb("breadcrumb");
```

### Consent

This feature uses `Crashes` consent. No additional crash logs will be recorded if consent is required and not given.
