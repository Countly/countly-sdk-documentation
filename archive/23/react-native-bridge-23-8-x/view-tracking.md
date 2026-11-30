---
title: "React Native (Bridge) (23.8.X) > View tracking"
id: 25329719573017
url: https://support.countly.com/hc/en-us/articles/25329719573017-React-Native-Bridge-23-8-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:43Z
page: ../react-native-bridge-23-8-x.md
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

![001.png](https://support.countly.com/hc/article_attachments/25329719563801)
