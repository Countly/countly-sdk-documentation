---
title: "React Native (Bridge) (23.8.X)"
id: 25329719573017
url: https://support.countly.com/hc/en-us/articles/25329719573017-React-Native-Bridge-23-8-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:43Z
page: ../react-native-bridge-23-8-x.md
---

# React Native (Bridge) (23.8.X)

This document will guide you through the process of Countly SDK installation and it applies to version 23.8.X
Countly is an open source SDK, you can take a look at our SDK code in the [Github repo](https://github.com/Countly/countly-sdk-react-native-bridge)

> [!NOTE]
> Click [here,](https://support.count.ly/hc/en-us/articles/360037236571-Downloading-and-Installing-SDKs#react-native-sdk)to access the documentation for older SDK versions.

This is the Countly SDK for React Native applications. It features bridging, meaning it includes all the functionalities that Android and iOS SDKs provide rather than having those functionalities as React Native code.

**Supported Platforms:** This SDK supports iOS and Android platforms.

You can take a look at our example application in [this Github repo](https://github.com/Countly/countly-sdk-rnb-example.git). It shows, how the majority of the SDK functionality can be used. After you have cloned the repo, run the following commands from the root folder:

```bash
npm install                         # Install dependencies
cd ios                              # Move to ios directory
pod install                         # Download and install pods

cd ../                              # Move to parent directory
react-native run-android # OR       # Run the android project
react-native run-ios                # Run the iOS project
```

The full page is [react-native-bridge-23-8-x.md](../react-native-bridge-23-8-x.md) (62 KB). Its 16 parts:

1. [Adding the SDK to the project](adding-the-sdk-to-the-project.md) (1 KB)
2. [SDK Integration](sdk-integration.md) (2 KB): Minimal setup
3. [SDK logging](sdk-logging.md) (1 KB)
4. [Crash reporting](crash-reporting.md) (6 KB): Automatic crash handling, Automatic crash report segmentation, Handled exceptions, Crash breadcrumbs, Native C++ Crash Reporting
5. [Events](events.md) (4 KB): Recording Events, Timed events
6. [View tracking](view-tracking.md) (1 KB)
7. [Device ID management](device-id-management.md) (4 KB): Changing device ID with and without merge, Temporary Device ID, Retrieving the device id
8. [Push Notifications](push-notifications.md) (11 KB): General Setup, Android Setup, iOS Setup, Handling push callbacks
9. [User Location](user-location.md) (2 KB): Set User Location, Disable Location
10. [Remote Config](remote-config.md) (3 KB): Manual Remote Config download, Getting Remote Config values, Clearing Stored Remote Config values
11. [User Feedback](user-feedback.md) (7 KB): Ratings, Feedback Widget
12. [User Profiles](user-profiles.md) (6 KB): Setting Predefined Values, Setting Custom Values, Modifying Data
13. [Application Performance Monitoring](application-performance-monitoring.md) (4 KB): App Start Time, Custom trace, Network trace
14. [User consent](user-consent.md) (3 KB): Setup During Init, Changing Consent
15. [Security and privacy](security-and-privacy.md) (3 KB): Parameter tampering protection, Pinned Certificate (Call this method before initialization), Using Proguard
16. [Other Features and Notes](other-features-and-notes.md) (7 KB): SDK Config Parameters Explained, SDK Storage and Requests, Checking If the SDK Has Been Initialized, Attribution, Custom Metrics
