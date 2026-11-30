---
title: "SDK Development Guide > View Tracking"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../sdk-development-guide.md
---

## View Tracking

### Exposed Methods

**Config Methods**

```text
CountlyConfig.views.enableAutomaticViewTracking()
CountlyConfig.views.enableAutomaticViewShortNames()
CountlyConfig.views.setAutomaticViewTrackingExclusions(exclusions: List)
CountlyConfig.views.setGlobalViewSegmentation(segmentation: Map<String, Object>)
CountlyConfig.views.setTrackOrientationChanges(enabled: boolean)
CountlyConfig.views.disableViewRestartForManualRecording()
```

**Instance Methods**

```text
String CountlyInstance.startAutoStoppedView(viewName: String)
String CountlyInstance.startAutoStoppedView(viewName: String, viewSegmentation: Map<String, Object>)
String CountlyInstance.startView(viewName: String)
String CountlyInstance.startView(viewName: String, viewSegmentation: Map<String, Object>)
CountlyInstance.stopViewWithName(viewName: String)
CountlyInstance.stopViewWithName(viewName: String, viewSegmentation: Map<String, Object>)
CountlyInstance.stopViewWithID(viewID: String)
CountlyInstance.stopViewWithID(viewID: String, viewSegmentation: Map<String, Object>)
CountlyInstance.pauseViewWithID(viewID: String)
CountlyInstance.resumeViewWithID(viewID: String)
CountlyInstance.stopAllViews(viewSegmentation: Map<String, Object>)
CountlyInstance.addSegmentationToViewWithID(viewID: String, viewSegmentation: Map<String, Object>)
CountlyInstance.addSegmentationToViewWithName(viewName: String, viewSegmentation: Map<String, Object>)
CountlyInstance.setGlobalViewSegmentation(segmentation: Map<String, Object>)
CountlyInstance.updateGlobalViewSegmentation(segmentation: Map<String, Object>)
```

### Implementation Details

For config method **enableAutomaticViewTracking**

```text
CountlyConfig.views.enableAutomaticViewTracking()
```

**Logic:** Enables automatic view tracking during SDK initialization.

- When enabled, the SDK hooks into the platform's lifecycle to detect screen/view changes
- Each screen transition automatically starts an auto-stopped view using the screen's identifier (e.g., Activity class name on Android, ViewController name on iOS)
- The previous auto-stopped view is automatically stopped when a new screen appears
- Automatic views use global view segmentation if set
- While automatic view tracking is active, manual view calls (start, stop, pause, resume) are ignored with a warning, so that the two do not record the same screen

Server override: SDK Behavior Settings key "avt" turns automatic view tracking on and off; key "vt" turns all view tracking off.

For config method **enableAutomaticViewShortNames**

```text
CountlyConfig.views.enableAutomaticViewShortNames()
```

**Logic:** When automatic view tracking is enabled, this option controls the view name format.

- When enabled: uses the short/simple class name (e.g., "MainActivity")
- When disabled (default): uses the full qualified name (e.g., "com.example.MainActivity")
- Only affects automatically tracked views, not manually started views

For config method **setAutomaticViewTrackingExclusions**

```text
CountlyConfig.views.setAutomaticViewTrackingExclusions(exclusions: List)
```

**Logic:** Excludes specific screens/views from automatic view tracking.

- Excluded screens will not trigger automatic view start/stop events
- Only applies when automatic view tracking is enabled
- Useful for splash screens, loading screens, or internal framework screens

For config method **setTrackOrientationChanges**

```text
CountlyConfig.views.setTrackOrientationChanges(enabled: boolean)
```

**Logic:** Enables or disables orientation change tracking. Default is true.

- When enabled, orientation changes are tracked as "[CLY]_orientation" events
- Requires "users" consent (not "views" consent)
- The initial orientation is reported on session begin

For config method **disableViewRestartForManualRecording**

```text
CountlyConfig.views.disableViewRestartForManualRecording()
```

**Logic:** Prevents manually recorded views from restarting on foreground transitions.

- By default, all views (including manual) restart when the app returns to foreground
- When this is enabled, only automatically tracked views restart on foreground
- Manual views that were stopped on background will NOT be restarted

For instance method **startAutoStoppedView**

```text
String CountlyInstance.startAutoStoppedView(viewName: String, viewSegmentation: Map<String, Object>)
```

**Valid values:** An invalid viewName makes the call return null

**Logic:** Starts a view that will be automatically stopped when a new view starts (auto-stopped view).

- Only one auto-stopped view can be active at a time
- When a new auto-stopped view starts, the previously active auto-stopped view is stopped
- Returns a unique view ID string
- Records a view start event (see View Structure), with the global view segmentation and the call's own segmentation merged in
- Requires view tracking allowed by the SDK Behavior Settings ("vt")

For instance method **startView**

```text
String CountlyInstance.startView(viewName: String, viewSegmentation: Map<String, Object>)
```

**Valid values:** An invalid viewName makes the call return null

**Logic:** Starts a manually managed view. Multiple manual views can be active simultaneously.

- Manual views are NOT auto-stopped when a new view starts
- They must be explicitly stopped using stopViewWithID or stopViewWithName
- Returns a unique view ID string
- Records a view start event (see View Structure), with the global view segmentation and the call's own segmentation merged in
- Requires view tracking allowed by the SDK Behavior Settings ("vt")

For instance method **stopViewWithName**

```text
CountlyInstance.stopViewWithName(viewName: String, viewSegmentation: Map<String, Object>)
```

**Logic:** Stops a view by its name. If multiple views share the same name, the last one started is stopped.

- Otherwise works like stopViewWithID
- If no view with that name exists, the call is ignored and a warning is logged

For instance method **stopViewWithID**

```text
CountlyInstance.stopViewWithID(viewID: String, viewSegmentation: Map<String, Object>)
```

**Logic:** Stops a view by its view ID (returned from startView/startAutoStoppedView).

- The ID returned by the start call keeps working for the whole life of the view, also after the view was started again on returning to the foreground
- Duration is calculated in seconds since the view was started or last resumed
- If the view is paused, its time was already reported when it was paused, so the end event carries a duration of 0
- A "[CLY]_view" event is recorded with the calculated duration and no "visit" key (end event)
- Custom segmentation is merged with global view segmentation for the end event
- The view entry is removed from the active views map
- If no view with that ID exists, the call is ignored and a warning is logged
- Requires view tracking allowed by the SDK Behavior Settings ("vt")

For instance method **pauseViewWithID**

```text
CountlyInstance.pauseViewWithID(viewID: String)
```

**Logic:** Pauses a running view.

- Reports the time so far with a view end event (duration, no "visit" key)
- Stops counting time; the view stays in the active views map
- If the view is already paused or does not exist, the call is ignored with a warning

For instance method **resumeViewWithID**

```text
CountlyInstance.resumeViewWithID(viewID: String)
```

**Logic:** Resumes a previously paused view.

- Starts counting time again; no new start event is recorded
- If the view is not paused or does not exist, the call is ignored with a warning

For instance method **stopAllViews**

```text
CountlyInstance.stopAllViews(viewSegmentation: Map<String, Object>)
```

**Logic:** Stops all currently running views, both auto-stopped and manually managed.

- Each view's duration is calculated individually
- The provided segmentation is added to each stopped view

For instance method **addSegmentationToViewWithID**

```text
CountlyInstance.addSegmentationToViewWithID(viewID: String, viewSegmentation: Map<String, Object>)
```

**Logic:** Adds or updates segmentation to an active view identified by its view ID.

- The segmentation is merged with the view's existing segmentation in memory
- It will be included when the view is stopped
- If no view with that ID exists, the call is ignored with a warning

For instance method **addSegmentationToViewWithName**

```text
CountlyInstance.addSegmentationToViewWithName(viewName: String, viewSegmentation: Map<String, Object>)
```

**Logic:** Adds or updates segmentation to an active view identified by its name.

- If multiple views share the same name, it updates the last one started
- The segmentation is merged with the view's existing segmentation in memory
- If no view with that name exists, the call is ignored with a warning

For instance method **setGlobalViewSegmentation**

```text
CountlyInstance.setGlobalViewSegmentation(segmentation: Map<String, Object>)
```

**Logic:** Replaces the global view segmentation entirely.

- Global segmentation is automatically added to all view events
- Overwrites any previously set global view segmentation

For instance method **updateGlobalViewSegmentation**

```text
CountlyInstance.updateGlobalViewSegmentation(segmentation: Map<String, Object>)
```

**Logic:** Merges the provided segmentation with the existing global view segmentation.

- New keys are added, existing keys are updated with new values
- Keys not in the provided map remain unchanged

### General Information

Reporting views allows you to analyze which views/screens/pages were visited by the app user and how long they spent on each. If it is possible to automatically determine when a user visits a specific view on your platform, the SDK should provide an option to automatically track views. Manual view tracking, with the view IDs described above, must also be available.

**View ID Tracking (pvid/cvid):** The SDK maintains a `currentViewID` and `previousViewID` internally. When a new view starts, the current view ID becomes the previous view ID. View events include a `pvid` (previous view ID) field. Non-view events (custom events and the other internal events) include a `cvid` (current view ID) field to track which view the event occurred in, and crash reports carry the same value as `_cvid` (see Crash Reporting).

**First View Flag:** The `"start": "1"` segmentation key is only set on the first view recorded in a session, and only if a session is currently running. This flag is reset when a session ends, so that the next session marks its own first view.

### Networking and Params

View data is sent as events through the standard event pipeline. Views use the internal event key `[CLY]_view` and are included in regular event requests to the **"/i"** endpoint. No separate view-specific requests are made.

- [API Reference](https://api.count.ly/api/core/bulk/ingestion)

The start and end events of a view (see View Structure for their fields and samples) go into the "events" parameter like any other event.

### Storage

Active views are held in memory (not persisted to disk). If the app is terminated unexpectedly, any in-progress view durations are lost. Global view segmentation provided via configuration is stored in memory for the lifetime of the SDK instance.

### Consent

The feature depends on "views" consent. Orientation tracking requires **"users"** consent, not "views" consent. If "views" consent is removed while views are running, all active views are stopped immediately.

### Background/Foreground View Management

When the app goes to the background, all running views are stopped with their accumulated duration and marked to start again (`willStartAgain`). When the app returns to the foreground, these views start again as new views with their original segmentation: a new start event with `"visit": "1"` is recorded, so each return to the app counts as a new visit of the view. The view IDs the developer holds keep working: the SDK maps them to the restarted views.

A config option `disableViewRestartForManualRecording` can be used to prevent the automatic restart of manually recorded views on foreground transitions.

### Device ID Change

When the device ID changes without merge, for example when one user logs out and another logs in, the running views belong to the previous user:

- Before the ID changes, the SDK stops every running view, automatic and manual, and records their end events with the time so far. These end events go out under the old device ID, together with the other pending events.
- After the change, with automatic view tracking, the SDK starts a new view for the screen that is shown, under the new device ID, as long as the "views" consent allows it. While consent is required, the change removes all consent, so this view starts once the app gives the "views" consent again.
- Manual views are not started again: the app starts the views it needs for the new user. The view IDs the app held for the stopped views no longer work, and calls with them are ignored with a warning.
- Entering offline mode at runtime counts as a change without merge (see [Device ID Management](../sdk-development-guide.md#device-id-management)).
- With merge, the user stays the same, so the running views continue.

### Orientation Tracking

Orientation changes are tracked as a SEPARATE internal event with key `[CLY]_orientation`, NOT as part of view events. The event has a segmentation of `"mode": "portrait"` or `"mode": "landscape"`. Orientation tracking is on by default and requires **"users"** consent, not "views" consent. The initial orientation is sent on session begin.

### View Structure

View information is packaged into events. There are 2 kinds of view events:

- A **start event** to indicate a view was entered
- An **end event** to report the duration and indicate the view was exited (also sent when a view is paused)

All view events use the event key `[CLY]_view` and are sent with a `"count"` of `1`.

**Start event segmentation keys:**

- `"name"` - view name (e.g., "HomeScreen"). Truncated by maxKeyLength.
- `"segment"` - platform name, the same value as the "_os" metric (e.g., "Android", "iOS"); browser SDKs may leave it out, because the server fills it in from the browser's user agent
- `"view"` and `"domain"` - browser SDKs only: the page URL path and the host name
- `"visit"` - always set to `"1"` on view start
- `"start"` - set to `"1"` only for the first view in a session (requires a running session; the flag resets when the session ends)

**End event fields:**

- `"dur"` - view duration in seconds (event-level field, not segmentation)
- `"name"` - same view name as the start event
- No `"visit"` or `"start"` keys on end events

**View ID:** Each view is assigned a unique ID set as the event-level `"id"` field (not a segmentation key). The same ID links the start and end events for a given view. The ID format is platform-dependent (typically base64-encoded random bytes + timestamp).

**Reserved segmentation keys** (cannot be overridden by custom segmentation): `"name"`, `"visit"`, `"start"`, `"segment"`, `"bounce"`, `"exit"`, `"view"`, `"domain"`, `"dur"`.

A sample event for reporting the first view:

```text
events=[
    {
        "key": "[CLY]_view",
        "id": "AbCdEf1234567890",
        "count": 1,
        "pvid": "",
        "segmentation": {
            "name": "HomeScreen",
            "segment": "Android",
            "visit": "1",
            "start": "1"
        }
    }
]
```

Sample event for reporting this view's duration:

```text
events=[
    {
        "key": "[CLY]_view",
        "id": "AbCdEf1234567890",
        "count": 1,
        "dur": 30,
        "pvid": "",
        "segmentation": {
            "name": "HomeScreen",
            "segment": "Android"
        }
    }
]
```

### View Manual Reporting

The following outline shows the state a view implementation keeps and how the main calls use it. It follows the methods described above.

```text
class ViewData {
    String id;             // returned to the developer, links start and end events
    String name;
    Map segmentation;      // the view's own segmentation, re-applied on restart
    long startSeconds;     // 0 while the view is paused
    boolean autoStopped;   // true for views started with startAutoStoppedView
    boolean willStartAgain; // set when the app goes to the background
}

Map<String, ViewData> views;         // active views by ID
Map<String, String> restartedIds;    // ID the developer holds -> current ID
String currentViewId = "", previousViewId = "";
boolean firstViewInSession = true;      // reset when a session ends

String startView(String name, Map segmentation, boolean autoStopped) {
    if (autoStopped) stopTheRunningAutoStoppedView();  // only one at a time
    ViewData vd = new ViewData(newUniqueId(), name, segmentation, nowSeconds(), autoStopped);
    views.put(vd.id, vd);
    previousViewId = currentViewId;
    currentViewId = vd.id;
    // start event: name, segment, visit = "1", start = "1" only for the first view of a running session
    recordViewStartEvent(vd, firstViewInSession && sessionIsRunning());
    firstViewInSession = false;
    return vd.id;
}

void stopViewWithID(String id, Map segmentation) {
    ViewData vd = views.get(resolve(id));    // resolve follows restartedIds
    if (vd == null) { warn("no view with this ID"); return; }
    long dur = vd.startSeconds == 0 ? 0 : nowSeconds() - vd.startSeconds;
    recordViewEndEvent(vd, segmentation, dur);  // no visit, no start
    views.remove(vd.id);
}

void pauseViewWithID(String id) {
    ViewData vd = views.get(resolve(id));
    if (vd == null || vd.startSeconds == 0) { warn("not running"); return; }
    recordViewEndEvent(vd, null, nowSeconds() - vd.startSeconds);
    vd.startSeconds = 0;
}

void resumeViewWithID(String id) {
    ViewData vd = views.get(resolve(id));
    if (vd == null || vd.startSeconds != 0) { warn("not paused"); return; }
    vd.startSeconds = nowSeconds();
}

void onAppBackground() {
    for (ViewData vd : views.values()) {
        vd.willStartAgain = true;
        recordViewEndEvent(vd, null, vd.startSeconds == 0 ? 0 : nowSeconds() - vd.startSeconds);
    }
}

void onAppForeground() {
    for (ViewData vd : viewsMarkedToStartAgain()) {
        String newId = startView(vd.name, vd.segmentation, vd.autoStopped);
        restartedIds.put(vd.id, newId);    // the old ID keeps working
        views.remove(vd.id);
    }
}
```

Additionally, if your platform supports actions on views, such as clicks and scrolls, you may report them as well, with the `[CLY]_action` internal event (see [Heatmaps](../sdk-development-guide.md#heatmaps)).
