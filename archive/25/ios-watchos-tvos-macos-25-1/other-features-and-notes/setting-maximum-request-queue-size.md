---
title: "iOS, watchOS, tvOS & macOS (25.1) > Other Features and Notes > Setting Maximum Request Queue Size"
id: 19627972441500
url: https://support.countly.com/hc/en-us/articles/19627972441500-iOS-watchOS-tvOS-macOS-25-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:32Z
page: ../../ios-watchos-tvos-macos-25-1.md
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
