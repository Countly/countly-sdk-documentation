---
title: "Android (20.11) > Device ID management"
id: 4409196247065
url: https://support.countly.com/hc/en-us/articles/4409196247065-Android-20-11
section: "SDK Archive"
edited_at: 2026-05-19T13:17:05Z
page: ../android-20-11.md
---

## Device ID management

When the SDK is initialized the first time and no custom device ID is provided, a random one will be generated. For most use cases that is enough as it provides a random identity to one of your apps users.

To solve other potential use cases, we provide 3 ways to handle your device id:

- Changing device ID with merge
- Changing device ID without merge
- Using a temporary ID

### Changing device ID with and without merge

In case your application authenticates users, you might want to change the ID to the one in your backend after he has logged in. This helps you identify a specific user with a specific ID on a device he logs in, and the same scenario can also be used in cases this user logs in using a different way (e.g another tablet, another mobile phone, or web). In this case, any data stored in your Countly server database associated with the current device ID will be transferred (merged) into user profile with device id you specified in the following method call:

```java
Countly.sharedInstance().changeDeviceIdWithMerge("new device ID")
```

In other circumstances, you might want to track information about another separate user that starts using your app (changing apps account), or your app enters a state where you no longer can verify the identity of the current user (user logs out). In that case, you can change the current device ID to a new one without merging their data. You would call:

```java
Countly.sharedInstance().changeDeviceIdWithoutMerge(DeviceId.Type.OPEN_UDID, null)
```

Doing it this way, will not merge the previously acquired data with the new id.

You can also set Advertising ID as your device ID generation strategy or even supply your own string with `DeviceId.Type.DEVELOPER_SPECIFIED` type.

Do note that every time you change your deviceId without a merge, it will be interpreted as a new user. Therefore implementing id management in a bad way could inflate the users count by quite a lot.

The worst would be to not merge device id on login and generate a new random ID on logout. This way, by repeatedly logging in and out one could generate an infinite amount of users.

So the recommendation is (depending on your apps use case) either to keep the same deviceId even if the user logs out or to have a predetermined deviceId for when the users on the specific device logs out. The first method would not inflate the user count, but not viable for single device, multiple users use case. The second would create a "multiuser" id for every device and possibly slightly inflate the user count.

### Temporary device ID

In the previous ID management approaches, data is still sent to your server, but it adds user inflation risk if badly managed. The use of a temporary ID can help to mitigate such problems.

During app start or any time after init, you can enter a temporary device ID mode. All requests will be stored internally and not sent to your server until a new device ID is provided. In that case, all events created during this temporary ID mode will be associated with the new device ID and sent to the server.

To enable this mode during init, you would call this on your config object before init:

```
countlyConfig.enableTemporaryDeviceIdMode();
```

To enable temporary id after init, you would call:

```
Countly.sharedInstance().enableTemporaryIdMode();
```

To exit temporary id mode, you would call either "changeDeviceIdWithoutMerge" or "changeDeviceIdWithMerge" or init the SDK with a developer supplied device ID.

### Retrieving the device id and its type

You may want to see what device id Countly is assigning for the specific device and what the source of that id is. For that, you may use the following calls. The id type is an enum with the possible values of: "DEVELOPER_SUPPLIED", "OPEN_UDID", "ADVERTISING_ID".

```java
String usedId = Countly.sharedInstance().getDeviceID();
Type idType = Countly.sharedInstance().getDeviceIDType();
```
