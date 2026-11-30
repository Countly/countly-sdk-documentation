---
title: "Swift > Sessions"
id: 31734326636572
url: https://support.countly.com/hc/en-us/articles/31734326636572-Swift
section: "SDK Specs"
edited_at: 2026-11-30T13:08:52Z
page: ../swift.md
---

## Sessions

### Automatic Session Tracking

By default the SDK begins a session when the application comes to the foreground, updates it every `updateSessionPeriod` seconds, and ends it when the application goes to the background. On macOS the session also ends when the application hides or quits, and the next activation begins a new one. On watchOS the session follows the extension's active state.

Session durations come from a monotonic clock, so changing the device's date and time cannot stretch or shrink a session.

### Manual Sessions

Set `manualSessionHandling` to control sessions yourself:

```swift
config.manualSessionHandling = true
```

```swift
Countly.shared.sessions.beginSession()
Countly.shared.sessions.updateSession()
Countly.shared.sessions.endSession()
```

Events recorded inside a session are sent before it ends. Beginning a session that is running, or updating or ending one that is not, is ignored with a warning.

#### Hybrid Mode

With `enableManualSessionControlHybridMode` you begin and end sessions yourself while the SDK sends the periodic updates:

```swift
config.manualSessionHandling = true
config.enableManualSessionControlHybridMode = true
```

### Update Session Period

`updateSessionPeriod` is the interval of session updates and event batches, 60 seconds by default and 20 seconds on watchOS:

```swift
config.updateSessionPeriod = 30
```
