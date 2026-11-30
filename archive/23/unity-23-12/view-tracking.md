---
title: "Unity 23.12 > View Tracking"
id: 15318025956508
url: https://support.countly.com/hc/en-us/articles/15318025956508-Unity-23-12
section: "SDK Archive"
edited_at: 2024-08-08T12:31:07Z
page: ../unity-23-12.md
---

## View Tracking

### Manual View Recording

The Countly Unity SDK supports manual view (screen) tracking. With this feature, you can report what views a user did and for how long. Thus, whenever there is a screen switch in your app, you can report it to the Countly server by using the following method:

```csharp
await Countly.Instance.Views.RecordOpenViewAsync("Home Scene");
```

While manually tracking views, you may add your custom segmentation to them like this:

```csharp
Dictionary<string, object> viewSegmentation = new Dictionary<string, object>();
viewSegmentation.Add("Cats", 123);
viewSegmentation.Add("Moons", 9.98);
viewSegmentation.Add("Moose", "Deer");
  
await Countly.Instance.Views.RecordOpenViewAsync("Better view", viewSegmentation);
```

Note: The accepted data types for the segmentation value are "String", "Integer", "Double", and "Boolean". All other types will be ignored.

When the screen closes you can report it to the server by using the following method:

```csharp
await Countly.Instance.Views.RecordCloseViewAsync("Home Scene");
```

To review the resulting data, open the dashboard and go to `Analytics > Views`. For more information on how to use view tracking data to its fullest potential, click [here](http://resources.count.ly/docs/view-analytics).

### Consent

This feature requires`Views` consent. No additional views will be recorded if consent is required and not given.
