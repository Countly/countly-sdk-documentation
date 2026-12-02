---
title: "Flutter > Events"
id: 360037944212
url: https://support.countly.com/hc/en-us/articles/360037944212-Flutter
section: "SDK Specs"
edited_at: 2026-12-02T01:37:51Z
page: ../flutter.md
---

## Events

[Event](https://support.countly.com/hc/en-us/articles/4403721560857) is any type of action that you can send to a Countly instance, e.g purchase, settings changed, view enabled and so. This way it's possible to get much more information from your application compared to what is sent from Flutter SDK to Countly instance by default.

All data passed to the Countly server via SDK or API should be in UTF-8.

In the SDK all event-related functionality can be browsed from the returned interface on:

```java
Countly.instance.events
```

When providing segmentation for events, the following primitive data types are supported: "String," "int," "double," and "bool." Additionally, Lists composed of these primitive types are also supported. Please note that no other data types will be recorded.

Record events after you call `initWithConfig`. The SDK ignores the events recorded before that call, and it logs an error for them. The events recorded while an init that you did not await still runs are kept.

### Recording Events

We will be recording a **purchase** event. Here is a quick summary of what information each usage will provide us:

- Usage 1: how many times a **purchase** event occurred.
- Usage 2: how many times a **purchase** event occurred + the total amount of those purchases.
- Usage 3: how many times a **purchase** event occurred + which countries and application versions those purchases were made from.
- Usage 4: how many times a **purchase** event occurred + the total amount both of which are also available segmented into countries and application versions.
- Usage 5: how many times **purchase** event occurred + the total amount both of which are also available segmented into countries and application versions + the total duration of those events (under Timed Events topic below).

The function signature as follows

```java
Future<String?> recordEvent(String key, [Map<String, Object>? segmentation, int? count, double? sum, int? duration])
```

1. Event key and count

```java
Countly.instance.events.recordEvent('purchase', null, 1);
```

2. Event key, count and sum

```java
Countly.instance.events.recordEvent('purchase', null, 1, 0.99);
```

3. Event key and count with segmentation(s)

```java
Map<String, Object>? segmentation = {
  'country': 'Germany',
  'app_version': '1.0',
  'rating': 10,
  'precision': 324.54678,
  'timestamp': 1234567890,
  'clicked': false,
  'languages': ['en', 'de', 'fr'],
  'sub_names': ['John', 'Doe', 'Jane']
};

Countly.instance.events.recordEvent('purchase', segmentation, 1);
```

4. Event key, count and sum with segmentation(s)

```java
Map<String, Object>? segmentation = {
  'country': 'Germany',
  'app_version': '1.0',
  'rating': 10,
  'precision': 324.54678,
  'timestamp': 1234567890,
  'clicked': false,
  'languages': ['en', 'de', 'fr'],
  'sub_names': ['John', 'Doe', 'Jane']
};

Countly.instance.events.recordEvent('purchase', segmentation, 1, 0.99);
```

5. Event key, count, sum and duration with segmentation(s)

```java
Map<String, Object>? segmentation = {
  'country': 'Germany',
  'app_version': '1.0',
  'rating': 10,
  'precision': 324.54678,
  'timestamp': 1234567890,
  'clicked': false,
  'languages': ['en', 'de', 'fr'],
  'sub_names': ['John', 'Doe', 'Jane']
};

Countly.instance.events.recordEvent('purchase', segmentation, 1, 0.99, 1);
```

### Timed Events

It's possible to create timed events by defining a start and a stop moment.

```java
// Basic event
Countly.instance.events.startEvent("Timed Event");

Timer timer = Timer(new Duration(seconds: 5), () {
  Countly.instance.events.endEvent('Timed Event');
});
```

You may also provide additional information when ending an event. However, in that case, you have to provide the segmentation, count, and sum. The default values for those are "null", 1 and 0.

```java
// Event with Segment, sum and count
Countly.instance.events.startEvent("Timed Event With Segment, Sum and Count");

Timer timer = Timer(new Duration(seconds: 5), () {
  Map<String, Object>? segmentation = {
    'country': 'Germany',
    'app_version': '1.0',
    'rating': 10,
    'precision': 324.54678,
    'timestamp': 1234567890,
    'clicked': false,
    'languages': ['en', 'de', 'fr'],
    'sub_names': ['John', 'Doe', 'Jane']
  };
  
  Countly.instance.events.endEvent('Timed Event With Segment, Sum and Count', segmentation, 1, 0.99);
});
```

You may cancel the started timed event in case it is not relevant anymore:

```java
//start some event
Countly.instance.events.startEvent(eventName);

//wait some time

//cancel the event
Countly.instance.events.cancelEvent(eventName);
```
