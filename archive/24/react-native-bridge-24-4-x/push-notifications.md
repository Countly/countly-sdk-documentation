---
title: "React Native (Bridge) (24.4.X) > Push Notifications"
id: 18117888262044
url: https://support.countly.com/hc/en-us/articles/18117888262044-React-Native-Bridge-24-4-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:36Z
page: ../react-native-bridge-24-4-x.md
---

## Push Notifications

Please first check our [Push Notifications documentation](https://support.count.ly/hc/en-us/articles/4405405459225-Push-Notifications) to see how you can use this feature. Since Android and iOS handles notifications differently (from how you can send them externally to how they are handled in native code), we need to provide different instructions for these two platforms.

### General Setup

Android and iOS devices require different setups to enable the push notifications. Android uses the `setPushNotificationChannelInformation`, whereas iOS uses the `setPushTokenType` method on the CountlyConfig object. Both of these methods must be called before initializing the SDK.

> [!WARNING]
> `setPushTokenType` and `setPushNotificationChannelInformation` methods require the minimum SDK version of 23.2.4.
>
> For previous versions, please use `pushTokenType` instead.

**iOS**

```javascript
// create Countly config object
const countlyConfig = new CountlyConfig("https://try.count.ly", "YOUR_APP_KEY");
// Set the token types: DEVELOPMENT, PRODUCTION or ADHOC
countlyConfig.setPushTokenType(Countly.messagingMode.DEVELOPMENT);
// Initialize the countly SDK with config.
await Countly.initWithConfig(countlyConfig);
```

**Android**

```javascript
// create Countly config object
const countlyConfig = new CountlyConfig("https://try.count.ly", "YOUR_APP_KEY");
// Method to set the push channel name and description.
countlyConfig.setPushNotificationChannelInformation("Channel Name", "Channel Description");
// Initialize the countly SDK with config.
await Countly.initWithConfig(countlyConfig);
```

When you are ready to initialize Countly Push, call `Countly.askForNotificationPermission()` after `initWithConfig`, using the method below. This method will ask for permission, and send push token to Countly server.

```
Countly.askForNotificationPermission();
```

#### Push Notification Customization

##### Notification Accent Color

> [!WARNING]
> `setPushNotificationAccentColor` requires the minimum SDK version of 23.2.4.

Currently, push notification customization is only supported for Android devices. You can only select the accent color of your notifications and provide a custom notification sound.

You can provide a color in hexadecimal color system to the CountlyConfig object with the `setPushNotificationAccentColor` method before the SDK initialization.

```javascript
// Set notification accent color
countlyConfig.setPushNotificationAccentColor("#000000");
```

##### Custom Sound

Currently custom sound feature is only available for Android.

To use a custom sound for your notifications in Android you should provide a path to your sound file and pass it as the first parameter of the `askForNotificationPermission` method.

```
// CUSTOM_SOUND_PATH is an optional parameter and currently only supported for Android.
Countly.askForNotificationPermission("CUSTOM_SOUND_PATH");
```

We will use this custom sound path to create a soundUri and set the sound of notification channel.

> [!WARNING]
> If you would like to use a custom sound in your push notifications, they must be present on the device. They cannot be linked from the Internet.

We recommend to add the custom sound file in your Android project res/raw folder. Always create a "raw" folder by right clicking on Resources (res) folder and select New -> Android Resource Directory.
Your custom sound path will be like this after adding it in res/raw folder:
"android.resource://PACKAGE_NAME/raw/NAME_OF_SOUND_WITHOUT_EXTENSION";

For more information about custom push notification sounds in Android check [this section](https://support.count.ly/hc/en-us/articles/360037754031-Android#h_01HAVQDM5TZ37DMR7CVMDRHDX6) of Android article.

### Android Setup

Step 1: For FCM credentials setup please follow the instruction from this [URL](https://support.countly.com/hc/en-us/articles/360037754031-Android#h_01HAVQDM5TN4XSRHM5NPVQ8THG)

Step 2: Make sure you have `google-services.json` from [Firebase](https://firebase.google.com/) website

Step 3: Make sure the app package name and the `google-services.json` `package_name` matches.

Step 4: Place the `google-services.json` file inside `android/app`

Step 5: Use google services latest version from [this link](https://developers.google.com/android/guides/google-services-plugin)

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

**Note:** You need to take additional steps to handle multiple messaging services. If you are using other plugins for push notifications, please follow the instructions from this URL:
[Handling multiple FCM services](https://support.countly.com/hc/en-us/articles/4412005896217)

**Additional Intent Redirection Checks**

Intent Redirection Vulnerability is an issue that lets your app allow malicious apps to access private app components or files. Google removes apps from Google Play that is susceptible to Intent Redirection Vulnerability. For Push Notifications, we are also using Intent Redirection in our SDK, so for that reason, we have also implemented additional Intent Redirection protection.

By default additional intent redirection is enabled for intent redirect security, you can disable the additional intent redirection with `disableAdditionalIntentRedirectionChecks`:

```javascript
const countlyConfig = new CountlyConfig("https://try.count.ly", "YOUR_APP_KEY");
// ...
countlyConfig.disableAdditionalIntentRedirectionChecks(); // Disable intent redirection security
await Countly.initWithConfig(countlyConfig); // Initialize the countly SDK with config.
```

If these are enabled then the SDK will enforce additional security checks. More info can be found [here](https://support.google.com/faqs/answer/9267555?hl=en).

If, for some reason, the 'activity name' does not start with the 'application package name' (for e.g if you are using Android Product/Build Flavors to create multiple apps with the same code base), then you need to provide the additional allowed class and package names for Intent Redirection manually.

You can set the allowed package and class names for Intent Redirection using this call:

```javascript
// create Countly config object
const countlyConfig = new CountlyConfig("https://try.count.ly", "YOUR_APP_KEY");
// ...
countlyConfig.configureIntentRedirectionCheck(["MainActivity"], ["com.countly.demo"]);
// configure redirection check
await Countly.initWithConfig(countlyConfig); // Initialize the countly SDK with config.
```

### iOS Setup

Push notifications are enabled by default for iOS, but if you wish to disable them, you can define the macro "COUNTLY_EXCLUDE_PUSHNOTIFICATIONS" in the project's preprocessor macros setting. The location of this setting may vary depending on the development environment you are using.

For example, in Xcode, you can define this macro by navigating to the project settings, selecting the build target, and then selecting the "Build Settings" tab. Under the "Apple LLVM - Preprocessing" section, you will find the "Preprocessor Macros" where you can add the macro "COUNTLY_EXCLUDE_PUSHNOTIFICATIONS" to the Debug and/or Release fields. This will exclude push notifications from the build.

For iOS push notification integration please follow the instructions from [here](https://support.count.ly/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS#h_01HAVHW0RQD3WBN560GAKTB77T)

For React Native you can find `CountlyNotificationService.h/m` file under `Pods/Development Pods/CountlyReactNative/CountlyNotificationService.h/m`

**Pro Tips to find the files from deep hierarchy:**

- You can filter the files in the navigator using a shortcut ⌥⌘J (Option-Command-J), in the filter box type "CountlyNotificationService" and it will show the related files only.
- You can find the file using the shortcut ⇧⌘O (Shift-Command-O) and then navigate to that file using the shortcut ⇧⌘J (Shift-Command-J)

You can drag and drop both .h and .m files from Pod to Compile Sources.

![Countly_RN_PUSH.png](https://support.countly.com/hc/article_attachments/18117913908636)

### Removing Push and Its Dependencies

Countly React Native SDK comes with embedded push notification capabilities. For the flavor without these features (like Firebase libraries), please check [here](https://www.npmjs.com/package/countly-sdk-react-native-bridge-np).

### Handling Push Callbacks

Use the method below to register a Push Notification callback after initializing the SDK.

```java
Countly.registerForNotification(function(theNotification){
  console.log(JSON.stringify(theNotification));
});
```

To listen to notifications received and the click events, add the code below in `AppDelegate.m`

Add header files

```javascript
#import "CountlyReactNative.h"
#import <UserNotifications/UserNotifications.h>
```

Add this call `[CountlyReactNative startObservingNotifications];` in `didFinishLaunchingWithOptions:` method to handle push notification receive and action callbacks when SDK is not initialized.

```objectivec
// For push notification received and action callbacks.
- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary*)launchOptions
{
  [CountlyReactNative startObservingNotifications];
}
```

Before `@end` add these methods

```objectivec
// Required for the notification event. You must call the completion handler after handling the remote notification.
- (void)application:(UIApplication *)application didReceiveRemoteNotification:(NSDictionary*)userInfo fetchCompletionHandler:(void (^)(UIBackgroundFetchResult))completionHandler
{
  [CountlyReactNative onNotification: userInfo];
  completionHandler(0);
}

// When app is killed.

- (void)userNotificationCenter:(UNUserNotificationCenter *)center didReceiveNotificationResponse:(UNNotificationResponse*)response withCompletionHandler:(void (^)(void))completionHandler{
  [CountlyReactNative onNotificationResponse: response];
  completionHandler();
}

// When app is running.

- (void)userNotificationCenter:(UNUserNotificationCenter *)center willPresentNotification:(UNNotification*)notification withCompletionHandler:(void (^)(UNNotificationPresentationOptions options))completionHandler{
  [CountlyReactNative onNotification: notification.request.content.userInfo];
  completionHandler(0);
}
```

#### Data Structure Received in Push Callbacks

Here is an example of how the data will be received in push callbacks:![002.png](https://support.countly.com/hc/article_attachments/18117888234268)

Data Received for Android Platform:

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

Data Received for iOS Platform:

```json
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
