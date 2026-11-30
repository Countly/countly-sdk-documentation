---
title: "React Native (Bridge) (23.8.X) > SDK Integration"
id: 25329719573017
url: https://support.countly.com/hc/en-us/articles/25329719573017-React-Native-Bridge-23-8-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:43Z
page: ../react-native-bridge-23-8-x.md
---

## SDK Integration

### Minimal setup

We will need to call two methods (`initWithConfig` and `start`) in order to set up our SDK. These methods should only be called once during the app's lifecycle and should be done as early as possible. Your main app component's `componentDidMount`method may be a good place.

```javascript
import Countly from 'countly-sdk-react-native-bridge';
import CountlyConfig from 'countly-sdk-react-native-bridge/CountlyConfig';

if(!await Countly.isInitialized()) {
  // create Countly config object
  const countlyConfig = new CountlyConfig("https://try.count.ly", "YOUR_APP_KEY");
  await Countly.initWithConfig(countlyConfig); // Initialize the countly SDK with config.
  Countly.start(); // start session tracking
}
```

Please check [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#h_01HABSX9KX44C9SF48WRPQNCP3) for more information on how to acquire your application key (APP_KEY) and server URL.

After `initWithConfig` has been called once, you may use the commands in the rest of this document to send additional data and metrics to your server.

> [!NOTE]
> If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#h_01HABSX9KXE6YKVETHDWPP8J3K).
