---
title: "iOS, watchOS, tvOS & macOS > Device ID Management"
id: 360037753511
url: https://support.countly.com/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS
section: "SDK Specs"
edited_at: 2026-11-30T13:15:28Z
page: ../ios-watchos-tvos-macos.md
---

## Device ID Management

It is a persistently stored random `NSUUID` string.

If you would like to use a custom device ID, you can set the `deviceID` property on the `CountlyConfig` object. If the `deviceID` property is not set explicitly, a default device ID will be used depending on the platform.

**Objective-C**

```objectivec
config.deviceID = @"customDeviceID";  //Optional custom device ID
```

**Swift**

```swift
config.deviceID = "customDeviceID"  //Optional custom device ID
```

**Note:** Once set, the device ID will be persistently stored on the device after the first app launch, and the `deviceID` property will be ignored on the following app launches, until the app is deleted and re-installed or a `resetStoredDeviceID` flag is set. For further details, please check the [Resetting Stored Device ID](../ios-watchos-tvos-macos.md#resetting-stored-device-id) section below.

### Changing Device ID

> [!WARNING]
> If you need a more complicated logic or using the SDK version 24.7.0 and below then you will need to use this method mentioned [here](../ios-watchos-tvos-macos.md#extended-device-id-management)

You can change the device ID on runtime **after you start Countly**. You can either allow the device to be counted as a new device or merge existing data on the server.

To set a new device ID based on the current device ID type, use the `setID:` method. If the current device ID type is `CLYDeviceIDTypeCustom`, it will be counted as a new device; otherwise, it will merge existing data on the server. With `setID:`, the SDK will automatically handle whether to merge the device ID or not.

**Objective-C**

```objectivec
//Automatically handle whether to merge the device ID or not.
[Countly.sharedInstance setID:@"new_device_id"];
```

**Swift**

```swift
//Automatically handle whether to merge the device ID or not.
Countly.sharedInstance().setID("new_device_id")
```

Passing `nil`, an empty string or `CLYDefaultDeviceID` to `setID:`, `changeDeviceIDWithMerge:` or `changeDeviceIDWithoutMerge:` is ignored, and the SDK keeps the current device ID. To leave temporary device ID mode, pass a real device ID.

> [!WARNING]
> **Consent Reset on Device ID Change**
>
> If device ID is changed again from a developer provided ID and `requiresConsent` flag was enabled, all previously given consents will be removed. This means that all features will cease to function until new consent has been given again for the new device ID.

### Temporary Device ID

> [!WARNING]
> If you need a more complicated logic or using the SDK version 24.7.0 and below then you will need to use this method mentioned [here](../ios-watchos-tvos-macos.md#temporary-device-id-1)

You can use temporary device ID mode for keeping all requests on hold until the real device ID is set later. You can enable it by calling `enableTemporaryDeviceIDMode` on initial configuration:

**Objective-C**

```objectivec
[config enableTemporaryDeviceIDMode];
```

**Swift**

```swift
config.enableTemporaryDeviceIDMode();
```

Or by calling`enableTemporaryDeviceIDMode`any time:

**Objective-C**

```objectivec
[Countly.sharedInstance enableTemporaryDeviceIDMode];
```

**Swift**

```swift
Countly.sharedInstance().enableTemporaryDeviceIDMode()
```

As long as the SDK is in temporary device ID mode, all requests will be on hold but they will be persistently stored.

When in temporary device ID mode, method calls for presenting feedback widgets and updating remote config will be ignored.

Later, when the real device ID is set using `setID:` method, all requests which have been kept on hold until that point will start with the real device ID:

**Objective-C**

```objectivec
[Countly.sharedInstance setID:@"new_device_id"];
```

**Swift**

```swift
Countly.sharedInstance().setID("new_device_id")
```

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
`CLYDeviceIDTypeIDFV` : Default device ID type used by the SDK on iOS, tvOS and visionOS.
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
