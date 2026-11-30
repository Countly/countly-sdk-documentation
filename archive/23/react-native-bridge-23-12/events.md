---
title: "React Native (Bridge) (23.12) > Events"
id: 31332062133913
url: https://support.countly.com/hc/en-us/articles/31332062133913-React-Native-Bridge-23-12
section: "SDK Archive"
edited_at: 2026-11-03T19:15:40Z
page: ../react-native-bridge-23-12.md
---

## Events

An [Event](https://support.count.ly/hc/en-us/articles/4403721560857-Events) is any type of action that you can send to a Countly instance, e.g. purchases, changed settings, view enabled, and so on. This way it's possible to get much more information from your application compared to what is sent from the SDK to the Countly instance by default.

Here are the detail about properties which we can use with event:

- `key` identifies the event
- `count` is the number of times this event occurred
- `sum` is an overall numerical data set tied to an event. For example, total amount of in-app purchase event.
- `duration` is used to record and track the duration of events.
- `segmentation` is a map of key-value pairs, that can be used to track additional information.

> [!WARNING]
> **Data passed should be in UTF-8**
>
> All data passed to the Countly server via the SDK or API should be in UTF-8.

### Recording Events

We will be recording a **purchase** event below. Here is a quick summary of the information with which each usage will provide us:

- Usage 1: how many times the **purchase** event occurred.
- Usage 2: how many times the **purchase** event occurred + the total amount of those purchases.
- Usage 3: how many times the **purchase** event occurred + from which countries and application versions those purchases were made.
- Usage 4: how many times the **purchase** event occurred + the total amount, both of which are also available, segmented into countries and application versions.

**1. Event key and count**

```javascript
var event = {"eventName":"Purchase","eventCount":1};
Countly.sendEvent(event);
```

**2. Event key, count, and sum**

```javascript
var event = {"eventName":"Purchase","eventCount":1,"eventSum":"0.99"};
Countly.sendEvent(event);
```

**3. Event key and count with segmentation(s)**

```javascript
var event = {"eventName":"purchase","eventCount":1};
event.segments = {"Country" : "Germany", "app_version" : "1.0"};
Countly.sendEvent(event);
```

**4. Event key, count, and sum with segmentation(s)**

```javascript
var event = {"eventName":"purchase","eventCount":1};
event.segments = {"Country" : "Germany", "app_version" : "1.0","eventSum":"0.99"};
Countly.sendEvent(event);
```

Those are only a few examples of what you can do with events. You may extend those examples and use Country, app_version, game_level, time_of_day, and any other segmentation that will provide you with valuable insights.

### Timed events

It's possible to create timed events by defining a start and a stop moment.

```javascript
String eventName = "Event Name";

//start some event
Countly.startEvent(eventName);
//wait some time

//end the event
Countly.endEvent(eventName);
```

You may also provide additional information when ending an event. However, in that case, you have to provide the segmentation, count, and sum. The default values for those are "null", 1 and 0.

```javascript
String eventName = "Event Name";

//start some event
Countly.startEvent(eventName);

var event = { "eventName": eventName, "eventCount": 1, "eventSum": "0.99" };
event.segments = { "Country": "Germany", "Age": "28" };

//end the event while also providing segmentation information, count and sum
Countly.endEvent(event);
```

You may cancel the started timed event in case it is not relevant anymore:

```javascript
String eventName = "Event name";

//start some event
Countly.startEvent(eventName);
//wait some time

//cancel the event
Countly.cancelEvent(eventName);
```
