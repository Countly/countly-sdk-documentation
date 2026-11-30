---
title: "Web analytics (JavaScript) (25.1.X) > Other Features and Notes > Content Zone"
id: 19642070752924
url: https://support.countly.com/hc/en-us/articles/19642070752924-Web-analytics-JavaScript-25-1-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:31Z
page: ../../web-analytics-javascript-25-1-x.md
---

### Content Zone

The Content Zone feature enhances user engagement by delivering various types of content blocks, such as in-app messaging, ads, or user engagement prompts. These content blocks are dynamically served from the content builder on the server, ensuring that users receive relevant and up-to-date information.

To start fetching content from the server, use the following method:

**Asynchronous**

```javascript
Countly.q.push(() => { Countly.content.enterContentZone(); });

// or
Countly.q.push(['content.enterContentZone']);
```

**Synchronous**

```javascript
Countly.content.enterContentZone();
```

This call will retrieve and display any available content for the user. It will also regularly check if a new content is available, and if it is, will fetch and show it to the user.

When you want to exit from content zone and stop SDK from checking for available content you can use this method:

**Asynchronous**

```javascript
Countly.q.push(() => { Countly.content.exitContentZone(); });

// or 
Countly.q.push(['content.exitContentZone']);
```

**Synchronous**

```javascript
Countly.content.exitContentZone();
```

If you need to change the frequency of content zone requests from default 30 seconds, you can give a custom value for intervals, in seconds, during init:

**Asynchronous**

```javascript
Countly.content_zone_timer_interval = 45; // seconds
     
// Initialize the SDK
```

**Synchronous**

```javascript
Countly.init({
  app_key: "YOUR_APP_KEY",
  url: "https://your.server.ly",
  content_zone_timer_interval: 45, //seconds
});
```
