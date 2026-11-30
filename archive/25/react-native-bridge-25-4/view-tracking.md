---
title: "React Native (Bridge) (25.4) > View Tracking"
id: 27234449361436
url: https://support.countly.com/hc/en-us/articles/27234449361436-React-Native-Bridge-25-4
section: "SDK Archive"
edited_at: 2026-11-03T19:15:26Z
page: ../react-native-bridge-25-4.md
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

![001.png](https://support.countly.com/hc/article_attachments/27234404911260)
