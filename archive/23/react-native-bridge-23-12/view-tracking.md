---
title: "React Native (Bridge) (23.12) > View tracking"
id: 31332062133913
url: https://support.countly.com/hc/en-us/articles/31332062133913-React-Native-Bridge-23-12
section: "SDK Archive"
edited_at: 2026-11-03T19:15:40Z
page: ../react-native-bridge-23-12.md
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

To review the resulting data, open the dashboard and go to `Analytics > Views`. For more information on how to use view tracking data to its fullest potential, click [here](https://support.count.ly/hc/en-us/articles/360037639651-Views-and-heatmaps).

![001.png](https://support.countly.com/hc/article_attachments/31332073384089)
