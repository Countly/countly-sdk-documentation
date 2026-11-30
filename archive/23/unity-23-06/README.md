---
title: "Unity(23.06)"
id: 26399466138905
url: https://support.countly.com/hc/en-us/articles/26399466138905-Unity-23-06
section: "SDK Archive"
edited_at: 2023-12-14T11:12:29Z
page: ../unity-23-06.md
---

# Unity(23.06)

This document will guide you through the process of Countly SDK installation and it applies to version 23.06.x
You can download the latest release from [Github](https://github.com/Countly/countly-sdk-unity/releases/).

> [!NOTE]
> Click [here,](https://support.count.ly/hc/en-us/articles/360037236571-Downloading-and-Installing-SDKs#h_01H9QCP8G8GY2M2KEKK3CSKY3F)to access the documentation for older SDK versions.

The following are some of the key assumptions being considered while developing the SDK. Please take into account the following **before** integrating this SDK:

1. Scripting version is based on .NET 4.x equivalent
2. API Compatibility Level is based on .NET 4.x equivalent
3. SDK is tested on IOS, Android, Windows, UWP, Linux and Mac OSX

To look at our sample application, download the sample project from [Github repo](http://github.com/countly/countly-sdk-unity) and open the 'EntryPoint.unity' scene. 'EntryPoint.unity' located in 'Example' folder under Assest. There is also 'CountlyEntryPoint.cs' script in Example folder, and this script shows how most of the functionality can be used.

The full page is [unity-23-06.md](../unity-23-06.md) (47 KB). Its 16 parts:

1. [Adding the SDK to the project](adding-the-sdk-to-the-project.md) (1 KB)
2. [SDK Integration](sdk-integration.md) (4 KB): Minimal Setup, SDK logging / debug mode, Device ID, SDK data storage, Required app permissions, SDK notes
3. [Crash reporting](crash-reporting.md) (3 KB): Automatic crash handling, Handled exceptions, Crash breadcrumbs, Consent
4. [Events](events.md) (6 KB): Recording events, Timed events, Consent
5. [Sessions](sessions.md) (2 KB): Automatic session tracking, Consent
6. [View tracking](view-tracking.md) (2 KB): Manual view recording, Consent
7. [Device ID management](device-id-management.md) (4 KB): Device ID generation, Changing device ID, Retrieving current device ID, Consent
8. [Push notifications](push-notifications.md) (6 KB): Integration, Enabling push, Removing push and its dependencies, Customizing push messages, Handling push callbacks, Consent
9. [User location](user-location.md) (2 KB): Setting location, Disabling location, Consent
10. [Remote config](remote-config.md) (1 KB): Manual remote config, Accessing remote config values, Consent
11. [User feedback](user-feedback.md) (1 KB): Ratings, Consent
12. [User profiles](user-profiles.md) (5 KB): Setting predefined values, Setting custom values, Setting User picture, Modifying data, Consent
13. [User consent](user-consent.md) (4 KB): Setup during init, Changing consent, Feature groups
14. [Security and privacy](security-and-privacy.md) (1 KB): Parameter tamper protection
15. [Other Features](other-features.md) (5 KB): SDK Config Parameters Explained, SDK Internal Limits, Setting Event Queue Threshold, Setting Maximum Request Queue Size, Checking if the SDK has been initialized
16. [FAQ](faq.md) (2 KB): What information is collected by the SDK
