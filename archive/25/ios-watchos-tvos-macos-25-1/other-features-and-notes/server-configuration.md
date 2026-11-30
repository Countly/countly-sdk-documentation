---
title: "iOS, watchOS, tvOS & macOS (25.1) > Other Features and Notes > Server Configuration"
id: 19627972441500
url: https://support.countly.com/hc/en-us/articles/19627972441500-iOS-watchOS-tvOS-macOS-25-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:32Z
page: ../../ios-watchos-tvos-macos-25-1.md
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
