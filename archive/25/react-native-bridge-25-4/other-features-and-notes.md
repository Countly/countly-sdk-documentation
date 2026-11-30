---
title: "React Native (Bridge) (25.4) > Other Features and Notes"
id: 27234449361436
url: https://support.countly.com/hc/en-us/articles/27234449361436-React-Native-Bridge-25-4
section: "SDK Archive"
edited_at: 2026-11-03T19:15:26Z
page: ../react-native-bridge-25-4.md
---

## Other Features and Notes

### TypeScript Support

The SDK ships with TypeScript type declarations (`Countly.d.ts`). If you are using TypeScript in your project, you will get full type checking and autocompletion support for all SDK methods, interfaces, and configuration options out of the box.

### New Architecture (Turbo Modules)

The SDK supports React Native's New Architecture (Turbo Modules). New Architecture support for Android starts from React Native 0.60.0. No additional configuration is needed to use the SDK with the New Architecture. It will automatically use the Turbo Module bridge when available.

### Experimental Features

The SDK provides an experimental configuration interface for features that are in development or testing. These features may change in future releases.

#### Previous Name Recording

Enables the reporting of previous view/event names. When enabled, the SDK will include the name of the previous view or event along with the current one:

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
countlyConfig.experimental.enablePreviousNameRecording();
await Countly.initWithConfig(countlyConfig);
```

#### Visibility Tracking

Enables the tracking of app visibility with events. When enabled, the SDK will record events when the app transitions between foreground and background states:

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
countlyConfig.experimental.enableVisibilityTracking();
await Countly.initWithConfig(countlyConfig);
```

### SDK Config Parameters Explained

You may provide your own custom device ID when initializing the SDK using the method below.

```javascript
// create Countly config object
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
// ...
countlyConfig.setDeviceID(DEVICE_ID); // Set device ID
await Countly.initWithConfig(countlyConfig); // Initialize the countly SDK with config.
```

### Example Integrations

You can take a look at our example application in [this GitHub repo](https://github.com/Countly/countly-sdk-react-native-bridge/tree/staging/example). It shows how the majority of the SDK functionality can be used. After you have cloned the repo you can use the python script there to build the example.

### SDK Internal Limits

Countly SDKs have internal limits to prevent users from unintentionally sending large amounts of data to the server. If these limits are exceeded, the data will be truncated to keep it within the limit. You can check the exact parameters these limits affect from [here](https://support.count.ly/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#sdk_internal_limits).

The SDK Internal Limit functions can be accessed via an interface called `sdkInternalLimits`, which is available through the `CountlyConfig` object, as demonstrated in the examples.

#### Key Length

Limits the maximum size of all user set keys (default: 128 chars):

```javascript
const config = new CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxKeyLength(128);
await Countly.initWithConfig(config);
```

#### Value Size

Limits the size of all user-set string segmentation (or their equivalent) values (default: 256 chars):

```javascript
const config = new CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxValueSize(256);
await Countly.initWithConfig(config);
```

#### Segmentation Values

Limits the amount of user-set segmentation key-value pairs (default: 100 entries):

```javascript
const config = new CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxSegmentationValues(100);
await Countly.initWithConfig(config);
```

#### Breadcrumb Count

Limits the amount of user-set breadcrumbs that can be recorded (default: 100 entries; exceeding this deletes the oldest one):

```javascript
const config = new CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxBreadcrumbCount(100);
await Countly.initWithConfig(config);
```

#### Stack Trace Lines Per Thread

Limits the stack trace lines that would be recorded per thread (default: 30 lines):

```javascript
const config = new CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxStackTraceLinesPerThread(30);
await Countly.initWithConfig(config);
```

#### Stack Trace Line Length

Limits the characters that are allowed per stack trace line (default: 200 chars):

```javascript
const config = new CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxStackTraceLineLength(200);
await Countly.initWithConfig(config);
```

### SDK Storage and Requests

For iOS: SDK data is stored in Application Support Directory in a file named "Countly.dat" For Android: SDK data is stored in SharedPreferences. A SharedPreferences object points to a file containing key-value pairs and provides simple methods to read and write them.

#### Setting Event Queue Threshold

Events get grouped together and are sent either every minute or after the unsent event count reaches a threshold. By default it is 10. If you would like to change this, call:

```javascript
Countly.setEventSendThreshold(6);
```

#### Forcing HTTP POST

If the data sent to the server is short enough, the SDK will use HTTP GET requests. In the event you would like an override so that HTTP POST may be used in all cases, call the `setHttpPostForced` function **before** you have called `initWithConfig`:

```javascript
// enabling the POST
Countly.setHttpPostForced(true);
  
// disabling the POST
Countly.setHttpPostForced(false);
```

#### Interacting with the Internal Request Queue

When recording events or activities, the requests don't always get sent immediately. Events get grouped together. All the requests contain the same app key which is provided in the `initWithConfig` function.

There are two ways to interact with the app key in the request queue at the moment.

1. You can replace all requests with a different app key with the current app key:

```javascript
//Replaces all requests with a different app key with the current app key.
Countly.replaceAllAppKeysInQueueWithCurrentAppKey();
```

In the request queue, if there are any requests whose app key is different than the current app key, these requests app key will be replaced with the current app key. 2. You can remove all requests with a different app key in the request queue:

```javascript
//Removes all requests with a different app key in request queue.
Countly.removeDifferentAppKeysFromQueue();
```

In the request queue, if there are any requests whose app key is different than the current app key, these requests will be removed from the request queue.

### Checking If the SDK Has Been Initialized

In the event you would like to check if initWithConfig has been called, use the function below.

```javascript
Countly.isInitialized().then(result => console.log(result)); // true or false
```

### Attribution

This feature is available for the Enterprise Edition.

There are 2 forms of attribution: direct Attribution and indirect Attribution.

#### Direct Attribution

You can pass "Campaign type" and "Campaign data". The "type" determines for what purpose the attribution data is provided. Depending on the type, the expected data will differ, but usually that will be a string representation of a JSON object.

You can use `recordDirectAttribution` to set attribution values during initialization.

```javascript
const campaignData = 'JSON_STRING';
const config = new CountlyConfig(SERVER_URL, APP_KEY);
config.recordDirectAttribution('CAMPAIGN_TYPE', campaignData);
```

You can also use `recordDirectAttribution` function to manually report attribution later:

```javascript
const campaignData = 'JSON_STRING';
Countly.recordDirectAttribution('CAMPAIGN_TYPE', campaignData);
```

Currently this feature is limited and accepts data only in a specific format and for a single type. That type is "countly". It will be used to record install attribution. The data also needs to be formatted in a specific way. Either with the campaign id or with the campaign id and campaign user id.

```javascript
const campaignData = '{cid:"[PROVIDED_CAMPAIGN_ID]", cuid:"[PROVIDED_CAMPAIGN_USER_ID]"}';
Countly.recordDirectAttribution('countly', campaignData);
```

#### Indirect Attribution

This feature would be used to report things like advertising ID's. For each platform those would be different values. For the most popular keys we have a class with predefined values to use, it is called "AttributionKey".

You can use `recordDirectAttribution` to set attribution values during initialization.

```javascript
const attributionValues = {};
if(Platform.OS.match('ios')){
  attributionValues[AttributionKey.IDFA] = 'IDFA';
} else {
  attributionValues[AttributionKey.AdvertisingID] = 'AdvertisingID';
}

const config = new CountlyConfig(SERVER_URL, APP_KEY);
config.recordIndirectAttribution(attributionValues);
```

You can also use `recordIndirectAttribution` function to manually report attribution later

```javascript
const attributionValues = {};
if(Platform.OS.match('ios')){
  attributionValues[AttributionKey.IDFA] = 'IDFA';
} else {
  attributionValues[AttributionKey.AdvertisingID] = 'AdvertisingID';
}

Countly.recordIndirectAttribution(attributionValues);
```

In case you would be accessing IDFA for ios, for iOS 14+ due to the changes made by Apple, regarding Application Tracking, you need to ask the user for permission to track the Application.

### Custom Metrics

For overriding default metrics or adding extra ones that are sent with begin_session requests, you can use pass 'customMetric' Object to the function `Countly.setCustomMetrics(customMetric)`, 'customMetric' should be an Object with keys and values that are both Strings only. Note that the custom metrics should be set before initialization.

```javascript
var customMetric = {"key": "value"};
Countly.setCustomMetrics(customMetric);
```

For more information on the specific metric keys used by Countly, check [here](https://support.count.ly/hc/en-us/articles/9290669873305#h_01HABT18WWYQ2QYPZY3GHZBA9B).

Example to override 'Carrier' and 'App Version'

```javascript
var customMetric = {"_carrier": "custom carrier", "_app_version": "2.1"};
Countly.setCustomMetrics(customMetric);
```

### Extended Device ID Management

> [!WARNING]
> **Performance risk.** Changing device id with server merging results in huge load on server as it is rewriting all the user history. This should be done only once per user.

You may configure or change the device ID anytime using the method below.

```javascript
Countly.changeDeviceId(DEVICE_ID, ON_SERVER);
```

You may either allow the device to be counted as a new device or merge it with the existing data on the server. If `onServer` is set to `true`, the old device ID on the server will be replaced with the new one, and data associated with the old device ID will be merged automatically. Otherwise, if `onServer` is set to `false`, the device will be counted as a new device on the server.

### Extended Feedback Widget Options

When the widgets are created, you need to use 2 calls in your SDK to show them: one to get all available widgets for a user and another to display a chosen widget.

To get your available widget list, use the call below.

```javascript
Countly.feedback.getAvailableFeedbackWidgets(function(retrivedWidgets, error){
 if (error != null) {
  console.log("Error : " + error);
 }
 else {
  console.log(retrivedWidgets.length)
 }
});
```

From the callback, get the list of all available widgets that apply to the current device ID.

The objects in the returned list look like this:

```json
{
  "id"   : "WIDGET_ID",
  "type" : "WIDGET_TYPE",
  "name" : "WIDGET_NAME",
  "tag"  : "WIDGET_TAG"
}
```

To determine what kind of widget that is, check the "type" value. The potential values are `survey`, `nps` and `rating`.

Then use the widget type and description (which is the same as provided in the Dashboard) to decide which widget to show.

After you have decided which widget you want to display, call the function below.

```javascript
Countly.feedback.presentFeedbackWidget(RETRIEVED_WIDGET_OBJECT, "CLOSE_BUTTON_TEXT", function() {
  console.log("Widgetshown");
},
function() {
  console.log("Widgetclosed");
})
```

### Server Configuration

Server Configuration is enabled by default. Changes made on SDK Manager SDK Configuration on your server will affect SDK behavior directly.

In all cases, the configuration may not be applied during the app’s first run. If this is a security sensitive case for the situations, you can provide the server config to the SDK during initialization.

```javascript
config.setSDKBehaviorSettings(configObject: object);
```

If you want to disable automatic config updates from the server, you can prevent the SDK from making server configuration fetch requests. This is useful if you're trying to reduce network traffic or control request counts.

```javascript
countlyConfig.disableSDKBehaviorSettingsUpdates();
```

### Backoff Mechanism

SDK would detect if a server is underload and hold off sending requests for a short time if there is no urgency to do so. If you want to disable this behavior you can use this config option:

```javascript
countlyConfig.disableBackoffMechanism();
```

### Request Timeout Duration

Each request SDK makes has a 30 seconds default timeout duration. If you find it too restricting or during testing you can change this value by:

```javascript
countlyConfig.setRequestTimeoutDuration(seconds: number);
```

### Recording Metrics

You can send device metrics with a separate call if needed. If you do not provide any override SDK will collect this data internally:

```javascript
Countly.recordMetrics(metricsOverride?: Record<string, string>): void;
```

You can check possible values you can override from [here](https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts#h_01HABT18WWYQ2QYPZY3GHZBA9B).
