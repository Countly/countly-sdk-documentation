---
title: "Unity 20.11.5 > Sessions"
id: 4410908291737
url: https://support.countly.com/hc/en-us/articles/4410908291737-Unity-20-11-5
section: "SDK Archive"
edited_at: 2026-05-19T16:11:48Z
page: ../unity-20-11-5.md
---

## Sessions

### Automatic session tracking

The Unity SDK handles the session automatically. After calling the **Init** method, the SDK starts the session automatically and extending the session after every 60 seconds. This value is configurable during initialization. It cannot be modified after initialization.

The SDK ends the current session whenever the user quits the app or app goes into the background. A session would be started again when the app comes to the foreground.

#### Disable automatic session tracking

You might want to disable automatic session tracking. To do so, use the following code snippet before init call.

```
config.DisableAutomaticSessionTracking();
```

Note that after disabling session tracking, the following things would happen:

- Session information would not be recorded
- Device metrics would not be recorded
- On dashboard location map would not be updated and, overview and analytics session related to sessions and users would all be empty
