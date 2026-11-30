---
title: "iOS, watchOS, tvOS & macOS (24.7) > Other Features and Notes > Content Zone"
id: 18155738523292
url: https://support.countly.com/hc/en-us/articles/18155738523292-iOS-watchOS-tvOS-macOS-24-7
section: "SDK Archive"
edited_at: 2026-11-03T19:15:35Z
page: ../../ios-watchos-tvos-macos-24-7.md
---

### Content Zone

> [!WARNING]
> **Note:** This is an experimental feature available from version 24.7.2!

The Content Zone feature enhances user engagement by delivering various types of content blocks, such as in-app messaging, ads, or user engagement prompts. These content blocks are dynamically served from the content builder on the server, ensuring that users receive relevant and up-to-date information.

To start fetching content from the server, use the following method:

**Objective-C**

```objectivec
[Countly.sharedInstance.content enterContentZone];
```

**Swift**

```swift
Countly.sharedInstance().content().enterContentZone();
```

This call will retrieve and display any available content for the user. It will also regularly check if a new content is available, and if it is, will fetch and show it to the user.

When you want to exit from content zone and stop SDK from checking for available content you can use this method:

**Objective-C**

```objectivec
[Countly.sharedInstance.content exitContentZone];
```

**Swift**

```swift
Countly.sharedInstance().content().exitContentZone();
```

To get informed when a user closes a content you can register a global content callback during SDK initialization:

**Objective-C**

```objectivec
[config.content setGlobalContentCallback:^(ContentStatus contentStatus, NSDictionary<NSString *,id> * _Nonnull contentData) {
      // do sth
    }];
```

**Swift**

```swift
config.content().setGlobalContentCallback { contentStatus, contentData in
      // do something
    }
```

The `contentStatus` will indicate either `COMPLETED` or `CLOSED`.
