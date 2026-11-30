---
title: "iOS, watchOS, tvOS & macOS (25.4) > Other Features and Notes > Automatic Reference Counting (ARC)"
id: 25602113670044
url: https://support.countly.com/hc/en-us/articles/25602113670044-iOS-watchOS-tvOS-macOS-25-4
section: "SDK Archive"
edited_at: 2026-11-03T19:15:27Z
page: ../../ios-watchos-tvos-macos-25-4.md
---

### Automatic Reference Counting (ARC)

The Countly iOS SDK uses Automatic Reference Counting (ARC). If you are integrating the Countly iOS SDK into a non-ARC project, you should add the`-fobjc-arc` compiler flag to all Countly iOS SDK implementation (`*.m`) files found under `Target` > `Build Phases` > `Compile Sources`.
