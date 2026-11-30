---
title: "SDK Development Guide > Crash Reporting"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../sdk-development-guide.md
---

## Crash Reporting

### Exposed Methods

**Config Methods**

```text
CountlyConfig.crashes.enableCrashReporting()
CountlyConfig.crashes.setCustomCrashSegmentation(crashSegment: Map<String, Object>)
CountlyConfig.crashes.setGlobalCrashFilterCallback(callback: GlobalCrashFilterCallback)
CountlyConfig.crashes.enableRecordAllThreadsWithCrash()
```

**Instance Methods**

```text
CountlyInstance.addCrashBreadcrumb(record: String)
CountlyInstance.clearCrashBreadcrumbs()
CountlyInstance.recordHandledException(exception: Error/Exception)
CountlyInstance.recordHandledException(exception: Error/Exception, customSegmentation: Map<String, Object>)
CountlyInstance.recordUnhandledException(exception: Error/Exception)
CountlyInstance.recordUnhandledException(exception: Error/Exception, customSegmentation: Map<String, Object>)
```

### Implementation Details

For config method **enableCrashReporting**

```text
CountlyConfig.crashes.enableCrashReporting()
```

**Logic:** Enables automatic capture of unhandled crashes. It is off by default. When enabled, the SDK installs the platform's handler for unhandled errors, once per process:

- It keeps a reference to the handler that was installed before it. After recording the crash, it always calls that handler, or the platform's default behavior, so that crash tools installed earlier keep working and the app ends the way it would without Countly.
- It writes the crash report to storage synchronously before handing over, because the process ends right after.
- Every error the handler catches is recorded as unhandled ("_nonfatal": false), also in bridge SDKs that catch errors of their own layer (for example JavaScript or Dart errors).
- If several SDK instances have crash reporting enabled, the one handler records the crash in each of them.

**Server override:** SDK Behavior Settings key "acr" turns automatic capture off and on again. Key "crt" turns off all crash recording, handled and unhandled.

For config method **setCustomCrashSegmentation**

```text
CountlyConfig.crashes.setCustomCrashSegmentation(crashSegment: Map<String, Object>)
```

**Logic:** Sets global crash segmentation, which is added to every recorded crash (handled and unhandled) under "_custom". Internal limits (maxSegmentationValues, maxKeyLength, maxValueSize) are applied. When a record call also provides segmentation, both are merged, and the call's values win for keys that exist in both.

For config method **setGlobalCrashFilterCallback**

```text
CountlyConfig.crashes.setGlobalCrashFilterCallback(callback: GlobalCrashFilterCallback)
```

**Logic:** Registers a callback that is called for each crash before it is sent to the server. The callback receives a CrashData object, can change it in place, and returns true to drop the crash. See Crash Filtering.

The callback's signature is **GlobalCrashFilterCallback**:

```text
GlobalCrashFilterCallback {
  boolean filterCrash(CrashData crash)
}

// Parameters
- crash, CrashData object containing all crash-related data, changed in place
// Return value
- true: the crash should NOT be sent to the server (drop it)
- false: the crash should be sent to the server
```

For config method **enableRecordAllThreadsWithCrash**

```text
CountlyConfig.crashes.enableRecordAllThreadsWithCrash()
```

**Logic:** Enables recording of all threads with crash reports, where the platform can read the stack traces of other threads. When enabled, the SDK appends the stack traces of all running threads, not just the crashing thread.

**Internal Limits Applied**

- maxStackTraceThreadCount (default: 50) caps the number of threads recorded
- maxStackTraceLinesPerThread (default: 30) caps lines per thread
- maxStackTraceLineLength (default: 200) caps individual line length

For instance method **addCrashBreadcrumb**

```text
CountlyInstance.addCrashBreadcrumb(record: String)
```

**Logic:** Adds a breadcrumb, a short log line that is sent together with the next crash report.

- Breadcrumbs are kept in memory, in the order they were added. When "maxBreadcrumbCount" (default: 100) is reached, the oldest one is removed.
- Each breadcrumb is cut to "maxValueSize" (default: 256) characters.
- When a crash is processed (sent, or dropped by the filter), its breadcrumbs are joined with new line symbols into "_logs", and the list is cleared, so the next crash report starts with a fresh trail.
- Removing the "crashes" consent clears the list.
- For crashes that end the process before a report can be queued (native crashes), see Native Crashes.

For instance method **clearCrashBreadcrumbs**

```text
CountlyInstance.clearCrashBreadcrumbs()
```

**Logic:** Removes all breadcrumbs recorded so far, so that the next crash report starts with an empty trail.

- Useful when the app moves on to an unrelated part, for example after a logout, where the earlier trail would only mislead
- Also clears the copy a native crash reporter keeps (see Native Crashes)
- Does nothing when there are no breadcrumbs
- Counted in the health check's method usage as "crashes" / "clear"

For instance method **recordHandledException**

```text
CountlyInstance.recordHandledException(exception: Error/Exception)
CountlyInstance.recordHandledException(exception: Error/Exception, customSegmentation: Map<String, Object>)
```

**Logic:** Records a handled (non-fatal) exception/error. The "_nonfatal" property is set to true.

1. The stack trace is taken from the error and limited: at most maxStackTraceLinesPerThread lines per thread, each line at most maxStackTraceLineLength characters, and at most 20,000 characters in total.
2. If recordAllThreadsWithCrash is enabled, the other threads' stack traces are appended, with the same limits.
3. Custom segmentation, if provided, is merged with global crash segmentation (custom overrides global), and internal limits are applied to the result.
4. A CrashData object is created with: stack trace, combined segmentation, breadcrumbs, crash metrics, fatal flag, and, where the platform's error provides them, name and description.
5. The crash is passed to the crash filter callback, if one is registered. If it returns true, the crash is dropped.
6. The "_ob" metric is calculated, internal limits are applied again, and unsupported data types are removed (see Crash Filtering).
7. The crash report is serialized to JSON and added to the request queue, and the breadcrumb list is cleared.

Nothing is recorded while the SDK Behavior Settings key "crt" turns crash recording off.

For instance method **recordUnhandledException**

```text
CountlyInstance.recordUnhandledException(exception: Error/Exception)
CountlyInstance.recordUnhandledException(exception: Error/Exception, customSegmentation: Map<String, Object>)
```

**Logic:** Records an unhandled (fatal) exception/error. The "_nonfatal" property is set to false.

- The same crash preparation flow as recordHandledException applies.
- The automatic handler (enableCrashReporting) uses this flow. Developers use this method for errors they catch at the top level themselves, for example in a framework's global error hook.
- The crash report is written to storage synchronously, because the process usually ends right after.

Nothing is recorded while the SDK Behavior Settings key "crt" turns crash recording off.

### General Information

Crash reports are shown on the dashboard under the Crashes section. A crash that is not sent is not displayed there. The parameters a crash report can carry are described here:

- [API Reference](https://api.count.ly/api/core/bulk/ingestion)
- [Crash Metrics And Data](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HJ5V4WX0XFP7FC8ETDC3B96M)

The server accepts a crash report only if it contains "_error", "_app_version" and "_os". All other fields are optional, but the SDK should collect as much information about the device as possible, so that each crash is easier to identify. The server keeps only the fields listed below; any other key in the crash object is ignored.

A browser SDK sends the browser's user agent with the crash request (`metrics={"_ua": ...}`). The server then fills in "_os", "_os_version", "_device" and "_browser" from it, so the browser SDK does not need to send them.

**Crash Fields** - The following fields should be collected and sent in the crash report where available:

```text
// Core crash fields
_error        - stack trace string (required)
_nonfatal     - boolean (true = handled, false = unhandled/fatal)
_logs         - breadcrumbs joined with new lines
_custom       - crash segmentation (key/value pairs)
_run          - app run duration in seconds
_background   - whether the app was in the background when the crash occurred
_name         - crash title, for example the error's message; if it is not
                sent, the server uses the first line of _error
_type         - the error's type or class
_ob           - which fields the crash filter changed (see Crash Filtering)

// Device metrics (collected automatically)
_os           - operating system name (required)
_os_version   - OS version
_app_version  - application version (required)
_device       - device model name
_manufacture  - device manufacturer (spelled without the final r, unlike
                the device metric _manufacturer)
_resolution   - screen resolution
_cpu          - CPU info
_opengl       - OpenGL/WebGL version
_root         - whether the device is rooted/jailbroken
_ram_total    - total RAM in MB
_ram_current  - used RAM in MB at crash time
_disk_total   - total disk space in MB
_disk_current - used disk space in MB at crash time
_bat          - battery level (0 - 100)
_orientation  - device orientation at crash time
_online       - network connectivity status
_muted        - whether the device is muted
_signal       - whether the device has cell signal (not in airplane mode)
_view         - current view or page name at crash time
_cvid         - current view ID at crash time, the same value as "cvid" on
                events, so that the crash can be linked to its view (see View
                Tracking). Servers that don't store it yet ignore it

// Platform-specific fields
_native_cpp       - boolean, true when _error holds a native crash dump (minidump)
_binary_images    - binary image addresses/UUIDs for symbolication (Apple platforms)
_build_uuid       - app build UUID (Apple platforms)
_executable_name  - executable binary name (Apple platforms)
_architecture     - CPU architecture (Apple platforms)
_app_build        - app build number, separate from _app_version
_plcrash          - true for reports created by PLCrashReporter (Apple platforms)
_javascript       - true for JavaScript SDKs (browser, Node.js)
```

For automatically captured errors, the **_nonfatal** property is false; for errors the developer reports as handled, it is true. Custom key/values can be reported with crash reports as segments, both globally (setCustomCrashSegmentation) and per recorded error.

### Native Crashes

Where the app can contain native (C/C++) code, the SDK should also capture native crashes (signals such as SIGSEGV), usually through a native crash reporter, for example Breakpad on Android or PLCrashReporter on Apple platforms. A native crash ends the process immediately, so the report is saved at crash time and sent at the next start:

- **At crash time** - the native handler saves the crash report (for example a minidump) in the app's private storage. The breadcrumbs that exist at that moment are saved in the same crash report (for example in the native crash reporter's custom data), not in a separate file.
- **At the next start** - the SDK reads every saved report. Native crash files belong to the full process: when the SDK has several instances, only the default instance reads and sends them. If the "crashes" consent is given, it builds a crash report from it ("_nonfatal": false, the breadcrumbs from the report in "_logs"; for a minidump, the base64-encoded dump in "_error" and "_native_cpp": true), passes it through the crash filter, queues it, and deletes the file. Without the consent, the file is deleted without sending.
- **No limits on dumps** - internal limits and stack trace limits are never applied to a native crash dump or to a native crash reporter's report, also not after the filter. A cut dump cannot be read, so the server cannot symbolicate the crash.
- **No values from the new session** - fields that describe the moment of the crash ("_ram_current", "_disk_current", "_bat", "_run", "_orientation", "_online", "_muted", "_background", "_view", "_cvid") are left out when the report is built at the next start, because the SDK would otherwise report the new session's values.

### Networking and Params

The crash report is a JSON object with the fields above ("_custom" is a nested object). It is sent in the "crash" parameter, together with the base request parameters, to the **"/i"** endpoint, through the **request queue**.

```text
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'crash={"_os":"Android","_os_version":"14","_manufacture":"Samsung","_device":"Galaxy S24","_resolution":"1080x2340","_app_version":"2.1","_cpu":"arm64-v8a","_opengl":"3.2","_ram_current":3072,"_ram_total":8192,"_disk_current":64000,"_disk_total":131072,"_bat":99,"_orientation":"portrait","_root":false,"_online":true,"_muted":false,"_background":false,"_name":"Null Pointer exception","_error":"Some error stack here","_nonfatal":true,"_logs":"logs provided here","_run":180,"_ob":0,"_custom":{"facebook_sdk":"3.5","admob":"6.5"}}'
```

### Storage

There is no separate crash storage. A crash report becomes a request in the request queue, which is stored persistently like any other request. A fatal crash is written to storage synchronously, before the SDK hands over to the previous handler.

Native crash reports are saved at crash time and queued at the next start (see [Native Crashes](../sdk-development-guide.md#native-crashes)).

### Consent

The feature depends on the "crashes" consent. Without it, the SDK records no crashes and keeps no breadcrumbs or global crash segmentation, and a saved native crash report found at the next start is deleted without being sent. When the consent is removed, the breadcrumb list is cleared.

### Crash Filtering

There must be a way to filter and edit the crash report before it is sent to the server: the callback registered at init with setGlobalCrashFilterCallback (see its description above). It receives a "CrashData" object containing all crash-related data, changes it in place, and returns true if the crash must be dropped.

If the callback throws an error, the SDK logs it and drops the crash, because the filter may exist to remove personal data from the report.

The crash data object must contain:

- Stack trace string, with lines joined with new line symbols
- List of breadcrumbs
- Crash metrics
- Crash segmentation
- Whether or not the crash is unhandled (fatal)
- Where the platform's error provides them: the crash **name**, which is the error's type and is sent as "_type", and the crash **description**, which is the error's message and is sent as "_name"

Mind the two meanings of "name". The CrashData field **name** holds the error's type and goes to the server as "_type". The server's "_name" field, the crash title, comes from the CrashData field **description**. The "_ob" bits below follow the CrashData field names: a filter that changes the crash title changes the description, bit 64.

While preparing "CrashData", SDK internal limits are applied to the **stack trace**, **crash segmentation**, and **breadcrumbs**.

All of those attributes can be modified. "CrashData" must provide setters and getters to achieve that. Setters must not accept invalid values like null or undefined.

The SDK must also report to the server which fields the callback changed. To do that, it computes a checksum (for example SHA-256) of each field before and after the callback, and sets one bit per changed field in the integer "_ob" metric:

- 01000000 for description -> "_ob" metric will be 64
- 00100000 for name -> "_ob" metric will be 32
- 00010000 for stack trace -> "_ob" metric will be 16
- 00001000 for crash segmentation -> "_ob" metric will be 8
- 00000100 for breadcrumbs -> "_ob" metric will be 4
- 00000010 for crash metrics -> "_ob" metric will be 2
- 00000001 for unhandled -> "_ob" metric will be 1

For example, if crash segmentation, unhandled, and stack trace are changed, the "_ob" metric must be 25. An SDK whose crash data has no name and description uses only the five lower bits.

After the crash filtering is completed, SDK internal limits must be applied again to the **stack trace**, **crash segmentation**, and **breadcrumbs** (never to a native crash dump, see Native Crashes). Unsupported data types must also be removed from crash segmentation and crash metrics.

The "_ob" metric calculation must not be affected by these limit changes. It must only indicate whether the developer modified a field.

The "_ob" metric is added to the crash metrics and sent to the server.
