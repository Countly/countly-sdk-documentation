---
title: "iOS, watchOS, tvOS & macOS (22.09.0) > Device ID Management"
id: 15917842316313
url: https://support.countly.com/hc/en-us/articles/15917842316313-iOS-watchOS-tvOS-macOS-22-09-0
section: "SDK Archive"
edited_at: 2023-09-30T15:48:53Z
page: ../ios-watchos-tvos-macos-22-09-0.md
---

## Device ID Management

### Changing Device ID

You can use the `setNewDeviceID:onServer` method to change the device ID on runtime **after you start Countly**. You can either allow the device to be counted as a new device or merge existing data on the server.

If the`onServer` bool is set, the old device ID on the server will be replaced with the new one, and data associated with the old device ID will be merged automatically.

**Objective-C**

```objectivec
[Countly.sharedInstance setNewDeviceID:@"new_device_id" onServer:YES];
//replace and merge on server
```

**Swift**

```swift
Countly.sharedInstance().setNewDeviceID("new_device_id", onServer:true)
//replace and merge on server
```

> [!WARNING]
> **Consent Reset on Device ID Change**
>
> If device ID is changed without merging (`onServer` set to `NO`) and `requiresConsent` flag was enabled, all previously given consents will be removed. This means that all features will cease to function until new consent has been given again for the new device ID.

Otherwise, if `onServer` bool is **not** set, the device will be counted as a new device on the server. And given all consents will be cancelled.

**Objective-C**

```objectivec
[Countly.sharedInstance setNewDeviceID:@"new_device_id" onServer:NO];
//no replace and merge on server, device will be counted as new
```

**Swift**

```swift
Countly.sharedInstance().setNewDeviceID("new_device_id", onServer:false)
//no replace and merge on server, device will be counted as new
```

**Note:** To switch back to the default device ID, you can pass `CLYDefaultDeviceID`.

### Temporary Device ID

You can use temporary device ID mode for keeping all requests on hold until the real device ID is set later. It can be enabled by setting `deviceID` on initial configuration as`CLYTemporaryDeviceID`:

**Objective-C**

```objectivec
config.deviceID = CLYTemporaryDeviceID;
```

**Swift**

```swift
config.deviceID = CLYTemporaryDeviceID
```

Or by passing as an argument for `deviceID` parameter on `setNewDeviceID:onServer`method any time:

**Objective-C**

```objectivec
[Countly.sharedInstance setNewDeviceID:CLYTemporaryDeviceID onServer:NO];
```

**Swift**

```swift
Countly.sharedInstance().setNewDeviceID(CLYTemporaryDeviceID, onServer:false)
```

**Note:** When passing `CLYTemporaryDeviceID` for `deviceID` parameter, argument for `onServer`parameter does not matter.

As long as the device ID value is `CLYTemporaryDeviceID`, the SDK will be in temporary device ID mode and all requests will be on hold, but they will be persistently stored.

When in temporary device ID mode, method calls for presenting feedback widgets and updating remote config will be ignored.

Later, when the real device ID is set using `setNewDeviceID:onServer` method, all requests which have been kept on hold until that point will start with the real device ID:

**Objective-C**

```objectivec
[Countly.sharedInstance setNewDeviceID:@"real_device_id" onServer:NO];
```

**Swift**

```swift
Countly.sharedInstance().setNewDeviceID("real_device_id", onServer:false)
```

**Note:** When setting real device ID while the current device ID is `CLYTemporaryDeviceID`, argument for the `onServer` parameter does not matter.

> [!WARNING]
> **Consent Reset on Temporary Device ID Mode**
>
> If the SDK goes into Temporary Device ID mode and `requiresConsent` flag was enabled, all previously given consents will be removed. Therefore after entering the Temporary Device ID mode, you should reestablish consent again.

### Retrieving Current Device ID

You can use `deviceID`method to get current device ID:

**Objective-C**

```objectivec
[Countly.sharedInstance deviceID];
```

**Swift**

```swift
Countly.sharedInstance().deviceID()
```

It can be used for handling data export and/or removal requests as part of your app's data privacy compliance.

You can use `deviceIDType` method which returns a `CLYDeviceIDType` to get current device ID type:

**Objective-C**

```objectivec
[Countly.sharedInstance deviceIDType];
```

**Swift**

```swift
Countly.sharedInstance().deviceIDType()
```

Device ID type can be one of the following:
`CLYDeviceIDTypeCustom` : Custom device ID set by app developer.
`CLYDeviceIDTypeTemporary` : Temporary device ID.
`CLYDeviceIDTypeIDFV` : Default device ID type used by the SDK on iOS and tvOS.
`CLYDeviceIDTypeNSUUID` : Default device ID type used by the SDK on watchOS and macOS.

### Resetting Stored Device ID

In order to handle device ID changes for logged-in and logged-out users, the device ID specified in the `CountlyConfig` object of the `deviceID` property (or the default device ID, if not specified) will be persistently stored as well as the device ID passed to the `setNewDeviceID:onServer`method at any time upon the first app launch. By this point, until you delete and re-install the app, the Countly iOS SDK will continue to use the stored device ID and ignore the `deviceID` property. So, if you set the `deviceID` property to something different upon future app launches during development, it will have no effect. In this case, you can set the `resetStoredDeviceID` flag on the `CountlyConfig` object in order to reset the stored device ID. This will reset the initially stored device ID and the Countly iOS SDK will work as if it is the first app launch.

**Objective-C**

```objectivec
config.resetStoredDeviceID = YES;
```

**Swift**

```swift
config.resetStoredDeviceID = true
```

After you start Countly once with the `resetStoredDeviceID` flag while developing, you can remove that line. The `resetStoredDeviceID` flag is not meant for production. It is only for debugging purposes while performing development and not being able to delete and re-install the app.
