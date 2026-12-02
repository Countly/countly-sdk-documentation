---
title: "Flutter (26.1) > Other Features and Notes"
id: 32257913509404
url: https://support.countly.com/hc/en-us/articles/32257913509404-Flutter-26-1
section: "SDK Archive"
edited_at: 2026-12-01T16:18:37Z
page: ../flutter-26-1.md
---

## Other Features and Notes

### SDK Config Parameters Explained

Here is the list of functionalities "CountlyConfig" provides:

- [**Device Id**](../flutter-26-1.md#device-id-management) **-** A device ID is a unique identifier for your users. You may specify the device ID yourself or allow the SDK to generate it.
- [**Enable Logging**](../flutter-26-1.md#sdk-logging) **-** To enable countly internal debugging logs.
- [**Enable Crash Reporting**](../flutter-26-1.md#automatic-crash-handling) **-** To enable uncaught crash reporting.
- [**Salt**](../flutter-26-1.md#parameter-tampering-protection) **-** Set the optional salt to be used for calculating the checksum of requested data which will be sent with each request.
- [**Event queue threshold**](../flutter-26-1.md#setting-an-event-queue-threshold) **-** Set the threshold for event grouping. Event count that is bellow the threshold will be sent on update ticks.
- **setUpdateSessionTimerDelay(int delay)** - Sets the interval for the automatic session update calls.
- [**Custom Crash Segment**](../flutter-26-1.md#automatic-crash-report-segmentation) **-**Set custom crash segmentation which will be added to all recorded crashes.
- [**User consent**](../flutter-26-1.md#user-consent) - Set if consent should be required and give consents.
- [**Forcing HTTP POST**](../flutter-26-1.md#forcing-http-post) **-** When set to **true**, all requests made to the Countly server will be done using HTTP POST. Otherwise, the SDK sends all requests using the HTTP GET method. In some cases, if the data to be sent exceeds the 1800-character limit, the SDK uses the POST method. The default value is **false**.
- [**Star Rating Text**](../flutter-26-1.md#star-rating-dialog) **-** Set shown title, message and dismiss buttim text for the star rating dialogs. **(no Web platform support)**
- [**Application Performance Monitoring**](../flutter-26-1.md#application-performance-monitoring) **-** Enable APM features, which includes the recording of app start time. **(no Web platform support)**
- [**Set User Location**](../flutter-26-1.md#set-user-location) **-** Set user location manually instead of using Countly server to use GeoIP database to deduce a user's location.
- [**Max Queue Size Limit**](../flutter-26-1.md#setting-maximum-request-queue-size) **-** Set maximum size for the request queue.
- [**Manual Sessions**](../flutter-26-1.md#manual-sessions) **-** To enable manual session handling **(no Web platform support)**
- [**Automatic Remote Config**](../flutter-26-1.md#automatic-remote-config-triggers) **-** If enabled, will automatically download newest remote config values.
- [**Direct Attribution**](../flutter-26-1.md#direct-attribution) **-** Report direct user attribution **(no Web platform support)**
- [**Indirect Attribution**](../flutter-26-1.md#indirect-attribution) **-** Report indirect user attribution **(no Web platform support)**
- **disableStoringDefaultPushConsent()** - Disable storing the default push consent on initialization on Android.
- **disableViewRestartForManualRecording()** - To disable auto close/restart behavior of manual views on app background/foreground actions.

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
> This feature is not supported in the Web platform.

Countly Attribution Analytics allows you to measure your marketing campaign performance by attributing installs from specific campaigns. This feature is available for the Enterprise Edition.

There are 2 forms of attribution: direct Attribution and indirect Attribution.

#### Direct Attribution

> [!NOTE]
> **Platform Info**
> Direct attribution is only available for the Android platform.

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

Currently this feature is limited and accepts data only in a specific format and for a single type. That type is "countly". It will be used to record install attribution. The data also needs to be formatted in a specific way. Either with the campaign id or with the campaign id and campaign user id.

```java
String campaignData = '{cid:"[PROVIDED_CAMPAIGN_ID]", cuid:"[PROVIDED_CAMPAIGN_USER_ID]"}';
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

If the data sent to the server is short enough, the SDK will use HTTP GET requests. In case you want an override so that HTTP POST is used in all cases, call the `setHttpPostForced` function after you called `init`. You can use the same function later in the app's life cycle to disable the override. This function has to be called every time the app starts.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setHttpPostForced(true); // default is false
```

### Setting Custom Network Request Headers

If you need to include custom network request headers in the requests sent by the SDK, you can easily add them using the following method.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setCustomNetworkRequestHeaders({'customHeaderKey': 'customHeaderValue'});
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

Events get grouped together and are sent either every minute or after the unsent event count reaches a threshold. By default it is 10. If you would like to change this, call:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setEventQueueSizeToSend(6);
```

### Checking if the SDK has been initialized

In case you would like to check if init has been called, you may use the following function:

```java
Countly.isInitialized();
```

### Server Configuration

Server Configuration is enabled by default. Changes made on SDK Manager SDK Configuration on your server will affect SDK behavior directly.

p In all cases, the configuration may not be applied during the app’s first run. If this is a security sensitive case for the situations, you can provide the server config to the SDK during initialization.

```java
config.setSDKBehaviorSettings("json server config")
```

If you want to disable automatic config updates from the server, you can prevent the SDK from making server configuration fetch requests. This is useful if you're trying to reduce network traffic or control request counts.

```objectivec
config.disableSDKBehaviorSettingsUpdates()
```

### Experimental Config

> [!NOTE]
> **Platform Info**
> This feature is not supported in the Web platform.

The ConfigExperimental interface provides experimental configuration options for enabling advanced features like view name recording and visibility tracking. These features are currently in a testing phase and might change in future versions.

```java
CountlyConfig config = CountlyConfig(COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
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

You can provide a callback (which is optional) to be called when the fetching process ends. Depending on the situation, this would return a RequestResponse Enum (Success, NetworkIssue, or Error) as the first parameter and a String error as the second parameter if there was an error ("null" otherwise).

##### Accessing

When test variants are fetched, they are saved to the memory. If the memory is erased, you must fetch the variants again. So a common flow is to use the fetched values right after fetching them. To access all fetched values, you can use:

```java
Countly.sharedInstance().remoteConfig().testingGetAllVariants()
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
Countly.sharedInstance().remoteConfig().testingGetVariantsForKey(String valueKey)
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

You can provide a callback (which is optional) to be called when the fetching process ends. Depending on the situation, this would return a RequestResponse Enum (Success, NetworkIssue, or Error) as the first parameter and a String error as the second parameter if there was an error ("null" otherwise).

##### Accessing

After fetching the experiment information the SDK saves it in the RAM, so if the memory is erased, you must fetch the information again. You can access this information through this call:

```java
Countly.sharedInstance().remoteConfig().testingGetAllExperimentInfo()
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
