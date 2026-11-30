---
title: "Java > Other Features and Notes"
id: 360037813891
url: https://support.countly.com/hc/en-us/articles/360037813891-Java
section: "SDK Specs"
edited_at: 2026-11-30T13:35:26Z
page: ../java.md
---

## Other Features and Notes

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
- **content.disableAutoContentTriggers()** - Turn off the [content triggers](../java.md#content-triggers).
- **setMaxKeyLength(int maxKeyLength)** - Limit the length of the keys the SDK records. There is no limit by default.
- **setSdkBehaviorSettings(String sdkBehaviorSettings)** - Provide [SDK behavior settings](../java.md#sdk-behavior-settings) to apply at initialization.
- **disableSdkBehaviorSettingsUpdates()** - Stop the SDK from requesting SDK behavior settings from the server.
- **enableRequestCompression()** - Send request bodies gzip-compressed once the server says that it accepts them.
- **disableBackoffMechanism()** - Turn off the backoff mechanism.
- **disableHealthCheck()** - Turn off the health check request.

### Example Integrations

[app-java](https://github.com/Countly/countly-sdk-java/tree/master/app-java) module contains example use cases for the Countly Java SDK

- [Example](https://github.com/Countly/countly-sdk-java/blob/master/app-java/src/main/java/ly/count/java/demo/Example.java) is a java application that covers most of the functionalities.

- [BackendModeExample](https://github.com/Countly/countly-sdk-java/blob/master/app-java/src/main/java/ly/count/java/demo/BackendModeExample.java) is a java application of an example usage of the BackendMode

[app-javafx](https://github.com/Countly/countly-sdk-java/tree/staging/app-javafx) module contains example use cases for the Countly Java SDK with a GUI, showing feedback widgets and content through the `java-ui` artifact.

### SDK storage and Requests

#### Setting Event Queue Threshold

Events get grouped together and are sent either every minute or after the unsent event count reaches a threshold. By default it is 10. If you would like to change this, call:

```java
config.setEventQueueSizeToSend(6);
```

#### Setting Maximum Request Queue Size

In backend mode, the SDK keeps up to 1000 requests in memory by default, and drops the oldest request when this limit is exceeded. You can change this limit by:

```java
config.setRequestQueueMaxSize(56);
```

Outside backend mode, the stored request queue has no size limit unless the [SDK behavior settings](../java.md#sdk-behavior-settings) set one. When they do, the SDK drops the oldest requests over that size.

### Forcing HTTP POST

You can force HTTP POST request for all requests by:

```java
config.enableForcedHTTPPost();
```

### Custom HTTP Header Values

If you want to include custom header key/value pairs in each network request sent to the Countly server, you can use the addCustomNetworkRequestHeaders method during configuration:

```java
HashMap<String, String> customHeaderValues = new HashMap<>();
customHeaderValues.put("foo", "bar");

config.addCustomNetworkRequestHeaders(customHeaderValues);
```

### Custom Metrics

> [!WARNING]
> This functionality is available since SDK version 22.09.1.

During some specific circumstances, like beginning a session or requesting remote config, the SDK is sending device metrics.

It is possible for you to either override the sent metrics (like the application version for some specific variant) or provide either your own custom metrics. If you are providing your own custom metrics, you would need your own custom plugin server-side which would interpret it appropriately. If there is no plugin to handle those custom values, they will be ignored.

```java
Map<String, String> metricOverride = new HashMap<>();
metricOverride.put("SomeKey", "123");
metricOverride.put("_locale", "xx_yy");

Config config = new Config(COUNTLY_SERVER_URL, COUNTLY_APP_KEY, targetFolder)
  .setMetricOverride(metricOverride);

Countly.instance().init(config);
```

For more information on the specific metric keys used by Countly, check [here](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HABT18WWYQ2QYPZY3GHZBA9B).

### SDK Internal Limits

The SDK can limit the length of the keys you record, so that your application does not send unintentionally large data to the server. Longer keys are truncated. You can check the exact data each limit affects [here](https://support.countly.com/hc/en-us/articles/9290669873305#sdk_internal_limits).

#### Key Length

Limits the length of event keys, view names, segmentation keys, custom user property keys, and the keys of custom user property modifiers. There is no limit by default, and the value must be at least 1:

```java
config.setMaxKeyLength(128);
```

The key length limit of the SDK behavior settings overrides this value. The other internal limits, for value size, segmentation value count, stack trace lines per thread, and stack trace line length, apply only when the SDK behavior settings set them. The breadcrumb count can also be set with `setMaxBreadcrumbCount`. Backend mode does not apply these limits.

### Request Compression

From version 26.12.0, the SDK can send request bodies gzip-compressed, so that your application uploads less data. Compression is off by default. To turn it on:

```java
config.enableRequestCompression();
```

The SDK compresses requests only after the SDK behavior settings answer of your server says that the server accepts compressed requests. Older servers keep getting plain requests, so you can turn compression on before you upgrade your server. Because the permission comes with the SDK behavior settings, compression needs the settings updates to be on, and it does not apply in backend mode.

The SDK compresses only the bodies of HTTP POST requests from 1 KB to 1 MB, and only when the compressed body is smaller. It sends a request with HTTP POST when the request, together with the server URL, is about 1,024 characters or longer, or every request when you force HTTP POST. Requests that upload a profile picture are never compressed.

If the server, or a proxy in front of it, does not accept a compressed request, the SDK sends plain requests until the next SDK behavior settings answer allows compression again, or until the next initialization.

### Interacting with the Internal Request Queue

When recording events or user activities, requests are not always sent to the server immediately. They may be batched together for efficiency or delayed due to lack of network connectivity.

You can force the SDK to try to send the requests immediately. The SDK then packs the queued events into a request and starts sending the request queue, without waiting for the next timer tick. During a backoff pause, or while the SDK behavior settings turn networking off, sending waits as usual:

```java
Countly.instance().attemptToSendStoredRequests();
```

To delete all stored requests and recorded events that are not in a request yet, use the call below. Started timed events, running views, and pending user profile changes are kept, and a request that is being sent is not stopped:

```java
Countly.instance().flushQueues();
```

In some situations, the app key might change while the request queue still contains requests from the previous application. If that application has been deleted or the server URL has changed, these outdated requests will fail and block the queue from processing further.

If you have migrated your application or server, overwrite all queued requests with the current app key. This preserves your data by sending the existing requests to the correct application. If you want to start with a clean state, or do not want the data of the old application to be imported, remove all requests that do not match the current app key:

```java
// Overwrite the app key in all queued requests with the current app key
Countly.instance().replaceAllAppKeysInQueueWithCurrentAppKey();

// Remove all queued requests that do not match the current app key
Countly.instance().removeDifferentAppKeysFromQueue();
```

`flushQueues`, `replaceAllAppKeysInQueueWithCurrentAppKey`, and `removeDifferentAppKeysFromQueue` are ignored in backend mode.

### Changing the Server URL and App Key

After initialization, you can move the SDK to another server, or make it report to another app:

```java
Countly.instance().changeServerUrl("https://your.new.server.ly");
Countly.instance().changeAppKey("NEW_APP_KEY");
```

After a server URL change, every request goes to the new server, the queued ones included. A request that is already on its way finishes at the old server. The app key, the salt, and the custom headers stay the same, so the new server must know the app key. An invalid URL is ignored, and so is an "http" URL while certificate or public key pinning is configured.

Before an app key change, the SDK closes what belongs to the old app: it stops the running views, and it queues the recorded events, the pending user profile changes, and the end of the running session under the old app key. Then, if a session was running, it begins a new one under the new app key. An empty app key, the key in use, and any call in backend mode are ignored.

Requests that are still in the queue keep the old app key, including the ones that the change queued to close the old app. `replaceAllAppKeysInQueueWithCurrentAppKey()` moves all of them to the new app, and `removeDifferentAppKeysFromQueue()` drops all of them, as shown above. Call either one only when the old app does not need that data.

After either change, the SDK fetches the SDK behavior settings from the new destination and, with automatic remote config triggers, downloads remote config again. An app key change clears the stored remote config values first, or marks them as cached when you use `enableRemoteConfigValueCaching()`. Both changes are kept in memory only: the next initialization uses the server URL and app key in the config.

### Backoff Mechanism

The SDK includes a backoff mechanism that temporarily pauses sending requests when the server is slow, which gives a busy server room to recover. It is enabled by default. When the server takes 10 seconds or longer to answer a request, the request is not older than 24 hours, and at most half of the request queue size is still queued, the SDK pauses sending for 60 seconds. The SDK behavior settings can change these values and turn the mechanism on or off. It does not apply in backend mode.

To disable it:

```java
config.disableBackoffMechanism();
```

For a detailed explanation of how the backoff mechanism works and when it triggers, see the [full documentation here](https://support.countly.com/hc/en-us/articles/9290669873305#h_05JJ9EJ330VBFVZRZEWZYSZT30).

### SDK Behavior Settings

From version 26.12.0, SDK behavior settings are enabled by default. The SDK fetches them from the server at initialization and every 4 hours by default, so changes made in SDK Manager on your server affect the SDK behavior directly. They are not used in backend mode.

The settings can control:

- switches for tracking, networking, sessions, views, custom events, crash reporting, automatic crash reporting, location, and console logging,
- the event queue size, the request queue size, the session update interval, and the settings refresh interval,
- the consent requirement, applied on the next initialization,
- the SDK internal limits for key length, value size, segmentation value count, stack trace lines per thread, stack trace line length, and breadcrumb count,
- listing filters (blacklist and whitelist) for events, segmentation keys, event specific segmentation keys, and user properties, plus a user property cache limit,
- entering the content zone at initialization, refreshing it, and its fetch interval, plus Journey Trigger Events and Journey Trigger Views,
- the backoff mechanism,
- dropping requests older than a given age.

The settings may not be applied during the first run of your application, before the first answer of the server arrives. If this matters for your case, you can provide the settings during initialization, in the same JSON format that the server sends:

```java
config.setSdkBehaviorSettings("SDK_BEHAVIOR_SETTINGS_JSON");
```

The provided settings are used only while the SDK has no stored settings, and the first answer of the server replaces them. A consent requirement given this way can be lifted by that answer, so use `setRequiresConsent(true)` for a requirement that must hold.

If you want to disable the settings updates from the server, you can prevent the SDK from making these requests. Provided or previously stored settings still apply at initialization:

```java
config.disableSdkBehaviorSettingsUpdates();
```

Content triggers, request compression, log gathering, and the connection test also depend on the SDK behavior settings answer, so they do not work while the updates are disabled.

When a setting is removed in SDK Manager, the SDK goes back to the value that you set with its `Config` call, or to its default. A value given with `setSdkBehaviorSettings` is not used for this.

#### Log Gathering

The Countly Server can ask the SDK to send its own log lines, for example while you investigate an issue on a device. When it asks, the SDK uploads its log lines, even when logging is disabled in the config. While consent is required, each line waits for the consent of the feature it belongs to, or for both the `Config.Feature.Events` and the `Config.Feature.UserProfiles` consents when it belongs to no single feature.

> [!NOTE]
> Gathered lines can contain whole requests and server replies, including the device ID and recorded data. Until the SDK knows whether the server asks for them, it holds its log lines in memory. Consider this in your privacy disclosures.

#### Connection Test

The Countly Server can also ask the SDK to run a connection test. The SDK then checks that it can reach every endpoint it uses and reports the results to the server. The report needs no consent and, like every request, carries the device ID. The test does not run while the SDK behavior settings turn networking off.

Both features are started only by the SDK behavior settings, so neither runs when you disable the settings updates, or in backend mode.

### Health Check

Once per initialization, the SDK sends a health check request to the Countly Server, which shows it in SDK Manager. It reports how many warnings and errors the SDK logged, the last request the server refused, how often the SDK paused for a slow server, how often its session, event, view, and crash methods were called, and which known problems occurred. It carries no data that your application recorded. With the `Config.Feature.Sessions` consent, it also sends the application version. While consent is required, the calls of a feature are counted only with that feature's consent. The health check is not sent in backend mode. To disable it:

```java
config.disableHealthCheck();
```

### Backend Mode

The SDK provides a special mode to transfer data to your Countly Server, called 'Backend Mode'. This mode disables the regular API of the SDK and offers an alternative interface to record user data. This alternative approach would be useful when integrated in backend scenarios or when importing data into countly from a different source.

Data recorded with this mode is kept in memory queues and is not stored persistently. This means that any data, that was not yet sent to the server when the app is closed/killed, will be lost.

#### Enabling Backend Mode

To enable Backend Mode you should create a config class and call `enableBackendMode`on this object, and later you should pass it to the `init` method.

```java
Config config = new Config("http://YOUR.SERVER.COM", "YOUR_APP_KEY", targetFolder)
  .enableBackendMode()
  .setRequestQueueMaxSize(500)
  .setLoggingLevel(Config.LoggingLevel.DEBUG);

Countly.instance().init(config);
```

If the Backend Mode is enabled the SDK stores up to a maximum of 1000 requests by default. Then when this limit is exceeded the SDK will drop the oldest request from the queue in the memory. To change this request queue limit, call `setRequestQueueMaxSize` on the `Config`object before the SDK init.

#### Recording Data

In order to record data using the SDK, users are required to provide a device ID and may optionally include a timestamp, specified in milliseconds. It is important to note that the device ID is a mandatory field and cannot be set to null or omitted.

It is also worth noting that if a timestamp value is not provided or is less than 1, the SDK will automatically update the value to the current time, specified in milliseconds. This ensures that all recorded data is accurately timestamped and prevents data duplication.

##### Recording an Event

You may record as many events as you want.

There are a couple of values that can be set when recording an event.

- **deviceID-** Device id is mandatory, it can not be empty or null.
- **key-** This is the main property which would be the identifier/name for that event. It is mandatory and it can not be empty or null.
- **count -** A whole positive numerical number value that marks how many times this event has happened. It is optional and if it is provided and its value is less than **1**, SDK will automatically set it to **1**.
- **sum -** This value will be summed up across all events in the dashboard. It is optional you may set it **null**.
- **duration -** This value is used for recording and tracking the duration of events. Set it to **0** if you don't want to report any duration.
- **segmentation -** A map where you can provide custom data for your events to track additional information. It is not a mandatory field, so you may set it to **null** or **empty**. It is a map that consists of key and value pairs. The accepted data types for the values are "String", "Integer", "Double", and "Boolean". All other types will be ignored.

Example:

```java
Map<String, Object> segment = new HashMap<String, Object>();
segment.put("Time Spent", "60");
segment.put("Retry Attempts", "60");

Countly.instance().backendM().recordEvent("device-id", "Event Key", 1, 10.5, 5.0, segment, 1646640780130L);
```

**Note:** Device ID and 'key' both are mandatory. The event will not be recorded if any of these two parameters is null or empty.;

##### Recording a View

You may record views by providing the view details in segmentation with a timestamp.

There are a couple of values that can be set when recording an event.

- **deviceID -** Device id is mandatory, if it is null or empty data will not be recorded.
- **name -** It is the name of the view and it must not be empty or null.
- **segmentation -** A map where you can provide custom data for your view to track additional information. It is not a mandatory field, you may set it to **null** or leave it **empty**. It is a map of key/value pairs and the accepted data types are "String", "Integer", "Double", and "Boolean". All other types will be ignored.
- **timestamp -** It is time in milliseconds. It is not mandatory, and you may set it to null.

Example:

```java
Map<String, Object> segmentation = new HashMap<String, Object>();
segmentation.put("visit", "1");
segmentation.put("segment", "Windows");
segmentation.put("start", "1");

Countly.instance().backendM().recordView("device-id", "SampleView", segmentation, 1646640780130L);
```

**Note:** Device ID and 'name' both are mandatory. The view will not be recorded if any of these two parameters is null or empty.

##### Recording a Crash

To report exceptions provide the following detail:

- **deviceID -** Device id is mandatory, and if it is null or not provided no data will be recorded.
- **message -** This is the main property which would be the identifier/name for that event. It should not be null or empty.
- **stacktrace -** A string that describes the contents of the call stack. It is mandatory, and should not be null or empty.
- **segmentation -** A map where you can provide custom data for your view to track additional information. It is not a mandatory field, so you may set it to **null** or leave it **empty**. It is a map of key/value pairs and the accepted data types are "String", "Integer", "Double", and "Boolean". All other types will be ignored.
- **crashDetail -** It is not a mandatory field, so you may set it to **null** or leave it **empty**. It is a map of key/value pairs. To know more about crash parameters, [click here](https://support.countly.com/hc/en-us/articles/360037753291-SDK-development-guide#01H821RTQ20M61EKN76EY6RJ84).
- **timestamp -** It is time in milliseconds. It is not mandatory, and you may set it to null.

```java
Map<String, Object> segmentation = new HashMap<String, Object>();
segmentation.put("login page", "authenticate request");

Map<String, String> crashDetails = new HashMap<String, String>();
crashDetails.put("_os", "Windows 11");
crashDetails.put("_os_version", "11.202");
crashDetails.put("_logs", "main page");

Countly.instance().backendM().recordException("device-id", "message", "stacktrace", segmentation, crashDetails, null);
```

You may also pass an instance of an exception instead of the message and the stack trace to record a crash.

For example:

```java
Map<String, Object> segmentation = new HashMap<String, Object>();
segmentation.put("login page", "authenticate request");

Map<String, String> crashDetails = new HashMap<String, String>();
crashDetails.put("_os", "Windows 11");
crashDetails.put("_os_version", "11.202");
crashDetails.put("_logs", "main page");

try {
  int a = 10 / 0;
} catch(Exception e) {
  Countly.instance().backendM().recordException("device-id", e, segmentation, crashDetails, null);
}
```

**Note:** Throwable is a mandatory parameter, the crash will not be recorded if it is null.

##### Recording Sessions

To start a session please provide the following details:

- **deviceID -** Device id is mandatory, if it is null or empty data will not be recorded.
- **metrics -** It is a map that contains device and app information as key-value pairs. It can be null or empty and the accepted data type for the pairs is "String".
- **location -** It is not a mandatory field, so you may set it to **null** or leave it **empty**. It is a map of key/value pairs and the accepted keys are "city", "country_code", "ip_address", and "location".
- **timestamp -** It is time in milliseconds. It is not mandatory, and you may set it to **null**.

Example:

```java
Map<String, String> metrics = new HashMap<String, String>();
metrics.put("_os", "Android");
metrics.put("_os_version", "10");
metrics.put("_app_version", "1.2");

Map<String, String> location = new HashMap<String, String>();
location.put("ip_address", "192.168.1.1");
location.put("city", "Lahore");
location.put("country_code", "PK");
location.put("location", "31.5204,74.3587");

Countly.instance().backendM().sessionBegin("device-id", metrics, location, 1646640780130L);
```

**Note:** In above example '_os', '_os_version' and '_app_version' are predefined metrics keys. To know more about metrics, click [here.](https://support.countly.com/hc/en-us/articles/360037753291-SDK-development-guide#01H821RTQ2TZF21BH3ZSR8XHNW)

To update or end a session please provide the following details:

- **deviceID -** Device id is mandatory, if it is null or empty no action will be taken.
- **duration -** It is the duration of a session, you may pass **0** if you don't want to submit a duration.
- **timestamp -** It is time in milliseconds. It is not mandatory, and you may set it to **null**.

Session update:

```java
double duration = 60;
Countly.instance().backendM().sessionUpdate("device-id", duration, null);
```

Session end:

```java
double duration = 20;
Countly.instance().backendM().sessionEnd("device-id", duration, 1223456767L);
```

**Note:** Java SDK automatically sets the duration to 0 if you have provided a value that is less than 0.

##### Recording User Properties

If you want to record some user information the SDK lets you do so by passing data as user details and custom properties.

- **deviceID -** Device id is mandatory, if it is null or empty no data will be recorded.
- **userProperties -** It is a map of key/value pairs and it should not be null or empty. The accepted data types as a value are "String", "Integer", "Double", and "Boolean". All other types will be ignored.
- **timestamp -** It is time in milliseconds. It is not mandatory, and you may set it to **null**.

For example:

```java
Map<String, Object> userDetail = new HashMap<>();
userDetail.put("name", "Full Name");
userDetail.put("username", "username1");
userDetail.put("email", "user@gmail.com");
userDetail.put("organization", "Countly");
userDetail.put("phone", "000-111-000");
userDetail.put("gender", "M");
userDetail.put("byear", "1991");

//custom detail
userDetail.put("hair", "black");
userDetail.put("height", 5.9);
userDetail.put("marks", "{$inc: 1}");

Countly.instance().backendM().recordUserProperties("device-id", userDetail, 0L);
```

You may also perform certain manipulations to your custom property values, such as incrementing the current value on a server by a certain amount or storing an array of values under the same property.

For example:

```java
Map<String, Object> operation = new HashMap<>();
operation.put("fav-colors", "{$push: black}");
operation.put("marks", "{$inc: 1}");

Countly.instance().backendM().recordUserProperties("device-id", operation, 0L);
```

The keys for predefined modification operations are as follows:

| Key | Description |
|---|---|
| $inc | increment used value by 1 |
| $mul | multiply value by the provided value |
| $min | minimum value |
| $max | maximal value |
| $setOnce | set value if it does not exist |
| $pull | remove value from an array |
| $push | insert value to an array |
| $addToSet | insert value to an array of unique values |

##### Recording Direct Requests

The SDK allows you to record direct requests to the server. To record a request you should provide the request data along with the device id and timestamp. Here are the details:

- **deviceID -** Device id is mandatory, so if it is null or empty no data will be recorded.
- **requestData -** It is a map of key/value pairs and it should not be null or empty. The accepted data type for the value is "String".
- **timestamp -** It is time in milliseconds. It is not mandatory, and you may set it to **null**.

For example:

```java
Map<String, String> requestData = new HashMap<>();
requestData.put("device_id", "device-id-2");
requestData.put("timestamp", "1646640780130");
requestData.put("key-name", "data");

Countly.instance().backendM().recordDirectRequest("device-id-1", requestData, 1646640780130L);
```

Values in the 'requestData' map will override the base request's respective values. In the above example, 'timestamp' and 'device_id' will be overridden by their respective values in the base request.

**Note:** 'sdk_name', 'sdk_version', and 'checksum256' are protected by default and their values will not be overridden by 'requestData'.

#### Getting the Request Queue Size

In case you would like to get the size of the request queue, you can use:

```java
int queueSize = Countly.instance().backendM().getQueueSize();
```

It will return the number of requests in the memory request queue.

### Extended Device ID Management

The SDK allows you to change the Device ID at any point in time. You can use any of the following two methods to changing the Device ID, depending on your needs.

**Changing Device ID with server merge**

In case your application authenticates users, you might want to change the ID to the one in your backend after he has logged in. This helps you identify a specific user with a specific ID on a device he logs in, and the same scenario can also be used in cases this user logs in using a different way. In this case, any data stored in your Countly server database associated with the current device ID will be transferred (merged) into the user profile with the device id you specified in the following method call:

```java
Countly.instance().deviceId().changeWithMerge("New Device Id");
```

**Changing Device ID without server merge**

You might want to track information about another separate user that starts using your app (changing apps account), or your app enters a state where you no longer can verify the identity of the current user (user logs out). In that case, you can change the current device ID to a new one without merging their data. You would call:

```java
Countly.instance().deviceId().changeWithoutMerge("New Device Id");
```

Doing it this way, will not merge the previously acquired data with the new id.

Do note that every time you change your deviceId without a merge, it will be interpreted as a new user. Therefore implementing id management in a bad way could inflate the users count by quite a lot.
