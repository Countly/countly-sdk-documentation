---
title: "SDK Development Guide > Other Features > Changing the App Key"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../../sdk-development-guide.md
---

### Changing the App Key

Some apps need to report to another Countly app while they run, for example a white-label app that learns at login which customer it belongs to. The SDK can offer a call for this, named something similar to "changeAppKey".

```text
CountlyInstance.changeAppKey(appKey: String)
```

**Valid values**

- The same as the app key in the config: non-empty, and not a placeholder such as "YOUR_APP_KEY" (see Initialization).

**Logic**

- An invalid app key is ignored with an error log, and the current key stays.
- A key that is the same as the current one is ignored.
- Before switching, the SDK closes what belongs to the old app: it stops the running views, moves pending events into a request, saves pending user profile changes and ends the running session. These requests carry the old app key.
- Then it switches: new requests, immediate requests and the web views the SDK opens after the change use the new key. The key is kept in memory only: the next init uses the key from the config again.
- After switching, it begins a session for the new app if one was running, and automatic view tracking starts a view for the current screen.
- The device ID, consent, the server URL, the salt, custom request headers and running timed events stay as they are.

Requests that are already in the queue keep the app key they were created with, so they still go to the old app (see Storage in SDK Storage and Requests). The app decides with the [queue operations](../../sdk-development-guide.md#queue-operations) whether they go to the new app instead (replaceAllAppKeysInQueueWithCurrentAppKey) or are dropped (removeDifferentAppKeysFromQueue).

Right after a valid change, the SDK catches the new app up, as it does after a server URL change, because the new app knows nothing that was sent before:

- it sends the push token again, if it would send the token at all (see Push Notifications);
- it sends the current consent state, while consent is required (see User Consent);
- it fetches the new app's SDK Behavior Settings; until the answer arrives, the stored settings stay in use;
- it deletes the stored remote config values, which belong to the old app, or marks them as cached with value caching, and downloads the new app's values if the app downloads remote config automatically.

In offline mode, the fetches are skipped as usual, and the queued requests wait until offline mode ends.
