---
title: "Swift > Crash Reporting"
id: 31734326636572
url: https://support.countly.com/hc/en-us/articles/31734326636572-Swift
section: "SDK Specs"
edited_at: 2026-11-30T13:08:52Z
page: ../swift.md
---

## Crash Reporting

### Automatic Crash Handling

Add `.crashReporting` to `features` to catch uncaught exceptions and fatal signals:

```swift
config.features = [.crashReporting]
```

A crash is written to storage while the process goes down and sent on the next launch, so nothing is sent from inside the crash handler. The SDK chains to any handler installed before it, and a signal the application ignores, such as SIGPIPE, is left alone.

> [!NOTE]
> A named instance installs the automatic handlers only when its own `features` includes crash reporting.

### Recording Handled Errors

Report an error you caught with `recordError`. A Swift error is reported with its type as the crash type, and an `NSError` with its domain:

```swift
enum StorageError: Error {
    case diskFull
}

do {
    throw StorageError.diskFull
} catch {
    Countly.shared.crashes.recordError(error, segmentation: ["screen": "settings"])
}
```

An error known only by name, an `NSException`, a stack trace of your own, and fatal errors are recorded too:

```swift
Countly.shared.crashes.recordError("Payment failed", isFatal: false, stackTrace: Thread.callStackSymbols)

let exception = NSException(name: .genericException, reason: "Unexpected state", userInfo: nil)
Countly.shared.crashes.recordException(exception, isFatal: false, segmentation: ["build": "beta"])
```

Without a stack trace, the SDK records the stack of the calling thread.

### Crash Breadcrumbs

Breadcrumbs are short log lines sent with the next crash report, describing what the user did before it:

```swift
Countly.shared.crashes.addCrashBreadcrumb("Opened the checkout screen")
Countly.shared.crashes.clearCrashBreadcrumbs()
```

At most 100 breadcrumbs are kept, the oldest one dropped first. `sdkInternalLimits.maxBreadcrumbCount` changes the limit.

### Custom Crash Segmentation

Segmentation given at start, or set later, is sent with every crash report:

```swift
config.crashSegmentation = ["flavor": "paid"]
```

```swift
Countly.shared.crashes.setCrashSegmentation(["flavor": "paid", "theme": "dark"])
```

Segmentation passed with a single report wins over both.

### Crash Filtering

Set `crashes.crashFilterCallback` to inspect each report before it is sent. Return `true` to drop the report. The report can also be changed in place, for example to remove sensitive data:

```swift
config.crashes.crashFilterCallback = { crash in
    if crash.crashDescription.contains("SECRET") {
        return true
    }
    crash.crashSegmentation["filtered"] = true
    return false
}
```

The callback gets the stack trace, the name, the description, the breadcrumbs, the segmentation, and the device metrics of the report.

### Symbolication

Crash reports carry the binary images, the build UUID, and the CPU architecture the server needs to symbolicate them. Upload the dSYM file of each build as described in the [iOS SDK documentation](https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RP2HVF94RFG0TJY063), then symbolicate reports in Countly as described [here](https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RPGRH26TX797Y456S7).
