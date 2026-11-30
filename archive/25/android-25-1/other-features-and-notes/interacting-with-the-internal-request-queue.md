---
title: "Android (25.1) > Other Features and Notes > Interacting with the Internal Request Queue"
id: 19627885653276
url: https://support.countly.com/hc/en-us/articles/19627885653276-Android-25-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:33Z
page: ../../android-25-1.md
---

### Interacting with the Internal Request Queue

When recording events or activities, the requests don't always get sent immediately. Events get grouped together and sometimes there is no connection to the server and the requests can't be sent.

There are two ways how to interact with this request queue at the moment.

You can force the SDK to try to send the requests immediately:

```
//Doing internally stored requests
Countly.sharedInstance().requestQueue().attemptToSendStoredRequests();
```

This way the SDK will not wait for its internal triggers and it will try to empty the queue on demand.

There are some circumstances where you would want to delete all stored requests. Then you would call:

```
//Delete all stored requests in queue
Countly.sharedInstance().requestQueue().flushQueues();
```
