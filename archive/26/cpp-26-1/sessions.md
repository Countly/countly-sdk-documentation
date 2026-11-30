---
title: "C++ (26.1) > Sessions"
id: 29703740642716
url: https://support.countly.com/hc/en-us/articles/29703740642716-C-26-1
section: "SDK Archive"
edited_at: 2026-08-19T13:41:45Z
page: ../cpp-26-1.md
---

## Sessions

### Automatic Sessions

By default, the SDK handles the sessions automatically. After calling the `start(...)` method, the SDK starts the session tracking automatically and extends sessions after every 60 seconds. This value is configurable during and after initialization.
Example:

```cpp
cly::Countly::getInstance().setAutomaticSessionUpdateInterval(10);
```

The SDK ends the current session whenever the user exits from the app.

### Manual Sessions

If you need a custom session logic then you can use manual session methods. First you need to enable manual session control:

```cpp
cly::Countly::getInstance().enableManualSessionControl();
```

It needs to be called before SDK is initialized.

Afterwards it is up to implementer to set up session logic:

- Begin session (Starts a session)
- Update session duration (By default, you would call this every 60 seconds after beginning a session so that it is not closed server side. If you would want to increase that duration, you would have to increase the "Maximal Session Duration" in your server API configuration)
- End session (Ends and updates duration)

You can use below functions to set up your session logic

```cpp
cly::Countly::getInstance().beginSession();
cly::Countly::getInstance().updateSession();
cly::Countly::getInstance().endSession();
```
