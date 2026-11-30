---
title: "Flutter (20.04.2) > Recording an event"
id: 900005264923
url: https://support.countly.com/hc/en-us/articles/900005264923-Flutter-20-04-2
section: "SDK Archive"
edited_at: 2026-05-19T16:04:48Z
page: ../flutter-20-04-2.md
---

## Recording an event

A custom event is any type of action that you can send to a Countly instance, e.g purchase, settings changed, view enabled and so. This way it's possible to get much more information from your application compared to what is sent from Flutter SDK to Countly instance by default.

> [!NOTE]
> **Data passed should be in UTF-8**
>
> All data passed to the Countly server via SDK or API should be in UTF-8.

As an example, we will be recording a purchase event. Here is a quick summary of what information each usage will provide us:

- Usage 1: how many times a purchase event occurred.
- Usage 2: how many times purchase event occurred + the total amount of those purchases.
- Usage 3: how many times purchase event occurred + which countries and application versions those purchases were made from.
- Usage 4: how many times a purchase event occurred + the total amount both of which are also available segmented into countries and application versions.
- Usage 5: how many times purchase event occurred + the total amount both of which are also available segmented into countries and application versions + the total duration of those events (under Timed Events topic below)

### 1. Event key and count

```javascript
// example for sending basic custom event
var event = {
  "key": "Basic Event",
  "count": 1
};
Countly.recordEvent(event);
```

### 2. Event key, count and sum

```javascript
// example for event with sum
var event = {
  "key": "Event With Sum",
  "count": 1,
  "sum": "0.99",
};
Countly.recordEvent(event);
```

### 3. Event key and count with segmentation(s)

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

### 4. Event key, count and sum with segmentation(s)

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
