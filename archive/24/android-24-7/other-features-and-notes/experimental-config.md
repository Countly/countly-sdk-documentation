---
title: "Android (24.7) > Other Features and Notes > Experimental Config"
id: 18156925767068
url: https://support.countly.com/hc/en-us/articles/18156925767068-Android-24-7
section: "SDK Archive"
edited_at: 2026-11-03T19:15:35Z
page: ../../android-24-7.md
---

### Experimental Config

> [!WARNING]
> **Note:** This is an experimental feature available from version 24.7.5!

The ConfigExperimental interface provides experimental configuration options for enabling advanced features like view name recording and visibility tracking. These features are currently in a testing phase and might change in future versions.

```java
CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.experimental.enableViewNameRecording().enableVisibilityTracking();
```

This class allows enabling two experimental features:

- Previous Name Recording
- Visibility Tracking

When you enable previous name recording, it will add previous view name to the view segmentations (cly_pvn) and previous event name to the event segmentations (cly_pen).

```java
countlyConfig.experimental.enablePreviousNameRecording()
```

When you enable visibility tracking, it will add a parameter (cly_v) to each recorded event's segmentation about the visibility of the app at the time of its recording.

```java
countlyConfig.experimental.enableVisibilityTracking()
```
