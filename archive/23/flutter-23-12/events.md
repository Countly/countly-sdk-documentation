---
title: "Flutter (23.12) > Events"
id: 28073407851289
url: https://support.countly.com/hc/en-us/articles/28073407851289-Flutter-23-12
section: "SDK Archive"
edited_at: 2025-12-16T11:04:03Z
page: ../flutter-23-12.md
---

## Events

[Event](https://support.count.ly/hc/en-us/articles/360037093532-Custom-events) is any type of action that you can send to a Countly instance, e.g purchase, settings changed, view enabled and so. This way it's possible to get much more information from your application compared to what is sent from Flutter SDK to Countly instance by default.

Here are the detail about properties which we can use with event:

- `key` identifies the event.
- `count` is the number of times this event occurred.
- `sum` is an overall numerical data set tied to an event. For example, total amount of in-app purchase event.
- `duration` is used to record and track the duration of events.
- `segmentation` is a key-value pairs, we can use `segmentation` to track additional information. The only valid data types are: "String", "Integer", "Double" and "Boolean". All other types will be ignored.

> [!NOTE]
> **Data passed should be in UTF-8**
>
> All data passed to the Countly server via SDK or API should be in UTF-8.

### Recording events

We will be recording a **purchase** event. Here is a quick summary of what information each usage will provide us:

- Usage 1: how many times a **purchase** event occurred.
- Usage 2: how many times a **purchase** event occurred + the total amount of those purchases.
- Usage 3: how many times a **purchase** event occurred + which countries and application versions those purchases were made from.
- Usage 4: how many times a **purchase** event occurred + the total amount both of which are also available segmented into countries and application versions.
- Usage 5: how many times **purchase** event occurred + the total amount both of which are also available segmented into countries and application versions + the total duration of those events (under Timed Events topic below).

1. Event key and count

```javascript
// example for sending basic event
var event = {
  "key": "Basic Event",
  "count": 1
};
Countly.recordEvent(event);
```

2. Event key, count and sum

```javascript
// example for event with sum
var event = {
  "key": "Event With Sum",
  "count": 1,
  "sum": "0.99",
};
Countly.recordEvent(event);
```

3. Event key and count with segmentation(s)

```javascript
// example for event with segment
var event = {
  "key": "Event With Segment",
  "count": 1
};
event["segmentation"] = {
  "Country": "Germany",
  "Age": "28"
};
Countly.recordEvent(event);
```

4. Event key, count and sum with segmentation(s)

```javascript
// example for event with segment and sum
var event = {
  "key": "Event With Sum And Segment",
  "count": 1,
  "sum": "0.99"
};
event["segmentation"] = {
  "Country": "Germany",
  "Age": "28"
};
Countly.recordEvent(event);
```

5. Event key, count, sum and duration with segmentation(s)

```javascript
// example for event with segment and sum
var event = {
  "key": "Event With Sum And Segment",
  "count": 1,
  "sum": "0.99",
  "duration": "0"
};
event["segmentation"] = {
  "Country": "Germany",
  "Age": "28"
};
Countly.recordEvent(event);
```

### Timed events

It's possible to create timed events by defining a start and a stop moment.

1.Timed event with key

```javascript
// Basic event
Countly.startEvent("Timed Event");
Timer timer = Timer(new Duration(seconds: 5), () {
    Countly.endEvent({ "key": "Timed Event" });
});
```

2.Timed event with key and sum

```javascript
// Event with sum
Countly.startEvent("Timed Event With Sum");
Timer timer = Timer(new Duration(seconds: 5), () {
    Countly.endEvent({ "key": "Timed Event With Sum", "sum": "0.99" });
});
```

3.Timed event with key, count and segmentation

```javascript
// Event with segment
Countly.startEvent("Timed Event With Segment");
Timer timer = Timer(new Duration(seconds: 5), () {
    var event = {
        "key": "Timed Event With Segment",
        "count": 1,
    };
    event["segmentation"] = {
        "Country": "Germany",
        "Age": "28"
    };
    Countly.endEvent(event);
});
```

4.Timed event with key, count, sum and segmentation

```javascript
// Event with Segment, sum and count
Countly.startEvent("Timed Event With Segment, Sum and Count");
Timer timer = Timer(new Duration(seconds: 5), () {
    var event = {
        "key": "Timed Event With Segment, Sum and Count",
        "count": 1,
        "sum": "0.99"
    };
    event["segmentation"] = {
        "Country": "Germany",
        "Age": "28"
    };
    Countly.endEvent(event);
});
```
