---
title: "Unity > Other Features and Notes"
id: 360037813851
url: https://support.countly.com/hc/en-us/articles/360037813851-Unity
section: "SDK Specs"
edited_at: 2026-12-28T10:31:56Z
page: ../unity.md
---

## Other Features and Notes

### SDK Config Parameters Explained

To change the Configuration, update the values of parameters in the "**CountlyConfiguration"** object. These are the methods that lets you set values in your "**CountlyConfiguration**" object:

**SetDeviceId(string deviceId)** - your Device ID. It is an optional parameter. **Example:** f16e5af2-8a2a-4f37-965d-qwer5678ui98.

**SetParameterTamperingProtectionSalt(string salt)** - used to prevent parameter tampering. The default value is **NULL**.

**EnableForcedHttpPost()** - deprecated, it has no effect any more. All requests are sent as HTTP POST.

**SetRequiresConsent(bool enable)** - this is useful during the app run when the user wants to opt-out of SDK features.

**EnableLogging()** - this parameter is useful when you are debugging your application. When set to **true**, it basically turns on Logging.

**SetUpdateSessionTimerDelay(int duration)** - sets the interval (in seconds) after which the application will automatically extend the session, providing the manual session is disabled. This interval is also used to process requests in the queue. The default value is **60** (seconds).

**SetEventQueueSizeToSend(int threshold)** - sets a threshold value that limits the number of events that can be recorded internally by the system before they can all be sent together in one request. Once the threshold limit is reached, the system groups all recorded events and sends them to the server. The default value is **100.**

**SetMaxRequestQueueSize(int limit)** - sets a threshold value that limits the number of requests that can be stored internally by the system. The system processes these requests after every session duration interval has passed. The default value is **1000.**

**SetNotificationMode(TestMode mode)** - when **None**, the SDK disables Push Notifications for the device. Use an **iOS Test Token** or an **Android Test Token** for testing purposes, and in production use a **Production Token.** The SDK uses the supplied mode for sending Push Notifications. The default value is **None.**

**DisableAutomaticCrashReporting()** - turns off Automatic Crash Reporting. When **enabled**, the SDK will catch exceptions and automatically report them to the Countly server. It's enabled by default.

**SetUserProperties(Dictionary\<string, object> userProperties)** - sets user properties (custom or predefined) that will be sent to the server as soon as possible after initialization. See the [User Profiles](../unity.md#setting-user-properties) section for the list of predefined keys.

**DisableAutoSendUserPropertiesOnSessions()** - by default, recorded user properties are automatically sent together with session requests. Call this to disable that behavior; user properties will then only be sent when you call `Countly.Instance.UserProfile.Save()` or when another request flushes them. The default value is **enabled**.

**SetLogListener(Action\<string, LogLevel> logListener)** - receives the log messages of the SDK. See [Log Listener](../unity.md#log-listener).

**SetGlobalCrashFilterCallback(GlobalCrashFilterCallback callback)** - changes or drops a crash before its report is sent. See [Crash Filtering](../unity.md#crash-filtering).

**EnableManualSessionControl()** - lets you begin, update and end the sessions yourself. See [Manual Sessions](../unity.md#manual-sessions).

**EnableManualSessionControlHybridMode()** - lets the SDK update the sessions that you begin and end. See [Hybrid Mode](../unity.md#hybrid-mode).

**EnableAutomaticViewTracking()** - records every scene as a view. See [Automatic Views](../unity.md#automatic-views).

**SetAutomaticViewTrackingExclusions(string[] sceneNames)** - leaves out scenes from the automatic views.

**DisableViewRestartForManualRecording()** - leaves the views stopped when the app comes back from the background.

**EnableRemoteConfigAutomaticTriggers()** - downloads the remote config values automatically. See [Automatic Remote Config Triggers](../unity.md#automatic-remote-config-triggers).

**EnableRemoteConfigValueCaching()** - keeps the remote config values after a device ID change until new ones are downloaded.

**RemoteConfigRegisterGlobalCallback(RCDownloadCallback callback)** - registers a callback for every remote config download.

**EnrollABOnRCDownload()** - enrolls the user into the A/B tests of the downloaded remote config values.

**EnableTempConsentMode()** - records in memory until the user has decided about the consent. See [Temporary Consent Mode](../unity.md#temporary-consent-mode).

**SetSDKBehaviorSettings(string sdkBehaviorSettings)** - provides the SDK Behavior Settings that apply until the SDK has the first answer of the server. See [SDK Behavior Settings](../unity.md#sdk-behavior-settings).

**DisableSDKBehaviorSettingsUpdates()** - turns the requests for the SDK Behavior Settings off.

**DisableHealthCheck()** - turns the health check request off. See [SDK Health Checks](../unity.md#sdk-health-checks).

**SetRequestTimeoutDuration(int seconds)** - sets how many seconds a request waits for the server. A large request gets more time. The default value is **30**.

**SetFailedRequestCooldown(int seconds)** - sets how many seconds the SDK waits after a failed request before it tries again. The default value is **60**.

**DisableBackoffMechanism()** - turns the pause after a slow answer of the server off. See [Backoff Mechanism](../unity.md#backoff-mechanism).

**AddCustomNetworkRequestHeaders(Dictionary\<string, string> headers)** - adds HTTP headers to every request. See [Custom HTTP Header Values](../unity.md#custom-http-header-values).

**EnableRequestCompression()** - compresses large requests. See [Request Compression](../unity.md#request-compression).

### SDK Behavior Settings

You can control the SDK from your Countly server. Changes that you make on **Utilities > SDK Manager > SDK Behavior Settings****Manage > General > SDKs > Behavior settings** affect the SDK directly, without a new version of your app. For example, you can turn a feature off, change a limit or an interval, or block events by their names.

The SDK asks for the settings at the end of each initialization, and every 4 hours while the app runs. It stores the answer, so the settings apply from the beginning of the next start. They take precedence over the values of your `CountlyConfiguration`. When a setting is removed on the server, your own value applies again. The settings for the content zone have no effect on the Unity SDK.

#### Providing Settings

On the first start, the SDK has no answer of the server yet. If this matters for your app, you can provide the settings yourself, in the format of the server's answer. The SDK uses them until the server has answered once. This example limits the length of a key to 64 characters:

```csharp
config.SetSDKBehaviorSettings("{\"v\":2,\"t\":1742459739383,\"c\":{\"lkl\":64}}");
```

#### Disabling Updates

You can turn the requests for the settings off. Settings that are already stored or provided still apply:

```csharp
config.DisableSDKBehaviorSettingsUpdates();
```

### SDK Health Checks

Once after each initialization, the SDK sends a small health check request to the server. It reports how many warnings and errors the SDK logged, the last request that the server refused, how often the session, event, view and crash methods were called, and which known problems occurred. This helps to find problems of an integration. It contains no data that your app recorded. If you do not want this request, you can disable it:

```csharp
config.DisableHealthCheck();
```

### Custom HTTP Header Values

You can add HTTP headers to every request, for example a token for a proxy:

```csharp
config.AddCustomNetworkRequestHeaders(new Dictionary<string, string> {
  { "X-Token", "first token" }
});
```

You can also change them later. A header with the same name replaces the earlier one, and the value null takes it back:

```csharp
Countly.Instance.AddCustomNetworkRequestHeaders(new Dictionary<string, string> {
  { "X-Token", "next token" }
});
```

A WebGL build can only send them to a server that allows them (CORS).

### Request Compression

The SDK can compress large requests with gzip, which saves mobile data. It does this only when your server supports it (version 27.0.1 and later). The option is off by default:

```csharp
config.EnableRequestCompression();
```

The SDK learns from the answer with the SDK Behavior Settings whether the server supports this, so it does not compress while these updates are disabled.

### Backoff Mechanism

When the server needs 10 seconds or more for an answer, the SDK waits for a minute before it sends more stored requests, so that the server can recover. It keeps recording meanwhile. The mechanism is on by default. To turn it off, call:

```csharp
config.DisableBackoffMechanism();
```

After a request that failed, the SDK waits too, for 60 seconds by default, and then tries the same request again. It tries earlier when the app goes to the background or comes back. You can change this time, and how long a request waits for the server:

```csharp
config.SetFailedRequestCooldown(30)
  .SetRequestTimeoutDuration(20);
```

### Example Integrations

To look at our sample application, download the sample project from [GitHub repo](http://github.com/countly/countly-sdk-unity) and open the scene 'ExampleUsageScene.unity' in the folder 'Assets/Countly/Example/Scenes'. The script 'CountlyEntryPoint.cs' in the folder 'Assets/Countly/Example/Scripts' shows how most of the functionality can be used.

### Checking If the SDK Has Been Initialized

In case you would like to check if init has been called, you may use the following property:

```csharp
Countly.Instance.IsSDKInitialized;
```

### SDK Internal Limits

SDK does have configurable fields to manipulate the internal SDK value and key limits. If values or keys provided by the user, would exceed the limits, they would be truncated. These are the methods that let's you set limits. For further details please have a look [here](https://support.countly.com/hc/en-us/articles/9290669873305#sdk_internal_limits).

#### Key Length

**SetMaxKeyLength(int length) -** maximum size of all string keys. The default value is **128**.

```csharp
CountlyConfiguration configuration = new CountlyConfiguration(appKey, serverUrl)
  .SetMaxKeyLength(120);
```

#### Value Size

**SetMaxValueSize(int size) -** maximum size of all values in our key-value pairs. The default value is **256**.

```csharp
CountlyConfiguration configuration = new CountlyConfiguration(appKey, serverUrl)
  .SetMaxValueSize(240);
```

#### Picture URL Size

**SetMaxValueSizePicture(int size) -** maximum length of the URL of the user's picture. "SetMaxValueSize" does not change it. The default value is **4096**.

```csharp
config.SetMaxValueSizePicture(2048);
```

#### Segmentation Values

**SetMaxSegmentationValues(int values) -** maximum amount of custom (dev provided) segmentation in one event. The default value is **100**.

```csharp
CountlyConfiguration configuration = new CountlyConfiguration(appKey, serverUrl)
  .SetMaxSegmentationValues(35);
```

#### Breadcrumb Count

**SetMaxBreadcrumbCount(int amount)** - maximum amount of breadcrumbs. The default value is **100**.

```csharp
CountlyConfiguration configuration = new CountlyConfiguration(appKey, serverUrl)
  .SetMaxBreadcrumbCount(101);
```

#### Stack Trace Lines Per Thread

**SetMaxStackTraceLinesPerThread(int lines) -** limits how many stack trace lines would be recorded per thread. The default value is **30**.

```csharp
CountlyConfiguration configuration = new CountlyConfiguration(appKey, serverUrl)
  .SetMaxStackTraceLinesPerThread(32);
```

#### Stack Trace Line Length

**SetMaxStackTraceLineLength(int length) -** limits how many characters are allowed per stack trace line, and in the message of a crash. The default value is **200**.

```csharp
CountlyConfiguration configuration = new CountlyConfiguration(appKey, serverUrl)
  .SetMaxStackTraceLineLength(230);
```

### Custom Metrics

In certain situations, such as beginning a session or requesting remote config, the SDK sends device metrics. You have the flexibility to override the sent metrics, such as the operating system for a specific variant, or to provide your own custom metrics by using `SetMetricOverride`.

Example:

```csharp
// overriding default metrics
Dictionary<string, string> overridenMetrics = new Dictionary<string, string>();
overridenMetrics.Add("_os", "CustomOS");
configuration.SetMetricOverride(overridenMetrics);

// providing custom metrics
Dictionary<string, string> customMetric = new Dictionary<string, string>();
customMetric.Add("customMetric", "CustomValue");
configuration.SetMetricOverride(customMetric);
```

For more information about metric keys, you can refer [here](https://support.countly.com/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HABT18WWYQ2QYPZY3GHZBA9B) for a comprehensive list and descriptions of available metrics.

The SDK sends the metrics at the start of each session. You can also send them at any other time, for example after the player changed the language, so that the user profile on the server has the new values:

```csharp
Countly.Instance.RecordMetrics();

// with values that count only for this call
Countly.Instance.RecordMetrics(new Dictionary<string, string> { { "_locale", "de_DE" } });
```

While consent is required, this needs the "Sessions" consent.

### Setting Event Queue Threshold

In SDK configuration, you may limit the number of events that can be recorded internally by the system before they can all be sent together in one request. Example:

```csharp
CountlyConfiguration configuration = new CountlyConfiguration(appKey, serverUrl)
  .SetEventQueueSizeToSend(500);

Countly.Instance.Init(configuration);
```

Once the threshold limit is reached, the system groups all recorded events and sends them to the server.

The SDK never waits for more than 1,000 events.

### Setting Maximum Request Queue Size

When you initialize Countly, you can specify a value for the StoredRequestLimit flag. This flag limits the number of requests that can be stored in the request queue when the Countly server is unavailable or experiencing connection problems.

If the server is down, requests sent to it will be queued on the device. If the number of queued requests becomes excessive, it can cause problems with delivering the requests to the server, and can also take up valuable storage space on the device. To prevent this from happening, the StoredRequestLimit flag limits the number of requests that can be stored in the queue.

If the number of requests in the queue reaches the StoredRequestLimit limit, the oldest requests in the queue will be dropped, and the newest requests will take their place. This ensures that the queue doesn't become too large, and that the most recent requests are prioritized for delivery.

If you do not specify a value for the StoredRequestLimit flag, the default setting of 1,000 will be used.

```csharp
CountlyConfiguration configuration = new CountlyConfiguration(appKey, serverUrl)
  .SetMaxRequestQueueSize(500);
```

You can also drop the requests that could not be sent for a long time. This option takes the age in hours. By default, the SDK keeps every request:

```csharp
config.SetRequestDropAgeHours(72);
```

### Interacting with the Internal Request Queue

The SDK stores its requests and sends them one after the other. You can start sending them right away, also when the last one failed a short time ago:

```csharp
Countly.Instance.AttemptToSendStoredRequests();
```

During the pause after a slow answer of the server, the requests wait until it ends. See [Backoff Mechanism](../unity.md#backoff-mechanism).

To delete the events and requests that are not sent yet, call:

```csharp
Countly.Instance.FlushQueues();
```

Stored requests keep the app key they were recorded with. After a change of the app key, you can move them to the new app, or drop them:

```csharp
// set the current app key in every stored request
Countly.Instance.ReplaceAllAppKeysInQueueWithCurrentAppKey();

// remove the stored requests of other app keys
Countly.Instance.RemoveDifferentAppKeysFromQueue();
```

### Changing the Server URL and App Key

You can move the SDK to another server, or let it report to another app, after initialization:

```csharp
Countly.Instance.ChangeServerUrl("https://your.new.server.ly");
Countly.Instance.ChangeAppKey("NEW_APP_KEY");
```

After a change of the server URL, all stored and later requests go to the new server. The app key stays the same, so the new server must know it. An invalid URL is ignored.

Before a change of the app key, the SDK closes what belongs to the old app: it stops the running views, queues the recorded events and user profile changes, and ends the running session. Then it removes the remote config values of the old app, and begins a session for the new app if one was running. An empty key or the key in use is ignored.

Both changes are kept in memory only: the next initialization uses the server URL and the app key of the configuration.

### Extended Device ID Management

In most cases, [SetId](../unity.md#changing-device-id) is enough, as it automatically chooses whether to merge data or count a new user based on the current device ID type. If you need to control that behavior manually, you can use the following two methods directly.

> [!WARNING]
> **Performance risk.** Changing device id with server merging results in huge load on server as it is rewriting all the user history. This should be done only once per user.

**Changing Device ID with Server Merge**

In case your application authenticates users, you might want to change the ID to the one in your backend after he has logged in. This helps you identify a specific user with a specific ID on a device he logs in, and the same scenario can also be used in cases this user logs in using a different way (e.g another tablet, another mobile phone, or web). In this case, any data stored in your Countly server database associated with the current device ID will be transferred (merged) into the user profile with the device id you specified in the following method call:

```csharp
await Countly.Instance.Device.ChangeDeviceIdWithMerge("New Device Id");
```

**Changing Device ID without Server Merge**

You might want to track information about another separate user that starts using your app (changing apps account), or your app enters a state where you no longer can verify the identity of the current user (user logs out). In that case, you can change the current device ID to a new one without merging their data. You would call:

```csharp
await Countly.Instance.Device.ChangeDeviceIdWithoutMerge("New Device Id");
```

Doing it this way, will not merge the previously acquired data with the new id.
