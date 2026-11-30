---
title: "Android (25.4) > Other Features and Notes > Interacting with the Internal Request Queue"
id: 25399944852892
url: https://support.countly.com/hc/en-us/articles/25399944852892-Android-25-4
section: "SDK Archive"
edited_at: 2026-11-03T19:15:29Z
page: ../../android-25-4.md
---

### Interacting with the Internal Request Queue

When recording events or user activities, requests are not always sent to the server immediately. They may be batched together for efficiency or delayed due to lack of network connectivity.

Currently, there are two ways to interact with this internal request queue:

You can force the SDK to try to send the requests immediately:

```java
//Doing internally stored requests
Countly.sharedInstance().requestQueue().attemptToSendStoredRequests();
```

This approach bypasses the SDK’s internal scheduling mechanisms and initiates an immediate attempt to send all queued requests.

In certain situations, you may need to delete all stored requests from the queue. To do so, invoke the following method:

```java
//Delete all stored requests in queue
Countly.sharedInstance().requestQueue().flushQueues();
```
