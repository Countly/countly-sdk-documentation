---
title: "Integrating Push Notifications > How Push Notifications Work"
id: 26328315198620
url: https://support.countly.com/hc/en-us/articles/26328315198620-Integrating-Push-Notifications
section: "Integrating Features"
edited_at: 2026-12-02T01:06:10Z
page: ../integrating-push-notifications.md
---

### How Push Notifications Work

When a user opens your app for the first time, the Countly SDK automatically retrieves a **device token** from the respective push notification provider (Firebase or Huawei Push Kit for Android, APN for iOS) and sends it to your Countly Server for storage. A token is unique to a device, meaning it identifies that particular device.

On websites, the Web SDK creates a push subscription (the web equivalent of a device token) once the visitor allows notifications, and sends it to your Countly Server the same way.

The high-level flow is:

1. **Your App (SDK)** - retrieves a device token from the provider on first launch.
2. **APN / FCM / HMS** - issues the token to the device.
3. **Countly Server** - stores the token and uses your uploaded credentials to send notification payloads.
4. **APN / FCM / HMS** - delivers the notification to the user's device.

> [!NOTE]
> Token retrieval and submission to the Countly Server are handled **automatically** by the Countly SDK. You won't need to worry about this process once you have integrated the Countly SDK properly as shown in the steps below. On websites, your page asks the visitor for permission once, from a click; the Web SDK handles everything after that, including visitors who allowed notifications on an earlier visit.

Select your provider:

FCM

APN

HMS

Web Push
