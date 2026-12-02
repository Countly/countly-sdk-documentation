---
title: "Android > Content Zone"
id: 360037754031
url: https://support.countly.com/hc/en-us/articles/360037754031-Android
section: "SDK Specs"
edited_at: 2026-12-02T01:37:46Z
page: ../android.md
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

You can also enter the content zone without code, with the Content Zone setting in SDK Manager (Enable Content Zone in Countly versions before 27.0). The SDK applies this setting only when it starts, and on the very first start, when the first SDK behavior settings arrive. A change of the setting while the app runs takes effect at the next start, so the setting never exits a content zone that your app entered.

### Fine Tuning Content

Content checks happen every 30 seconds by default. This can be configured while initializing the SDK. Values of 15 seconds or less are ignored.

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

### Content Triggers

From version 26.8.1, with Countly 27.0.1 or later, the SDK shows the content of a journey or a campaign right after the action that starts it. The server sends the list of these actions, the content triggers, with the SDK behavior settings. When your app records one of them while the content zone is entered, the SDK sends its queued data and asks for the content at once, instead of waiting for the next content check.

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
countlyConfig.content.disableAutoContentTriggers();
```

This call is experimental, and it can change in a future release.

### Deep Links

You can create deep links with content buttons on Journey creation screen:

![](https://support.countly.com/hc/article_attachments/24856982028956)

This will work on the same principles with Push Notifications so you can check out our [documentation below](../android.md#deep-links-1) to see what you need (like **intent filters.**) In addition to that, if you would like the content to be closed during intent redirection you can add `&close=1` to the end of your deep links.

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

![](https://support.countly.com/hc/article_attachments/25626859477020)

If you want to turn off all WebView-based UI in the SDK, you can disable it during initialization. When disabled, the SDK never creates or shows a WebView for any feature. This covers the Content feature overlay, Feedback Widgets (surveys, NPS, and rating widgets), and the rating popup. WebView UI is enabled by default.

```java
config.disableWebView();
```

As of 26.1.5, the SDK also reports the theme your app is currently rendering with, light or dark, when it requests content, Feedback Widgets, and rating widgets, so they are displayed in matching conditions. This happens automatically and requires no configuration. When the theme cannot be resolved, the widget is displayed with its default appearance.

### Global Content Segmentation

You can add segmentation to every content event and to the feedback widget events that the SDK records:

```java
Map<String, Object> segmentation = new HashMap<>();
segmentation.put("campaign", "spring");
Countly.sharedInstance().contents().setGlobalContentSegmentation(segmentation);

// to clear it
Countly.sharedInstance().contents().setGlobalContentSegmentation(null);
```

The segmentation is kept while the app runs, also when a session ends and a new one starts, and it is not stored. It is not added to the events of the `ratings()` interface, such as a rating recorded with `recordRatingWidgetWithID`. Keys that these events use themselves, such as "rating", "closed", "dismissed", and answer keys, are dropped from it.

> [!NOTE]
> This is an experimental feature, and it can change in a future release.

### Previewing Content

To show one specific content, for example while you test it, preview it by its ID. This fetches the content once and does not start periodic content updates:

```java
Countly.sharedInstance().contents().previewContent("CONTENT_ID");
```

> [!NOTE]
> This is an experimental feature, and it can change in a future release.
