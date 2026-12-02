---
title: "Flutter > Other Features and Notes > Changing the Server URL and App Key"
id: 360037944212
url: https://support.countly.com/hc/en-us/articles/360037944212-Flutter
section: "SDK Specs"
edited_at: 2026-12-02T01:37:51Z
page: ../../flutter.md
---

### Changing the Server URL and App Key

After initialization, in Android and iOS, you can make the SDK send its requests to another server, or report to another app:

```java
Countly.instance.changeServerUrl("https://your.new.server.ly");
Countly.instance.changeAppKey("NEW_APP_KEY");
```

After a server URL change, the requests already in the queue also go to the new server, and the app key stays the same, so the new server must know the app key. An empty URL is ignored, and in Android also a URL that is not an absolute http or https URL.

Before an app key change, the SDK queues the recorded events with the old app key. The running session ends for the old app and begins again for the new one (in iOS, only with automatic session tracking). The requests already in the queue keep the app key they were created with: `replaceAllAppKeysInQueueWithCurrentAppKey` moves them to the new app, and `removeDifferentAppKeysFromQueue` drops them, as shown above. An empty app key is ignored.

Both changes are kept in memory only: the next initialization uses the server URL and app key in the config.
