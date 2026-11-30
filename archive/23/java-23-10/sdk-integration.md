---
title: "Java (23.10) > SDK Integration"
id: 28213661170073
url: https://support.countly.com/hc/en-us/articles/28213661170073-Java-23-10
section: "SDK Archive"
edited_at: 2026-11-03T19:15:41Z
page: ../java-23-10.md
---

## SDK Integration

### Minimal Setup

Before you can use any functionality, you have to initiate the SDK.

The shortest way to initiate the SDK is with this code snippet:

```java
File targetFolder = new File("d:\\__COUNTLY\\java_test\\");

Config config = new Config("http://YOUR.SERVER.COM", "YOUR_APP_KEY", targetFolder)
  .enableTestMode()
  .setLoggingLevel(Config.LoggingLevel.DEBUG)
  .enableFeatures(Config.Feature.Events, Config.Feature.Sessions, Config.Feature.CrashReporting, Config.Feature.UserProfiles)
  .setDeviceIdStrategy(Config.DeviceIdStrategy.UUID);

Countly.instance().init(config);
```

This code will initiate the SDK in test mode with logging enabled. Here you would also need to provide your application key and server URL. Please check [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#h_01HABSX9KX44C9SF48WRPQNCP3) for more information on how to acquire your application key (APP_KEY) and server URL.

> [!NOTE]
> If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#h_01HABSX9KXE6YKVETHDWPP8J3K).

### SDK Data Storage

Countly SDK stores serialized versions of the following classes: `InternalConfig`, `SessionImpl`, `EventQueue`, `RequestImpl`, `CrashImpl`, `UserImpl` `TimedEvents`. All those are stored in device memory, in binary form, in separate files with filenames prefixed with `[CLY]_`.

### SDK Notes

#### Test Mode

To ensure correct SDK behavior, please use `Config.enableTestMode()` when your app is in development and testing. In test mode, Countly SDK raises `RuntimeException`s whenever is in an inconsistent state. Once you remove `Config.enableTestMode()` call from your initialization sequence, SDK stops raising any `Exception`s and switches to logging errors instead (if logging wasn't specifically turned off). Without having test mode on during development you may encounter some important issues with data consistency in production.
