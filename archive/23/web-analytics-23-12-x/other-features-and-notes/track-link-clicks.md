---
title: "Web analytics (23.12.X) > Other Features and Notes > Track Link Clicks"
id: 31592459504537
url: https://support.countly.com/hc/en-us/articles/31592459504537-Web-analytics-23-12-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:39Z
page: ../../web-analytics-23-12-x.md
---

### Track Link Clicks

This method will track clicks to specific links and will report events with the **linkClick** key as well as the link's text, ID, and URLs as segments.

All links will automatically be tracked by default for the entire page, but you may provide the parent node as a parameter for which to track link clicks.

**Asynchronous**

```javascript
Countly.q.push(['track_links']);
```

**Synchronous**

```javascript
Countly.track_links();
```

As soon as you include this one-liner coder, you will automatically be able to see the "linkClick" event in your dashboard as data flows in with the text, ID, and URLs as segments.
