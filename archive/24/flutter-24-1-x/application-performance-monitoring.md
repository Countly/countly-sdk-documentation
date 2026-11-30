---
title: "Flutter (24.1.X) > Application Performance Monitoring"
id: 30854942150937
url: https://support.countly.com/hc/en-us/articles/30854942150937-Flutter-24-1-X
section: "SDK Archive"
edited_at: 2024-04-05T13:51:37Z
page: ../flutter-24-1-x.md
---

## Application Performance Monitoring

The SDK provides manual and automatic mechanisms for Application Performance Monitoring (APM). All of the automatic mechanisms are disabled by default and to start using them you would first need to enable them and give the required consent if it was required:

```javascript
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);

// this interface exposes the available APM features and their modifications.
config.apm.
```

While using APM calls, you have the ability to provide trace keys by which you can track those parameters in your dashboard.

### Custom Traces

Currently, you can use custom traces to record the duration of application processes. At the end of them, you can also provide any additionally gathered data.

The trace key uniquely identifies the thing you are tracking and the same name will be shown in the dashboard. The SDK does not support tracking multiple events with the same key.

To start a custom trace, use:

```javascript
Countly.startTrace(traceKey);
```

To end a custom trace, use:

```javascript
String traceKey = "Trace Key";
Map<String, int> customMetric = {
  "ABC": 1233,
  "C44C": 1337
};
Countly.endTrace(traceKey, customMetric);
```

In this sample, a Map of integer values is provided when ending a trace. Those will be added to that trace in the dashboard.

### Network Traces

You can use the APM to track your requests. You would record the required info for your selected approach of making network requests and then call this after your network request is done:

```javascript
Countly.recordNetworkTrace(networkTraceKey, responseCode, requestPayloadSize, responsePayloadSize, startTime, endTime);
```

`networkTraceKey` is a unique identifier of the API endpoint you are targeting or just the url you are targeting, all params should be stripped. You would also provide the received response code, sent payload size in bytes, received payload size in bytes, request start time timestamp in milliseconds, and request end finish timestamp in milliseconds.

### Automatic Device Traces

There are a couple of performance metrics the SDK can gather for you automatically. These are:

- App Start Time
- App Background and Foreground time

Tracking of these metrics are disabled by default and must be explicitly enabled by the developer during init.

For tracking app start time automatically you will need to enable it in SDK init config:

```javascript
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);

// enable it here separately with 'apm' interface.
config.apm.enableAppStartTimeTracking();
```

This calculates and records the app launch time for performance monitoring.

If you want to determine when the end time for this calculation should be you, will have to enable the usage of manual triggers together with `enableAppStartTimeTracking` during init:

```javascript
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);

// enable it here separately with 'apm' interface.
config.apm.enableAppStartTimeTracking().enableManualAppLoadedTrigger();
```

Now you can call `Countly.appLoadingFinished()` any time after SDK initialization to record that moment as the end of app launch time. The starting time of the app load will be automatically calculated and recorded. Note that the app launch time can be recorded only once per app launch. So, the second and following calls to this method will be ignored.

If you also want to manipulate the app launch starting time instead of using the SDK calculated value then you will need to call a third method on the config object with the timestamp (in milliseconds) of that time you want:

```javascript
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);

// generate the timestamp you want (or you can directly pass a ts)
int ts = DateTime.now().millisecondsSinceEpoch - 500; // 500 ms ago as an example

// this would also work with manual trigger
config.apm.enableAppStartTimeTracking().setAppStartTimestampOverride(ts);
```

Lastly if you want to enable the SDK to record the time an app is in foreground or background automatically you would need to enable this option during init:

```javascript
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);

// enable it here separately with 'apm' interface.
config.apm.enableForegroundBackgroundTracking();
```
