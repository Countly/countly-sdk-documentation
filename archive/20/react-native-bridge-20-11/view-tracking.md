---
title: "React Native (Bridge) (20.11) > View tracking"
id: 6505713479577
url: https://support.countly.com/hc/en-us/articles/6505713479577-React-Native-Bridge-20-11
section: "SDK Archive"
edited_at: 2026-12-01T10:10:36Z
page: ../react-native-bridge-20-11.md
---

## View tracking

You may track custom views with the following code snippet:

```javascript
Countly.recordView("View Name")
```

While manually tracking views, you may add your custom segmentation to them like this:

```javascript
var viewSegmentation = { "Country": "Germany", "Age": "28" };
Countly.recordView("View Name", viewSegmentation);
```

To review the resulting data, open the dashboard and go to `Analytics > Views`. For more information on how to use view tracking data to its fullest potential, click [here](http://resources.count.ly/docs/view-analytics).

![](https://count.ly/images/guide/1059a04-3.PNG)
