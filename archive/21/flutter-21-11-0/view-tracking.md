---
title: "Flutter (21.11.0) > View tracking"
id: 9667091699097
url: https://support.countly.com/hc/en-us/articles/9667091699097-Flutter-21-11-0
section: "SDK Archive"
edited_at: 2026-05-19T16:03:37Z
page: ../flutter-21-11-0.md
---

## View tracking

### Manual view recording

You can manually add your own views in your application, and each view will be visible under Views menu item. Below you can see two examples of sending a view using `Countly.recordview` function.

```javascript
// record a view on your application
Countly.recordView("HomePage");
Countly.recordView("Dashboard");
```

While manually tracking views, you may want to add custom segmentation to them.

```javascript
Map<String, Object> segments = {
  "Cats": 123,
  "Moons": 9.98,
  "Moose": "Deer"
};
Countly.recordView("HomePage", segments);
```
