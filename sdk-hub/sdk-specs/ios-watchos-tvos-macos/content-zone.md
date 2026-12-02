---
title: "iOS, watchOS, tvOS & macOS > Content Zone"
id: 360037753511
url: https://support.countly.com/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS
section: "SDK Specs"
edited_at: 2026-12-02T01:37:49Z
page: ../ios-watchos-tvos-macos.md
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

You can also enter the content zone without code, with the Content Zone setting in SDK Manager (Enable Content Zone in Countly versions before 27.0). The SDK applies this setting only when it starts, and on the very first start, when the first SDK behavior settings arrive. A change of the setting while the app runs takes effect at the next start, so the setting never exits a content zone that your app entered.

### Fine Tuning Content

Content checks happen every 30 seconds by default. This can be configured while initializing the SDK. Values of 15 seconds or less are ignored.

**Objective-C**

```objectivec
[config.content setZoneTimerInterval:60];
```

**Swift**

```swift
config.content().setZoneTimerInterval(60)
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

### Content Triggers

From version 26.8.1, with Countly 27.0.1 or later, the SDK shows the content of a journey or a campaign right after the action that starts it. The server sends the list of these actions, the content triggers, with the SDK behavior settings. When your app records one of them while the content zone is entered, the SDK sends its queued data and asks for the content at once, instead of waiting for the next content check.

A content trigger can be:

- an event, by its key,
- a view, when it starts or when it ends,
- the start of a session,
- a change of user properties,
- a recorded exception,
- a change of consent.

For the same content trigger, the SDK asks for content at most once in 10 seconds. When a journey starts on any view, any user property change or any error, this limit is 60 seconds. If none of the queued requests can be sent for 2.5 seconds, for example while the backoff mechanism holds them back, the SDK does not ask for the content, and the next regular content check gets it. If the server has no content yet, the SDK asks again after 1 second, up to 3 requests in total.

Content triggers arrive with the SDK behavior settings, so they need the settings updates to be on. With an older server, or when you turn content triggers off, only the event keys and view names in the Journey Trigger Events and Journey Trigger Views settings of SDK Manager make the SDK ask for content in this way. Countly 27.0.1 marks these two settings as deprecated.

To turn content triggers off:

**Objective-C**

```objectivec
[config.content disableAutoContentTriggers];
```

**Swift**

```swift
config.content().disableAutoContentTriggers()
```

This call is experimental, and it can change in a future release.

### Deep Links

You can create deep links with content buttons on Journey creation screen:

![](https://support.countly.com/hc/article_attachments/24857129098780)

This will work on the same principles with Push Notifications so you can check out our [documentation below](../ios-watchos-tvos-macos.md#deep-links-1) to see what you need (like a **URL scheme.**) In addition to that, if you would like the content to be closed during linking you can add `&close=1` to the end of your deep links.

### Custom Link Handler

You can provide a handler that is called when a link is opened from the content web view, letting your app route its own deep links instead of the SDK opening the system browser. The handler receives the URL and should return `YES` if your app handled it, or `NO` to let the SDK open it in the system browser as before. It is called on the main thread.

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

![](https://support.countly.com/hc/article_attachments/25475531592860)

### Reloading Content on Stall

You can have the SDK reload the content web view when its load stalls instead of closing it. A reload reuses the already-warm connection and cached assets, which recovers loads that would otherwise fail when a server or edge drops the initial burst of parallel resource connections. This is disabled by default and, once enabled, stays enabled.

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

You can disable user pinch zoom in the content web view. The page's own viewport width and initial scale are preserved, so only zooming is turned off. This is disabled by default and, once enabled, stays enabled.

**Objective-C**

```objectivec
[config.content disableZoom];
```

**Swift**

```swift
config.content().disableZoom()
```

### Disabling Rotation

You can pin displayed content to the portrait layout. The content is placed with the portrait dimensions whatever the device orientation is, and it is not placed again when the device is rotated. By default, content follows the device orientation. This is disabled by default and, once enabled, stays enabled. It applies to content only, and never to feedback widgets.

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

### Global Content Segmentation

You can add a segmentation to every event that content and feedback widgets record, for example to tell which part of your app they were shown in. This is an experimental feature.

**Objective-C**

```objectivec
[Countly.sharedInstance.content setGlobalContentSegmentation:@{@"app_section": @"store", @"plan": @"pro"}];
```

**Swift**

```swift
Countly.sharedInstance().content().setGlobalContentSegmentation(["app_section": "store", "plan": "pro"])
```

Each call replaces the previous segmentation, and `nil` or an empty dictionary removes it. Values can be strings, numbers, booleans or arrays of these, and the SDK's internal limits for keys and values apply. The segmentation is kept in memory for as long as the app runs, also when a session ends and a new one starts, and it is not restored after an app restart.

It is added to the events of content (content zone and journey content) and to the events and answers of NPS, survey and rating widgets presented or reported through `CountlyFeedbackWidget`. The legacy `presentRatingWidgetWithID:` and `recordRatingWidgetWithID:` calls do not get it. When an event already has a key of the same name, the event's own value is kept. Keys the server reads on widget events, such as `rating`, `comment`, `closed`, `shown`, `widget_id` and keys starting with `answ-`, are left out of feedback widget events.
