---
title: "Unity 20.11.5 > View tracking"
id: 4410908291737
url: https://support.countly.com/hc/en-us/articles/4410908291737-Unity-20-11-5
section: "SDK Archive"
edited_at: 2026-05-19T16:11:48Z
page: ../unity-20-11-5.md
---

## View tracking

### Manual view recording

The Countly Unity SDK supports manual view (screen) tracking. With this feature, you can report what views a user did and for how long. Thus, whenever there is a screen switch in your app, you can report it to the Countly server by using the following method:

```
await countly.Views.RecordOpenViewAsync("Home Scene");
```

When the screen closes you can report it to the server by using the following method:

```
await countly.Views.RecordCloseViewAsync("Home Scene");
```
