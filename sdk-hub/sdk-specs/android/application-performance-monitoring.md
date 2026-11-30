---
title: "Android > Application Performance Monitoring"
id: 360037754031
url: https://support.countly.com/hc/en-us/articles/360037754031-Android
section: "SDK Specs"
edited_at: 2026-11-30T13:15:31Z
page: ../android.md
---

## Application Performance Monitoring

This SDK provides a few mechanisms for APM. To browse some of the provided functionality, check the returned interface from here:

```java
Countly.sharedInstance().apm()
```

While using APM calls, you have the ability to provide trace keys by which you can track those parameters in your dashboard. Those keys have to abide by the following regex:

```java
/^[a-zA-Z][a-zA-Z0-9_]*$/
```

In short, only Latin letters, numbers, and underscores can be used. The key can not start with an underscore or number. The key also has to be shorter than 32 characters.

### Custom Traces

Currently, you can use custom traces to record the duration of application processes. At the end of them, you can also provide any additionally gathered data.

The trace key uniquely identifies the thing you are tracking and the same name will be shown in the dashboard. The SDK does not support tracking multiple events with the same key.

To start a custom trace, use:

```java
Countly.sharedInstance().apm().startTrace(String traceKey);
```

To end a custom trace, use:

```java
Map<String, Integer> customMetric = new HashMap();
customMetric.put("ABC", 1233);
customMetric.put("C44C", 1337);

Countly.sharedInstance().apm().endTrace(String traceKey, customMetric);
```

The provided Map of integer values that will be added to that trace in the dashboard.

To cancel a started trace without recording it, or to cancel all started traces:

```java
Countly.sharedInstance().apm().cancelTrace("Some_trace_key");
Countly.sharedInstance().apm().cancelAllTraces();
```

### Network Traces

You can use the APM to track your requests.

Call this just before making your network request:

```java
Countly.sharedInstance().apm().startNetworkRequest(String networkTraceKey, String uniqueId);
```

`NetworkTraceKey` would be a unique identifier of the API endpoint you are targeting. `UniqueId` is an identifier for requests for a specific traceKey. In case you have overlapping network requests, you would have a unique id for each of the requests. `NetworkTraceKey` and `UniqueId` are used as a pair to uniquely identify the request you are making.

Call this after your network request is done:

```java
Countly.sharedInstance().apm().endNetworkRequest(String networkTraceKey, String uniqueId, int responseCode, int requestPayloadSize, int responsePayloadSize);
```

You would provide the same `NetworkTraceKey` and `UniqueId` as starting the request and then also provided the received response code, sent payload size in bytes, and received payload size in bytes.

If you measure the request yourself, record the whole network trace with one call, giving the start and end timestamps in milliseconds:

```java
Countly.sharedInstance().apm().recordNetworkTrace("api/endpoint.com", 200, 450, 1200, requestStartTimestampMs, requestEndTimestampMs);
```

The parameters are the trace key, the response code, the request and response payload sizes in bytes, and the start and end timestamps.

### Automatic Device Traces

Currently, the Android SDK provides 3 automatic traces:

- App start time
- App time in the background
- App time in foreground

To record app start time you need to implement 2 things.

First, you must enable this feature in config on init:

```java
config.apm.enableAppStartTimeTracking()
```

Second, you must initialize countly in your apps Application onStart callback.

If you do this, you will get the correct on start times.

By default, the app counts as loaded when its first activity starts. If your app finishes loading later, enable the manual trigger and report that moment yourself:

```java
config.apm.enableAppStartTimeTracking();
config.apm.enableManualAppLoadedTrigger();

// when your app has finished loading
Countly.sharedInstance().apm().setAppIsLoaded();
```

If your app starts before the SDK can measure it, you can give the app start timestamp in milliseconds yourself:

```java
config.apm.setAppStartTimestampOverride(appStartTimestampMs);
```

### App Time in Background / Foreground

Countly will record the time your users spend in the foreground and background. For this to work, your users need to be given any consent and enable foreground/background tracking. You also need to provide your Application class to your config object with "setApplication" during init. Enable this feature on init:

```java
config.apm.enableForegroundBackgroundTracking()
```
