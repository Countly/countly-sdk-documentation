---
title: "Android (26.1) > Content Zone"
id: 31949019678108
url: https://support.countly.com/hc/en-us/articles/31949019678108-Android-26-1
section: "SDK Archive"
edited_at: 2026-11-19T10:08:37Z
page: ../android-26-1.md
---

## Content Zone

The Content Zone feature enhances user engagement by delivering various types of content blocks, such as in-app messaging, ads, or user engagement prompts by utilizing Journeys. These content blocks are dynamically served from the content builder on the server, ensuring that users receive relevant and up-to-date information.

Content support is available only on Android API level 28 and above.

> [!WARNING]
> If you want the SDK to never use a WebView, use the `ly.count.android:sdk-nw` artifact. That build keeps every WebView based interface disabled, so it does not show content blocks, and the configuration can not turn the behavior back on. The `ly.count.android:sdk` artifact shows them as documented here.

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

![](https://support.countly.com/hc/article_attachments/31949048063388)

This will work on the same principles with Push Notifications so you can check out our [documentation below](../android-26-1.md#deep-links-1) to see what you need (like **intent filters.**) In addition to that, if you would like the content to be closed during intent redirection you can add `&close=1` to the end of your deep links.

> [!NOTE]
> As of 26.1.5, links that carry their own query parameters, such as deep links with parameters, are parsed correctly. On earlier versions those query additions were not supported.

You can restrict which URI schemes content and Feedback Widget overlay links are allowed to open through `ACTION_VIEW`. When you provide a non-empty list, only links whose scheme is in the list are opened. When left empty (the default), any scheme except the known-dangerous ones ("file", "content", "javascript", "jar", "data") is allowed, so http(s) and deep links keep working. Schemes are matched case-insensitively.

```java
List<String> allowedSchemes = new ArrayList<>();
allowedSchemes.add("https");
allowedSchemes.add("myapp");
countlyConfig.content.setAllowedIntentSchemes(allowedSchemes);
```

#### Handling Links in Your App

By default, the SDK opens a link from the content or Feedback Widget web view with an `ACTION_VIEW` intent, which hands the link over to the system browser or to whichever app claims it. If you would rather route the link yourself, for example to send your own deep links straight to the correct screen, provide a handler during initialization. Return `true` from the handler when your app has handled the URL. Returning `false`, or not providing a handler at all, makes the SDK open the URL as usual.

```java
countlyConfig.content.setContentUrlHandler(new ContentUrlHandler() {
  @Override
  public boolean onContentUrl(String url) {
    if (url.startsWith("myapp://")) {
      navigateToScreen(url); // route the deep link inside your app
      return true;
    }
    return false; // let the SDK open the link
  }
});
```

> [!WARNING]
> This is an experimental feature, so it may receive breaking changes.

### Display Options

SDK offers two distinct ways for you to display your content. Immersive mode is on by default and avoids cutouts but if you find it too aggressive you can switch to safe area mode during SDK initialization to also avoid navigation bar and status bar:

```java
// IMMERSIVE or SAFE_AREA
config.setWebviewDisplayOption(WebViewDisplayOption);
```

![](https://support.countly.com/hc/article_attachments/31949019652636)

If you want to turn off all WebView-based UI in the SDK, you can disable it during initialization. When disabled, the SDK never creates or shows a WebView for any feature. This covers the Content feature overlay, Feedback Widgets (surveys, NPS, and rating widgets), and the rating popup. WebView UI is enabled by default.

```java
config.disableWebView();
```

As of 26.1.5, the SDK also reports the theme your app is currently rendering with, light or dark, when it requests content, Feedback Widgets, and rating widgets, so they are displayed in matching conditions. This happens automatically and requires no configuration. When the theme cannot be resolved, the widget is displayed with its default appearance.
