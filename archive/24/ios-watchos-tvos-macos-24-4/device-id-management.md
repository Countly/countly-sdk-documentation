---
title: "iOS, watchOS, tvOS & macOS (24.4) > Device ID Management"
id: 34585282246553
url: https://support.countly.com/hc/en-us/articles/34585282246553-iOS-watchOS-tvOS-macOS-24-4
section: "SDK Archive"
edited_at: 2026-05-19T12:48:33Z
page: ../ios-watchos-tvos-macos-24-4.md
---

## Device ID Management

On iOS, iPadOS, and tvOS, the default device ID is the Identifier For Vendor (IDFV). On watchOS and macOS, it is a persistently stored random `NSUUID` string.

If you would like to use a custom device ID, you can set the `deviceID` property on the `CountlyConfig` object. If the `deviceID` property is not set explicitly, a default device ID will be used depending on the platform.

**Objective-C**

```objectivec
config.deviceID = @"customDeviceID";  //Optional custom device ID
```

**Swift**

```swift
config.deviceID = "customDeviceID"  //Optional custom device ID
```

**Note:** Once set, the device ID will be persistently stored on the device after the first app launch, and the `deviceID` property will be ignored on the following app launches, until the app is deleted and re-installed or a `resetStoredDeviceID` flag is set. For further details, please check the Resetting Stored Device ID section below.

### Changing Device ID

You can use the `changeDeviceIDWithMerge:` or `changeDeviceIDWithoutMerge:` method to change the device ID on runtime **after you start Countly**. You can either allow the device to be counted as a new device or merge existing data on the server.

With this method `changeDeviceIDWithMerge:` the old device ID on the server will be replaced with the new one, and data associated with the old device ID will be merged automatically.
With `changeDeviceIDWithoutMerge:` a new device ID created on the server.

> [!WARNING]
> **Performance risk.** Changing device id with server merging results in huge load on server as it is rewriting all the user history. This should be done only once per user.

**Objective-C**

```objectivec
//change and merge on server
[Countly.sharedInstance changeDeviceIDWithMerge:@"new_device_id"];

//no replace and merge on server, device will be counted as new
[Countly.sharedInstance changeDeviceIDWithoutMerge:@"new_device_id"];
```

**Swift**

```swift
//replace and merge on server
Countly.sharedInstance().changeDeviceIDWithMerge("new_device_id")

//no replace and merge on server, device will be counted as new
Countly.sharedInstance().changeDeviceIDWithoutMerge("new_device_id")
```

> [!WARNING]
> **Consent Reset on Device ID Change**
>
> If device ID is changed without merging and `requiresConsent` flag was enabled, all previously given consents will be removed. This means that all features will cease to function until new consent has been given again for the new device ID.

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

Or by passing as an argument for `deviceID` parameter on `changeDeviceIDWithoutMerge:`any time:

**Objective-C**

```objectivec
[Countly.sharedInstance changeDeviceIDWithoutMerge:CLYTemporaryDeviceID];
```

**Swift**

```swift
Countly.sharedInstance().changeDeviceIDWithoutMerge(CLYTemporaryDeviceID)
```

As long as the device ID value is `CLYTemporaryDeviceID`, the SDK will be in temporary device ID mode and all requests will be on hold, but they will be persistently stored.

When in temporary device ID mode, method calls for presenting feedback widgets and updating remote config will be ignored.

Later, when the real device ID is set using `changeDeviceIDWithMerge:` or `changeDeviceIDWithoutMerge:` method, all requests which have been kept on hold until that point will start with the real device ID:

**Objective-C**

```objectivec
[Countly.sharedInstance changeDeviceIDWithMerge:@"new_device_id"];

[Countly.sharedInstance changeDeviceIDWithoutMerge:@"new_device_id"];
```

**Swift**

```swift
Countly.sharedInstance().changeDeviceIDWithMerge("new_device_id")

Countly.sharedInstance().changeDeviceIDWithoutMerge("new_device_id")
```

**Note:** When setting real device ID while the current device ID is `CLYTemporaryDeviceID`, with merge or without merge does not matter.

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

In order to handle device ID changes for logged-in and logged-out users, the device ID specified in the `CountlyConfig` object of the `deviceID` property (or the default device ID, if not specified) will be persistently stored as well as the device ID passed to the `changeDeviceIDWithMerge:` or `changeDeviceIDWithoutMerge:` method at any time upon the first app launch. By this point, until you delete and re-install the app, the Countly iOS SDK will continue to use the stored device ID and ignore the `deviceID` property. So, if you set the `deviceID` property to something different upon future app launches during development, it will have no effect. In this case, you can set the `resetStoredDeviceID` flag on the `CountlyConfig` object in order to reset the stored device ID. This will reset the initially stored device ID and the Countly iOS SDK will work as if it is the first app launch.

**Objective-C**

```objectivec
config.resetStoredDeviceID = YES;
```

**Swift**

```swift
config.resetStoredDeviceID = true
```

After you start Countly once with the `resetStoredDeviceID` flag while developing, you can remove that line. The `resetStoredDeviceID` flag is not meant for production. It is only for debugging purposes while performing development and not being able to delete and re-install the app.
