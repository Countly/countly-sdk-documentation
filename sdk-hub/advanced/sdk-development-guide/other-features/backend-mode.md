---
title: "SDK Development Guide > Other Features > Backend Mode"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../../sdk-development-guide.md
---

### Backend Mode

Backend mode is a special SDK operating mode designed for server-to-server (backend) usage. It allows a single SDK instance to record data on behalf of multiple applications and multiple devices simultaneously. It is meant for server-side tracking: a backend service records analytics on behalf of its users, where no real device context exists. SDKs that run on servers offer it; app and browser SDKs don't.

Backend mode is not a tool for importing historical data from another system. Data import is a different use case with its own requirements, such as sending large batches, and is not covered here.

When backend mode is enabled, the SDK disables most client-oriented features (automatic session tracking, location, consent management, device ID changes, view recording, crash breadcrumbs, etc.) and instead exposes a dedicated interface where every call requires an explicit `device_id` and optionally a separate `app_key`.

> [!WARNING]
> Backend mode and normal (client) mode are mutually exclusive. When backend mode is enabled, all standard SDK calls (events, sessions, views, crashes, location, consent, device ID changes) become no-ops and return immediately. Only the methods exposed through the Backend Mode interface are functional.

The backend mode interface can be extended with additional functions as needed. If a use case requires recording data that is not covered by the current set of methods (e.g. feedback, remote config, or custom endpoints), new methods can be added following the same pattern: accept an explicit `device_id`, optional `app_key` and `timestamp`, build the appropriate request, and add it to the request queue or event pool.

#### Exposed Methods

**Config Methods**

```text
CountlyConfig.enableBackendMode()
CountlyConfig.setMaxRequestQueueSize(maxSize: int)
CountlyConfig.setEventQueueSizeToSend(threshold: int)
CountlyConfig.setBackendModeAppEQSizeToSend(appEQSize: int)
CountlyConfig.setBackendModeServerEQSizeToSend(serverEQSize: int)
```

**Instance Methods (accessed via BackendMode interface)**

```text
BackendMode.RecordEvent(deviceId: String, eventKey: String, segmentations: Map, count: int, sum: double, duration: long, appKey: String, timestamp: long)
BackendMode.RecordUserProperties(deviceId: String, userProperties: Map<String, Object>, appKey: String, timestamp: long)
BackendMode.RecordException(deviceId: String, error: String, stackTrace: String, breadcrumbs: List<String>, customInfo: Map<String, Object>, metrics: Map<String, String>, unhandled: boolean, appKey: String, timestamp: long)
BackendMode.BeginSession(deviceId: String, appKey: String, metrics: Map<String, String>, location: Map<String, String>, timestamp: long)
BackendMode.UpdateSession(deviceId: String, duration: int, appKey: String, timestamp: long)
BackendMode.EndSession(deviceId: String, duration: int, appKey: String, timestamp: long)
BackendMode.StartView(deviceId: String, name: String, segmentations: Map, segment: String, appKey: String, firstView: boolean, timestamp: long)
BackendMode.StopView(deviceId: String, name: String, duration: long, segmentations: Map, segment: String, appKey: String, timestamp: long)
BackendMode.ChangeDeviceIdWithMerge(newDeviceId: String, oldDeviceId: String, appKey: String, timestamp: long)
BackendMode.RecordDirectRequest(deviceId: String, parameters: Map<String, String>, appKey: String, timestamp: long)
```

Every BackendMode method takes the device ID it records for (deviceId, or newDeviceId and oldDeviceId for a merge), which is required and must be a non-empty string. appKey is optional and defaults to the app key given at init; timestamp is optional and defaults to the current time, in milliseconds since the epoch. A call without a required value is ignored with a warning.

#### Implementation Details

For config method **enableBackendMode**

```text
CountlyConfig.enableBackendMode()
```

**Logic:** Enables backend mode for the SDK instance.

- When enabled, the SDK skips loading persisted events, sessions, exceptions, and user details from storage during initialization.
- A dedicated BackendMode module is created after init completes.
- The update timer is started (used to periodically flush the event pool).
- All standard client-side feature calls become no-ops.
- The SDK fetches no SDK Behavior Settings and sends no health check: backend mode can send for many app keys, while those features belong to one app.
- The internal limits apply to the recorded data as in normal mode (see SDK Internal Limits).

For config method **setMaxRequestQueueSize**

```text
CountlyConfig.setMaxRequestQueueSize(maxSize: int)
```

**Valid values:** maxSize must be a positive integer. Default is 1000.

**Logic:** Sets the maximum number of requests the request queue can hold. When the queue is full, the oldest request is dropped (FIFO eviction) to make room for the new one. This prevents unbounded memory growth in long-running backend processes.

For config method **setEventQueueSizeToSend**

```text
CountlyConfig.setEventQueueSizeToSend(threshold: int)
```

**Valid values:** threshold must be a positive integer. Default is 10.

**Logic:** Sets the per-device event queue threshold. When the number of events for a specific device ID reaches this threshold, the events are automatically flushed into a request and added to the request queue. Why it differs from normal mode (one queue, default 100): in backend mode the SDK keeps a separate event queue for every device and app key, and a request can only carry the events of one device. A backend records for many devices at once, so most devices have only a few events at a time; with a threshold of 100 they would wait in memory until the timer fires, and they are lost if the process ends (see Storage). A smaller threshold sends them sooner. The SDK Behavior Settings key "eqs" doesn't apply, because backend mode fetches no behavior settings.

For config method **setBackendModeAppEQSizeToSend**

```text
CountlyConfig.setBackendModeAppEQSizeToSend(appEQSize: int)
```

**Valid values:** appEQSize must be a positive integer. Default is 1000.

**Logic:** Sets the per-app-key event queue size limit. When the total number of events across all device IDs for a single app key reaches this limit, all events for that app key are flushed into requests.

For config method **setBackendModeServerEQSizeToSend**

```text
CountlyConfig.setBackendModeServerEQSizeToSend(serverEQSize: int)
```

**Valid values:** serverEQSize must be a positive integer. Default is 10000.

**Logic:** Sets the global (server-wide) event queue size limit. When the total number of events across all app keys and all device IDs reaches this limit, all events across every app key are flushed into requests.

For instance method **RecordEvent**

```text
BackendMode.RecordEvent(deviceId: String, eventKey: String, segmentations: Map, count: int, sum: double, duration: long, appKey: String, timestamp: long)
```

**Valid values**

- eventKey: required, must not be null or empty
- count: defaults to 1; values below 1 are ignored with a warning, and the default 1 is used (as in Events)
- sum: optional, defaults to null
- duration: optional, defaults to null
- segmentations: optional key-value pairs, values must be bool, int, long, string, double, or float; unlike the general rule (see Conventions), backend mode accepts no arrays

**Logic:** Adds the event to the internal event pool, keyed by device ID and app key. The event is not immediately sent; it is batched and flushed when:

- The per-device event threshold is reached
- The per-app event limit is reached
- The global event limit is reached
- The periodic timer fires (dumps all buffered events)

For instance method **BeginSession**

```text
BackendMode.BeginSession(deviceId: String, appKey: String, metrics: Map<String, String>, location: Map<String, String>, timestamp: long)
```

**Valid values**

- metrics: optional device metrics; if null, internal SDK metrics are used
- location: optional location parameters (country_code, city, location, ip_address)

**Logic:** Creates a begin_session request with &begin_session=1 and the provided or default metrics. If location data is provided, it is added as additional parameters. The request is immediately added to the request queue and an upload is triggered.

For instance method **UpdateSession**

```text
BackendMode.UpdateSession(deviceId: String, duration: int, appKey: String, timestamp: long)
```

**Valid values:** duration: required, a whole number of seconds, at least 1; smaller values are rejected with a log

**Logic:** Creates a session update request with &session_duration=[duration]. Used to signal that the session is still active. The caller is responsible for sending periodic updates (e.g. every 60 seconds).

For instance method **EndSession**

```text
BackendMode.EndSession(deviceId: String, duration: int, appKey: String, timestamp: long)
```

**Valid values:** duration: optional, the session duration in seconds, not negative

**Logic:** Creates an end_session request with &end_session=1 and &session_duration=[duration].

For instance method **RecordUserProperties**

```text
BackendMode.RecordUserProperties(deviceId: String, userProperties: Map<String, Object>, appKey: String, timestamp: long)
```

**Valid values:** userProperties: required, must not be null or empty

**Logic:** Separates properties into predefined keys (name, username, email, organization, phone, gender, byear, picture) and custom keys. Custom keys are placed under a "custom" sub-object. Values must be valid data types (bool, int, long, string, double, float); invalid types are removed with a warning. String values that start with '{' are parsed as JSON objects to support user property modifiers (e.g. $inc, $push). The result is URL-encoded JSON set as the &user_details parameter.

For instance method **RecordException**

```text
BackendMode.RecordException(deviceId: String, error: String, stackTrace: String, breadcrumbs: List<String>, customInfo: Map<String, Object>, metrics: Map<String, String>, unhandled: boolean, appKey: String, timestamp: long)
```

**Valid values**

- error: required, must not be null or empty (used as _name in crash data)
- stackTrace: required, must not be null or empty (used as _error in crash data)
- breadcrumbs: optional, joined with newlines (used as _logs)
- customInfo: optional key-value pairs (used as _custom), invalid data types are removed
- metrics: required, and must contain _os and _app_version. The server accepts a crash only with _error, _app_version and _os (see Crash Reporting). Only predefined crash metric keys are accepted: _os, _os_version, _ram_total, _ram_current, _disk_total, _disk_current, _online, _muted, _resolution, _app_version, _manufacture, _device, _orientation, _run
- unhandled: defaults to false; when true, _nonfatal is set to false

**Logic:** Builds a crash JSON object and sends it as the &crash parameter. The request is immediately added to the queue and an upload is triggered.

For instance method **StartView**

```text
BackendMode.StartView(deviceId: String, name: String, segmentations: Map, segment: String, appKey: String, firstView: boolean, timestamp: long)
```

**Valid values**

- name: required, the view name
- segment: platform or domain identifier; defaults to a platform-specific value if empty
- firstView: if true, adds a "start":"1" segmentation entry
- segmentations: optional additional segmentation

**Logic:** Records a [CLY]_view event with "visit":"1" in the segmentation. The "name" and "segment" values are added to segmentation automatically. If firstView is true, "start":"1" is also added. The event is batched through the event pool (same batching as RecordEvent).

For instance method **StopView**

```text
BackendMode.StopView(deviceId: String, name: String, duration: long, segmentations: Map, segment: String, appKey: String, timestamp: long)
```

**Valid values**

- name: required
- duration: required, must not be negative
- segment: platform or domain identifier
- segmentations: optional

**Logic:** Records a [CLY]_view event with the given duration. Unlike StartView, "visit" is not added and "start" is not added. The duration is passed as the event duration parameter.

For instance method **ChangeDeviceIdWithMerge**

```text
BackendMode.ChangeDeviceIdWithMerge(newDeviceId: String, oldDeviceId: String, appKey: String, timestamp: long)
```

**Valid values**

- newDeviceId: required, must not be null or empty
- oldDeviceId: required, must not be null or empty
- newDeviceId must not equal oldDeviceId

**Logic:** Sends a request with &old_device_id=[oldDeviceId] using newDeviceId as the device_id. The server will merge data from the old device ID into the new one.

For instance method **RecordDirectRequest**

```text
BackendMode.RecordDirectRequest(deviceId: String, parameters: Map<String, String>, appKey: String, timestamp: long)
```

**Valid values:** parameters: required, must not be null or empty

**Logic:** Sends a raw request with the provided key-value pairs added as request parameters, plus &dr=1 to mark it as a direct request. This is a catch-all method for sending arbitrary data to the server that is not covered by other backend mode methods. Keys the SDK sets itself are reserved and removed with a warning, as for addDirectRequest (see Queue Operations).

#### General Information

Backend mode is intended for server-side integrations where the SDK runs without a real device context. A typical use case is a backend service that collects analytics data on behalf of many users/devices and forwards it to the Countly server, for example the server of a web shop that records purchases as they happen.

Key behavioral differences from normal mode:

- No automatic device ID generation. Every call must provide an explicit `device_id`.
- No automatic session management. Sessions must be manually started, updated, and ended via the backend mode interface.
- Multi-app support. Each call can optionally specify an `app_key` that differs from the one provided during initialization. If omitted, the init-time app key is used.
- No persistent storage. Events, sessions, exceptions, and user details are not written to disk. Request queue overflow is handled by dropping the oldest request (FIFO eviction).
- Consent is ignored. Since backend mode is server-side, feature consent checks are bypassed.
- The internal limits apply as in normal mode.
- No SDK Behavior Settings and no health check.
- Standard client-side calls (RecordEvent, RecordView, SessionBegin, SetLocation, ChangeDeviceId, SetConsent, AddCrashBreadCrumb, etc.) become no-ops and log a warning.

#### Networking and Params

All backend mode requests are sent to the `/i` endpoint. Every request includes a base set of parameters regardless of the specific method:

```text
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'app_key=APP_KEY_OF_THE_CALL' \
  --data 'device_id=DEVICE_ID_OF_THE_CALL' \
  --data 't=0' \
  --data 'timestamp=TIME_OF_THE_CALL_MS' \
  --data 'hour=HOUR' \
  --data 'dow=DAY_OF_WEEK' \
  --data 'tz=TIMEZONE_OFFSET' \
  --data 'sdk_name=SDK_NAME' \
  --data 'sdk_version=SDK_VERSION' \
  --data 'av=APP_VERSION'
```

The `&t=0` parameter is always included in backend mode requests. It is the device ID type "developer supplied", because every backend mode call provides its device ID; the server then counts these users as identified. With a salt, each request carries the checksum like any other request (see Security and Privacy). Requests go through the in-memory request queue and are sent one at a time.

Feature-specific parameters are appended to this base. For example, an event request adds:

```text
# on top of the base parameters above
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'events=[{"key":"purchase","count":1,"sum":2.99,"timestamp":1761638400000,"hour":10,"dow":2}]'
```

Session requests append session-specific params:

```text
// Begin session
&begin_session=1&metrics=URL_ENCODED_JSON

// Update session
&session_duration=SECONDS

// End session
&end_session=1&session_duration=SECONDS
```

User properties are sent as:

```text
&user_details=URL_ENCODED_JSON
```

Crash data is sent as:

```text
&crash=URL_ENCODED_JSON
```

Device ID merge requests include:

```text
&old_device_id=URL_ENCODED_OLD_ID
```

Direct requests include:

```text
&dr=1&custom_param1=value1&custom_param2=value2
```

#### Event Batching

In backend mode, events are not sent individually. They are accumulated in a multi-level event pool organized by app key and device ID. Three thresholds control when events are flushed into requests:

- **Per-device threshold** (default 10): When the event count for a specific device ID within an app key reaches this limit, those events are flushed.
- **Per-app threshold** (default 1000): When the total event count across all device IDs for a single app key reaches this limit, all events for that app key are flushed.
- **Global threshold** (default 10000): When the total event count across all app keys and device IDs reaches this limit, all events are flushed.

Additionally, the SDK's update timer triggers a full dump of all buffered events regardless of thresholds.

#### Storage

Backend mode disables persistent storage entirely. Events, sessions, exceptions, user details, and the request queue are held only in memory:

- Events are not saved to disk. They exist in the in-memory event pool until flushed into requests.
- The request queue is not persisted. If the process terminates before requests are sent, queued data is lost.
- User details changes are not written to storage.
- Session state is not persisted. Session files are not loaded during init and not saved during operation.

This design is intentional: backend mode is expected to run in server environments where disk I/O for analytics state is unnecessary and where the process lifecycle is managed externally. The app therefore gives the SDK time to send the queue before the process ends; whatever is still in memory then is lost.
