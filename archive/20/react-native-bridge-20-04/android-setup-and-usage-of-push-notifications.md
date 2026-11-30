---
title: "React Native (Bridge) (20.04) > Android Setup and Usage of Push Notifications"
id: 900003765726
url: https://support.countly.com/hc/en-us/articles/900003765726-React-Native-Bridge-20-04
section: "SDK Archive"
edited_at: 2026-05-19T16:00:54Z
page: ../react-native-bridge-20-04.md
---

## Android Setup and Usage of Push Notifications

The following setup code is required starting from version 20.4.5.

1. First thing you need to do is a FCM id and a google-services.json file. You would input that FCM id into your apps configuration in your countly dashboard. You also need to copy your google-services.json file to your android apps directory, which most likely is in "./android/app".
2. You need to add firebase dependencies to your android apps gradle file, which most likely is located in "./android/app/build.gradle", so start by opening that file.
3. Inside the dependency section add the "firebase-messaging" dependency with a call similar to "implementation 'com.google.firebase:firebase-messaging:20.1.7'"
4. At the bottom of your gradle file add this line "apply plugin: 'com.google.gms.google-services'"
5. Open you android projects gradle file, which most likely is located in "./android/build.gradle"
6. Add the following call in the dependency section "classpath 'com.google.gms:google-services:3.2.0'"
