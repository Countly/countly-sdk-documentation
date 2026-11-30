---
title: "Java > Content Zone"
id: 360037813891
url: https://support.countly.com/hc/en-us/articles/360037813891-Java
section: "SDK Specs"
edited_at: 2026-11-30T13:35:26Z
page: ../java.md
---

## Content Zone

The Content Zone feature enhances user engagement by delivering various types of content blocks, such as in-app messaging or user engagement prompts, by utilizing Journeys. These content blocks are dynamically served from the Content Builder on the server, so users receive relevant and up-to-date information.

> [!NOTE]
> For learning how you can use Journeys & Content Builder to create In-App messages you can check [this](https://support.countly.com/hc/en-us/articles/18995770340380) article.

Content is fetched by the core SDK and drawn by the `ly.count.sdk:java-ui` artifact (Java 17 and JavaFX 20 or newer, see [Adding the JavaFX UI](../java.md#adding-the-javafx-ui)), or by a display of your own. Enable the feature when initializing the SDK:

```java
Config config = new Config("http://YOUR.SERVER.COM", "YOUR_APP_KEY", targetFolder)
  .enableFeatures(Config.Feature.Sessions, Config.Feature.Events, Config.Feature.Content);

Countly.instance().init(config);
```

Then, from your JavaFX application, enter the content zone:

```java
CountlyWebView.enableContentZone();
```

This call registers the JavaFX display, retrieves and shows any available content for the user, and regularly checks whether new content is available. Content is placed against the window your application is using and follows it if it is moved to another monitor. If your application has several windows, pass the one content should follow:

```java
CountlyWebView.enableContentZone(myWindow);
```

The events a content block records are sent to the server right away, so a Journey can react to them. Only one content block or feedback widget is on screen at a time.

If consent is required, this feature uses the `Config.Feature.Content` consent.

### Fine Tuning Content

Content checks happen every 30 seconds by default. The interval can be changed while initializing the SDK; values below 15 seconds are ignored:

```java
config.content.setZoneTimerInterval(60); // in seconds
```

If you need to trigger a Journey and display its content after a specific user action, you can use the method below to flush the event queue and check again right away:

```java
Countly.instance().content().refreshContentZone();
```

When you want to exit the content zone and stop the SDK from checking for available content, use this method. A content block that is already on screen stays there so the user can finish with it:

```java
CountlyWebView.disableContentZone();
```

While building content you can show one specific content block by its ID, bypassing the server's targeting:

```java
Countly.instance().content().previewContent("CONTENT_ID");
```

### Content Triggers

From version 26.12.0, the SDK shows the content of a journey or a campaign right after the action that starts it. The server sends the list of these actions, the content triggers, with the [SDK behavior settings](../java.md#sdk-behavior-settings). When your application records one of them while the content zone is entered, the SDK sends its queued requests and asks for the content at once, instead of waiting for the next content check.

A content trigger can be:

- an event, by its key,
- a view, when it starts or when it ends,
- the start of a session,
- a change of user properties,
- a handled exception.

For the same content trigger, the SDK asks for content at most once in 10 seconds. When a journey starts on any view, any user property change, or any error, this limit is 60 seconds. If none of the queued requests can be sent for 2.5 seconds, for example while the backoff mechanism holds them back, the SDK does not ask for the content, and the next regular content check gets it. If the server has no content yet, the SDK asks again after 1 second, up to 3 requests in total.

Content triggers arrive with the SDK behavior settings, so they need the settings updates to be on. When the server sends no content triggers, or when you turn them off, only the event keys and view names in the Journey Trigger Events and Journey Trigger Views settings of SDK Manager make the SDK ask for content in this way.

To turn content triggers off:

```java
config.content.disableAutoContentTriggers();
```

This call is experimental, and it can change in a future release.

### Content Callbacks

To get informed when a user closes or completes a content block you can register a global content callback during SDK initialization:

```java
config.content.setGlobalContentCallback(callback);
```

```java
interface ContentCallback {
  void onContentCallback(ContentStatus contentStatus, Map<String, Object> contentData);
}
```

The `contentStatus` will indicate either `COMPLETED` or `CLOSED`, and `contentData` holds the parameters the content block sent along when it ended.

### Handling Links

By default, a link in a content block or a Feedback Widget is opened in the system browser: through `java.awt.Desktop` on macOS and Windows, and on Linux through the desktop's own launchers (`xdg-open` and its relatives; set the `BROWSER` environment variable to force a particular browser). A link that also carries `&close=1` closes the content block when it is opened.

If you would rather route links yourself, for example to send your own deep links straight to the correct screen, provide a handler during initialization. Return `true` when your application has handled the URL. Returning `false`, or not providing a handler, makes the SDK open the URL as usual. The handler is consulted for Feedback Widget links as well.

```java
config.content.setContentUrlHandler(url -> {
  if (url.startsWith("myapp://")) {
    navigateToScreen(url); // route the deep link inside your app
    return true;
  }
  return false; // let the SDK open the link
});
```

### Display Options

By default, content blocks and feedback widget cards are laid out inside the application window, as borderless windows that belong to it and move with it. To lay them out over the work area of the screen the application is on instead, where they stay in place and on top when the application window moves, set this once before anything is shown:

```java
CountlyWebView.setShowWidgetsWithinApp(false);
```

Inside the application window, a content block that covers the whole window is clipped to rounded corners so it does not paint past the corners of your window. The default radius is 10 pixels; match it to your window, or pass `0` for square windows:

```java
CountlyWebView.setOverlayCornerRadius(12);
```

If a widget or a content block does not look the way it should, turn on page diagnostics to log what each page managed to load, including failed images and font loading status:

```java
CountlyWebView.setWebViewDiagnosticsEnabled(true);
```

### Using Your Own Display

`CountlyWebView` is a convenience for JavaFX. To draw content with another toolkit, implement `ly.count.sdk.java.internal.ContentDisplay` and register it before entering the content zone:

```java
Countly.instance().content().setContentDisplay(myDisplay);
Countly.instance().content().enterContentZone();
```

```java
interface ContentDisplay {
  // the width and height, in pixels, of the area content will be laid out on
  ContentScreen getScreen();
  // show the block; call onClosed exactly once when it is gone, also when it could not be shown
  void present(ContentData content, ContentCloseCallback onClosed);
}
```

A display must call the `onClosed` callback it is handed exactly once, otherwise the content zone never resumes fetching. Events the content asks to record are handed to `Countly.instance().content().recordContentEvents(eventsJson)`.
