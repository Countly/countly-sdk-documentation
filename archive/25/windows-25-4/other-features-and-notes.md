---
title: "Windows (25.4) > Other Features and Notes"
id: 29588415869340
url: https://support.countly.com/hc/en-us/articles/29588415869340-Windows-25-4
section: "SDK Archive"
edited_at: 2026-08-14T06:14:48Z
page: ../windows-25-4.md
---

## Other Features and Notes

### SDK Config Parameters Explained

To change the Configuration, update the values of parameters in the "`CountlyConfig` object. Here are the details of the optional parameters:

**developerProvidedDeviceId -** (Optional, string) Your Device ID. It is an optional parameter. **Example:** f16e5af2-8a2a-4f37-965d-qwer5678ui98.

**consentRequired-** (Optional, bool) This is useful during the app run when the user wants to opt-out of SDK features.

**sessionUpdateInterval -** (Optional, int) Sets the interval (in seconds) after which the application will automatically extend the session. The default value is **60** (seconds).

**AddCustomNetworkRequestHeaders(IDictionary\<string, string> customHeaderValues) -** Adds custom header key/value pairs to each request.

**SetParamaterTamperingProtectionSalt(string paramaterTamperingProtectionSalt) -** Set parameter tampering protection salt.

### Example Integrations

[net35](https://github.com/Countly/countly-sdk-windows/tree/master/net35) solution contains 3 project that are implemented with Net Framework 3.5
- [CountlySample](https://github.com/Countly/countly-sdk-windows/tree/master/net35/CountlySample) project is a console application that covers most of the functionalities.
- [CountlySampleWindowsForm](https://github.com/Countly/countly-sdk-windows/tree/master/net35/CountlySampleWindowsForm) project is a Windows Form application that covers basic
functionalities.
- [CountlyTestBackendMode](https://github.com/Countly/countly-sdk-windows/tree/master/net35/CountlyTestBackendMode) project is a Windows Form application that covers events in
Backend Mode.

[net45](https://github.com/Countly/countly-sdk-windows/tree/master/net45) solution contains 6 project that are implemented with Net Framework 4.5
- [CountlySampleAspNet](https://github.com/Countly/countly-sdk-windows/tree/master/net45/CountlySampleAspNet) project is a AspNet application that covers basic functionalities.
- [CountlySampleAspNetMVC](https://github.com/Countly/countly-sdk-windows/tree/master/net45/CountlySampleAspNetMVC) project is a AspNet MVC application that covers basic
functionalities.
- [CountlySampleWPF](https://github.com/Countly/countly-sdk-windows/tree/master/net45/CountlySampleWPF) project is a WPF application that covers basic functionalities.
- [countlySampleConsole](https://github.com/Countly/countly-sdk-windows/tree/master/net45/countlySampleConsole) project is a console application that covers most of the functionalities.
- [CountlySampleWindowsForm](https://github.com/Countly/countly-sdk-windows/tree/master/net45/CountlySampleWIndowsForm) project is a Windows Form application that covers basic
functionalities.
- [CountlyTestBackendMode](https://github.com/Countly/countly-sdk-windows/tree/master/net45/CountlyTestBackendMode) project is a Windows Form application that covers events in
Backend Mode.

[netstd](https://github.com/Countly/countly-sdk-windows/tree/master/netstd) solution contains 5 project that are implemented with Net Standard 2.0
- [CountlySampleWPF](https://github.com/Countly/countly-sdk-windows/tree/master/netstd/CountlySampleWPF) project is a WPF application that covers basic functionalities.
- [CountlySampleUWP](https://github.com/Countly/countly-sdk-windows/tree/master/netstd/CountlySampleUWP) project is a UWP application that covers basic functionalities.
- [CountlyTestBackendMode](https://github.com/Countly/countly-sdk-windows/tree/master/netstd/CountlyTestBackendMode) project is a Windows Form application that covers events in
Backend Mode
- [MauiSampleApp](https://github.com/Countly/countly-sdk-windows/tree/master/netstd/MauiSampleApp) project is a MAUI application that covers basic functionalities.
- [MauiSampleAppNativeIntegrations](https://github.com/Countly/countly-sdk-windows/tree/master/netstd/MauiSampleAppNativeIntegrations) projects is a MAUI application demonstration of native crash reporting

### Forcing HTTP Post

The Windows SDK currently uses the POST method for all network requests by default. At this time, this behavior is not configurable.

### Custom HTTP Header Values

If you want to include custom header key/value pairs in each network request sent to the Countly server, you can use the AddCustomNetworkRequestHeaders method during configuration:

```csharp
Dictionary<string, string> customHeaderValues = new Dictionary<string, string>();
customHeaderValues.Add("foo", "bar");

config.AddCustomNetworkRequestHeaders(customHeaderValues);
```

### SDK Internal Limits

SDK does have configurable fields to manipulate the internal SDK value and key limits. If values or keys provided by the user, would exceed the limits, they would be truncated. [Here](https://support.countly.com/hc/en-us/articles/9290669873305#sdk_internal_limits) are the details of these configurable fields.

#### Key Length

**MaxKeyLength -** (int) Maximum size of all string keys. The default value is **128**.

```csharp
//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "YOUR_SERVER_URL";
cc.appKey = "YOUR_APP_KEY";
cc.MaxKeyLength = 128;

//initiate the SDK with your preferences
Countly.Instance.Init(cc);
```

#### Value Size

**MaxValueSize -** (int) Maximum size of all values in our key-value pairs. The default value is **256**.

```csharp
//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "YOUR_SERVER_URL";
cc.appKey = "YOUR_APP_KEY";
cc.MaxValueSize = 128;

//initiate the SDK with your preferences
Countly.Instance.Init(cc);
```

#### Segmentation Values

**MaxSegmentationValues -** (int) Max amount of custom (dev provided) segmentation in one event. The default value is **100**.

```csharp
//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "YOUR_SERVER_URL";
cc.appKey = "YOUR_APP_KEY";
cc.MaxSegmentationValues = 23;

//initiate the SDK with your preferences
Countly.Instance.Init(cc);
```

#### Breadcrumb Count

**MaxBreadcrumbCount -** (int)maximum amount of breadcrumbs. The default value is **100**.

```csharp
//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "YOUR_SERVER_URL";
cc.appKey = "YOUR_APP_KEY";
cc.MaxBreadcrumbCount = 50;

//initiate the SDK with your preferences
Countly.Instance.Init(cc);
```

#### Stack Trace Lines Per Thread

**MaxStackTraceLinesPerThread -** (int) Limits how many stack trace lines would be recorded per thread. The default value is **30**.

```csharp
//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "YOUR_SERVER_URL";
cc.appKey = "YOUR_APP_KEY";
cc.MaxStackTraceLinesPerThread = 10;

//initiate the SDK with your preferences
Countly.Instance.Init(cc);
```

#### Stack Trace Line Length

**MaxStackTraceLineLength -** (int) Limits how many characters are allowed per stack trace line. The default value is **200**.

```csharp
//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "YOUR_SERVER_URL";
cc.appKey = "YOUR_APP_KEY";
cc.MaxStackTraceLineLength = 128;

//initiate the SDK with your preferences
Countly.Instance.Init(cc);
```

### Custom Metrics

During some specific circumstances, like beginning a session or requesting remote config, the SDK is sending device metrics.

It is possible for you to either override the sent metrics (like the application version for some specific variant) or provide either your own custom metrics. If you are providing your own custom metrics, you would need your own custom plugin server-side which would interpret it appropriately. If there is no plugin to handle those custom values, they will be ignored.

```csharp
IDictionary<string, string> metricOverride = new Dictionary<string, string>();
metricOverride["SomeKey"] = "123";
metricOverride["_locale"] = "xx_yy";

//create the Countly init object 
CountlyConfig cc = new CountlyConfig(); 
cc.serverUrl = "http://YOUR_SERVER"; 
cc.appKey = "YOUR_APP_KEY";
cc.SetMetricOverride(metricOverride);

//initiate the SDK with your preferences 
Countly.Instance.Init(cc);
```

For more information on the specific metric keys used by Countly, check [here](https://support.count.ly/hc/en-us/articles/9290669873305#h_01HABT18WWYQ2QYPZY3GHZBA9B).

### Backend Mode

Backend mode allows sending requests with minimal SDK overhead and with the ability to control to which device ID to attribute the recorded data on a per data point level.

This feature allows also a fine grain control over to which Countly app the data should be sent.

Backend mode is mainly intended for server/backend use cases.

When backend mode is enabled other SDK calls will be ignored.

When in backend mode, nothing is saved persistently and everything is stored only in memory.

The backend mode does not have checksum ability.

#### Enabling Backend Mode

To enable backend mode you need to call "EnableBackendMode" :

```csharp
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "YOUR_SERVER_URL";
cc.appKey = "ONE_OF_YOUR_APP_KEYS";
cc.appVersion = "APP_VERSION";
cc.EnableBackendMode();
await Countly.Instance.Init(cc);
```

You would also provide the default appKey.

For more information on backend mode configuration options, check bellow.

#### Recording Data

For each call, deviceId parameter is mandatory and should be provided. appKey parameter is optional. However, if multi app recording is intended it should be provided.

If app key is not provided, it fallbacks to given app key while initializing.

##### Crash Reporting

To report a crash with backend mode this method should be called:

```csharp
Countly.Instance.BackendMode().RecordException(string deviceId, string error, string stackTrace = null, IList<string> breadcrumbs = null, IDictionary<string, object> customInfo = null, IDictionary<string, string> metrics = null, bool unhandled = false, string appKey = null, long timestamp = 0);
```

For this function to work, only error parameter is required.

Keep in mind that if you want to send data for a device ID or app key that differs from the ones given during the SDK initialization, you must provide them in the function. Here is a minimal call:

```csharp
Countly.Instance.BackendMode().RecordException(DEVICE_ID, "Exception");
```

Because there is a possibility to multi device recording, metrics also should be provided if metric recording is intended. Here is the supported metric keys:

```csharp
"_os", "_os_version", "_ram_total", "_ram_current", "_disk_total", "_disk_current", "_online", "_muted", "_resolution", "_app_version", "_manufacture", "_device", "_orientation", "_run"
```

Optional values:

- **stackTrace**: if not provided it will be not sent to the server

- **breadcrumbs**: if not provided it will be not sent to the server

- **customInfo**: custom segmentation of a crash, if not provided it will be not sent to the server. Supported values for the custom info are int, float, double, long, string and bool.

- **metrics**: if not provided it will be not sent to the server

- **unhandled**: if not provided it will be recorded as a handled crash. If unhandled crash reporting is intended true value should be passed to the parameter, ex. unhandled: true

- **timestamp**: if not provided, it will be set as current timestamp, ex. timestamp: 1703752478530

Here is a set of examples:

```csharp
// unhandled crash reporting with metrics
var metrics = new Dictionary<string, string>(){
  {"_os", "Windows"},
  {"_os_version", "Windows10NT"},
  {"_run", "5678"},
  {"_bat", "67"},
  {"_ram_total", "1024"},
};

Countly.Instance.BackendMode().RecordException(DEVICE_ID, "Exception", unhandled: true, metrics: metrics, appKey: APP_KEY);

// crash reporting with all params provided and custom segmentation
var customSegmentation = new Dictionary<string, string>(){
  {"level", 65},
  {"build_version", "45fA2022"},
  {"critical_point", -5.4E-79},
  {"timestamp", 1703752478530},
  {"done", true},
  {"percent", 0.67}
};
var stackTrace = ... // gather stack trace
var breadCrumbs = new List<string> { "Before Init", "After Init" };
  
Countly.Instance.BackendMode().RecordException(DEVICE_ID, "Exception", stackTrace, breadCrumbs, customSegmentation, metrics, appKey: APP_KEY);
  
// if needed you can also provide timestamp of the exception by adding timestamp to the call, if you do not provide it will be set as current timestamp
Countly.Instance.BackendMode().RecordException(DEVICE_ID, "Exception", appKey: APP_KEY, timestamp: 1703752478530);
```

##### Events

To record an event with backend mode this method should be called:

```csharp
Countly.Instance.BackendMode().RecordEvent(string deviceId, string eventKey, Segmentation segmentations = null, int count = 1, double? sum = null, long? duration = null, string appKey = null, long timestamp = 0);
```

Here are some examples for recording event with the backend mode:

```csharp
BackendMode bm = Countly.Instance.BackendMode(); // for convenient calling
bm.RecordEvent("device1", "event1", appKey: "app1");
Segmentation segmentation = new Segmentation();
segmentation.Add("uid", "2873673");
long timestamp = 1702467348;
bm.RecordEvent("device2", "event2", segmentation, 2, 8.02, 30, "app2", timestamp);
bm.RecordEvent("device3", "event3", segmentation, appKey: "app3"); // timestamp will be set as current timestamp
```

##### Sessions

Also sessions can be tracked with the Backend Mode. There are "BeginSession", "UpdateSession" and "EndSession" methods.

**Begin Session**

```csharp
Countly.Instance.BackendMode().BeginSession(string deviceId, string appKey = null, IDictionary<string, string> metrics = null, IDictionary<string, string> location = null, long timestamp = 0);
```

If no metrics are provided for the BeginSession, it fallbacks to internal metrics collected from the current device.

Location can be also tracked with providing location parameter of the function. A device's location information can only be tracked with BeginSession call in backend mode.

If language and country information would like to be tracked, _locale metric must be provided with the BeginSession method.

Here are examples about BeginSession method.

```csharp
// minimal call to the BeginSession, this fallbacks to internal metrics and app key
Countly.Instance.BackendMode().BeginSession(DEVICE_ID);

// With custom metrics, location and custom timestamp (timestamp is optional, if not provided, it will be set as current)
var metrics = new Dictionary<string, string>(){
  {"_os", "Windows"},
  {"_os_version", "Windows10NT"},
  {"_locale", "en-US"},
  {"_resolution", "256x256"},
  {"_device", "ETab 4"},
  {"_carrier", "X-mobile"},
  {"_app_version", "1.0"},
};

var location = new Dictionary<string, string>(){
  {"location", "-0.3720234014105792,-159.99741809049596"},
  {"ip", "1.1.1.1"},
  {"city", "New York"},
  {"country_code", "DEU"} // iso country code
};
Countly.Instance.BackendMode().BeginSession(DEVICE_ID, APP_KEY, metrics, location, 1703752478530);
```

**Update Session**

Duration is in seconds and required to call update session method.

```csharp
Countly.Instance.BackendMode().UpdateSession(string deviceId, int duration, string appKey = null, long timestamp = 0);
```

Here are examples about UpdateSession method.

```csharp
// minimal call to the UpdateSession, this fallbacks to internal metrics and app key
Countly.Instance.BackendMode().UpdateSession(DEVICE_ID, 60);

// with custom timestamp
Countly.Instance.BackendMode().UpdateSession(DEVICE_ID, 45, APP_KEY, 1703752478530);
```

**End Session**

Duration is in seconds and required. If it is negative, it will be not sent

```csharp
Countly.Instance.BackendMode().EndSession(string deviceId, int duration, string appKey = null, long timestamp = 0);
```

Here are examples about EndSession method.

```csharp
// minimal call to the EndSession, this fallbacks to internal metrics and app key
Countly.Instance.BackendMode().EndSession(DEVICE_ID, -1);

// with custom timestamp and duration
Countly.Instance.BackendMode().EndSession(DEVICE_ID, 45, APP_KEY, 1703752478530);
```

##### View Tracking

The Windows SDK backend mode provides manual reporting of views. There is no automatic handling of views internally.

The SDK provides two functions; StartView and StopView

**Start View**

```csharp
Countly.Instance.BackendMode().StartView(string deviceId, string name, Segmentation segmentations = null, string segment = null, string appKey = null, bool firstView = false, long timestamp = 0);
```

name and segment parameters are required. They should not be empty or null.

Segment is platform for devices or domain for websites.

If a view is first view in the session or in the design of your flow, firstView parameter must be provided as true. Default is false.

Here are examples about StartView method.

```csharp
// minimal call to the StartView
Countly.Instance.BackendMode().StartView(DEVICE_ID, "Login", segment: "Desktop");

Segmentation segmentation = new Segmentation();
segmentation.Add("email", "test@test.test");
segmentation.Add("campaign_user", "true");

// with segmentation, firstView and timestamp
Countly.Instance.BackendMode().StartView(DEVICE_ID, "Login", segmentation, "Desktop", APP_KEY, true, 1703752478530);
```

**Stop View**

```csharp
Countly.Instance.BackendMode().StopView(string deviceId, string name, long duration, Segmentation segmentations = null, string segment = null, string appKey = null, long timestamp = 0);
```

name, segment and duration parameters are required. They should not be empty or null.

Segment is platform for devices or domain for websites.

Duration in seconds and cannot be less then 0

Here are examples about StopView method.

```csharp
// minimal call to the StopView
Countly.Instance.BackendMode().StopView(DEVICE_ID, "Logout", 34, segment: "Android");

Segmentation segmentation = new Segmentation();
segmentation.Add("last_seen", "1994-11-05T13:15:30Z");
segmentation.Add("campaign_user", "false");

// with segmentation and timestamp
Countly.Instance.BackendMode().StopView(DEVICE_ID, "Logout", 56, segmentation, "Gear", APP_KEY, 1703752478530);
```

##### Device ID Management

It is possible manage device ids with the Windows SDK backend mode.

**Change Device ID With Merge**

```csharp
Countly.Instance.BackendMode().ChangeDeviceIdWithMerge(string newDeviceId, string oldDeviceId, string appKey = null, long timestamp = 0);
```

newDeviceId is required, should not be empty or null

Here are examples about ChangeDeviceIdWithMerge method.

```csharp
// minimal call to the ChangeDeviceIdWithMerge, this fallbacks to internal app key
Countly.Instance.BackendMode().ChangeDeviceIdWithMerge(NEW_ID, OLD_ID);

// with custom timestamp
Countly.Instance.BackendMode().ChangeDeviceIdWithMerge(NEW_ID, OLD_ID, APP_KEY, 1703752478530);
```

##### User Profiles

It is possible manage user properties and custom details with the Windows SDK backend mode.

```csharp
Countly.Instance.BackendMode().RecordUserProperties(string deviceId, IDictionary<string, object> userProperties, string appKey = null, long timestamp = 0);
```

userProperties are required and should not be empty. Current supported data types for the values are: string, int, long, double, float and bool

Here is the supported predefined keys for user properties. Other than these keys, everything will be a custom property.

```csharp
"name", "username", "email", "organization", "phone", "gender", "byear", "picture"
```

To set the picture correctly, only URL of the picture should be provided

Here are examples about RecordUserProperties method.

```csharp
// minimal call to the RecordUserProperties, this fallbacks to internal app key
var userProperties = new Dictionary<string, object>(){
   {"name", "John"},
   {"username", "Dohn"},
   {"organization", "Fohn"},
   {"email", "johnjohn@john.jo"},
   {"phone", "+123456789"},
   {"gender", "Unkown"},
   {"byear", 1969},
   {"picture", "http://someurl.png"}
};
Countly.Instance.BackendMode().RecordUserProperties(DEVICE_ID, userProperties);

// with custom timestamp and custom properties
userProperties["int"] = 5;
userProperties["long"] = 1044151383000;
userProperties["float"] = 56.45678;
userProperties["string"] = "value";
userProperties["double"] = -5.4E-79;
userProperties["invalid"] = new List<string>(); // this will be eliminated
userProperties["action"] = "{$push: \"black\"}";
userProperties["nullable"] = null; // this will be eliminated
userProperties["marks"] = "{$inc: 1}";
userProperties["point"] = "{$mul: 1.89}"
userProperties["gpa"] = "{$min: 1.89}"
userProperties["gpa"] = "{$max: 1.89}"
userProperties["name"] = "{$setOnce: \"Name\"}"
userProperties["permissions"] = "{$pull: [\"Create\", \"Update\"]}"
userProperties["langs"] = "{$push: [\"Python\", \"Ruby\", \"Ruby\"]}" // this will create two 'Ruby' entry
userProperties["langs"] = "{$addToSet: [\"Python\", \"Python\"]}" // this will create only one 'Python' entry

Countly.Instance.BackendMode().RecordUserProperties(DEVICE_ID, userProperties, APP_KEY, 1703752478530);
```

You may also perform certain manipulations to your custom property values, such as incrementing the current value on a server by a certain amount or storing an array of values under the same property.

The keys for predefined modification operations are as follows:

| Key | Description | Example Usage |
|---|---|---|
| $inc | increment value by provided value | `props["age"] = "{$inc: 5}"` |
| $mul | multiply value by the provided value | `props["point"] = "{$mul: 1.89}"` |
| $min | sets minimum value between given and existing | `props["gpa"] = "{$min: 1.89}"` |
| $max | sets maximum value between given and existing | `props["gpa"] = "{$max: 1.89}"` |
| $setOnce | set value if it does not exist | `props["name"] = "{$setOnce: \"Name\"}"` |
| $pull | remove values from an array prop | `props["permissions"] = "{$pull: [\"Create\", \"Update\"]}"` |
| $push | insert values to an array prop, same values can be added | `props["langs"] = "{$push: [\"Python\", \"Ruby\"]}"` |
| $addToSet | insert values to an array of unique values, same values are ignored | `props["langs"] = "{$addToSet: [\"Python\", \"Python\"]}"` |

##### Direct Requests

The Windows SDK has ability to send direct/custom requests to the server.

```csharp
Countly.Instance.BackendMode().RecordDirectRequest(string deviceId, IDictionary<string, string> paramaters, string appKey = null, long timestamp = 0);
```

Parameters should not be empty

Here are examples about RecordDirectRequest method.

The internal keys are not overridden by the given key values.

```csharp
// minimal call to the RecordDirectRequest, this fallbacks to internal app key
var parameters = new Dictionary<string, string>(){
   {"begin_session", "1"},
   {"metrics", ... }, // metrics to provide
   {"location", "-0.3720234014105792,-159.99741809049596" },
   {"sdk_custom_version", "25.4.0:04"},
   {"user_id", "123456789"},
   {"onesignal_id", "..."}
};
Countly.Instance.BackendMode().RecordDirectRequest(DEVICE_ID, parameters);

// with custom timestamp
Countly.Instance.BackendMode().RecordDirectRequest(DEVICE_ID, parameters, APP_KEY, 1703752478530);
```

#### Configuring Backend Mode

When backend mode is enabled, the SDK will apply limits to request queue and to the event queue. Default limit for the maximum amount of entries that the request queue can hold is 1000. When exceeding that count, the oldest request will be deleted.

Events are sent periodically (every 60 seconds we would try to send all stored events), and a subsection of events can be sent based on different triggers.

For a single device ID the default "sending" threshold is 10 events.

For all events targeted for a single app, the default "sending" threshold is 1000 events.

For all stored events for a target countly server the default "sending" threshold is 10000.

These limits can be changed with these additional config calls:

```csharp
cc.SetMaxRequestQueueSize(1000); // sets request queue max size as 1000
cc.SetEventQueueSizeToSend(100); // sets event queue size per device
cc.SetBackendModeAppEQSizeToSend(1000): // sets event queue size per app
cc.SetBackendModeServerEQSizeToSend(10000): // sets event queue size for server
```

### Automatic Crash Handling Recommendations

#### .NET MAUI Applications

On .NET MAUI applications, when an uncaught exception happens, the `AppDomain.UnhandledException` event occurs. As it is a cross-platform framework, this affects each platform you target differently, and each one should be handled manually.

Subscriptions to the uncaught exception events should be placed after the SDK initialization.

To catch unhandled exceptions, subscribe to the AppDomain.UnhandledException event is needed:

```csharp
AppDomain.CurrentDomain.UnhandledException += async (sender, args) => {
  var exception = (Exception)args.ExceptionObject;
  await Countly.RecordException(exception.Message, exception.StackTrace, null, true); 
};
```

It is also suggested to subscribe to TaskScheduler.UnobservedTaskException event:

```csharp
TaskScheduler.UnobservedTaskException += async (sender, args) => {
  await Countly.RecordException(args.Exception.Message, args.Exception.StackTrace, null, true); 
};
```

However, some platforms need additional tweaks to handle uncaught exceptions

For Android applications:

```csharp
Android.Runtime.AndroidEnvironment.UnhandledExceptionRaiser += async (sender, args) => {
  args.Handled = true;
  await Countly.RecordException(args.Exception.Message, args.Exception.StackTrace, null, true); 
};
```

For iOS/MacCatalyst applications:

This is already handled via `AppDomain.CurrentDomain.UnhandledException` but setting exception mode to UnwindNativeCode is required to catch exceptions correctly on iOS/MacCatalyst.

```csharp
ObjCRuntime.Runtime.MarshalManagedException += async (_, args) => {
  args.ExceptionMode = ObjCRuntime.MarshalManagedExceptionMode.UnwindNativeCode;
};
```

If other platforms are used rather than the above ones, please make sure you correctly handle uncaught exceptions for them.

You can check a sample implementation from our Windows SDK [GitHub](https://github.com/Countly/countly-sdk-windows/tree/master/netstd/MauiSampleApp) page.

### Extended Device ID Management

In case your application authenticates users, you might want to change the ID to the one in your backend after he has logged in. This helps you identify a specific user with a specific ID on a device he logs in, and the same scenario can also be used in cases this user logs in using a different way (e.g another tablet, another mobile phone, or web). In this case, any data stored in your Countly server database associated with the current device ID will be transferred (merged) into the user profile with the device id you specified in the following method call:

```csharp
Countly.Instance.ChangeDeviceId("new-device-id", true);
```

You might want to track information about another separate user that starts using your app (changing apps account), or your app enters a state where you no longer can verify the identity of the current user (user logs out). In that case, you can change the current device ID to a new one without merging their data. You would call:

```csharp
Countly.Instance.ChangeDeviceId("new-device-id", false);
```

Doing it this way, will not merge the previously acquired data with the new id.

> [!WARNING]
> If the device ID is changed without merging and consent was enabled, all previously given consent will be removed. This means that all features will cease to function until new consent has been given again for that new device ID.

Do note that every time you change your deviceId without a merge, it will be interpreted as a new user. Therefore implementing id management in a bad way could inflate the users count by quite a lot.
