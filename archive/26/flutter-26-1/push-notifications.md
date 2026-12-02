---
title: "Flutter (26.1) > Push Notifications"
id: 32257913509404
url: https://support.countly.com/hc/en-us/articles/32257913509404-Flutter-26-1
section: "SDK Archive"
edited_at: 2026-12-01T16:18:37Z
page: ../flutter-26-1.md
---

## Push Notifications

Countly gives you the ability to send Push Notifications to your users using your app with the Flutter SDK integration. For more information on how to best use this feature you can check [this](https://support.countly.com/hc/en-us/articles/26328315198620) article.

To make this feature work you will need to make some configurations both in your app and at your Countly server. Both platforms (Android and iOS) would need different steps to integrate Push Notification feature into your application, as explained below.

### Integration

#### Android Setup

Step 1: For FCM credentials setup please follow the instruction from [here](https://support.countly.com/hc/en-us/articles/360037754031#h_01HNF9WBDT037TDHVHRSEPEMZV).

Step 2: Make sure you have `google-services.json` from [https://firebase.google.com/](https://firebase.google.com/)

Step 3: Make sure the app package name and the `google-services.json` `package_name` matches.

Step 4: Place the `google-services.json` file inside `android/app`

Step 5: Add the following line in file `android/app/src/main/AndroidManifest.xml` inside `application` tag.

```xml
<application ...>
...
  <service android:name="ly.count.dart.countly_flutter.CountlyMessagingService">
    <intent-filter>
      <action android:name="com.google.firebase.MESSAGING_EVENT" />
    </intent-filter>
  </service>
</application>
```

Step 6: Add the following line in file `android/build.gradle`

```java
buildscript {
  dependencies {
    classpath 'com.google.gms:google-services:LATEST'
    }
}
```

You can get the latest version from [here](https://firebase.google.com/support/release-notes/android#latest_sdk_versions) and [here.](https://developers.google.com/android/guides/google-services-plugin)

Step 7: Add the following lines in file `android/app/build.gradle`. Replace `ANDROID_SDK_VERSION` with the Android SDK version that your Flutter SDK version uses, which the Flutter SDK's [CHANGELOG](https://github.com/Countly/countly-sdk-flutter-bridge/blob/master/CHANGELOG.md) lists as its underlying Android SDK version. A newer Android SDK version would replace the one the Flutter SDK was built and tested with.

```java
dependencies {
  implementation 'ly.count.android:sdk:ANDROID_SDK_VERSION'
  implementation 'com.google.firebase:firebase-messaging:LATEST'
}
// Add this at the bottom of the file
apply plugin: 'com.google.gms.google-services'
```

#### iOS Setup

First, you will need to acquire Push Notification credentials from Apple. (If you don't have them you can check [this](https://support.countly.com/hc/en-us/articles/360037753511#h_01HNF5NPFR0W8WJ1BW8WVXJ5AB) article to learn how you can do it.)

Then you would need to upload these credentials to your Countly server. You can refer to [this](https://support.countly.com/hc/en-us/articles/360037753511#h_01HNF5QRPJGG0GKMMH2SZWVK85) article for learning how you can do that.

Finally, under the Capabilities section of Xcode, enable **Push Notifications** and the **Remote notifications Background Mode** for your target.

For Swift projects you might need to make sure Bridging Header File is configured properly for each target as explained [here](https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RT9DP8543XYWP278JC). For this purpose you can find `CountlyNotificationService.h/m` file under:

```bash
Pods/Development Pods/Countly/{PROJECT_NAME}/ios/.symlinks/plugins/countly_flutter/ios/Classes/CountlyiOS/CountlyNotificationService.h/m
```

Some tips to find the files from deep hierarchy:

- You can filter the files in the navigator using a shortcut ⌥⌘J (Option-Command-J), in the filter box type "CountlyNotificationService" and it will show the related files only.
- You can find the file using the shortcut ⇧⌘O (Shift-Command-O) and then navigate to that file using the shortcut ⇧⌘J (Shift-Command-J)

You can drag and drop the file from Pod to Compile Sources.

![Flutter_iOS_Notifications.png](https://support.countly.com/hc/article_attachments/32257913506844)

### Enabling Push

First, when setting up push for the Flutter SDK, you would first select the push token mode. This would allow you to choose either test or production modes, push token mode should be set before init.

```java
// Set messaging mode for push notifications
Countly.pushTokenType(Countly.messagingMode["TEST"]);
```

When you are finally ready to initialise Countly push, you would call this:

```java
// This method will ask for permission, enables push notification and send push token to countly server.
Countly.askForNotificationPermission();
```

Also it is important to note that push notification is enabled for iOS by default, so to disable you need to call `disablePushNotifications` method:

```java
// Disable push notifications feature for iOS, by default it is enabled.
Countly.disablePushNotifications();
```

### Removing Push and Its Dependencies

Countly Flutter SDK comes with push notification capabilities embedded. For the flavor without the push notifications features (like Firebase libraries) please check [here](https://pub.dev/packages/countly_flutter_np).

### Handling Push Callbacks

To register a Push Notification callback after initializing the SDK, use the method below.

```java
Countly.onNotification((String notification) {
  print(notification);
});
```

In order to listen to notification receive and click events, Place below code in `AppDelegate.swift`

Add header files

```java
import countly_flutter
```

Add these methods:

```java
// Required for the notification event. You must call the completion handler after handling the remote notification.
func application(application: UIApplication,  didReceiveRemoteNotification userInfo: [NSObject : AnyObject],  fetchCompletionHandler completionHandler: (UIBackgroundFetchResult) -> Void) {
  CountlyFlutterPlugin.onNotification(userInfo);
  completionHandler(.newData);
}

@available(iOS 10.0, \*)
override func userNotificationCenter(_center: UNUserNotificationCenter, willPresent notification: UNNotification, withCompletionHandler completionHandler: @escaping (_ options: UNNotificationPresentationOptions) -> Void) {

  //Called when a notification is delivered to a foreground app.

  let userInfo: NSDictionary = notification.request.content.userInfo as NSDictionary
  CountlyFlutterPlugin.onNotification(userInfo as? [AnyHashable : Any])
}

@available(iOS 10.0, \*)
override func userNotificationCenter(\_ center: UNUserNotificationCenter, didReceive response: UNNotificationResponse, withCompletionHandler completionHandler: @escaping () -> Void) {

  // Called to let your app know which action was selected by the user for a given notification.
  let userInfo: NSDictionary = response.notification.request.content.userInfo as NSDictionary
  // print("\(userInfo)")
  CountlyFlutterPlugin.onNotification(userInfo as? [AnyHashable : Any])
}
```

#### Data Structure Received in Push Callbacks

Here is the example of how data will receive in push callbacks:![Screenshot_2022-06-24_at_7.04.23_PM.png](https://support.countly.com/hc/article_attachments/32257913507612) Data Received for Android platform:

```json
{
  "c.e.cc": "TR",
  "c.e.dt": "mobile",
  "Key": "value",
  "c.i": "62b59b979f05a1f5e5592036",
  "c.l": "https:\/\/www.google.com\/",
  "c.m": "https:\/\/count.ly\/images\/logos\/countly-logo-mark.png?v2",
  "c.li": "notify_icon",
  "badge": "1",
  "sound": "custom",
  "title": "title",
  "message": "Message"
}
```

Data Received for iOS platform:

```java
{
  Key = value;
  aps = {
    alert = {
      body = Message;
      subtitle = subtitle;
      title = title;
    };
    badge = 1;
    "mutable-content" = 1;
    sound = custom;
  };
  c = {
    a = "https://count.ly/images/logos/countly-logo-mark.png";
    e = {
      cc = TR;
      dt = mobile;
    };
    i = 62b5b945cabedb0870e9f217;
    l = "https://www.google.com/";
  };
}
```
