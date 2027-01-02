---
title: "Flutter > Other Features and Notes"
id: 360037944212
url: https://support.countly.com/hc/en-us/articles/360037944212-Flutter
section: "SDK Specs"
edited_at: 2026-12-28T10:31:49Z
page: ../flutter.md
---

## Other Features and Notes

### SDK Config Parameters Explained

Here is the list of functionalities "CountlyConfig" provides:

- [**Device Id**](../flutter.md#device-id-management) **-** A device ID is a unique identifier for your users. You may specify the device ID yourself or allow the SDK to generate it.
- [**Enable Logging**](../flutter.md#sdk-logging) **-** To enable countly internal debugging logs.
- [**Enable Crash Reporting**](../flutter.md#automatic-crash-handling) **-** To enable uncaught crash reporting.
- [**Salt**](../flutter.md#parameter-tampering-protection) **-** Set the optional salt to be used for calculating the checksum of requested data which will be sent with each request.
- [**Event queue threshold**](../flutter.md#setting-an-event-queue-threshold) **-** Set the threshold for event grouping. Event count that is bellow the threshold will be sent on update ticks.
- **setUpdateSessionTimerDelay(int delay)** - Sets the interval, in seconds, for the automatic session update calls. Values below 1 are ignored.
- [**Custom Crash Segment**](../flutter.md#automatic-crash-report-segmentation) **-**Set custom crash segmentation which will be added to all recorded crashes.
- [**User consent**](../flutter.md#user-consent) - Set if consent should be required and give consents.
- [**Forcing HTTP POST**](../flutter.md#forcing-http-post) **-** When set to **true**, all requests made to the Countly server will be done using HTTP POST. Otherwise, the SDK sends all requests using the HTTP GET method. In some cases, if the data to be sent exceeds the 1800-character limit, the SDK uses the POST method. The default value is **false**.
- [**Star Rating Text**](../flutter.md#star-rating-dialog) **-** Set shown title, message and dismiss buttim text for the star rating dialogs. **(no Web platform support)**
- [**Application Performance Monitoring**](../flutter.md#application-performance-monitoring) **-** Enable APM features, which includes the recording of app start time. **(no Web platform support)**
- [**Set User Location**](../flutter.md#set-user-location) **-** Set user location manually instead of using Countly server to use GeoIP database to deduce a user's location.
- [**Max Queue Size Limit**](../flutter.md#setting-maximum-request-queue-size) **-** Set maximum size for the request queue.
- [**Manual Sessions**](../flutter.md#manual-sessions) **-** To enable manual session handling **(only hybrid mode on the Web platform)**
- [**Automatic Remote Config**](../flutter.md#automatic-remote-config-triggers) **-** If enabled, will automatically download newest remote config values.
- [**Direct Attribution**](../flutter.md#direct-attribution) **-** Report direct user attribution
- [**Indirect Attribution**](../flutter.md#indirect-attribution) **-** Report indirect user attribution **(no Web platform support)**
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

### Example Integrations

Below you can see steps to download the Countly Flutter [example](https://github.com/Countly/countly-sdk-flutter-bridge/tree/master/example) application. It assumes Flutter is installed in your system:

```bash
# clone the Countly SDK repository
git clone https://github.com/Countly/countly-sdk-flutter-bridge.git

# dive into the cloned repo

cd countly-sdk-flutter-bridge/example

# install packages and run

flutter pub get
flutter run
```

This example application has most of the methods mentioned in this documentation, and it is an excellent way to understand how different methods work, like events, custom user profiles, and views.

### Setting Maximum Request Queue Size

When you initialize Countly, you can specify a value for the setMaxRequestQueueSize flag. This flag limits the number of requests that can be stored in the request queue when the Countly server is unavailable or experiencing connection problems.

If the server is down, requests sent to it will be queued on the device. If the number of queued requests becomes excessive, it can cause problems with delivering the requests to the server, and can also take up valuable storage space on the device. To prevent this from happening, the setMaxRequestQueueSize flag limits the number of requests that can be stored in the queue.

If the number of requests in the queue reaches the setMaxRequestQueueSize limit, the oldest requests in the queue will be dropped, and the newest requests will take their place. This ensures that the queue doesn't become too large, and that the most recent requests are prioritized for delivery.

If you do not specify a value for the setMaxRequestQueueSize flag, the default setting of 1,000 will be used.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setMaxRequestQueueSize(5000);
```

### SDK Internal Limits

Countly SDKs have internal limits to prevent users from unintentionally sending large amounts of data to the server. If these limits are exceeded, the data will be truncated to keep it within the limit. You can check the exact parameters these limits effect from [here](https://support.countly.com/hc/en-us/articles/9290669873305#sdk_internal_limits).

#### Key Length

Limits the maximum size of all user set keys (default: 128 chars):

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxKeyLength(int MAX_KEY_LENGTH);
await Countly.initWithConfig(config);
```

#### Value Size

Limits the size of all user set string segmentation (or their equivalent) values (default: 256 chars):

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxValueSize(int MAX_VALUE_SIZE);
await Countly.initWithConfig(config);
```

#### Picture Value Size

Limits the size of the user profile picture URL or path, which the value size limit does not cover (default: 4096 chars), in Android and iOS:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxValueSizePicture(int MAX_PICTURE_VALUE_SIZE);
await Countly.initWithConfig(config);
```

#### Segmentation Values

Limits the amount of user set segmentation key-value pairs (default: 100 entries):

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxSegmentationValues(int MAX_SEGMENTATION_COUNT);
await Countly.initWithConfig(config);
```

#### Breadcrumb Count

Limits the amount of user set breadcrumbs that can be recorded (default: 100 entries, exceeding this deletes the oldest one):

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxBreadcrumbCount(int MAX_BREADCRUMB_COUNT);
await Countly.initWithConfig(config);
```

#### Stack Trace Lines Per Thread

Limits the stack trace lines that would be recorded per thread (default: 30 lines):

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxStackTraceLinesPerThread(int MAX_STACK_THREAD);
await Countly.initWithConfig(config);
```

#### Stack Trace Line Length

Limits the characters that are allowed per stack trace line (default: 200 chars):

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxStackTraceLineLength(int MAX_STACK_LENGTH);
await Countly.initWithConfig(config);
```

### Attribution

> [!NOTE]
> **Platform Info**
> Indirect attribution is not supported in the Web platform.

Countly Attribution Analytics allows you to measure your marketing campaign performance by attributing installs from specific campaigns. This feature is available for the Enterprise Edition.

There are 2 forms of attribution: direct Attribution and indirect Attribution.

#### Direct Attribution

You can pass "Campaign type" and "Campaign data". The "type" determines for what purpose the attribution data is provided. Depending on the type, the expected data will differ, but usually that will be a string representation of a JSON object.

You can use `recordDirectAttribution` to set attribution values during initialization.

```java
String campaignData = 'JSON_STRING';
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.recordDirectAttribution('CAMPAIN_TYPE', campaignData);
```

You can also use `recordDirectAttribution` function to manually report attribution later:

```java
String campaignData = 'JSON_STRING';
Countly.recordDirectAttribution('CAMPAIN_TYPE', campaignData);
```

Currently this feature is limited and accepts data only in a specific format and for a single type. That type is "countly". It will be used to record install attribution. The data also needs to be a JSON object in a specific format. Either with the campaign id or with the campaign id and campaign user id.

```java
String campaignData = '{"cid":"[PROVIDED_CAMPAIGN_ID]", "cuid":"[PROVIDED_CAMPAIGN_USER_ID]"}';
Countly.recordDirectAttribution('countly', campaignData);
```

#### Indirect Attribution

This feature would be used to report things like advertising ID's. For each platform those would be different values. For the most popular keys we have a class with predefined values to use, it is called "AttributionKey".

You can use `recordDirectAttribution` to set attribution values during initialization.

```java
Map<String, String> attributionValues = {};
if(Platform.isIOS){
  attributionValues[AttributionKey.IDFA] = 'IDFA';
}
else {
  attributionValues[AttributionKey.AdvertisingID] = 'AdvertisingID';
}

CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.recordIndirectAttribution(attributionValues);
```

You can also use `recordIndirectAttribution` function to manually report attribution later

```java
Map<String, String> attributionValues = {};
if(Platform.isIOS){
  attributionValues[AttributionKey.IDFA] = 'IDFA';
}
else {
  attributionValues[AttributionKey.AdvertisingID] = 'AdvertisingID';
}

Countly.recordIndirectAttribution(attributionValues);
```

In case you would be accessing IDFA for ios, for iOS 14+ due to the changes made by Apple, regarding Application Tracking, you need to ask the user for permission to track the Application.

### Forcing HTTP POST

If the data sent to the server is short enough, the SDK will use HTTP GET requests. In case you want an override so that HTTP POST is used in all cases, call `setHttpPostForced(true)` on the config object before init.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setHttpPostForced(true); // default is false
```

### Request Compression

From version 26.8.0, the SDK can send request bodies gzip-compressed in Android and iOS, so that devices upload less data. Compression is off by default. To turn it on:

```java
config.enableRequestCompression();
```

The SDK compresses requests only after the SDK behavior settings answer of your server says that the server accepts compressed requests. Countly 27.0.1 and later do. Older servers keep getting plain requests, so you can turn compression on before you upgrade your server. Because the permission comes with the SDK behavior settings, compression needs the settings updates to be on.

The SDK compresses only the bodies of HTTP POST requests from 1 KB to 1 MB, and only when the compressed body is smaller. Requests that upload a profile picture are never compressed. If the server, or a proxy in front of it, does not accept a compressed request, the SDK sends plain requests until the next SDK behavior settings answer allows compression again.

### Setting Custom Network Request Headers

If you need to include custom network request headers in the requests sent by the SDK, you can easily add them using the following method.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setCustomNetworkRequestHeaders({'customHeaderKey': 'customHeaderValue'});
```

To add headers after init, use:

```java
Countly.instance.addCustomNetworkRequestHeaders({'customHeaderKey': 'customHeaderValue'});
```

This allows you to specify any headers your application requires for enhanced functionality or security.

### Interacting with the internal request queue

When recording events or activities, the requests don't always get sent immediately. Events get grouped together. All the requests contain the same app key which is provided in the `init` function.

There are two ways to interact with the app key in the request queue at the moment.

1. You can replace all requests with a different app key with the current app key:

```java
//Replaces all requests with a different app key with the current app key.
Countly.replaceAllAppKeysInQueueWithCurrentAppKey();
```

In the request queue, if there are any requests whose app key is different than the current app key, these requests app key will be replaced with the current app key. 2. You can remove all requests with a different app key in the request queue:

```java
//Removes all requests with a different app key in request queue.
Countly.removeDifferentAppKeysFromQueue();
```

In the request queue, if there are any requests whose app key is different than the current app key, these requests will be removed from the request queue.

To make the SDK try to send the stored requests now, use:

```java
Countly.instance.attemptToSendStoredRequests();
```

To delete the stored requests, and the recorded events that are not in a request yet, without sending them, use the call below in Android and iOS. The started timed events are kept.

```java
Countly.instance.flushQueues();
```

### Changing the Server URL and App Key

After initialization, in Android and iOS, you can make the SDK send its requests to another server, or report to another app:

```java
Countly.instance.changeServerUrl("https://your.new.server.ly");
Countly.instance.changeAppKey("NEW_APP_KEY");
```

After a server URL change, the requests already in the queue also go to the new server, and the app key stays the same, so the new server must know the app key. An empty URL is ignored, and in Android also a URL that is not an absolute http or https URL.

Before an app key change, the SDK queues the recorded events with the old app key. The running session ends for the old app and begins again for the new one (in iOS, only with automatic session tracking). The requests already in the queue keep the app key they were created with: `replaceAllAppKeysInQueueWithCurrentAppKey` moves them to the new app, and `removeDifferentAppKeysFromQueue` drops them, as shown above. An empty app key is ignored.

Both changes are kept in memory only: the next initialization uses the server URL and app key in the config.

### Backoff Mechanism

The SDK includes a backoff mechanism that temporarily pauses sending requests when the server is slow or unresponsive. This helps reduce server load and avoid unnecessary retries. It’s enabled by default but can be disabled if needed.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.disableBackoffMechanism();
```

For a detailed explanation of how the backoff mechanism works and when it triggers, see the [full documentation here](https://support.countly.com/hc/en-us/articles/9290669873305#h_05JJ9EJ330VBFVZRZEWZYSZT30).

### Drop Old Requests

> [!NOTE]
> **Platform Info**
> This feature is not supported in the Web platform.

If you are concerned about your app being used sparsely over a long time frame, old requests inside the request queue might not be important. If, for any reason, you don't want to get data older than a certain timeframe, you can configure the SDK to drop old requests:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setRequestDropAgeHours(10); // a positive integer indicating hours
```

By using the `setRequestDropAgeHours` method while configuring the SDK initialization options, you can set a timeframe (in hours) after which the requests would be removed from the request queue. For example, by setting this option to 10, the SDK would ensure that no request older than 10 hours would be sent to the server.

### Setting an event queue threshold

In Android and iOS, events get grouped together and are sent either every minute or after the unsent event count reaches a threshold. By default it is 100. If you would like to change this, call:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setEventQueueSizeToSend(6);
```

On the web, the SDK sends the recorded events with its heartbeat, every half second, and this value sets how many events one request can carry (default 100).

### Checking if the SDK has been initialized

In case you would like to check if init has been called, you may use the following function:

```java
Countly.isInitialized();
```

### Server Configuration

Server Configuration is enabled by default. Changes that you make on **Utilities > SDK Manager > SDK Behavior Settings****Manage > General > SDKs > Behavior settings** on your server affect the SDK directly.

In all cases, the configuration may not be applied during the app’s first run. If this is a security sensitive case for the situations, you can provide the server config to the SDK during initialization.

```java
config.setSDKBehaviorSettings("json server config")
```

If you want to disable automatic config updates from the server, you can prevent the SDK from making server configuration fetch requests. This is useful if you're trying to reduce network traffic or control request counts.

```java
config.disableSDKBehaviorSettingsUpdates();
```

Content triggers and request compression also depend on the SDK behavior settings answer, so they do not work while the updates are disabled. In Android and iOS, when a setting is removed in SDK Manager, the SDK goes back to the value that you set with its `CountlyConfig` call, or to its default.

#### Log Gathering

The Countly Server can ask the SDK to send its own log lines, for example while you investigate an issue on a device. When it asks, the SDK uploads its log lines, even when logging is disabled in the config. This works in Android, iOS and Web.

> [!NOTE]
> Gathered lines can contain whole requests and server replies, including the device ID and recorded data. Until the SDK knows whether the server asks for them, it holds its log lines in memory. Consider this in your privacy disclosures. The iOS privacy manifest of the SDK declares the diagnostic data that log gathering collects.

#### Connection Test

The Countly Server can also ask the SDK to run a connection test. The SDK then checks that it can reach every endpoint it uses and reports the results to the server.

Both features are started only by the SDK behavior settings, so neither runs when you disable the server configuration updates.

### Health Check

Once per initialization, the SDK sends a health check request to the Countly Server. It reports the error and warning counts of the SDK, its log codes, the status code and error of the last failed request, the backoff counts, and which SDK features the app uses. To disable the health check in Android and iOS:

```java
config.disableHealthCheck();
```

### Ignoring App Crawlers

In Android, the SDK sends no data from app crawlers, which are not real users. It detects them by their device names, and the built-in list has the "Calypso AppCrawler" name. To add more device names to the list:

```java
config.setAppCrawlerNames(["App Crawler"]);
```

### Custom Metrics

When a session begins, the SDK sends device metrics. In Android and iOS, you can override the sent metrics, for example the application version for a specific variant, or add your own custom metrics. If you add custom metrics, you need your own server-side plugin that reads them. Without such a plugin, the server ignores them.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setMetricOverride({"SomeKey": "123", "_app_version": "custom_version-123"});
```

An overridden `_app_version` applies to every request in Android, and only to the session metrics in iOS. For the metric keys that Countly uses, see [here](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HABT18WWYQ2QYPZY3GHZBA9B).

### Experimental Config

> [!NOTE]
> **Platform Info**
> This feature is not supported in the Web platform.

The ConfigExperimental interface provides experimental configuration options for enabling advanced features like view name recording and visibility tracking. These features are currently in a testing phase and might change in future versions.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.experimental.enablePreviousNameRecording().enableVisibilityTracking();
```

This class allows enabling two experimental features:

- Previous Name Recording
- Visibility Tracking

When you enable previous name recording, it will add previous view name to the view segmentations (cly_pvn) and previous event name to the event segmentations (cly_pen).

```java
config.experimental.enablePreviousNameRecording()
```

When you enable visibility tracking, it will add a parameter (cly_v) to each recorded event's segmentation about the visibility of the app at the time of its recording.

```java
config.experimental.enableVisibilityTracking()
```

### A/B Experiment Testing

#### Variant Level Control

> [!NOTE]
> **Platform Info**
> This feature is not supported in the Web platform.

##### Downloading

You can fetch a map of all A/B testing parameters (keys) and variants associated with it:

```java
Countly.instance.remoteConfig.testingDownloadVariantInformation((rResult, error){
  // do sth
})
```

You can provide a callback (which is optional) to be called when the fetching process ends. Depending on the situation, this would return a RequestResult enum (`success`, `networkIssue`, or `error`) as the first parameter and a String error as the second parameter if there was an error ("null" otherwise).

##### Accessing

When test variants are fetched, they are saved to the memory. If the memory is erased, you must fetch the variants again. So a common flow is to use the fetched values right after fetching them. To access all fetched values, you can use:

```java
await Countly.instance.remoteConfig.testingGetAllVariants()
```

This would return a Future\<Map\<String, List\<String>>> where a test's parameter is associated with all variants under that parameter. The parameter would be the key, and its value would be a String List of variants. For example:

```java
{
  "key_1" : ["variant_1", "variant_2"],
  "key_2" : ["variant_3"]
}
```

Or instead you can get the variants of a specific key:

```java
await Countly.instance.remoteConfig.testingGetVariantsForKey(String valueKey)
```

This would only return a Future\<List\<String>> of variants for that specific key. If no variants were present for a key, it would return an empty list. A typical result would look like this:

```java
["variant_1", "variant_2"]
```

##### Enrolling / Exiting

After fetching A/B testing parameters and variants from your server, you next would like to enroll the user to a specific variant. To do this, you can use the following method:

```java
Countly.instance.remoteConfig.testingEnrollIntoVariant(String keyName, String variantName, void Function(RequestResult, String?)? callback)
```

Here the 'valueKey' would be the parameter of your A/B test, and 'variantName' is the variant you have fetched and selected to enroll for. The callback function is optional and works the same way as explained above in the Fetching Test Variants section.

#### Experiment Level Control

> [!NOTE]
> **Platform Info**
> This feature is not supported in the Web platform.

##### Downloading

You can fetch information about the A/B tests in your server including test name, description and the current variant:

```java
Countly.instance.remoteConfig.testingDownloadExperimentInformation((rResult, error){
  // do sth
})
```

You can provide a callback (which is optional) to be called when the fetching process ends. Depending on the situation, this would return a RequestResult enum (`success`, `networkIssue`, or `error`) as the first parameter and a String error as the second parameter if there was an error ("null" otherwise).

##### Accessing

After fetching the experiment information the SDK saves it in the RAM, so if the memory is erased, you must fetch the information again. You can access this information through this call:

```java
await Countly.instance.remoteConfig.testingGetAllExperimentInfo()
```

This would return a Future\<Map\<String, ExperimentInformation>> where the keys are experiment IDs as String and the values are the ExperimentInformation Class which contains information about the experiment with that ID. This Class' structure is like this:

```java
class ExperimentInformation {
  // same ID as used in the map
  String experimentID;
  // the name of the experiment
  String experimentName;
  // the description of the experiment
  String experimentDescription;
  // the name of the currently assigned variant for this user (e.g., 'Control Group', 'Variant A')
  String currentVariant;
  // variant information for this experiment
  Map<String, Map<String, Object?>> variants;
}
```

So an example data structure you might get at the end would look something similar to this:

```java
{
  some_exp_ID: {
    experimentID: some_ID,
    experimentName: some_name,
    experimentDescription: some description,
    currentVariant: variant_name,
    variants: {
      Control Group: {
        key_1: val,
        key_2: val,
      },
      Variant A: {
        key_1: val,
        key_2: val,
      }
    }
  }
}
```

##### Enrolling / Exiting

To enroll a user into the A/B experiment using experiment ID, you use the following method:

```java
Countly.instance.remoteConfig.testingEnrollIntoABExperiment(String expID);
```

If you want to remove users from A/B experiment using experiment ID, you can use the following function:

```java
Countly.instance.remoteConfig.testingExitABExperiment(String expID);
```

### Extended Device ID Management

> [!WARNING]
> **Performance risk.** Changing device id with server merging results in huge load on server as it is rewriting all the user history. This should be done only once per user.

You may configure/change the device ID anytime using:

```java
Countly.changeDeviceId(DEVICE_ID, ON_SERVER);
```

You may either allow the device to be counted as a new device or merge existing data on the server. If the`onServer` bool is set to `true`, the old device ID on the server will be replaced with the new one, and data associated with the old device ID will be merged automatically. Otherwise, if `onServer` bool is set to `false`, the device will be counted as a new device on the server.

#### Temporary Device ID

You may use a temporary device ID mode for keeping all requests on hold until the real device ID is set later.

You can enable temporary device ID when initializing the SDK:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setDeviceId(Countly.deviceIDType["TemporaryDeviceID"]);

// Initialize with that configuration
Countly.initWithConfig(config);
```

To enable a temporary device ID after init, you would call:

```java
Countly.changeDeviceId(Countly.deviceIDType["TemporaryDeviceID"], ON_SERVER);
```

**Note:** When passing `TemporaryDeviceID` for `deviceID` parameter, argument for `onServer`parameter does not matter.

As long as the device ID value is `TemporaryDeviceID`, the SDK will be in temporary device ID mode and all requests will be on hold, but they will be persistently stored.

When in temporary device ID mode, method calls for presenting feedback widgets and updating remote config will be ignored.

Later, when the real device ID is set using `Countly.changeDeviceId(DEVICE_ID, ON_SERVER);` method, all requests which have been kept on hold until that point will start with the real device ID

### Flavors

#### Flutter No Push

Flutter SDK also comes with a flavor without push notification dependencies and uses same methods as the main SDK. The no-push variant of the SDK can be reached from pub dev [here](https://pub.dev/packages/countly_flutter_np).

#### Flutter Lite

Flutter SDK uses Android and iOS SDKs underneath, however it has a lite version which uses Dart SDK instead and comes with minimal overhead and stability. You can reach Flutter Lite and its documentation from [here](https://pub.dev/packages/countly_flutter_lite).

##### Migrating from the Flutter SDK to Flutter Lite

If you are migrating from the Flutter bridge SDK (`countly_flutter`), here are the key differences:

- **Package name**: Changed from `countly_flutter` to `countly_sdk_flutter_lite`.
- **Import**: Changed from `import 'package:countly_flutter/countly_flutter.dart'` to `import 'package:countly_sdk_flutter_lite/countly_sdk_flutter_lite.dart'`.
- **Initialization**: Uses `Countly.init(config)` instead of `Countly.initWithConfig(config)`.
- **Instance access**: Uses `Countly.defaultInstance` instead of `Countly.instance`.
- **Config**: Uses named parameters instead of chained method calls.
- **Consent**: All-or-nothing consent instead of feature-specific consent.
- **Events**: Uses named parameters (`key:`, `count:`, etc.) instead of positional parameters.
- **Views**: Only `startAutoStoppedView` is available. Manual view management (startView, stopViewWithName, etc.) is not available.
- **Device ID**: Uses `id.changeWithMerge()` and `id.changeWithoutMerge()` instead of `deviceId.setID()`.
- **User profiles**: Uses `users.setProperties()` instead of `userProfile.setUserProperties()`.
- **HTTP**: Always uses POST requests (no GET option).
- **Multi-instance**: Supports running multiple SDK instances simultaneously.

The SDK will attempt to migrate data from the Flutter SDK automatically. If you want to skip this migration, set `disableOldDataMigration: true` in the config.
