---
title: "iOS, watchOS, tvOS & macOS (26.1)"
id: 31218713837468
url: https://support.countly.com/hc/en-us/articles/31218713837468-iOS-watchOS-tvOS-macOS-26-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:23Z
page: ../ios-watchos-tvos-macos-26-1.md
---

# iOS, watchOS, tvOS & macOS (26.1)

This documentation is for the Countly iOS SDK version 26.1.X. The SDK source code repository can be found [here](https://github.com/Countly/countly-sdk-ios).

The Countly iOS SDK supports minimum `Deployment Target` **iOS 12.0** (watchOS 4.0, tvOS 12.0, macOS 10.14, visionOS 1.0).

Integrating with Swift Package Manager requires **Xcode 15.0+**, because the package manifest declares `swift-tools-version:5.9`. The other integration options (CocoaPods, Carthage, and adding the source files directly) require Xcode 13.0+.

> [!NOTE]
> Starting with version 26.1.2, the minimum supported deployment target was raised to **iOS 12.0** and **tvOS 12.0** (previously iOS 10.0 and tvOS 10.0) for compatibility with Xcode 26 and the iOS 26 SDK. Applications targeting iOS 10/11 or tvOS 10/11 are no longer supported.

To examine the example integrations please have a look [here](../ios-watchos-tvos-macos-26-1.md#example-integrations).

The full page is [ios-watchos-tvos-macos-26-1.md](../ios-watchos-tvos-macos-26-1.md) (179 KB). Its 19 parts:

1. [Adding the SDK to the project](adding-the-sdk-to-the-project.md) (1 KB)
2. [SDK Integration](sdk-integration.md) (4 KB): Minimal Setup, Additional Features, SDK Data Storage
3. [SDK Logging / Debug Mode](sdk-logging-debug-mode.md) (2 KB): Logger Delegate
4. [Crash Reporting](crash-reporting.md) (21 KB): Automatic Crash Handling, Handled Exceptions, Record Swift Error, Crash Breadcrumbs, Crash Report Contents, Crash Filtering, PLCrashReporter, Symbolication
5. [Events](events.md) (6 KB): Recording Events, Timed Events
6. [Sessions](sessions.md) (3 KB): Automatic Session Tracking, Manual Sessions, Update Session Period
7. [Content Zone](content-zone.md) (7 KB): Fine Tuning Content, Deep Links, Custom Link Handler, Display Options, Reloading Content on Stall, Disabling Zoom, Disabling Rotation
8. [View Tracking](view-tracking.md) (12 KB): Automatic Views, Manual View Recording, Global View Segmentation
9. [Device ID Management](device-id-management.md) (6 KB): Changing Device ID, Temporary Device ID, Retrieving Current Device ID, Resetting Stored Device ID
10. [Push Notifications](push-notifications.md) (26 KB): Integration, Enabling Push, Removing Push, Deep links, Rich Media, Provisional Permission for Push Notifications (iOS 12+ only), How Push Notifications Work in Countly, Advanced Setup, and 1 more
11. [User Location](user-location.md) (3 KB): Setting Location, Disabling Location
12. [Remote Config](remote-config.md) (13 KB): Downloading Values, Accessing Values, Clearing Stored Values, Global Download Callbacks, A/B Testing
13. [User Feedback](user-feedback.md) (8 KB): Star Rating Dialog, Feedback Widget
14. [User Profiles](user-profiles.md) (8 KB): Default User Properties, Custom User Properties, Custom User Property Modifiers, Providing Initial User Properties, Orientation Tracking
15. [Application Performance Monitoring](application-performance-monitoring.md) (5 KB): App Background and Foreground Time, App Start Time, Manual Network Traces, Custom Traces
16. [User Consent](user-consent.md) (5 KB): Feature Names, Setup During Init
17. [Security and Privacy](security-and-privacy.md) (2 KB): Parameter Tamper Protection, SSL Certificate Pinning, Using a Self Signed-Server Certificate
18. [Other Features and Notes](other-features-and-notes.md) (41 KB, [in 30 parts](other-features-and-notes/README.md)): SDK Config Parameters Explained, Changing Host and App Key, Example Integrations, Event Send Threshold, Setting Maximum Request Queue Size, Always using the POST method, Request Timeout Duration, Custom URLSessionConfiguration, and 22 more
19. [FAQ](faq.md) (11 KB): What platforms does Countly iOS SDK support?, Which features are available for each platform?, Can I integrate Countly iOS SDK using CocoaPods?, How can I tell which Countly iOS SDK version I am using?, What is the difference between Default properties and Custom properties of User Profiles?, How can I handle logged in and logged out users?, Why are events not displayed on Countly Server dashboard?, Is it possible to use Countly iOS SDK with another crash SDK?, and 7 more
