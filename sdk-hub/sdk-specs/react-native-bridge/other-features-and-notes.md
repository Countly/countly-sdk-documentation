---
title: "React Native (Bridge) > Other Features and Notes"
id: 360037813231
url: https://support.countly.com/hc/en-us/articles/360037813231-React-Native-Bridge
section: "SDK Specs"
edited_at: 2026-12-28T10:31:51Z
page: ../react-native-bridge.md
---

## Other Features and Notes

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

Countly SDKs have internal limits to prevent users from unintentionally sending large amounts of data to the server. If these limits are exceeded, the data will be truncated to keep it within the limit. You can check the exact parameters these limits affect from [here](https://support.countly.com/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#sdk_internal_limits).

The SDK Internal Limit functions can be accessed via an interface called `sdkInternalLimits`, which is available through the `CountlyConfig` object, as demonstrated in the examples.

#### Key Length

Limits the maximum size of all user set keys (default: 128 chars):

```javascript
const config = new CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxKeyLength(64);
await Countly.initWithConfig(config);
```

#### Value Size

Limits the size of all user-set string segmentation (or their equivalent) values (default: 256 chars):

```javascript
const config = new CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxValueSize(512);
await Countly.initWithConfig(config);
```

#### Picture Value Size

Limits the size of the user profile picture URL or path, which the value size limit does not cover (default: 4096 chars):

```javascript
const config = new CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxValueSizePicture(8192);
await Countly.initWithConfig(config);
```

#### Segmentation Values

Limits the amount of user-set segmentation key-value pairs (default: 100 entries):

```javascript
const config = new CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxSegmentationValues(50);
await Countly.initWithConfig(config);
```

#### Breadcrumb Count

Limits the amount of user-set breadcrumbs that can be recorded (default: 100 entries; exceeding this deletes the oldest one):

```javascript
const config = new CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxBreadcrumbCount(50);
await Countly.initWithConfig(config);
```

#### Stack Trace Lines Per Thread

Limits the stack trace lines that would be recorded per thread (default: 30 lines):

```javascript
const config = new CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxStackTraceLinesPerThread(20);
await Countly.initWithConfig(config);
```

#### Stack Trace Line Length

Limits the characters that are allowed per stack trace line (default: 200 chars):

```javascript
const config = new CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxStackTraceLineLength(300);
await Countly.initWithConfig(config);
```

### SDK Storage and Requests

For iOS: SDK data is stored in Application Support Directory in a file named "Countly.dat" For Android: SDK data is stored in SharedPreferences. A SharedPreferences object points to a file containing key-value pairs and provides simple methods to read and write them.

#### Setting Event Queue Threshold

Events get grouped together and are sent either with the next session update (every 60 seconds by default) or when the number of recorded events reaches a threshold. By default it is 100. To change it, use this config option:

```javascript
countlyConfig.setEventQueueSizeToSend(6);
```

A value that is not a whole number from 1 to 2147483647 is ignored with a warning. `Countly.setEventSendThreshold(6)`, called before `initWithConfig`, does the same.

#### Request Queue Size

While the server cannot be reached, the SDK stores up to 1000 requests by default. When the queue is full, the oldest requests are dropped. To change the limit:

```javascript
countlyConfig.setMaxRequestQueueSize(5000);
```

#### Dropping Old Requests

To drop stored requests that are older than a number of hours instead of sending them, use the config option below. The default, 0, keeps requests of any age:

```javascript
countlyConfig.setRequestDropAgeHours(10);
```

#### Forcing HTTP POST

From version 26.8.0, the SDK sends every request as an HTTP POST request. `Countly.setHttpPostForced` is deprecated and has no effect.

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

To pack the recorded events into a request and start sending the stored requests now, without waiting for the next timer tick, use the call below. The backoff mechanism and the temporary device ID mode still hold the requests back.

```javascript
Countly.attemptToSendStoredRequests();
```

To delete the stored requests, and the recorded events that are not in a request yet, without sending them, use the call below. Started timed events, running views and pending user property changes are kept, and a request already on its way is not stopped.

```javascript
Countly.flushQueues();
```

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

Currently this feature is limited and accepts data only in a specific format and for a single type. That type is "countly". It will be used to record install attribution. The data also needs to be a JSON object in a specific format. Either with the campaign id or with the campaign id and campaign user id.

```javascript
const campaignData = '{"cid":"[PROVIDED_CAMPAIGN_ID]", "cuid":"[PROVIDED_CAMPAIGN_USER_ID]"}';
Countly.recordDirectAttribution('countly', campaignData);
```

From version 26.8.0, you can also give the campaign data as an object, here and in the config. The SDK sends it as JSON text:

```javascript
Countly.recordDirectAttribution("countly", { cid: "[PROVIDED_CAMPAIGN_ID]", cuid: "[PROVIDED_CAMPAIGN_USER_ID]" });
```

#### Indirect Attribution

This feature would be used to report things like advertising ID's. For each platform those would be different values. Use the key `idfa` for the advertising identifier of iOS (IDFA), and `adid` for the advertising ID of Android. Values are sent as text, and `null` values are skipped.

You can use `recordIndirectAttribution` to set attribution values during initialization.

```javascript
const attributionValues = {};
if(Platform.OS.match('ios')){
  attributionValues['idfa'] = 'IDFA';
} else {
  attributionValues['adid'] = 'ADVERTISING_ID';
}

const config = new CountlyConfig(SERVER_URL, APP_KEY);
config.recordIndirectAttribution(attributionValues);
```

You can also use `recordIndirectAttribution` function to manually report attribution later

```javascript
const attributionValues = {};
if(Platform.OS.match('ios')){
  attributionValues['idfa'] = 'IDFA';
} else {
  attributionValues['adid'] = 'ADVERTISING_ID';
}

Countly.recordIndirectAttribution(attributionValues);
```

In case you would be accessing IDFA for ios, for iOS 14+ due to the changes made by Apple, regarding Application Tracking, you need to ask the user for permission to track the Application.

### Custom Metrics

To override the device metrics that the SDK sends when a session begins, or to add custom ones, use this config option:

```javascript
countlyConfig.setMetricOverride({"_carrier": "custom carrier", "_app_version": "2.1"});
```

Values must be non-empty texts. Other values are skipped with a warning. An overridden `_app_version` applies to every request in Android, and only to the session metrics in iOS. If you add custom metrics, you need your own server-side plugin that reads them. Without such a plugin, the server ignores them.

For overriding default metrics or adding extra ones that are sent with begin_session requests, you can use pass 'customMetric' Object to the function `Countly.setCustomMetrics(customMetric)`, 'customMetric' should be an Object with keys and values that are both Strings only. Note that the custom metrics should be set before initialization.

```javascript
var customMetric = {"key": "value"};
Countly.setCustomMetrics(customMetric);
```

For more information on the specific metric keys used by Countly, check [here](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HABT18WWYQ2QYPZY3GHZBA9B).

Example to override 'Carrier' and 'App Version'

```javascript
var customMetric = {"_carrier": "custom carrier", "_app_version": "2.1"};
Countly.setCustomMetrics(customMetric);
```

### Extended Device ID Management

> [!WARNING]
> **Performance risk.** Changing device id with server merging results in huge load on the server as it rewrites all the user history. This should be done only once per user.

You may configure or change the device ID anytime using the method below when you need explicit merge control.

```javascript
Countly.deviceId.changeID(DEVICE_ID, MERGE);
```

You may either allow the device to be counted as a new device or merge it with the existing data on the server. If `MERGE` is set to `true`, the old device ID on the server will be replaced with the new one, and data associated with the old device ID will be merged automatically. Otherwise, if `MERGE` is set to `false`, the device will be counted as a new device on the server.

If you do not need to choose the merge behavior explicitly, use `Countly.deviceId.setID(...)` instead.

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
  "id": "WIDGET_ID",
  "type": "WIDGET_TYPE",
  "name": "WIDGET_NAME",
  "tags": ["WIDGET_TAG"],
  "widgetVersion": "WIDGET_VERSION"
}
```

To determine what kind of widget that is, check the "type" value. The potential values are `survey`, `nps` and `rating`.

Then use the widget type and description (which is the same as provided in the Dashboard) to decide which widget to show.

Pass the retrieved widget object back unchanged when presenting it so metadata such as `widgetVersion` is preserved.

After you have decided which widget you want to display, call the function below.

```javascript
Countly.feedback.presentFeedbackWidget(RETRIEVED_WIDGET_OBJECT, "CLOSE_BUTTON_TEXT", function() {
  console.log("Widgetshown");
},
function() {
  console.log("Widgetclosed");
})
```

The SDK does not use the second parameter. In Android, widgets without a widget version show a close button with the text "Close".

### Server Configuration

Server Configuration is enabled by default. Changes that you make on **Utilities > SDK Manager > SDK Behavior Settings****Manage > General > SDKs > Behavior settings** on your server affect the SDK directly.

In all cases, the configuration may not be applied during the app’s first run. If this is a security sensitive case for the situations, you can provide the server config to the SDK during initialization.

```javascript
config.setSDKBehaviorSettings(configObject: object);
```

If you want to disable automatic config updates from the server, you can prevent the SDK from making server configuration fetch requests. This is useful if you're trying to reduce network traffic or control request counts.

```javascript
countlyConfig.disableSDKBehaviorSettingsUpdates();
```

The settings in SDK Manager also control automatic session tracking, automatic view tracking, automatic crash reporting and the Journey Trigger Views. When a setting is removed in SDK Manager, the SDK goes back to the value that you set with its `CountlyConfig` call, or to its default. Content triggers and request compression also depend on the SDK behavior settings answer, so they do not work while the updates are disabled.

#### Log Gathering

The Countly Server can ask the SDK to send its own log lines, for example while you investigate an issue on a device. When it asks, the SDK uploads its log lines, even when logging is disabled in the config.

> [!NOTE]
> Gathered lines can contain whole requests and server replies, including the device ID and recorded data. Until the SDK knows whether the server asks for them, it holds its log lines in memory. Consider this in your privacy disclosures. The iOS privacy manifest of the SDK declares the diagnostic data that log gathering collects.

#### Connection Test

The Countly Server can also ask the SDK to run a connection test. The SDK then checks that it can reach every endpoint it uses and reports the results to the server.

Both features are started only by the SDK behavior settings, so neither runs when you disable the server configuration updates.

### Backoff Mechanism

SDK would detect if a server is under load and hold off sending requests for a short time if there is no urgency to do so. If you want to disable this behavior you can use this config option:

```javascript
countlyConfig.disableBackoffMechanism();
```

### Request Timeout Duration

Each request the SDK makes has a 30 seconds default timeout duration. If you find it too restrictive or during testing you can change this value by:

```javascript
countlyConfig.setRequestTimeoutDuration(seconds: number);
```

### Custom Network Request Headers

You can add request headers either during initialization or later at runtime.

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
countlyConfig.addCustomNetworkRequestHeaders({
  Authorization: "Bearer token",
  "X-Client": "rn-app",
});

await Countly.initWithConfig(countlyConfig);

Countly.addCustomNetworkRequestHeaders({
  "X-Trace-ID": "12345",
  "X-Environment": "staging",
});
```

Header values are stringified before they are sent. Entries with `null` or `undefined` values are ignored.

### Android Request Queue Cleaner

On Android, the SDK gradually cleans old request data by default. If you need to disable that behavior during initialization, use:

```javascript
countlyConfig.disableGradualRequestCleaner();
```

### Request Compression

From version 26.8.0, the SDK can send request bodies gzip-compressed, so that devices upload less data. Compression is off by default. To turn it on:

```javascript
countlyConfig.enableRequestCompression();
```

The SDK compresses requests only after the SDK behavior settings answer of your server says that the server accepts compressed requests. Countly 27.0.1 and later do. Older servers keep getting plain requests, so you can turn compression on before you upgrade your server. Because the permission comes with the SDK behavior settings, compression needs the settings updates to be on.

The SDK compresses only request bodies from 1 KB to 1 MB, and only when the compressed body is smaller. Requests that upload a profile picture are never compressed. If the server, or a proxy in front of it, does not accept a compressed request, the SDK sends plain requests until the next SDK behavior settings answer allows compression again.

### Changing the Server URL and App Key

After initialization, you can make the SDK send its requests to another server, or report to another app:

```javascript
Countly.changeServerUrl("https://your.new.server.ly");
Countly.changeAppKey("NEW_APP_KEY");
```

After a server URL change, the requests already in the queue, the immediate requests and the web views opened after the call also use the new server. The app key stays the same, so the new server must know the app key. In Android, an invalid URL, or an "http" URL while certificate pinning is set, is ignored with an error log. After a change, the Android SDK sends the push token and the consent state to the new server and fetches the SDK behavior settings and the remote config values from it. In iOS, the URL is used as given, so pass a valid one, and call `sendPushToken` and `remoteConfig.update` again when the new server needs them.

Before an app key change, the running views stop, the recorded events are packed into a request and the running session ends, all with the old app key. After it, a session begins for the new app if one was running. The requests already in the queue keep the app key they were created with: `replaceAllAppKeysInQueueWithCurrentAppKey` moves them to the new app, and `removeDifferentAppKeysFromQueue` drops them. In Android, the "YOUR_APP_KEY" placeholder and the current key are ignored. In iOS, only an automatic session ends and begins again, running custom traces are cancelled, and `sendPushToken` and `remoteConfig.update` have to be called again when the new app needs them.

Both changes are kept in memory only: the next initialization uses the server URL and app key in the config.

### Health Check

Once per initialization, the SDK sends a health check request to the Countly Server. It reports the error and warning counts of the SDK, its log codes, the status code and error of the last failed request, the backoff counts, and which SDK features the app uses. If consent is required, it needs the `metrics` consent. To disable the health check:

```javascript
countlyConfig.disableHealthCheck();
```

### Orientation Tracking

The SDK records the orientation of the device and its changes by default. To stop this, use:

```javascript
countlyConfig.setTrackOrientationChanges(false);
```

### Recording Metrics

You can send device metrics with a separate call if needed. If you do not provide any override the SDK will collect this data internally:

```javascript
Countly.recordMetrics(metricsOverride?: Record<string, string>): void;
```

You can check possible values you can override from [here](https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts#h_01HABT18WWYQ2QYPZY3GHZBA9B).
