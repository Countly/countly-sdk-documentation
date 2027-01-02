---
title: "Java > SDK Integration"
id: 360037813891
url: https://support.countly.com/hc/en-us/articles/360037813891-Java
section: "SDK Specs"
edited_at: 2026-12-28T09:26:53Z
page: ../java.md
---

## SDK Integration

### Minimal Setup

Before you can use any functionality, you have to initialize the SDK.

The shortest way to initialize the SDK is with this code snippet:

```java
File targetFolder = new File("d:\\__COUNTLY\\java_test\\");
targetFolder.mkdirs();

Config config = new Config("http://YOUR.SERVER.COM", "YOUR_APP_KEY", targetFolder)
  .setLoggingLevel(Config.LoggingLevel.DEBUG)
  .enableFeatures(Config.Feature.Events, Config.Feature.Sessions, Config.Feature.CrashReporting, Config.Feature.UserProfiles)
  .setDeviceIdStrategy(Config.DeviceIdStrategy.UUID);

Countly.instance().init(config);
```

This code initializes the SDK with logging enabled. The SDK does not create the storage folder, so the folder must exist before you call `init`. Here you would also need to provide your application key and server URL. Please check [here](https://support.countly.com/hc/en-us/articles/900000908046-Getting-started-with-SDKs#h_01HABSX9KX44C9SF48WRPQNCP3) for more information on how to acquire your application key (APP_KEY) and server URL.

> [!NOTE]
> If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from [here](https://support.countly.com/hc/en-us/articles/21273428876700).

### SDK Data Storage

The SDK stores its data as files in the folder that you provide in the `Config` object. The name of each file starts with `[CLY]_`:

- `[CLY]_countly_store.json`: the device ID, the remote config values, and the state of the SDK
- `[CLY]_event_queue`: recorded events that are not in a request yet
- `[CLY]_request_<ID>`: requests that wait to be sent to the server
- `[CLY]_session_<ID>`: sessions that have not ended yet
- `[CLY]_crash_<ID>`: crashes that are not in a request yet
- `[CLY]_timedEvent_0`: timed events of a session that have not ended when the SDK stops
