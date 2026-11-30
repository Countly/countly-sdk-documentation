---
title: "Flutter (23.6)"
id: 22712581413273
url: https://support.countly.com/hc/en-us/articles/22712581413273-Flutter-23-6
section: "SDK Archive"
edited_at: 2023-09-07T08:37:01Z
page: ../flutter-23-6.md
---

# Flutter (23.6)

This document will guide you through the process of Countly SDK installation and it applies to version 23.6.0

> [!NOTE]
> Click [here,](https://support.count.ly/hc/en-us/articles/360037236571-Downloading-and-Installing-SDKs#flutter-sdk)to access the documentation for older SDK versions.

This document includes the necessary information for integrating Countly Flutter SDK in your application. Flutter SDK requires Android and iOS SDKs, hence all the features and limitations regarding those platforms also apply to Countly Flutter SDK.

Countly is an open source SDK, you can take a look at our SDK code in the [Github repo](https://github.com/Countly/countly-sdk-flutter-bridge)

**Supported Platforms:** Countly SDK supports iOS and Android.

Below you can see steps to download a Flutter example application:

```bash
git clone https://github.com/Countly/countly-sdk-flutter-bridge.git
cd countly-sdk-flutter-bridge/example
flutter pub get
flutter run
```

This example application has all the methods mentioned in this documentation. It is a great way of understanding how different methods work, like events, custom user profiles and views.

The full page is [flutter-23-6.md](../flutter-23-6.md) (64 KB). Its 16 parts:

1. [Adding the SDK to the project](adding-the-sdk-to-the-project.md) (1 KB)
2. [SDK Integration](sdk-integration.md) (3 KB): Minimal setup, Enable logging, Device ID, SDK data storage
3. [Crash reporting](crash-reporting.md) (4 KB): Automatic crash handling, Automatic crash report segmentation, Handled exceptions, Crash breadcrumbs
4. [Events](events.md) (5 KB): Recording events, Timed events
5. [Sessions](sessions.md) (2 KB): Automatic session tracking, Manual sessions
6. [View tracking](view-tracking.md) (1 KB): Manual view recording
7. [Device ID management](device-id-management.md) (3 KB): Device ID generation, Changing the Device ID, Temporary Device ID, Retrieving current device ID
8. [Push notifications](push-notifications.md) (7 KB): Integration, Enabling push, Handling push callbacks
9. [User Location](user-location.md) (2 KB): Set User Location, Disable Location
10. [Remote Config](remote-config.md) (8 KB): Manually Downloading Remote Config, Getting Stored Remote Config Values, Enrolling and Exiting A/B tests, Automatic Remote Config Triggers, Clearing Stored Values, Global Download Callbacks, Caching Remote Config Values
11. [User feedback](user-feedback.md) (7 KB): Ratings, Feedback Widget
12. [User Profiles](user-profiles.md) (3 KB): Setting User profile values during init, Setting User profile values, Modifying custom data
13. [Application Performance Monitoring](application-performance-monitoring.md) (3 KB): App Start Time, Custom trace, Network trace
14. [User consent](user-consent.md) (3 KB): Setup During Init, Changing Consent
15. [Security and privacy](security-and-privacy.md) (3 KB): Parameter tampering protection, Using Proguard
16. [Other Features and Notes](other-features-and-notes.md) (12 KB): SDK Config Parameters Explained, Setting Maximum Request Queue Size, Attribution, Forcing HTTP POST, Interacting with the internal request queue, Setting an event queue threshold, Checking if the SDK has been initialized, A/B Testing Variant Information
