---
title: "Flutter > Push Notifications"
id: 360037944212
url: https://support.countly.com/hc/en-us/articles/360037944212-Flutter
section: "SDK Specs"
edited_at: 2026-12-28T10:31:49Z
page: ../flutter.md
---

## Push Notifications

Countly gives you the ability to send Push Notifications to your users using your app with the Flutter SDK integration. For more information on how to best use this feature you can check [this](https://support.countly.com/hc/en-us/articles/26328315198620) article.

To make this feature work you will need to make some configurations both in your app and at your Countly server. Each platform (Android, iOS and Web) needs different steps to integrate the Push Notification feature into your application, as explained below.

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

Finally, in the **Signing & Capabilities** tab of Xcode, enable **Push Notifications** and the **Remote notifications Background Mode** for your target.

For Swift projects you might need to make sure Bridging Header File is configured properly for each target as explained [here](https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RT9DP8543XYWP278JC). For this purpose you can find the `CountlyNotificationService.h/m` files in your Flutter project under:

```bash
ios/.symlinks/plugins/countly_flutter/ios/countly_flutter/Sources/countly_flutter/countly-sdk-ios/CountlyNotificationService.h/m
```

Some tips to find the files from deep hierarchy:

- You can filter the files in the navigator using a shortcut ⌥⌘J (Option-Command-J), in the filter box type "CountlyNotificationService" and it will show the related files only.
- You can find the file using the shortcut ⇧⌘O (Shift-Command-O) and then navigate to that file using the shortcut ⇧⌘J (Shift-Command-J)

You can drag and drop the file from Pod to Compile Sources.

![CountlyNotificationService.m dragged from the countly_flutter pod to Compile Sources of the extension target](https://support.countly.com/hc/article_attachments/32878707411100)

#### Web Setup

> [!NOTE]
> Web push needs a Countly server with web push support (Countly 26.10 or later, set up in the new dashboard), and your web app must be served over HTTPS (or from `localhost` while testing).

Web push works through a service worker, a script that the browser runs in the background to receive notifications and handle clicks on them.

Step 1: Generate a VAPID key pair for your application in the push settings of your Countly dashboard, as described [here](https://support.countly.com/hc/en-us/articles/360037441932#h_01M4ZQ05CEJ26NTK6TC80Q8MXH), and copy the public key.

Step 2: Copy [countly_sw.js](https://github.com/Countly/countly-sdk-flutter-bridge/blob/master/example/web/countly_sw.js) from the example app of this SDK into the `web` folder of your app. It loads the Countly service worker of the Web SDK version that this SDK uses, so update the file when you upgrade the SDK.

Step 3: Give the public key to the SDK during initialization. If consent is required, also give the `push` consent.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.push.setVapidPublicKey("YOUR_VAPID_PUBLIC_KEY");
```

Step 4: Call `Countly.askForNotificationPermission()` from a user action, for example in the handler of a button tap. Browsers show the permission prompt only in response to a user action. The SDK subscribes the visitors who already allowed notifications again on their later visits.

You can change the web push setup with these options of `config.push`:

- `setServiceWorkerPath(String path)` - where the service worker is served from, relative to the site root (default `/countly_sw.js`).
- `setServiceWorkerScope(String scope)` - the scope that the service worker is registered under (default `/countly-push/`, so that it does not replace the `flutter_service_worker.js` of your app).
- `disableAutomaticRegistration()` - subscribe only when `askForNotificationPermission` is called, also for the visitors who already allowed notifications.
- `setSubscribeTimeout(int timeout)` - how long the SDK waits for the browser to create a push subscription, in milliseconds (default 30000).

If you serve the Web SDK script yourself with `setWebSDKUrl`, change the address in `countly_sw.js` to your copy of `countly_sw.js` of the same Web SDK version. For the browsers that support web push and their limits, see [Browser Support and Limitations](https://support.countly.com/hc/en-us/articles/360037441932#h_01M4ZQ05CG92TYHH9DAFP0DRR9).

### Enabling Push

First, when setting up push for Android and iOS, you would select the push token mode. This would allow you to choose either test or production modes, push token mode should be set before init.

```java
// Set messaging mode for push notifications
Countly.pushTokenType(Countly.messagingMode["TEST"]);
```

When you are finally ready to initialize Countly push, you would call this:

```java
// This method will ask for permission, enables push notification and send push token to countly server.
Countly.askForNotificationPermission();
```

In Android 13 and newer, this call also asks the user for the notification permission. The SDK declares the `POST_NOTIFICATIONS` permission for you. On the web, call it from a user action, as described in Web Setup.

Push notifications are enabled for iOS by default. To disable them, call the `disablePushNotifications` method. In iOS, call it before init. On the web, call it after init: it removes the push subscription of the browser, and the SDK remembers this across page loads, so only another `askForNotificationPermission` call subscribes again.

```java
// Disable push notifications (iOS: before init, Web: after init)
Countly.disablePushNotifications();
```

In iOS, the SDK sends the push token only for the users who allowed notifications. To send it for all users, for example to send silent notifications, use the config option below. The users who did not allow notifications cannot see alerts, sounds or badges, but the server counts them as reachable, which changes your push statistics:

```java
config.sendPushTokenAlways();
```

In iOS, the SDK shows the Countly push notifications that arrive while the app is in the foreground. To stop this, use:

```java
config.doNotShowAlertForNotifications();
```

In Android, the SDK shows notifications with the small icon that you set in the `com.google.firebase.messaging.default_notification_icon` meta-data of your `AndroidManifest.xml`. It also shows the large icon of a push message. A message with the same collapse key as a shown notification replaces that notification. A large icon given only by a resource name is invisible to resource shrinking, so keep it with a `tools:keep` entry for release builds, for example in `android/app/src/main/res/raw/keep.xml`:

```xml
<?xml version="1.0" encoding="utf-8"?>
<resources xmlns:tools="http://schemas.android.com/tools"
    tools:keep="@drawable/notify_icon" />
```

### Removing Push and Its Dependencies

Countly Flutter SDK comes with push notification capabilities embedded. For the flavor without the push notifications features (like Firebase libraries) please check [here](https://pub.dev/packages/countly_flutter_np).

### Handling Push Callbacks

To register a Push Notification callback after initializing the SDK, use the method below. It gets each notification once, as a JSON string. In iOS, it also gets the notifications that the user clicks. On the web, it gets the notification events of the browser.

```java
Countly.onNotification((String notification) {
  print(notification);
});
```

To react when the user clicks a notification, in the same way on every platform, use `onNotificationOpened`. It gets the clicked notification as the same JSON string, and the index of the clicked action: 0 for the notification itself, 1 and up for its buttons. A click made before you set the callback, for example the click that opened the app, is delivered once you set it.

```java
Countly.onNotificationOpened((String notification, int actionIndex) {
  print('Action $actionIndex of $notification');
});
```

In Android, the callback gets the clicks that open the app. The clicks made while the app runs need a `singleTop` launcher Activity, which Flutter creates by default.

In iOS, place the code below in `AppDelegate.swift` to listen to notification receive and click events.

Import the plugin:

```swift
import countly_flutter
```

Start observing notifications in `application(_:didFinishLaunchingWithOptions:)`, before it returns:

```swift
// For push notification received and action callbacks
CountlyFlutterPlugin.startObservingNotifications()
```

Add these methods, so that the plugin also gets the notifications when your app delegate handles them:

```swift
override func userNotificationCenter(
  _ center: UNUserNotificationCenter,
  willPresent notification: UNNotification,
  withCompletionHandler completionHandler: @escaping (_ options: UNNotificationPresentationOptions) -> Void
) {
  // Called when a notification is delivered to a foreground app.
  let userInfo: NSDictionary = notification.request.content.userInfo as NSDictionary
  CountlyFlutterPlugin.onNotification(userInfo as? [AnyHashable: Any])
}

override func userNotificationCenter(
  _ center: UNUserNotificationCenter,
  didReceive response: UNNotificationResponse,
  withCompletionHandler completionHandler: @escaping () -> Void
) {
  // Called when the user clicks a notification or one of its buttons.
  CountlyFlutterPlugin.onNotificationResponse(response)
  completionHandler()
}
```

#### Data Structure Received in Push Callbacks

Each field of the message arrives in the push callbacks under its own key:

| Field of the message | Key on Android | Key on iOS |
|---|---|---|
| Message title | `title` | `aps.alert.title` |
| Message text | `message` | `aps.alert.body` |
| Subtitle | Not sent | `aps.alert.subtitle` |
| Media URL | `c.m` | `c.a` |
| On-click URL | `c.l` | `c.l` |
| Buttons | `c.b` | `c.b` |
| Icon | `c.li` | Not sent |
| Sound file name | `sound` | `aps.sound` |
| Badge number | `badge` | `aps.badge` |
| Your own JSON | Your own keys | Your own keys |
| User properties | `c.e.<property>` | `c.e.<property>` |
| Message ID, set by Countly | `c.i` | `c.i` |

Example of the data received on Android:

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

```json
{
  "Key": "value",
  "aps": {
    "alert": {
      "body": "Message",
      "subtitle": "subtitle",
      "title": "title"
    },
    "badge": 1,
    "mutable-content": 1,
    "sound": "custom"
  },
  "c": {
    "a": "https://count.ly/images/logos/countly-logo-mark.png",
    "e": {
      "cc": "TR",
      "dt": "mobile"
    },
    "i": "62b5b945cabedb0870e9f217",
    "l": "https://www.google.com/"
  }
}
```
