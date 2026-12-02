---
title: "Windows"
id: 360037754691
url: https://support.countly.com/hc/en-us/articles/360037754691-Windows
section: "SDK Specs"
edited_at: 2026-12-01T10:09:44Z
page: ../windows.md
---

# Windows

This documentation is for the Countly Windows SDK version 26.12.X. The SDK source code repository can be found [here](https://github.com/Countly/countly-sdk-windows).

The Countly Windows SDK implements the following explicit flavors:

- .NET Standard 2.0
- .NET Framework 3.5
- .NET Framework 4.5

The SDK is distributed as two NuGet packages: `Countly`, which is the core analytics SDK, and `Countly.UI.WebView2`, which is an optional UI package that displays feedback widgets and content in desktop applications.

To examine the example integrations please have a look [here](../windows.md#example-integrations).

The full page is [windows.md](../windows.md) (74 KB). Its 17 parts:

1. [Adding the SDK to the Project](adding-the-sdk-to-the-project.md) (3 KB): Adding the UI Package
2. [SDK Integration](sdk-integration.md) (2 KB): Minimal Setup, SDK Data Storage, SDK Notes
3. [SDK Logging / Debug Mode](sdk-logging-debug-mode.md) (2 KB): Log Listener
4. [Crash Reporting](crash-reporting.md) (3 KB): Automatic Crash Handling, Handled Exceptions, Crash Breadcrumbs, Consent
5. [Events](events.md) (6 KB): Recording Events, Timed Events, Consent
6. [Sessions](sessions.md) (1 KB): Manual Sessions
7. [View Tracking](view-tracking.md) (1 KB): Manual View Recording
8. [Device ID Management](device-id-management.md) (4 KB): Device ID Generation, Setting the Device ID, Changing Device ID, Retrieving Current Device ID
9. [User Location](user-location.md) (2 KB): Setting Location, Disabling Location
10. [User Profiles](user-profiles.md) (4 KB): Setting Predefined Values, Setting Custom Values, User Property Modifiers, Setting User Picture, Saving User Details
11. [User Consent](user-consent.md) (3 KB): Setup During Init, Changing Consent
12. [Remote Config](remote-config.md) (3 KB): Downloading Values, Accessing Values, A/B Testing
13. [Feedback Widgets](feedback-widgets.md) (4 KB): Retrieving Available Widgets, Presenting a Widget, Manual Reporting, Constructing a Widget URL
14. [Content](content.md) (3 KB): Entering and Exiting the Content Zone, Refreshing and Previewing Content, Configuring Content, Content Triggers
15. [SDK Behavior Settings](sdk-behavior-settings.md) (2 KB): Providing Settings, Disabling Updates
16. [Other Features and Notes](other-features-and-notes.md) (31 KB, [in 12 parts](other-features-and-notes/README.md)): SDK Config Parameters Explained, Custom Network Request Headers, Parameter Tampering Protection, Request Compression, Interacting with the Internal Request Queue, Changing the Server URL and App Key, SDK Health Checks, Example Integrations, and 4 more
17. [FAQ](faq.md) (3 KB): What Information Is Collected by the SDK?, Is the Windows SDK Compatible With .NET MAUI?, Why Do I Not See Feedback Widgets or Content on Screen?, The request was aborted: Could not create SSL/TLS secure channel
