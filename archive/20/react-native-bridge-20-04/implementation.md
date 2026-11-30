---
title: "React Native (Bridge) (20.04) > Implementation"
id: 900003765726
url: https://support.countly.com/hc/en-us/articles/900003765726-React-Native-Bridge-20-04
section: "SDK Archive"
edited_at: 2026-05-19T16:00:54Z
page: ../react-native-bridge-20-04.md
---

## Implementation

We will need to call two methods (init and start) in order to set up our SDK. You may also like to specify other parameters at this step (i.e. whether logging will be used). These methods should only be called once during the app's lifecycle and should be done as early as possible. Your main App component's `componentDidMount`method may be a good place.

See the serverURL value in the code snippet below. If you are using Countly Enterprise trial servers, use [https://try.count.ly](https://try.count.ly), [https://us-try.count.ly](https://us-try.count.ly/) or [https://asia-try.count.ly.](https://asia-try.count.ly./) In other words, use the domain from which you are accessing your trial dashboard.

If you use both Countly Lite and Countly Enterprise, use your own domain name or IP address, such as *https://example.com* or *https://IP* (if SSL is setup).

```javascript
import Countly from 'countly-sdk-react-native-bridge';

// initialize
// modify serverURL to your own.  
var serverURL = "https://mycompany.count.ly";
var appKey = "f0b2ac6919f718a13821575db28c0e2971e05ec5";
var deviceId = null; // or use some string that identifies current app user
Countly.init(serverURL, appKey, deviceId);

// configure other Countly parameters if needed
Countly.enableParameterTamperingProtection("salt");
Countly.enableLogging();
...

// start session tracking
Countly.start();
```

After init and start have been called once, you may use the commands in the rest of this document to send additional data and metrics to your server.
