---
title: "React Native (Bridge) > Sessions"
id: 360037813231
url: https://support.countly.com/hc/en-us/articles/360037813231-React-Native-Bridge
section: "SDK Specs"
edited_at: 2026-11-30T13:15:36Z
page: ../react-native-bridge.md
---

## Sessions

### Automatic Session Tracking

This is enabled by default and tracks the user's session with respect to the app visibility.

The SDK will automatically handle all required requests (begin session, update session and end session).

### Manual Session Tracking

If you need to control session lifetime yourself, enable manual session handling during initialization:

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
countlyConfig.enableManualSessionControl();
await Countly.initWithConfig(countlyConfig);
```

After initialization, use the dedicated session interface:

```javascript
Countly.sessions.beginSession();
Countly.sessions.updateSession();
Countly.sessions.endSession();
```

While a manual session is active, you can call `Countly.sessions.updateSession()` regularly to update the session time on the server.

#### Hybrid Mode

If you want to start and end sessions manually but let the SDK handle periodic update calls, enable hybrid mode during initialization:

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
countlyConfig.enableManualSessionControlHybridMode();
await Countly.initWithConfig(countlyConfig);
```

After initialization, you only need to call `Countly.sessions.beginSession()` and `Countly.sessions.endSession()`. The SDK handles the update calls in between.
