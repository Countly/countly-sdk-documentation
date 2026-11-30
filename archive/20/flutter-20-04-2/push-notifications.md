---
title: "Flutter (20.04.2) > Push notifications"
id: 900005264923
url: https://support.countly.com/hc/en-us/articles/900005264923-Flutter-20-04-2
section: "SDK Archive"
edited_at: 2026-05-19T16:04:48Z
page: ../flutter-20-04-2.md
---

## Push notifications

### Android setup

Step 1: Hope you have created your flutter app, and installed countly_flutter package.

Step 2: Make sure you have `google-services.json` from [https://firebase.google.com/](https://firebase.google.com/)

Step 3: Make sure the app package name and the `google-services.json` `package_name` matches.

Step 4: Place the `google-services.json` file inside `android/app`

Step 5: Add the following line in file `android/app/src/main/AndroidManifest.xml` inside `application` tag.

```xml
<service android:name="ly.count.dart.countly_flutter.CountlyMessagingService">
    <intent-filter>
        <action android:name="com.google.firebase.MESSAGING_EVENT" />
    </intent-filter>
</service>
```

Step 7: Use the latest version from this link [https://firebase.google.com/support/release-notes/android#latest_sdk_versions](https://firebase.google.com/support/release-notes/android#latest_sdk_versions) and this link [https://developers.google.com/android/guides/google-services-plugin](https://developers.google.com/android/guides/google-services-plugin)

Step 6: Add the following line in file `android/build.gradle`

```javascript
buildscript {
    dependencies {
        classpath 'com.google.gms:google-services:4.3.2'
    }
}
```

Step 7: Add the following line in file `android/app/build.gradle`

```javascript
dependencies {
    implementation 'ly.count.android:sdk:20.04'
    implementation 'com.google.firebase:firebase-messaging:20.0.0'
}
// Add this at the bottom of the file
apply plugin: 'com.google.gms.google-services'
```

### iOS setup

For iOS push notification please follow the instruction from this URL [https://resources.count.ly/docs/countly-sdk-for-ios-and-os-x#section-push-notifications](https://resources.count.ly/docs/countly-sdk-for-ios-and-os-x#section-push-notifications)

For Flutter you can find `CountlyNotificationService.m` file under `Pods/Pods/Countly/CountlyNotificationService.m`

You can drag and drop the file from Pod to Compile Sources.

![](https://count.ly/images/guide/d38dc91-Screenshot_2019-11-12_at_2.33.24_PM.png)

### General setup

First, when setting up push for the Flutter SDK, you would first select the push token mode. This would allow you to choose either test or production modes, push token mode should be set before init.

```
// Set messaging mode for push notifications
Countly.pushTokenType(Countly.messagingMode["TEST"]);
```

> [!NOTE]
> **Minimum Countly SDK Version**
>
> This feature is only supported by the minimum SDK version 20.04.1.

You may want to listen to a callback of when a push notification is received. You would register to that like this:

```
// Set callback to receive push notifications
Countly.onNotification((String notification){
  print("The notification");
  print(notification);
});
```

When you are finally ready to initialise Countly push, you would call this:

```
// This method will ask for permission, enables push notification and send push token to countly server.;
Countly.askForNotificationPermission();
```
