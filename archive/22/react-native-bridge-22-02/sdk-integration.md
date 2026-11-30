---
title: "React Native (Bridge) (22.02) > SDK Integration"
id: 11734029520665
url: https://support.countly.com/hc/en-us/articles/11734029520665-React-Native-Bridge-22-02
section: "SDK Archive"
edited_at: 2026-05-19T15:58:54Z
page: ../react-native-bridge-22-02.md
---

## SDK Integration

### Minimal setup

We will need to call two methods (`init` and `start`) in order to set up our SDK. These methods should only be called once during the app's lifecycle and should be done as early as possible. Your main app component's `componentDidMount`method may be a good place.

```javascript
import Countly from 'countly-sdk-react-native-bridge';

if(!await Countly.isInitialized()) {
  await Countly.init("https://try.count.ly", "YOUR_APP_KEY"); // Initialize the countly SDK.
  Countly.start(); // start session tracking
}
```

For more information on how to acquire your application key (appKey) and server URL, check [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#acquiring-your-application-key-and-server-url)

After `init` and `start` have been called once, you may use the commands in the rest of this document to send additional data and metrics to your server.

> [!NOTE]
> If you are in doubt about the correctness of your Countly SDK integration you can learn about methods to verify it from [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#how-to-validate-your-countly-integration).

### Enable logging

The first thing you should do while integrating our SDK is enable logging. If logging is enabled, then our SDK will print out debug messages about its internal state and encountered problems.

Call `setLoggingEnabled` on the config class to enable logging:

```
Countly.setLoggingEnabled(true); // Enable countly internal debugging logs
```

### Device ID

You may provide your own custom device ID when initializing the SDK using the method below.

```
Countly.init(SERVER_URL, APP_KEY, DEVICE_ID)
```

### SDK data storage

For iOS: SDK data is stored in Application Support Directory in file named "Countly.dat" For Android: SDK data is stored in SharedPreferences. A SharedPreferences object points to a file containing key-value pairs and provides simple methods to read and write them.
