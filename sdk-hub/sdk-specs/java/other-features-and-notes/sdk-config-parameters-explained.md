---
title: "Java > Other Features and Notes > SDK Config Parameters Explained"
id: 360037813891
url: https://support.countly.com/hc/en-us/articles/360037813891-Java
section: "SDK Specs"
edited_at: 2026-11-30T13:35:26Z
page: ../../java.md
---

### SDK Config Parameters Explained

These are the methods that lets you set values in your Countly config object:

- **setUpdateSessionTimerDelay(int delay)** - Sets the interval, in seconds, for the automatic session update calls. Default is 60. 0 turns the time based updates off, and negative values are ignored.
- **setEventQueueSizeToSend()** - Sets the threshold for event grouping.
- **setSdkPlatform(String platform)** - Sets the SDK platform if it is used in multiple platforms. Default value is OS name.
- **setRequiresConsent(boolean requiresConsent)** - Enable GDPR compliance by disallowing SDK to record any data until corresponding consent calls are made. Default is false.
- **setMetricOverride(Map\<String, String> metricOverride)** - Mechanism for overriding metrics that are sent together with "begin session" requests and remote.
- **setApplicationVersion(String version)** - Change application version reported to Countly server.
- **setApplicationName(String name)** - Change application name reported to Countly server.
- **setLoggingLevel(LoggingLevel loggingLevel)** - Logging level for Countly SDK. Default is OFF.
- **enableParameterTamperingProtection(String salt)** - Enable parameter tampering protection.
- **setRequestQueueMaxSize(int requestQueueMaxSize)** - In backend mode set the in memory request queue size. Default is 1000.
- **enableForcedHTTPPost()** - Force usage of POST method for all requests.
- **setCustomDeviceId(String customDeviceId)** - Set device id to specific string and strategy to `DeviceIdStrategy.CUSTOM_ID`.
- **setLogListener(LogCallback logCallback)** - Add a log callback that will duplicate all logs done by the SDK.
- **enrollABOnRCDownload()** - Enables A/B tests enrollment when remote config keys downloaded
- **remoteConfigRegisterGlobalCallback(RCDownloadCallback callback)** - Register a callback to be called when remote config values is downloaded
- **enableRemoteConfigValueCaching()** - Enable caching of remote config values
- **enableRemoteConfigAutomaticTriggers()** - Enable automatic download of remote config values on triggers
- **disableLocation()** - Disable location tracking
- **setLocation(String countryCode, String city, String geoLocation, String ipAddress)** - Set location parameters to be sent with session begin
- **setMaxBreadcrumbCount(int maxBreadcrumbCount)** - To change maximum limit of crash breadcrumb
- **disableUnhandledCrashReporting()** - To disable unhandled crash reporting
- **addCustomNetworkRequestHeaders(Map\<String, String> customHeaderValues)** - Adds custom header key/value pairs to each request.
- **disableAutoSendUserProperties()** - Disable automatic sending of user properties on triggers: when an event recorded, during an internal tick, when a session call made.
- **content.setZoneTimerInterval(int seconds)** - How often the SDK checks for content while it is in a content zone. Default is 30 seconds, values below 15 are ignored.
- **content.setGlobalContentCallback(ContentCallback callback)** - Register a callback that is called when a content block is completed or closed.
- **content.setContentUrlHandler(ContentUrlHandler handler)** - Take over opening the links that content blocks and feedback widgets ask to open.
- **content.disableAutoContentTriggers()** - Turn off the [content triggers](../../java.md#content-triggers).
- **setMaxKeyLength(int maxKeyLength)** - Limit the length of the keys the SDK records. There is no limit by default.
- **setSdkBehaviorSettings(String sdkBehaviorSettings)** - Provide [SDK behavior settings](../../java.md#sdk-behavior-settings) to apply at initialization.
- **disableSdkBehaviorSettingsUpdates()** - Stop the SDK from requesting SDK behavior settings from the server.
- **enableRequestCompression()** - Send request bodies gzip-compressed once the server says that it accepts them.
- **disableBackoffMechanism()** - Turn off the backoff mechanism.
- **disableHealthCheck()** - Turn off the health check request.
