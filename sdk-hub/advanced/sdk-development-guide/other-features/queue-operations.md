---
title: "SDK Development Guide > Other Features > Queue Operations"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../../sdk-development-guide.md
---

### Queue Operations

The SDK should provide queue management methods for advanced use cases. They work on what the SDK has stored but not sent yet: the event queue (events not yet packed into a request) and the request queue.

```text
CountlyInstance.flushQueues()
```

**Logic:** Clears both the request queue and event queue. All pending data is discarded. Started timed events are not affected.

- Data that is not queued yet is not affected either: running views, pending user profile changes and the health check counters.
- A request that is already on its way is not stopped.

```text
CountlyInstance.attemptToSendStoredRequests()
```

**Logic:** Packs the events in the event queue into a request and starts sending the request queue right away, without waiting for the next timer tick.

- During a backoff pause, sending waits as usual (see Backoff Mechanism). In offline mode, nothing is sent.

```text
CountlyInstance.replaceAllAppKeysInQueueWithCurrentAppKey()
```

**Logic:** Replaces the app key in all queued requests with the current app key. Useful when the app key changes and old requests should be associated with the new app.

- The checksum is computed when a request is sent (see Security and Privacy), so the changed requests stay valid.

```text
CountlyInstance.removeDifferentAppKeysFromQueue()
```

**Logic:** Removes all queued requests whose app key differs from the current app key. Useful for cleaning up after an app key change.

An app key changes, for example, when a new version of the app is configured with another app key, or when the app calls changeAppKey (see [Changing the App Key](../../sdk-development-guide.md#changing-the-app-key)): requests stored before the change still carry the old key. The app decides with these two methods whether that data goes to the new app or is dropped.

```text
CountlyInstance.addDirectRequest(requestParameters: Map<String, String>)
```

**Logic:** Adds a custom request directly to the queue using given key-value pairs. If consent is required and no consents are given, the call is ignored.

- The SDK adds its common parameters and "dr=1", which marks the request as a direct request.
- Keys the SDK sets itself are reserved and removed with a warning: app_key, device_id, t, timestamp, hour, dow, tz, sdk_name, sdk_version, av, old_device_id, rr, dr, checksum and checksum256. Otherwise the request would carry such a key twice.
- An empty map, or one that is empty after the reserved keys are removed, is ignored with a warning.
- The values are sent as given: the SDK's internal limits don't apply to them.
- While the tracking switch of the SDK Behavior Settings is off, the call is ignored, like any other recording.

A direct request always belongs to the current device and app. Sending data for other devices or apps is what Backend Mode is for.
