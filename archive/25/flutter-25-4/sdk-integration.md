---
title: "Flutter (25.4) > SDK Integration"
id: 26699167015708
url: https://support.countly.com/hc/en-us/articles/26699167015708-Flutter-25-4
section: "SDK Archive"
edited_at: 2026-11-03T19:15:26Z
page: ../flutter-25-4.md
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

Click [here](../flutter-25-4.md#sdk-config-parameters-explained) for more information about the "CountlyConfig" object functionalities.

> [!NOTE]
> If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from [here](https://support.countly.com/hc/en-us/articles/900000908046#h_01HABSX9KXE6YKVETHDWPP8J3K).

### SDK Data Storage

SDK data storage locations are platform-specific:

- For **iOS**, the SDK data is stored in the Application Support Directory in a file named "Countly.dat"
- For **Android**, the SDK data is stored in SharedPreferences. A SharedPreferences object points to a file containing key-value pairs and provides simple reading and writing methods.
- For **Web**, the SDK data is stored in Local Storage. It can be modified to use memory only or cookies.
