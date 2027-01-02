---
title: "Unity > Sessions"
id: 360037813851
url: https://support.countly.com/hc/en-us/articles/360037813851-Unity
section: "SDK Specs"
edited_at: 2026-12-28T10:31:56Z
page: ../unity.md
---

## Sessions

### Automatic Session Tracking

The Unity SDK handles the session automatically. After calling the **Init** method, the SDK starts the session automatically and extending the session after every 60 seconds. You can set this interval with `SetUpdateSessionTimerDelay` in the configuration, and your server can change it with the SDK Behavior Settings.

The SDK ends the current session whenever the user quits the app or app goes into the background. A session would be started again when the app comes to the foreground.

#### Disable Automatic Session Tracking

You might want to disable automatic session tracking. To do so, use the following code snippet before init call.

```csharp
config.DisableAutomaticSessionTracking();
```

Note that after disabling session tracking, the following things would happen, unless you begin the sessions yourself (see [Manual Sessions](../unity.md#manual-sessions)):

- Session information would not be recorded
- Device metrics would not be recorded
- On dashboard location map would not be updated and, overview and analytics session related to sessions and users would all be empty

### Manual Sessions

You can control the sessions yourself, for example to have a session only during a match. Automatic session tracking is off then:

```csharp
config.EnableManualSessionControl();
```

After initialization, use these calls:

```csharp
// begins a session
Countly.Instance.Sessions.BeginSession();

// reports the time that passed, for example once per minute
Countly.Instance.Sessions.UpdateSession();

// ends the session
Countly.Instance.Sessions.EndSession();
```

The server only knows the time that was reported. When your app closes, end the session in `OnApplicationQuit`. On phones, the system can also end an app in the background without a word, so call `UpdateSession` when the app goes there (`OnApplicationPause`).

When the device ID is changed without merging, the running session ends, and a new one begins for the next user if no new consent is needed.

#### Hybrid Mode

In the hybrid mode you begin and end the sessions, and the SDK reports the time in between by itself:

```csharp
config.EnableManualSessionControl()
  .EnableManualSessionControlHybridMode();
```

### Consent

This feature requires`Sessions` consent. Sessions and metrics will not be recorded if consent is required and not given.

If consent was given and then is removed, the current session ends.

If consent was removed and then given, and automatic sessions were enabled, a session will automatically be started.
