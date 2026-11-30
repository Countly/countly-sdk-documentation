---
title: "Java (26.8) > Events"
id: 32219264374812
url: https://support.countly.com/hc/en-us/articles/32219264374812-Java-26-8
section: "SDK Archive"
edited_at: 2026-11-30T13:34:18Z
page: ../java-26-8.md
---

## Events

[Events](https://support.countly.com/hc/en-us/articles/4403721560857) in Countly represent some meaningful event user performed in your application within a `Session`. Please avoid recording everything like all taps or clicks users performed. In case you do, it will be very hard to extract valuable information from generated analytics.

An `Event` object contains the following data types:

- `name`, or event key. Required. A unique string that identifies the event.
- `count` - number of times. Required, 1 by default. Like a number of goods added to the shopping basket.
- `sum` - sum of something, amount. Optional. Like a total sum of the basket.
- `dur` - duration of the event. Optional. For example how much time users spent checking out.
- `segmentation` - some data associated with the event. Optional. It's a Map\<String, Object> which can be filled with arbitrary data like {"category": "Pants", "size": "M"}. The valid data types for segmentation are: "String", "Integer", "Double", "Boolean", "Long" and "Float". All other types will be ignored.

### Recording Events

The standard way of recording events is through your `Countly` instance's `events` interface:

```java
Map<String, Object> segmentation = new HashMap<String, Object>();
segmentation.put("Time Spent", 60);
segmentation.put("Retry Attempts", 60);

Countly.instance().events().recordEvent("purchase", segmentation, 2, 19.98, 35);
```

The example above results in a new event being recorded in the current session. The event won't be sent to the server right away. Instead, Countly SDK will wait until one of the following happens:

- `Config.sendUpdateEachSeconds` seconds passed since begin or last update request in case of automatic session control.
- `Config.eventsBufferSize` events have been already recorded and not sent yet.
- `Session.update()` have been called by the developer.
- `Session.end()` have been called by the developer or by Countly SDK in case of automatic session control.

We have provided an example of recording a **purchase** event below. Here is a quick summary of the information with which each usage will provide us:

- Usage 1: how many times the **purchase** event occurred.
- Usage 2: how many times the **purchase** event occurred + the total amount of those purchases.
- Usage 3: how many times the **purchase** event occurred + from which countries and application versions those purchases were made.
- Usage 4: how many times the **purchase** event occurred + the total amount, both of which are also available, segmented into countries and application versions.
- Usage 5: how many times the **purchase** event occurred + the total amount, both of which are also available, segmented into countries and application versions + the total duration of those events.

**1. Event key and count**

```java
Countly.instance().events().recordEvent("purchase", 1);
```

**2. Event key, count, and sum**

```java
Countly.instance().events().recordEvent("purchase", 1, 20.3);
```

**3. Event key and count with segmentation(s)**

```java
HashMap<String, Object> segmentation = new HashMap<String, Object>();
segmentation.put("country", "Germany");
segmentation.put("app_version", 1.0);

Countly.instance().events().recordEvent("purchase", segmentation, 1);
```

**4. Event key, count, and sum with segmentation(s)**

```java
HashMap<String, Object> segmentation = new HashMap<String, Object>();
segmentation.put("country", "Germany");
segmentation.put("app_version", 1.0);

Countly.instance().events().recordEvent("purchase", segmentation, 1, 34.5);
```

**5. Event key, count, sum, and duration with segmentation(s)**

```java
HashMap<String, Object> segmentation = new HashMap<String, Object>();
segmentation.put("country", "Germany");
segmentation.put("app_version", 1.0);

Countly.instance().events().recordEvent("purchase", segmentation, 1, 34.5, 5.3);
```

Those are only a few examples of what you can do with events. You may extend those examples and use Country, app_version, game_level, time_of_day, and any other segmentation that will provide you with valuable insights.

### Timed Events

There is also a special type of `Event` supported by Countly - timed events. Timed events help you to track long continuous interactions when keeping an `Event` instance is not very convenient.

The basic use case for timed events is following:

- User starts playing a level "37" of your game, you call `Countly.instance().events().startEvent("LevelTime")` to start tracking how much time a user spends on this level. Also keep your segmentation values in a map like

```java
HashMap<String, Object> segmentation = new HashMap<String, Object>();
segmentation.put("level", 37);
```

- Then, something happens when the user is at that level; for example, the user buys some coins. Along with the regular "Purchase" event, you decide you want to segment the "LevelTime" event with purchase information. While ending the event, you also pass the sum value as the purchase amount to the function call.
- Once the user stops playing, you need to stop this event and call: `Countly.instance().events().endEvent("LevelTime",segmentation, 1, 9.99)`
- If you decide to cancel the event you can call: `Countly.instance().events().cancelEvent("LevelTime")`

Once this event is sent to the server, you'll see:

- how much time users spend on each level (duration per `level` segmentation);
- which levels are generating the most revenue (sum per `level` segmentation);
- which levels are not generating revenue at all since you don't show ad there (0 sums in `level` segmentation).

With timed events, there is one thing to keep in mind: you have to end timed event for it to be recorded. Without `endEvent("LevelTime")` call, nothing will happen.
