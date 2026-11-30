---
title: "Unity (22.02.0) > Push notifications"
id: 13578391556121
url: https://support.countly.com/hc/en-us/articles/13578391556121-Unity-22-02-0
section: "SDK Archive"
edited_at: 2026-05-19T16:10:27Z
page: ../unity-22-02-0.md
---

## Push notifications

The Unity SKD uses FCM and APNs as push notification providers for Android and iOS platforms respectively, and it doesn't support the Huawei Push Kit push service.

By default, FCM and APNs dependencies are added as part of the SDK. They can be removed in case you don't need them.

Note that SDK doesn't support Deep linking, Data only push, and Rich push notifications yet. You can send text push notifications only.

### Integration

**Android**

The Countly server needs an FCM server key to send notifications through FCM.

To set it up, refer to [Android documentation](https://support.count.ly/hc/en-us/articles/360037754031-Android-SDK#getting-fcm-credentials) and follow the following steps:

1. Download google-services.json from [Firebase console.](https://console.firebase.google.com/)
2. Create google-services.xml from google-services.json. You can use an online converter [here](https://dandar3.github.io/android/google-services-json-to-xml.html).
3. Put your file google-services.xml in /Plugins/Android/Notifications/res/values (replace if necessary).

**iOS**

The Countly server needs the APNs Auth Key to send notifications. To get the APNs Auth Key and upload it to the County Server, for further information refer to [iOS Documentation.](https://support.count.ly/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS#setting-up-apns-authentication)

To set up push for iOS, follow the next two steps:

1. In Unity, go to **Player Settings.** In the **Other Settings** section, add the **"COUNTLY_ENABLE_IOS_PUSH"** symbol in **Scripting Define Symbols.![Screenshot_2020-10-27_at_4.07.16_PM.png](https://support.countly.com/hc/article_attachments/900004317706/Screenshot_2020-10-27_at_4.07.16_PM.png)**

2. After exporting the **iOS** project, open the project in **Xcode**, and add **Push Notifications** Capability. For further information regarding iOS app configuring refer to [iOS Documentation.](https://support.count.ly/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS#configuring-ios-app)

### Enabling push

By default Push Notifications are disabled. To enable push, set Notification mode other than `None` in the Configuration before SDK init call.

Example:

```
CountlyConfiguration config = new CountlyConfiguration
{
AppKey = COUNTLY_APP_KEY,
ServerUrl = COUNTLY_SERVER_URL,
EnableConsoleLogging = true,
NotificationMode = TestMode.AndroidTestToken
};
```

Here is an overview of notification modes:

- `None`- it is the default value of notification mode. This mode disables the notification feature.
- `AndroidTestToken` / `iOSTestToken`- during development build, use `AndroidTestToken` and `iOSTestToken` modes for Android and iOS platforms respectively.
- `iOSAdHocToken` - use this for distribution of iOS builds on TestFlight and AdHoc.
- `ProductionToken` - use this mode for the production builds.

### Removing push and its dependencies

By default, push dependencies are part of the SDK. You may remove them, and add them back after removing them.
Don't forget to change notification mode to `None`, after removing push notification dependencies from SDK.

**Android**

To remove FCM dependencies from the android build, go to the **Assets\Plugins\Android** folder and delete the **Notifications** folder.

To add them back after removing, re-import the Unity package.

**IOS**

The **APN's** dependencies are part of the **SDK.** To remove the **APNs** dependencies, go to the **Assets\Plugins** folder and delete the **iOS** folder. Remove the **"COUNTLY_ENABLE_IOS_PUSH"** symbol from **Scripting Define Symbols** in **Player Settings.**

To add them back after removing, re-import the Unity package and add back the **"COUNTLY_ENABLE_IOS_PUSH"** symbol.

### Customizing push messages

**Android**

To change the sound and icons of the android notifications, update the sound and icons in the folder Assets/Plugins/Android/Notifications/res.

**Note**: The Notification channel name and description can be updated through the **strings.xml** file located in the **Assets\Plugins\Android\Notifications\res\values** folder.

### Handling push callbacks

In order to listen to notification receive and click events, implement `INotificationListener` interface and its members' methods `OnNotificationClicked` and `OnNotificationReceived` into your class.

Example:

```
public class CountlyEntryPoint : MonoBehaviour, INotificationListener
{
  public void OnNotificationReceived(string message)
  {
  }

  public void OnNotificationClicked(string message, int index)
  {
  }
}
```

There are two ways to register for this class to listen to notification events.

1. You may call `AddListener(this)`on `CountlyConfiguration` object before the SDK Init call.

Example:

```
private void Awake()
{
  CountlyConfiguration config = new CountlyConfiguration
  {
  AppKey = COUNTLY_APP_KEY,
  ServerUrl = COUNTLY_SERVER_URL,
  };
  config.AddListener(this);
  Countly.Instance.Init(config);
}
```

2. If SDK has been initialized, use the following code snippet to listen to push notification events.

```
Countly.Instance.Notifications.AddListener(this);
```

To stop listening notification receive and click events, call

```
Countly.Instance.Notifications.RemoveListener(this);
```

For more information, check the sample app on [Github](http://github.com/countly/countly-sdk-unity).

### Consent

This feature requires`Push` consent. No push notifications will be received if consent is required and not given.
