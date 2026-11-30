---
title: "React Native (Bridge) (25.1.X) > View Tracking"
id: 20834348324380
url: https://support.countly.com/hc/en-us/articles/20834348324380-React-Native-Bridge-25-1-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:30Z
page: ../react-native-bridge-25-1-x.md
---

## View Tracking

You may track custom views with the following code snippet:

```javascript
Countly.recordView("View Name")
```

While manually tracking views, you may add your custom segmentation to them like this:

```javascript
var viewSegmentation = { "Country": "Germany", "Age": "28" };
Countly.recordView("View Name", viewSegmentation);
```

To review the resulting data, open the dashboard and go to `Analytics > Views`

![001.png](https://support.countly.com/hc/article_attachments/20834348315292)
