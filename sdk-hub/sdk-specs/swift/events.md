---
title: "Swift > Events"
id: 31734326636572
url: https://support.countly.com/hc/en-us/articles/31734326636572-Swift
section: "SDK Specs"
edited_at: 2026-11-30T13:08:52Z
page: ../swift.md
---

## Events

### Recording Events

An event has a key and, optionally, segmentation, a count, a sum, and a duration in seconds:

```swift
let events = Countly.shared.events
events.recordEvent("level_finished")
events.recordEvent("purchase", segmentation: ["item": "hat", "price_tier": 2], count: 1, sum: 9.99)
events.recordEvent("video_watched", segmentation: ["video": "intro"], duration: 42)
```

Segmentation values can be strings, numbers, booleans, dates, or arrays of these. A count below one is recorded as 1, and a sum or duration that is not a finite number, or a negative duration, as 0, with a warning in the log.

Events are held in memory and in storage and sent in batches: after `eventSendThreshold` events (100 by default), with every session update, and when the application goes to the background.

### Timed Events

A timed event measures its own duration from start to end:

```swift
let events = Countly.shared.events
events.startEvent("checkout")
events.endEvent("checkout", segmentation: ["payment": "card"], count: 1, sum: 24.5)

events.startEvent("tutorial")
events.cancelEvent("tutorial")
```

Starting an event that is already running, or ending or cancelling one that is not, is ignored with a warning.
