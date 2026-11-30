---
title: "Flutter (23.6) > Sessions"
id: 22712581413273
url: https://support.countly.com/hc/en-us/articles/22712581413273-Flutter-23-6
section: "SDK Archive"
edited_at: 2023-09-07T08:37:01Z
page: ../flutter-23-6.md
---

## Sessions

### Automatic session tracking

To start recording an automatic session tracking you would call:

```javascript
Countly.start();
```

`Countly.start();` will handle the start session, update session and end session automatically.
This is how it works:

- **Start/Begin session Request:** It is sent on `Countly.start();` call and when the app comes back to the foreground from the background, and it includes basic metrics.
- **Update Session Request:** It automatically sends a periodical (60 sec by default) update session request while the app is in the foreground.
- **End Session Request:** It is sent at the end of a session when the app goes to the background or terminates.

If you want to end automatic session tracking you would call:

```javascript
Countly.stop();
```

### Manual sessions

Sometimes, it might be preferable to control the session manually instead of relying on the SDK.

It can be enabled during init with:

```javascript
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.enableManualSessionHandling();
```

Afterwards it is up to the implementer to make calls to:

- Begin session
- Update session duration. By default, you would call this every 60 seconds after beginning a session so that it is not closed server side. If you would want to increase that duration, you would have to increase the "Maximal Session Duration" in your server API configuration.
- End session (also updates duration)

The approprate call to do that are:

```
Countly.beginSession();
Countly.updateSession();
Countly.endSession();
```
