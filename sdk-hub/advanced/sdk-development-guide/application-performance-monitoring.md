---
title: "SDK Development Guide > Application Performance Monitoring"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../sdk-development-guide.md
---

## Application Performance Monitoring

> [!WARNING]
> APM is dropped. New SDKs don't implement it. SDKs that already have it keep their current implementation, which the documentation below describes, without new features.

### Exposed Methods

**Config Methods**

```text
CountlyConfig.apm.enableAppStartTimeTracking()
CountlyConfig.apm.enableForegroundBackgroundTracking()
CountlyConfig.apm.enableManualAppLoadedTrigger()
CountlyConfig.apm.setAppStartTimestampOverride(timestamp: long)
```

**Instance Methods**

```text
CountlyInstance.startTrace(traceKey: String)
CountlyInstance.endTrace(traceKey: String, customMetrics: Map<String, Integer>)
CountlyInstance.cancelTrace(traceKey: String)
CountlyInstance.cancelAllTraces()
CountlyInstance.recordNetworkTrace(networkTraceKey: String, responseCode: int, requestPayloadSize: int, responsePayloadSize: int, requestStartTimestampMs: long, requestEndTimestampMs: long)
CountlyInstance.startNetworkRequest(networkTraceKey: String, uniqueId: String)
CountlyInstance.endNetworkRequest(networkTraceKey: String, uniqueId: String, responseCode: int, requestPayloadSize: int, responsePayloadSize: int)
CountlyInstance.setAppIsLoaded()
CountlyInstance.triggerForeground()
CountlyInstance.triggerBackground()
```

### Implementation Details

For config methods **enableAppStartTimeTracking**, **enableManualAppLoadedTrigger** and **setAppStartTimestampOverride**

```text
CountlyConfig.apm.enableAppStartTimeTracking()
CountlyConfig.apm.enableManualAppLoadedTrigger()
CountlyConfig.apm.setAppStartTimestampOverride(timestamp: long)
```

**Logic:** enableAppStartTimeTracking records an "app_start" device trace: the time from the app's start to the moment the app has finished loading.

- The start is the moment the SDK's code was first loaded in the app's process, or the timestamp given with setAppStartTimestampOverride (ms since epoch), for apps that know an earlier start
- The end is the moment the first screen is shown, or, with enableManualAppLoadedTrigger, the setAppIsLoaded call
- Recorded once per app start

For config method **enableForegroundBackgroundTracking**

```text
CountlyConfig.apm.enableForegroundBackgroundTracking()
```

**Logic:** Records how long the app stays in the foreground and in the background, as "app_in_foreground" and "app_in_background" device traces, one each time the app moves between the two states.

For instance method **startTrace**

```text
CountlyInstance.startTrace(traceKey: String)
```

**Logic:** Starts a custom trace. The trace key and start timestamp are stored.

- If a trace with the same key is already running, the call is ignored and warned.

For instance method **endTrace**

```text
CountlyInstance.endTrace(traceKey: String, customMetrics: Map<String, Integer>)
```

**Logic:** Ends a previously started custom trace and records it.

- Duration is calculated in ms from start to end timestamp
- Trace key is truncated by maxKeyLength, then validated:

  - Max 2048 chars (truncated if longer). With the default maxKeyLength of 128, the 128 limit applies first
  - Keys starting with '$' are warned (removed server-side)
- Custom metric key validation:

  - Max 32 chars per key (entries with longer keys are removed)
  - Keys starting with '$' are warned
  - Keys containing '.' are warned (dots removed server-side)
  - Null/empty keys or null values are removed
  - Must match pattern /^[a-zA-Z][a-zA-Z0-9_]*$/ server-side
- Reserved metric keys (response_time, response_payload_size, response_code, request_payload_size, duration, slow_rendering_frames, frozen_frames) are removed from custom metrics if provided
- Custom metrics are subject to maxKeyLength and maxSegmentationValues limits
- An end call for a trace that is not running is ignored with a warning

For instance method **recordNetworkTrace**

```text
CountlyInstance.recordNetworkTrace(networkTraceKey: String, responseCode: int,
  requestPayloadSize: int, responsePayloadSize: int,
  requestStartTimestampMs: long, requestEndTimestampMs: long)
```

**Logic and validation**

- responseCode must be between 100 and 599 inclusive; invalid values are set to 0
- requestPayloadSize and responsePayloadSize must be >= 0; negative values are set to 0
- If startTimestamp > endTimestamp, the values are swapped
- Trace key is truncated by maxKeyLength, then validated (max 2048 chars)
- The trace is added to the request queue right away (see Networking and Params)

For instance method **cancelTrace**

```text
CountlyInstance.cancelTrace(traceKey: String)
```

**Logic:** Cancels a previously started custom trace without recording it.

For instance method **cancelAllTraces**

```text
CountlyInstance.cancelAllTraces()
```

**Logic:** Cancels all currently running custom traces without recording them.

For instance method **startNetworkRequest / endNetworkRequest**

```text
CountlyInstance.startNetworkRequest(networkTraceKey: String, uniqueId: String)
CountlyInstance.endNetworkRequest(networkTraceKey: String, uniqueId: String,
  responseCode: int, requestPayloadSize: int, responsePayloadSize: int)
```

**Logic:** Alternative to recordNetworkTrace for tracking network requests in two steps.

- Internally the trace is stored with a composite key: "traceKey|uniqueId"
- This allows tracking multiple concurrent requests to the same endpoint
- startNetworkRequest stores the start timestamp
- endNetworkRequest retrieves the start timestamp, calculates duration, then calls the same recordNetworkTrace logic (with all its validation)
- Same validation rules as recordNetworkTrace apply to the end call

For instance method **setAppIsLoaded**

```text
CountlyInstance.setAppIsLoaded()
```

**Logic:** Manually triggers the moment when the app has finished loading. Only functional when enableManualAppLoadedTrigger is set in config. Records the "app_start" trace, from the app's start (see enableAppStartTimeTracking) to this call.

For instance methods **triggerForeground / triggerBackground**

```text
CountlyInstance.triggerForeground()
CountlyInstance.triggerBackground()
```

**Logic:** Manually reports that the app has entered the foreground or background. Used for platforms where app lifecycle detection is not automatic. Records foreground/background duration for performance monitoring.

### General Information

Countly server supports multiple metrics for performance monitoring. They are divided into 3 groups:

- **Custom traces** — used to measure the performance of some running task. At the basic level, this function is similar to timed events. The default metric that gets tracked is the "duration" of the event. There should be a "startTrace" and "endTrace" call, which start and end the tracking. When ending the tracking, the developer has the option of providing additional metrics. Those metrics are String and Integer/Numeric pairs.
- **Network request traces** — used to track network request performance including response time, payload sizes, and response codes. Can be recorded in one shot via recordNetworkTrace or in two steps via startNetworkRequest / endNetworkRequest.
- **Device traces** — used to track device-level performance metrics such as app start time and foreground/background duration.

In some of the exposed functionality, developers can provide the metric key for identifying the tracked thing. There are some requirements that the key must meet. Those requirements will be enforced on the API endpoint, and if the key will be deemed invalid, the trace will be dropped. Therefore it's important to catch invalid keys and warn about them on the SDK side.

The key rules and limits (the 32-character metric keys, the 2,048-character trace keys, the "$" and "." warnings, the reserved metric keys and the internal limits) are listed with endTrace and recordNetworkTrace above.

### Networking and Params

APM requests are sent to the "/i" endpoint. There is no batching functionality for APM requests, every APM data point or trace is put in the request queue immediately after it is acquired. That means after a network request finishes, after a custom trace ends, and each time the device transitions between foreground and background.

APM data is combined into a single JSON object and set on the "apm" param. APM requests should be sent through the request queue. The JSON is built with a JSON serializer, so that a trace key with quotes or backslashes still gives valid JSON. `stz` and `etz` are the start and end timestamps in milliseconds since epoch. Custom traces and app start, foreground and background traces have the type "device"; network traces have the type "network".

```text
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'apm={"type":"device","name":"app_start","apm_metrics":{"duration":3200},"stz":1584698900000,"etz":1584698903200}'
```

Sample custom trace request:

```text
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'apm={"type":"device","name":"forLoopProfiling_1","apm_metrics":{"duration":10,"memory":200},"stz":1584698900000,"etz":1584698900010}'
```

Sample network trace request:

```text
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'apm={"type":"network","name":"/count.ly/about","apm_metrics":{"response_time":1330,"response_payload_size":120,"response_code":300,"request_payload_size":70},"stz":1584698900000,"etz":1584698901330}'
```

Sample foreground trace request:

```text
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'apm={"type":"device","name":"app_in_foreground","apm_metrics":{"duration":15000},"stz":1584698900000,"etz":1584698915000}'
```

### Storage

APM data is not stored persistently beyond the standard request queue. Once a trace ends or a network request completes, the APM payload is formed immediately and added to the request queue as a regular queued request. No separate APM-specific persistence layer is used. In-progress custom traces (started but not yet ended) are held in memory only and are lost if the SDK is shut down before endTrace is called.

### Consent

The feature depends on "apm" consent. When it is removed, all running custom traces and network requests (started with startNetworkRequest) are cancelled without being recorded.
