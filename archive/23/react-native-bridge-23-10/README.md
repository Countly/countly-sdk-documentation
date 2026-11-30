---
title: "React Native (Bridge) (23.10)"
id: 26451081655065
url: https://support.countly.com/hc/en-us/articles/26451081655065-React-Native-Bridge-23-10
section: "SDK Archive"
edited_at: 2026-11-03T19:15:42Z
page: ../react-native-bridge-23-10.md
---

# React Native (Bridge) (23.10)

This document will guide you through the process of Countly SDK installation and it applies to version 23.10.X
Countly is an open source SDK, you can take a look at our SDK code in the [Github repo](https://github.com/Countly/countly-sdk-react-native-bridge)

> [!NOTE]
> Click [here,](https://support.count.ly/hc/en-us/articles/360037236571-Downloading-and-Installing-SDKs#h_01H9QCP8G7F8Y2PP937KS4DQE2)to access the documentation for older SDK versions.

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

The full page is [react-native-bridge-23-10.md](../react-native-bridge-23-10.md) (63 KB). Its 17 parts:

1. [Adding the SDK to the project](adding-the-sdk-to-the-project.md) (1 KB)
2. [SDK Integration](sdk-integration.md) (2 KB): Minimal setup
3. [SDK Logging](sdk-logging.md) (1 KB)
4. [Crash reporting](crash-reporting.md) (6 KB): Automatic crash handling, Automatic crash report segmentation, Handled exceptions, Crash breadcrumbs, Native C++ Crash Reporting
5. [Events](events.md) (4 KB): Recording Events, Timed events
6. [Sessions](sessions.md) (1 KB): Automatic Session Tracking
7. [View tracking](view-tracking.md) (1 KB)
8. [Device ID management](device-id-management.md) (4 KB): Changing device ID with and without merge, Temporary Device ID, Retrieving the device id
9. [Push Notifications](push-notifications.md) (11 KB): General Setup, Android Setup, iOS Setup, Handling push callbacks
10. [User Location](user-location.md) (2 KB): Set User Location, Disable Location
11. [Remote Config](remote-config.md) (3 KB): Manual Remote Config download, Getting Remote Config values, Clearing Stored Remote Config values
12. [User Feedback](user-feedback.md) (7 KB): Ratings, Feedback Widget
13. [User Profiles](user-profiles.md) (6 KB): Setting Predefined Values, Setting Custom Values, Modifying Data
14. [Application Performance Monitoring](application-performance-monitoring.md) (4 KB): App Start Time, Custom trace, Network trace
15. [User consent](user-consent.md) (3 KB): Setup During Init, Changing Consent
16. [Security and privacy](security-and-privacy.md) (3 KB): Parameter tampering protection, Pinned Certificate (Call this method before initialization), Using Proguard
17. [Other Features and Notes](other-features-and-notes.md) (7 KB): SDK Config Parameters Explained, SDK Storage and Requests, Checking If the SDK Has Been Initialized, Attribution, Custom Metrics
