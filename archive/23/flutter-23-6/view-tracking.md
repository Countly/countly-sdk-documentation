---
title: "Flutter (23.6) > View tracking"
id: 22712581413273
url: https://support.countly.com/hc/en-us/articles/22712581413273-Flutter-23-6
section: "SDK Archive"
edited_at: 2023-09-07T08:37:01Z
page: ../flutter-23-6.md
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
