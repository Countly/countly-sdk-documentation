---
title: "React Native (Bridge) > Content Zone"
id: 360037813231
url: https://support.countly.com/hc/en-us/articles/360037813231-React-Native-Bridge
section: "SDK Specs"
edited_at: 2026-12-02T05:24:20Z
page: ../react-native-bridge.md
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

You can also enter the content zone without code, with the Content Zone setting in SDK Manager (Enable Content Zone in Countly versions before 27.0). The SDK applies this setting only when it starts, and on the very first start, when the first SDK behavior settings arrive. A change of the setting while the app runs takes effect at the next start, so the setting never exits a content zone that your app entered.

If consent is required, the content zone needs the `content` consent.

### Fine Tuning Content

Content checks happen every 30 seconds by default. This can be configured while initializing the SDK. Values of 15 seconds or less are ignored.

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

It also closes the content that is on the screen.

To get informed when a user closes a content you can register a global content callback during SDK initialization:

```javascript
countlyConfig.content.setGlobalContentCallback((status, data) => {
  // status is "COMPLETED" or "CLOSED"
});
```

The callback gets the status, `"COMPLETED"` or `"CLOSED"` on both Android and iOS, and the content data.

### Content Triggers

From version 26.8.0, with Countly 27.0.1 or later, the SDK shows the content of a journey or a campaign right after the action that starts it. The server sends the list of these actions, the content triggers, with the SDK behavior settings. When your app records one of them while the content zone is entered, the SDK sends its queued data and asks for the content at once, instead of waiting for the next content check.

A content trigger can be:

- an event, by its key,
- a view, when it starts or when it ends,
- the start of a session,
- a change of user properties,
- a handled exception,
- a change of consent.

For the same content trigger, the SDK asks for content at most once in 10 seconds. When a journey starts on any view, any user property change or any error, this limit is 60 seconds. If none of the queued requests can be sent for 2.5 seconds, for example while the backoff mechanism holds them back, the SDK does not ask for the content, and the next regular content check gets it. If the server has no content yet, the SDK asks again after 1 second, up to 3 requests in total.

Content triggers arrive with the SDK behavior settings, so they need the settings updates to be on. With an older server, or when you turn content triggers off, only the event keys and view names in the Journey Trigger Events and Journey Trigger Views settings of SDK Manager make the SDK ask for content in this way. Countly 27.0.1 marks these two settings as deprecated.

To turn content triggers off:

```javascript
countlyConfig.content.disableAutoContentTriggers();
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

When the SDK requests content, feedback widgets and rating widgets, it sends the theme that your app uses, light or dark, so that they are shown in a matching theme. This happens automatically.
