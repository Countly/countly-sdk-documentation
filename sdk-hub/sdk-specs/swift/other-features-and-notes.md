---
title: "Swift > Other Features and Notes"
id: 31734326636572
url: https://support.countly.com/hc/en-us/articles/31734326636572-Swift
section: "SDK Specs"
edited_at: 2026-12-28T10:31:46Z
page: ../swift.md
---

## Other Features and Notes

### SDK Config Parameters Explained

These are the properties of `CountlyConfig` you can set before calling `start(with:)`, grouped by feature. Only `appKey` and `host` are mandatory.

**Core**

- **appKey**: Mandatory. The app key of your application in Countly, from **Management > ApplicationsManage > General > Projects**.
- **host**: Mandatory. The URL of your Countly server, starting with `https://`, or `http://` when no certificate is pinned.
- **deviceID** (default generated): A device ID of your own. Without one, the SDK generates one on the first start and keeps it.
- **features** (default empty): Optional features to switch on: `.crashReporting` and `.pushNotifications`.
- **instanceName** (default not set): The name of a named instance, checked against the name given to `Countly.instance(named:)`. Leave it unset for the default instance.
- **customMetrics** (default empty): Device metrics to override or add, sent with the session start.
- **sdkName and sdkVersion** (default not set): The name and version a bridge SDK reports in place of this SDK's own.

**Sessions and Events**

- **manualSessionHandling** (default `false`): Leaves beginning, updating, and ending sessions to your application.
- **enableManualSessionControlHybridMode** (default `false`): With manual sessions, the SDK still sends the periodic session updates.
- **updateSessionPeriod** (default `60`, `20` on watchOS): Seconds between session updates and event batches.
- **eventSendThreshold** (default `100`): The number of recorded events that sends a batch before the next session update.
- **enableOrientationTracking** (default `true`): Records the device orientation when it changes.

**Views**

- **enableAutomaticViewTracking** (default `false`): Reports view controllers automatically on iOS, tvOS, and visionOS.
- **automaticViewTrackingExclusionList** (default empty): View names, class names, or superclasses that automatic view tracking skips.
- **disableSwizzling** (default `false`): Turns automatic view tracking off for this instance.
- **globalViewSegmentation** (default not set): Segmentation added to every view.
- **disableViewRestartForManualRecording** (default `false`): Keeps manual views stopped after the application returns from the background.

**Device ID and Consent**

- **temporaryDeviceIDMode** (default `false`): Starts in temporary device ID mode, which sends nothing until a device ID is set.
- **resetStoredDeviceID** (default `false`): Drops the stored device ID at start.
- **requiresConsent** (default `false`): Collects nothing until consent is given for a feature.
- **consents** (default empty): The features consent is given for at start.
- **enableAllConsents** (default `false`): Gives consent for every feature at start.

**Push Notifications**

- **pushTestMode** (default not set): `.development` for builds run from Xcode and `.testFlightOrAdHoc` for TestFlight and ad hoc builds. Leave it unset for App Store builds.
- **sendPushTokenAlways** (default `false`): Sends the token even when the user has not allowed notifications.
- **disableAutomaticPushHandling** (default `false`): Keeps the SDK out of the notification delegates, so you forward the callbacks yourself.
- **doNotShowAlertForNotifications** (default `false`): Shows no banner for a notification that arrives while the application is in the foreground.
- **launchNotification** (default not set): The user info of the notification that launched a macOS application.
- **pushActionHandler** (default not set): Sees the link of a tapped notification first and can take it over.
- **pushAllowedLinkSchemes** (default empty): The schemes notification links may open. Empty allows every scheme except the dangerous ones.

**Location and User Profiles**

- **location, city, isoCountryCode, and ipAddress** (default not set): The user's location, sent with the next session start.
- **disableLocation** (default `false`): Erases the location stored on the server and stops it from being inferred.
- **providedUserProperties** (default not set): User properties applied before the first request leaves the device.

**Remote Config**

- **enableRemoteConfigAutomaticTriggers** (default `false`): Downloads every value at start and after a device ID change.
- **enableRemoteConfigValueCaching** (default `false`): Keeps the values a later download did not return.
- **enrollABOnRCDownload** (default `false`): Enrolls the user into A/B tests when values are downloaded.
- **remoteConfigRegisterGlobalCallback(_:)**: Registers a callback for every remote config download.

**Crashes and Attribution**

- **crashSegmentation** (default not set): Segmentation added to every crash report.
- **crashes.crashFilterCallback** (default not set): Inspects each crash report before it is sent. Return `true` to drop it.
- **campaignType and campaignData** (default not set): Direct attribution, sent at start when both are set.
- **indirectAttribution** (default not set): Advertising identifiers, such as the IDFA, sent at start.

**Content**

- **content.zoneTimerInterval** (default `30`, at least `15`): Seconds between content fetches.
- **content.globalContentCallback** (default not set): Told when a content is completed or closed.
- **content.contentURLHandler** (default not set): Handles a link from content first.
- **content.allowedLinkSchemes** (default empty): The schemes links from content and feedback widgets may open. Empty allows every scheme except the dangerous ones.
- **content.webViewDisplayOption** (default `.immersive`, `.safeArea` on macOS): Whether content covers the whole screen or stays inside the safe area.
- **content.overlayCornerRadius** (default not set): The corner radius of the overlay. On macOS the window's radius is used when it is not set.
- **content.enableContentReloadOnStall** (default `false`): Loads a content again when it has not finished loading after `contentReloadOnStallTimeout` milliseconds (`1000` by default).
- **content.disableZoom and content.disableRotation** (default `false`): Stops the user from zooming content, and keeps a content in the orientation it was shown in.
- **content.showWidgetsWithinApp** (default `false`): On macOS, keeps content and feedback widgets inside the application window.

**Networking and Security**

- **requestTimeoutDuration** (default `30`): Seconds before a request times out.
- **failedRequestCooldown** (default `60`): Seconds the request queue waits after a failed request.
- **storedRequestsLimit** (default `1000`): Requests kept in the queue. Beyond it, the oldest is dropped.
- **requestDropAgeHours** (default `0`): Drops queued requests older than this many hours. `0` keeps them.
- **disableGradualRequestCleaner** (default `false`): Trims a queue over `storedRequestsLimit` in one step instead of 100 requests at a time.
- **customNetworkRequestHeaders** (default not set): HTTP headers added to every request.
- **urlSessionConfiguration** (default `.default`): The URL session configuration used for every request.
- **secretSalt** (default not set): The salt for the request checksum, the same as in Countly.
- **pinnedCertificates** (default empty): Certificate files bundled with the application. The server's key must match one of them.
- **shouldIgnoreTrustCheck** (default `false`): Skips the server trust evaluation. Use it only for testing.
- **disableBackoffMechanism** (default `false`): Keeps sending at the usual pace when the server answers slowly.
- **disableWebView** (default `false`): Never shows content or feedback widgets.

**Logging, Behavior Settings, and Diagnostics**

- **enableDebug** (default `false`): Prints the SDK's log to the console.
- **internalLogLevel** (default `.debug`): The lowest level that is logged.
- **disableSDKLoggingInProduction** (default `false`): Keeps console logs off in release builds, even with `enableDebug` set.
- **loggerDelegate** (default not set): Receives every log line at the configured level.
- **sdkBehaviorSettings** (default not set): SDK behavior settings as a JSON string, applied before the first fetch.
- **disableSDKBehaviorSettingsUpdates** (default `false`): Stops the SDK from fetching SDK behavior settings.
- **disableHealthCheck** (default `false`): Turns off the health check sent at start.
- **experimental.enablePreviousNameRecording and experimental.enableVisibilityTracking** (default `false`): Experimental segmentation, described in [Experimental Features](../swift.md#experimental-features).

The limits on `sdkInternalLimits` are described in [SDK Internal Limits](../swift.md#sdk-internal-limits).

### Changing Host and App Key

A running instance can move to another server or app. What belongs to the old app is sent under the old key first:

```swift
Countly.shared.setNewHost("https://another.server.ly")
Countly.shared.setNewAppKey("ANOTHER_APP_KEY")
```

The request queue can then be brought in line with `requestQueue.replaceAllAppKeysInQueueWithCurrentAppKey()` or `requestQueue.removeDifferentAppKeysFromQueue()`.

### Interacting with the Request Queue

```swift
let queue = Countly.shared.requestQueue
print(queue.count)
queue.attemptToSendStoredRequests()
queue.flushQueues()
```

`flushQueues()` deletes every queued request and recorded event.

### SDK Behavior Settings

SDK behavior settings let you change the SDK's behavior from Countly, such as switching tracking off or changing limits. The SDK fetches them at start and every few hours. To apply settings before the first fetch, pass them as a JSON string, and `disableSDKBehaviorSettingsUpdates` keeps the SDK from fetching:

```swift
config.sdkBehaviorSettings = #"{"v":2,"t":0,"c":{"tracking":true}}"#
config.disableSDKBehaviorSettingsUpdates = false
```

### Backoff Mechanism

When the server answers slowly, the SDK waits before sending more, so a busy server is not flooded. `disableBackoffMechanism` turns this off.

### Health Checks

The SDK sends one health check per launch with counts of its own errors and warnings, which show in Countly under **Utilities > SDK Manager > Health CheckManage > General > SDKs > Health**. `disableHealthCheck` turns it off.

### Attribution

Report the campaign a user came from:

```swift
Countly.shared.attribution.recordDirectAttribution(campaignType: "countly", campaignData: #"{"cid":"CAMPAIGN_ID","cuid":"USER_ID"}"#)
Countly.shared.attribution.recordIndirectAttribution(["idfa": "IDFA_VALUE"])
```

Both can be given at start with `campaignType` and `campaignData`, and `indirectAttribution`.

### Custom Metrics

Override or add device metrics sent with the session start:

```swift
config.customMetrics = ["_app_version": "2.1.0-beta", "store": "enterprise"]
```

```swift
Countly.shared.recordMetrics(["_carrier": "Example Telecom"])
```

### Custom HTTP Header Values

```swift
config.customNetworkRequestHeaders = ["X-Tenant": "acme"]
```

```swift
Countly.shared.addCustomNetworkRequestHeaders(["X-Tenant": "globex"])
```

Every request is an HTTP POST. `urlSessionConfiguration` lets you supply a URL session configuration of your own.

### Direct Requests

```swift
Countly.shared.addDirectRequest(["custom_param": "value"])
```

Keys the SDK sets itself, such as the device ID and the app version, are dropped.

### SDK Internal Limits

The SDK limits the data you record, so that a mistake cannot send large amounts of it to your server. A value over its limit is truncated, and where a count is limited the oldest items are dropped. Set the limits on `sdkInternalLimits` before start. SDK behavior settings can change them later. You can check the exact parameters these limits affect [here](https://support.countly.com/hc/en-us/articles/9290669873305#sdk_internal_limits).

#### Key Length

Limits the length of every key you set, such as event keys, view names, segmentation keys, and user property keys (default: 128 characters):

```swift
config.sdkInternalLimits.maxKeyLength = 64
```

#### Value Size

Limits the length of string values, such as segmentation values and user property values (default: 256 characters). A profile picture URL has its own limit, `maxValueSizePicture` (default: 4096 characters):

```swift
config.sdkInternalLimits.maxValueSize = 128
```

#### Segmentation Values

Limits the number of key-value pairs in one segmentation (default: 100):

```swift
config.sdkInternalLimits.maxSegmentationValues = 50
```

#### Breadcrumb Count

Limits the number of crash breadcrumbs kept. Recording one more drops the oldest (default: 100):

```swift
config.sdkInternalLimits.maxBreadcrumbCount = 50
```

#### Stack Trace Lines Per Thread

Limits the number of stack trace lines recorded per thread (default: 30):

```swift
config.sdkInternalLimits.maxStackTraceLinesPerThread = 20
```

#### Stack Trace Line Length

Limits the characters of each stack trace line and of the crash message (default: 200):

```swift
config.sdkInternalLimits.maxStackTraceLineLength = 150
```

### Suspending and Halting

```swift
Countly.shared.suspend()
Countly.shared.resume()
Countly.shared.halt(clearStorage: false)
```

`suspend()` sends what is pending and closes the session, and `resume()` continues tracking. `halt(clearStorage:)` stops the instance; with `clearStorage: true` it erases everything it stored.

### Experimental Features

`experimental.enablePreviousNameRecording` adds the previous view's name to views and the current view's name and the previous event's key to events. `experimental.enableVisibilityTracking` records whether the application was visible when an event was recorded.

```swift
config.experimental.enablePreviousNameRecording = true
config.experimental.enableVisibilityTracking = true
```
