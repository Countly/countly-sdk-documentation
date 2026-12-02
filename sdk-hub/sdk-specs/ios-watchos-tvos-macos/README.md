---
title: "iOS, watchOS, tvOS & macOS"
id: 360037753511
url: https://support.countly.com/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS
section: "SDK Specs"
edited_at: 2026-12-02T01:37:49Z
page: ../ios-watchos-tvos-macos.md
---

# iOS, watchOS, tvOS & macOS

This documentation is for the Countly iOS SDK version 26.8.X. The SDK source code repository can be found [here](https://github.com/Countly/countly-sdk-ios).

> [!NOTE]
> **Building with Swift or SwiftUI? Try the Countly Swift SDK.** It runs on the same platforms as this SDK and adds a Swift API grouped by feature, a SwiftUI modifier for view tracking, several instances in one app (each with its own app key and server), and a request queue kept in SQLite, so a crash or a forced quit loses nothing. Moving to it keeps your device ID, cached remote config, and queued requests. Read the [Swift SDK documentation](https://support.countly.com/hc/en-us/articles/31734326636572), or [compare the two SDKs](https://support.countly.com/hc/en-us/articles/900000908046#h_01M7794GFXTTVXW06201Y2YPS1) first.

The Countly iOS SDK supports minimum `Deployment Target` **iOS 15.0** (watchOS 9.0, tvOS 15.0, macOS 12.0, visionOS 1.0).

Integrating with Swift Package Manager requires **Xcode 15.0+**, because the package manifest declares `swift-tools-version:5.9`. The other integration options (CocoaPods, Carthage, and adding the source files directly) require Xcode 13.0+.

To examine the example integrations please have a look [here](../ios-watchos-tvos-macos.md#example-integrations).

The full page is [ios-watchos-tvos-macos.md](../ios-watchos-tvos-macos.md) (191 KB). Its 19 parts:

1. [Adding the SDK to the project](adding-the-sdk-to-the-project.md) (1 KB)
2. [SDK Integration](sdk-integration.md) (4 KB): Minimal Setup, Additional Features, SDK Data Storage
3. [SDK Logging / Debug Mode](sdk-logging-debug-mode.md) (5 KB): SDK Log Gathering, Connection Test
4. [Crash Reporting](crash-reporting.md) (22 KB): Automatic Crash Handling, Handled Exceptions, Record Swift Error, Crash Breadcrumbs, Crash Report Contents, Crash Filtering, PLCrashReporter, Symbolication
5. [Events](events.md) (6 KB): Recording Events, Timed Events
6. [Sessions](sessions.md) (3 KB): Automatic Session Tracking, Manual Sessions, Update Session Period
7. [Content Zone](content-zone.md) (10 KB): Fine Tuning Content, Content Triggers, Deep Links, Custom Link Handler, Display Options, Reloading Content on Stall, Disabling Zoom, Disabling Rotation, and 1 more
8. [View Tracking](view-tracking.md) (12 KB): Automatic Views, Manual View Recording, Global View Segmentation
9. [Device ID Management](device-id-management.md) (6 KB): Changing Device ID, Temporary Device ID, Retrieving Current Device ID, Resetting Stored Device ID
10. [Push Notifications](push-notifications.md) (26 KB): Integration, Enabling Push, Removing Push, Deep links, Rich Media, Provisional Permission for Push Notifications (iOS 12+ only), How Push Notifications Work in Countly, Advanced Setup, and 1 more
11. [User Location](user-location.md) (3 KB): Setting Location, Disabling Location
12. [Remote Config](remote-config.md) (13 KB): Downloading Values, Accessing Values, Clearing Stored Values, Global Download Callbacks, A/B Testing
13. [User Feedback](user-feedback.md) (8 KB): Star Rating Dialog, Feedback Widget
14. [User Profiles](user-profiles.md) (7 KB): Default User Properties, Custom User Properties, Custom User Property Modifiers, Providing Initial User Properties, Orientation Tracking
15. [Application Performance Monitoring](application-performance-monitoring.md) (5 KB): App Background and Foreground Time, App Start Time, Manual Network Traces, Custom Traces
16. [User Consent](user-consent.md) (5 KB): Feature Names, Setup During Init
17. [Security and Privacy](security-and-privacy.md) (2 KB): Parameter Tamper Protection, SSL Certificate Pinning, Using a Self Signed-Server Certificate
18. [Other Features and Notes](other-features-and-notes.md) (45 KB, [in 32 parts](other-features-and-notes/README.md)): SDK Config Parameters Explained, Changing Host and App Key, Example Integrations, Event Send Threshold, Setting Maximum Request Queue Size, Always using the POST method, Request Compression, Request Timeout Duration, and 24 more
19. [FAQ](faq.md) (11 KB): What platforms does Countly iOS SDK support?, Which features are available for each platform?, Can I integrate Countly iOS SDK using CocoaPods?, How can I tell which Countly iOS SDK version I am using?, What is the difference between Default properties and Custom properties of User Profiles?, How can I handle logged in and logged out users?, Why are events not displayed on Countly Server dashboard?, Is it possible to use Countly iOS SDK with another crash SDK?, and 7 more
