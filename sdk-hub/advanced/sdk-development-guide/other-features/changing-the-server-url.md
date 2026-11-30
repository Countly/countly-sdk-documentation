---
title: "SDK Development Guide > Other Features > Changing the Server URL"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../../sdk-development-guide.md
---

### Changing the Server URL

This feature adds the ability to change the server URL after the SDK is initialised, for example when an app moves to another server.

The call should be named something similar to "changeServerUrl".

```text
CountlyInstance.changeServerUrl(serverUrl: String)
```

**Valid values**

- The same as the server URL in the config: a non-empty, valid absolute URL with an "http" or "https" scheme (see Initialization). Trailing "/" characters are removed.
- With certificate pinning configured, the URL must use "https".

**Logic**

- An invalid URL is ignored with an error log, and the current URL stays.
- A valid URL overwrites the current URL in memory. It is not stored: the next init uses the URL from the config again.

After the URL is changed, all previously saved events and requests should be sent to the new URL. The request queue keeps no URL of its own: each queued request goes to the server URL that is in use when it is sent. A request that is already on its way when the URL changes finishes at the old URL; if it fails, its retry goes to the new URL.

Everything else that talks to the server also uses the new URL from then on: immediate requests (remote config, feedback widget lists, content, the SDK Behavior Settings fetch and the health check) and the web views the SDK opens after the change (feedback widgets and content).

The other settings stay as they are: the app key, the salt and custom request headers. The new server must know the app key.

Right after a valid change, the SDK catches the new server up, because a different server knows nothing that was sent before:

- it sends the push token again, if it would send the token at all (see Push Notifications);
- it sends the current consent state, while consent is required (see User Consent);
- it fetches the SDK Behavior Settings from the new server; until the answer arrives, the stored settings stay in use;
- if the app downloads remote config automatically, it downloads remote config from the new server.

If the new URL points to the same server, for example under a new domain, this only repeats values the server already has. In offline mode, the fetches are skipped as usual, and the queued requests wait until offline mode ends.
