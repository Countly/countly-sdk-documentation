---
title: "Web analytics (JavaScript) (20.04) > Custom Events"
id: 900003463646
url: https://support.countly.com/hc/en-us/articles/900003463646-Web-analytics-JavaScript-20-04
section: "SDK Archive"
edited_at: 2026-10-30T20:43:17Z
page: ../web-analytics-javascript-20-04.md
---

## Custom Events

### Adding an event

Custom events are a way to track any custom actions or other data you would like to track from your website. You may also set segments to be able to view a breakdown of the action by providing the segment values.

> [!WARNING]
> **Data passed should be in UTF-8**
>
> All data passed to the Countly instance via the SDK or API should be in UTF-8.

A custom event consists of a JavaScript object with keys:

- key - the name of the event (mandatory)
- count - number of events (default: 1)
- sum - sum to report with the event (optional)
- dur - duration expressed in seconds, meant for reporting with the event (optional)
- segmentation - an object with key/value pairs to report with the event as segments

Here is an example of adding a custom event with all possible properties:

**Asynchronous**

```javascript
Countly.q.push(['add_event',{
	"key": "click",
  "count": 1,
  "sum": 1.5,
  "dur": 30,
	"segmentation": {
    "key1": "value1",
    "key2": "value2"
	}
}]);
```

**Synchronous**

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

### Timed Events

You may report time or duration with every event by providing the **dur** property of the event’s object. However, if you would like, you may also let the Web SDK track the duration of some specific events for you. You may use the **start_event** and **end_event** methods.

Firstly, you may start tracking an event time by providing the name of the event (which later on will be used as the key for the event object).

**Asynchronous**

```javascript
Countly.q.push(['start_event', 'timedEvent']);
```

**Synchronous**

```javascript
Countly.start_event("timedEvent")
```

Countly will internally mark the start of the event and will wait until you end the event using the **end_event** method, setting up the **dur** property based on how much time has passed since the **start_event** for the same event name was selected.

**Asynchronous**

```javascript
//end event
Countly.q.push(['end_event', 'timedEvent']);

//or end event with additional data
Countly.q.push(['end_event',{
	"key": "timedEvent",
  "count": 1,
  "sum": 1.5,
	"segmentation": {
    "key1": "value1",
    "key2": "value2"
	}
}]);
```

**Synchronous**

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
