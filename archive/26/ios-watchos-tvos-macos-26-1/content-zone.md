---
title: "iOS, watchOS, tvOS & macOS (26.1) > Content Zone"
id: 31218713837468
url: https://support.countly.com/hc/en-us/articles/31218713837468-iOS-watchOS-tvOS-macOS-26-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:23Z
page: ../ios-watchos-tvos-macos-26-1.md
---

## Content Zone

The Content Zone feature enhances user engagement by delivering various types of content blocks, such as in-app messaging, ads, or user engagement prompts by utilizing Journeys. These content blocks are dynamically served from the content builder on the server, ensuring that users receive relevant and up-to-date information.

> [!NOTE]
> For learning how you can use Journeys & Content Builder to create In-App messages you can check [this](https://support.countly.com/hc/en-us/articles/18995770340380) article.

Only thing you need to do to enable the this feature and start fetching content from the server according to your Journeys, use the following method:

**Objective-C**

```objectivec
[Countly.sharedInstance.content enterContentZone];
```

**Swift**

```swift
Countly.sharedInstance().content().enterContentZone();
```

This call will retrieve and display any available content for the user. It will also regularly check if a new content is available, and if it is, will fetch and show it to the user.

### Fine Tuning Content

Content checks happens in every 30 seconds by default. It could be configurable while initializing the SDK (min. 15 seconds.)

**Objective-C**

```objectivec
config.content.zoneTimerInterval = 60;
```

**Swift**

```objectivec
config.content.zoneTimerInterval = 60
```

If you need to trigger a Journey and display its content after a specific user action you can use the method below to fasten the process:

**Objective-C**

```objectivec
[Countly.sharedInstance.content refreshContentZone];
```

**Swift**

```swift
Countly.sharedInstance().content().refreshContentZone();
```

When you want to exit from content zone and stop SDK from checking for available content you can use this method:

**Objective-C**

```objectivec
[Countly.sharedInstance.content exitContentZone];
```

**Swift**

```swift
Countly.sharedInstance().content().exitContentZone();
```

To get informed when a user closes a content you can register a global content callback during SDK initialization:

**Objective-C**

```objectivec
[config.content setGlobalContentCallback:^(ContentStatus contentStatus, NSDictionary<NSString *,id> * _Nonnull contentData) {
      // do sth
    }];
```

**Swift**

```swift
config.content().setGlobalContentCallback { contentStatus, contentData in
      // do something
    }
```

The `contentStatus` will indicate either `COMPLETED` or `CLOSED`.

### Deep Links

You can create deep links with content buttons on Journey creation screen:

![](https://support.countly.com/hc/article_attachments/31218713831068)

This will work on the same principles with Push Notifications so you can check out our [documentation below](../ios-watchos-tvos-macos-26-1.md#deep-links-1) to see what you need (like a **URL scheme.**) In addition to that, if you would like the content to be closed during linking you can add `&close=1` to the end of your deep links.

> [!NOTE]
> As of version 26.1.3, links that carry their own query parameters, such as deep links, are parsed correctly for both content and feedback widgets.

### Custom Link Handler

As of version 26.1.3, you can provide a handler that is called when a link is opened from the content web view, letting your app route its own deep links instead of the SDK opening the system browser. The handler receives the URL and should return `YES` if your app handled it, or `NO` to let the SDK open it in the system browser as before. It is called on the main thread.

**Objective-C**

```objectivec
[config.content setContentURLHandler:^BOOL(NSURL *url) {
    if ([self canHandleDeepLink:url]) {
        [self routeDeepLink:url];
        return YES; // the app handled the link
    }
    return NO; // let the SDK open it in the system browser
}];
```

**Swift**

```swift
config.content().setContentURLHandler { url in
    if self.canHandleDeepLink(url) {
        self.routeDeepLink(url)
        return true // the app handled the link
    }
    return false // let the SDK open it in the system browser
}
```

If you want to navigate through your app views, you need to make sure view/window objects must be referenced from a window context, such as SceneDelegate for UIKit apps (UIWindowSceneDelegate).

### Display Options

SDK offers two distinct ways for you to display your content. Immersive mode is used by default which avoids cutouts but if you find it too aggressive you can switch to safe area mode during SDK initialization to also avoid navigation bar and status bar:

**Objective-C**

```objectivec
// IMMERSIVE OR SAFE_AREA
[config.content setWebviewDisplayOption:SAFE_AREA];
```

**Swift**

```swift
// IMMERSIVE OR SAFE_AREA
config.content().setWebviewDisplayOption(SAFE_AREA)
```

![](https://support.countly.com/hc/article_attachments/31218713831452)

### Reloading Content on Stall

As of version 26.1.3, you can have the SDK reload the content web view when its load stalls instead of closing it. A reload reuses the already-warm connection and cached assets, which recovers loads that would otherwise fail when a server or edge drops the initial burst of parallel resource connections. This is disabled by default and, once enabled, stays enabled.

**Objective-C**

```objectivec
[config.content enableContentReloadOnStall];
```

**Swift**

```swift
config.content().enableContentReloadOnStall()
```

You can also adjust how long a load may stall before the SDK reloads it, in milliseconds (default: 1000). This is only used when reload on stall is enabled:

**Objective-C**

```objectivec
[config.content setContentReloadOnStallTimeout:2000];
```

**Swift**

```swift
config.content().setContentReloadOnStallTimeout(2000)
```

### Disabling Zoom

As of version 26.1.3, you can disable user pinch zoom in the content web view. The page's own viewport width and initial scale are preserved, so only zooming is turned off. This is disabled by default and, once enabled, stays enabled.

**Objective-C**

```objectivec
[config.content disableZoom];
```

**Swift**

```swift
config.content().disableZoom()
```

### Disabling Rotation

As of version 26.1.4, you can pin displayed content to the portrait layout. The content is placed with the portrait dimensions whatever the device orientation is, and it is not placed again when the device is rotated. By default, content follows the device orientation. This is disabled by default and, once enabled, stays enabled. It applies to content only, and never to feedback widgets.

**Objective-C**

```objectivec
[config.content disableRotation];
```

**Swift**

```swift
config.content().disableRotation()
```

> [!WARNING]
> This option is intended for applications that lock their own orientation. In an application that does rotate, the content keeps its portrait placement, which can position it outside the visible area of a landscape window.
