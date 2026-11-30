---
title: "iOS, watchOS, tvOS & macOS (25.1) > Other Features and Notes > Swift Projects"
id: 19627972441500
url: https://support.countly.com/hc/en-us/articles/19627972441500-iOS-watchOS-tvOS-macOS-25-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:32Z
page: ../../ios-watchos-tvos-macos-25-1.md
---

### Swift Projects

For using Countly on Swift based projects, please ensure your Bridging Header File is configured properly for each target. Then import the `Countly.h` file into the Bridging Header file, after which you can seamlessly use the Countly methods in your Swift projects.

For Notification Service Extension targets, import `CountlyNotificationService.h` into the Bridging Header file.

You can view more details on how to create a Bridging Header file [here](https://developer.apple.com/library/content/documentation/Swift/Conceptual/BuildingCocoaApps/MixandMatch.html#//apple_ref/doc/uid/TP40014216-CH10-ID126).
