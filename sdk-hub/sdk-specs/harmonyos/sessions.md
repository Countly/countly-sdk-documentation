---
title: "HarmonyOS > Sessions"
id: 27089854037276
url: https://support.countly.com/hc/en-us/articles/27089854037276-HarmonyOS
section: "SDK Specs"
edited_at: 2026-05-20T08:48:07Z
page: ../harmonyos.md
---

## Sessions

By default, sessions are managed automatically. If your app needs fine- grained control (for example to express logical "logged-in" sessions rather than "app in foreground" sessions), enable manual session control.

### Automatic Sessions

No wiring required. The SDK subscribes to `applicationStateChange` during init and takes care of `begin_session`, periodic `session_duration` updates (every 60s by default), and `end_session`. To drive sessions manually instead, use `config.sessions.enableManualControl()` below.

### Manual Sessions

```typescript
const config = new CountlyConfig(this.context, URL, APP_KEY);
config.sessions.enableManualControl();
await Countly.initShared(config);

// later
await Countly.sharedInstance().sessions.beginSession();
await Countly.sharedInstance().sessions.updateSession();
await Countly.sharedInstance().sessions.endSession();
```

### Hybrid Manual Sessions

In hybrid mode the developer manually calls `beginSession`/`endSession`, but the SDK still sends the periodic `session_duration` heartbeat on its own. Manual `updateSession` calls are ignored.

```typescript
const config = new CountlyConfig(this.context, URL, APP_KEY);
config.sessions.enableManualHybridMode();
```
