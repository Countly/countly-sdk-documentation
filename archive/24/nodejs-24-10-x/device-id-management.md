---
title: "NodeJS (24.10.X) > Device ID Management"
id: 31155373645468
url: https://support.countly.com/hc/en-us/articles/31155373645468-NodeJS-24-10-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:23Z
page: ../nodejs-24-10-x.md
---

## Device ID Management

### Retrieving Current Device ID

Countly offers a convenience method (`get_device_id`) for you to get the current user's device ID:

```javascript
var id = Countly.get_device_id();
```

SDK records the type of an ID. These types are:

- `DEVELOPER_SUPPLIED`
- `SDK_GENERATED`

`DEVELOPER_SUPPLIED` device ID means this ID was assigned by your internal logic. `SDK_GENERATED` device ID means the ID was generated randomly by the SDK.

You can get the device ID type of a user by calling the `get_device_id_type` function:

```javascript
var idType = Countly.get_device_id_type();
```

You can use the `DeviceIdType` enums to evaluate the device ID type you retrieved:

```javascript
var idType = Countly.get_device_id_type();
if (idType === Countly.DeviceIdType.SDK_GENERATED) {
  // ...do something
}
```

### Changing Device ID

You can change the device ID of a user with set_id method:

```javascript
Countly.set_id("newId");
```

This method's effect on the server will be different according to the type of the current ID stored in the SDK at the time you call it:

- If current stored ID is `SDK_GENERATED` then in the server all the information recorded for that device ID will be merged to the new ID you provide and old user with the `SDK_GENERATED` ID will be erased.
- If the current stored ID is `DEVELOPER_SUPPLIED` then in the server it will also create a new user with this new ID if it does not exist.

> [!NOTE]
> If you need a more complicated logic or using the SDK version 24.10.0 and below then you will need to use this method mentioned [here](../nodejs-24-10-x.md#extended-device-id-management) instead.

NOTE: The call will reject invalid device ID values. A valid value is not null, not undefined, of type string and is not an empty string.
