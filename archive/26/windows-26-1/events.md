---
title: "Windows (26.1) > Events"
id: 32244401711516
url: https://support.countly.com/hc/en-us/articles/32244401711516-Windows-26-1
section: "SDK Archive"
edited_at: 2026-12-01T10:09:41Z
page: ../windows-26-1.md
---

## Events

An [event](http://resources.count.ly/docs/custom-events) is any type of action that you can send to a Countly instance, e.g., purchases, changed settings, view enabled, and so on, letting you get valuable information about your application.

There are a couple of values that can be set when recording an event. The main one is the **key** property which would be the identifier/name for that event. For example, in case a user purchased an item in a game, you could create an event with the key 'purchase'.

Optionally there are also other properties that you might want to set:

- **Count -** a whole numerical value that marks how many times this event has happened. The default value for that is **1**.
- **Sum -** This value would be summed across all events in the dashboard. For example, in-app purchase events sum of purchased items. Its default value is **null**.
- **Duration -** Used to record and track the duration of events. The default value is **null**.
- **Segmentation -** A value where you can provide custom segmentation for your events to track additional information. It is a key and value map. The accepted data types for the value are "String".

### Recording Events

Here is a quick way to record an event:

```csharp
Countly.RecordEvent("event-key");
```

Based on the example below of an event recording a **purchase**, here is a quick summary of the information for each usage:

- Usage 1: how many times **purchase** event occurred.
- Usage 2: how many times **purchase** event occurred + the total amount of those purchases.
- Usage 3: how many times **purchase** event occurred + which countries and application versions those purchases were made from.
- Usage 4: how many times **purchase** event occurred + the total amount both of which are also available segmented into countries and application versions.
- Usage 5: how many times **purchase** event occurred + the total amount and duration both of which are also available segmented into countries and application versions.

**1. Event key and count**

```csharp
await Countly.RecordEvent("purchase", 3);
```

**2. Event key, count, and sum**

```csharp
await Countly.RecordEvent("purchase", 3, 0.99);
```

**3. Event key and count with segmentation(s)**

```csharp
Segmentation segmentation = new Segmentation();
segmentation.Add("country", "Germany");
segmentation.Add("app_version", "1.0");

await Countly.RecordEvent("purchase", 3, segmentation);
```

**4. Event key, count, and sum with segmentation(s)**

```csharp
Segmentation segmentation = new Segmentation();
segmentation.Add("country", "Germany");
segmentation.Add("app_version", "1.0");

await Countly.RecordEvent("purchase", 3, 2.97, segmentation);
```

**5. Event key, count, sum, duration with segmentation(s)**

```csharp
Segmentation segmentation = new Segmentation();
segmentation.Add("country", "Germany");
segmentation.Add("app_version", "1.0");

await Countly.RecordEvent("purchase", 3, 2.97, 122.45, segmentation);
```

These are only a few examples of what you can do with Events. You may go beyond those examples and use country, app_version, time_of_day, and any other segmentation of your choice that will provide you with valuable insights.

### Timed Events

Timed events are events which gives you the ability to calculate the duration it takes for an event to take place with respect to any arbitrary point you choose. Timed events must be handled manually, where they need a call to start the event and another call to end the event. First call is used to start an internal timer which would continue counting until the second call is used to stop it and record the duration. This second call would end the timer, create an event with the given name and the with the duration from the timer and send it to the event queue. If this second call has not been called or if the app has been closed before calling it, no event would be created. As the timer is stored at the memory of the device, if you close the app before ending the event, you will have to start all over when you open the app later again.

```csharp
string eventName = "Some event";

//start some event with the event name "Some event"
Countly.Instance.StartEvent(eventName);
//wait some time

//end the event with the same event name "Some event"
Countly.Instance.EndEvent(eventName);
```

You may also provide additional information when ending an event. In that case, you can provide the segmentation, count, or sum values. The default values for those are "null", 1, and 0.

```csharp
string eventName = "Some event";

//start some event
Countly.Instance.StartEvent(eventName);
//wait some time

Segmentation segmentation = new Segmentation();
segmentation.Add("wall", "orange");

//end the event while also providing segmentation information
Countly.Instance.EndEvent(eventName, segmentation);
```

Here are other options to end timed events:

```csharp
//end the event while providing segmentation information and count
Countly.Instance.EndEvent("timed-event", segmentation, 4);

//end the event while providing segmentation information, count and sum
Countly.Instance.EndEvent("timed-event", segmentation, 4, 10);
```

You may cancel an already started timed event in case it is not needed anymore:

```csharp
//start some event
Countly.Instance.StartEvent(eventName);
//wait some time

//cancel the event
Countly.Instance.CancelEvent(eventName);
```

### Consent

This feature uses `Events` consent. No additional events will be recorded if consent is required and not given.

When consent is removed, all previously started timed events will be cancelled.
