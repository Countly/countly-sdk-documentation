---
title: "React Native (Bridge) (25.4) > Application Performance Monitoring"
id: 27234449361436
url: https://support.countly.com/hc/en-us/articles/27234449361436-React-Native-Bridge-25-4
section: "SDK Archive"
edited_at: 2026-11-03T19:15:26Z
page: ../react-native-bridge-25-4.md
---

## Application Performance Monitoring

The Performance Monitoring feature allows you to analyze your application's performance on various aspects. For more details, please review the [Performance Monitoring documentation](https://support.count.ly/hc/en-us/articles/4734457847705-Performance).

The SDK provides manual and automatic mechanisms for Application Performance Monitoring (APM). All of the automatic mechanisms are disabled by default and to start using them you would first need to enable them and give the required consent if it was required:

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
// ...
// this interface exposes the available APM features and their modifications.
countlyConfig.apm.enableAppStartTimeTracking();
countlyConfig.apm.enableForegroundBackgroundTracking();
```

### Custom Traces

You may measure any operation you want and record it using custom traces. First, you need to start a trace by using the `startTrace(traceKey)` method:

```javascript
Countly.startTrace(traceKey);
```

Then you may end it using the `endTrace(traceKey, customMetric)`method, optionally passing any metrics as key-value pairs:

```javascript
const traceKey = "Trace Key";
const customMetric = {
  "ABC": 1233,
  "C44C": 1337
};
Countly.endTrace(traceKey, customMetric);
```

The duration of the custom trace will be automatically calculated upon ending.

Trace names should be non-zero length valid strings, and custom metric values can only be numbers. Trying to start a custom trace with the already started name will have no effect. Trying to end a custom trace with already ended (or not yet started) name will have no effect.

You may also cancel any custom trace you started using the `cancelTrace(traceKey)`method:

```javascript
Countly.cancelTrace(traceKey);
```

Additionally, if you need you may cancel **all** custom traces you started, using the `clearAllTraces()`method:

```javascript
Countly.clearAllTraces();
```

### Network Traces

You may record manual network traces using the `recordNetworkTrace(networkTraceKey, responseCode, requestPayloadSize, responsePayloadSize, startTime, endTime)` method.

A network trace is a collection of measured information about a network request. When a network request is completed, a network trace can be recorded manually to be analyzed via Performance Monitoring later using the following parameters:

- `networkTraceKey`: A non-zero length valid string - `responseCode`: HTTP status code of the received response - `requestPayloadSize`: Size of the request's payload in bytes - `responsePayloadSize`: Size of the received response's payload in bytes - `startTime`: UNIX timestamp in milliseconds for the starting time of the request - `endTime`: UNIX timestamp in milliseconds for the ending time of the request

```javascript
Countly.recordNetworkTrace(networkTraceKey, responseCode, requestPayloadSize, responsePayloadSize, startTime, endTime);
```

### Automatic Device Traces

SDK can automatically track the app start time for you. Tracking of app start time is disabled by default and must be explicitly enabled by the developer during init.

For tracking app start time automatically you will need to enable it in SDK init config:

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");

// enable it here separately with 'apm' interface.
countlyConfig.apm.enableAppStartTimeTracking();
```

This calculates and records the app launch time for performance monitoring.

If you want to determine when the end time for this calculation should be you will have to enable the usage of manual triggers together with enableAppStartTimeTracking during init:

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");

// enable it here separately with 'apm' interface.
countlyConfig.apm.enableAppStartTimeTracking().enableManualAppLoadedTrigger();
```

Now you can call Countly.appLoadingFinished() any time after SDK initialization ( E.g. `componentDidMount` method) to record that moment as the end of app launch time. The starting time of the app load will be automatically calculated and recorded. Note that the app launch time can be recorded only once per app launch. So, the second and following calls to this method will be ignored.

If you also want to manipulate the app launch starting time instead of using the SDK calculated value then you will need to call a third method on the config object with the timestamp (in milliseconds) of that time you want:

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");

// generate the timestamp you want (or you can directly pass a ts)
let ts = Date.now() - 500; // 500 ms before now

// this would also work with manual trigger
countlyConfig.apm.enableAppStartTimeTracking().setAppStartTimestampOverride(ts);
```

### App Time in Background / Foreground

Lastly if you want to enable the SDK to record the time an app is in foreground or background automatically you would need to enable this option during init:

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");

// enable it here separately with 'apm' interface.
countlyConfig.apm.enableForegroundBackgroundTracking();
```
