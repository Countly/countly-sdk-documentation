---
title: "React Native (Bridge) (20.04) > iOS Push Notification Documentation"
id: 900003765726
url: https://support.countly.com/hc/en-us/articles/900003765726-React-Native-Bridge-20-04
section: "SDK Archive"
edited_at: 2026-05-19T16:00:54Z
page: ../react-native-bridge-20-04.md
---

## iOS Push Notification Documentation

Note: This documentation assumes, that you have created the necessary certificate and you have proper app bundle id.

STEP 1: Make sure you have proper app bundle id and team selected.

STEP 2: Add Capabilities
1. Push Notification
2. Background Mode - Remote Notifications
Go into your AwesomeProject/ios dir and open AwesomeProject.xcworkspace workspace. Select the top project “AwesomeProject” and select the “Signing & Capabilities” tab. Add 2 new Capabilities using “+” button:
Background Mode capability and tick Remote Notifications.
Push Notifications capability
