---
title: "Swift > User Location"
id: 31734326636572
url: https://support.countly.com/hc/en-us/articles/31734326636572-Swift
section: "SDK Specs"
edited_at: 2026-11-30T13:08:52Z
page: ../swift.md
---

## User Location

### Setting Location

By default the server works out the user's location from the IP address. To set it yourself, pass the values at start or later. They go with the next session start, or on their own when no session is coming:

```swift
config.location = CLLocationCoordinate2D(latitude: 38.42, longitude: 27.14)
config.city = "Izmir"
config.isoCountryCode = "TR"
config.ipAddress = "192.0.2.1"
```

```swift
Countly.shared.location.recordLocation(CLLocationCoordinate2D(latitude: 38.42, longitude: 27.14),
                                       city: "Izmir",
                                       isoCountryCode: "TR",
                                       ipAddress: nil)
```

### Disabling Location

Disabling location erases the location stored on the server and stops it from being inferred:

```swift
config.disableLocation = true
```

```swift
Countly.shared.location.disableLocationInfo()
```
