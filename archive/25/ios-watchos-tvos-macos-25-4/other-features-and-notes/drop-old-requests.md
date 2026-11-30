---
title: "iOS, watchOS, tvOS & macOS (25.4) > Other Features and Notes > Drop Old Requests"
id: 25602113670044
url: https://support.countly.com/hc/en-us/articles/25602113670044-iOS-watchOS-tvOS-macOS-25-4
section: "SDK Archive"
edited_at: 2026-11-03T19:15:27Z
page: ../../ios-watchos-tvos-macos-25-4.md
---

### Drop Old Requests

If you are concerned about your app being used sparsely over a long time frame, old requests inside the request queue might not be important. If, for any reason, you don't want to get data older than a certain timeframe, you can configure the SDK to drop old requests:

**Objective-C**

```objectivec
config.setRequestDropAgeHours(10);
```

**Swift**

```swift
config.setRequestDropAgeHours(10)
```

By using the `setRequestDropAgeHours` method while configuring the SDK initialization options, you can set a timeframe (in hours) after which the requests would be removed from the request queue. For example, by setting this option to 10, the SDK would ensure that no request older than 10 hours would be sent to the server.
