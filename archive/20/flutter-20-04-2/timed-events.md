---
title: "Flutter (20.04.2) > Timed events"
id: 900005264923
url: https://support.countly.com/hc/en-us/articles/900005264923-Flutter-20-04-2
section: "SDK Archive"
edited_at: 2026-05-19T16:04:48Z
page: ../flutter-20-04-2.md
---

## Timed events

### 1.Timed event with key

```javascript
// Basic event
Countly.startEvent("Timed Event");
Timer timer;
timer = new Timer(new Duration(seconds: 5), () {
    Countly.endEvent({ "key": "Timed Event" });
    timer.cancel();
});
```

### 2.Timed event with key and sum

```javascript
// Event with sum
Countly.startEvent("Timed Event With Sum");
Timer timer;
timer = new Timer(new Duration(seconds: 5), () {
    Countly.endEvent({ "key": "Timed Event With Sum", "sum": "0.99" });
    timer.cancel();
});
```

### 3.Timed event with key, count and segmentation

```javascript
// Event with segment
Countly.startEvent("Timed Event With Segment");
Timer timer;
timer = new Timer(new Duration(seconds: 5), () {
    var event = {
        "key": "Timed Event With Segment",
        "count": 1,
    };
    event["segmentation"] = {
      	"Country": "Germany",
      	"Age": "28"
    };
    Countly.endEvent(event);
    timer.cancel();
});
```

### 4.Timed event with key, count, sum and segmentation

```javascript
// Event with Segment, sum and count
Countly.startEvent("Timed Event With Segment, Sum and Count");
Timer timer;
timer = new Timer(new Duration(seconds: 5), () {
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
    timer.cancel();
});
```
