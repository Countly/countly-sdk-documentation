---
title: "React Native (Bridge) (23.02.X) > SDK Integration"
id: 23707508848025
url: https://support.countly.com/hc/en-us/articles/23707508848025-React-Native-Bridge-23-02-X
section: "SDK Archive"
edited_at: 2023-10-05T16:46:11Z
page: ../react-native-bridge-23-02-x.md
---

## SDK Integration

### Minimal setup

We will need to call two methods (`initWithConfig` and `start`) in order to set up our SDK. These methods should only be called once during the app's lifecycle and should be done as early as possible. Your main app component's `componentDidMount`method may be a good place.

```javascript
import Countly from 'countly-sdk-react-native-bridge';
import Countly from 'countly-sdk-react-native-bridge/CountlyConfig';

if(!await Countly.isInitialized()) {
  // create Countly config object
  const countlyConfig = new CountlyConfig("https://try.count.ly", "YOUR_APP_KEY");
  await Countly.initWithConfig(countlyConfig); // Initialize the countly SDK with config.
  Countly.start(); // start session tracking
}
```

Please check [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#acquiring-your-application-key-and-server-url) for more information on how to acquire your application key (APP_KEY) and server URL.

After `initWithConfig` and `start` have been called once, you may use the commands in the rest of this document to send additional data and metrics to your server.

> [!NOTE]
> If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#how-to-validate-your-countly-integration).

### Enable logging

The first thing you should do while integrating our SDK is enable logging. If logging is enabled, then our SDK will print out debug messages about its internal state and encountered problems.

Call `setLoggingEnabled` on the config object to enable logging:

```
  // create Countly config object
  const countlyConfig = new CountlyConfig("https://try.count.ly", "YOUR_APP_KEY");
  // ... 
  countlyConfig.setLoggingEnabled(true); // Enable countly internal debugging logs
  await Countly.initWithConfig(countlyConfig); // Initialize the countly SDK with config.
```

For more information on where to find the SDK logs you can check the documentation [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#finding-sdk-logs).

### Device ID

You may provide your own custom device ID when initializing the SDK using the method below.

```
  // create Countly config object
  const countlyConfig = new CountlyConfig("https://try.count.ly", "YOUR_APP_KEY");
  // ...
  countlyConfig.setDeviceId(DEVICE_ID); // Set device ID
  await Countly.initWithConfig(countlyConfig); // Initialize the countly SDK with config.
```

### SDK data storage

For iOS: SDK data is stored in Application Support Directory in a file named "Countly.dat" For Android: SDK data is stored in SharedPreferences. A SharedPreferences object points to a file containing key-value pairs and provides simple methods to read and write them.
