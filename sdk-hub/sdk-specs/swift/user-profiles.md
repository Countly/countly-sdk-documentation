---
title: "Swift > User Profiles"
id: 31734326636572
url: https://support.countly.com/hc/en-us/articles/31734326636572-Swift
section: "SDK Specs"
edited_at: 2026-11-30T13:08:52Z
page: ../swift.md
---

## User Profiles

User properties describe the user. They are collected locally and sent with `save()`, at a session start or update, and before a device ID change:

### Default User Properties

```swift
let profile = Countly.shared.userProfile
profile.setProperties([
    "name": "Ada L.",
    "username": "ada",
    "email": "ada@domain.com",
    "organization": "Countly",
    "phone": "+15555555555",
    "gender": "F",
    "byear": 1990,
    "picture": "https://domain.com/ada.png"
])
profile.save()
```

On iOS and visionOS, `picturePath` with a local file path uploads the image.

### Custom User Properties

```swift
let profile = Countly.shared.userProfile
profile.setProperty("plan", value: "premium")
profile.setProperties(["level": 12, "beta_tester": true])
profile.unsetCustomProperty("old_flag")
profile.save()
```

A key that is not a default property is stored as a custom one. To clear a default property, set it to an empty string.

### Custom User Property Modifiers

```swift
let profile = Countly.shared.userProfile
profile.increment("launch_count")
profile.incrementBy("coins", value: 50)
profile.multiply("score", value: 1.5)
profile.max("best_score", value: 980)
profile.min("best_time", value: 42.3)
profile.setOnce("first_seen_screen", value: "home")
profile.push("tags", value: "explorer")
profile.pushUnique("badges", value: "early_bird")
profile.pull("tags", value: "newbie")
profile.save()
```

`clear()` drops the changes not saved yet.

### Providing Initial User Properties

Properties given at start are sent with the first session:

```swift
config.providedUserProperties = ["plan": "free", "name": "Ada L."]
```

### Orientation Tracking

The SDK records the device orientation when it changes. `enableOrientationTracking` turns it off:

```swift
config.enableOrientationTracking = false
```
