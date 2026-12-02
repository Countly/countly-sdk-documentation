---
title: "iOS, watchOS, tvOS & macOS > Other Features and Notes > Interacting with the Internal Request Queue"
id: 360037753511
url: https://support.countly.com/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS
section: "SDK Specs"
edited_at: 2026-12-02T01:37:49Z
page: ../../ios-watchos-tvos-macos.md
---

### Interacting with the Internal Request Queue

When recording events or user activities, requests are not always sent to the server immediately. They may be batched together for efficiency or delayed due to lack of network connectivity.

Currently, there are two ways to interact with this internal request queue:

You can force the SDK to try to send the requests immediately:

**Objective-C**

```objectivec
[Countly.sharedInstance attemptToSendStoredRequests];
```

**Swift**

```swift
Countly.sharedInstance().attemptToSendStoredRequests()
```

This approach bypasses the SDK’s internal scheduling mechanisms and initiates an immediate attempt to send all queued requests.

In certain situations, you may need to delete all stored requests from the queue. To do so, invoke the following method:

**Objective-C**

```objectivec
[Countly.sharedInstance flushQueues];
```

**Swift**

```swift
Countly.sharedInstance().flushQueues()
```
