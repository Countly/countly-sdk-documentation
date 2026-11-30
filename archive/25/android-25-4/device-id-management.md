---
title: "Android (25.4) > Device ID Management"
id: 25399944852892
url: https://support.countly.com/hc/en-us/articles/25399944852892-Android-25-4
section: "SDK Archive"
edited_at: 2026-11-03T19:15:29Z
page: ../android-25-4.md
---

## Device ID Management

All tracked information is tied to a "device ID". A device ID is a unique identifier for your users. When the SDK is initialized the first time and no custom device ID is provided, a random one will be generated. For most use cases that is enough as it provides a random identity to one of your apps users.

One of the first things you'll need to decide is which device ID generation strategy to use. There are several options defined below:

The easiest method is letting the Countly SDK seamlessly handle the device ID on its own. You may then use the following calls. It will use the default strategy, which currently is UUID.

```java
CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
Countly.sharedInstance().init(config);
```

You may specify the device ID by yourself if you have one (it has to be unique for each device). It may be an email or some other internal ID used by your other systems.

```java
CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
config.setDeviceId("YOUR_DEVICE_ID");
Countly.sharedInstance().init(config);
```

### Changing Device ID

You can change the device ID of an user with setID method:

```java
Countly.sharedInstance().deviceId().setID("newId");
```

This method's effect on the server will be different according to the type of the current ID stored in the SDK at the time you call it:

- If current stored ID is `DeviceIdType.OPEN_UDID` then in the server all the information recorded for that device ID will be merged to the new ID you provide and old user with the `DeviceIdType.OPEN_UDID` ID will be erased.
- If the current stored ID is `DeviceIdType.DEVELOPER_SUPPLIED` or `DeviceIdType.TEMPORARY_ID` then in the server it will also create a new user with this new ID if it does not exist.

> [!NOTE]
> If you need a more complicated logic or using the SDK version 24.4.1 and below then you will need to use this method mentioned [here](../android-25-4.md#extended-device-id-management) instead.

NOTE: The call will reject invalid device ID values. A valid value is not null and is not an empty string.

### Temporary Device ID

In the previous ID management approaches, data is still sent to your server, but it adds user inflation risk if badly managed. The use of a temporary ID can help to mitigate such problems.

During app start or any time after init, you can enter a temporary device ID mode. All requests will be stored internally and not sent to your server until a new device ID is provided. In that case, all events created during this temporary ID mode will be associated with the new device ID and sent to the server.

To enable this mode during init, you would call this on your config object before init:

```java
countlyConfig.enableTemporaryDeviceIdMode();
```

To enable temporary id after init, you would call:

```java
Countly.sharedInstance().deviceId().enableTemporaryIdMode();
```

To exit temporary id mode, you would call either "changeDeviceIdWithoutMerge" or "changeDeviceIdWithMerge" or init the SDK with a developer supplied device ID.

### Retrieving Current Device ID

You may want to see what device id Countly is assigning for the specific device and what the source of that id is. For that, you may use the following calls. The id type is an enum with the possible values of: "DEVELOPER_SUPPLIED", "OPEN_UDID", "TEMPORARY_ID".

```java
String usedId = Countly.sharedInstance().deviceId().getID();
DeviceIdType idType = Countly.sharedInstance().deviceId().getType();
```
