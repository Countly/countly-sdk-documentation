---
title: "Integrating Push Notifications > Testing Push Notifications"
id: 26328315198620
url: https://support.countly.com/hc/en-us/articles/26328315198620-Integrating-Push-Notifications
section: "Integrating Features"
edited_at: 2026-12-28T10:31:43Z
page: ../integrating-push-notifications.md
---

### Testing Push Notifications

After completing both the server-side credential upload and SDK integration, follow these steps to verify everything is working:

1. **Run your app** on a physical device (push notifications do not work on most simulators/emulators). On iOS, accept the notification permission prompt when it appears.
2. **Check the Countly Dashboard.** Navigate to **Push Notifications**. You should see at least 1 push-enabled user for your platform. This confirms that the device token was successfully sent to the Countly Server.
3. **Send a test notification.** Click **+ New Message**, select the platform, compose a message, and choose **Send to test users**. The notification should appear on your test device within seconds.
4. **Websites:** open your site over HTTPS (or on `localhost`) in a supported browser, click the button that calls `enable_push_notifications` and allow notifications. In the new dashboard, create a push with **New push**, select **Web** and send it to your test users. With `debug: true`, the browser console shows each step, including the service worker's lines marked `[SW]`.

> [!NOTE]
> **Test users** can be defined in the Countly Dashboard under **Management > Applications > Your App > Push NotificationsManage > General > Projects > Your project > Push Settings**. This allows you to send test push notifications to specific devices before targeting your full audience.
