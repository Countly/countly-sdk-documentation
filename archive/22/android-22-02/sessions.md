---
title: "Android (22.02) > Sessions"
id: 11104014467737
url: https://support.countly.com/hc/en-us/articles/11104014467737-Android-22-02
section: "SDK Archive"
edited_at: 2026-05-19T13:01:43Z
page: ../android-22-02.md
---

## Sessions

### Manual Sessions

Sometimes it might be preferable to control the session manually instead of relying on the SDK.

It can be enabled during init with:

```
config.enableManualSessionControl();
```

Afterwards it is up to the implementer to make calls to:

- Begin session
- Update session duration
- End session (also updates duration)

The appropriate call to do that are:

```
Countly.sharedInstance().sessions().beginSession();
Countly.sharedInstance().sessions().updateSession();
Countly.sharedInstance().sessions().endSession();
```

By default, you should do some session call every 60 seconds after beginning a session so that it is not closed server side. If you would want to increase that duration, you would have to increase the "Maximal Session Duration" in your server API configuration.
