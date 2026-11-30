---
title: "Swift"
id: 31734326636572
url: https://support.countly.com/hc/en-us/articles/31734326636572-Swift
section: "SDK Specs"
edited_at: 2026-11-30T13:08:52Z
page: ../swift.md
---

# Swift

This documentation is for the Countly Swift SDK version 26.8.X. The SDK source code repository can be found [here](https://github.com/Countly/countly-sdk-swift).

The Countly Swift SDK supports iOS and iPadOS 15.0, tvOS 15.0, watchOS 9.0, macOS 12.0, and visionOS 1.0 or later. It is distributed as a Swift package and needs Swift 5.9 or later.

Applications written in Objective-C use the same SDK. See [Using the SDK from Objective-C](../swift.md#using-the-sdk-from-objective-c).

> [!NOTE]
> If your application already uses the Countly iOS SDK, the Swift SDK picks up the device ID, the cached remote config, and the queued requests it left behind. See [Moving from the iOS SDK](../swift.md#moving-from-the-ios-sdk), or [compare the two SDKs](https://support.countly.com/hc/en-us/articles/900000908046#h_01M7794GFXTTVXW06201Y2YPS1).

> [!NOTE]
> If you are in doubt about the correctness of your Countly SDK integration, you can learn about the verification methods from [here](https://support.countly.com/hc/en-us/articles/21273428876700).

The full page is [swift.md](../swift.md) (52 KB). Its 17 parts:

1. [Adding the SDK to the Project](adding-the-sdk-to-the-project.md) (1 KB)
2. [SDK Integration](sdk-integration.md) (6 KB): Minimal Setup, Additional Features, Moving from the iOS SDK, SDK Data Storage, Multiple Instances, Using the SDK from Objective-C
3. [SDK Logging](sdk-logging.md) (2 KB): SDK Log Gathering, Connection Test
4. [Crash Reporting](crash-reporting.md) (3 KB): Automatic Crash Handling, Recording Handled Errors, Crash Breadcrumbs, Custom Crash Segmentation, Crash Filtering, Symbolication
5. [Events](events.md) (1 KB): Recording Events, Timed Events
6. [Sessions](sessions.md) (2 KB): Automatic Session Tracking, Manual Sessions, Update Session Period
7. [Content Zone](content-zone.md) (3 KB): Fine Tuning Content, Content Callback, Deep Links, Display Options, Reloading Content on Stall, Disabling Zoom and Rotation, Global Content Segmentation
8. [View Tracking](view-tracking.md) (3 KB): Automatic Views, Manual View Recording, Global View Segmentation
9. [Device ID Management](device-id-management.md) (2 KB): Changing Device ID, Temporary Device ID, Retrieving Current Device ID, Resetting Stored Device ID
10. [Push Notifications](push-notifications.md) (6 KB): Integration, Enabling Push, Manually Handling Notifications, Rich Media, Deep Links, Advanced Setup
11. [User Location](user-location.md) (1 KB): Setting Location, Disabling Location
12. [Remote Config](remote-config.md) (3 KB): Downloading Values, Accessing Values, Clearing Stored Values, Global Download Callbacks, A/B Testing
13. [User Feedback](user-feedback.md) (2 KB): Feedback Widgets, Star Rating
14. [User Profiles](user-profiles.md) (2 KB): Default User Properties, Custom User Properties, Custom User Property Modifiers, Providing Initial User Properties, Orientation Tracking
15. [User Consent](user-consent.md) (2 KB): Feature Names, Setup During Init, Changing Consent, Feature Groups
16. [Security and Privacy](security-and-privacy.md) (1 KB): Parameter Tamper Protection, SSL Certificate Pinning, Using a Self-Signed Server Certificate
17. [Other Features and Notes](other-features-and-notes.md) (14 KB): SDK Config Parameters Explained, Changing Host and App Key, Interacting with the Request Queue, SDK Behavior Settings, Backoff Mechanism, Health Checks, Attribution, Custom Metrics, and 5 more
