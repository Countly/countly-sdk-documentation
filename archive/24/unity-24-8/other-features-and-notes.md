---
title: "Unity (24.8) > Other Features and Notes"
id: 32872509785116
url: https://support.countly.com/hc/en-us/articles/32872509785116-Unity-24-8
section: "SDK Archive"
edited_at: 2026-12-27T20:14:43Z
page: ../unity-24-8.md
---

## Other Features and Notes

### SDK Config Parameters Explained

To change the Configuration, update the values of parameters in the "**CountlyConfiguration"** object. These are the methods that lets you set values in your "**CountlyConfiguration**" object:

**SetDeviceId(string deviceId)** - your Device ID. It is an optional parameter. **Example:** f16e5af2-8a2a-4f37-965d-qwer5678ui98.

**SetParameterTamperingProtectionSalt(string salt)** - used to prevent parameter tampering. The default value is **NULL**.

**EnableForcedHttpPost()** - when enabled, all requests made to the Countly server will be done using HTTP POST. Otherwise, the SDK sends all requests using the HTTP GET method. In some cases, if the data to be sent exceeds the 1800-character limit, the SDK uses the POST method.The default value is **false**

**SetRequiresConsent(bool enable)** - this is useful during the app run when the user wants to opt-out of SDK features.

**EnableLogging()** - this parameter is useful when you are debugging your application. When set to **true**, it basically turns on Logging.

**SetUpdateSessionTimerDelay(int duration)** - sets the interval (in seconds) after which the application will automatically extend the session, providing the manual session is disabled. This interval is also used to process requests in the queue. The default value is **60** (seconds).

**SetEventQueueSizeToSend(int threshold)** - sets a threshold value that limits the number of events that can be recorded internally by the system before they can all be sent together in one request. Once the threshold limit is reached, the system groups all recorded events and sends them to the server. The default value is **100.**

**SetMaxRequestQueueSize(int limit)** - sets a threshold value that limits the number of requests that can be stored internally by the system. The system processes these requests after every session duration interval has passed. The default value is **1000.**

**SetNotificationMode(TestMode mode)** - when **None**, the SDK disables Push Notifications for the device. Use an **iOS Test Token** or an **Android Test Token** for testing purposes, and in production use a **Production Token.** The SDK uses the supplied mode for sending Push Notifications. The default value is **None.**

**DisableAutomaticCrashReporting()** - turns off Automatic Crash Reporting. When **enabled**, the SDK will catch exceptions and automatically report them to the Countly server. It's enabled by default.

**SetUserProperties(Dictionary\<string, object> userProperties)** - sets user properties (custom or predefined) that will be sent to the server as soon as possible after initialization. See the [User Profiles](../unity-24-8.md#setting-user-properties) section for the list of predefined keys.

**DisableAutoSendUserPropertiesOnSessions()** - by default, recorded user properties are automatically sent together with session requests. Call this to disable that behavior; user properties will then only be sent when you call `Countly.Instance.UserProfile.Save()` or when another request flushes them. The default value is **enabled**.

### Example Integrations

To look at our sample application, download the sample project from [GitHub repo](http://github.com/countly/countly-sdk-unity) and open the 'EntryPoint.unity' scene. 'EntryPoint.unity' located in 'Example' folder under Assets. There is also 'CountlyEntryPoint.cs' script in Example folder, and this script shows how most of the functionality can be used.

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

**SetMaxStackTraceLineLength(int length) -** limits how many characters are allowed per stack trace line. The default value is **200**.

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

### Setting Event Queue Threshold

In SDK configuration, you may limit the number of events that can be recorded internally by the system before they can all be sent together in one request. Example:

```csharp
CountlyConfiguration configuration = new CountlyConfiguration(appKey, serverUrl)
  .SetEventQueueSizeToSend(1222);

Countly.Instance.Init(configuration);
```

Once the threshold limit is reached, the system groups all recorded events and sends them to the server.

### Setting Maximum Request Queue Size

When you initialize Countly, you can specify a value for the StoredRequestLimit flag. This flag limits the number of requests that can be stored in the request queue when the Countly server is unavailable or experiencing connection problems.

If the server is down, requests sent to it will be queued on the device. If the number of queued requests becomes excessive, it can cause problems with delivering the requests to the server, and can also take up valuable storage space on the device. To prevent this from happening, the StoredRequestLimit flag limits the number of requests that can be stored in the queue.

If the number of requests in the queue reaches the StoredRequestLimit limit, the oldest requests in the queue will be dropped, and the newest requests will take their place. This ensures that the queue doesn't become too large, and that the most recent requests are prioritized for delivery.

If you do not specify a value for the StoredRequestLimit flag, the default setting of 1,000 will be used.

```csharp
CountlyConfiguration configuration = new CountlyConfiguration(appKey, serverUrl)
  .SetMaxRequestQueueSize(500);
```

### Extended Device ID Management

In most cases, [SetId](../unity-24-8.md#changing-device-id) is enough, as it automatically chooses whether to merge data or count a new user based on the current device ID type. If you need to control that behavior manually, you can use the following two methods directly.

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
