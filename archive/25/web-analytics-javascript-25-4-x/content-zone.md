---
title: "Web analytics (JavaScript) (25.4.X) > Content Zone"
id: 25401720887068
url: https://support.countly.com/hc/en-us/articles/25401720887068-Web-analytics-JavaScript-25-4-X
section: "Legacy SDK Docs"
edited_at: 2026-11-03T19:15:28Z
page: ../web-analytics-javascript-25-4-x.md
---

## Content Zone

The Content Zone feature enhances user engagement by delivering various types of content blocks, such as in-app messaging, ads, or user engagement prompts by utilizing Journeys. These content blocks are dynamically served from the content builder on the server, ensuring that users receive relevant and up-to-date information.

> [!NOTE]
> For learning how you can use Journeys & Content Builder to create In-App messages you can check [this](https://support.countly.com/hc/en-us/articles/18995770340380) article.

Only thing you need to do to enable the this feature and start fetching content from the server according to your Journeys, use the following method:

**Asynchronous**

```javascript
Countly.q.push(() => { Countly.content.enterContentZone(); });

// or
Countly.q.push(['content.enterContentZone']);

// or with filtering you can pick and choose which content to show (SDK version 25.4.3)
function filter(params) {
    var shouldContentBeShown = true;
    console.log("Content filter called with params:", params);
    // Add your content filtering logic here and determine whether to show content
    return shouldContentBeShown;
}

Countly.q.push(['content.enterContentZone', filter]);
```

**Synchronous**

```javascript
Countly.content.enterContentZone();

// or with filtering you can pick and choose which content to show (SDK version 25.4.3)
function filter(params) {
    var shouldContentBeShown = true;
    console.log("Content filter called with params:", params);
    // Add your content filtering logic here and determine whether to show content
    return shouldContentBeShown;
}

Countly.content.enterContentZone(filter);
```

This call will retrieve and display any available content for the user. It will also regularly check if a new content is available, and if it is, will fetch and show it to the user.

### Fine Tuning Content

If you need to trigger a Journey and display its content after a specific user action you can use the method below to fasten the process:

**Asynchronous**

```javascript
Countly.q.push(() => { Countly.content.refreshContentZone(); });

// or
Countly.q.push(['content.refreshContentZone']);
```

**Synchronous**

```javascript
Countly.content.refreshContentZone();
```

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

If you need to change the frequency of content zone requests from default 30 seconds, you can give a custom value for intervals, in seconds, during init (min. 15 seconds):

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
