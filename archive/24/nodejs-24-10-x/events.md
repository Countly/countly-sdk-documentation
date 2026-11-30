---
title: "NodeJS (24.10.X) > Events"
id: 31155373645468
url: https://support.countly.com/hc/en-us/articles/31155373645468-NodeJS-24-10-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:23Z
page: ../nodejs-24-10-x.md
---

## Events

### Recording Events

An event is a way to track any custom actions or other data you want to track from your website. You can also provide segments to be able to view breakdown of action by provided segment values.

An event consists of Javascript object with keys: * key - the name of the event (mandatory) * count - number of events (default: 1) * sum - sum to report with event (optional) * dur - duration to report with event (optional) * segmentation - an object with key/value pairs to report with event as segments

Here is an example of adding an event with all possible properties:

```javascript
Countly.add_event({
  "key": "click",
  "count": 1,
  "sum": 1.5,
  "dur": 30,
  "segmentation": {
    "key1": "value1",
    "key2": "value2"
  }
});
```

> [!WARNING]
> **Data passed should be in UTF-8**
>
> All data passed to Countly instance via SDK or API should be in UTF-8.

### Timed Events

You can report time or duration with every event by providing **dur** property of the events object. But if you want, you can also let Web SDK to track duration of some specific event for you, you can use **start_event** and **end_event** methods.

First, you can start tracking event time by providing name of the event (which later on will be used as key for event object)

```javascript
Countly.start_event("timedEvent")
```

Countly will internally mark the start of event and will wait until you end event with **end_event** method, setting up **dur** property based on how much time has passed since **start_event** for same event name was called.

```javascript
//end event
Countly.end_event("timedEvent")

//or end event with additional data
Countly.end_event({
  "key": "timedEvent",
  "count": 1,
  "sum": 1.5,
  "segmentation": {
    "key1": "value1",
    "key2": "value2"
  }
});
```
