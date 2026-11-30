---
title: "Flutter (23.12) > Application Performance Monitoring"
id: 28073407851289
url: https://support.countly.com/hc/en-us/articles/28073407851289-Flutter-23-12
section: "SDK Archive"
edited_at: 2025-12-16T11:04:03Z
page: ../flutter-23-12.md
---

## Application Performance Monitoring

This SDK provides a few mechanisms for APM. To start using them you would first need to enable this feature and give the required consent if it was required.

```javascript
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setRecordAppStartTime(true); // Enable APM features, which includes the recording of app start time.
```

While using APM calls, you have the ability to provide trace keys by which you can track those parameters in your dashboard.

### App Start Time

For the app start time to be recorded, you need to call the `appLoadingFinished` method. Make sure this method is called after `init`.

```javascript
//Example of appLoadingFinished
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
Countly.initWithConfig(config ).then((value){
Countly.appLoadingFinished();
});
```

This calculates and records the app launch time for performance monitoring. It should be called when the app is loaded and it successfully displayed its first user-facing view. The time passed since the app has started to launch will be automatically calculated and recorded for performance monitoring. Note that the app launch time can be recorded only once per app launch. So, the second and following calls to this method will be ignored.

### Custom trace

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

### Network trace

You can use the APM to track your requests. You would record the required info for your selected approach of making network requests and then call this after your network request is done:

```javascript
Countly.recordNetworkTrace(networkTraceKey, responseCode, requestPayloadSize, responsePayloadSize, startTime, endTime);
```

`networkTraceKey` is a unique identifier of the API endpoint you are targeting or just the url you are targeting, all params should be stripped. You would also provide the received response code, sent payload size in bytes, received payload size in bytes, request start time timestamp in milliseconds, and request end finish timestamp in milliseconds.
