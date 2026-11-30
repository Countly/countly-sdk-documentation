---
title: "SDK Development Guide > Other Features > Health Checks"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../../sdk-development-guide.md
---

### Health Checks

The SDK Health Monitoring feature automatically tracks internal SDK health indicators and reports them to the server once per SDK initialization (in browser SDKs, once per visit). This gives server-side visibility into whether the SDK is operating correctly: whether requests are succeeding, whether the backoff mechanism is being triggered excessively, whether any internal warnings or errors have occurred since the last successful report, how the app and the SDK call the SDK's features (method usage), and which known problems occurred (log codes).

The health check tracking, serialization, deserialization, and request logic should be contained within an independent, self-contained module that can be easily tested in isolation.

#### Exposed Methods

**Config Methods**

```text
CountlyConfig.disableHealthCheck()
```

There are no instance methods for this feature. Health monitoring is fully automatic and does not expose any runtime API to the developer.

#### Implementation Details

For config method **disableHealthCheck**

```text
CountlyConfig.disableHealthCheck()
```

**Logic:** Disables the SDK health check feature entirely.

- No health check request will be sent during SDK initialization.
- The internal health counter object is still created and counters still accumulate, but no report is sent to the server.
- This is a permanent setting for the lifetime of the SDK instance.

For internal behavior **sendHealthCheck**

Triggered automatically after SDK init completes (initFinished lifecycle hook). Browser SDKs send it once per visit instead, see General Information.

**Logic:** Sends a single immediate (out-of-queue) health check request to the /i endpoint.

- Aborted if health check is disabled via config.
- Aborted if offline mode is active. It is then sent when the SDK leaves offline mode.
- Aborted if networking is disabled by the SDK Behavior Settings. The counters wait for the next SDK initialization.
- Aborted if a health check has already been sent in this SDK lifecycle.
- Marks the health check as sent (one-shot flag).
- Prepares device metrics containing only the app version (with metric override support), only while the "metrics" consent allows it (see Device Metrics).
- Prepares the request data: the base request parameters (see Making Requests) and the metrics.
- Takes a snapshot of the health counters and keeps it until the request completes.
- Appends the serialized snapshot as the &hc param.
- Creates a connection processor and reads the current networking-enabled state.
- Sends the request via the immediate request mechanism (not the request queue).
- On a successful answer, by the same rule as for queued requests (a 2xx status and a JSON object with a "result" key):

  - The reported amounts are taken away from the counters (clearSentValues(snapshot)). What was counted while the request was on the way stays for the next health check.
- On a network failure, no answer, a status outside 2xx, or an answer without "result". A 400 "App does not exist", the answer to a wrong app key or salt, is a failure too, so the counters that show the problem are kept:

  - Counters are retained in memory and storage.
  - They will be re-sent on the next SDK initialization.

For internal behavior **counter accumulation**

The health check module should expose the following methods for tracking. These are called by other SDK modules during normal operation:

`logWarning()`

- Increments the warning log counter ("wl") by 1.
- Called whenever the SDK emits an internal warning-level log entry, whether or not logging is enabled. Entries logged before the module exists are counted once it does.

`logError()`

- Increments the error log counter ("el") by 1.
- Called whenever the SDK emits an internal error-level log entry, whether or not logging is enabled. Entries logged before the module exists are counted once it does.

`logFailedNetworkRequest(statusCode: integer, errorResponse: string)`

- Called when the server answers a request from the request queue with a failure. A request that fails without an answer, such as without a connection, changes nothing.
- Records the HTTP status code of a failed request ("sc").

  - Status code must be > 0 and < 1000.
- Records the error response body ("em") as plain text, truncated to 1000 characters if longer.
- Only the most recent failed request is stored; previous values are overwritten.

`logBackoffRequest()`

- Increments the backoff counter ("bom") by 1: one more pause.
- Increments a temporary consecutive backoff run counter by 1, then raises "cbom" to the run counter when the run counter is higher. "cbom" is therefore always up to date, and nothing else has to end a run to update it.
- Records log code w320, and also w321 when the run counter was above 0 before this backoff.
- The run counter is kept in memory only, like the backoff pause: a restart ends the run.
- Called when a request is backed off, excluding immediate requests.

`logConsecutiveBackoffRequest()`

- Resets the temporary consecutive backoff run counter to 0, which ends the run.
- Called when a request completes without backing off. Excludes immediate requests.
- Only a request answered in time ends a run; saving the state does not (see saveState).

`recordUsage(area: string, method: string)`

- Adds 1 to the method usage count ("fu") of the method in its feature area.
- Ignored when the area or the method is empty, and while crash handling stops recording (see crash handling).
- A count stops growing at 65535 until it is reported.
- Called at the public entry point of every method listed under method usage.
- Ignored while consent is required and the feature of the area has no consent, see Consent.

`recordLogCode(code: string, area?: string)`

- Adds 1 to the count of the log code ("lc").
- Ignored when the code is empty, and while crash handling stops recording.
- A code that a public method of a feature area records passes that area, and is then ignored while the area's feature has no consent, like recordUsage.
- A count stops growing at 65535 until it is reported.
- Called next to the log line of the condition, see log codes.

For internal behavior **method usage**

What the app and the SDK call, per feature area. Counted at the public entry point of the method, before server configuration or any other check that may end up ignoring the call, but only while the feature of the area has consent.

**Keys:** `"fu": { "<area>": { "<method>[:a][:d]": <count> } }`

- Area and method names use letters, digits and "_", 1 to 40 characters. The server drops any other key.
- ":a" marks a call the SDK made by itself, for example for automatic session or view tracking. A call the app made carries no modifier.
- ":d" marks a call of a deprecated method. The method part is then the deprecated method's own name, for example "views" / "recordView:d", so the dashboard can name the call to replace.
- When both apply, they are written in this order: ":a:d".

**Areas and methods**

| Area | Method | What is counted |
|---|---|---|
| sessions | begin, update, end | the manual session calls of the app |
| sessions | begin:a, update:a, end:a | the sessions the SDK begins, updates and ends by itself: automatic session tracking, the update timer of the hybrid mode, SDK behavior settings turning automatic sessions on or off |
| events | record | every recordEvent call of the app, once, whichever convenience form it uses. Not counted for the events the SDK records itself (reserved events, content events) and not for the event an ended timed event records |
| events | start, end, cancel | startEvent, endEvent, cancelEvent |
| views | start | startView |
| views | startAuto | startAutoStoppedView |
| views | stop | stopViewWithName, stopViewWithID |
| views | stopAll | stopAllViews |
| views | pause, resume | pauseViewWithID, resumeViewWithID |
| views | start:a | a view automatic view tracking starts |
| crashes | record | every manual exception or error record call |
| crashes | log | a breadcrumb the app records |
| crashes | clear | clearing the breadcrumbs |
| crashes | record:a | an automatically detected crash the SDK reports, see crash handling |

**Rules**

- Only the methods listed here are counted, under the names used here in every SDK. A new area or method is added to this list before an SDK sends it.
- The server pairs the calls that open something with the calls that close it: events start with end and cancel, views start with stop and stopAll, sessions begin with end. Count every closing call the SDK offers, otherwise the dashboard reports work that was started and never ended.
- Count a call once, where the app or the SDK enters the feature. A public method that calls another public method internally counts only the one that was called.

For internal behavior **log codes**

Known problems, counted where the SDK detects them, next to the log line that reports them.

**Keys:** `"lc": { "<code>": <count> }`

- A code is a level letter ("e" error, "w" warning) and three digits, for example "w740". The letter is the level of the log line the condition writes (see Log Levels). The number means the same condition in every SDK. The hundreds group the topic: 1xx init and configuration, 2xx data limits, 3xx network and requests, 4xx consent, 5xx storage, 6xx device ID, 7xx feature misuse, 9xx internal.
- Only a condition that writes a warning or an error, and that a running SDK can report, has a code. Two kinds have none: conditions that stop the SDK from starting, such as a missing or invalid server URL or app key at init, because an SDK that did not start sends no health check; and failed requests, which the health check reports in "sc" and "em".
- Record a code once per occurrence. A drop of several requests or events at once counts each of them.
- Record only the codes listed below. A new condition gets a new number here first. A number is never reused for another condition once a released SDK has sent it.
- A code can carry a detail suffix that names where it fired: "-", an area letter and the two digit position of the method in the area's list, for example "w202-v01" for a value truncated in startView. The lists only ever grow at the end:

  - "s" sessions: 01 begin, 02 update, 03 end
  - "e" events: 01 record, 02 start, 03 end, 04 cancel
  - "v" views: 01 start, 02 startAuto, 03 stop, 04 stopAll, 05 pause, 06 resume
  - "c" crashes: 01 record, 02 log, 03 clear

**Codes**

| Code | Record when |
|---|---|
| w101 | a public method is called before the SDK is initialized, and the call is ignored (browser SDKs queue such calls instead, so they record nothing) |
| e102 | changeServerUrl gets a missing or invalid URL, and the change is ignored. With certificate pinning configured, an "http" URL is invalid too |
| e103 | changeAppKey gets a missing or invalid app key, and the change is ignored |
| w110 | init is called again after the SDK was started, and the call is ignored |
| w120 | a deprecated config option or method is used |
| w121 | a config option or a server setting has an invalid value, which is ignored |
| e130 | push is enabled, but none of the push services the platform supports (for example FCM or HMS) is in the app, so push does not start |
| w201 | a key is longer than the key length limit and is cut |
| w202 | a value is longer than its length limit and is cut |
| w203 | a map has more entries than its limit, and the extra entries are dropped |
| w205 | an error text or a stack trace is longer than its limit and is cut |
| w206 | a segmentation value has an unsupported type and is removed |
| w310 | the request queue is full, and the oldest requests are dropped |
| w320 | a backoff starts, because the server answered slowly |
| w321 | a backoff starts while a run of backoffs is going on, with no request answered in time since the previous one. Counted in addition to w320 |
| w330 | a request is dropped because it is older than the drop age |
| w402 | a consent call names no feature, or a feature the SDK does not know, and the call or that name is ignored |
| e501 | storage is unavailable, or a write fails |
| w502 | a storage fallback is used, for example cookies in a browser |
| e503 | stored data can not be read and is reset, for example a stored health check state that is not valid JSON |
| w504 | a crash report file can not be read, written or deleted |
| w505 | the SDK Behavior Settings turn tracking off, so a call that would record data is ignored |
| w601 | a device ID call gets a missing or invalid ID, and the call is ignored |
| w700 | a call is ignored, or a value in it is not used, because a value is missing or invalid, in a case without a code of its own |
| w701 | an event is recorded with a missing or empty key |
| w710 | a view is started with a missing or empty name |
| w720 | endEvent is called for a key that is not running |
| w721 | cancelEvent is called for a key that is not running |
| w722 | startEvent is called for a key that is already running |
| w730 | a view that does not exist is stopped, paused, resumed or segmented, for example with a view ID from before a device ID change |
| w731 | a paused view is paused again, or a view that is not paused is resumed |
| w740 | a manual session or view call is ignored because the SDK tracks it automatically, for example updateSession in hybrid mode |
| w750 | an event's count is below 1, its duration is negative, or its timestamp is 0 or less, so that value is ignored and its default is used |
| w760 | a manual session call is out of order and ignored: beginSession while a session is running, or updateSession or endSession without one |
| e901 | an unexpected internal error is caught in a public method |

For internal behavior **crash handling**

Reporting an automatically detected crash can run inside a signal handler, where queuing work, taking locks or allocating memory can deadlock the dying app.

**Logic**

- As soon as the crash handler starts reporting an automatically detected crash, recordUsage and recordLogCode do nothing, so the code the crash report runs (truncating its segmentation, queuing the report) never calls into the health check module. Lift this when crash reporting is started again and on halt, since an app can survive a reported crash through a handler of its own.
- The crash itself is counted without the health check module: as a plain number kept with the data the crash report persists anyway (the request queue on iOS), written by the save the crash report makes. On the next start the health check module adds that number to "crashes" / "record:a" and sets it back to 0, see initialization.
- A crash report a separate crash library captured and the SDK processes on the next start (for example PLCrashReporter) is counted with recordUsage("crashes", "record:a") when it is sent.

For internal behavior **saveState / clearSentValues / clearAndSave**

`saveState()`

- Leaves the current backoff run going: "cbom" already holds the longest run (see logBackoffRequest), so a save at any moment, on the update timer too, can not shorten it.
- Serializes all current counter values to a JSON object, the method usage ("MU") and log code ("LC") counts included.
- Persists the JSON string to the platform key-value store.
- Called on platform-specific app lifecycle events (e.g. activity stop, update timer, session end) to survive process death.

`clearSentValues(snapshot)`

- Called after a successful health check server acknowledgement, with the snapshot the request was built from.
- Takes the reported amount away from "el", "wl", "bom", every method usage count and every log code count. A count that reaches 0 is removed.
- Sets "sc" and "em" back to -1 and "" only while they still hold the reported values, so a request that failed after the snapshot is kept.
- Sets "cbom" back to 0 only while it still holds the reported value.
- Persists the remaining counters.

`clearAndSave()`

- Resets all in-memory counter values to their defaults:

  - countLogWarning = 0
  - countLogError = 0
  - statusCode = -1
  - errorMessage = ""
  - countBackoffRequest = 0
  - consecutiveBackoffRequest = 0
  - consecutiveBackoffRequestCounter = 0
  - method usage and log code counts emptied
- Clears the persisted storage entry (sets it to an empty string).
- Called when the stored state is malformed, see initialization.

For internal behavior **initialization and state recovery**

On construction, the health counter reads the persisted state from storage.

**Logic**

- Reads the stored JSON string from the platform key-value store.
- If the string is null or empty, counters start at zero defaults.
- If the string is valid JSON, each counter is restored from the stored values using safe fallback defaults (0 for numbers, -1 for status code, "" for error message). The stored method usage and log code counts are added to what was counted before the stored state could be read. An entry of the wrong type is skipped.
- Adds the automatically detected crashes the previous run counted (see crash handling) to "crashes" / "record:a" and sets that number back to 0.
- If the stored string is malformed (JSON parse failure), counters are reset to zero defaults and the stored state is cleared via clearAndSave().

#### General Information

Health monitoring is on by default, and the developer can turn the request off with `disableHealthCheck()`. sendHealthCheck above describes when the request is sent and when it is skipped: once per SDK initialization, right after init, as an immediate request.

**Browser SDKs:** the SDK starts again on every page load, so a browser SDK sends the health check once per visit instead: when it begins a new session. When the SDK doesn't track sessions, the health check is sent once per page load.

The tracking switch of the SDK Behavior Settings doesn't stop the health check, because it is a diagnostic, not tracking. Only the networking switch stops it.

The feature tracks the following indicators since the last successful health check submission:

- Number of SDK-internal warning log entries
- Number of SDK-internal error log entries
- HTTP status code of the last failed network request
- Error message body of the last failed network request (capped at 1000 characters)
- Number of backoffs: how many times the SDK paused sending because the server answered slowly
- Longest run of backoffs in a row: the most backoffs that followed each other with no request in between that was answered in time
- How often each method of the session, event, view and crash features was called, by the app or by the SDK itself (method usage)
- How often each known problem occurred, as a log code shared by every SDK (log codes)

The health check module must not log at warning or error level, and neither may anything it calls: warning and error logs are counted by the module itself through `logWarning()` and `logError()`, so such a log would count itself, or enter the module again while it is being created.

#### Consent

The SDK Health Monitoring feature does not require a consent of its own. It is an internal SDK diagnostic mechanism and does not track personally identifiable information, and the health check is sent whatever the consent state. Method usage and log codes are counts of SDK calls and conditions only: they never carry event keys, view names, segmentation, values or any other data the app passes.

Knowing which methods an app calls is still tracking information, so method usage follows the consent of each feature. While consent is required, a call of a feature whose consent is not given is not counted, and neither is a log code that the call records. Each area follows the consent of the same name: `sessions`, `events`, `views` and `crashes`. Counting of an area starts when its consent is given and stops when it is withdrawn; what was counted before a withdrawal is still reported. Without required consent, every call is counted.

#### Networking and Params

The health check is an immediate request to the `/i` endpoint. Besides the base request parameters, it carries the `&metrics` param with only the app version (the overridden value when the developer set one, and only with the "metrics" consent, see Device Metrics), and the `&hc` param with the serialized health counters.

```text
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'metrics={"_app_version":"1.0.0"}' \
  --data 'hc={"el":5,"wl":12,"sc":503,"em":"Service Unavailable","bom":3,"cbom":2,"fu":{"sessions":{"begin:a":1,"update:a":4},"views":{"start":4,"stop":4}},"lc":{"w740":2}}'
```

The `&hc` param is a URL-encoded JSON object containing the health counters:

```text
&hc={
  "el":   <number>,   // error log count since last successful health check
  "wl":   <number>,   // warning log count since last successful health check
  "sc":   <number>,   // HTTP status code of last failed network request (-1 if none)
  "em":   <string>,   // error message of last failed network request, as plain text ("" if none)
  "bom":  <number>,   // number of backoffs (pauses) since last successful health check
  "cbom": <number>,   // maximum consecutive backoff request count observed
  "fu":   <object>,   // method usage { "<area>": { "<method>": <number> } }, {} if none
  "lc":   <object>    // log codes { "<code>": <number> }, {} if none
}
```

`fu` and `lc` are sent with every health check of an SDK version that supports them, as `{}` when nothing was counted. Their presence tells the server that the SDK reports them, so an empty list can be shown as nothing to address instead of not reported.

What the server does: it keeps the latest health check on the user's profile and uses the health checks for the health view of the SDK Manager. Like any request, a health check also updates the user's last activity time and app version on the server.

#### Storage

Health check counters are persisted to the platform's key-value store under the key `HEALTH_CHECK`. The stored value is a JSON string containing the current counter snapshot.

The persisted JSON schema is:

```text
{
  "LErr":   <number>,   // error log count
  "LWar":   <number>,   // warning log count
  "RStatC": <number>,   // HTTP status code of last failed request (-1 default)
  "REMsg":  <string>,   // error message of last failed request ("" default)
  "BReq":   <number>,   // number of backoffs (pauses)
  "CBReq":  <number>,   // maximum consecutive backoff count
  "MU":     <object>,   // method usage counts, same shape as "fu"
  "LC":     <object>    // log code counts, same shape as "lc"
}
```

The state is not written after every change, only on app lifecycle events: the update timer, the end of a session, and any platform signal that the app is about to be closed or killed (for example activity stop on Android). It is reduced by what a successful health check reported. If the stored state is missing or empty on SDK startup, counters start at zero defaults. If the stored state is malformed (JSON parse failure), counters are reset to zero defaults and the stored state is cleared. The count of automatically detected crashes is not part of this state: it is written with the data the crash report persists, see crash handling.
