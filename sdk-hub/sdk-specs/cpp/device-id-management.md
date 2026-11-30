---
title: "C++ > Device ID management"
id: 4416163384857
url: https://support.countly.com/hc/en-us/articles/4416163384857-C
section: "SDK Specs"
edited_at: 2026-11-30T13:15:46Z
page: ../cpp.md
---

## Device ID management

A device ID is a unique identifier of your users. You have to specify the device ID yourself. When providing one you should keep in mind that it has to be unique for all users. Some potential sources for such an ID may be the user's username, email, or some other internal ID used within your other systems.

In the C++ SDK the device ID is not persistent and has to be provided every time you start the SDK:

```cpp
cly::Countly::getInstance().setDeviceID("UNIQUE_DEVICE_ID");
```

### Changing Device ID

In case your application authenticates users, you might want to change the initial device ID of the user to another one in your backend after the user logs in. This helps you identify a specific user with a specific ID on a device the user logs in, and the same scenario can also be used in cases where same user logs in using a different device (e.g another tablet, another mobile phone, or web). If you employ this logic, any data stored in your Countly server database associated with the current device ID will be transferred (merged) into the user profile with the device ID you specified in the following method call:

```cpp
cly::Countly::getInstance().setDeviceID("new-device-id", true);
```

If you integrate this method, there might be times where you might want to track information about another user that starts using your app from the same device (an account change), or your app enters a state where you no longer can verify the identity of the current user (user logs out). In those cases, you can change the current device ID to a new one without merging their data. You would call:

```cpp
cly::Countly::getInstance().setDeviceID("new-device-id", false);
```

Doing it this , will prevent the previous user's data to merge with the new id.

If the second parameter `same_user` is set to `true`, the old device ID on the server will be replaced with the new one, and data associated with the old device ID will be merged automatically.

Otherwise, if `same_user` is set to `false`, the device will be counted as a new device on the server. Before switching, the SDK sends the events and user details that are still waiting for the previous device ID and, unless you use manual sessions, ends its session, so the previous user's data is not sent with the new user's session.
