---
title: "Android > Other Features and Notes > Changing the Server URL and App Key"
id: 360037754031
url: https://support.countly.com/hc/en-us/articles/360037754031-Android
section: "SDK Specs"
edited_at: 2026-11-30T13:15:31Z
page: ../../android.md
---

### Changing the Server URL and App Key

After initialization, you can move the SDK to another server, or make it report to another app:

```java
Countly.sharedInstance().requestQueue().changeServerUrl("https://your.new.server.ly");
Countly.sharedInstance().requestQueue().changeAppKey("NEW_APP_KEY");
```

After a server URL change, every request goes to the new server, the queued ones included. A request that is already on its way finishes at the old server. The app key, the salt, and the custom headers stay the same, so the new server must know the app key. An invalid URL is ignored, and so is an "http" URL while certificate or public key pinning is configured.

Before an app key change, the SDK closes what belongs to the old app: it stops the running views, and it queues the recorded events, the pending user profile changes, and the end of the running session under the old app key. Then it begins a new session for the new app if one was running, and starts the views again. If you use `disableViewRestartForManualRecording()` without automatic view tracking, the views stay stopped.

Requests that are still in the queue keep the old app key, including the ones that the change queued to close the old app. `overwriteAppKeys()` moves all of them to the new app, and `eraseWrongAppKeyRequests()` drops all of them, as shown above. Call either one only when the old app does not need that data.

After either change, the SDK sends the push token and, while consent is required, the consent state again. It also fetches the SDK behavior settings from the new destination and, with automatic remote config triggers, downloads remote config again. An app key change clears the stored remote config values first, or marks them as cached when you use `enableRemoteConfigValueCaching()`. Both changes are kept in memory only: the next initialization uses the server URL and app key in the config.
