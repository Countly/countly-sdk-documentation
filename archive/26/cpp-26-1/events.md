---
title: "C++ (26.1) > Events"
id: 29703740642716
url: https://support.countly.com/hc/en-us/articles/29703740642716-C-26-1
section: "SDK Archive"
edited_at: 2026-08-19T13:41:45Z
page: ../cpp-26-1.md
---

## Events

An [event](http://resources.count.ly/docs/custom-events) is any type of action that you can send to a Countly instance, e.g. purchases, changed settings, view enabled, and so on, letting you get valuable information about your application.

There are a couple of values that can be set when recording an event. The main one is the **key** property which would be the identifier/name for that event. For example, in case a user buys an item in your game, you can create an event with the key 'purchase' to inform this action on your Countly server.

Optionally there are also other properties that you might want to set:

- **count -** a whole numerical value that marks how many times this event has happened. The default value for this is **1**.
- **sum -** This value would be summed across all events in the dashboard. For example, for in-app purchase events, it can be the sum of purchased items. Its default value is **0**.
- **duration -** For recording and tracking the duration of events. The default value is **0**.
- **segments -** A value where you can provide custom segmentation for your events to track additional information. It is a key and value map. The accepted data type for the value is `std::string`.

### Recording Events

Here are some examples below, showing how to record an event for a **purchase** with varying levels of complexity:

- Usage 1: Times the **purchase** event occurred.
- Usage 2: Times the **purchase** event occurred + the total amount of those purchases.
- Usage 3: Times the **purchase** event occurred + origin of the purchase.
- Usage 4: Times the **purchase** event occurred + the total amount + origin of the purchase.
- Usage 5: Times the **purchase** event occurred + the total amount + origin of the purchase + the total duration of those events.

**1. Event key and count**

```cpp
cly::Countly::getInstance().RecordEvent("purchase", 1);
```

**2. Event key, count, and sum**

```cpp
cly::Countly::getInstance().RecordEvent("purchase", 1, 0.99);
```

**3. Event key and count with segmentation(s)**

```cpp
std::map<std::string, std::string> segmentation;
segmentation["country"] = "Germany";

cly::Countly::getInstance().RecordEvent("purchase", segmentation, 1);
```

**4. Event key, count, and sum with segmentation(s)**

```cpp
std::map<std::string, std::string> segmentation;
segmentation["country"] = "Germany";

cly::Countly::getInstance().RecordEvent("purchase", segmentation, 1, 0.99);
```

**5. Event key, count, sum, and duration with segmentation(s)**

```cpp
std::map<std::string, std::string> segmentation;
segmentation["country"] = "Germany";

cly::Countly::getInstance().RecordEvent("purchase", segmentation, 1, 0.99, 60.0);
```

These are only a few examples of what you can do with Events. You may go beyond those examples and use country, app_version, game_level, time_of_day, or any other segmentation of your choice that will provide you with valuable insights.

### Timed Events

It's possible to create timed events by defining a start and a stop moment.

```cpp
cly::Event event("Some event", 1);

//start some event
event.startTimer();
//wait some time

//end the timer and record event
event.stopTimer();

cly::Countly::getInstance().addEvent(event);
```

You may also provide additional information e.g segmentation, count, and sum.

```cpp
//event with count and sum
cly::Event event("Some event", 1, 0.99);

//add segmentation to event
event.addSegmentation("country", "Germany");

...

cly::Countly::getInstance().addEvent(event);
```

### Flushing Events

If you would like to force send all queued events to the server immediately, you can use the `flushEvents` method. This will block until all events are sent or the timeout is reached.

```cpp
// Flush with default 30 second timeout
cly::Countly::getInstance().flushEvents();

// Flush with custom timeout
cly::Countly::getInstance().flushEvents(std::chrono::seconds(10));
```
