---
title: "SDK Development Guide > Content Zone"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../sdk-development-guide.md
---

## Content Zone

Content is server-driven, HTML-based content (made with the dashboard's content builder) that the SDK fetches periodically and displays as an overlay on top of the application. The feature is for SDKs that can show a web view: mobile, desktop and browser SDKs.

### Exposed Methods

**Config Methods**

```text
CountlyConfig.content.setGlobalContentCallback(callback: ContentCallback)
CountlyConfig.content.setZoneTimerInterval(zoneTimerIntervalSeconds: int)
CountlyConfig.content.setContentUrlHandler(handler: ContentUrlHandler)
CountlyConfig.content.setAllowedLinkSchemes(schemes: String[])
CountlyConfig.content.enableReloadOnStall()
CountlyConfig.content.setReloadOnStallTimeout(milliseconds: int)
CountlyConfig.content.disableZoom()
CountlyConfig.content.disableRotation()
CountlyConfig.content.disableAutoContentTriggers()
```

**Instance Methods**

```text
CountlyInstance.enterContentZone()
CountlyInstance.exitContentZone()
CountlyInstance.refreshContentZone()
CountlyInstance.previewContent(contentId: String)
CountlyInstance.setGlobalContentSegmentation(segmentation: Map<String, Object>)
```

### Implementation Details

For config method **setGlobalContentCallback**

```text
CountlyConfig.content.setGlobalContentCallback(callback: ContentCallback)
```

**Logic:** Registers a global callback to be notified about content lifecycle events. The callback is called when a content is completed or closed by the user.

The callback's signature is **ContentCallback**:

```text
ContentCallback {
  void onContentCallback(ContentStatus contentStatus, Map<String, Object> contentData)
}

// Parameters
- contentStatus, one of the values: COMPLETED, CLOSED
  - COMPLETED: the user completed the content interaction
  - CLOSED: the user dismissed/closed the content
- contentData, associated data for the content event
```

For config method **setZoneTimerInterval**

```text
CountlyConfig.content.setZoneTimerInterval(zoneTimerIntervalSeconds: int)
```

**Valid values:** At least 15 seconds. Default is 30 seconds

**Logic:** Sets the interval for automatic content fetch requests while in a content zone. The SDK periodically checks the server for new content at this interval. Server override: SDK Behavior Settings key "czi".

For config method **setContentUrlHandler**

```text
CountlyConfig.content.setContentUrlHandler(handler: ContentUrlHandler)
```

**Logic:** Registers a handler that is called when content (or a feedback widget) opens a link. The handler receives the URL and returns true if the app handled it, for example by routing its own deep link to the right screen. If it returns false, or no handler is set, the SDK opens the link itself (see Links).

For config method **setAllowedLinkSchemes**

```text
CountlyConfig.content.setAllowedLinkSchemes(schemes: String[])
```

**Logic:** Sets the URI schemes that links from content and feedback widgets may open, matched without regard to case, for example ["https", "myapp"]. When the list is empty (the default), any scheme except the dangerous ones is allowed (see Links).

For config methods **enableReloadOnStall** and **setReloadOnStallTimeout**

```text
CountlyConfig.content.enableReloadOnStall()
CountlyConfig.content.setReloadOnStallTimeout(milliseconds: int)
```

**Valid values:** milliseconds: a whole number of at least 1, default 1000 (1 second)

**Logic:** Off by default. When on, a content page that has not appeared within the stall timeout is reloaded instead of being left to wait. A reload reuses the warm connection and the files that already arrived, which recovers loads that fail because a server or CDN drops a burst of parallel connections.

- A critical file (JavaScript, CSS or an image, see Display Behavior) that fails to load is retried at most 2 times before the content is closed
- The content must still appear within 60 seconds of the web view being created, or it is closed. Reloads don't restart this limit
- setReloadOnStallTimeout is used only together with enableReloadOnStall

For config method **disableZoom**

```text
CountlyConfig.content.disableZoom()
```

**Logic:** Stops the user from zooming the content web view (pinch and double tap). The page's own width and initial scale stay as the page sets them. Zoom is allowed by default.

For config method **disableRotation**

```text
CountlyConfig.content.disableRotation()
```

**Logic:** Places content with the portrait layout ("p" of the server's "geo") whatever the device orientation is, and doesn't place it again when the device rotates. By default content follows the device orientation. Feedback widgets are not affected.

For config method **disableAutoContentTriggers**

```text
CountlyConfig.content.disableAutoContentTriggers()
```

**Logic:** The SDK doesn't ask the server for the content triggers ("jt", see [Content Triggers](../sdk-development-guide.md#content-triggers)) and ignores them if they come, so it asks for content only through the content zone and the app's own calls. The journey trigger events and views ("jte", "jtv") then apply. Content triggers are asked for and followed by default.

For instance method **enterContentZone**

```text
CountlyInstance.enterContentZone()
```

**Logic:** Enables content fetching and updates for the user.

- If the app turned off the SDK's web views (disableWebView, see Init Configuration), the call is omitted with a warning
- If the SDK is already in the content zone, the call is omitted
- Starts a periodic timer that fetches content from the server at the configured interval
- On the first call right after the SDK is initialized, the first fetch waits 4 seconds, to let the app finish loading
- When content is received, it is displayed as an overlay on the current screen that is always on top
- After content is closed, the SDK waits 2 intervals before the next fetch

For instance method **exitContentZone**

```text
CountlyInstance.exitContentZone()
```

**Logic:** Disables content fetching and updates for the user.

- Stops the periodic content fetch timer
- Removes and destroys any currently displayed content overlay
- Resets the content zone state

For instance method **refreshContentZone**

```text
CountlyInstance.refreshContentZone()
```

**Logic:** Triggers a manual refresh of the content zone.

- If the "rcz" (refresh content zone) SDK Behavior Setting is disabled, the call is omitted
- If content is already being displayed, the call is omitted
- Sends the stored requests first, so that the server knows the latest events, then re-enters the content zone

For instance method **previewContent**

```text
CountlyInstance.previewContent(contentId: String)
```

**Valid values:** contentId: the 24-character hexadecimal ID of the content

**Logic:** Previews a specific content by its ID without starting periodic updates.

- Performs a one-time fetch for the given content ID
- The content_id and preview=true parameters are added to the request
- If content is already being displayed, the call is omitted
- Needs server version 26.01.8 or later; older servers ignore the preview parameters and answer as for a normal fetch

For instance method **setGlobalContentSegmentation**

```text
CountlyInstance.setGlobalContentSegmentation(segmentation: Map<String, Object>)
```

**Valid values:** segmentation is nullable; null clears it

**Logic:** Sets segmentation that is added to what content and feedback widgets record:

- every event recorded by content
- feedback widgets: the SDK passes it to the widget page in the "sg" field of the widget URL's custom parameter, so that the page adds it to the answers it records, and adds it to the "closed" events and manual results it records itself (see User Feedback)

The event's own segmentation keys win, and internal limits apply, so the global keys are the first to be dropped when the limit is reached.

### Server Settings

The server can control the content zone through the [SDK Behavior Settings](../sdk-development-guide.md#sdk-behavior-settings):

- **"ecz"** (enter content zone) - decides only whether the SDK enters the content zone at init. When "ecz" is on in the settings in use at init, the SDK enters the content zone by itself, as if the app called enterContentZone. When no settings were stored at init (the first start), the first behavior settings answer of the run decides. Leaving offline mode counts as the end of init, because an SDK that starts in offline mode finishes its start-up only then: the SDK enters the content zone if "ecz" is on in the settings in use at that moment. Any other change of "ecz" takes effect at the next init. "ecz" never exits the content zone and has no other effect.
- **"czi"** - the zone timer interval in seconds.
- **"rcz"** - whether refreshContentZone works.
- **"jt"** (content triggers) - what makes the SDK ask for content right away, filled by the server from the app's journeys and campaigns. It isn't one of the settings: it comes next to "c" in the answer, when the SDK asks for it. See [Content Triggers](../sdk-development-guide.md#content-triggers).
- **"jte"** and **"jtv"** (journey trigger events and views, deprecated) - event keys and view names set by hand that work like those of "jt", followed only while the SDK has no "jt".

### Content Triggers

A journey or a campaign can show content as soon as the user does something, for example right after a purchase or when a new session begins. So that this content doesn't wait for the zone timer, the server lists what starts it in the key "jt" of the SDK Behavior Settings answer, and the SDK asks for content right away when it records one of them.

```text
"jt": {
  "e": ["purchase", "[CLY]_view", "[CLY]_session"],
  "v": ["Checkout"],
  "p": ["custom.plan"]
}
```

- "e" holds keys. The SDK compares each one with what it records:

  - an event key: the app records that event. The SDK's own events count too: "[CLY]_view" (a view of any name, when it starts and when it ends), "[CLY]_star_rating", "[CLY]_nps", "[CLY]_survey" and "[CLY]_push_action"
  - "[CLY]_session": a new session begins, that is the SDK creates a begin session request. A session that continues, for example on the next page of a website visit, doesn't count
  - "[CLY]_property_update": the SDK sends user properties of any name (user details or custom user properties)
  - "[CLY]_crash": the SDK records an error in the running app (a handled exception, a non-fatal error, or an error on a web page). A fatal crash that the SDK saved in an earlier run and sends at the next app start doesn't count
  - "[CLY]_consent": the SDK sends a consent change
- "v" holds view names: a view whose whole name is in the list, when it starts and when it ends.
- "p" holds user properties: the SDK sends one of them, a user detail such as "email", or "custom." and the key of a custom property, such as "custom.plan". The server lists the properties a journey's condition names, and "[CLY]_property_update" only for a journey that reacts to a change of any property.
- The server leaves out a list that is empty, so each of "e", "v" and "p" can be absent; an absent list is an empty list.

"jt" isn't one of the settings in "c": it comes next to them, and only when the SDK asks for it by adding jt=1 to its behavior settings request (see Networking and Params under [SDK Behavior Settings](../sdk-development-guide.md#sdk-behavior-settings)), because older SDKs reject an answer with other top-level keys. The server sends it also while behavior settings are turned off for the app, and sends an empty object when there are no content triggers. Unlike the other top-level keys of the answer, it is the same for every user of the app, so it is stored with the answer and can be provided with the behavior settings at init.

Matching is exact, on the event key and the view name as the app passed them, before the internal limits cut them. A key for something the SDK doesn't record is ignored, and so is a value of the wrong type (with a warning). An answer without "jt" (from an older server, or when the server could not read the triggers in time) means there are no content triggers. "jt" isn't set in the dashboard: the server fills it from the app's active journeys and campaigns and leaves out what the SDK can't see happen (for example a cohort entry), so that content keeps coming with the zone timer.

When the SDK records something listed:

1. It moves the events it holds into the request queue and sends the queued requests, in order, right away. Before it sends each queued request, it checks that it may send: no other queued request is on its way, the backoff mechanism doesn't pause the requests, the failed-request cool-down isn't running, and, in a browser SDK, no other tab holds the queue. It checks every 500 milliseconds, at most 5 times (2.5 seconds). In offline mode, when it still may not send after the last check, or when a queued request fails, the round ends without a content request, and the content zone timer picks the content up.
2. Then it sends a content request (/o/sdk/content, see Networking and Params). When that request displays nothing, because the server answers that there is no content, the request fails, or the answer has no "html" or no "geo", the SDK sends the content request again 1 second later, up to 3 content requests in a round, because the server may still be processing what triggered it. The behavior settings request and the queued requests are not sent again.
3. Content that arrives is displayed as in the content zone.

- Content triggers apply only while the app wants the content zone, that is after the app called enterContentZone, or after the SDK entered the content zone at init because "ecz" was on, so that content never shows on a page or screen that is not ready for it. They don't enter the zone themselves, and refreshContentZone and "rcz" are not involved.
- A view is a trigger twice: when it starts (the "[CLY]_view" event with "visit": 1) and when it ends (the "[CLY]_view" event with "dur"), because a journey can depend on the start of a view or on its end, and the server knows how long a view lasted only from the second event.
- Nothing is asked for while content is displayed, without the "content" consent, or after the app called exitContentZone, until it calls enterContentZone again.
- Something recorded before the first behavior settings answer of the run arrives is checked again when that answer arrives, if the settings in use did not list it, so that content for a first session, which begins before the answer, is still asked for.
- The same trigger starts another round only after a gap: 60 seconds for one that can happen often ("[CLY]_view" from "e" for a view of any name, "[CLY]_property_update" for any user property, "[CLY]_crash"), 10 seconds for any other (a listed event key, view name or user property, a new session, a consent change). The start and the end of a view are separate triggers, each with its own gap, so that a journey that depends on the end of a view isn't held back by the gap of its start. The SDK keeps the time of each trigger's last round in its storage, so the gap holds after a restart and across the pages of a website. A trigger inside its gap neither sends the queued requests nor sends a content request; the content zone timer still picks its content up.
- A trigger recorded while a round is going on doesn't start a second one in parallel and doesn't send the queue early; one more round follows when the current one ends. Only one round asks for content at a time: when a new round asks, the remaining requests of an older one are dropped.
- With disableAutoContentTriggers, the SDK doesn't ask for "jt" and ignores it.

The journey trigger events and views ("jte" and "jtv", lists of event keys and view names an operator set by hand) are deprecated. They work the same way, with the same gaps, for custom events and for views (a listed view when it starts and when it ends), and, as before, also while the content zone is not wanted, but only while the SDK has no "jt": with an older server, or with disableAutoContentTriggers. Once an answer has "jt", even an empty one, the SDK ignores them. The dashboards mark them deprecated.

### Networking and Params

Content fetch requests consist of the base request parameters and the following parameters:

```text
resolution: JSON object with portrait and landscape screen dimensions
  {
    "p": {"w": portraitWidth, "h": portraitHeight},
    "l": {"w": landscapeWidth, "h": landscapeHeight}
  }
  Dimensions are in dp (density-independent pixels)
la: device language code (e.g., "en", "de")
content_id: (optional) specific content ID for preview
preview: (optional) "true" when previewing specific content
```

The server also accepts `resolution` in the long form (`{"portrait": {"width", "height"}, "landscape": {...}}`) and answers a malformed one with 400 "Invalid resolution format". It takes the platform from the user's profile and ignores any other parameter (for example `method`, `category` or `dt`).

Content fetch requests are sent to the "**/o/sdk/content**" endpoint.

Content fetch requests are **directly** sent to the server; they are not added to the request queue (see [Immediate Requests](../sdk-development-guide.md#immediate-requests)).

```text
# Common way to fetch content
curl --request POST \
  --url 'https://YOUR_SERVER/o/sdk/content' \
  --data 'resolution={"p":{"w":360,"h":640},"l":{"w":640,"h":360}}' \
  --data 'la=en'

# Preview specific content
curl --request POST \
  --url 'https://YOUR_SERVER/o/sdk/content' \
  --data 'resolution={"p":{"w":360,"h":640},"l":{"w":640,"h":360}}' \
  --data 'la=en' \
  --data 'content_id=0123456789abcdef01234567' \
  --data 'preview=true'
```

Response would look like this:

```text
{
  "html": "<URL of content>",
  "geo": {
    "p": {
      "x": 0,
      "y": 0,
      "w": 360,
      "h": 640
    },
    "l": {
      "x": 0,
      "y": 0,
      "w": 640,
      "h": 360
    }
  }
}
```

The response contains "html" (the URL of the content to display) and "geo" (placement coordinates for portrait "p" and landscape "l" orientations). Coordinates x, y, w, h are in dp and must be converted to pixels using the screen density. The response is valid only if both "geo" and "html" are present; other fields can be ignored.

When there is no content to show, the server answers with HTTP 200 and a "result" message instead, for example `{"result": "No content block found!"}`. The SDK logs it, shows nothing, and keeps the timer running.

### Consent

The feature depends on the "content" consent.

If consent is revoked, the content zone is exited and any displayed content is removed.

### Display Behavior

Content is displayed as a web view (or iframe) overlay on top of the current screen. If the app turned off the SDK's web views (`disableWebView`, see [Web View UI](../sdk-development-guide.md#web-view-ui)), no content is shown. The overlay supports two display modes, set with `CountlyConfig.setWebviewDisplayOption`, which applies to feedback widgets as well:

- **IMMERSIVE** (default) - Full screen content using total device dimensions
- **SAFE_AREA** - Content respects device safe area insets (notch, status bar, etc.)

The overlay handles orientation changes by keeping separate portrait and landscape configurations. It must always be on top of all views, and it stays on top when the app changes screens.

The overlay has a mechanism to wait until the web view or iframe is fully loaded, including its critical files (JavaScript, CSS and images: js, css, png, jpg, jpeg and webp). If one of them fails to load, an SSL error occurs, or 60 seconds pass while waiting for the content URL or its resources, the content is closed and content fetching continues. With `enableReloadOnStall`, the SDK reloads a load that stalls instead, which can recover loads that fail because the server dropped the first burst of connections (see the config method above). While waiting for content to load, the SDK must not block the UI: the underlying app keeps working.

Content is not shown while a feedback widget is displayed.

### Links

When content asks to open a link:

- If the app registered a URL handler (`setContentUrlHandler`), it gets the link first. If it returns true, the SDK does nothing else.
- Otherwise the SDK opens the link in the device browser, or a new tab in browsers.
- Links with dangerous schemes are never opened: "file", "content", "javascript", "jar", "zip", "intent" and "data". If the app set allowed schemes (`setAllowedLinkSchemes`), only those are opened.

### Content Communication Protocol

Content displayed in the overlay (web view or iframe) communicates with the SDK in both directions. This allows server-driven content to trigger SDK actions and receive layout updates from the host environment.

#### Messages FROM Content TO SDK

The content sends messages to the SDK to trigger actions. Each message is an object with one or more of the following fields:

```text
// Close the content overlay
{
  "close": 1
}

// Open a URL in the device browser or a new tab
{
  "link": "https://example.com"
}

// Record one or more analytics events
{
  "event": [
    { "key": "eventName1", ... },
    { "key": "eventName2", ... }
  ]
}

// Resize the content overlay to new dimensions (overrides server geo)
{
  "resize_me": {
    "p": { "x": 0, "y": 0, "w": 360, "h": 400 },
    "l": { "x": 0, "y": 0, "w": 640, "h": 300 }
  }
}
```

Fields may be combined in a single message. Events in the "event" field are recorded with the global content segmentation (see setGlobalContentSegmentation): [CLY]_content_shown and [CLY]_content_interacted are internal events of the content feature and need the "content" consent (see Internal Events in Events); any other key is recorded as a custom event. The SDK processes all present fields. Coordinates in `resize_me` follow the same dp-based format as the server `geo` response. If "close" is received together with other actions, the other actions are done first, and close takes effect last.

How messages travel depends on the platform:

- **App SDKs** - the content navigates to a URL whose query string contains `cly_x_action_event=1`, the action (`action=event`, `link` or `resize_me`) with its fields, and `close=1` to close. The SDK intercepts this navigation in the web view it created and does not load the URL.
- **Browser SDKs** - the content sends the message object with `postMessage`.

#### Messages FROM SDK TO Content

The SDK notifies content of environment changes so it can adapt its layout:

```text
// Sent when the viewport or device orientation changes
{
  "type": "resize",
  "width": currentViewportWidth,
  "height": currentViewportHeight
}
```

Resize messages are debounced (typically ~200ms) to avoid flooding the content on rapid orientation changes.

#### Origin Validation

A browser SDK validates the origin of incoming messages against a configurable allow-list. The base SDK server URL is always included in the list. Additional origins can be added at initialization time. Messages from unlisted origins are silently ignored.

An app SDK accepts messages only from the content web view it created itself.

### Platform-Specific Request Parameters

In addition to the common parameters listed under Networking and Params, browser SDKs include these fields in content fetch requests:

```text
cly_ws: 1                          // Identifies request as a browser SDK content request
cly_origin: window.location.origin // The origin of the page loading content
```

### Device ID Change

On a device ID change without merge, the content zone is exited and any displayed content is removed. With merge, the content zone continues. After leaving offline mode, the SDK enters the content zone again if the server's "ecz" setting is on.
