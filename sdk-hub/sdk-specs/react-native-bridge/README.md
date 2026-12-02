---
title: "React Native (Bridge)"
id: 360037813231
url: https://support.countly.com/hc/en-us/articles/360037813231-React-Native-Bridge
section: "SDK Specs"
edited_at: 2026-12-02T05:24:20Z
page: ../react-native-bridge.md
---

# React Native (Bridge)

This documentation is for the Countly React Native SDK version 26.8.X. The SDK source code repository can be found [here.](https://github.com/Countly/countly-sdk-react-native-bridge/)

This is the Countly SDK for React Native applications. It features 'bridging', meaning it uses Countly Android and iOS SDKs underneath.

For this reason, Countly Android and iOS SDK system requirements are also extended to React Native SDK:

For iOS builds, this SDK requires a minimum Deployment Target of iOS 15.0, and it requires Xcode 13.0+.

For Android builds, this SDK requires a minimum Android version of 5.0 (API Level 21).

This SDK also depends on the react-native library for communicating with the native side. It supports React Native 0.65 and newer, with the New Architecture and with the old architecture.

To examine the example integrations, please have a look [here.](../react-native-bridge.md#example-integrations)

The full page is [react-native-bridge.md](../react-native-bridge.md) (93 KB). Its 18 parts:

1. [Adding the SDK to the Project](adding-the-sdk-to-the-project.md) (2 KB): Android Repository
2. [SDK Integration](sdk-integration.md) (1 KB): Minimal Setup
3. [SDK Logging](sdk-logging.md) (2 KB): Log Listener
4. [Crash Reporting](crash-reporting.md) (8 KB): Automatic Crash Handling, Automatic Crash Report Segmentation, Handled Exceptions, Crash Breadcrumbs, Native C++ Crash Reporting
5. [Events](events.md) (3 KB): Recording Events, Timed Events
6. [Sessions](sessions.md) (2 KB): Automatic Session Tracking, Manual Session Tracking
7. [Content Zone](content-zone.md) (5 KB): Fine Tuning Content, Content Triggers, Content Preview, Display Options
8. [View Tracking](view-tracking.md) (3 KB): Automatic View Tracking, Manual View Recording, Global View Segmentation
9. [Device ID Management](device-id-management.md) (5 KB): Retrieving Current Device ID, Changing Device ID, Temporary Device ID, Clearing the Stored Device ID, Device ID Generation
10. [Push Notifications](push-notifications.md) (16 KB): General Setup, Android Setup, iOS Setup, Removing Push and Its Dependencies, Handling Push Callbacks
11. [User Location](user-location.md) (2 KB): Set User Location, Disable Location
12. [Remote Config](remote-config.md) (4 KB): Manual Remote Config Download, Getting Remote Config Values, Clearing Stored Remote Config Values, Automatic Downloads and Caching, Global Download Callbacks, A/B Testing
13. [User Feedback](user-feedback.md) (6 KB): Star Rating Dialog, Feedback Widget
14. [User Profiles](user-profiles.md) (5 KB): Setting User Properties, Modifying Data
15. [Application Performance Monitoring](application-performance-monitoring.md) (5 KB): Custom Traces, Network Traces, Automatic Device Traces, App Time in Background / Foreground
16. [User Consent](user-consent.md) (4 KB): Setup During Init, Changing Consent
17. [Security and Privacy](security-and-privacy.md) (3 KB): Parameter Tampering Protection, Pinned Certificate (Call this method before initialization), Blocked Link Schemes, Using Proguard
18. [Other Features and Notes](other-features-and-notes.md) (20 KB): SDK Config Parameters Explained, Example Integrations, SDK Internal Limits, SDK Storage and Requests, Checking If the SDK Has Been Initialized, Attribution, Custom Metrics, Extended Device ID Management, and 11 more
