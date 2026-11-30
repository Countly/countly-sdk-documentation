---
title: "Web analytics (JavaScript) (22.02.X) > Heatmaps"
id: 8911877681945
url: https://support.countly.com/hc/en-us/articles/8911877681945-Web-analytics-JavaScript-22-02-X
section: "SDK Archive"
edited_at: 2026-10-30T20:43:21Z
page: ../web-analytics-javascript-22-02-x.md
---

## Heatmaps

### Tracking Clicks

This method will automatically track clicks on the last reported view and display them on the heatmap.

**Asynchronous**

```javascript
Countly.q.push(['track_clicks']);
```

**Synchronous**

```javascript
Countly.track_clicks();
```

In the event you are facing issues with viewing heatmaps, kindly go through this [Troubleshooting guide](https://resources.count.ly/docs/view-analytics#section-troubleshooting).

> [!NOTE]
> **Important notification about viewing heatmaps with HTTP/HTTPS content:**
>
> Note that browsers do not allow loading HTTP iframe content on HTTPS websites. For this reason, if you are using HTTPS on your Countly instance, you will only be able to view HTTPS content and no HTTP page content will be visible.

After you integrate the JS SDK and start sending click data, all generated heatmaps may be viewed under Analytics > Page views, as shown below:

![](https://count.ly/images/guide/b893929-11.png)

### Tracking Scrolls

This method will automatically track scrolls on the last reported view and display them on the heatmap.

**Asynchronous**

```javascript
Countly.q.push(['track_scrolls']);
```

**Synchronous**

```javascript
Countly.track_scrolls();
```

As with Click Heatmaps, collected data is viewable under Analytics > Page views. You may change the heatmap type on the top bar once a view is open.

![](https://count.ly/images/guide/5bc44bc-topbar.png)
