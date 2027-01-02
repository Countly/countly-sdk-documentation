---
title: "Android > Other Features and Notes"
id: 360037754031
url: https://support.countly.com/hc/en-us/articles/360037754031-Android
section: "SDK Specs"
edited_at: 2026-12-28T10:31:45Z
page: ../android.md
---

## Other Features and Notes

### SDK Config Parameters Explained

These are the methods that lets you set values in your Countly config object:

- **setContext(Context context)** - Mandatory. Sets Android context.
- **setServerURL(String serverURL)** - Mandatory. Sets the URL of the Countly server to submit data to.
- **setAppKey(String appKey)** - Mandatory. Sets the app key for the application being tracked.
- **setDeviceId(String deviceID)** - Sets the unique ID for the device the app is running on. Null means that Countly will use the random UUID generation method.
- **setStarRatingSessionLimit(int starRatingLimit)** - Sets the limit after how many sessions the automatic star rating dialog is shown.
- **setStarRatingCallback(StarRatingCallback starRatingCallback)** - Sets the callback function that will be called from the automatic star rating dialog.
- **setStarRatingTextTitle(String starRatingTextTitle)** - Sets the title text for the star rating dialogs.
- **setStarRatingTextMessage(String starRatingTextMessage)** - Sets the message text for the star rating dialogs.
- **setStarRatingTextDismiss(String starRatingTextDismiss)** - Sets the dismiss button text for the star rating dialogs.
- **setLoggingEnabled(boolean enabled)** - Enables or disables internal debugging logs.
- **crashes.enableCrashReporting()** - Enables uncaught crash reporting.
- **setGlobalViewSegmentation(Map\<String, Object> segmentation)** - Sets the global view segmentation to be added all views.
- **setAutomaticViewTrackingExclusions(Class[] exceptions)** - Sets activities to be excluded from automatic view tracking.
- **addCustomNetworkRequestHeaders(Map\<String, String> customHeaderValues)** - Adds custom header key/value pairs to each request.
- **setPushIntentAddMetadata(boolean enable)** - Enables or disables adding metadata to push intents.
- **setRequiresConsent(boolean shouldRequireConsent)** - Set if consent should be required.
- **setConsentEnabled(String[] featureNames)** - Sets which features are enabled in case consent is required.
- **setHttpPostForced(boolean isForced)** - Set the override for forcing to use HTTP POST for all connections to the server.
- **enableTemporaryDeviceIdMode()** - Enable temporary device ID mode.
- **setParameterTamperingProtectionSalt(String salt)** - Set parameter tampering protection salt.
- **setTrackOrientationChanges(boolean shouldTrackOrientation)** - Set track orientation changes.
- **enablePublicKeyPinning()** - Allows public key pinning by providing a list of SSL certificates.
- **enableCertificatePinning()** - Allows certificate pinning by providing a list of SSL certificates.
- **setShouldIgnoreAppCrawlers()** - Specifies if the Countly SDK should ignore app crawlers.
- **setAppCrawlerNames()** - Specifies the names of app crawlers to be ignored.
- **setEventQueueSizeToSend()** - Sets the threshold for event grouping.
- **enableManualSessionControl()** - Enables manual session control.
- **setUpdateSessionTimerDelay(int delay)** - Sets the interval for the automatic session update calls (min value 1 sec, max value 10 min).
- **setIfStarRatingDialogIsCancellable(boolean isCancellable)** - Sets if the star rating dialog is cancellable.
- **setIfStarRatingShownAutomatically(boolean isShownAutomatically)** - Sets if the star rating should be shown automatically.
- **setStarRatingDisableAskingForEachAppVersion(boolean disableAsking)** - Sets if the star rating is shown only once per app lifetime.
- **setApplication(Application application)** - Sets the link to the application class.
- **apm.enableAppStartTimeTracking()** - Enables the recording of the app start time.
- **setDisableLocation()** - Disables location tracking.
- **setLocation(String country_code, String city, String gpsCoordinates, String ipAddress)** - Sets location parameters.
- **setMetricOverride(Map\<String, String> providedMetricOverride)** - Sets the metrics you want to override or additional custom metrics you want to provide. For more information on this, check [here](../android.md#custom-metrics).
- **apm.setAppStartTimestampOverride(long appStartTimestampOverride)** - Overrides the app start timestamp.
- **apm.enableManualAppLoadedTrigger()** - Enables manual trigger of the moment when the app has finished loading.
- **apm.enableForegroundBackgroundTracking()** - Enables automatic control of triggers.
- **setLogListener(ModuleLog.LogCallback logCallback)** - Adds a log callback that duplicates all logs done by the SDK.
- **setMaxRequestQueueSize(int newMaxSize)** - Sets the new maximum size for the request queue.
- **setDirectAttribution(String campaignType, String campaignData)** - Reports direct user attribution.
- **setIndirectAttribution(Map\<String, String> attributionValues)** - Reports indirect user attribution.
- **disableGradualRequestCleaner()** - When enabled, all overflowing requests are removed at once instead of in batches.
- **setUserProperties(Map\<String, Object> userProperties)** - Provides user properties that would be sent as soon as possible.
- **setUseSerialExecutor(boolean useSerial)** - to select immediate requests' executor type.
- **setWebviewDisplayOption(WebViewDisplayOption)** - to control how Content and Feedback Widgets are displayed.

  - **IMMERSIVE** (default): Full-screen display (except cutouts).
  - **SAFE_AREA**: Omits status bar, navigation bar and cutouts when displaying WebView.
- **enableExplicitStorageMode()** - If this mode is enabled then the SDK not write the request and event queues to disk until the explicit write signal is given.
- **setRequestTimeoutDuration(int requestTimeoutDuration)** - Set the request's timeout duration in seconds. Mininum is 1 second, default is 30 seconds.
- **disableStoringDefaultPushConsent()** - Disable storing the default push consent on initialization. By default, if consent is required and push consent is not set, the SDK was storing push consent as false on initialization.
- **disableViewRestartForManualRecording()** - To disable auto close/restart behavior of manual views on app background/foreground actions.
- **disableSDKLoggingInProduction()** - Keeps the SDK's console (logcat) logging disabled in production (non-debuggable) builds, even when logging is enabled. Does not affect a registered log listener.
- **disableWebView()** - Disables all WebView-based UI in the SDK (Content overlay, Feedback Widgets, and the rating popup). WebView UI is enabled by default.
- **content.setAllowedIntentSchemes(List\<String> allowedIntentSchemes)** - Restricts which URI schemes content and Feedback Widget overlay links may open. Empty (the default) allows any scheme except the known-dangerous ones.
- **setCustomSSLSocketFactory(SSLSocketFactory sslSocketFactory)** - Provides a custom `SSLSocketFactory` that the SDK uses for all of its HTTPS requests. Takes precedence over public key and certificate pinning. For more information on this, check [here](../android.md#custom-ssl-socket-factory).
- **enableRecommendedSecuritySettings()** - Applies the recommended security hardening in a single call: disables all WebView-based UI and keeps console logging off in production, non-debuggable builds. For more information on this, check [here](../android.md#recommended-security-settings).
- **content.setContentUrlHandler(ContentUrlHandler contentUrlHandler)** - Provides a handler that is called when a link is opened from the content or Feedback Widget web view, so your app can route it instead of the SDK opening it. For more information on this, check [here](../android.md#handling-links-in-your-app).
- **enableClearStoredDeviceId()** - Clears the device ID stored by a previous run during initialization, so the SDK uses the device ID given in the config or generates a new one. Meant for development and testing. For more information on this, check [here](../android.md#clearing-the-stored-device-id).
- **disableHealthCheck()** - Disables the health check request that the SDK sends once per initialization. For more information on this, check [here](../android.md#health-check).
- **setMetricProvider(MetricProvider metricProvider)** - Provides your own values for individual device metrics. For more information on this, check [here](../android.md#custom-metrics).
- **enableRequestCompression()** - Sends request bodies gzip-compressed to servers that accept them. For more information on this, see Request Compression.
- **content.disableAutoContentTriggers()** - Stops the SDK from asking for the content of a journey or a campaign right after the action that starts it. For more information on this, see Content Triggers.

### Example Integrations

[app](https://github.com/Countly/countly-sdk-android/tree/master/app) module is an example integration that is written in Java. It covers most of the functionalities.

[app-kotlin](https://github.com/Countly/countly-sdk-android/tree/master/app-kotlin) module is an example integration that is written in Kotlin.

[app-native](https://github.com/Countly/countly-sdk-android/tree/master/app-native) module is an example demonstration of native crash reporting in Java.

### Setting Event Queue Threshold

Events get grouped together and are sent either every minute or after the unsent event count reaches a threshold. By default it is 100. If you would like to change this, call:

```java
config.setEventQueueSizeToSend(6);
```

### Setting Maximum Request Queue Size

When you initialize Countly, you can specify a value for the setMaxRequestQueueSize flag. This flag limits the number of requests that can be stored in the request queue when the Countly server is unavailable or experiencing connection problems.

If the server is down, requests sent to it will be queued on the device. If the number of queued requests becomes excessive, it can cause problems with delivering the requests to the server, and can also take up valuable storage space on the device. To prevent this from happening, the setMaxRequestQueueSize flag limits the number of requests that can be stored in the queue.

If the number of requests in the queue reaches the setMaxRequestQueueSize limit, the oldest requests in the queue will be dropped, and the newest requests will take their place. This ensures that the queue doesn't become too large, and that the most recent requests are prioritized for delivery.

If you do not specify a value for the setMaxRequestQueueSize flag, the default setting of 1,000 will be used.

```java
config.setMaxRequestQueueSize(5000);
```

### Checking If the SDK Has Been Initialized

In case you would like to check if init has been called, you may use the following function:

```java
Countly.sharedInstance().isInitialized();
```

### SDK Internal Limits

Countly SDKs have internal limits to prevent users from unintentionally sending large amounts of data to the server. If these limits are exceeded, the data will be truncated to keep it within the limit. You can check the exact parameters these limits affect from [here](https://support.countly.com/hc/en-us/articles/9290669873305#sdk_internal_limits).

#### Key Length

Limits the maximum size of all user set keys (default: 128 chars):

```java
CountlyConfig config = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.sdkInternalLimits.setMaxKeyLength(32);
```

#### Value Size

Limits the size of all user-set string segmentation (or their equivalent) values (default: 256 chars):

```java
CountlyConfig config = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.sdkInternalLimits.setMaxValueSize(128);
```

#### Picture URL Length

Limits the size of the user profile picture URL or path, which the value size limit does not cover because a picture URL is usually longer than other values (default: 4096 chars):

```java
CountlyConfig config = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.sdkInternalLimits.setMaxValueSizePicture(2048);
```

#### Segmentation Values

Limits the amount of user-set segmentation key-value pairs (default: 100 entries):

```java
CountlyConfig config = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.sdkInternalLimits.setMaxSegmentationValues(50);
```

#### Breadcrumb Count

Limits the amount of user-set breadcrumbs that can be recorded (default: 100 entries, exceeding this deletes the oldest one):

```java
CountlyConfig config = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.sdkInternalLimits.setMaxBreadcrumbCount(50);
```

#### Stack Trace Lines Per Thread

Limits the stack trace lines that would be recorded per thread (default: 30 lines):

```java
CountlyConfig config = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.sdkInternalLimits.setMaxStackTraceLinesPerThread(10);
```

#### Stack Trace Line Length

Limits the characters that are allowed per stack trace line (default: 200 chars):

```java
CountlyConfig config = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.sdkInternalLimits.setMaxStackTraceLineLength(100);
```

### Attribution

This feature is available for the [Countly Enterprise](https://countly.com/enterprise), but currently server side support for this is limited.

To report install attribution, you would perform the following request:

```java
Countly.sharedInstance().attribution().recordDirectAttribution("countly", "{'cid':'campaign_id', 'cuid':'campaign_user_id'}");
```

For information on how to get these install attribution values, we recommend looking into ["InstallReferrerClient".](https://developer.android.com/reference/com/android/installreferrer/api/InstallReferrerClient)

If you would want to record the advertising ID of the user, you would execute the following code with the retrieved value:

```java
Map<String, String> attributionValues = new HashMap<>();
attributionValues.put(AttributionIndirectKey.AdvertisingID, "valid_advertising_id_value");
Countly.sharedInstance().attribution().recordIndirectAttribution(attributionValues);
```

### Forcing HTTP POST

If the data sent to the server is short enough, the SDK will use HTTP GET requests. To override that behavior so that HTTP POST requests are used in all cases, you will need to set "setHttpPostForced" flag as true in your init config.

```java
// enable it at your init config
CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
config.setHttpPostForced(true);

// or set it to false
config.setHttpPostForced(false);
```

To check whether HTTP POST is forced:

```java
boolean postForced = Countly.sharedInstance().requestQueue().isHttpPostForced();
```

### Request Compression

From version 26.8.1, the SDK can send request bodies gzip-compressed, so that devices upload less data. Compression is off by default. To turn it on:

```java
config.enableRequestCompression();
```

The SDK compresses requests only after the SDK behavior settings answer of your server says that the server accepts compressed requests. Countly 27.0.1 and later do. Older servers keep getting plain requests, so you can turn compression on before you upgrade your server. Because the permission comes with the SDK behavior settings, compression needs the settings updates to be on.

The SDK compresses only the bodies of HTTP POST requests from 1 KB to 1 MB, and only when the compressed body is smaller. It sends requests of 2,048 characters or more and crash reports with HTTP POST, or every request when you force HTTP POST. Requests that upload a profile picture are never compressed.

If the server, or a proxy in front of it, does not accept a compressed request, the SDK sends plain requests until the next SDK behavior settings answer allows compression again.

### Custom HTTP Header Values

In case you would like to add custom header key/value pairs to each request sent to the Countly server, you may make the following call:

```java
HashMap<String, String> customHeaderValues = new HashMap<>();
customHeaderValues.put("foo", "bar");

config.addCustomNetworkRequestHeaders(customHeaderValues);
// or after init
Countly.sharedInstance().requestQueue().addCustomNetworkRequestHeaders(customHeaderValues)
```

The provided values will override any previously stored value pairs. In case you would like to erase any previously stored pairs, provide `null`.

The SDK copies the headers given in the config during initialization, so later changes to that map are not picked up. To add or override headers after initialization, use `requestQueue().addCustomNetworkRequestHeaders`. It ignores a `null` or empty map, and it cannot remove a header.

### Custom Metrics

During some specific circumstances, like beginning a session or requesting remote config, the SDK is sending device metrics.

It is possible for you to either override the sent metrics (like the application version for some specific variant) or provide either your own custom metrics. If you are providing your own custom metrics, you would need your own custom plugin server-side which would interpret it appropriately. If there is no plugin to handle those custom values, they will be ignored. You can set these custom metrics while initializing the Countly SDK.

```java
//provide custom metric values
CountlyConfig config = ... // configuration related to implementation

Map<String, String> metricOverride = new HashMap<>();
metricOverride.put("SomeKey", "123");
metricOverride.put("_app_version", "custom_version-123");

config.setMetricOverride(metricOverride);
```

For more information on the specific metric keys used by Countly, check [here](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HABT18WWYQ2QYPZY3GHZBA9B).

To replace individual device metrics with your own values, provide a custom metric provider. Only the methods you override replace the SDK's values, and a method that returns `null` falls back to the SDK's own value:

```java
config.setMetricProvider(new MetricProvider() {
  @Override
  public String getAppVersion(Context context) {
    return "1.2.3-custom";
  }
});
```

### Log Listener

Android SDK lets you handle its internal logs by allowing you to provide a callback to listen to its log output. This callback must be put inside the Countly config object with the help of the `setLogListener()` method. This callback should return two parameters: first, the String log message, and second, the log level enum. Using these two pieces of information, you should be able to do anything you see fit with these logs.

An example usage:

```java
 CountlyConfig config = (new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL))
  .setLoggingEnabled(true)
  .setLogListener(new ModuleLog.LogCallback() {
    @Override public void LogHappened(String logMessage, ModuleLog.LogLevel logLevel) {
      // do something according to the log level
      switch (logLevel) {
        case Verbose:
          // do something
          break;
        case Debug:
          // do something
          break;
        case Info:
          // do something
          break;
        case Warning:
          // do something
          break;
        case Error:
          // do something
          break;
      }
    }
  });
```

### Ignoring App Crawlers

Sometimes server data might be polluted with app crawlers which are not real users, and you would like to ignore them. Starting from the 17.05 release, it's possible to ignore app crawlers by filtering on the app level. The current version does that, using device names. Internally, the Countly SDK has a list of crawler device names. If a device name matches one from that list, no information is sent to the server.

At the moment, that list has only one entry: "Calypso AppCrawler". In the future we might add more crawler device names if such are reported. If you have encountered a crawler that is not on that list, and you would like to ignore it, you may add it to your SDK list yourself by calling `addAppCrawlerName`.

Currently, the SDK ignores crawlers by default. If you would like to change this setting, use `ifShouldIgnoreCrawlers`. If you would like to check if the current device was detected as a crawler, use `isDeviceAppCrawler`. Detection is done in the init function, meaning you would have to add the crawler names before that and perform the check after.

```java
CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);

//set that the sdk should ignore app crawlers
config.setShouldIgnoreAppCrawlers(true);

//set that the sdk should not ignore app crawlers
config.setShouldIgnoreAppCrawlers(false);

//add app crawler device names to ignore
config.setAppCrawlerNames(new String[] { "App Crawler" });

//returns true if this device is detected as a app crawler and false otherwise
Countly.sharedInstance().requestQueue().isDeviceAppCrawler();
```

### Interacting with the Internal Request Queue

When recording events or user activities, requests are not always sent to the server immediately. They may be batched together for efficiency or delayed due to lack of network connectivity.

You can force the SDK to try to send the requests immediately:

```java
//Doing internally stored requests
Countly.sharedInstance().requestQueue().attemptToSendStoredRequests();
```

This approach bypasses the SDK’s internal scheduling mechanisms and initiates an immediate attempt to send all queued requests.

In certain situations, you may need to delete all stored requests from the queue. This also deletes the recorded events that are not in a request yet, while started timed events are kept. To do so, invoke the following method:

```java
//Delete all stored requests and recorded events
Countly.sharedInstance().requestQueue().flushQueues();
```

In some situations, the app key might change while the request queue still contains requests from the previous application. If that application has been deleted or the server URL has changed, these outdated requests will fail and block the queue from processing further.

You have two options to resolve this depending on your use case:

If you have migrated your application or server, overwrite all queued requests with the new app key. This preserves your data by redirecting existing requests to the correct application.

If you have changed your data model, want to start with a clean state, or do not want data from the old application to be imported, remove all requests that do not match the current app key.

```java
// Overwrite the app key in all queued requests with the current app key
Countly.sharedInstance().requestQueue().overwriteAppKeys();

// Remove all queued requests that do not match the current app key
Countly.sharedInstance().requestQueue().eraseWrongAppKeyRequests();
```

### Changing the Server URL and App Key

After initialization, you can move the SDK to another server, or make it report to another app:

```java
Countly.sharedInstance().requestQueue().changeServerUrl("https://your.new.server.ly");
Countly.sharedInstance().requestQueue().changeAppKey("NEW_APP_KEY");
```

After a server URL change, every request goes to the new server, the queued ones included. A request that is already on its way finishes at the old server. The app key, the salt, and the custom headers stay the same, so the new server must know the app key. An invalid URL is ignored, and so is an "http" URL while certificate or public key pinning is configured.

Before an app key change, the SDK closes what belongs to the old app: it stops the running views, and it queues the recorded events, the pending user profile changes, and the end of the running session under the old app key. Then it begins a new session for the new app if one was running, and starts the views again. If you use `disableViewRestartForManualRecording()` without automatic view tracking, the views stay stopped.

Requests that are still in the queue keep the old app key, including the ones that the change queued to close the old app. `overwriteAppKeys()` moves all of them to the new app, and `eraseWrongAppKeyRequests()` drops all of them, as shown above. Call either one only when the old app does not need that data.

After either change, the SDK sends the push token and, while consent is required, the consent state again. It also fetches the SDK behavior settings from the new destination and, with automatic remote config triggers, downloads remote config again. An app key change clears the stored remote config values first, or marks them as cached when you use `enableRemoteConfigValueCaching()`. Both changes are kept in memory only: the next initialization uses the server URL and app key in the config.

### Backoff Mechanism

The SDK includes a backoff mechanism that temporarily pauses sending requests when the server is slow or unresponsive. This helps reduce server load and avoid unnecessary retries. It’s enabled by default but can be disabled if needed.

```java
CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
config.disableBackoffMechanism();
Countly.sharedInstance().init(config);
```

For a detailed explanation of how the backoff mechanism works and when it triggers, see the [full documentation here](https://support.countly.com/hc/en-us/articles/9290669873305#h_05JJ9EJ330VBFVZRZEWZYSZT30).

### Direct Request

This feature allows you to create custom functionality or implement features that the SDK might be lacking at that moment.

This feature should not be used lightly as improper usage can lead to problems.

This exposes a call where you can provide custom key/value pairs with `Map<String, String>`. These will be added to a base request created by the SDK. The base parameters will have things like time-related fields, device ID, app key, checksums, etc. These base parameters are protected fields and can't be overridden.

If consent would be required then the SDK will make sure that any consent has been given. The SDK will not perform any additional consent checks. It is up to the developer to make sure that they have the right consent to record the information they are trying to record.

These key/value pairs should be of simple string or stringified JSON. The simplest way to pass a stringified JSON is to create a JSONObject/JSONArray and call the toString() function on it to convert it to a stringified JSON.

```java
Map<String, String> requestMap = new HashMap<>();
requestMap.put("city", "Istanbul");
requestMap.put("country_code", "TR");
requestMap.put("ip_address", "41.0082,28.9784");

try {
  JSONObject event = new JSONObject();
  event.putOpt("key", "test");
  event.putOpt("count", "5");
  event.putOpt("sum", "2");
  event.putOpt("dur", "2000");

  JSONObject ffJson = new JSONObject();
  ffJson.putOpt("type", "FF");
  ffJson.putOpt("start_time", 123456789);
  ffJson.putOpt("end_time", 123456789);

  JSONObject skipJson = new JSONObject();
  skipJson.putOpt("type", "skip");
  skipJson.putOpt("start_time", 123456789);
  skipJson.putOpt("end_time", 123456789);

  JSONObject resumeJson = new JSONObject();
  resumeJson.putOpt("type", "resume_play");
  resumeJson.putOpt("start_time", 123456789);
  resumeJson.putOpt("end_time", 123456789);

  JSONArray trickPlay = new JSONArray();
  trickPlay.put(ffJson);
  trickPlay.put(skipJson);
  trickPlay.put(resumeJson);

  JSONObject segmentation = new JSONObject();
  segmentation.putOpt("trickplay", trickPlay);
  event.putOpt("segmentation", segmentation);

  JSONArray events = new JSONArray();
  events.put(event);
  requestMap.put("events",events.toString());
} catch (JSONException e) {
  e.printStackTrace();
}
Countly.sharedInstance().requestQueue().addDirectRequest(requestMap);
```

### Record Metrics

Sends a manual metrics request, allowing users to define and send custom metric data and send metrics when needed.

```java
Map<String, String> metricsOverride = new ConcurrentHashMap<String, String>();
metricsOverride.put("_app_version", "5.0");
metricsOverride.put("_os", "CustomOS");

Countly.sharedInstance().requestQueue().recordMetrics(metricsOverride);
// or
Countly.sharedInstance().requestQueue().recordMetrics(null);
```

#### Consent

If consents are enabled, this function is controlled by 'metrics' consent. This consent does not affect any other metrics included in requests sent by the SDK.

### Explicit Storage Mode

The Explicit Storage Mode is a feature that allows you to control the frequency of writes to your device's storage.

With this mode enabled, the Countly SDK's request and event queues will be stored only in memory and will not be automatically persisted to storage when changes occur. Instead, the host app must explicitly signal when the queues should be persisted to storage.

Please note that using this mode increases the risk of data loss and data duplication if persistence synchronization is not implemented correctly.

To enable Explicit Storage Mode during initialization, use the following configuration option:

```java
config.enableExplicitStorageMode();
```

To write the memory queues to storage, use the following method:

```java
Countly.sharedInstance().requestQueue().esWriteCachesToPersistence();
```

If you want know if any writes were performed, you can also use the following variant. It allows you to set a callback that would inform you if anything was written to storage. If your memory cache state would be the same as your perisent storage state, no writes would be performed.

```java
Countly.sharedInstance().requestQueue().esWriteCachesToPersistence(new ExplicitStorageCallback() {
  @Override public void WriteToStorageFinished(boolean writeWasPerformed) {
    if (writeWasPerformed) {
      Log.d(Countly.TAG, "Memory cache ouf of sync with persistent storage. New state was written to storage.");
    } else {
      Log.d(Countly.TAG, "Memory cache matches persistent storage. No writes were performed.");
    }
  }
});
```

Like mentioned before, inpropper usage can lead to data loss or data duplication.

Data loss can occur when you have recorded new data and there is no or slow connection to your server. If your app would crash or exit before the SDK is able to send that data or before you had the ability to call `esWriteCacheToStorage` , that information would be lost.

Data duplication can occur when you have recorded data and have called `esWriteCacheToStorage` before it is sent to your server. This would then persist the "full" queues to storage. After this point the data would have been successfully sent to your server, but then no call would be made to `esWriteCacheToStorage` before the app crashes or exits. During the next init of the SDK it would then load the persistent state from storage to memory and try sending those requests. When that would happen, the SDK would attempt to send requests that were already successfully sent to the server.

We recommend using Explicit Storage Mode only in scenarios where reducing the frequency of writes to storage is critical to the performance of your app. In other scenarios, we recommend using the default storage behavior provided by the Countly SDK.

### Server Configuration

Server Configuration is enabled by default. Changes that you make on **Utilities > SDK Manager > SDK Behavior Settings****Manage > General > SDKs > Behavior settings** on your server affect the SDK directly.

In all cases, the configuration may not be applied during the app’s first run. If this is a security sensitive case for the situations, you can provide the server config to the SDK during initialization.

```java
config.setSDKBehaviorSettings("json server config");
```

If you want to disable automatic config updates from the server, you can prevent the SDK from making server configuration fetch requests. This is useful if you're trying to reduce network traffic or control request counts.

```java
config.disableSDKBehaviorSettingsUpdates();
```

Content triggers and request compression also depend on the SDK behavior settings answer, so they do not work while the updates are disabled.

When a setting is removed in SDK Manager, the SDK goes back to the value that you set with its `CountlyConfig` call, or to its default. A value given with `setSDKBehaviorSettings` is not used for this.

#### Log Gathering

The Countly Server can ask the SDK to send its own log lines, for example while you investigate an issue on a device. When it asks, the SDK uploads its log lines, even when logging is disabled in the config. While consent is required, each line waits for the consent of the feature it belongs to, or for both the "events" and the "users" consents when it belongs to no single feature.

> [!NOTE]
> Gathered lines can contain whole requests and server replies, including the device ID and recorded data. Until the SDK knows whether the server asks for them, it holds its log lines in memory. Consider this in your privacy disclosures.

#### Connection Test

The Countly Server can also ask the SDK to run a connection test. The SDK then checks that it can reach every endpoint it uses and reports the results to the server. The report needs no consent and, like every request, carries the device ID.

Both features are started only by the SDK behavior settings, so neither runs when you disable the server configuration updates.

### Health Check

Once per initialization, the SDK sends a health check request to the Countly Server. It reports the SDK's error and warning counts, its log codes, the last failed request's status code and error, the backoff counts, and which SDK features the app uses. With the metrics consent, it also sends the device metrics. While consent is required, the calls of a feature are counted only with that feature's consent. To disable the health check:

```java
config.disableHealthCheck();
```

### Experimental Config

The ConfigExperimental interface provides experimental configuration options for enabling advanced features like previous view name recording and visibility tracking. These features are currently in a testing phase and might change in future versions.

```java
CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.experimental.enablePreviousNameRecording().enableVisibilityTracking();
```

This class allows enabling two experimental features:

- Previous Name Recording
- Visibility Tracking

When you enable previous name recording, it will add previous view name to the view segmentations (cly_pvn) and previous event name to the event segmentations (cly_pen).

```java
countlyConfig.experimental.enablePreviousNameRecording()
```

When you enable visibility tracking, it will add a parameter (cly_v) to each recorded event's segmentation about the visibility of the app at the time of its recording.

```java
countlyConfig.experimental.enableVisibilityTracking()
```

### A/B Testing Variant Information

You can access all the A/B test variants for your Countly application within your mobile app. This information can be useful while testing your app with different variants. There are four calls you can use for downloading, accessing, and enrolling for your variants.

#### Downloading Test Variants

You can download a map of all A/B testing parameters (keys) and variants associated with it:

```java
Countly.sharedInstance().remoteConfig().testingDownloadVariantInformation(RCVariantCallback completionCallback)
```

You can provide an RCVariantCallback (which is optional) to be called when the fetching process ends. Depending on the situation, this would return a RequestResult Enum (Success, NetworkIssue, or Error) as the first parameter and a String error as the second parameter if there was an error ("null" otherwise). A sample usage would be like this:

```java
Countly.sharedInstance().remoteConfig().testingDownloadVariantInformation(new RCVariantCallback() {
  @Override
  public void callback(RequestResult result, String error) {
    if (result == RequestResult.Success) {
      // do sth after the success
    } else {
      // do sth after failure
    }
  }
});
```

#### Accessing Fetched Test Variants

When test variants are downloaded, they are saved to the memory. If the memory is erased, you must download the variants again. So a common flow is to use the fetched values right after fetching them. To access all fetched values, you can use:

```java
Countly.sharedInstance().remoteConfig().testingGetAllVariants()
```

This would return a Map\<String, String[]> where a test's parameter is associated with all variants under that parameter. The parameter would be the key, and its value would be a String Array of variants. For example:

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

This would only return a String Array (String[]) of variants for that specific key. If no variants were present for a key, it would return an empty array. A typical result would look like this:

```java
["variant_1", "variant_2"]
```

#### Enrolling For a Variant

After fetching A/B testing parameters and variants from your server, next you would like to enroll the user to a specific variant. To do this, you can use the following method:

```java
Countly.sharedInstance().remoteConfig().testingEnrollIntoVariant(String keyName, String variantName, RCVariantCallback completionCallback)
```

Here the 'valueKey' would be the parameter of your A/B test, and 'variantName' is the variant you have fetched and selected to enroll for. The RCVariantCallback callback function is optional and works the same way as explained above in the Downloading Test Variants section.

#### Accessing Experiment Information

You can also download the information of all A/B testing experiments, such as their names, descriptions, and variants, and read it after the download finishes:

```java
Countly.sharedInstance().remoteConfig().testingDownloadExperimentInformation(new RCVariantCallback() {
  @Override
  public void callback(RequestResult result, String error) {
    if (result == RequestResult.Success) {
      Map<String, ExperimentInformation> experiments = Countly.sharedInstance().remoteConfig().testingGetAllExperimentInfo();
    }
  }
});
```

Each `ExperimentInformation` holds the experiment's ID, name, description, current variant, and variants. Like the calls above, these calls are meant for testing your A/B tests, not for production use.

### Drop Old Requests

If you are concerned about your app being used sparsely over a long time frame, old requests inside the request queue might not be important. If, for any reason, you don't want to get data older than a certain timeframe, you can configure the SDK to drop old requests:

```java
config.setRequestDropAgeHours(10)
```

By using the `setRequestDropAgeHours` method while configuring the SDK initialization options, you can set a timeframe (in hours) after which the requests would be removed from the request queue. For example, by setting this option to 10, the SDK would ensure that no request older than 10 hours would be sent to the server.

### Extended Device ID Management

In case your application authenticates users, you might want to change the ID to the one in your backend after he has logged in. This helps you identify a specific user with a specific ID on a device he logs in, and the same scenario can also be used in cases this user logs in using a different way (e.g another tablet, another mobile phone, or web). In this case, any data stored in your Countly server database associated with the current device ID will be transferred (merged) into user profile with device id you specified in the following method call:

> [!WARNING]
> **Performance risk.** Changing device id with server merging results in huge load on server as it is rewriting all the user history. This should be done only once per user.

```java
Countly.sharedInstance().deviceId().changeWithMerge("new device ID")
```

In other circumstances, you might want to track information about another separate user that starts using your app (changing apps account), or your app enters a state where you no longer can verify the identity of the current user (user logs out). In that case, you can change the current device ID to a new one without merging their data. You would call:

```java
Countly.sharedInstance().deviceId().changeWithoutMerge("new device ID")
```

Doing it this way, will not merge the previously acquired data with the new id.

Do note that every time you change your deviceId without a merge, it will be interpreted as a new user. Therefore implementing id management in a bad way could inflate the users count by quite a lot.

The worst would be to not merge device id on login and generate a new random ID on logout. This way, by repeatedly logging in and out one could generate an infinite amount of users.

So the recommendation is (depending on your apps use case) either to keep the same deviceId even if the user logs out or to have a predetermined deviceId for when the users on the specific device logs out. The first method would not inflate the user count, but not viable for single device, multiple users use case. The second would create a "multi-user" id for every device and possibly slightly inflate the user count.

### Setting the Initial Activity for Cross-Platform Frameworks

The SDK includes a `CountlyInitProvider` ContentProvider that automatically registers activity lifecycle callbacks before `Application.onCreate()` runs. This ensures that the SDK captures the current foreground activity even when initialization happens after the activity has already started. This is a common scenario in cross-platform frameworks such as Flutter and React Native, and in single-activity apps with deferred initialization.

This is handled automatically and requires no additional setup. The provider is declared in the SDK's `AndroidManifest.xml` and is merged into your app via manifest merging.

If you are initializing the SDK from a cross-platform framework wrapper, you can also explicitly provide the current activity during initialization for additional reliability:

```java
CountlyConfig config = new CountlyConfig(context, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.setApplication(activity.getApplication());
config.setInitialActivity(activity);
Countly.sharedInstance().init(config);
```

This ensures that SDK features requiring an activity reference, such as Content overlays and Feedback widgets, can display immediately after initialization without waiting for the next activity lifecycle event.

> [!NOTE]
> For standard native Android apps that initialize from `Application.onCreate()`, calling `setInitialActivity` is not needed. The `CountlyInitProvider` handles initial activity tracking automatically.

> [!WARNING]
> If you need to disable the automatic `CountlyInitProvider`, you can remove it via manifest merger in your app's `AndroidManifest.xml`:
>
> ```xml
> <provider
>     android:name="ly.count.android.sdk.CountlyInitProvider"
>     android:authorities="${applicationId}.countlyInitProvider"
>     tools:node="remove" />
> ```
