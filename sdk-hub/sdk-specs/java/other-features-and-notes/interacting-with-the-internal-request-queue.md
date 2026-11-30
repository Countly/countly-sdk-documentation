---
title: "Java > Other Features and Notes > Interacting with the Internal Request Queue"
id: 360037813891
url: https://support.countly.com/hc/en-us/articles/360037813891-Java
section: "SDK Specs"
edited_at: 2026-11-30T13:35:26Z
page: ../../java.md
---

### Interacting with the Internal Request Queue

When recording events or user activities, requests are not always sent to the server immediately. They may be batched together for efficiency or delayed due to lack of network connectivity.

You can force the SDK to try to send the requests immediately. The SDK then packs the queued events into a request and starts sending the request queue, without waiting for the next timer tick. During a backoff pause, or while the SDK behavior settings turn networking off, sending waits as usual:

```java
Countly.instance().attemptToSendStoredRequests();
```

To delete all stored requests and recorded events that are not in a request yet, use the call below. Started timed events, running views, and pending user profile changes are kept, and a request that is being sent is not stopped:

```java
Countly.instance().flushQueues();
```

In some situations, the app key might change while the request queue still contains requests from the previous application. If that application has been deleted or the server URL has changed, these outdated requests will fail and block the queue from processing further.

If you have migrated your application or server, overwrite all queued requests with the current app key. This preserves your data by sending the existing requests to the correct application. If you want to start with a clean state, or do not want the data of the old application to be imported, remove all requests that do not match the current app key:

```java
// Overwrite the app key in all queued requests with the current app key
Countly.instance().replaceAllAppKeysInQueueWithCurrentAppKey();

// Remove all queued requests that do not match the current app key
Countly.instance().removeDifferentAppKeysFromQueue();
```

`flushQueues`, `replaceAllAppKeysInQueueWithCurrentAppKey`, and `removeDifferentAppKeysFromQueue` are ignored in backend mode.
