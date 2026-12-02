---
title: "Windows > Other Features and Notes > Changing the Server URL and App Key"
id: 360037754691
url: https://support.countly.com/hc/en-us/articles/360037754691-Windows
section: "SDK Specs"
edited_at: 2026-12-01T10:09:44Z
page: ../../windows.md
---

### Changing the Server URL and App Key

From version 26.12.0, you can move the SDK to another server, or make it report to another app, after initialization:

```csharp
await Countly.Instance.ChangeServerUrl("https://your.new.server.ly");
await Countly.Instance.ChangeAppKey("NEW_APP_KEY");
```

After a server URL change, the queued and later requests, direct requests, and the feedback widget URLs go to the new server. The app key, the salt, and the custom request headers stay the same, so the new server must know the app key. The URL must be an absolute "http" or "https" URL; an invalid URL is ignored.

Before an app key change, the SDK closes what belongs to the old app: it ends the running view, queues the recorded events, crash reports, and pending user details, and ends the running session, all with the old app key. Then it removes the remote config values of the old app, and begins a session for the new app if one was running. An empty key or the key in use is ignored, and so is any call in backend mode.

Requests that are still in the queue keep the old app key. `ReplaceAllAppKeysInQueueWithCurrentAppKey()` moves all of them to the new app, and `RemoveDifferentAppKeysFromQueue()` drops all of them, as shown above. Call either one only when the old app does not need that data.

After either change, the SDK sends the consent state again while consent is required, fetches the SDK behavior settings, and, with automatic remote config triggers, downloads remote config values. Both changes are kept in memory only: the next initialization uses the server URL and app key in the config.
