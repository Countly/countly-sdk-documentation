---
title: "iOS, watchOS, tvOS & macOS > Other Features and Notes > Request Compression"
id: 360037753511
url: https://support.countly.com/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS
section: "SDK Specs"
edited_at: 2026-11-30T13:15:28Z
page: ../../ios-watchos-tvos-macos.md
---

### Request Compression

From version 26.8.1, the SDK can send request bodies gzip-compressed, so that devices upload less data. Compression is off by default. To turn it on:

**Objective-C**

```objectivec
config.enableRequestCompression = YES;
```

**Swift**

```swift
config.enableRequestCompression = true
```

The SDK compresses requests only after the SDK behavior settings answer of your server says that the server accepts compressed requests. Countly 27.0.1 and later do. Older servers keep getting plain requests, so you can turn compression on before you upgrade your server. Because the permission comes with the SDK behavior settings, compression needs the settings updates to be on.

The SDK compresses only the bodies of HTTP POST requests from 1 KB to 1 MB, and only when the compressed body is smaller. It sends requests of more than 2,048 characters with HTTP POST, or every request when you set `alwaysUsePOST`. File uploads, such as a profile picture, are never compressed.

If the server, or a proxy in front of it, does not accept a compressed request, the SDK sends plain requests until the next SDK behavior settings answer allows compression again.
