---
title: "React Native (Bridge) (25.4)"
id: 27234449361436
url: https://support.countly.com/hc/en-us/articles/27234449361436-React-Native-Bridge-25-4
section: "SDK Archive"
edited_at: 2026-11-03T19:15:26Z
page: ../react-native-bridge-25-4.md
---

# React Native (Bridge) (25.4)

This documentation is for the Countly React Native SDK version 25.4.X The SDK source code repository can be found [here.](https://github.com/Countly/countly-sdk-react-native-bridge/)

> [!NOTE]
> Click [here,](https://support.count.ly/hc/en-us/articles/360037236571-Downloading-and-Installing-SDKs#h_01H9QCP8G7F8Y2PP937KS4DQE2)to access the documentation for older SDK versions.

This is the Countly SDK for React Native applications. It features 'bridging', meaning it uses Countly Android and iOS SDKs underneath.

For this reason, Countly Android and iOS SDK system requirements are also extended to React Native SDK:

For iOS builds, this SDK requires a minimum Deployment Target iOS 10.0 (watchOS 4.0, tvOS 10.0, macOS 10.14), and it requires Xcode 13.0+.

For Android builds, this SDK requires a minimum Android version of 5.0 (API Level 21).

This SDK also depends on the react-native library for communicating with the native side. While it can possibly work with older versions, the currently supported react-native versions are 0.60.0 and up and New Architecture support for Android starts from this version.

To examine the example integrations, please have a look [here.](../react-native-bridge-25-4.md#example-integrations)

The full page is [react-native-bridge-25-4.md](../react-native-bridge-25-4.md) (70 KB). Its 18 parts:

1. [Adding the SDK to the Project](adding-the-sdk-to-the-project.md) (1 KB)
2. [SDK Integration](sdk-integration.md) (2 KB): Minimal Setup
3. [SDK Logging](sdk-logging.md) (1 KB)
4. [Crash Reporting](crash-reporting.md) (6 KB): Automatic Crash Handling, Automatic Crash Report Segmentation, Handled Exceptions, Crash Breadcrumbs, Native C++ Crash Reporting
5. [Events](events.md) (4 KB): Recording Events, Timed Events
6. [Sessions](sessions.md) (1 KB): Automatic Session Tracking
7. [Content Zone](content-zone.md) (2 KB): Fine Tuning Content
8. [View Tracking](view-tracking.md) (1 KB)
9. [Device ID Management](device-id-management.md) (4 KB): Retrieving Current Device ID, Changing Device ID, Temporary Device ID, Device ID Generation
10. [Push Notifications](push-notifications.md) (12 KB): General Setup, Android Setup, iOS Setup, Removing Push and Its Dependencies, Handling Push Callbacks
11. [User Location](user-location.md) (2 KB): Set User Location, Disable Location
12. [Remote Config](remote-config.md) (3 KB): Manual Remote Config Download, Getting Remote Config Values, Clearing Stored Remote Config Values
13. [User Feedback](user-feedback.md) (6 KB): Star Rating Dialog, Feedback Widget
14. [User Profiles](user-profiles.md) (6 KB): Setting User Properties, Modifying Data, Bulk User Data Operations
15. [Application Performance Monitoring](application-performance-monitoring.md) (5 KB): Custom Traces, Network Traces, Automatic Device Traces, App Time in Background / Foreground
16. [User Consent](user-consent.md) (3 KB): Setup During Init, Changing Consent
17. [Security and Privacy](security-and-privacy.md) (2 KB): Parameter Tampering Protection, Pinned Certificate (Call this method before initialization), Using Proguard
18. [Other Features and Notes](other-features-and-notes.md) (14 KB): TypeScript Support, New Architecture (Turbo Modules), Experimental Features, SDK Config Parameters Explained, Example Integrations, SDK Internal Limits, SDK Storage and Requests, Checking If the SDK Has Been Initialized, and 8 more
