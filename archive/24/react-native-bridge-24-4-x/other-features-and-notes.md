---
title: "React Native (Bridge) (24.4.X) > Other Features and Notes"
id: 18117888262044
url: https://support.countly.com/hc/en-us/articles/18117888262044-React-Native-Bridge-24-4-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:36Z
page: ../react-native-bridge-24-4-x.md
---

## Other Features and Notes

### SDK Config Parameters Explained

You may provide your own custom device ID when initializing the SDK using the method below.

```javascript
// create Countly config object
const countlyConfig = new CountlyConfig("https://try.count.ly", "YOUR_APP_KEY");
// ...
countlyConfig.setDeviceId(DEVICE_ID); // Set device ID
await Countly.initWithConfig(countlyConfig); // Initialize the countly SDK with config.
```

### Example Integrations

You can take a look at our example application in [this Github repo](https://github.com/Countly/countly-sdk-rnb-example.git). It shows how the majority of the SDK functionality can be used. After you have cloned the repo, run the following commands from the root folder:

```bash
npm install                         # Install dependencies
cd ios                              # Move to ios directory
pod install                         # Download and install pods

cd ../                              # Move to parent directory
react-native run-android # OR       # Run the android project
react-native run-ios                # Run the iOS project
```

### SDK Internal Limits

Countly SDKs have internal limits to prevent users from unintentionally sending large amounts of data to the server. If these limits are exceeded, the data will be truncated to keep it within the limit. You can check the exact parameters these limits affect from [here](https://support.count.ly/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#sdk_internal_limits).

The SDK Internal Limit functions can be accessed via an interface called `sdkInternalLimits`, which is available through the `CountlyConfig` object, as demonstrated in the examples.

> [!WARNING]
> The SDK Internal Limit functions are introduced in SDK version 24.4.1.

#### Key Length

Limits the maximum size of all user set keys (default: 128 chars):

```
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxKeyLength(int MAX_KEY_LENGTH);
await Countly.initWithConfig(config);
```

#### Value Size

Limits the size of all user-set string segmentation (or their equivalent) values (default: 256 chars):

```
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxValueSize(int MAX_VALUE_SIZE);
await Countly.initWithConfig(config);
```

#### Segmentation Values

Limits the amount of user-set segmentation key-value pairs (default: 100 entries):

```
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxSegmentationValues(int MAX_SEGMENTATION_COUNT);
await Countly.initWithConfig(config);
```

#### Breadcrumb Count

Limits the amount of user-set breadcrumbs that can be recorded (default: 100 entries; exceeding this deletes the oldest one):

```
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxBreadcrumbCount(int MAX_BREADCRUMB_COUNT);
await Countly.initWithConfig(config);
```

#### Stack Trace Lines Per Thread

Limits the stack trace lines that would be recorded per thread (default: 30 lines):

```
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxStackTraceLinesPerThread(int MAX_STACK_THREAD);
await Countly.initWithConfig(config);
```

#### Stack Trace Line Length

Limits the characters that are allowed per stack trace line (default: 200 chars):

```
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxStackTraceLineLength(int MAX_STACK_LENGTH);
await Countly.initWithConfig(config);
```

### SDK Storage and Requests

For iOS: SDK data is stored in Application Support Directory in a file named "Countly.dat" For Android: SDK data is stored in SharedPreferences. A SharedPreferences object points to a file containing key-value pairs and provides simple methods to read and write them.

#### Setting Event Queue Threshold

Events get grouped together and are sent either every minute or after the unsent event count reaches a threshold. By default it is 10. If you would like to change this, call:

```
Countly.setEventSendThreshold(6);
```

#### Forcing HTTP POST

If the data sent to the server is short enough, the SDK will use HTTP GET requests. In the event you would like an override so that HTTP POST may be used in all cases, call the `setHttpPostForced` function after you have called `initWithConfig`. You may use the same function later in the app’s life cycle to disable the override. This function has to be called every time the app starts, using the method below.

```javascript
// enabling the override
Countly.setHttpPostForced(true);
  
// disabling the override
Countly.setHttpPostForced(false);
```

#### Interacting with the Internal Request Queue

When recording events or activities, the requests don't always get sent immediately. Events get grouped together. All the requests contain the same app key which is provided in the `initWithConfig` function.

There are two ways to interact with the app key in the request queue at the moment.

1. You can replace all requests with a different app key with the current app key:

```
//Replaces all requests with a different app key with the current app key.
Countly.replaceAllAppKeysInQueueWithCurrentAppKey();
```

In the request queue, if there are any requests whose app key is different than the current app key, these requests app key will be replaced with the current app key. 2. You can remove all requests with a different app key in the request queue:

```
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
const config = CountlyConfig(SERVER_URL, APP_KEY);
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

const config = CountlyConfig(SERVER_URL, APP_KEY);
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

> [!NOTE]
> **Minimum Countly SDK Version**
>
> This feature is only supported by the minimum SDK version 20.11.7.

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
