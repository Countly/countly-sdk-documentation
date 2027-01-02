---
title: "Web analytics (JavaScript) > Heatmaps"
id: 360037441932
url: https://support.countly.com/hc/en-us/articles/360037441932-Web-analytics-JavaScript
section: "SDK Specs"
edited_at: 2026-12-29T12:01:02Z
page: ../web-analytics-javascript.md
---

## Heatmaps

Heatmaps feature is a web exclusive plugin that helps you to visualize user interactions on your website. Web SDK supports this functionality by providing user click and scroll information to your server. Then from your server, you can trigger Heatmaps overlay to visualize these click clusters and scroll zones on your website.

To display this overlay the SDK loads certain scripts from your server. To enable these scripts to be loaded from somewhere else other than the Countly server SDK sends information to (for example your internal server), the SDK offers a whitelisting option during the initialization. To whitelist domains other than your Countly server you should provide an array of these domains, as String values, under the `heatmap_whitelist` flag during the initialization:

**Asynchronous**

```javascript
Countly.app_key = "YOUR_APP_KEY";
Countly.url = "https://try.count.ly";
Countly.heatmap_whitelist = ["https://you.domain1.com", "https://you.domain2.com"];
```

**Synchronous**

```javascript
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "https://try.count.ly",
  heatmap_whitelist: ["https://you.domain1.com", "https://you.domain2.com"]
});
```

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

In the event you are facing issues with viewing heatmaps, kindly go through this [Troubleshooting guide](https://support.countly.com/hc/en-us/articles/31452400738204).

> [!NOTE]
> **Viewing heatmaps with HTTP/HTTPS content:**
>
> Note that browsers do not allow loading HTTP iframe content on HTTPS websites. For this reason, if you are using HTTPS on your Countly instance, you will only be able to view HTTPS content and no HTTP page content will be visible.

After you integrate the SDK and start sending click data, all generated heatmaps may be viewed under **Analytics > Heatmaps****Analytics > Views**, on the **Heatmaps** tab.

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

As with Click Heatmaps, collected data is viewable under **Analytics > Heatmaps****Analytics > Views**, on the **Heatmaps** tab. Once a view is open, use the **Heatmap Type** list on the top bar to switch between the maps:

![The same web page with the Click Map, which shows where visitors click, and with the Scroll Map, which shows how far down they scroll](https://support.countly.com/hc/article_attachments/32878701657116)
