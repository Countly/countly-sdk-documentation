---
title: "Xamarin (Android) > Additional SDK features"
id: 360037813691
url: https://support.countly.com/hc/en-us/articles/360037813691-Xamarin-Android
section: "SDK Archive"
edited_at: 2026-05-19T10:46:19Z
page: ../xamarin-android.md
---

## Additional SDK features

### Testing

You've probably noticed that we used `Countly.CountlyMessagingMode.TEST` in our example. That is because we're building the application for testing purposes for now. Countly separates users who run apps built for test and for release. This way you'll be able to test messages before sending them to all your users. When you're releasing the app, please use `Countly.CountlyMessagingMode.PRODUCTION`.

### Push Notifications localization

While push notification messages in Countly Messaging are properly localized, you can also localize the way notifications are displayed. By default, Countly uses your application name for a title of notification alert and the English word "Open" for the alert button name. If you want to customize it, pass an array of `String`s, where the button name is the first value, to `initMessaging` call:

```csharp
String[] pushLocalizationArray = new String[]{"Open"};
Countly.SharedInstance()
    .Init(this, "YOUR_SERVER", "APP_KEY", null, DeviceId.Type.AdvertisingId)
    .InitMessaging(this, CountlyActivity.Class, "PROJECT_ID", Countly.CountlyMessagingMode.Test, pushLocalizationArray);
```

### Geolocation-aware notifications (Countly Enterprise only)

You can send notifications to users located at predefined locations. By default, Countly uses geoip database in order to bind your app users to their location. But if your app has access to better location data, you can submit it to the server:

```java
double latitude = 12;
double longitude = 22;

Countly.SharedInstance().SetLocation(latitude, longitude);
```

### View tracking

View tracking is a means to report every screen view to Countly dashboard. In order to enable automatic view tracking, call:

```java
Countly.SharedInstance().SetViewTracking(true);
```

> [!WARNING]
> Short view names available after version 17.09

t is possible to use short view names which will use the simple activity name. That would look like "activityname". To use this functionality, call this before calling init:

```csharp
Countly.SharedInstance().SetAutoTrackingUseShortName(true);
```

Also you can track custom views with following code snippet:

```java
Countly.SharedInstance().RecordView("View name");
```

To review the resulting data, open the dashboard and go to `Analytics > Views`. For more information on how to use view tracking data to it's fullest potential, look for more information [here](http://resources.count.ly/docs/view-analytics).

![](https://count.ly/images/guide/1059a04-3.PNG)

### Receiving and showing badge number from push notifications

> [!NOTE]
> **Minimum Countly Server Version**
>
> This feature is supported only on servers with the minimum version 16.12.2.

While showing badges isn't supported natively by Android, there are some devices and launchers that support it. Therefore you may want to implement such a feature in your app but not that not all devices will support badges.

While creating a new message in the messaging overview and preparing it's content, there is a optional option called "Add iOS badge". You can use that to send badges also to Android devices.

![](https://count.ly/images/guide/5fbc4a2-Ekran_Resmi_2017-01-27_07.15.34.png)

In order to receive this badge number in your application, you have to subscribe to the broadcasts about received messages. There, you are informed about all received push notifications using Message and bundle. The badge number is sent with the key "badge". You can use that to extract the badge number from the received bundle and then use it to display badge numbers with your implementation of choice.

In the below example we will use a badge library called CountlySDK.Badge.Xamarin.Android, which is used to show badges on Android. Find the [CountlySDK.Badge.Xamarin.Android](https://www.nuget.org/packages/CountlySDK.Badge.Xamarin.Android/) NuGet package and include it in your project.

**CountlySDK.Badge.Xamarin.Android**:

```text
Install-Package CountlySDK.Badge.Xamarin.Android -Version 1.0.1
```

Create a CustomBroadcastReceiver class, inherit it with BroadcastReciever abstract class found in LY.Count.Android.Sdk.Messaging. Implement the function OnReceive.

```csharp
public void onReceive(Context context, Intent intent) {
        Message message = intent.getParcelableExtra(CountlyMessaging.BROADCAST_RECEIVER_ACTION_MESSAGE);
        Log.i("CountlyActivity", "Got a message with data: " + message.getData());

        //Badge related things
        Bundle data = message.getData();
        String badgeString = data.getString("badge");
        try {
            Int32.TryParse(badgeString,out int badgeCount);

            bool succeded = ShortcutBadger.ApplyCount(this, badgeCount);
            if(!succeded) {
                Toast.MakeText(this, "Unable to put badge", ToastLength.Short);
            }
        } catch (NumberFormatException exception) {
            Toast.MakeText(getApplicationContext(), "Unable to parse given badge number", ToastLength.Short);
        }
    }
```

### Checking if init has been called

In case you want to check if init has been called, you can just use the following function:

```csharp
var value = Countly.SharedInstance().IsInitialized();
```

### Checking if onStart has been called

For some applications there might a use case where the developer would like to check if the Countly sdk`onStart` function has been called. For that they can use the following call:

```csharp
var value = Countly.SharedInstance().HasBeenCalledOnStart;
```

### Ignoring app crawlers

Sometimes server data might be polluted with app crawlers which are not real users, and you would like to ignore them. Starting from the 17.05 release it's possible to do that filtering on the app level. The current version does that using device names. Internally the Countly sdk has a list for crawler device names, if a device name matches one from that list, no information is sent to the server. At the moment that list has only one entry: "Calypso AppCrawler". In the future we might add more crawler device names if such are reported. If you have encountered a crawler that is not in that list, but you would like to ignore, you can add it to your sdk list yourself by calling `addAppCrawlerName`. Currently by default the sdk is ignoring crawlers, if you would like to change that, use `ifShouldIgnoreCrawlers`. If you want to check if the current device was detected as a crawler, use `isDeviceAppCrawler`. Detection is done in the init function, so you would have to add the crawler names before that and do the check after that.

```csharp
//set that the sdk should ignore app crawlers
var value = Countly.SharedInstance().IfShouldIgnoreCrawlers;

//set that the sdk should not ignore app crawlers
var value = Countly.SharedInstance().IfShouldIgnoreCrawlers;

//add another app crawler device name to ignore
Countly.SharedInstance().AddAppCrawlerName("App crawler");

//returns true if this device is detected as a app crawler and false otherwise
var value = Countly.SharedInstance().IsDeviceAppCrawler();
```
