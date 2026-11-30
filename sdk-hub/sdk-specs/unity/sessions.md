---
title: "Unity > Sessions"
id: 360037813851
url: https://support.countly.com/hc/en-us/articles/360037813851-Unity
section: "SDK Specs"
edited_at: 2026-11-30T13:15:38Z
page: ../unity.md
---

## Sessions

### Automatic Session Tracking

The Unity SDK handles the session automatically. After calling the **Init** method, the SDK starts the session automatically and extending the session after every 60 seconds. This value is configured during initialization. It cannot be modified after initialization.

The SDK ends the current session whenever the user quits the app or app goes into the background. A session would be started again when the app comes to the foreground.

#### Disable Automatic Session Tracking

You might want to disable automatic session tracking. To do so, use the following code snippet before init call.

```csharp
config.DisableAutomaticSessionTracking();
```

Note that after disabling session tracking, the following things would happen:

- Session information would not be recorded
- Device metrics would not be recorded
- On dashboard location map would not be updated and, overview and analytics session related to sessions and users would all be empty

### Consent

This feature requires`Sessions` consent. Sessions and metrics will not be recorded if consent is required and not given.

If consent was given and then is removed, the current session will not get explicitly ended.

If consent was removed and then given, and automatic sessions were enabled, a session will automatically be started.
