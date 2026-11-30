---
title: "iOS, watchOS, tvOS & macOS (25.1) > Other Features and Notes > App Transport Security (ATS)"
id: 19627972441500
url: https://support.countly.com/hc/en-us/articles/19627972441500-iOS-watchOS-tvOS-macOS-25-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:32Z
page: ../../ios-watchos-tvos-macos-25-1.md
---

### App Transport Security (ATS)

With **App Transport Security** introduced in iOS 9, connections to non-HTTPS servers which does not meet some requirements will fail with the following error: `Error: Error Domain=NSURLErrorDomain Code=-1022 "The resource could not be loaded because the App Transport Security policy requires the use of a secure connection."`. You can see details of the requirements [here](https://developer.apple.com/library/prerelease/ios/releasenotes/General/WhatsNewIniOS/Articles/iOS9.html#//apple_ref/doc/uid/TP40016198-SW14). If your Countly Server instance does not meet these requirements, you can need to add the `NSAppTransportSecurity` key into your targets' `Info.plist` files, with `NSAllowsArbitraryLoads` or `NSExceptionDomains` as the value, to communicate with your Countly Server.
