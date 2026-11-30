---
title: "Swift > Device ID Management"
id: 31734326636572
url: https://support.countly.com/hc/en-us/articles/31734326636572-Swift
section: "SDK Specs"
edited_at: 2026-11-30T13:08:52Z
page: ../swift.md
---

## Device ID Management

The SDK generates a device ID on the first start and keeps it. To use your own, set `deviceID` before start:

```swift
config.deviceID = "user-1234"
```

### Changing Device ID

`setID` picks the merge behavior for you: an ID the SDK generated is merged into the new one on the server, and an ID you supplied is not. To choose yourself, call one of the explicit methods:

```swift
let deviceID = Countly.shared.deviceID
deviceID.setID("user-1234")
deviceID.changeWithMerge("user-1234")
deviceID.changeWithoutMerge("user-5678")
```

Merging keeps the user's history under the new ID, which suits a user logging in. A change without merge starts a new user: the SDK first sends what belongs to the leaving user, ends the session, and removes the consent given for them.

### Temporary Device ID

In temporary device ID mode the SDK keeps recording but sends nothing until a real device ID is set, so a user who is not identified yet does not create a profile of their own:

```swift
config.temporaryDeviceIDMode = true
```

```swift
Countly.shared.deviceID.enableTemporaryIDMode()
Countly.shared.deviceID.disableTemporaryIDMode("user-1234")
```

The requests held back go out under the device ID set when the mode ends. Without an ID, the SDK returns to the device ID used before the mode began.

### Retrieving Current Device ID

```swift
let current = Countly.shared.deviceID.current
let type = Countly.shared.deviceID.type
let isTemporary = Countly.shared.deviceID.isTemporaryIDMode
print(current ?? "-", type.map { "\($0)" } ?? "-", isTemporary)
```

The type is `.developerSupplied`, `.sdkGenerated`, or `.temporary`.

### Resetting Stored Device ID

`resetStoredDeviceID` drops the stored device ID at start, so the configured one, or a new generated one, is used:

```swift
config.resetStoredDeviceID = true
```
