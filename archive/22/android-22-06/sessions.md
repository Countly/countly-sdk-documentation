---
title: "Android (22.06) > Sessions"
id: 15806696414745
url: https://support.countly.com/hc/en-us/articles/15806696414745-Android-22-06
section: "SDK Archive"
edited_at: 2026-07-01T20:27:54Z
page: ../android-22-06.md
---

## Sessions

### Automatic Sessions

Countly Android SDK comes with built in automatic session tracking functionality. Only thing necessary for this functionality to work is to add the proper calls to your activities after initializing the SDK. For more information you can check [here](https://support.count.ly/hc/en-us/articles/360037754031-Android#adding-callbacks).

### Manual Sessions

Sometimes it might be preferable to control the session manually instead of relying on the SDK.

It can be enabled during init with:

```java
config.enableManualSessionControl();
```

Afterwards it is up to the implementer to make calls to:

- Begin session
- Update session duration
- End session (also updates duration)

The appropriate call to do that are:

```java
Countly.sharedInstance().sessions().beginSession();
Countly.sharedInstance().sessions().updateSession();
Countly.sharedInstance().sessions().endSession();
```

By default, you should do some session call every 60 seconds after beginning a session so that it is not closed server side. If you would want to increase that duration, you would have to increase the "Maximal Session Duration" in your server API configuration.
