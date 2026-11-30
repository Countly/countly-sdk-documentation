---
title: "Swift > Remote Config"
id: 31734326636572
url: https://support.countly.com/hc/en-us/articles/31734326636572-Swift
section: "SDK Specs"
edited_at: 2026-11-30T13:08:52Z
page: ../swift.md
---

## Remote Config

Remote config lets you change your application's behavior from Countly without a new release. Values are stored on the device until replaced or cleared.

### Downloading Values

#### Automatic Remote Config Triggers

With `enableRemoteConfigAutomaticTriggers`, the SDK downloads every value at start, after a device ID change, and when consent for remote config is given:

```swift
config.enableRemoteConfigAutomaticTriggers = true
config.enableRemoteConfigValueCaching = true
```

`enableRemoteConfigValueCaching` keeps the values a later download did not return, instead of clearing them.

#### Manual Calls

```swift
let remoteConfig = Countly.shared.remoteConfig
remoteConfig.downloadKeys { result, error, fullValueUpdate, values in
    print(result == .success, error as Any, fullValueUpdate, values.keys)
}
remoteConfig.downloadSpecificKeys(["button_color", "welcome_text"])
remoteConfig.downloadOmittingKeys(["large_payload"])
```

The result is `.success`, `.networkIssue`, or `.error`. Empty keys are ignored, and a list with no usable key downloads every value.

### Accessing Values

```swift
let remoteConfig = Countly.shared.remoteConfig
let color = remoteConfig.getValue("button_color")
if let value = color.value as? String, color.isCurrentUsersData {
    print("Use", value)
}
let all = remoteConfig.getAllValues()
print(all.count)
```

`isCurrentUsersData` is false when the value was downloaded for a different user than the current one.

### Clearing Stored Values

```swift
Countly.shared.remoteConfig.clearAll()
```

### Global Download Callbacks

Register callbacks to hear about every download, at start or later:

```swift
config.remoteConfigRegisterGlobalCallback { result, error, fullValueUpdate, values in
    print("Downloaded", values.count)
}
```

```swift
let remoteConfig = Countly.shared.remoteConfig
let token = remoteConfig.registerDownloadCallback { result, _, _, _ in
    print(result == .success)
}
if let token {
    remoteConfig.removeDownloadCallback(token)
}
remoteConfig.removeAllDownloadCallbacks()
```

### A/B Testing

A/B testing assigns a user to an experiment variant through remote config keys. Enrolling tells the server the user takes part.

#### Enrollment on Download

```swift
config.enrollABOnRCDownload = true
```

#### Enrollment on Access

```swift
let value = Countly.shared.remoteConfig.getValueAndEnroll("button_color")
let values = Countly.shared.remoteConfig.getAllValuesAndEnroll()
print(value.value as Any, values.count)
```

#### Enrollment on Action

```swift
Countly.shared.remoteConfig.enrollIntoABTests(forKeys: ["button_color"])
```

#### Exiting A/B Tests

```swift
Countly.shared.remoteConfig.exitABTests(forKeys: ["button_color"])
```

An empty list exits every A/B test.

#### Testing Variants

For testing, you can download the experiments and their variants and enroll into a variant of your choice:

```swift
let remoteConfig = Countly.shared.remoteConfig
remoteConfig.testingDownloadVariantInformation { result, error in
    print(remoteConfig.testingGetAllVariants())
}
remoteConfig.testingEnrollIntoVariant(key: "button_color", variantName: "Variant A") { result, error in
    print(result == .success)
}
```
