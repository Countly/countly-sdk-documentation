---
title: "Android (25.4) > Content Zone"
id: 25399944852892
url: https://support.countly.com/hc/en-us/articles/25399944852892-Android-25-4
section: "SDK Archive"
edited_at: 2026-11-03T19:15:29Z
page: ../android-25-4.md
---

## Content Zone

The Content Zone feature enhances user engagement by delivering various types of content blocks, such as in-app messaging, ads, or user engagement prompts by utilizing Journeys. These content blocks are dynamically served from the content builder on the server, ensuring that users receive relevant and up-to-date information.

Content support is available only on Android API level 28 and above.

> [!NOTE]
> For learning how you can use Journeys & Content Builder to create In-App messages you can check [this](https://support.countly.com/hc/en-us/articles/18995770340380) article.

Only thing you need to do to enable the this feature and start fetching content from the server according to your Journeys, use the following method:

```java
Countly.sharedInstance().contents().enterContentZone()
```

This call will retrieve and display any available content for the user. It will also regularly check if a new content is available, and if it is, will fetch and show it to the user.

### Fine Tuning Content

Content checks happens in every 30 seconds by default. It could be configurable while initializing the SDK (min. 15 seconds.)

```java
countlyConfig.content.setZoneTimerInterval(60); //in seconds
```

If you need to trigger a Journey and display its content after a specific user action you can use the method below to fasten the process:

```java
Countly.sharedInstance().contents().refreshContentZone()
```

When you want to exit from content zone and stop SDK from checking for available content you can use this method:

```java
Countly.sharedInstance().contents().exitContentZone()
```

To get informed when a user closes a content you can register a global content callback during SDK initialization:

```java
countlyConfig.content.setGlobalContentCallback(callback);
```

```java
interface ContentCallback {
  void onContentCallback(ContentStatus contentStatus, Map<String, Object> contentData);
}
```

The `contentStatus` will indicate either `COMPLETED` or `CLOSED`.

### Deep Links

You can create deep links with content buttons on Journey creation screen:

![](https://support.countly.com/hc/article_attachments/25399967197084)

This will work on the same principles with Push Notifications so you can check out our [documentation below](../android-25-4.md#deep-links-1) to see what you need (like **intent filters.**) In addition to that, if you would like the content to be closed during intent redirection you can add `&close=1` to the end of your deep links.

### Display Options

SDK offers two distinct ways for you to display your content. Immersive mode is on by default and avoids cutouts but if you find it too aggressive you can switch to safe area mode during SDK initialization to also avoid navigation bar and status bar:

```java
// IMMERSIVE or SAFE_AREA
config.setWebviewDisplayOption(WebViewDisplayOption);
```

![](https://support.countly.com/hc/article_attachments/25399944844828)
