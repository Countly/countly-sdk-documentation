---
title: "Swift > SDK Logging"
id: 31734326636572
url: https://support.countly.com/hc/en-us/articles/31734326636572-Swift
section: "SDK Specs"
edited_at: 2026-11-30T13:08:52Z
page: ../swift.md
---

## SDK Logging

Set `enableDebug` to see the SDK's internal log in the Xcode console. `internalLogLevel` picks the lowest level printed, debug by default:

```swift
config.enableDebug = true
config.internalLogLevel = .verbose
```

The levels are `.error`, `.warning`, `.info`, `.debug`, and `.verbose`. `disableSDKLoggingInProduction` keeps the console quiet in release builds even when `enableDebug` is on.

#### Logger Delegate

To receive the log lines yourself, for example to forward them to your own logging, set a `loggerDelegate`. It gets every line at the configured level, also when `enableDebug` is off:

```swift
final class LogForwarder: NSObject, CountlyLoggerDelegate {
    func internalLog(_ log: String, level: CountlyLogLevel) {
        print("Countly", level.rawValue, log)
    }
}
```

```swift
let forwarder = LogForwarder()
config.loggerDelegate = forwarder
```

> [!NOTE]
> The config holds the delegate weakly, so keep a strong reference to it for as long as the SDK runs.

### SDK Log Gathering

If a user reports a problem you cannot reproduce, you can ask the SDK on that user's device to send its own log lines to your Countly server. Start log gathering from the user's profile in Countly (**Open SDK Debugger** in the profile's menu) and pick the log levels to collect. The request reaches the SDK with the SDK behavior settings, so gathering starts the next time the SDK fetches them on that device. The lines are uploaded in batches, also when logging is disabled in the app. When consent is required, a line is uploaded only after the consent of the feature that wrote it is given.

### Connection Test

When data from a user does not reach your server, a connection test shows which Countly endpoints that user's device can reach. Request it from the user's profile in Countly (**Open SDK Debugger**, then **Connection test**). The SDK picks the request up with its next SDK behavior settings fetch, checks every endpoint it depends on, and reports for each one whether it answered, with the HTTP status and the response time. The report needs no consent.
