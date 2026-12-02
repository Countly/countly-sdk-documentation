---
title: "Flutter > Other Features and Notes > Extended Device ID Management"
id: 360037944212
url: https://support.countly.com/hc/en-us/articles/360037944212-Flutter
section: "SDK Specs"
edited_at: 2026-12-02T01:37:51Z
page: ../../flutter.md
---

### Extended Device ID Management

> [!WARNING]
> **Performance risk.** Changing device id with server merging results in huge load on server as it is rewriting all the user history. This should be done only once per user.

You may configure/change the device ID anytime using:

```java
Countly.changeDeviceId(DEVICE_ID, ON_SERVER);
```

You may either allow the device to be counted as a new device or merge existing data on the server. If the`onServer` bool is set to `true`, the old device ID on the server will be replaced with the new one, and data associated with the old device ID will be merged automatically. Otherwise, if `onServer` bool is set to `false`, the device will be counted as a new device on the server.

#### Temporary Device ID

You may use a temporary device ID mode for keeping all requests on hold until the real device ID is set later.

You can enable temporary device ID when initializing the SDK:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setDeviceId(Countly.deviceIDType["TemporaryDeviceID"]);

// Initialize with that configuration
Countly.initWithConfig(config);
```

To enable a temporary device ID after init, you would call:

```java
Countly.changeDeviceId(Countly.deviceIDType["TemporaryDeviceID"], ON_SERVER);
```

**Note:** When passing `TemporaryDeviceID` for `deviceID` parameter, argument for `onServer`parameter does not matter.

As long as the device ID value is `TemporaryDeviceID`, the SDK will be in temporary device ID mode and all requests will be on hold, but they will be persistently stored.

When in temporary device ID mode, method calls for presenting feedback widgets and updating remote config will be ignored.

Later, when the real device ID is set using `Countly.changeDeviceId(DEVICE_ID, ON_SERVER);` method, all requests which have been kept on hold until that point will start with the real device ID
