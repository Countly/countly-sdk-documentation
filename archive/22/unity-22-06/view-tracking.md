---
title: "Unity (22.06) > View tracking"
id: 23969854903961
url: https://support.countly.com/hc/en-us/articles/23969854903961-Unity-22-06
section: "SDK Archive"
edited_at: 2026-05-19T16:09:54Z
page: ../unity-22-06.md
---

## View tracking

### Manual view recording

The Countly Unity SDK supports manual view (screen) tracking. With this feature, you can report what views a user did and for how long. Thus, whenever there is a screen switch in your app, you can report it to the Countly server by using the following method:

```
await Countly.Instance.Views.RecordOpenViewAsync("Home Scene");
```

While manually tracking views, you may add your custom segmentation to them like this:

```
Dictionary<string, object> viewSegmentation= new Dictionary<string, object>();
viewSegmentation.Add("Cats", 123);
viewSegmentation.Add("Moons", 9.98);
viewSegmentation.Add("Moose", "Deer");

await Countly.Instance.Views.RecordOpenViewAsync("Better view", viewSegmentation);
```

Note: The accepted data types for the segmentation value are "String", "Integer", "Double", and "Boolean". All other types will be ignored.

When the screen closes you can report it to the server by using the following method:

```
await Countly.Instance.Views.RecordCloseViewAsync("Home Scene");
```

To review the resulting data, open the dashboard and go to `Analytics > Views`. For more information on how to use view tracking data to its fullest potential, click [here](http://resources.count.ly/docs/view-analytics).

### Consent

This feature requires`Views` consent. No additional views will be recorded if consent is required and not given.
