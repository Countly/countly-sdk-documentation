---
title: "React Native (Bridge) (23.02.X) > View tracking"
id: 23707508848025
url: https://support.countly.com/hc/en-us/articles/23707508848025-React-Native-Bridge-23-02-X
section: "SDK Archive"
edited_at: 2023-10-05T16:46:11Z
page: ../react-native-bridge-23-02-x.md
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

![001.png](https://support.countly.com/hc/article_attachments/23707508836505)
