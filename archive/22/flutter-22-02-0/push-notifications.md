---
title: "Flutter  (22.02.0) > Push notifications"
id: 15911440344601
url: https://support.countly.com/hc/en-us/articles/15911440344601-Flutter-22-02-0
section: "SDK Archive"
edited_at: 2026-05-19T16:02:47Z
page: ../flutter-22-02-0.md
---

## Push notifications

Countly Flutter SDK comes with push notification capabilities embedded. For the flavor without the push notifications features (like Firebase libraries) please check [here](https://pub.dev/packages/countly_flutter_np).

### Integration

#### Android setup

Step 1: For FCM credentials setup please follow the instruction from this URL [https://support.count.ly/hc/en-us/articles/360037754031-Android#getting-fcm-credentials](https://support.count.ly/hc/en-us/articles/360037754031-Android#getting-fcm-credentials).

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

#### iOS setup

By default push notification is enabled for iOS, to disable you need to call `disablePushNotifications` method:

```javascript
// // Disable push notifications feature for iOS, by default it is enabled.
Countly.disablePushNotifications();
```

For iOS push notification please follow the instruction from this URL [https://resources.count.ly/docs/countly-sdk-for-ios-and-os-x#section-push-notifications](https://support.count.ly/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS#push-notifications)

For Flutter you can find `CountlyNotificationService.h/m` file under `Pods/Development Pods/Countly/{PROJECT_NAME}/ios/.symlinks/plugins/countly_flutter/ios/Classes/CountlyiOS/CountlyNotificationService.h/m`

**Pro Tips to find the files from deep hierarchy:**

- You can filter the files in the navigator using a shortcut ⌥⌘J (Option-Command-J), in the filter box type "CountlyNotificationService" and it will show the related files only.
- You can find the file using the shortcut ⇧⌘O (Shift-Command-O) and then navigate to that file using the shortcut ⇧⌘J (Shift-Command-J)

You can drag and drop the file from Pod to Compile Sources.

![Flutter_iOS_Notifications.png](https://support.countly.com/hc/article_attachments/27569379246364)

### Enabling push

First, when setting up push for the Flutter SDK, you would first select the push token mode. This would allow you to choose either test or production modes, push token mode should be set before init.

```javascript
// Set messaging mode for push notifications
Countly.pushTokenType(Countly.messagingMode["TEST"]);
```

When you are finally ready to initialise Countly push, you would call this:

```javascript
// This method will ask for permission, enables push notification and send push token to countly server.
Countly.askForNotificationPermission();
```

### Handling push callbacks

To register a Push Notification callback after initializing the SDK, use the method below.

```
Countly.onNotification((String notification) {
   print(notification);
});
```

In order to listen to notification receive and click events, Place below code in `AppDelegate.swift`

Add header files

```javascript
import countly_flutter
```

Add these methods:

```javascript
// Required for the notification event. You must call the completion handler after handling the remote notification.
func application(application: UIApplication,  didReceiveRemoteNotification userInfo: [NSObject : AnyObject],  fetchCompletionHandler completionHandler: (UIBackgroundFetchResult) -> Void) {
    CountlyFlutterPlugin.onNotification(userInfo);
    completionHandler(.newData);

}

@available(iOS 10.0, \*)
override func userNotificationCenter(_ center: UNUserNotificationCenter, willPresent notification: UNNotification, withCompletionHandler completionHandler: @escaping (_ options: UNNotificationPresentationOptions) -> Void) {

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

Here is the example of how data will receive in push callbacks:![Screenshot_2022-06-24_at_7.04.23_PM.png](https://support.countly.com/hc/article_attachments/7830011337369/Screenshot_2022-06-24_at_7.04.23_PM.png)

Data Received for Android platform:

```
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

```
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
