---
title: "A Deeper Look at SDK Concepts > Setting Custom User Metrics"
id: 9290669873305
url: https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts
section: "Advanced"
edited_at: 2026-12-01T16:19:35Z
page: ../a-deeper-look-at-sdk-concepts.md
---

## Setting Custom User Metrics

User metrics are sent when starting a session or requesting remote config. Some SDKs expose functionality to override the SDK set metric values or provide custom ones.

Not all keys are used by all SDKs. Here is a list of metric keys used by Countly:

- **_os**- The name of the platform/operating system.
- **_os_version**- Version of platform/operating system.
- **_app_version**- sets the application version. For some platforms, this is retrieved from the app configuration.
- **_device**- Device model name.
- **_device_type**- sets what kind of device is using the app. The potential values are: "console," "mobile," "tablet," "smart tv," "wearable," "embedded," "desktop".
- **_resolution**- The screen resolution of the device.
- **_density**- Screen density of the device.
- **_locale**- Locale or language of the device in ISO format.
- **_store**- (Mobile SDK) A source where the user came from.
- **_carrier**- (Mobile SDK) Carrier or operator used for connection.
- **_has_watch**- (iOS SDK).
- **_installed_watch_app**- (iOS SDK).
- **_browser**- (Web SDK) Browser name.
- **_browser_version**- (Web SDK) Browser version.
- **_ua**- (Web SDK) User agent String.
