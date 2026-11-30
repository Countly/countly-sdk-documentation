---
title: "React Native (Bridge) (23.02.X) > Application Performance Monitoring"
id: 23707508848025
url: https://support.countly.com/hc/en-us/articles/23707508848025-React-Native-Bridge-23-02-X
section: "SDK Archive"
edited_at: 2023-10-05T16:46:11Z
page: ../react-native-bridge-23-02-x.md
---

## Application Performance Monitoring

The Performance Monitoring feature allows you to analyze your application's performance on various aspects. For more details, please review the [Performance Monitoring documentation](https://support.count.ly/hc/en-us/articles/900000819806-Performance-monitoring).

Here is how you can utilize the Performance Monitoring feature in your apps:

First, you need to enable the Performance Monitoring feature:

```javascript
const countlyConfig = new CountlyConfig("https://try.count.ly", "YOUR_APP_KEY");
// ...
countlyConfig.enableApm(); // Enable APM features.
await Countly.initWithConfig(countlyConfig); // Initialize the countly SDK with config.
```

With this, the Countly SDK will start measuring some performance traces automatically, including app foreground time, app background time. Additionally, custom traces and network traces can be manually recorded.

### App Start Time

For the app start time to be recorded, you need to call the `appLoadingFinished` method. Make sure this method is called after `initWithConfig`.

```javascript
const countlyConfig = new CountlyConfig("https://try.count.ly", "YOUR_APP_KEY");
// ...
await Countly.initWithConfig(countlyConfig); // Initialize the countly SDK with config.
Countly.appLoadingFinished(); // Call the appLoadingFinished method
```

This calculates and records the app launch time for performance monitoring. It should be called when the app is loaded and it successfully displayed its first user-facing view. E.g. `componentDidMount:` method or wherever is suitable for the app's flow. The time passed since the app has started to launch will be automatically calculated and recorded for performance monitoring. Note that the app launch time can be recorded only once per app launch. So, the second and following calls to this method will be ignored.

### Custom trace

You may also measure any operation you want and record it using custom traces. First, you need to start a trace by using the `startTrace(traceKey)` method:

```
Countly.startTrace(traceKey);
```

Then you may end it using the `endTrace(traceKey, customMetric)`method, optionally passing any metrics as key-value pairs:

```
String traceKey = "Trace Key";
Map<String, int> customMetric = {
  "ABC": 1233,
  "C44C": 1337
};
Countly.endTrace(traceKey, customMetric);
```

The duration of the custom trace will be automatically calculated upon ending.

Trace names should be non-zero length valid strings. Trying to start a custom trace with the already started name will have no effect. Trying to end a custom trace with already ended (or not yet started) name will have no effect.

You may also cancel any custom trace you started using the `cancelTrace(traceKey)`method:

```
Countly.cancelTrace(traceKey);
```

Additionally, if you need you may cancel **all** custom traces you started, using the `clearAllTraces()`method:

```
Countly.clearAllTraces(traceKey);
```

### Network trace

You may record manual network traces using the `recordNetworkTrace(networkTraceKey, responseCode, requestPayloadSize, responsePayloadSize, startTime, endTime)` method.

A network trace is a collection of measured information about a network request. When a network request is completed, a network trace can be recorded manually to be analyzed via Performance Monitoring later using the following parameters:

- `networkTraceKey`: A non-zero length valid string - `responseCode`: HTTP status code of the received response - `requestPayloadSize`: Size of the request's payload in bytes - `responsePayloadSize`: Size of the received response's payload in bytes - `startTime`: UNIX timestamp in milliseconds for the starting time of the request - `endTime`: UNIX timestamp in milliseconds for the ending time of the request

```
Countly.recordNetworkTrace(networkTraceKey, responseCode, requestPayloadSize, responsePayloadSize, startTime, endTime);
```
