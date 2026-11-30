---
title: "Flutter (23.2) > View tracking"
id: 20143743115801
url: https://support.countly.com/hc/en-us/articles/20143743115801-Flutter-23-2
section: "SDK Archive"
edited_at: 2023-06-29T16:26:15Z
page: ../flutter-23-2.md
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
