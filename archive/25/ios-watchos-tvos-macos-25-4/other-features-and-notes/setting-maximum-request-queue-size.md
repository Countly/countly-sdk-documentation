---
title: "iOS, watchOS, tvOS & macOS (25.4) > Other Features and Notes > Setting Maximum Request Queue Size"
id: 25602113670044
url: https://support.countly.com/hc/en-us/articles/25602113670044-iOS-watchOS-tvOS-macOS-25-4
section: "SDK Archive"
edited_at: 2026-11-03T19:15:27Z
page: ../../ios-watchos-tvos-macos-25-4.md
---

### Setting Maximum Request Queue Size

You can specify the `storedRequestsLimit` on the `CountlyConfig` object before starting Countly. It is used to limit the number of requests in the request queue when there is a Countly Server connection problem. If your Countly Server is down, queued requests can reach excessive numbers, causing delivery problems to the server and requests stored on the device. To prevent this from happening, the Countly iOS SDK will only store requests up to the `storedRequestsLimit`. If the number of stored requests reaches the `storedRequestsLimit`, the Countly iOS SDK will start to drop the oldest requests, storing the newest ones in their place. If the `storedRequestsLimit` is not explicitly set, the default setting will be at **1,000**.

**Objective-C**

```objectivec
config.storedRequestsLimit = 5000;
```

**Swift**

```swift
config.storedRequestsLimit = 5000
```
