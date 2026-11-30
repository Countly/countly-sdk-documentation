---
title: "Android (24.7) > Sessions"
id: 18156925767068
url: https://support.countly.com/hc/en-us/articles/18156925767068-Android-24-7
section: "SDK Archive"
edited_at: 2026-11-03T19:15:35Z
page: ../android-24-7.md
---

## Sessions

### Automatic Sessions

Countly Android SDK comes with built in automatic session tracking functionality. Only thing necessary for this functionality to work is to add the proper calls to your activities after initializing the SDK. For more information you can check [here](https://support.count.ly/hc/en-us/articles/360037754031-Android#h_01HAVQDM5SXG0Q4MRTDYXJRA8H).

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

#### Hybrid Mode

You can modify the manual session control by giving the control of `updateSession` calls to the SDK. This way you would only need to call `beginSession` and `endSession` methods and SDK would handle the rest.

```
// after enabling manual sessions
config.enableManualSessionControlHybridMode();
```
