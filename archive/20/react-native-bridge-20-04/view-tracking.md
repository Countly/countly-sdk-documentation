---
title: "React Native (Bridge) (20.04) > View tracking"
id: 900003765726
url: https://support.countly.com/hc/en-us/articles/900003765726-React-Native-Bridge-20-04
section: "SDK Archive"
edited_at: 2026-05-19T16:00:54Z
page: ../react-native-bridge-20-04.md
---

## View tracking

You may manually add your own views in your application, and each view will be visible under `Analytics > Views`. Below you may see two examples of sending a view using the `Countly.recordview` function.

```javascript
// record a view on your application
Countly.recordView("My Home Page");
Countly.recordView("Profile Page");
```

While tracking views, you may want to add custom segmentation to them.

```
// record view with segments
Countly.recordView("View with Segment", {"version": "1.0", "_facebook_version": "0.0.1"})
```
