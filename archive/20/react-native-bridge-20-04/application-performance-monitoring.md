---
title: "React Native (Bridge) (20.04) > Application Performance Monitoring"
id: 900003765726
url: https://support.countly.com/hc/en-us/articles/900003765726-React-Native-Bridge-20-04
section: "SDK Archive"
edited_at: 2026-05-19T16:00:54Z
page: ../react-native-bridge-20-04.md
---

## Application Performance Monitoring

> [!NOTE]
> **Minimum Countly SDK Version**
>
> This feature is only supported by the minimum SDK version 20.04.7.

Performance Monitoring feature allows you to analyze your application's performance on various aspects. For more details please see [Performance Monitoring documentation](https://support.count.ly/hc/en-us/articles/900000819806-Performance-monitoring).

Here is how you can utilize Performance Monitoring feature in your apps:

First, you need to enable Performance Monitoring feature::

```
Countly.enableApm(); // Enable APM features.
```

With this, Countly SDK will start measuring some performance traces automatically. Those include app foreground time, app background time. Additionally, custom traces and network traces can be manually recorded.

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

The duration of the custom trace will be automatically calculated on ending. Trace names should be non-zero length valid strings. Trying to start a custom trace with the already started name will have no effect. Trying to end a custom trace with already ended (or not yet started) name will have no effect.

You may also cancel any custom trace you started, using `cancelTrace(traceKey)`method:

```
Countly.cancelTrace(traceKey);
```

Additionally, if you need you may cancel all custom traces you started, using `clearAllTraces()`method:

```
Countly.clearAllTraces(traceKey);
```

### Network trace

You may record manual network traces using the`recordNetworkTrace(networkTraceKey, responseCode, requestPayloadSize, responsePayloadSize, startTime, endTime)` method.

A network trace is a collection of measured information about a network request.
When a network request is completed, a network trace can be recorded manually to be analyzed in the Performance Monitoring feature later with the following parameters:

- `networkTraceKey`: A non-zero length valid string
- `responseCode`: HTTP status code of the received response
- `requestPayloadSize`: Size of the request's payload in bytes
- `responsePayloadSize`: Size of the received response's payload in bytes
- `startTime`: UNIX time stamp in milliseconds for the starting time of the request
- `endTime`: UNIX time stamp in milliseconds for the ending time of the request

```
Countly.recordNetworkTrace(networkTraceKey, responseCode, requestPayloadSize, responsePayloadSize, startTime, endTime);
```
