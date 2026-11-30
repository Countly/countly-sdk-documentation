---
title: "SDK Development Guide > Events"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../sdk-development-guide.md
---

## Events

### Exposed Methods

**Instance Methods**

```text
CountlyInstance.recordEvent(key: String)
CountlyInstance.recordEvent(key: String, count: int)
CountlyInstance.recordEvent(key: String, count: int, sum: double)
CountlyInstance.recordEvent(key: String, segmentation: Map<String, Object>)
CountlyInstance.recordEvent(key: String, segmentation: Map<String, Object>, count: int)
CountlyInstance.recordEvent(key: String, segmentation: Map<String, Object>, count: int, sum: double)
CountlyInstance.recordEvent(key: String, segmentation: Map<String, Object>, count: int, sum: double, dur: double)
CountlyInstance.recordPastEvent(key: String, segmentation: Map<String, Object>, count: int, sum: double, dur: double, timestamp: long)
CountlyInstance.startEvent(key: String)
CountlyInstance.cancelEvent(key: String)
CountlyInstance.endEvent(key: String)
CountlyInstance.endEvent(key: String, segmentation: Map<String, Object>, count: int, sum: double)
```

### Implementation Details

For instance method **recordEvent**

```text
CountlyInstance.recordEvent(key: String, segmentation: Map<String, Object>, count: int, sum: double, dur: double)
```

**Valid values**

- count is an integer, defaults to 1; values below 1 are ignored with a warning, and the default 1 is used
- sum defaults to 0 and may be negative (for example a refund)
- dur is in seconds, defaults to 0; negative values are ignored with a warning, and the default 0 is used

**Logic:** Records an event with the given parameters.

- A unique event ID ("id") is generated for each event (see General Information).
- Before recording, any pending user profile changes are saved, so that the profile request is queued before the event.
- For custom (developer-provided) events:

  - The SDK Behavior Settings can turn custom event tracking off ("cet") and filter events and segmentation with blacklists and whitelists ("eb", "ew", "sb", "sw", "esb", "esw"). A filtered event is not recorded, and filtered segmentation keys are removed.
  - The event key is truncated by the "maxKeyLength" internal limit.
  - Segmentation keys are truncated by "maxKeyLength", string values by "maxValueSize", and the number of entries is limited by "maxSegmentationValues" (the first entries are kept).
  - "peid" is set to the ID of the previous custom event (an empty string for the first one), and this event becomes the previous custom event. Internal events neither get a "peid" nor move this chain.
  - Needs the "events" consent.
- Internal events ("[CLY]_" keys) need the consent of their own feature, not the "events" consent (see Internal Events). The behavior settings filters and "cet" are not applied to them. The internal limits don't cut the SDK's own keys and values in them, but the values the developer gives do follow the limits, for example a view name, view segmentation or a feedback answer (see SDK Internal Limits). A "[CLY]_" key that is not a known internal event is treated as a custom event.
- "cvid" (current view ID) is added to every event except the view event; the view event gets "pvid" (previous view ID) instead.
- Experimental: if visibility tracking is enabled, "cly_v" is added to the segmentation (1 = foreground, 0 = background). If previous name recording is enabled, "cly_pen" (previous event name) and "cly_cvn" (current view name) are added to custom events, and "cly_pvn" (previous view name) to view events. See Experimental.
- The event is added to the event queue with: key, count, sum, dur, segmentation, timestamp, hour, dow, id, and cvid, pvid or peid. See Event Queue in SDK Storage and Requests.
- The internal events listed under Immediate Flush Events (see General Information) are sent right away: after recording one, the event queue is moved into a request.

For instance method **recordPastEvent**

```text
CountlyInstance.recordPastEvent(key: String, segmentation: Map<String, Object>, count: int, sum: double, dur: double, timestamp: long)
```

**Valid values**

- timestamp is the moment the event happened, in milliseconds since the epoch. A timestamp of 0 or less is ignored with a warning, and the event is recorded at the current time
- The other values are the same as for recordEvent

**Logic:** Records an event that happened earlier. It is for apps that keep their own record of what happened, for example while they were offline or before the SDK was started, and hand it over later.

- The event gets the given timestamp, used as given, and the hour and day of week of that moment in the device's time zone. The request that carries it still has its own time parameters (see Recording Time of Data)
- Otherwise it is recorded like recordEvent: validation, limits, filters, consent, "peid" and "cvid". These IDs link the event to the state at the time of the call, not to the time it happened
- It goes to the end of the event queue like any other event; the queue is not sorted by time
- Optional: not every SDK needs it. Offer it where apps may collect activity themselves and report it later. An SDK whose apps record everything as it happens can leave it out

For instance method **startEvent**

```text
CountlyInstance.startEvent(key: String)
```

**Logic:** Starts a timed event. The event key and the start time are stored.

- If a timed event with the same key is already running, the call is ignored and a warning is logged.
- The timed event runs until endEvent or cancelEvent is called for the same key.
- Timed events are kept in memory only; running timed events are lost when the app is closed.
- All running timed events are cleared when the device ID changes without merge, when the "events" consent is removed, and when the SDK is halted. They are kept when the device ID changes with merge.

For instance method **endEvent**

```text
CountlyInstance.endEvent(key: String, segmentation: Map<String, Object>, count: int, sum: double)
```

**Valid values**

- count defaults to 1
- sum defaults to 0

**Logic:** Ends a previously started timed event and records it.

- If no timed event with the given key is running, the call is ignored and a warning is logged.
- The duration ("dur") is the time in seconds between the start and this call.
- The event is recorded at the moment endEvent is called: its timestamp, hour and day of week are those of the end, like any event recorded at that moment. It is then in the right order after the events recorded while it was running.
- Otherwise it is recorded like recordEvent (validation, limits, peid).

For instance method **cancelEvent**

```text
CountlyInstance.cancelEvent(key: String)
```

**Logic:** Cancels a previously started timed event without recording it.

- If no timed event with the given key is running, the call is ignored and a warning is logged.
- The timed event entry is removed from the timed events map.

### General Information

Events are the basic Countly data reporting tool that conveys something has happened in the app. Common examples are: someone clicked a button, performed a specific action, etc.

Events can be grouped under two categories:

- Internal Events
- Developer provided Events (custom events)

Internal Events have a **[CLY]_** prefix in their **key** and are used for providing a **specific** kind of information (a feature) to the server. For example, the Views feature is reported as an internal Event and is displayed in its own section on the server (Analytics > Page Views).

Developer provided Events can be about any kind of information (**non specific**). All developer provided Events are displayed in an aggregate section (Events > All Events).

An Event has the following properties:

- key - Mandatory, non empty string
- count - Mandatory, integer, minimum 1, defaults to 1
- sum - Optional, number, can be negative
- dur - Optional, number of seconds, minimum 0
- segmentation - Optional, object with key-value pairs
- timestamp, hour, dow - Mandatory, the time when the event was recorded (see [Recording Time of Data](../sdk-development-guide.md#recording-time-of-data))
- id - Mandatory, unique event ID, generated internally
- pvid - Mandatory for the view internal event only, previous view ID, tracked internally
- cvid - Mandatory for all events except the view internal event, current view ID, tracked internally
- peid - Mandatory for custom events only, the ID of the previous custom event (empty for the first one), tracked internally
- cly_v - Mandatory if **enableVisibilityTracking** is called, added to **segmentation**, indicates whether the app is in the foreground or background; not added to the view internal end events; tracked internally
- cly_pen - Mandatory if **enablePreviousNameRecording** is called, added to **segmentation**, previous event name, only added to custom events, tracked internally
- cly_pvn - Mandatory if **enablePreviousNameRecording** is called, added to **segmentation**, previous view name, only added to view internal events, tracked internally
- cly_cvn - Mandatory if **enablePreviousNameRecording** is called, added to **segmentation**, current view name, only added to custom events, tracked internally

**Event ID Generation:** Each event gets a unique ID, for example 6 bytes from a secure random generator, base64-encoded, followed by the millisecond timestamp. The server stores it with the event and uses "id", "cvid", "pvid" and "peid" to link events to each other and to views.

More on Event formatting and information about the feature can be found in the documents below:

- [API Reference](https://api.count.ly/api/core/bulk/ingestion)
- [Events](https://support.countly.com/hc/en-us/articles/4403721560857)

Here are some examples:

**User logged into the game:**

```text
{ key: 'login', count: 1 }
```

**User completed a level in the game with a score of 500:**

```text
{ key: 'level_completed', count: 1, segmentation: { level: 2, score: 500 } }
```

**User purchased something in the app worth 2.99 on the main screen:**

```text
{ key: 'purchase', count: 1, sum: 2.99, dur: 30, segmentation: { screen: 'main' } }
```

Your SDK should provide methods to cover these combinations, either by default values or by function parameter overloading, as the recordEvent forms under Exposed Methods show.

**Event Queue Threshold:** events are combined into one request when the queue reaches the threshold (`setEventQueueSizeToSend`, 100 by default, server key `eqs`), or on a browser SDK's short heartbeat; see [Event Queue](../sdk-development-guide.md#event-queue).

**Immediate Flush Events:** Certain internal events bypass the queue threshold and trigger an immediate flush: NPS events (`[CLY]_nps`), Survey events (`[CLY]_survey`), Rating events (`[CLY]_star_rating`), and Push action events (`[CLY]_push_action`). They report that a feedback widget was answered or closed, or that a notification was tapped. Sending them at once lets the server stop offering a widget the user has answered, and keeps a tap that is followed by the app closing. Other internal events do NOT trigger an immediate flush.

### Networking and Params

Event request structure is:

```text
events : json array containing event objects
event object: {
    "key": "EVENT_NAME",
    "count": EVENT_COUNT,
    "sum": EVENT_SUM,
    "dur": EVENT_DUR,
    "segmentation": EVENT_SEGMENTATION,
    "timestamp": EVENT_TIMESTAMP,
    "hour": HOUR,
    "dow": DoW,
    "id": EVENT_ID,
    "cvid": CURRENT_VIEW_ID,    // or "pvid" for the view event
    "peid": PREVIOUS_EVENT_ID   // custom events only
}
```

Event requests are sent to the **"/i"** endpoint, through the **request queue**.

```text
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'events=[{"key":"purchase","count":1,"sum":2.99,"dur":30,"segmentation":{"screen":"main"},"timestamp":1761638400000,"hour":10,"dow":2,"id":"T0QxZ2kq1761638400000","cvid":"view-123","peid":""}]'
```

### Storage

Events have their own queue, the [event queue](../sdk-development-guide.md#event-queue). It is written to persistent storage on every change, so that recorded events survive the app being closed before they are sent. When the threshold is reached, the events are moved into a request in the request queue.

Running timed events are kept in memory only (see Timed Events).

### Consent

Custom events and timed events depend on the "events" consent. Internal events depend on the consent of their own feature instead (see Internal Events).

### Internal Events

The call for recording events should support recording Countly internal events. If consent is required, the ability to record them is governed only by their respective feature consents; it is in no way influenced by the "events" consent. If consent for a feature is given and "recordEvent" is used to record that feature's internal event, it is recorded even if no "events" consent is given. If consent for a feature is not given and "recordEvent" is used to record its internal event, it is not recorded even if "events" consent is given. If no consent is required, they are recorded as well.

At the current moment there are the following internal events and their respective required consent:

- **[CLY]_nps** - "feedback" consent
- **[CLY]_survey** - "feedback" consent
- **[CLY]_star_rating** - "star-rating" or "feedback" consent
- **[CLY]_view** - "views" consent
- **[CLY]_orientation** - "users" consent
- **[CLY]_push_action** - "push" consent
- **[CLY]_action** - "clicks" or "scrolls" consent
- **[CLY]_content_shown** and **[CLY]_content_interacted** - "content" consent; a content page records them (see Content Zone)

A "[CLY]_" key that is not in this list is treated as a custom event: it needs the "events" consent.

Browser SDKs also record `linkClick` events themselves (see [Link Tracking](../sdk-development-guide.md#link-tracking)). Their key has no "[CLY]_" prefix, so the server shows them with the custom events, but they need the "clicks" consent instead of "events".

Example 1:

1. "events" consent is given, but "views" consent is not given
2. dev calls "recordEvent('[CLY]_view')"
3. event is not recorded

Example 2:

1. "events" consent is given, and "views" consent is also given
2. dev calls "recordEvent('[CLY]_view')"
3. event is recorded

Example 3:

1. "events" consent is not given, but "views" consent is given
2. dev calls "recordEvent('[CLY]_view')"
3. event is recorded

### Timed Events

Time can be reported with the **dur** property of an event. It is good practice to let the developer measure periods with the SDK API: startEvent, endEvent and cancelEvent, described under Implementation Details.

If possible, the SDK may provide a way to start multiple timed events with the same key, such as returning an event instance from the start method and calling the end method on that instance. Otherwise a key has at most one running timed event, as those methods describe.
