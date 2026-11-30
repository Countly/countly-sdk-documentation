---
title: "Flutter (20.04.2) > View tracking"
id: 900005264923
url: https://support.countly.com/hc/en-us/articles/900005264923-Flutter-20-04-2
section: "SDK Archive"
edited_at: 2026-05-19T16:04:48Z
page: ../flutter-20-04-2.md
---

## View tracking

You can manually add your own views in your application, and each view will be visible under Views menu item. Below you can see two examples of sending a view using `Countly.recordview` function.

```javascript
// record a view on your application
Countly.recordView("HomePage");
Countly.recordView("Dashboard");
```

> [!NOTE]
> **Minimum Countly SDK Version**
>
> This feature is only supported by the minimum SDK version 20.04.1.

While manually tracking views, you may want to add custom segmentation to them.

```
Map<String, Object> segments = {
  "Cats": 123,
  "Moons": 9.98,
  "Moose": "Deer"
};
Countly.recordView("HomePage", segments);
```
