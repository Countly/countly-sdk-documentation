---
title: "Web analytics (JavaScript) > Content Zone"
id: 360037441932
url: https://support.countly.com/hc/en-us/articles/360037441932-Web-analytics-JavaScript
section: "SDK Specs"
edited_at: 2026-11-30T13:08:56Z
page: ../web-analytics-javascript.md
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

// or with filtering you can pick and choose which content to show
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

// or with filtering you can pick and choose which content to show
function filter(params) {
    var shouldContentBeShown = true;
    console.log("Content filter called with params:", params);
    // Add your content filtering logic here and determine whether to show content
    return shouldContentBeShown;
}

Countly.content.enterContentZone(filter);
```

This call will retrieve and display any available content for the user. It will also regularly check if a new content is available, and if it is, will fetch and show it to the user.

Links in content open in a new tab, and the page they open cannot control your site's tab. Content can open web (`http` and `https`) links, links relative to your site, contact links such as `mailto:` or `tel:`, and app links written as `scheme://`. It does not open any other link, such as a `javascript:` link.

> [!NOTE]
> If consent is required, the content zone needs the `content` consent. Until it is given, `enterContentZone` waits, and the zone is entered as soon as the consent is given. Removing the consent closes the content on screen.

When the device ID changes without merge, the SDK exits the content zone and closes the previous user's content. Call `enterContentZone` again to show content to the new user.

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

If your Journeys start with an event, you can also list that event's key under Journey Trigger Events in the SDK behavior settings on your dashboard. When the SDK records such an event, it sends it right away and then asks for the journey's content, also when the content zone is not entered.

When you want to exit the content zone and stop the SDK from checking for available content, you can use this method. It also closes the content on screen, and content that arrives afterwards, journey content included, is not shown until you call `enterContentZone` again:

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

### Global Content Segmentation

You can add a segmentation to every event that content and feedback widgets record, for example to tell which part of your site they were shown on. Set it during init with `global_content_segmentation`, or at any time with `content.setGlobalContentSegmentation`:

**Asynchronous**

```javascript
Countly.global_content_segmentation = { site_section: "store", plan: "pro" };

// Initialize the SDK

// or set it later
Countly.q.push(['content.setGlobalContentSegmentation', { site_section: "checkout" }]);
```

**Synchronous**

```javascript
Countly.init({
  app_key: "YOUR_APP_KEY",
  url: "https://your.server.ly",
  global_content_segmentation: { site_section: "store", plan: "pro" }
});

// or set it later
Countly.content.setGlobalContentSegmentation({ site_section: "checkout" });
```

Each call replaces the previous segmentation, and `null` removes it. Values can be strings, numbers, booleans or arrays of these, and the SDK's internal limits for keys and values apply. The segmentation is kept in memory only, so set it on every page. It stays when the device ID changes.

It is added to the events of content (content zone and journey content) and of feedback widgets shown with `present_feedback_widget`, `feedback.showNPS`, `feedback.showSurvey` or `feedback.showRating`, or reported with `reportFeedbackWidgetManually` or `recordRatingWidgetWithID`. The rating popups of `presentRatingWidgetWithID`, `initializeRatingWidgets` and `enableRatingWidgets` do not get it. When an event already has a key of the same name, the event's own value is kept. Keys the server reads on these events, such as `rating`, `comment`, `closed`, `campaign_id`, `content_id`, `journey_id` and keys starting with `answ`, are left out.

### Content Theme

The SDK tells content and feedback widgets whether your site is shown in a light or a dark theme. Content is shown in dark mode when dark mode is enabled for it in the content builder.

By default the SDK follows your site. It uses the `color-scheme` that your page's CSS sets on the root element, or the `color-scheme` meta tag, when it names only light or only dark. Otherwise it uses the visitor's browser setting for light or dark mode. To set the theme yourself, use the `content_theme` init option or `content.setTheme` with one of these values:

- `"dark"` or `"light"` - always use that theme
- `false` - do not pass a theme
- `null` - follow the site (default)

**Asynchronous**

```javascript
Countly.content_theme = "dark";

// Initialize the SDK

// or set it later, for example when the visitor switches your site's theme
Countly.q.push(['content.setTheme', "light"]);
```

**Synchronous**

```javascript
Countly.init({
  app_key: "YOUR_APP_KEY",
  url: "https://your.server.ly",
  content_theme: "dark"
});

// or set it later, for example when the visitor switches your site's theme
Countly.content.setTheme("light");
```

The SDK reads the theme each time content or a feedback widget opens. Content already on screen keeps the theme it opened with.
