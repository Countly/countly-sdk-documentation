---
title: "Flutter > Content Zone"
id: 360037944212
url: https://support.countly.com/hc/en-us/articles/360037944212-Flutter
section: "SDK Specs"
edited_at: 2026-12-02T01:37:51Z
page: ../flutter.md
---

## Content Zone

The Content Zone feature enhances user engagement by delivering various types of content blocks, such as in-app messaging, ads, or user engagement prompts by utilizing Journeys. These content blocks are dynamically served from the content builder on the server, ensuring that users receive relevant and up-to-date information.

Content support for Android platform is available only on API level 28 and above.

> [!NOTE]
> For learning how you can use Journeys & Content Builder to create In-App messages you can check [this](https://support.countly.com/hc/en-us/articles/18995770340380) article.

Only thing you need to do to enable the this feature and start fetching content from the server according to your Journeys, use the following method:

```java
Countly.instance.content.enterContentZone()
```

This call will retrieve and display any available content for the user. It will also regularly check if a new content is available, and if it is, will fetch and show it to the user.

You can also enter the content zone without code, with the Content Zone setting in SDK Manager (Enable Content Zone in Countly versions before 27.0). In Android and iOS, the SDK applies this setting only when it starts, and on the very first start, when the first SDK behavior settings arrive. A change of the setting while the app runs takes effect at the next start, so the setting never exits a content zone that your app entered.

If consent is required, the content zone needs the `content` consent. On the web, when the device ID changes without merge, the SDK exits the content zone and closes the content of the previous user. Call `enterContentZone` again to show content to the new user.

### Fine Tuning Content

Content checks happen every 30 seconds by default. This can be configured while initializing the SDK. In Android and iOS, values of 15 seconds or less are ignored. On the web, values below 15 seconds are raised to 15 seconds.

```java
countlyConfig.content.setZoneTimerInterval(60) //in seconds
```

If you need to trigger a Journey and display its content after a specific user action you can use the method below to fasten the process:

```java
Countly.instance.content.refreshContentZone()
```

When you want to exit from content zone and stop SDK from checking for available content you can use this method:

```java
Countly.instance.content.exitContentZone()
```

It also closes the content that is on the screen.

To get informed when a user closes a content you can register a global content callback during SDK initialization:

> [!NOTE]
> **Platform Info**
> This feature is not supported in the Web platform.

```java
countlyConfig.content.setGlobalContentCallback((contentStatus, contentData))
```

```java
typedef ContentCallback = void Function(ContentStatus contentStatus, Map<String, dynamic> contentData);
```

The `contentStatus` will indicate either `ContentStatus.completed` or `ContentStatus.closed`.

### Content Triggers

From version 26.8.0, with Countly 27.0.1 or later, the SDK shows the content of a journey or a campaign right after the action that starts it, in Android and iOS. The server sends the list of these actions, the content triggers, with the SDK behavior settings. When your app records one of them while the content zone is entered, the SDK sends its queued data and asks for the content at once, instead of waiting for the next content check.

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

```java
config.content.disableAutoContentTriggers();
```

### Display Options

SDK offers two distinct ways for you to display your content. Immersive mode is on by default and avoids cutouts but if you find it too aggressive you can switch to safe area mode during SDK initialization to also avoid navigation bar and status bar:

```java
config.content.setWebviewDisplayOption(WebViewDisplayOption.safeArea);
// or
config.content.setWebviewDisplayOption(WebViewDisplayOption.immersive);
```

In iOS, you can also change how content is displayed. These options are experimental, and they can change in a future release:

```java
// turn off pinch and double tap zoom in the content web view
config.content.disableZoom();
// keep the content in its portrait layout whatever the device orientation is
config.content.disableRotation();
// reload content whose page does not appear while it loads, instead of closing it
config.content.enableContentReloadOnStall();
// how long content may take to appear before it is reloaded, in milliseconds (default 1000)
config.content.setContentReloadOnStallTimeout(2000);
```

> [!WARNING]
> `disableRotation` is meant for apps that lock their own orientation. In an app that rotates, the content keeps its portrait placement, which can put it outside the visible area of a landscape window.

In Android, you can turn off every feature that the SDK shows in a web view: content, feedback widgets and rating widgets:

```java
config.disableWebView();
```

When the SDK requests content, feedback widgets and rating widgets, it sends the theme that your app uses, light or dark, so that they are shown in a matching theme. This happens automatically in Android, iOS and Web.

### Global Content Segmentation

You can add a segmentation to every event that content records, and to the events of NPS, survey and rating widgets, in Android, iOS and Web:

```java
Countly.instance.content.setGlobalContentSegmentation({"app_section": "store", "plan": "pro"});

// to clear it
Countly.instance.content.setGlobalContentSegmentation({});
```

Each call replaces the previous segmentation, and an empty map clears it. The segmentation is kept while the app runs, and it is not restored after a restart. In iOS, `presentRatingWidgetWithID` does not send it.

> [!NOTE]
> This is an experimental feature, and it can change in a future release.

### Previewing Content

To show one specific content, for example while you test it, preview it by its ID, in Android and iOS. This fetches the content once and does not start periodic content updates:

```java
Countly.instance.content.previewContent("CONTENT_ID");
```

> [!NOTE]
> This is an experimental feature, and it can change in a future release.
