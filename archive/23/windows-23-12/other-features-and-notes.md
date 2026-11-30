---
title: "Windows (23.12) > Other Features and Notes"
id: 27983325097241
url: https://support.countly.com/hc/en-us/articles/27983325097241-Windows-23-12
section: "SDK Archive"
edited_at: 2024-01-24T08:12:45Z
page: ../windows-23-12.md
---

## Other Features and Notes

### SDK Config Parameters Explained

To change the Configuration, update the values of parameters in the "`CountlyConfig` object. Here are the details of the optional parameters:

**developerProvidedDeviceId -** (Optional, string) Your Device ID. It is an optional parameter. **Example:** f16e5af2-8a2a-4f37-965d-qwer5678ui98.

**consentRequired-** (Optional, bool) This is useful during the app run when the user wants to opt-out of SDK features.

**sessionUpdateInterval -** (Optional, int) Sets the interval (in seconds) after which the application will automatically extend the session. The default value is **60** (seconds).

### SDK Internal Limits

SDK does have configurable fields to manipulate the internal SDK value and key limits. If values or keys provided by the user, would exceed the limits, they would be truncated. Here are the details of these configurable fields:

**MaxKeyLength -** (int) Maximum size of all string keys. The default value is **128**.

**MaxValueLength -** (int) Maximum size of all values in our key-value pairs. The default value is **256**.

**MaxSegmentationValues -** (int) Max amount of custom (dev provided) segmentation in one event. The default value is **256**.

**MaxStackTraceLinesPerThread -** (int) Limits how many stack trace lines would be recorded per thread. The default value is **30**.

**MaxStackTraceLineLength -** (int) Limits how many characters are allowed per stack trace line. The default value is **200**.

**MaxBreadcrumbCount -** (int)maximum amount of breadcrumbs. The default value is **100**.

### Backend Mode

Backend mode allows sending requests with minimal SDK overhead and with the ability to control to which device ID to attribute the recorded data on a per data point level.

This feature allows also a fine grain control over to which Countly app the data should be sent.

Backend mode is mainly intended for server/backend use cases.

When backend mode is enabled other SDK calls will be ignored.

When in backend mode, nothing is saved persistently and everything is stored only in memory.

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

##### Events

To record an event with backend mode this method should be called:

```
Countly.Instance.BackendMode().RecordEvent(string deviceId, string appKey, string eventKey, double? eventSum = null, int eventCount = 1, long? eventDuration = null, Segmentation segmentations = null, long timestamp = 0);
```

Here are some examples for recording event with the backend mode:

```csharp
BackendMode bm = Countly.Instance.BackendMode(); // for convenient calling
bm.RecordEvent("app1", "device1", "event1");
Segmentation segmentation = new Segmentation();
segmentation.Add("uid", "2873673");
long timestamp = 1702467348;
bm.RecordEvent("app2", "device2", "event2", 8.02, 2, 30, segmentation, timestamp);
bm.RecordEvent("app3", "device3", "event3", segmentations: segmentation
```

#### Configuring Backend Mode

When backend mode is enabled, the SDK will apply limits to request queue and to the event queue. Default limit for the maximum amount of entries that the request queue can hold is 1000. When exceding that count, the oldest request will be deleted.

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
