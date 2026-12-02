---
title: "React Native (Bridge) (20.11) > SDK Integration"
id: 6505713479577
url: https://support.countly.com/hc/en-us/articles/6505713479577-React-Native-Bridge-20-11
section: "SDK Archive"
edited_at: 2026-12-01T10:10:36Z
page: ../react-native-bridge-20-11.md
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

After `init` and `start` have been called once, you may use the commands in the rest of this document to send additional data and metrics to your server.

**Providing the application key**

Also called "appKey" as shorthand. The application key is used to identify for which application this information is tracked. You receive this value by creating a new application in your Countly dashboard and accessing it in its application management screen.

**Note:** Ensure you are using the App Key (found under Management -> Applications) and not the API Key. Entering the API Key will not work.

**Providing the server URL**

If you are using Countly Enterprise trial servers, use `https://try.count.ly`, `https://us-try.count.ly` or `https://asia-try.count.ly` It is basically the domain from which you are accessing your trial dashboard.

If you use both Countly Lite and Countly Enterprise, use your own domain name or IP address, such as [https://example.com](https://example.com/) or [https://IP](https://ip/) (if SSL has been set up).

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
