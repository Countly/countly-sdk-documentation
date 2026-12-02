---
title: "React Native (Bridge) (20.11) > Push Notifications"
id: 6505713479577
url: https://support.countly.com/hc/en-us/articles/6505713479577-React-Native-Bridge-20-11
section: "SDK Archive"
edited_at: 2026-12-01T10:10:36Z
page: ../react-native-bridge-20-11.md
---

## Push Notifications

Please first check our [Push Notifications documentation](https://support.count.ly/hc/en-us/articles/360037270012) to see how you can use this feature. Since Android and iOS handles notifications differently (from how you can send them externally to how they are handled in native code), we need to provide different instructions for these two platforms.

### General Setup

First, when setting up Push for the React Native (Bridge) SDK, select the push token mode. This allows you to choose either test or production modes. Note that the push token mode should be set before initialization. Use the method below.

```
// Important: call this method before init method
Countly.pushTokenType(Countly.messagingMode.DEVELOPMENT, "Channel Name", "Channel Description");
// Countly.messagingMode.DEVELOPMENT
// Countly.messagingMode.PRODUCTION
// Countly.messagingMode.ADHOC
```

When you are ready to initialize Countly Push, call `Countly.askForNotificationPermission()` after `init`, using the method below.

```
// Call this method any time.
Countly.askForNotificationPermission();
// This method will ask for permission, 
// and send push token to countly server.
```

### Android Setup

Step 1: For FCM credentials setup please follow the instruction from this URL [https://support.count.ly/hc/en-us/articles/360037754031-Android#getting-fcm-credentials](https://support.count.ly/hc/en-us/articles/360037754031-Android#getting-fcm-credentials).

Step 2: Make sure you have `google-services.json` from [https://firebase.google.com/](https://firebase.google.com/)

Step 3: Make sure the app package name and the `google-services.json` `package_name` matches.

Step 4: Place the `google-services.json` file inside `android/app`

Step 5: Use google services latest version from this link [https://developers.google.com/android/guides/google-services-plugin](https://developers.google.com/android/guides/google-services-plugin)

Step 6: Add the following line in the file `android/build.gradle`

```javascript
buildscript {
    dependencies {
        classpath 'com.google.gms:google-services:4.3.2'
    }
}
```

Step 7: Add the following line in file `android/app/build.gradle`

```javascript
// Add this at the bottom of the file
apply plugin: 'com.google.gms.google-services'
```

**Note:** You need to do some additional steps to handle multiple messaging services if you are using other plugins for push notifications, please follow the instructions from this URL:
[Handling multiple FCM services](https://support.count.ly/hc/en-us/articles/4412005896217)

### iOS Setup

For iOS push notification please follow the instruction from this URL [https://resources.count.ly/docs/countly-sdk-for-ios-and-os-x#section-push-notifications](https://resources.count.ly/docs/countly-sdk-for-ios-and-os-x#section-push-notifications)

For React Native you can find `CountlyNotificationService.h/m` file under `Pods/Development Pods/CountlyReactNative/CountlyNotificationService.h/m`

**Pro Tips to find the files from deep hierarchy:**

- You can filter the files in the navigator using a shortcut ⌥⌘J (Option-Command-J), in the filter box type "CountlyNotificationService" and it will show the related files only.
- You can find the file using the shortcut ⇧⌘O (Shift-Command-O) and then navigate to that file using the shortcut ⇧⌘J (Shift-Command-J)

You can drag and drop both .h and .m files from Pod to Compile Sources.

![Countly_RN_PUSH.png](https://support.countly.com/hc/article_attachments/23482600249881)

### Handling push callbacks

To register a Push Notification callback after initialising the SDK, use the method below.

```
Countly.registerForNotification(function(theNotification){
console.log(JSON.stringify(theNotification));
});
```

In order to listen to notification receive and click events, Place below code in `AppDelegate.m`

Add header files

```javascript
#import "CountlyReactNative.h"
#import <UserNotifications/UserNotifications.h>
```

Before `@end` add these method

```javascript
// Required for the notification event. You must call the completion handler after handling the remote notification.
- (void)application:(UIApplication *)application didReceiveRemoteNotification:(NSDictionary *)userInfo fetchCompletionHandler:(void (^)(UIBackgroundFetchResult))completionHandler
{
  [CountlyReactNative onNotification: userInfo];
  completionHandler(0);
}

// When app is killed.
- (void)userNotificationCenter:(UNUserNotificationCenter *)center didReceiveNotificationResponse:(UNNotificationResponse *)response withCompletionHandler:(void (^)(void))completionHandler{
  [CountlyReactNative onNotificationResponse: response];
  completionHandler();
}

// When app is running.
- (void)userNotificationCenter:(UNUserNotificationCenter *)center willPresentNotification:(UNNotification *)notification withCompletionHandler:(void (^)(UNNotificationPresentationOptions options))completionHandler{
  [CountlyReactNative onNotification: notification.request.content.userInfo];
  completionHandler(0);
}
```
