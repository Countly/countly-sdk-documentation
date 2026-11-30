---
title: "Flutter (25.1) > SDK Integration"
id: 19724803205020
url: https://support.countly.com/hc/en-us/articles/19724803205020-Flutter-25-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:31Z
page: ../flutter-25-1.md
---

## SDK Integration

### Minimal Setup

The shortest way to initialize the SDK, if you want Countly SDK to take care of device ID seamlessly, is to use the code below.

```dart
// Create the configuration with your app key and server URL
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);

// Initialize with that configuration
Countly.initWithConfig(config).then((value){
  // handle extra logic after init
});
```

Please check [here](https://support.countly.com/hc/en-us/articles/900000908046#h_01HABSX9KX44C9SF48WRPQNCP3) for more information on how to acquire your application key (APP_KEY) and server URL.

A "CountlyConfig" object is used to configure the SDK during initialization. As shown above, you would create a "CountlyConfig" object and then call its provided methods to enable the functionalities you need before initializing the SDK.

Click [here](https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ8P3ZQAA3DGJT0RJVE) for more information about the "CountlyConfig" object functionalities.

> [!NOTE]
> If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from [here](https://support.countly.com/hc/en-us/articles/900000908046#h_01HABSX9KXE6YKVETHDWPP8J3K).

### SDK Data Storage

SDK data storage locations are platform-specific:

- For **iOS**, the SDK data is stored in the Application Support Directory in a file named "Countly.dat"
- For **Android**, the SDK data is stored in SharedPreferences. A SharedPreferences object points to a file containing key-value pairs and provides simple reading and writing methods.
- For **Web**, the SDK data is stored in Local Storage. It can be modified to use memory only or cookies.
