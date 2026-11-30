---
title: "SDK Development Guide > Integration"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../sdk-development-guide.md
---

## Integration

### Initialization

To start making requests to the server, the SDK needs 3 things: the URL of the server where it will make requests, the app key of the app it reports to, and a device ID that identifies this device or user. The server URL and the app key must be given by the developer. The device ID may be given by the developer; if it is not, the SDK generates one.

A problem in this setup must never stop the app. When a required value is missing or invalid, the SDK logs an error and does not start: it does not throw. Every later call to the SDK is then ignored with a warning log, and the app keeps working without analytics.

**Server URL** - The SDK needs to let the developer specify the URL of the server where their Countly instance is installed. This URL is used for all requests. The SDK must validate the server URL during init:

- The URL must be non-null, non-empty, and a valid absolute URL with an "http" or "https" scheme. Otherwise the SDK logs an error and does not start.
- Trailing "/" characters must be removed automatically, with a warning log, so that endpoint paths such as "/i" and "/o/sdk" can be appended safely.
- If certificate or public key pinning is enabled, the URL must use "https". A URL with "http" is then treated as invalid: the SDK logs an error that explains why and does not start.

**App Key** - The app key must be provided by the developer. It identifies the dashboard application that the data belongs to. The app is created on the Countly server, and after creation the server shows its app key. The same app key is used for the same app on different platforms. The app key must be non-null and non-empty, and it must not be a placeholder from the integration snippet or code generator output, such as "YOUR_APP_KEY", because data sent with it is lost. Otherwise the SDK logs an error and does not start.

**Device ID** - A device ID is required to uniquely identify a device or user. The developer may provide one in the config, for example their own user ID. If the developer does not provide one, the SDK must generate a random identifier (a UUID is recommended) and store it persistently, so that the same device keeps the same ID across app starts (in a memory mode, it is generated again at every init). Do not use advertising identifiers or hardware identifiers as the default device ID: they need user permission or are restricted by app store and privacy rules on most platforms, and they can be reset or shared across apps. A device ID stored by an earlier run takes precedence over the one given in the config, unless the developer asks to clear the stored ID. The SDK can also start without a real ID in offline mode. All these cases are described in [Device ID Management](../sdk-development-guide.md#device-id-management), and the exact init behavior is in its [init rule](../sdk-development-guide.md#device-id-state-management-during-init).

**Platform-specific fields** - Some platforms need more than these 3 values, for example the application context on Android. If a required platform field is missing, the SDK logs an error and does not start.

### Init Configuration

The SDK takes a config (configuration) object at init. Every initial setting, including the tweakables such as queue sizes and thresholds, is set through it, rather than with calls made before init. Feature options can be grouped in sub-config objects, for example `CountlyConfig.crashes`, `CountlyConfig.views`, `CountlyConfig.apm`, `CountlyConfig.content` and `CountlyConfig.sdkInternalLimits`.

The SDK reads the config object once, during init. Changing the config object after init must have no effect; values the SDK keeps (for example custom headers) should be copied at init. If a value must be changeable while the SDK runs, provide a separate runtime method for it.

Values in the config object are not always final. The server can override several of them through [SDK Behavior Settings](../sdk-development-guide.md#sdk-behavior-settings), with this order of precedence: SDK default < value set by the developer in the config < behavior settings given by the developer in the config < behavior settings received from the server and stored. The options below name the behavior setting key that can override them, where there is one.

**Invalid values** - a config value of the wrong type, or outside an option's valid range, is ignored with a warning, and the option keeps the value it had: the default, unless it was set before. The SDK never raises, lowers or cuts a value to make it fit. Values from SDK Behavior Settings are checked the same way, but an invalid server value counts as missing: the developer's value, or the default, applies, not the previous server value (see SDK Behavior Settings). The SDK internal limits follow the same rules (see SDK Internal Limits).

For more information about the values that can be sent to the server, see the API reference below:

- [API Reference](https://api.count.ly/api/core/bulk/ingestion)

#### Networking Configuration

The following config options control how the SDK communicates with the server. All requests are sent as POST (see "Using GET or POST" in SDK Storage and Requests), so there is no option to choose the HTTP method. The request drop age, the failed-request cool-down and the salt are in the table below.

```text
CountlyConfig.addCustomNetworkRequestHeaders(headers: Map<String, String>)
```

**Logic:** Adds custom HTTP header key/value pairs to every request sent to the server. Useful for authentication or for routing through proxies. The SDK copies the map during init, so changing the map afterwards has no effect. To change headers while the SDK runs (for example to rotate a token), expose a runtime method such as requestQueue().addCustomNetworkRequestHeaders(headers).

```text
CountlyConfig.enablePublicKeyPinning(certificates: String[])
```

**Logic:** Enables SSL public key pinning. The SDK will only accept a server connection if the public key of the server's SSL certificate matches the public key of one of the provided certificates. Each certificate is the base64 text between "-----BEGIN CERTIFICATE-----" and "-----END CERTIFICATE-----", without line breaks. The server URL must use "https" (see Initialization). On platforms where certificates are usually bundled with the app as files, the SDK may take the file names instead (for example DER files ending in .der, .cer or .crt).

```text
CountlyConfig.enableCertificatePinning(certificates: String[])
```

**Logic:** Enables SSL certificate pinning. The SDK will only accept a server connection if the server's full certificate matches one of the provided certificates. The certificate format and the "https" rule are the same as for public key pinning. Public key pinning is usually preferred, because it keeps working when the certificate is renewed with the same key.

```text
CountlyConfig.setRequestTimeoutDuration(timeout: int)
```

**Logic:** Sets the network request timeout in seconds, at least 1. Default is 30 seconds. Where the platform's HTTP client has separate connect and read timeouts, apply the value to both.

#### SDK Tweakables

The following config options control the SDK's timer and storage writes. The queue sizes and other thresholds are in the table below.

```text
CountlyConfig.setUpdateSessionTimerDelay(delay: int)
```

**Logic:** Sets the interval in seconds of the SDK's update timer. On each tick the SDK

- sends a session update (session_duration) when automatic session tracking is on,
- saves pending user profile changes,
- moves the queued events into a request,
- tries to send the stored requests (unless a failed-request cool-down or a backoff pause is running),
- persists the health check counters.

At least 1. Default is 60 seconds; on watchOS, where apps run only briefly, 20 seconds. Server override: SDK Behavior Settings key "sui".

```text
CountlyConfig.enableExplicitStorageMode()
```

**Logic:** By default the SDK writes the request queue and the event queue to persistent storage on every change. This option stops those automatic writes: the queues are kept in memory and are written only when the developer gives the explicit write signal through a runtime method such as requestQueue().esWriteCachesToPersistence(). If the signal is not given at the right time, data can be lost (app killed before the write) or sent twice. Offer it only on platforms where storage writes are expensive enough to need it.

#### Web View UI

Some features show server-made pages in a web view: content, feedback widgets and the legacy rating widget. These options control those web views.

```text
CountlyConfig.disableWebView()
```

**Logic:** Turns off every web view the SDK would create or show. Web views are allowed by default.

- Content: the SDK doesn't enter the content zone. enterContentZone, refreshContentZone and previewContent are ignored with a warning, and the "ecz" behavior setting has no effect
- Feedback widgets: presentFeedbackWidget, presentNPS, presentSurvey and presentRating show nothing, and onFinished gets an error. Getting the widget list, getting widget data and reporting a widget manually keep working, so the app can still show widgets in its own UI
- Legacy rating widgets (presentRatingWidgetWithID) are not shown. The native star rating dialog is not a web view and keeps working
- Meant for apps that don't use these features and want no web view code to run, for example to pass a security review
- A build that leaves out the web view code (the "-nw" builds, see SDK Metadata) behaves as if this option were set

```text
CountlyConfig.setWebviewDisplayOption(option: WebViewDisplayOption)
```

**Logic:** Chooses how content and feedback widgets are placed on the screen: IMMERSIVE (the default, full screen) or SAFE_AREA (inside the device's safe area). See "Display Behavior" in Content Zone.

#### Options Described With Their Features

These config options are described in the sections of their features. The table lists them so that the config object covers them all.

| Option | Purpose | Default | Server key | Described in |
|---|---|---|---|---|
| `setRequestDropAgeHours(hours: int)` | Drops stored requests older than this many hours | 0 (off) | dort | [Request Drop by Age](../sdk-development-guide.md#request-drop-by-age) |
| `setFailedRequestCooldown(seconds: int)` | Wait after a failed request before it is tried again | 60 seconds | - | [Failed Requests](../sdk-development-guide.md#failed-requests) |
| `enableRequestCompression()` | Send request bodies between 1 KB and 1 MB gzip-compressed, once the server says that it reads them | off | - | [Request Compression](../sdk-development-guide.md#request-compression) |
| `setParameterTamperingProtectionSalt(salt: String)` | Adds the "checksum256" to every request | no salt | - | [Parameter Tampering](../sdk-development-guide.md#parameter-tampering) |
| `setEventQueueSizeToSend(threshold: int)` | Number of events that makes a request | 100 | eqs | [Event Queue](../sdk-development-guide.md#event-queue) |
| `setMaxRequestQueueSize(size: int)` | Most requests the queue keeps | 1000 | rqs | [Queue Size Limit](../sdk-development-guide.md#queue-size-limit) |
| `disableGradualRequestCleaner()` | Trims an overfull queue in one step | gradual trimming | - | [Queue Size Limit](../sdk-development-guide.md#queue-size-limit) |
| `enableManualSessionControl()` | The app begins, updates and ends sessions | automatic sessions | ast | [Sessions](../sdk-development-guide.md#sessions) |
| `enableManualSessionControlHybridMode()` | Manual begin and end, automatic updates | off | - | [Sessions](../sdk-development-guide.md#sessions) |
| `disableBackoffMechanism()` | No pause when the server answers slowly | backoff on | bom | [Backoff Mechanism](../sdk-development-guide.md#backoff-mechanism) |
| `setRequiresConsent(required: boolean)` | Features work only after their consent is given | false | cr | [User Consent](../sdk-development-guide.md#user-consent) |
| `setConsentEnabled(featureNames: String[])`, `giveAllConsents()` | Consent given at init | none | - | [User Consent](../sdk-development-guide.md#user-consent) |
| `setLocation(countryCode, city, gpsCoordinates, ipAddress)` | Location values used from init on | none | lt | [Recording Location](../sdk-development-guide.md#recording-location) |
| `disableLocation()` | Starts with location tracking off | location on | lt | [Recording Location](../sdk-development-guide.md#recording-location) |
| `setMetricOverride(metricOverride: Map<String, String>)` | Replaces device metrics the SDK collects | none | - | [Device Metrics](../sdk-development-guide.md#device-metrics) |
| `setUserProperties(userProperties: Map<String, Object>)` | User properties saved at the end of init | none | - | [User Profiles](../sdk-development-guide.md#user-profiles) |
| `setDeviceId`, `enableOfflineMode`, `enableClearStoredDeviceId` | Device ID at init | generated ID | - | [Device ID Management](../sdk-development-guide.md#device-id-management) |
| `setLoggingEnabled`, `setLogListener`, `disableSDKLoggingInProduction` | Console logs, log listener, logs in production builds | off | - | [Logging / Debug Mode](../sdk-development-guide.md#logging--debug-mode) |
| `sdkInternalLimits`: `setMaxKeyLength`, `setMaxValueSize`, `setMaxValueSizePicture`, `setMaxSegmentationValues`, `setMaxBreadcrumbCount`, `setMaxStackTraceLinesPerThread`, `setMaxStackTraceLineLength` | Size limits of recorded data | see section | lkl, lvs, lsv, lbc, ltlpt, ltl | [SDK Internal Limits](../sdk-development-guide.md#sdk-internal-limits) |
| `setSDKBehaviorSettings`, `disableSDKBehaviorSettingsUpdates` | Settings used until the server answers; no fetches | - | - | [SDK Behavior Settings](../sdk-development-guide.md#sdk-behavior-settings) |
| `disableHealthCheck()` | No health check request | health check on | - | [Health Checks](../sdk-development-guide.md#health-checks) |
| `setDirectAttribution`, `setIndirectAttribution` | Attribution recorded at the end of init | none | - | [Attribution](../sdk-development-guide.md#attribution) |
| `setShouldIgnoreAppCrawlers`, `setAppCrawlerNames` (app SDKs) | Creates no data on known app crawlers | off | - | [Bot/Crawler Detection](../sdk-development-guide.md#botcrawler-detection) |
| `enableImmediateRequestOnStop()` | stop() closes directly, without sending (SDKs that can hold up closing) | close by sending | - | [Closing the SDK](../sdk-development-guide.md#closing-the-sdk) |
| Sub-configs: crashes, views, content, push, heatmaps, remote config, star rating, experimental, APM | Feature options | - | - | Exposed Methods of each feature |

### Logging / Debug Mode

The SDK should have a logging flag in the init config (for example `setLoggingEnabled(true)`). It is off by default. If it is enabled, the SDK prints its logs to the console. If it is not enabled, no logs are printed to the console.

This flag functions independently of the log listener and of log gathering (both described below). The table shows where a log line goes:

|  | Log printed to console | Log printed to listener |
|---|---|---|
| Nothing set | No | No |
| Only flag set | Yes | No |
| Only listener set | No | Yes |
| Flag and listener set | Yes | Yes |

Other rules for the flag:

- **Production builds** - console logs of a published app can be read by other apps or by anyone with the device, and they slow the app down. Where the platform can tell a debug build from a production (release) build, the SDK offers a switch in the init config, for example `disableSDKLoggingInProduction()`, that keeps console logs off in production builds even when the flag is on. The switch is off by default, so without it the flag alone decides. Browser and server SDKs, which have no such build types, don't offer it. The switch doesn't affect the log listener or log gathering.
- **Health check counts** - every error and warning log must be counted for the [health check](../sdk-development-guide.md#health-checks), whether or not the line is printed anywhere. Counts made before the health check module is ready must be kept and added to it, not lost.
- **No wasted work** - when nothing wants a log line (no console, no listener, no gathering for that level), the SDK should not build the message string at all.

#### Log Messages

No two places should have the same log message. All messages should be unique: knowing the log message and the SDK version, it should be unambiguous which line printed that message.
To help with that, the log messages could include the internal "module" or "section" name from where they were called. If the function called is part of the public API of the SDK, the log should include the function name.

```text
[ModuleName] functionName, Some message
```

If there is a message tag/group mechanism on the platform, the tag name "Countly" should be used. If there is no tag/group mechanism available, the name "Countly" should be added to each message.

```text
[Countly] [ModuleName] functionName, Some message
```

All calls that can be called by developers should produce a log message to indicate what is being called.

The goal is to have good enough log coverage so that it's easy to understand what was happening with the SDK and how it was used when an SDK integrator provides their logs.

Logs must not contain secrets that the integrator would not want to share: do not print the parameter tampering salt or the values of custom request headers (they often carry tokens). When the SDK runs several instances, each line should show which instance printed it, for example by adding the instance name or the app key to the line.

#### Log Levels

When implementing logs, the SDK should follow these levels:

- **Error** - this is an issue that needs attention right now. E.g.:

  - try-catch block errors
  - missing `url` or `app_key`
- **Warning** - this is something that is potentially an issue. E.g.:

  - deprecated methods
  - wrong parameters provided
  - SDK is not initialized yet
- **Info** - informs about the usual working of the SDK. E.g.:

  - public method calls
  - provided init config options
  - initializations of modules
- **Debug** - this should contain logs from the internal workings of the SDK. E.g.:

  - request success response
  - failed request
  - unique inner function checks
- **Verbose** - this should give an even deeper look into the SDK's inner working (noisy). E.g.:

  - No consent given

By using log levels "info" and above, it should be clear what the developer was doing with the SDK and in what order the calls were made. "Debug" and above should give a good enough look into the SDK's internal state and a good overview of its configuration.

The SDK may offer a minimum log level in the init config, so that lower levels are not printed or passed to the listener. If it does, the default should be Debug, so that only the noisy Verbose lines are left out and the call order and configuration stay visible.

Platforms that don't have explicit log levels should print the level manually at the start of the log, in square brackets. Any of these variants is fine, as long as it's consistent within the SDK:

- [ERROR], [WARNING], [INFO], [DEBUG], [VERBOSE]
- [Error], [Warning], [Info], [Debug], [Verbose]
- [error], [warning], [info], [debug], [verbose]

If there are the same number of log levels available but with different names, the closest ones available for the platform should be picked.

If there are fewer than 5 log levels available, multiple levels should be printed in the same platform level, and the appropriate tag in square brackets should be printed at the start.

For example, if there are only 3 levels "error", "info" and "debug", then "Error" and "Warning" would be printed in the "error" channel, and "Debug" and "Verbose" would be printed in the "debug" channel.

```text
E: [Error] [Countly] [ModuleName] functionName, Countly issue bla bla
E: [Warning] [Countly] [ModuleName] functionName, You are trying to use this feature in a deprecated way
```

Depending on the function call, the function parameters should also be printed, enclosed in square brackets. For example, event keys or simple numerical values.

```text
I: [Info] [Countly] [ModuleEvent] recordEvent, event is being recorded key: [Login], count: [2], segmentation: [{"isLoggedIn":true, "name":"Something"}]
```

For functions which receive a callback, a bool is enough to indicate whether a callback was provided.

#### Log Listener

Sometimes an integrated SDK does not behave as expected in a release build that is used by clients. In those cases it would be valuable to see the inner workings of the SDK, but the SDK logs can't be accessed. It is also not recommended to print those logs in a published app, as they might leak private info to other apps on the same device.

This is why the log listener feature exists. During init, the developer can set up a log listener, for example a callback (`setLogListener`). If such a listener is set, logs are passed to it, even when the logging flag is off. For every log, the listener receives 2 values: first the message string, and then the log level of that message, so that it can be used as an indication of the message's importance. Because the level is passed separately, the message should not need a level prefix.

The listener runs inside the SDK's own code paths:

- A listener that throws must not break the SDK. Wrap each call and report the failure to the console only.
- The listener may be called from any thread, sometimes while the SDK holds an internal lock. Document that it should return quickly and must not call back into the SDK.

#### Log Gathering

Log gathering lets a Countly server operator collect an SDK's logs from a specific user's device, for support and debugging, without asking the integrator for a new build. It is off until the server asks for it, and it works independently of the logging flag and the listener.

- **Turning it on** - the server sends the top-level key "lg" in the [SDK Behavior Settings](../sdk-development-guide.md#sdk-behavior-settings) response, next to "c", "v" and "t": `{"e": enabled, "i": gather ID, "l": levels, "b": batch size}`. "l" is a string of level letters from "ewidv" (error, warning, info, debug, verbose). "b" is the number of lines per upload: default 100, minimum 10, maximum 500. When "e" is true but there is no gather ID, the SDK must not gather, because the server rejects batches without one.
- **Only a live answer decides** - "lg" is read from the answer of a fetch and never stored, so stored or provided behavior settings never turn gathering on. The server sends "lg" only while a gather is running for that user, always with "e" true; it doesn't send "e" false. A live answer without a usable "lg" therefore means "no gather": the SDK stops gathering, as it does for "e" false.
- **Stopping** - when a gather stops, the SDK sends the lines it still holds once, under that gather's ID; the server still accepts this last batch for a short while after the operator stopped the gather. When "lg" brings a different gather ID, the lines held for the previous gather are dropped, because the server would reject them. A failed fetch leaves a running gather as it is.
- **Before the first answer** - until the first live answer arrives, nothing is decided. The SDK may keep the lines of this period provisionally, at every level, so that a gather started for this user also shows how the SDK started. If the answer turns gathering on, the SDK keeps the provisional lines of the requested levels. If the answer has no "lg", if the fetch fails, or if no fetch will be made in this run (behavior settings updates disabled, offline mode), it discards them.
- **Collecting** - the SDK keeps a copy of each log line of a requested level in memory, without the level prefix. Lines longer than 4,096 characters are cut. The buffer holds at most 500 lines, the largest batch the server may ask for. It also needs a character limit, for example 128 KB, because a single line can be 4,096 characters long. When the characters held come close to that limit, the SDK sends what it holds as a smaller batch. Lines that don't fit are dropped and counted.
- **Uploading** - when a batch is full, the SDK queues a request with the parameter `sdk_logs={"i": gather ID, "d": dropped line count, "l": [{"t": timestamp in ms, "l": level letter, "m": message}, ...]}`. The server accepts the batch only if the gather ID matches the gather that is running for that user.
- **No loops** - log lines that the SDK writes while building or sending a log upload must not be gathered, otherwise every upload would create the next one.
- **Consent and privacy** - while consent is required, a gathered line about a feature must not be uploaded until consent for that feature is given; until then it is held separately. A line that belongs to no feature needs both the "events" and the "users" consent. When the device ID changes without merge, the SDK first sends the lines it holds under the old device ID and then stops gathering; the answer of a fetch that was already on its way when the ID changed belongs to the previous user, and its "lg" is ignored. A change with merge keeps the gather, because the server moves it to the merged user. When the SDK is halted, gathering pauses until the next start. These rules keep one user's logs out of another user's profile.
