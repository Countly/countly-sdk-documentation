---
title: "Unity 21.11.0 > Device ID management"
id: 7518482784409
url: https://support.countly.com/hc/en-us/articles/7518482784409-Unity-21-11-0
section: "SDK Archive"
edited_at: 2026-05-19T16:11:15Z
page: ../unity-21-11-0.md
---

## Device ID management

A device ID is a unique identifier for your users. You may specify the device ID yourself or allow the SDK to generate it. When providing one yourself, keep in mind that it has to be unique for all users. Some potential sources for such an id may be the users username, email or some other internal ID used by your other systems.

### Device ID generation

If no device ID is provided the first time the SDK is initialised, the SDK will generate a unique device ID. The source of that id is`SystemInfo.deviceUniqueIdentifier`which is a value exposed by Unity. It should be unique for every device.

Here are the underlying mechanisms used to generate that value for some platforms:

**IOS:** on pre-iOS7 devices, it will return a hash of the MAC address. On iOS7 devices, it will be

`UIDevice identifierForVendor` or, if that fails for any reason,

`ASIdentifierManager advertisingIdentifier`

**Android:** `SystemInfo.deviceUniqueIdentifier` returns the md5 of ANDROID_ID.
Note that since Android 8.0 (API level 26) ANDROID_ID depends on the app signing key. That means "unsigned" builds (which are by default signed with a debug keystore) will have a different value than signed builds (which are signed with a key provided in the player settings).

**Windows Store Apps:** uses `AdvertisingManager::AdvertisingId`for returning unique device identifiers.

**Windows Standalone**: returns a hash from the concatenation of strings taken from Computer System Hardware Classes.
For more information, [click here](https://docs.unity3d.com/ScriptReference/SystemInfo-deviceUniqueIdentifier.html).

### Changing device ID

The SDK allows you to change the Device ID at any point in time. You can use any of the following two methods to changing the Device ID, depending on your needs.

**Changing Device ID with server merge**

In case your application authenticates users, you might want to change the ID to the one in your backend after he has logged in. This helps you identify a specific user with a specific ID on a device he logs in, and the same scenario can also be used in cases this user logs in using a different way (e.g another tablet, another mobile phone, or web). In this case, any data stored in your Countly server database associated with the current device ID will be transferred (merged) into the user profile with the device id you specified in the following method call:

```
await countly.Device.ChangeDeviceIdAndMergeSessionDataAsync("New Device Id");
```

**Changing Device ID without server merge**

You might want to track information about another separate user that starts using your app (changing apps account), or your app enters a state where you no longer can verify the identity of the current user (user logs out). In that case, you can change the current device ID to a new one without merging their data. You would call:

```
await countly.Device.ChangeDeviceIDAndEndCurrentSessionAsync("New Device Id");
```

Doing it this way, will not merge the previously acquired data with the new id.

> [!WARNING]
> If device ID is changed without merging and consent was enabled, all previously given consent will be removed. This means that all features will cease to function until new consent has been given again for that new device ID.

Do note that every time you change your deviceId without a merge, it will be interpreted as a new user. Therefore implementing id management in a bad way could inflate the users count by quite a lot.

### Retrieving current device ID

You may want to see what device id Countly is assigning for the specific device. For that, you may use the following calls.

```java
string usedId = Countly.Instance.Device.DeviceId;
```

### Consent

No consent is required to change device ID.

If device ID is changed without merging and consent was enabled, all previously given consent will be removed. This means that all features will cease to function until new consent has been given again for that new device ID.
