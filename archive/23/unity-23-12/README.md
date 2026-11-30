---
title: "Unity 23.12"
id: 15318025956508
url: https://support.countly.com/hc/en-us/articles/15318025956508-Unity-23-12
section: "SDK Archive"
edited_at: 2024-08-08T12:31:07Z
page: ../unity-23-12.md
---

# Unity 23.12

This document will guide you through the process of Countly SDK installation and it applies to version 23.12.x

You can download the latest release from [GitHub](https://github.com/Countly/countly-sdk-unity/releases/).

> [!NOTE]
> Click [here,](https://support.count.ly/hc/en-us/articles/360037236571-Downloading-and-Installing-SDKs#h_01H9QCP8G8GY2M2KEKK3CSKY3F)to access the documentation for older SDK versions.

The SDK requires the .NET profile to be at least ".NET 4.x" (".NET Framework " or ".NET Standard 2.1" are acceptable targets)

The SDK is validated against the following platforms: Android, iOS, Windows, UWP, Linux, and Mac OSX. The SDK is also validated against the following LTS versions: 2020.X, 2021.X, 2022.X, and 2023.X.

To look at our sample application, download the sample project from [GitHub repo](http://github.com/countly/countly-sdk-unity) and open the 'EntryPoint.unity' scene. 'EntryPoint.unity' located in 'Example' folder under Assets. There is also 'CountlyEntryPoint.cs' script in Example folder, and this script shows how most of the functionality can be used.

The full page is [unity-23-12.md](../unity-23-12.md) (48 KB). Its 17 parts:

1. [Adding the SDK to the Project](adding-the-sdk-to-the-project.md) (1 KB)
2. [SDK Integration](sdk-integration.md) (3 KB): Minimal Setup, SDK Data Storage, Required App Permissions, SDK Notes
3. [SDK Logging / Debug Mode](sdk-logging-debug-mode.md) (1 KB)
4. [Crash Reporting](crash-reporting.md) (3 KB): Automatic Crash Handling, Handled Exceptions, Crash Breadcrumbs, Consent
5. [Events](events.md) (6 KB): Recording Events, Timed Events, Consent
6. [Sessions](sessions.md) (2 KB): Automatic Session Tracking, Consent
7. [View Tracking](view-tracking.md) (2 KB): Manual View Recording, Consent
8. [Device ID Management](device-id-management.md) (5 KB): Retrieving Current Device ID, Changing Device ID, Device ID Generation, Consent
9. [Push Notifications](push-notifications.md) (5 KB): Integration, Enabling Push, Removing Push and Its Dependencies, Customizing Push Messages, Handling Push Callbacks, Consent
10. [User Location](user-location.md) (2 KB): Setting Location, Disabling Location, Consent
11. [Remote Config](remote-config.md) (1 KB): Manual Remote Config, Accessing Remote Config Values, Consent
12. [User Feedback](user-feedback.md) (1 KB): Ratings, Consent
13. [User Profiles](user-profiles.md) (5 KB): Setting Predefined Values, Setting Custom Values, Setting User Picture, Modifying Data, Consent
14. [User Consent](user-consent.md) (4 KB): Setup During Init, Changing Consent, Feature Groups
15. [Security and Privacy](security-and-privacy.md) (1 KB): Parameter Tamper Protection
16. [Other Features](other-features.md) (7 KB): SDK Config Parameters Explained, Custom Metrics, SDK Internal Limits, Setting Event Queue Threshold, Setting Maximum Request Queue Size, Checking If the SDK Has Been Initialized
17. [FAQ](faq.md) (2 KB): What Information is Collected by the SDK
