---
title: "React Native (Bridge) (23.10) > SDK Logging"
id: 26451081655065
url: https://support.countly.com/hc/en-us/articles/26451081655065-React-Native-Bridge-23-10
section: "SDK Archive"
edited_at: 2026-11-03T19:15:42Z
page: ../react-native-bridge-23-10.md
---

## SDK Logging

The first thing you should do while integrating our SDK is enable logging. If logging is enabled, then our SDK will print out debug messages about its internal state and encountered problems.

Call `setLoggingEnabled` on the config object to enable logging:

```javascript
  // create Countly config object
  const countlyConfig = new CountlyConfig("https://try.count.ly", "YOUR_APP_KEY");
  // ...
  countlyConfig.setLoggingEnabled(true); // Enable countly internal debugging logs
  await Countly.initWithConfig(countlyConfig); // Initialize the countly SDK with config.
```

For more information on where to find the SDK logs you can check the documentation [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#h_01HABSX9KXC5S8Q1NQWDZ33HXC).
