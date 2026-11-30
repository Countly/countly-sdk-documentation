---
title: "SDK Development Guide"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../sdk-development-guide.md
---

# SDK Development Guide

Would you like to develop a new SDK for Countly? Then this guide is for you. Before starting, bear in mind that there are a lot of SDKs that Countly has already developed. Please check whether the SDK you are going to develop is not already available.

The full page is [sdk-development-guide.md](../sdk-development-guide.md) (415 KB). Its 25 parts:

1. [Conventions](conventions.md) (3 KB)
2. [Integration](integration.md) (25 KB): Initialization, Init Configuration, Logging / Debug Mode
3. [SDK Storage and Requests](sdk-storage-and-requests.md) (25 KB): Making Requests, Storage, Request Queue, Event Queue, Other Storage, Recording Time of Data
4. [General SDK Structure Overview](general-sdk-structure-overview.md) (11 KB): Initialization, Multi-Instance Support, Modular Architecture, Thread Safety, Testing Requirements, Closing the SDK, Halt (Testing Only)
5. [Crash Reporting](crash-reporting.md) (17 KB): Exposed Methods, Implementation Details, General Information, Native Crashes, Networking and Params, Storage, Consent, Crash Filtering
6. [Events](events.md) (15 KB): Exposed Methods, Implementation Details, General Information, Networking and Params, Storage, Consent, Internal Events, Timed Events
7. [Device Metrics](device-metrics.md) (7 KB): Exposed Methods, Implementation Details, General Information, Networking and Params, Storage, Consent
8. [Sessions](sessions.md) (13 KB): Exposed Methods, Implementation Details, General Information, Networking and Params, Storage, Consent, Automatic Session Tracking, Manual Session Tracking, and 1 more
9. [Content Zone](content-zone.md) (24 KB): Exposed Methods, Implementation Details, Server Settings, Content Triggers, Networking and Params, Consent, Display Behavior, Links, and 3 more
10. [View Tracking](view-tracking.md) (18 KB): Exposed Methods, Implementation Details, General Information, Networking and Params, Storage, Consent, Background/Foreground View Management, Device ID Change, and 3 more
11. [Device ID Management](device-id-management.md) (16 KB): Exposed Methods, Implementation Details, General Information, Device ID State Management During Init, Changing Device ID, Retrieving the Current Device ID and Type, Offline Mode, Storage, and 1 more
12. [Push Notifications](push-notifications.md) (28 KB): Exposed Methods, Implementation Details, General Information, Push Notification Payload Structure, Displaying Notifications, Actioned Events, Action and URL Handling, Rich Push / Media Attachments, and 5 more
13. [Recording Location](recording-location.md) (14 KB): Exposed Methods, Implementation Details, General Information, Test scenarios
14. [Heatmaps](heatmaps.md) (8 KB): Exposed Methods, Implementation Details, General Information, Tracking Clicks, Tracking Scrolls, Networking and Params, Storage, Consent
15. [Remote Config](remote-config.md) (21 KB): Remote Config, A/B Testing
16. [User Feedback](user-feedback.md) (18 KB): Exposed Methods, Implementation Details, General Information, WebView Communication Protocol, Constructing WebView URL, Consent, Networking and Params, Storage
17. [User Profiles](user-profiles.md) (12 KB): Exposed Methods, General Information, Implementation Details, Consent, Networking and Params
18. [Application Performance Monitoring](application-performance-monitoring.md) (10 KB): Exposed Methods, Implementation Details, General Information, Networking and Params, Storage, Consent
19. [User Consent](user-consent.md) (15 KB): Exposed Methods, Implementation Details, General Information, Silent Consent Removal, Exposing Available Features for Consent, Networking and Params, Storage
20. [Security and Privacy](security-and-privacy.md) (4 KB): Parameter Tampering, Other Measures
21. [Other Features](other-features.md) (92 KB, [in 12 parts](other-features/README.md)): Attribution, SDK Internal Limits, Backoff Mechanism, SDK Behavior Settings, Health Checks, Connection Test, Changing the Server URL, Changing the App Key, and 4 more
22. [Platform Specifics](platform-specifics.md) (6 KB): Browser SDKs
23. [SDK Specifics](sdk-specifics.md) (7 KB): C++ SDK, Bridge SDKs
24. [Experimental](experimental.md) (2 KB): Visibility Tracking, Previous Name Recording
25. [Legacy Features](legacy-features.md) (11 KB): Star Rating (Legacy), Remote Config (Legacy)
