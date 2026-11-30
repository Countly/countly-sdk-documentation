---
title: "SDK Development Guide > Experimental"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../sdk-development-guide.md
---

## Experimental

This section describes features that are under development and in a prototype phase. They are turned on through the experimental part of the config, and their names and the data they record can still change.

### Visibility Tracking

```text
CountlyConfig.experimental.enableVisibilityTracking()
```

**Logic:** Enables visibility tracking for events and views. When enabled, the SDK tracks whether the app is in the foreground or background at the time an event or view is created, and records this as part of the data.

- Every event the SDK records gets "cly_v" in its segmentation: 1 when the app is in the foreground, 0 when it is in the background. Anything but the background counts as foreground, for example an app under a system dialog.
- A view gets it in the event sent when the view starts. The event sent when a view ends doesn't get it.
- Browser SDKs use the visibility of the page: 1 while the page is visible.
- The key is added after the segmentation filters and the internal limits, so neither removes it.

### Previous Name Recording

```text
CountlyConfig.experimental.enablePreviousNameRecording()
```

**Logic:** Enables recording of the previous view name for view events and the current view name for custom events. This adds contextual navigation information to the recorded data.

- View events get "cly_pvn": the name of the view shown before this one.
- Custom events get "cly_cvn": the name of the view shown when the event is recorded, and "cly_pen": the key of the previous custom event.
- A value that doesn't exist yet, such as the previous view of the first view, is sent as an empty string.
- The SDK's own events other than views (keys starting with "[CLY]_") don't get these keys, and they don't count as the previous event.
- The keys are added after the segmentation filters and the internal limits.

The server stores these keys as ordinary segmentation.
