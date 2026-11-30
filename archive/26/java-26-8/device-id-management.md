---
title: "Java (26.8) > Device ID Management"
id: 32219264374812
url: https://support.countly.com/hc/en-us/articles/32219264374812-Java-26-8
section: "SDK Archive"
edited_at: 2026-11-30T13:34:18Z
page: ../java-26-8.md
---

## Device ID Management

A device ID is a unique identifier for your users. You may specify the device ID yourself or allow the SDK to generate it. When providing one yourself, keep in mind that it has to be unique for all users. Some potential sources for such an id may be the users username, email or some other internal ID used by your other systems.

### Retrieving Current Device ID

You may want to see what device id and device id type Countly is assigning for the specific device. For that, you may use the following calls. Current device id types are 'DEVELOPER_SUPPLIED', 'SDK_GENERATED'.

```java
Countly.instance().deviceId().getID() // will return String
Countly.instance().deviceId().getType() // will return DeviceIdType enum
```

### Changing Device ID

You can change the device ID of an user with setID method:

```java
Countly.instance().deviceId().setID("newId");
```

This method's effect on the server will be different according to the type of the current ID stored in the SDK at the time you call it:

- If current stored ID is `DeviceIdType.SDK_GENERATED` then in the server all the information recorded for that device ID will be merged to the new ID you provide and old user with the `DeviceIdType.SDK_GENERATED` ID will be erased.
- If the current stored ID is `DeviceIdType.DEVELOPER_SUPPLIED` then in the server it will also create a new user with this new ID if it does not exist.

> [!NOTE]
> If you need a more complicated logic or using the SDK version 24.1.0 and below then you will need to use this method mentioned [here](../java-26-8.md#extended-device-id-management) instead.

NOTE: The call will reject invalid device ID values. A valid value is not null and is not an empty string.

### Device ID Generation

When initializing Countly, If no custom ID is provided, the Countly Java SDK generates a unique device ID. The SDK uses a random UUID string for the device ID generation. For example, after you init the SDK without providing a custom id, this call will return something like this:

```java
Countly.instance().deviceId().getID(); // CLY_1930183b-77b7-48ce-882a-87a14056c73e
```
