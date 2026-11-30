---
title: "Android (26.1) > Other Features and Notes > Interacting with the Internal Request Queue"
id: 31949019678108
url: https://support.countly.com/hc/en-us/articles/31949019678108-Android-26-1
section: "SDK Archive"
edited_at: 2026-11-19T10:08:37Z
page: ../../android-26-1.md
---

### Interacting with the Internal Request Queue

When recording events or user activities, requests are not always sent to the server immediately. They may be batched together for efficiency or delayed due to lack of network connectivity.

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

In some situations, the app key might change while the request queue still contains requests from the previous application. If that application has been deleted or the server URL has changed, these outdated requests will fail and block the queue from processing further.

You have two options to resolve this depending on your use case:

If you have migrated your application or server, overwrite all queued requests with the new app key. This preserves your data by redirecting existing requests to the correct application.

If you have changed your data model, want to start with a clean state, or do not want data from the old application to be imported, remove all requests that do not match the current app key.

```java
// Overwrite the app key in all queued requests with the current app key
Countly.sharedInstance().requestQueue().overwriteAppKeys();

// Remove all queued requests that do not match the current app key
Countly.sharedInstance().requestQueue().eraseWrongAppKeyRequests();
```
