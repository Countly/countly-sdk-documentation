---
title: "Xamarin (Android) > Timed events"
id: 360037813691
url: https://support.countly.com/hc/en-us/articles/360037813691-Xamarin-Android
section: "SDK Archive"
edited_at: 2026-05-19T10:46:19Z
page: ../xamarin-android.md
---

## Timed events

It's possible to create to create timed events by defining a start and stop moment.

```csharp
String eventName = "Custom event";

//start some event
Countly.SharedInstance().StartEvent(eventName);
//wait some time

//end the event 
Countly.SharedInstance().EndEvent(eventName);
```

When ending a event you can also provide additional information. But in that case you have to provide segmentation, count and sum. The default values for those are "null", 1 and 0.

```csharp
String eventName = "Custom event";

//start some event
Countly.SharedInstance().StartEvent(eventName);
//wait some time

Dictionary<String, String> segmentation = new Dictionary<String, String>();
segmentation.put("wall", "orange");

//end the event while also providing segmentation information, count and sum
Countly.SharedInstance().EndEvent(eventName, segmentation, 4, 34);
```
