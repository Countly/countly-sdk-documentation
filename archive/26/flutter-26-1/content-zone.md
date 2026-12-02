---
title: "Flutter (26.1) > Content Zone"
id: 32257913509404
url: https://support.countly.com/hc/en-us/articles/32257913509404-Flutter-26-1
section: "SDK Archive"
edited_at: 2026-12-01T16:18:37Z
page: ../flutter-26-1.md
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

### Fine Tuning Content

Content checks happens in every 30 seconds by default. It could be configurable while initializing the SDK (min. 15 seconds.)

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

### Display Options

SDK offers two distinct ways for you to display your content. Immersive mode is on by default and avoids cutouts but if you find it too aggressive you can switch to safe area mode during SDK initialization to also avoid navigation bar and status bar:

```java
config.content.setWebviewDisplayOption(WebViewDisplayOption.safeArea);
// or
config.content.setWebviewDisplayOption(WebViewDisplayOption.immersive);
```
