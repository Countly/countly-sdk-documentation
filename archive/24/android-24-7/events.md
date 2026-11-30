---
title: "Android (24.7) > Events"
id: 18156925767068
url: https://support.countly.com/hc/en-us/articles/18156925767068-Android-24-7
section: "SDK Archive"
edited_at: 2026-11-03T19:15:35Z
page: ../android-24-7.md
---

## Events

An[event](https://support.count.ly/hc/en-us/articles/4403721560857-Events) is any type of action that you can send to a Countly instance, e.g. purchases, changed settings, view enabled, and so on. This way it's possible to get much more information from your application compared to what is sent from the Android SDK to the Countly instance by default.

All data passed to the Countly server via the SDK or API should be in UTF-8.

In the SDK all event-related functionality can be browsed from the returned interface on:

```java
Countly.sharedInstance().events()
```

When providing segmentation for events, the following primitive data types are supported: "String," "Integer," "Double," and "Boolean." Additionally, arrays, Lists, and JSONArrays composed of these primitive types are also supported. Please note that no other data types will be recorded.

### Recording Events

We have provided an example of recording a **purchase** event below. Here is a quick summary of the information with which each usage will provide us:

- Usage 1: how many times the **purchase** event occurred.
- Usage 2: how many times the **purchase** event occurred + the total amount of those purchases.
- Usage 3: how many times the **purchase** event occurred + from which countries and application versions those purchases were made.
- Usage 4: how many times the **purchase** event occurred + the total amount, both of which are also available, segmented into countries and application versions.
- Usage 5: how many times the **purchase** event occurred + the total amount, both of which are also available, segmented into countries and application versions + the total duration of those events.

**1. Event key and count**

```java
Countly.sharedInstance().events().recordEvent("purchase", 1);
```

**2. Event key, count, and sum**

```java
Countly.sharedInstance().events().recordEvent("purchase", 1, 0.99);
```

**3. Event key and count with segmentation(s)**

```java
Map<String, Object> segmentation = new ConcurrentHashMap<>();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));

Countly.sharedInstance().events().recordEvent("purchase", segmentation, 1);
```

**4. Event key, count, and sum with segmentation(s)**

```java
Map<String, Object> segmentation = new ConcurrentHashMap<>();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));

Countly.sharedInstance().events().recordEvent("purchase", segmentation, 1, 0.99);
```

**5. Event key, count, sum, and duration with segmentation(s)**

```java
Map<String, Object> segmentation = new ConcurrentHashMap<>();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));

Countly.sharedInstance().events().recordEvent("purchase", segmentation, 1, 0.99, 60);
```

Those are only a few examples of what you can do with events. You may extend those examples and use Country, app_version, game_level, time_of_day, and any other segmentation that will provide you with valuable insights.

### Timed Events

It's possible to create timed events by defining a start and a stop moment.

```java
String eventName = "Some event";

//start some event
Countly.sharedInstance().events().startEvent(eventName);
//wait some time

//end the event
Countly.sharedInstance().events().endEvent(eventName);
```

You may also provide additional information when ending an event. However, in that case, you have to provide the segmentation, count, and sum. The default values for those are "null", 1 and 0.

```java
String eventName = "Some event";

//start some event
Countly.sharedInstance().events().startEvent(eventName);
//wait some time

Map<String, String> segmentation = new HashMap<>();
segmentation.put("wall", "orange");

//end the event while also providing segmentation information, count and sum
Countly.sharedInstance().events().endEvent(eventName, segmentation, 4, 34);
```

You may cancel the started timed event in case it is not relevant anymore:

```java
//start some event
Countly.sharedInstance().events().startEvent(eventName);
//wait some time

//cancel the event
Countly.sharedInstance().events().cancelEvent(eventName);
```

### Past Events

In the previous examples, the event creation time is recorded once the event is created.

In some use cases, you might want to cache and store events by yourself and then record them in the SDK with a past timestamp. The timestamp is a Unix timestamp stored in milliseconds. For that you would use:

```java
Countly.sharedInstance().events().recordPastEvent(key, segmentation, count, sum, dur, timestamp)
```
