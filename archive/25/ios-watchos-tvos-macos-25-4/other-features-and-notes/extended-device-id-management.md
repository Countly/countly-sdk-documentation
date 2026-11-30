---
title: "iOS, watchOS, tvOS & macOS (25.4) > Other Features and Notes > Extended Device ID Management"
id: 25602113670044
url: https://support.countly.com/hc/en-us/articles/25602113670044-iOS-watchOS-tvOS-macOS-25-4
section: "SDK Archive"
edited_at: 2026-11-03T19:15:27Z
page: ../../ios-watchos-tvos-macos-25-4.md
---

### Extended Device ID Management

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

#### Temporary Device ID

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
