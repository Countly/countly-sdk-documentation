---
title: "Flutter > SDK Integration"
id: 360037944212
url: https://support.countly.com/hc/en-us/articles/360037944212-Flutter
section: "SDK Specs"
edited_at: 2026-12-02T01:37:51Z
page: ../flutter.md
---

## SDK Integration

### Minimal Setup

The shortest way to initialize the SDK, if you want Countly SDK to take care of device ID seamlessly, is to use the code below.

```java
// Create the configuration with your app key and server URL
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);

// Initialize with that configuration
Countly.initWithConfig(config).then((value){
  // handle extra logic after init
});
```

Please check [here](https://support.countly.com/hc/en-us/articles/900000908046#h_01HABSX9KX44C9SF48WRPQNCP3) for more information on how to acquire your application key (APP_KEY) and server URL.

A "CountlyConfig" object is used to configure the SDK during initialization. As shown above, you would create a "CountlyConfig" object and then call its provided methods to enable the functionalities you need before initializing the SDK.

Click [here](../flutter.md#sdk-config-parameters-explained) for more information about the "CountlyConfig" object functionalities.

> [!NOTE]
> If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from [here](https://support.countly.com/hc/en-us/articles/21273428876700).

### SDK Data Storage

SDK data storage locations are platform-specific:

- For **iOS**, the SDK data is stored in the Application Support Directory in a file named "Countly.dat"
- For **Android**, the SDK data is stored in SharedPreferences. A SharedPreferences object points to a file containing key-value pairs and provides simple reading and writing methods.
- For **Web**, the SDK data is stored in the Local Storage of the browser. The events and requests that the page has not sent yet are kept in the Session Storage of the tab while the page can send them.

### Web Builds

On the web, the SDK loads the Countly Web SDK script when you call `initWithConfig`. By default, it loads the Web SDK version that this SDK release uses from the jsDelivr CDN (`https://cdn.jsdelivr.net/npm/countly-sdk-web@26.8.0/lib/countly.min.js`). If the script does not load within 10 seconds, init fails and the Countly calls do nothing on that page. A later `initWithConfig` call can try again.

To serve the script yourself, for example because content blockers block the CDN address, give its full address during initialization. Serve the `countly.min.js` file of the same Web SDK version:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setWebSDKUrl("https://yourdomain.com/countly.min.js");
```

The SDK supports WebAssembly builds (`flutter build web --wasm`). It reports the app version from the `version.json` file of your web build.
