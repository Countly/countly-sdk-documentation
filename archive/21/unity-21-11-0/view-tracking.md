---
title: "Unity 21.11.0 > View tracking"
id: 7518482784409
url: https://support.countly.com/hc/en-us/articles/7518482784409-Unity-21-11-0
section: "SDK Archive"
edited_at: 2026-05-19T16:11:15Z
page: ../unity-21-11-0.md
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

### Consent

This feature requires`Views` consent. No additional views will be recorded if consent is required and not given.
