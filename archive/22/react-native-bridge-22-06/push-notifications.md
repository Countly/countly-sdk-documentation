---
title: "React Native (Bridge) (22.06) > Push Notifications"
id: 17931615262745
url: https://support.countly.com/hc/en-us/articles/17931615262745-React-Native-Bridge-22-06
section: "SDK Archive"
edited_at: 2026-05-19T15:56:41Z
page: ../react-native-bridge-22-06.md
---

## Push Notifications

Please first check our [Push Notifications documentation](https://support.countly.com/hc/en-us/articles/360037270012) to see how you can use this feature. Since Android and iOS handles notifications differently (from how you can send them externally to how they are handled in native code), we need to provide different instructions for these two platforms.

### General Setup

First, when setting up Push for the React Native (Bridge) SDK, select the push token mode. This allows you to choose either, test or production modes. Note that the push token mode should be set before initialization. Use the method below.

```
// Important: call this method before init method
Countly.pushTokenType(Countly.messagingMode.DEVELOPMENT, "Channel Name", "Channel Description");
// Countly.messagingMode.DEVELOPMENT
// Countly.messagingMode.PRODUCTION
// Countly.messagingMode.ADHOC
```

When you are ready to initialize Countly Push, call `Countly.askForNotificationPermission()` after `init`, using the method below.

```
// CUSTOM_SOUND_PATH is an optional parameter and currently only support Android.
Countly.askForNotificationPermission("CUSTOM_SOUND_PATH");
// This method will ask for permission, 
// and send push token to countly server.
```

With an option parameter of custom sound path for push notifications.
We will use this custom sound path to create a soundUri and set the sound of notification channel.

We recommend to add the custom sound file in your Android project res/raw folder. Always create a "raw" folder by right clicking on Resources (res) folder and select New -> Android Resource Directory.
Your custom sound path will be like this after adding it in res/raw folder:
"android.resource://PACKAGE_NAME/raw/NAME_OF_SOUND_WITHOUT_EXTENSION";

For more information about custom push notification sounds in Android check this link:

[https://support.count.ly/hc/en-us/articles/360037754031-Android#custom-notification-sound](https://support.count.ly/hc/en-us/articles/360037754031-Android#custom-notification-sound)

> [!NOTE]
> **Supported Platforms**
>
> Currently custom sound feature is only available for Android.

> [!WARNING]
> If you would like to use a custom sound in your push notifications, they must be present on the device. They cannot be linked from the Internet.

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

**Note:** You need to do some additional steps to handle multiple messaging services. If you are using other plugins for push notifications, please follow the instructions from this URL:
[Handling multiple FCM services](https://support.countly.com/hc/en-us/articles/4412005896217)

**Additional Intent Redirection Checks**

> [!WARNING]
> This functionality is available since SDK version 22.02.2.

Intent Redirection Vulnerability is an issue that lets your app allow malicious apps to access private app components or files. Google removes apps from Google Play that is susceptible to Intent Redirection Vulnerability. For Push Notifications, we are also using Intent Redirection in our SDK, so for that reason, we have also implemented additional Intent Redirection protection.

By default additional intent redirection is enabled for intent redirect security, you can disable the additional intent redirection:

```
Countly.configureIntentRedirectionCheck([], [], false);
```

If these are enabled then the SDK will enforce additional security checks. More info can be found [here](https://support.google.com/faqs/answer/9267555?hl=en).

If, for some reason, the 'activity name' does not start with the 'application package name' (for e.g if you are using Android Product/Build Flavors to create multiple apps with the same code base), then you need to provide the additional allowed class and package names for Intent Redirection manually.

You can set the allowed package and class names for Intent Redirection using this call:

```
Countly.configureIntentRedirectionCheck(["MainActivity"], ["com.countly.demo"]);
```

### iOS Setup

Push notifications are enabled by default for iOS, but if you wish to disable them, you can define the macro "COUNTLY_EXCLUDE_PUSHNOTIFICATIONS" in the project's preprocessor macros setting. The location of this setting may vary depending on the development environment you are using.

For example, in Xcode, you can define this macro by navigating to the project settings, selecting the build target, and then selecting the "Build Settings" tab. Under the "Apple LLVM - Preprocessing" section, you will find the "Preprocessor Macros" where you can add the macro "COUNTLY_EXCLUDE_PUSHNOTIFICATIONS" to the Debug and/or Release fields. This will exclude push notifications from the build.

For iOS push notification integration please follow the instructions from [here](https://support.count.ly/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS#push-notifications)

For React Native you can find `CountlyNotificationService.h/m` file under `Pods/Development Pods/CountlyReactNative/CountlyNotificationService.h/m`

**Pro Tips to find the files from deep hierarchy:**

- You can filter the files in the navigator using a shortcut ⌥⌘J (Option-Command-J), in the filter box type "CountlyNotificationService" and it will show the related files only.
- You can find the file using the shortcut ⇧⌘O (Shift-Command-O) and then navigate to that file using the shortcut ⇧⌘J (Shift-Command-J)

You can drag and drop both .h and .m files from Pod to Compile Sources.

![Countly_RN_PUSH.png](https://support.countly.com/hc/article_attachments/27569183274908)

### Handling push callbacks

To register a Push Notification callback after initialising the SDK, use the method below.

```
Countly.registerForNotification(function(theNotification){
console.log(JSON.stringify(theNotification));
});
```

In order to listen to notifications received and the click events, add the code below in `AppDelegate.m`

Add header files

```javascript
#import "CountlyReactNative.h"
#import <UserNotifications/UserNotifications.h>
```

Add this call `[CountlyReactNative startObservingNotifications];` in `didFinishLaunchingWithOptions:` method to handle push notification receive and action callbacks when SDK is not initialized.

> [!WARNING]
> This functionality is available since SDK version 22.06.1

```javascript
// For push notification received and action callbacks.
- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary *)launchOptions
{
  [CountlyReactNative startObservingNotifications];
}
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
 "c": {
  "i": "62b5b945cabedb0870e9f217",
  "l": "https:\/\/www.google.com\/",
  "e": {
   "dt": "mobile",
   "cc": "TR"
  },
  "a": "https:\/\/count.ly\/images\/logos\/countly-logo-mark.png"
 },
 "aps": {
  "mutable-content": 1,
  "alert": {
   "title": "title",
   "subtitle": "subtitle",
   "body": "Message"
  },
  "badge": 1,
  "sound": "custom"
 },
 "Key": "value"
}
```
