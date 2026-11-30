---
title: "Android (24.7) > Other Features and Notes > Content Zone"
id: 18156925767068
url: https://support.countly.com/hc/en-us/articles/18156925767068-Android-24-7
section: "SDK Archive"
edited_at: 2026-11-03T19:15:35Z
page: ../../android-24-7.md
---

### Content Zone

> [!WARNING]
> **Note:** This is an experimental feature available from version 24.7.5!

The Content Zone feature enhances user engagement by delivering various types of content blocks, such as in-app messaging, ads, or user engagement prompts. These content blocks are dynamically served from the content builder on the server, ensuring that users receive relevant and up-to-date information.

To start fetching content from the server, use the following method:

```java
Countly.sharedInstance().contents().enterContentZone()
```

This call will retrieve and display any available content for the user. It will also regularly check if a new content is available, and if it is, will fetch and show it to the user.

This regular check happens in every 30 seconds by default. It could be configurable while initializing the SDK through

```java
countlyConfig.content.setZoneTimerInterval(60); //in seconds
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
