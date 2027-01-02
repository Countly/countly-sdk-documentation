---
title: "Unity > Push Notifications"
id: 360037813851
url: https://support.countly.com/hc/en-us/articles/360037813851-Unity
section: "SDK Specs"
edited_at: 2026-12-28T10:31:56Z
page: ../unity.md
---

## Push Notifications

The Unity SDK uses FCM and APNs as push notification providers for Android and iOS platforms respectively, and it doesn't support the Huawei Push Kit push service.

Push notifications are switched off by default. An Android build contains the FCM dependencies only after you switch push on, as described below.

Note that SDK doesn't support Deep linking, Data only push, and Rich push notifications yet. You can send text push notifications only.

### Integration

**Android**

The Countly server needs an FCM service account file to send notifications through FCM.

To set it up, refer to [Android documentation](https://support.countly.com/hc/en-us/articles/360037754031#h_01HNF9WBDTWYNW05YZ9M5X6HNN) and follow the following steps:

1. In Unity, go to **Player Settings** and open the **Android** tab. In the **Other Settings** section, add the **"COUNTLY_ENABLE_ANDROID_PUSH"** symbol in **Scripting Define Symbols**, then select **Apply**.

   ![The Android tab of the Player settings with COUNTLY_ENABLE_ANDROID_PUSH added to the Scripting Define Symbols list and the Apply button highlighted](https://support.countly.com/hc/article_attachments/32878199801500)
2. Download google-services.json from [Firebase console.](https://console.firebase.google.com/)
3. Create google-services.xml from google-services.json. You can use an online converter [here](https://dandar3.github.io/android/google-services-json-to-xml.html).
4. Put your file google-services.xml in Assets/Countly/Plugins/Android/Notifications.androidlib/res/values (replace if necessary).

On Android 13 and later, the SDK asks the user for the permission to show notifications.

> [!WARNING]
> If you update from version 24.8.2 or earlier, delete the folder Assets/Countly/Plugins/Android/Notifications.

**iOS**

The Countly server needs the APNs Auth Key to send notifications. To get the APNs Auth Key and upload it to the County Server, for further information refer to [iOS Documentation.](https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RQGBSB4VVFJMK2EB8K)

To set up push for iOS, follow the next two steps:

1. In Unity, go to **Player Settings** and open the **iOS** tab. In the **Other Settings** section, add the **"COUNTLY_ENABLE_IOS_PUSH"** symbol in **Scripting Define Symbols**, then select **Apply**.

![The iOS tab of the Player settings with COUNTLY_ENABLE_IOS_PUSH added to the Scripting Define Symbols list and the Apply button highlighted](https://support.countly.com/hc/article_attachments/32878207433500)

2. After exporting the **iOS** project, open the project in **Xcode**, and add **Push Notifications** Capability. For further information regarding iOS app configuring refer to [iOS Documentation.](https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RQD3WBN560GAKTB77T)

### Enabling Push

By default Push Notifications are disabled. To enable push, set Notification mode other than `None` in the Configuration before SDK init call.

Example:

```csharp
CountlyConfiguration configuration = new CountlyConfiguration(appKey, serverUrl)
  .SetNotificationMode(TestMode.AndroidTestToken);
```

Here is an overview of notification modes:

- `None`- it is the default value of notification mode. This mode disables the notification feature.
- `AndroidTestToken` / `iOSTestToken`- during development build, use `AndroidTestToken` and `iOSTestToken` modes for Android and iOS platforms respectively.
- `iOSAdHocToken` - use this for distribution of iOS builds on TestFlight and AdHoc.
- `ProductionToken` - use this mode for the production builds.

### Removing Push and Its Dependencies

You may remove the push dependencies, and add them back later. Don't forget to change notification mode to `None` after removing them.

**Android**

To remove the FCM dependencies from the Android build, remove the **"COUNTLY_ENABLE_ANDROID_PUSH"** symbol from **Scripting Define Symbols** in **Player Settings**.

To add them back, add the symbol again.

**IOS**

The **APN's** dependencies are part of the **SDK.** To remove the **APNs** dependencies, go to the **Assets\Countly\Plugins** folder and delete the **iOS** folder. Remove the **"COUNTLY_ENABLE_IOS_PUSH"** symbol from **Scripting Define Symbols** in **Player Settings.**

To add them back after removing, re-import the Unity package and add back the **"COUNTLY_ENABLE_IOS_PUSH"** symbol.

### Customizing Push Messages

**Android**

To change the sound and icons of the Android notifications, update the sound and icons in the folder Assets/Countly/Plugins/Android/Notifications.androidlib/res.

**Note**: The Notification channel name and description can be updated through the **strings.xml** file located in the **Assets\Countly\Plugins\Android\Notifications.androidlib\res\values** folder.

### Handling Push Callbacks

In order to listen to notification receive and click events, implement `INotificationListener` interface and its members' methods `OnNotificationClicked` and `OnNotificationReceived` into your class.

Example:

```csharp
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

1. You may call `AddNotificationListener(this)` on `CountlyConfiguration` object before the SDK Init call.

Example:

```csharp
private void Awake()
{
  CountlyConfiguration config = new CountlyConfiguration(appKey, serverUrl);
  config.AddNotificationListener(this);
  Countly.Instance.Init(config);
}
```

2. If SDK has been initialized, use the following code snippet to listen to push notification events.

```csharp
Countly.Instance.Notifications.AddListener(this);
```

To stop listening notification receive and click events, call

```csharp
Countly.Instance.Notifications.RemoveListener(this);
```

For more information, check the sample app on [GitHub](http://github.com/countly/countly-sdk-unity).

### Consent

This feature requires`Push` consent. No push notifications will be received if consent is required and not given.
