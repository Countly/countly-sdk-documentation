---
title: "Flutter"
id: 360037944212
url: https://support.countly.com/hc/en-us/articles/360037944212-Flutter
section: "SDK Specs"
edited_at: 2026-12-02T01:37:51Z
page: ../flutter.md
---

# Flutter

This documentation is for the Countly Flutter SDK version 26.8.X. The SDK source code repository can be found [here.](https://github.com/Countly/countly-sdk-flutter-bridge)

This SDK requires Flutter 3.16 or newer and Dart 3.2 or newer.

For iOS builds, this SDK requires a minimum Deployment Target of iOS 15.0. If your app builds its plugins with Swift Package Manager, it also requires Xcode 15.0 or newer, because the package manifest of the plugin declares `swift-tools-version:5.9`.

For Android builds, this SDK requires a minimum Android version of 5.0 (API Level 21).

For Web builds, this SDK is compatible with browsers that support ECMAScript 5. Minimum versions of major internet browsers that fully support ES5 are:

| IE* | Edge | Firefox | Firefox (Android) | Opera | Opera (Mobile) | Safari | Safari (iOS) | Chrome | Chrome (Android) |
|---|---|---|---|---|---|---|---|---|---|
| 11 | 12 | 21 | 96 | 15 | 64 | 6 | 6 | 23 | 98 |

To examine the example integrations, please have a look [here.](../flutter.md#example-integrations)

The full page is [flutter.md](../flutter.md) (111 KB). Its 19 parts:

1. [Adding the SDK to the Project](adding-the-sdk-to-the-project.md) (1 KB): Android Repository
2. [SDK Integration](sdk-integration.md) (3 KB): Minimal Setup, SDK Data Storage, Web Builds
3. [SDK Logging](sdk-logging.md) (2 KB): Log Listener
4. [Crash Reporting](crash-reporting.md) (5 KB): Automatic Crash Handling, Automatic Crash Report Segmentation, Handled Exceptions, Crash Breadcrumbs
5. [Events](events.md) (5 KB): Recording Events, Timed Events
6. [Sessions](sessions.md) (3 KB): Automatic Session Tracking, Manual Sessions
7. [Content Zone](content-zone.md) (7 KB): Fine Tuning Content, Content Triggers, Display Options, Global Content Segmentation, Previewing Content
8. [View Tracking](view-tracking.md) (7 KB): Manual View Recording, Global View Segmentation
9. [Device ID Management](device-id-management.md) (4 KB): Changing the Device ID, Temporary Device ID, Clearing the Stored Device ID, Retrieving Current Device ID, Device ID Generation
10. [Push Notifications](push-notifications.md) (13 KB): Integration, Enabling Push, Removing Push and Its Dependencies, Handling Push Callbacks
11. [User Location](user-location.md) (2 KB): Set User Location, Disable Location
12. [Remote Config](remote-config.md) (10 KB): Downloading Values, Accessing Values, Clearing Stored Values, Global Download Callbacks, A/B Testing
13. [User Feedback](user-feedback.md) (7 KB): Star Rating Dialog, Feedback Widget, Consent
14. [User Profiles](user-profiles.md) (4 KB): Setting User profile values during init, Setting User profile values, Modifying custom data, Orientation Tracking
15. [Application Performance Monitoring](application-performance-monitoring.md) (5 KB): Custom Traces, Network Traces, Automatic Device Traces
16. [User Consent](user-consent.md) (4 KB): Setup During Init, Changing Consent
17. [Security and Privacy](security-and-privacy.md) (2 KB): Parameter Tampering Protection, Allowed Link Schemes, Using Proguard
18. [Other Features and Notes](other-features-and-notes.md) (32 KB, [in 22 parts](other-features-and-notes/README.md)): SDK Config Parameters Explained, Example Integrations, Setting Maximum Request Queue Size, SDK Internal Limits, Attribution, Forcing HTTP POST, Request Compression, Setting Custom Network Request Headers, and 14 more
19. [FAQ](faq.md) (1 KB): What Information is Collected by the SDK?, What Platforms are supported?
