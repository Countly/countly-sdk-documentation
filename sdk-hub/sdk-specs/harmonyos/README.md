---
title: "HarmonyOS"
id: 27089854037276
url: https://support.countly.com/hc/en-us/articles/27089854037276-HarmonyOS
section: "SDK Specs"
edited_at: 2026-05-20T08:48:07Z
page: ../harmonyos.md
---

# HarmonyOS

This documentation is for the Countly HarmonyOS SDK version 26.1.X. The SDK is written in ArkTS and targets HarmonyOS NEXT using the Stage model.

The Countly HarmonyOS SDK requires HarmonyOS NEXT 5.0 or later (API level **12+**), the Stage model, and ArkTS strict mode. The SDK is shipped as a standard HarmonyOS library module and does not depend on any platform-specific UI framework beyond what the Stage model provides.

To examine the example integrations please have a look [here](../harmonyos.md#example-integration).

The full page is [harmonyos.md](../harmonyos.md) (37 KB). Its 16 parts:

1. [Adding the SDK to the Project](adding-the-sdk-to-the-project.md) (1 KB)
2. [SDK Integration](sdk-integration.md) (6 KB): Recommended: AbilityStage Initialization, Alternative: UIAbility Initialization, Lifecycle Callbacks, Required App Permissions
3. [SDK Logging](sdk-logging.md) (3 KB): Log Line Shape, Log Levels and Routing
4. [Crash Reporting](crash-reporting.md) (2 KB): Setup, Reporting Handled and Unhandled Exceptions, Worker Thread Stacks, Breadcrumbs
5. [Events](events.md) (1 KB): Recording Events, Timed Events
6. [Sessions](sessions.md) (1 KB): Automatic Sessions, Manual Sessions, Hybrid Manual Sessions
7. [View Tracking](view-tracking.md) (2 KB): Auto-Stopped Views, Manual Views, Pausing and Resuming, Global View Segmentation, Automatic View Tracking
8. [Device ID Management](device-id-management.md) (2 KB): Changing the Device ID at Runtime, Offline and Temporary ID Mode
9. [User Location](user-location.md) (1 KB)
10. [Remote Config](remote-config.md) (3 KB): A/B Testing
11. [User Profiles](user-profiles.md) (1 KB)
12. [User Consent](user-consent.md) (5 KB): Unknown Consent Mode, Stop, Halt, and In-Process Re-Init, Available Feature Names
13. [Security and Privacy](security-and-privacy.md) (1 KB)
14. [Other Features and Notes](other-features-and-notes.md) (7 KB): Multi-Instance, Custom Network Headers, Tuning Queue and Timing Limits, Session Update Interval, Event Queue Threshold, Overriding Device Metrics, Clearing the Stored Device ID, Offline Mode, and 5 more
15. [Example Integration](example-integration.md) (2 KB)
16. [FAQ](faq.md) (2 KB): Why does `initShared` return a Promise?, Will unhandled Promise rejections be captured?, How do I reset the SDK for tests?, Can I use both the shared instance and named instances at once?, What happens to queued requests if the app is killed?
