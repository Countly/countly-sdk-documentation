---
title: "Swift > Content Zone"
id: 31734326636572
url: https://support.countly.com/hc/en-us/articles/31734326636572-Swift
section: "SDK Specs"
edited_at: 2026-11-30T13:08:52Z
page: ../swift.md
---

## Content Zone

The content zone shows content made with the content builder in Countly, such as announcements and journey steps. Content needs a web view, so it is available on iOS, visionOS, and macOS. On tvOS and watchOS these calls are ignored and nothing is fetched.

```swift
Countly.shared.content.enterContentZone()
```

After entering, the SDK asks the server for content at the start and then every `content.zoneTimerInterval` seconds, and shows what it gets as an overlay. Leave the zone when content should no longer appear:

```swift
Countly.shared.content.exitContentZone()
```

`refreshContentZone()` asks again as soon as everything queued has reached the server, and `previewContent(_:)` shows a single content by its 24 character ID, for checking a content before you publish it.

> [!NOTE]
> Content is not shown in temporary device ID mode or while `disableWebView` is set, and the SDK asks for nothing while a content or a feedback widget is already on screen.

### Fine Tuning Content

`zoneTimerInterval` takes 30 seconds by default and 15 seconds or more. After a content closes, the next fetch waits two intervals:

```swift
config.content.zoneTimerInterval = 60
```

### Content Callback

`globalContentCallback` tells you when a content was completed or closed, with the data the content sent:

```swift
config.content.globalContentCallback = { status, data in
    switch status {
    case .completed:
        print("Content completed", data)
    case .closed:
        print("Content closed", data)
    @unknown default:
        break
    }
}
```

### Deep Links

Content can open links. To handle a link yourself, set `contentURLHandler` and return `true` when you handled it. The links you do not handle are opened by the SDK. By default every scheme is allowed except the dangerous ones, such as `javascript` and `file`, which are never opened. To allow only some schemes, list them in `allowedLinkSchemes`:

```swift
config.content.allowedLinkSchemes = ["https", "myapp"]
config.content.contentURLHandler = { url in
    guard url.scheme == "myapp" else { return false }
    print("Open", url)
    return true
}
```

### Display Options

`webViewDisplayOption` decides whether content covers the whole screen (`.immersive`) or stays inside the safe area (`.safeArea`). `overlayCornerRadius` rounds the overlay's corners:

```swift
config.content.webViewDisplayOption = .safeArea
config.content.overlayCornerRadius = 12
```

### Reloading Content on Stall

With `enableContentReloadOnStall`, a content that has not finished loading after `contentReloadOnStallTimeout` milliseconds (1000 by default) is loaded again:

```swift
config.content.enableContentReloadOnStall = true
config.content.contentReloadOnStallTimeout = 2000
```

### Disabling Zoom and Rotation

```swift
config.content.disableZoom = true
config.content.disableRotation = true
```

`disableZoom` stops the user from zooming content, and `disableRotation` keeps a content in the orientation it was shown in.

### Global Content Segmentation

Segmentation set here is recorded with every content and feedback widget event:

```swift
Countly.shared.content.setGlobalContentSegmentation(["campaign": "spring"])
```
