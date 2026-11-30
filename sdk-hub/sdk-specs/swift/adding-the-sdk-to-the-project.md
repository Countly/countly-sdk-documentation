---
title: "Swift > Adding the SDK to the Project"
id: 31734326636572
url: https://support.countly.com/hc/en-us/articles/31734326636572-Swift
section: "SDK Specs"
edited_at: 2026-11-30T13:08:52Z
page: ../swift.md
---

## Adding the SDK to the Project

The SDK is added with Swift Package Manager. In Xcode, go to **File > Add Package Dependencies**, enter `https://github.com/Countly/countly-sdk-swift.git`, and add the `Countly` library to your app target. In a `Package.swift` manifest, add the package to your dependencies:

```swift
.package(url: "https://github.com/Countly/countly-sdk-swift.git", from: "26.8.0")
```

Then add `.product(name: "Countly", package: "countly-sdk-swift")` to the dependencies of your target.

The package has a second library, `CountlyNotificationService`, for the notification service extension that shows rich push notifications. See [Rich Media](../swift.md#rich-media).
