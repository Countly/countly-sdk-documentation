---
title: "iOS, watchOS, tvOS & macOS (24.7) > Other Features and Notes > Server Configuration"
id: 18155738523292
url: https://support.countly.com/hc/en-us/articles/18155738523292-iOS-watchOS-tvOS-macOS-24-7
section: "SDK Archive"
edited_at: 2026-11-03T19:15:35Z
page: ../../ios-watchos-tvos-macos-24-7.md
---

### Server Configuration

> [!WARNING]
> This is an experimental feature!

You can make your SDK fetch some configurations you have set in your Countly server by setting `enableServerConfiguration` to true during init:

**Objective-C**

```objectivec
config.enableServerConfiguration = YES;
```

**Swift**

```swift
config.enableServerConfiguration = true
```
