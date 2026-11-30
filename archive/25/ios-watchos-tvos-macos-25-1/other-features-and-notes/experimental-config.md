---
title: "iOS, watchOS, tvOS & macOS (25.1) > Other Features and Notes > Experimental Config"
id: 19627972441500
url: https://support.countly.com/hc/en-us/articles/19627972441500-iOS-watchOS-tvOS-macOS-25-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:32Z
page: ../../ios-watchos-tvos-macos-25-1.md
---

### Experimental Config

The ConfigExperimental interface provides experimental configuration options for enabling advanced features like view name recording and visibility tracking. These features are currently in a testing phase and might change in future versions.

This class allows enabling two experimental features:

- Previous Name Recording
- Visibility Tracking

When you enable previous name recording, it will add previous view name to the view segmentations (cly_pvn) and previous event name to the event segmentations (cly_pen).

**Objective-C**

```objectivec
config.experimental.enablePreviousNameRecording = YES;
```

**Swift**

```swift
config.experimental().enablePreviousNameRecording = true;
```

When you enable visibility tracking, it will add a parameter (cly_v) to each recorded event's segmentation about the visibility of the app at the time of its recording.

**Objective-C**

```objectivec
config.experimental.enableVisibiltyTracking = YES;
```

**Swift**

```swift
config.experimental().enableVisibiltyTracking = true;
```
