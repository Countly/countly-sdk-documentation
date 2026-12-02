---
title: "Windows > Other Features and Notes > Interacting with the Internal Request Queue"
id: 360037754691
url: https://support.countly.com/hc/en-us/articles/360037754691-Windows
section: "SDK Specs"
edited_at: 2026-12-01T10:09:44Z
page: ../../windows.md
---

### Interacting with the Internal Request Queue

When recording events or user activities, requests are not always sent to the server immediately. They may be batched together for efficiency or delayed due to lack of network connectivity.

From version 26.12.0, you can force the SDK to start sending the stored requests, events, and crash reports right away, without waiting for the next session update. Nothing is sent while the SDK behavior settings turn networking off:

```csharp
await Countly.Instance.AttemptToSendStoredRequests();
```

To delete the requests, events, and crash reports that are not sent yet, use the call below. Timed events, the running view, and the pending user details stay, and a request that is being sent is not stopped:

```csharp
Countly.Instance.FlushQueues();
```

In some situations, the app key might change while the request queue still contains requests from the previous application. If that application has been deleted or the server URL has changed, these outdated requests will fail and block the queue from processing further.

If you have migrated your application or server, overwrite all queued requests with the current app key. This preserves your data by sending the existing requests to the correct application. If you want to start with a clean state, or do not want the data of the old application to be imported, remove all requests that do not match the current app key:

```csharp
//set the current app key in every queued request
Countly.Instance.ReplaceAllAppKeysInQueueWithCurrentAppKey();

//remove the queued requests whose app key is not the current one
Countly.Instance.RemoveDifferentAppKeysFromQueue();
```

`FlushQueues`, `ReplaceAllAppKeysInQueueWithCurrentAppKey`, and `RemoveDifferentAppKeysFromQueue` are ignored in backend mode.
