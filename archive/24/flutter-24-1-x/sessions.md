---
title: "Flutter (24.1.X) > Sessions"
id: 30854942150937
url: https://support.countly.com/hc/en-us/articles/30854942150937-Flutter-24-1-X
section: "SDK Archive"
edited_at: 2024-04-05T13:51:37Z
page: ../flutter-24-1-x.md
---

## Sessions

### Automatic session tracking

Automatic sessions tracks user activity with respect to the app visibility. Basically it handles making certain requests to the server to inform it about the user session. Automatic sessions are enabled by default and SDK handles the necessary calls (by sending start session, update session and end session requests) to track a session automatically. This is how it works:

- **Start/Begin session Request:** It is sent to the server when the app comes back to the foreground from the background, and it includes basic metrics.
- **Update Session Request:** It automatically sends a periodical (60 sec by default) update session request while the app is in the foreground.
- **End Session Request:** It is sent at the end of a session when the app goes to the background or terminates.

### Manual sessions

Sometimes, it might be preferable to control the session manually instead of relying on the SDK.

It can be enabled during init with:

```javascript
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.enableManualSessionHandling();
```

Afterwards it is up to the implementer to make calls to:

- Begin session (Starts a session)
- Update session duration (By default, you would call this every 60 seconds after beginning a session so that it is not closed server side. If you would want to increase that duration, you would have to increase the "Maximal Session Duration" in your server API configuration)
- End session (Ends and updates duration)

You can use the 'sessions interface' to make these calls:

```
Countly.instance.sessions.beginSession();
Countly.instance.sessions.updateSession();
Countly.instance.sessions.endSession();
```
