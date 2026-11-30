---
title: "React Native (Bridge) (25.4) > Events"
id: 27234449361436
url: https://support.countly.com/hc/en-us/articles/27234449361436-React-Native-Bridge-25-4
section: "SDK Archive"
edited_at: 2026-11-03T19:15:26Z
page: ../react-native-bridge-25-4.md
---

## Events

An [Event](https://support.count.ly/hc/en-us/articles/4403721560857-Events) is any type of action or data that you can send to a Countly instance, e.g. purchases, changed settings, view enabled, and so on. This way it's possible to get much more information from your application compared to what is sent from the SDK to the Countly instance by default.

Here are the details about the properties which you can send with an event:

- `eventName` name of the event at server (String) (**mandatory**)
- `segmentation` key-value pairs that can be used to track additional information (Object)
- `eventCount` number of times this event occurred. Total count can be viewed at server (Number)
- `eventSum` any numerical data tied to an event. Total sum can be viewed at server (Number)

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
Countly.events.recordEvent("Purchase", undefined, 1);
```

**2. Event key, count, and sum**

```javascript
Countly.events.recordEvent("Purchase", undefined, 1, 0.99);
```

**3. Event key and count with segmentation(s)**

```javascript
Countly.events.recordEvent("Purchase", { Country: "Germany" }, 1 )
```

**4. Event key, count, and sum with segmentation(s)**

```javascript
Countly.events.recordEvent("Purchase", { Country: "Germany" }, 1, 0.99)
```

Those are only a few examples of what you can do with events. You may extend those examples and use Country, game_level, time_of_day, and any other segmentation that will provide you with valuable insights.

> [!NOTE]
> Segmentation values support **strings**, **numbers**, **booleans**, and **arrays of primitive types** (arrays of strings, numbers, or booleans). For example:

```javascript
Countly.events.recordEvent("Purchase", {
  Country: "Germany",
  items: ["apple", "banana"],
  quantities: [1, 3],
  premium: true
}, 1, 0.99);
```

### Timed Events

It's possible to create timed events by calling start and stop methods. This would calculate the duration between those two calls and record it as the duration of the event. However the start method only serves as a timer and unless the end method is called no event will be recorded.

```javascript
//start a timed event
Countly.events.startEvent("Event name");
//wait some time

//end the event
Countly.events.endEvent("Event name");
```

You may also provide additional information when ending an event:

```javascript
//start a timed event
Countly.events.startEvent("Event name");
//wait some time

//end the event
Countly.events.endEvent("Event name", { Country: "Germany", Age: "21" }, 1, 0.99);
```

You may cancel the started timed event in case it is not relevant anymore. Also restarting the app would cancel a started timed event.

```javascript
//start a timed event
Countly.events.startEvent("Event name");
//wait some time

// cancels the timed event
Countly.events.cancelEvent("Event name");

// now this will not work
Countly.events.endEvent("Event name");
```
