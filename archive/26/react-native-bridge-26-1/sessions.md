---
title: "React Native (Bridge) (26.1) > Sessions"
id: 32266811551260
url: https://support.countly.com/hc/en-us/articles/32266811551260-React-Native-Bridge-26-1
section: "SDK Archive"
edited_at: 2026-12-02T01:05:27Z
page: ../react-native-bridge-26-1.md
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
