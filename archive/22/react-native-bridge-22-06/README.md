---
title: "React Native (Bridge) (22.06)"
id: 17931615262745
url: https://support.countly.com/hc/en-us/articles/17931615262745-React-Native-Bridge-22-06
section: "SDK Archive"
edited_at: 2026-05-19T15:56:41Z
page: ../react-native-bridge-22-06.md
---

# React Native (Bridge) (22.06)

This document will guide you through the process of Countly SDK installation and it applies to version 22.06.X
Countly is an open source SDK, you can take a look at our SDK code in the [Github repo](https://github.com/Countly/countly-sdk-react-native-bridge)

> [!NOTE]
> Click [here,](https://support.count.ly/hc/en-us/articles/360037236571-Downloading-and-Installing-SDKs#react-native-sdk)to access the documentation for older SDK versions.

This is the Countly SDK for React Native applications. It features bridging, meaning it includes all the functionalities that Android and iOS SDKs provide rather than having those functionalities as React Native code.

**Supported Platforms:** Countly SDK supports iOS and Android.

You can take a look at our sample application in the [Github repo](https://github.com/Countly/countly-sdk-react-native-bridge/tree/master/example). It shows, how most of the functionalities can be used.

The full page is [react-native-bridge-22-06.md](../react-native-bridge-22-06.md) (55 KB). Its 15 parts:

1. [Adding the SDK to the project](adding-the-sdk-to-the-project.md) (2 KB)
2. [SDK Integration](sdk-integration.md) (2 KB): Minimal setup, Enable logging, Device ID, SDK data storage
3. [Crash reporting](crash-reporting.md) (6 KB): Automatic crash handling, Automatic crash report segmentation, Handled exceptions, Crash breadcrumbs, Native C++ Crash Reporting
4. [Events](events.md) (4 KB): Timed events
5. [View tracking](view-tracking.md) (1 KB)
6. [Device ID management](device-id-management.md) (3 KB): Changing device ID with and without merge, Temporary Device ID, Retrieving the device id
7. [Push Notifications](push-notifications.md) (10 KB): General Setup, Android Setup, iOS Setup, Handling push callbacks
8. [User Location](user-location.md) (2 KB): Set User Location, Disable Location
9. [Remote Config](remote-config.md) (3 KB): Manual Remote Config download, Getting Remote Config values, Clearing Stored Remote Config values
10. [User Feedback](user-feedback.md) (4 KB): Ratings, Feedback Widget
11. [User Profiles](user-profiles.md) (6 KB): Setting Predefined Values, Setting Custom Values, Modifying Data
12. [Application Performance Monitoring](application-performance-monitoring.md) (4 KB): App Start Time, Custom trace, Network trace
13. [User consent](user-consent.md) (4 KB)
14. [Security and privacy](security-and-privacy.md) (2 KB): Parameter tampering protection, Pinned Certificate (Call this method before initialization)
15. [Other features](other-features.md) (6 KB): Custom Metrics, Attribution analytics & install campaigns, Forcing HTTP POST, Checking if init has been called, Checking if onStart has been called, Interacting with the internal request queue, Setting an event queue threshold
