---
title: "React Native (Bridge) > SDK Logging"
id: 360037813231
url: https://support.countly.com/hc/en-us/articles/360037813231-React-Native-Bridge
section: "SDK Specs"
edited_at: 2026-12-02T05:24:20Z
page: ../react-native-bridge.md
---

## SDK Logging

The first thing you should do while integrating our SDK is enable logging. If logging is enabled, then our SDK will print out debug messages to your IDE's console about its internal state and encountered problems.

Call `setLoggingEnabled` on the config object to enable logging:

```javascript
// create Countly config object
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
// ...
countlyConfig.setLoggingEnabled(true); // Enable countly internal debugging logs
await Countly.initWithConfig(countlyConfig); // Initialize the countly SDK with config.
```

For more information on where to find the SDK logs you can check the documentation [here](https://support.countly.com/hc/en-us/articles/21273428876700#h_01HABSX9KXC5S8Q1NQWDZ33HXC).

### Log Listener

To receive the log messages of the SDK in your app, for example to forward them to your own logging, set a log listener during initialization. The listener gets every log message of the native SDK and of the React Native layer, with its level, also when logging is disabled.

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
countlyConfig.setLogListener((message, level) => {
  // level is "error", "warning", "info", "debug" or "verbose"
  // forward the message to your own logging
});
await Countly.initWithConfig(countlyConfig);
```

The SDK calls the listener inside its own calls. Return quickly from the listener, and do not call the SDK from it.
