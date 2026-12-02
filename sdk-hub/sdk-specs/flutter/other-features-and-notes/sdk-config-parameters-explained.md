---
title: "Flutter > Other Features and Notes > SDK Config Parameters Explained"
id: 360037944212
url: https://support.countly.com/hc/en-us/articles/360037944212-Flutter
section: "SDK Specs"
edited_at: 2026-12-02T01:37:51Z
page: ../../flutter.md
---

### SDK Config Parameters Explained

Here is the list of functionalities "CountlyConfig" provides:

- [**Device Id**](../../flutter.md#device-id-management) **-** A device ID is a unique identifier for your users. You may specify the device ID yourself or allow the SDK to generate it.
- [**Enable Logging**](../../flutter.md#sdk-logging) **-** To enable countly internal debugging logs.
- [**Enable Crash Reporting**](../../flutter.md#automatic-crash-handling) **-** To enable uncaught crash reporting.
- [**Salt**](../../flutter.md#parameter-tampering-protection) **-** Set the optional salt to be used for calculating the checksum of requested data which will be sent with each request.
- [**Event queue threshold**](../../flutter.md#setting-an-event-queue-threshold) **-** Set the threshold for event grouping. Event count that is bellow the threshold will be sent on update ticks.
- **setUpdateSessionTimerDelay(int delay)** - Sets the interval, in seconds, for the automatic session update calls. Values below 1 are ignored.
- [**Custom Crash Segment**](../../flutter.md#automatic-crash-report-segmentation) **-**Set custom crash segmentation which will be added to all recorded crashes.
- [**User consent**](../../flutter.md#user-consent) - Set if consent should be required and give consents.
- [**Forcing HTTP POST**](../../flutter.md#forcing-http-post) **-** When set to **true**, all requests made to the Countly server will be done using HTTP POST. Otherwise, the SDK sends all requests using the HTTP GET method. In some cases, if the data to be sent exceeds the 1800-character limit, the SDK uses the POST method. The default value is **false**.
- [**Star Rating Text**](../../flutter.md#star-rating-dialog) **-** Set shown title, message and dismiss buttim text for the star rating dialogs. **(no Web platform support)**
- [**Application Performance Monitoring**](../../flutter.md#application-performance-monitoring) **-** Enable APM features, which includes the recording of app start time. **(no Web platform support)**
- [**Set User Location**](../../flutter.md#set-user-location) **-** Set user location manually instead of using Countly server to use GeoIP database to deduce a user's location.
- [**Max Queue Size Limit**](../../flutter.md#setting-maximum-request-queue-size) **-** Set maximum size for the request queue.
- [**Manual Sessions**](../../flutter.md#manual-sessions) **-** To enable manual session handling **(only hybrid mode on the Web platform)**
- [**Automatic Remote Config**](../../flutter.md#automatic-remote-config-triggers) **-** If enabled, will automatically download newest remote config values.
- [**Direct Attribution**](../../flutter.md#direct-attribution) **-** Report direct user attribution
- [**Indirect Attribution**](../../flutter.md#indirect-attribution) **-** Report indirect user attribution **(no Web platform support)**
- **disableStoringDefaultPushConsent()** - Disable storing the default push consent on initialization on Android.
- **disableViewRestartForManualRecording()** - To disable auto close/restart behavior of manual views on app background/foreground actions.
- **enableManualSessionControlHybridMode()** - Let the SDK update the running session while manual session handling is enabled. See Hybrid Mode. **(Android and iOS)**
- **setLogListener(LogListener logListener)** - Receive every log message of the SDK and its level. See Log Listener.
- **disableSDKLoggingInProduction()** - Keep the console logs of the SDK off in release builds. **(Android)**
- **enableRecordAllThreadsWithCrash()** - Add the stack traces of all Java threads to the recorded crashes. **(Android)**
- **enableClearStoredDeviceId()** - Clear the stored device ID when the SDK starts. For development only. See Clearing the Stored Device ID. **(Android and iOS)**
- **setTrackOrientationChanges(bool shouldTrack)** - Set if the SDK records the device orientation and its changes. It does by default. **(Android and iOS)**
- **setMetricOverride(Map\<String, String> metrics)** - Override the metrics sent when a session begins, or add custom ones. See Custom Metrics. **(Android and iOS)**
- **enableRequestCompression()** - Send gzip-compressed requests to servers that accept them. See Request Compression. **(Android and iOS)**
- **disableHealthCheck()** - Stop the health check request that the SDK sends once per initialization. See Health Check. **(Android and iOS)**
- **disableWebView()** - Turn off content, feedback widgets and rating widgets, which the SDK shows in a web view. **(Android)**
- **setAppCrawlerNames(List\<String> names)** - Add device names to the app crawlers whose data the SDK ignores. See Ignoring App Crawlers. **(Android)**
- **sendPushTokenAlways()** - Send the push token also for the users who did not allow notifications. **(iOS)**
- **doNotShowAlertForNotifications()** - Do not show the Countly push notifications that arrive while the app is in the foreground. **(iOS)**
- **setWebSDKUrl(String url)** - Load the Web SDK script from your own address. See Web Builds. **(Web)**
- **content.disableAutoContentTriggers()** - Turn off content triggers. See Content Triggers. **(Android and iOS)**
- **content.setAllowedIntentSchemes(List\<String> schemes)** and **push.setAllowedIntentSchemes(List\<String> schemes)** - Limit the link schemes that content, feedback widgets and push notifications open. See Allowed Link Schemes. **(Android)**
- **sdkInternalLimits.setMaxValueSizePicture(int size)** - Limit the length of the profile picture URL. See Picture Value Size. **(Android and iOS)**
