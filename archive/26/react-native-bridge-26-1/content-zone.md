---
title: "React Native (Bridge) (26.1) > Content Zone"
id: 32266811551260
url: https://support.countly.com/hc/en-us/articles/32266811551260-React-Native-Bridge-26-1
section: "SDK Archive"
edited_at: 2026-12-02T01:05:27Z
page: ../react-native-bridge-26-1.md
---

## Content Zone

The Content Zone feature enhances user engagement by delivering various types of content blocks, such as in-app messaging, ads, or user engagement prompts by utilizing Journeys. These content blocks are dynamically served from the content builder on the server, ensuring that users receive relevant and up-to-date information.

Content support for Android platform is available only on API level 28 and above.

> [!NOTE]
> For learning how you can use Journeys & Content Builder to create In-App messages you can check [this](https://support.countly.com/hc/en-us/articles/18995770340380) article.

Only thing you need to do to enable this feature and start fetching content from the server according to your Journeys, use the following method:

```javascript
Countly.content.enterContentZone();
```

This call will retrieve and display any available content for the user. It will also regularly check if a new content is available, and if it is, will fetch and show it to the user.

### Fine Tuning Content

Content checks happen every 30 seconds by default. This can be configured while initializing the SDK (minimum 15 seconds).

```javascript
countlyConfig.content.setZoneTimerInterval(60); // in seconds
```

If you need to trigger a Journey and display its content after a specific user action you can use the method below to speed up the process:

```javascript
Countly.content.refreshContentZone();
```

When you want to exit from the content zone and stop the SDK from checking for available content you can use this method:

```javascript
Countly.content.exitContentZone();
```

To get informed when a user closes a content you can register a global content callback during SDK initialization:

```javascript
countlyConfig.content.setGlobalContentCallback(callback);
```

### Content Preview

If you want to preview a specific content directly, without entering the content zone, use:

```javascript
Countly.content.previewContent("CONTENT_ID");
```

### Display Options

Content and feedback widgets are displayed in immersive mode by default. If you want the SDK to respect the safe area instead, choose a display option during initialization:

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
countlyConfig.content.setWebViewDisplayOption(Countly.webViewDisplayOption.SAFE_AREA);
await Countly.initWithConfig(countlyConfig);
```
