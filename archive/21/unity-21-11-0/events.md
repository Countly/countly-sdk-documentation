---
title: "Unity 21.11.0 > Events"
id: 7518482784409
url: https://support.countly.com/hc/en-us/articles/7518482784409-Unity-21-11-0
section: "SDK Archive"
edited_at: 2026-05-19T16:11:15Z
page: ../unity-21-11-0.md
---

## Events

An [event](http://resources.count.ly/docs/custom-events) is any type of action that you can send to a Countly instance, e.g. purchases, changed settings, view enabled, and so on, letting you get valuable information about your application.

The Unity SDK helps record as many events as you want (you can set a threshold limit during initialization), and the system will send them automatically to the server once the threshold limit is reached. By default, Countly tracks only up to 100 events. However, this is also configurable.

In the SDK, all event-related functionalities can be browsed from the returned interface on:

```
countly.Events.
```

There are a couple of values that can be set when recording an event. The main one is the **key** property which would be the identifier/name for that event. For example, in case a user purchased an item in a game, you could create an event with the key 'purchase'.

Optionally there are also other properties that you might want to set:

- **count -** a whole numerical value that marks how many times this event has happened. The default value for that is **1**.
- **sum -** This value would be summed across all events in the dashboard. For example, in-app purchase events sum of purchased items. Its default value is **0**.
- **duration -** Used to record and track the duration of events. The default value is **0**.
- **segments -** A value where you can provide custom segmentation for your events to track additional information. It is a key and value map. The accepted data types for the value are "String", "Integer", "Double", and "Boolean". All other types will be ignored.

### Recording events

Here is a quick way to record an event:

```
public async Task ReportCustomEventAsync(string key, IDictionary<string, object> segmentation = null, int? count = 1, double? sum = null, double? duration = null)
```

Based on the example below of an event recording a **purchase**, here is a quick summary of the information for each usage:

- Usage 1: how many times the **purchase** event occurred.
- Usage 2: how many times the **purchase** event occurred + the total amount of those purchases.
- Usage 3: how many times the **purchase** event occurred + from which countries and application versions those purchases were made.
- Usage 4: how many times the **purchase** event occurred + the total amount, both of which are also available, segmented into countries and application versions.
- Usage 5: how many times the **purchase** event occurred + the total amount, both of which are also available, segmented by countries and application versions + the total duration of those events.

**1. Event key and count**

```java
await countly.Events.ReportCustomEventAsync("purchase", count: 1);
```

**2. Event key, count, and sum**

```java
await countly.Events.ReportCustomEventAsync(key: "purchase", count: 1, sum: 0.99);
```

**3. Event key and count with segmentation(s)**

```java
Dictionary<string, object> segmentation = new Dictionary<string, object>
{
{ "country", "Germany" },
{ "app_version", "1.0" }
};

await countly.Events.ReportCustomEventAsync(key: "purchase", segmentation: segmentation, count: 1);
```

**4. Event key, count, and sum with segmentation(s)**

```java
Dictionary<string, object> segmentation = new Dictionary<string, object>
{
{ "country", "Germany" },
{ "app_version", "1.0" }
};

await countly.Events.ReportCustomEventAsync(key: "purchase", segmentation: segmentation, count: 1, sum: 0.99);
```

**5. Event key, count, sum, and duration with segmentation(s)**

```java
Dictionary<string, object> segmentation = new Dictionary<string, object>
{
{ "country", "Germany" },
{ "app_version", "1.0" }
};

await countly.Events.ReportCustomEventAsync(key: "purchase", segmentation: segmentation, count: 1, sum: 0.99, duration: 60);
```

These are only a few examples of what you can do with Events. You may go beyond those examples and use country, app_version, game_level, time_of_day, and any other segmentation of your choice that will provide you with valuable insights.

### Timed events

Currently, SDK doesn't have any direct mechanism to record timed Events. To record a timed event, you would have to calculate the duration of an event yourself. You could record the timestamp at the start of it and at the end, and then you would pass the calculated duration to Countly when you are recording the event.

Example:

```java
//At the start of your planned event you would record the start timestamp
DateTime startTime = DateTime.UtcNow;
...
//Some time would pass and you would determine that your planned event has ended and you would record how many seconds passed 
double duration = (DateTime.UtcNow - startTime).TotalSeconds; 
//Then you would pass this information when recording a Countly event
await countly.Events.ReportCustomEventAsync(key: "music", duration: duration);
```

You may provide segmentation, count, and sum while recording a timed event.

### Consent

This feature uses `Events` consent. No additional events will be recorded if consent is required and not given.

When consent is removed, all previously started timed events will be cancelled.
