---
title: "Integrating Push Notifications > Customizing Notification Sound"
id: 26328315198620
url: https://support.countly.com/hc/en-us/articles/26328315198620-Integrating-Push-Notifications
section: "Integrating Features"
edited_at: 2026-12-02T01:06:10Z
page: ../integrating-push-notifications.md
---

### Customizing Notification Sound

Countly supports custom notification sounds on every platform that exposes a native sound API. The sound file must be present on the device — push payloads can reference it by name or URI, but cannot link to an audio file on the internet. The device-side setup is described below per platform; sending the sound is then done from the Countly Dashboard **Send sound** field when creating a push notification.

Web browsers always use the system's notification sound; custom sounds are not available for web push.

> [!WARNING]
> Custom sound files must ship inside the app bundle (iOS) or under the Android `res/raw` resource folder. They cannot be downloaded at notification time.

**Android**

Place the sound file in your Android project's `res/raw` folder, then build the resource URI:

```java
String soundUri = ContentResolver.SCHEME_ANDROID_RESOURCE + "://" + getApplicationContext().getPackageName() + "/" + R.raw.notif_sound;
```

Send this URI in the **Send sound** field of the Countly Dashboard when creating a push notification. This covers devices running Android with SDK version below 26.

For Android SDK 26 and above, the sound is bound to the notification channel rather than the individual notification. Provide the same URI when you create the notification channel:

```java
AudioAttributes audioAttributes = new AudioAttributes.Builder()
    .setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION)
    .setUsage(AudioAttributes.USAGE_NOTIFICATION)
    .build();

channel.setSound(soundUri, audioAttributes);
```

**iOS**

iOS handles notification sound playback natively, so the supported audio formats are dictated by iOS itself: Linear PCM, MA4 (IMA/ADPCM), µLaw, and aLaw, packaged as `aiff`, `wav`, or `caf` files. See Apple's [Preparing Custom Alert Sounds](https://developer.apple.com/library/archive/documentation/NetworkingInternet/Conceptual/RemoteNotificationsPG/SupportingNotificationsinYourApp.html) for the full list of constraints.

Add the audio file to your application target in Xcode (for example, `exampleSound.wav`), then enter the same filename in the **Send sound** field of the Countly Dashboard when creating a push notification.

Sound is also one of the permission types your app must request. When asking for notification permission with preferred types, include `UNAuthorizationOptionSound` in the authorization options:

```objectivec
UNAuthorizationOptions authorizationOptions = UNAuthorizationOptionBadge | UNAuthorizationOptionSound | UNAuthorizationOptionAlert;

[Countly.sharedInstance askForNotificationPermissionWithOptions:authorizationOptions completionHandler:^(BOOL granted, NSError *error) { /* handle result */ }];
```

**Swift**

iOS handles notification sound playback natively, so the supported audio formats are dictated by iOS itself: Linear PCM, MA4 (IMA/ADPCM), µLaw, and aLaw, packaged as `aiff`, `wav`, or `caf` files. See Apple's [Preparing Custom Alert Sounds](https://developer.apple.com/library/archive/documentation/NetworkingInternet/Conceptual/RemoteNotificationsPG/SupportingNotificationsinYourApp.html) for the full list of constraints.

Add the audio file to your application target in Xcode (for example, `exampleSound.wav`), then enter the same filename in the **Send sound** field of the Countly Dashboard when creating a push notification.

Sound is also one of the permission types your app must request. When asking for notification permission with preferred types, include `UNAuthorizationOptionSound` in the authorization options:

```objectivec
UNAuthorizationOptions authorizationOptions = UNAuthorizationOptionBadge | UNAuthorizationOptionSound | UNAuthorizationOptionAlert;

[Countly.sharedInstance askForNotificationPermissionWithOptions:authorizationOptions completionHandler:^(BOOL granted, NSError *error) { /* handle result */ }];
```

**Flutter**

On Android, place the sound file in the `android/app/src/main/res/raw` folder of your Flutter project. Then enter its resource URI, `android.resource://PACKAGE_NAME/raw/NAME_OF_SOUND_WITHOUT_EXTENSION`, in the **Send sound** field of the Countly Dashboard when creating a push notification. This covers devices with Android versions below 8.0 (API level 26).

From Android 8.0, the sound belongs to the notification channel. The Flutter SDK creates its channel with the default sound when you call `Countly.askForNotificationPermission()`, and it has no option to change that sound. Android does not change the sound of a channel that already exists. So to use your sound, create the channel with the ID `ly.count.android.sdk.CountlyPush.CHANNEL_ID` and your sound in the native Android code of your app, for example in `MainActivity`, before that call. Set the sound as shown in the Android tab above. On a device where the app already created the channel, the new sound applies only after the app is reinstalled.

For the iOS side of a Flutter app, follow the iOS tab above: add the audio file to the iOS target and enter the filename in the **Send sound** field.

**React Native**

Custom notification sound is currently supported on the Android side of React Native only. Place the sound file in your Android project's `res/raw` folder, then pass the resource URI as the first parameter of `Countly.askForNotificationPermission`:

```javascript
// CUSTOM_SOUND_PATH is an optional parameter and is currently supported only for Android.
Countly.askForNotificationPermission("android.resource://PACKAGE_NAME/raw/NAME_OF_SOUND_WITHOUT_EXTENSION");
```

The SDK uses this URI to construct the channel sound on Android SDK 26 and above. Send the same sound name in the **Send sound** field of the Countly Dashboard when creating a push notification.

For the iOS side of a React Native app, follow the iOS tab above: add the audio file to the iOS target and enter the filename in the **Send sound** field.

**Unity**

For Android, replace the default notification sound file inside `Assets/Plugins/Android/Notifications/res` in your Unity project. The notification channel name and description can be customized through the `strings.xml` file located at `Assets/Plugins/Android/Notifications/res/values`.

For iOS, add the audio file to the exported iOS project's app target in Xcode, then enter the filename in the **Send sound** field of the Countly Dashboard when creating a push notification.
