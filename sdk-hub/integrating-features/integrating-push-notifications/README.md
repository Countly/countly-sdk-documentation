---
title: "Integrating Push Notifications"
id: 26328315198620
url: https://support.countly.com/hc/en-us/articles/26328315198620-Integrating-Push-Notifications
section: "Integrating Features"
edited_at: 2026-12-02T01:06:10Z
page: ../integrating-push-notifications.md
---

# Integrating Push Notifications

> [!NOTE]
> This integration guide includes selected snippets from the SDK spec documentation. For more detail, always check the spec documentation of your specific SDK.

Push Notifications are a great way to keep your users engaged with your application. Countly Push Notifications gives product managers, marketers, and developers a simple way to send, manage, and analyze push notifications for applications on the world's most popular platforms - iOS, Android, Huawei devices, and web browsers.

Countly relies on platform-specific push notification providers to deliver messages:

- **APN** (Apple Push Notification service) - for iOS, iPadOS, watchOS, tvOS, and macOS apps
- **FCM** (Firebase Cloud Messaging) - for Android apps with Google Play Services
- **HMS** (Huawei Mobile Services) - for Huawei devices without Google Play Services
- **Web Push** (VAPID) - for websites, delivered through the push service of each visitor's browser

This guide walks you through the complete setup - from acquiring provider credentials and uploading them to your Countly Server, to integrating the SDK in your application.

> [!NOTE]
> **Availability:** Push Notifications are available in Countly Lite, Countly Enterprise, and as an add-on in Flex. Countly Lite has limited feature and view availability. Enterprise Edition includes additional geolocations support.

To understand how you can leverage Push Notifications in your dashboard, check the guide below:

- [Push Notification Introduction](https://support.countly.com/hc/en-us/articles/26412512035484)

The full page is [integrating-push-notifications.md](../integrating-push-notifications.md) (42 KB). Its 7 parts:

1. [How Push Notifications Work](how-push-notifications-work.md) (2 KB)
2. [Server Side Setup](server-side-setup.md) (6 KB)
3. [SDK Side Setup](sdk-side-setup.md) (21 KB)
4. [Customizing Notification Sound](customizing-notification-sound.md) (7 KB)
5. [User Consent](user-consent.md) (5 KB): Separating Marketing and Informative Push Notifications
6. [Testing Push Notifications](testing-push-notifications.md) (2 KB)
7. [Troubleshooting & FAQ](troubleshooting-faq.md) (1 KB)
