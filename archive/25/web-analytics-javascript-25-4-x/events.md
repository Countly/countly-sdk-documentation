---
title: "Web analytics (JavaScript) (25.4.X) > Events"
id: 25401720887068
url: https://support.countly.com/hc/en-us/articles/25401720887068-Web-analytics-JavaScript-25-4-X
section: "Legacy SDK Docs"
edited_at: 2026-11-03T19:15:28Z
page: ../web-analytics-javascript-25-4-x.md
---

## Events

### Adding an Event

Events are a way to track any custom actions or other data you would like to track from your website. You may also set segments to be able to view a breakdown of the action by providing the segment values.

> [!WARNING]
> All data passed to the Countly instance via the SDK or API should be in UTF-8.

An event consists of a JavaScript object with keys:

- key - the name of the event (mandatory)
- count - number of events (optional) (defaults to 1)
- sum - sum to report with the event (optional)
- dur - duration expressed in seconds (optional)
- segmentation - an object with key/value pairs (optional)

Here is an example of adding an event with all possible properties:

**Asynchronous**

```javascript
Countly.q.push(['add_event',{
  "key": "Survey_success",
  "count": 1,
  "sum": 0,
  "dur": 25,
  "segmentation": {
    "Answer_1": "I would love to",
    "Answer_2": 12
  }
}]);
```

**Synchronous**

```javascript
Countly.add_event({
  "key": "Survey_success",
  "count": 1,
  "sum": 0,
  "dur": 25,
  "segmentation": {
    "Answer_1": "I would love to",
    "Answer_2": 12
  }
});
```

### Timed Events

Timed events are SDK's convenience methods to calculate the duration of an activity easily. There are three methods available to use to calculate the duration property of an event: start_event, cancel_event, and end_event.

> [!WARNING]
> However, it's important to note that these methods operate on the memory layer and shouldn't be used to calculate durations in situations where a browser restart/refresh occurs.

The start_event method starts an internal timer within the SDK for a given event name. This timer works by taking the current timestamp and storing it in memory.

**Asynchronous**

```javascript
Countly.q.push(['start_event', 'timedEvent']);
```

**Synchronous**

```javascript
Countly.start_event("timedEvent")
```

The cancel_event method erases the timestamp associated with a given event name if a start_event was previously called for that event.

**Asynchronous**

```javascript
Countly.q.push(['cancel_event', 'timedEvent']);
```

**Synchronous**

```javascript
Countly.cancel_event("timedEvent")
```

The end_event method stops the timer and creates an event for the given name with the calculated duration and adds it to the event queue. You can also pass an event object to this method, and in that case, it will use the key value as the event name.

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

> [!WARNING]
> If end_event is not called, no event will be sent to the server.
