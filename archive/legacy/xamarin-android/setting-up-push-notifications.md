---
title: "Xamarin (Android) > Setting up push notifications"
id: 360037813691
url: https://support.countly.com/hc/en-us/articles/360037813691-Xamarin-Android
section: "SDK Archive"
edited_at: 2026-12-28T10:31:39Z
page: ../xamarin-android.md
---

## Setting up push notifications

> [!CAUTION]
> **Read this important notice before integrating push notifications**
>
> In order to use push notifications for Xamarin Android, you'll need to include a different version of SDK into your project. We have 3 library projects `CountlySDK..Xamarin.Android`, `CountlySDK.Messaging.Xamarin.Android` & `CountlySDK.Messaging.FCM.Xamarin.Android` for no push integration needed, GCM integration & FCM integration respectively. If you want messaging support, include second one (it also adds a dependency on "play-services-gcm") or third one (you'll need to add Firebase to your dependencies yourself).

Countly SDK versions prior to 18.04 supported only GCM notifications, while version 18.04 implements both: GCM (`SDK-messaging` dependency) and FCM integration (`SDK-messaging-fcm` dependency). We recommend switching to FCM as soon as possible. Migration is seamless since old GCM users will continue to receive your notifications even after you update SDK & server key.

To upgrade SDK from GCM to FCM, you'll need to follow these steps:

- Migrate your GCM project to Firebase if not done yet.
- Remove old GCM server key from the Countly dashboard (Applications -> Management) and add FCM server key.
- Update your app by including [Firebase SDK into it](https://firebase.google.com/docs/android/setup).
- Remove `CountlySDK.Messaging.Xamarin.Android` dependency from your app and add `CountlySDK.Messaging.FCM.Xamarin.Android` one.

### Getting GCM / FCM credentials

Countly needs server key to authenticate with GCM or FCM. In case your app is still not migrated to Firebase, please do that.

Then open [Firebase console](https://console.firebase.google.com) and open Project settings:

![](https://count.ly/images/guide/e000f22-Image2.png)

Select Cloud Messaging tab

![](https://count.ly/images/guide/c63e6ae-Image3.png)

Copy & paste either GCM key (deprecated) or FCM key (only SDK 18.04+) into your application GCM/FCM credentials upload form in the Countly dashboard, hit Validate and eventually save changes. For GCM (deprecated) you'll also need Sender ID to pass into `InitMessaging` SDK call.

![](https://count.ly/images/guide/695c0e0-IMage4.png)

### FCM integration (recommended)

Once you followed Google guide for [Adding Firebase to your project](https://docs.microsoft.com/en-us/xamarin/android/data-cloud/google-messaging/firebase-cloud-messaging), setting up Countly FCM is quite easy.

**Adding packages**

Add Nuget packages for `CountlySDK.Messaging.FCM.Xamarin.Android` and Xamarin.Firebase.Messaging.

Then add `CountlyPush.Init()` call to your `Application` subclass or main activity `onCreate()`. Here we use `Application` subclass called `App`. Don't forget that Android O and later require the use of `NotificationChannel`s. Use `CountlyPush.ChannelId` for Countly-displayed notifications:

Setting up push notifications involves a few steps that should be completed on Google Developers Console & Firebase Console, your application and Countly dashboard.

With introduction of Firebase, Google deprecated GCM in favour of Firebase Cloud Messaging. Current Countly Android SDK 17.05 will always use GCM. All subsequent versions will use Firebase instead.

In order to use GCM with projects created before Firebase release, please read section *Legacy GCM integration* below. For new projects (or if legacy integration GCM key doesn't work), please follow these steps:

```csharp
protected override void OnCreate(Bundle savedInstanceState)
{
  base.OnCreate(savedInstanceState);
  if (Build.VERSION.SdkInt >= Android.OS.BuildVersionCodes.O)
  {
    // Register the channel with the system; you can't change the importance
    // or other notification behaviors after this
    NotificationManager notificationManager =
      (NotificationManager)GetSystemService(NotificationService);
    if (notificationManager != null)
    {
      NotificationChannel channel = new NotificationChannel(CountlyPush.ChannelId, GetString(Resource.String.countly_channel_name), Android.App.NotificationImportance.Default);
channel.Description = GetString(Resource.String.countly_channel_description);                  notificationManager.CreateNotificationChannel(channel);
    }
  }
  Countly.SharedInstance()
    .SetLoggingEnabled(true)
    .Init(this, "http://try.count.ly", "APP_KEY");            CountlyPush.Init(Application, Countly.CountlyMessagingMode.Production);
}
```

Please note that in `CountlyPush.Init()` you also specify the mode of your token - test or production. It's quite handy to separate test devices from production ones by changing `CountlyMessagingMode` so you could test notifications before sending to all users.

```xml
<service android:name=".DemoFirebaseInstanceIdService">
    <intent-filter>
        <action android:name="com.google.firebase.INSTANCE_ID_EVENT" />
    </intent-filter>
</service>
```

Then create a class:

```csharp
 [Service]
public class DemoFirebaseInstanceIdService : FirebaseInstanceIdService
{
  const string TAG = "MyFirebaseIIDService";
  public override void OnTokenRefresh()
  {
    var refreshedToken = FirebaseInstanceId.Instance.Token;
    Log.Debug(TAG, "Refreshed token: " + refreshedToken);
    SendRegistrationToServer(refreshedToken);
    CountlyPush.OnTokenRefresh(FirebaseInstanceId.Instance.Token);
  }
  void SendRegistrationToServer(string token)
  {
    // Add custom implementation, as needed.
  }
}
```

This ensures that whenever the token is changed, it's sent to the Countly server.

Now we need to add notification handling code. Add another service to your `AndroidManifest.xml`:

```xml
<service android:name=".DemoFirebaseMessagingService">
    <intent-filter>
        <action android:name="com.google.firebase.MESSAGING_EVENT" />
    </intent-filter>
</service>
```

... and a class for it:

```csharp
 [Service]
public class DemoFirebaseMessagingService : FirebaseMessagingService
{
  private static string TAG = "DemoMessagingService";
  
  public override void OnMessageReceived(RemoteMessage message)
  {
    base.OnMessageReceived(message);
    Console.WriteLine(("DemoFirebaseService", "got new message: " +
                       message.Data));
    // decode message data and extract meaningful information from it: title, body, badge, etc.
    CountlyPush.IMessage countlymessage =
      CountlyPush.DecodeMessage(message.Data);
    
    if (message != null && countlymessage.Has("typ"))
    {
      // custom handling only for messages with specific "typ" keys
      countlymessage.RecordAction(this);
      return;
    }
    Intent notificationIntent = null;
    if (countlymessage.Has("anotherActivity"))
    {
      // notificationIntent = new Intent(this, AnotherActivity.class);
    }
    var result = CountlyPush.DisplayMessage(this, countlymessage,
                                            Resource.Id.Icon,
                                            notificationIntent);
    if (result == null)
    {
      Console.WriteLine(TAG, "Message wasn't sent from Countly server, so it cannot be handled by Countly SDK");
    }
    else if ((bool)result)
    {
      Console.WriteLine(TAG, "Message was handled by Countly SDK");
    }
    else
    {
      Console.WriteLine(TAG, "Message wasn't handled by Countly SDK because API level is too low for Notification support or because currentActivity is null (not enough lifecycle method calls)");
    }
  }
}
```

This class is responsible for message handling logic. Countly provides default UI for your notifications which would display a `Notification` if your app is in background or `Dialog` if it's active. It will also automatically report button clicks back to the server for Actioned metric conversion tracking. But using it or not is completely up to you. Let's have an overview of `onMessageReceived` method:

1. It calls `CountlyPush.DecodeMessage()` to decode message from Countly-specific format. This way you'll have a way to access standard fields like badge, URL or your custom data keys.
2. Then it checks if the message has `typ` custom data key and if it does, just records Actioned metric. Let's assume it's your custom notification to preload some data from remote server. Our demo app has a more in-depth scenario for this case.
3. In case a message also has `anotherActivity` custom data key, it creates a `notificationIntent` to launch activity named `AnotherActivity`. This intent is only used as default content intent for user tap on a `Notification`. For `Dialog` case it's not used.
4. Then the service calls `CountlyPush.DisplayMessage()` to perform standard Countly notification displaying logic - `Notification` if your app is in the background or not running and `Dialog` if it's in foreground. Note that this method takes an `int` resource parameter. It must be compatible with the corresponding version of Android notification small icon.

Apart from listed above, SDK also exposes methods `CountlyPush.DisplayNotification()` & `CountlyPush.DisplayDialog()` in case you only need `Notification`s and don't want `Dialog` or vice versa.

### Legacy GCM integration (deprecated)

For GCM integration (`CountlySDK.Messaging.Xamarin.Android` dependency) you'll need Sender ID. You can get one either from Firebase console (see above), or, in case you haven't yet migrated to Firebase, from [Google Developers Console](https://console.developers.google.com). Project Number below is your Sender ID. Note that this is different from the Project ID.

![](https://count.ly/images/guide/9725ef3-Image10.png)

Check that GCM (Google Cloud Messaging) service is enabled for your application:

![](https://count.ly/images/guide/3154155-IMage11.png)

As the final step, get a server token from Credentials menu of APIs & auth section:

![The server API key page of the Google Developers Console, with the key and the account covered](https://support.countly.com/hc/article_attachments/32882453442972)

Make sure you don't enter any IP address restrictions or make sure those restrictions you've entered play nice with your Countly server.

**Add extra lines in** `AndroidManifest.xml`

Make sure your application requests these permissions (replace `ly.count.android.demo.messaging` with your app package) in the apps manifest file, as shown below:

```xml
<permission android:name="ly.count.android.demo.messaging.permission.C2D_MESSAGE" android:protectionLevel="signature" />
<uses-permission android:name="ly.count.android.demo.messaging.permission.C2D_MESSAGE" />
```

Note that we use Advertising ID for device ID generation purposes in this example. If you want OpenUDID or have your own unique device ID, refer to [http://github.com/Countly/countly-sdk-android](http://github.com/Countly/countly-sdk-android) documentation for details.

And then, change the way you init Countly by adding an additional call to `initMessaging`:

```csharp
  Countly.SharedInstance().Init(this, "YOUR_SERVER", "APP_KEY", null, DeviceId.Type.AdvertisingId).InitMessaging(this, this.Class, "PROJECT_NUMBER", Countly.CountlyMessagingMode.Test);
```

Note that we use Advertising ID for device ID generation purposes in this example. If you want OpenUDID or have your own unique device ID, refer to [http://github.com/Countly/countly-sdk-android](http://github.com/Countly/countly-sdk-android) documentation for details.

And then, change the way you init Countly by adding an additional call to `initMessaging`:

```csharp
Countly.SharedInstance()
      .Init(this, "YOUR_SERVER", "APP_KEY", null, DeviceId.Type.AdvertisingId)
      .InitMessaging(this, this.Class, "PROJECT_NUMBER", Countly.CountlyMessagingMode.Test);
```

Here, starting with the line `.InitMessaging`, the first parameter is an activity which would be started when the user clicks on notification, the second parameter is its class, and `PROJECT_NUMBER` is Project Number retrieved from your Google Developers Console. The last parameter controls whether this device is recorded as a test device on the Countly server, or as a production device. This would allow you to send messages either to test (using `.TEST`) or to production (using `.PRODUCTION`) users only, so you could separate user bases in order to make initial tests.

Behind the scenes, Countly will add latest Google Play Services dependency and add some configuration options to your `AndroidManifest.xml`.

If you want to get notified whenever a new message arrives (optional step), register your `BroadcastReceiver` like this:

Create a `CustomBroadcastReceiver` class, inherit it with `BroadcastReceiver` abstract class found in `LY.Count.Android.Sdk.Messaging`. Implement the function `OnReceive`.

```csharp
public void onReceive(Context context, Intent intent) {
            var message = Intent.GetParcelableExtra(CountlyMessaging.BroadcastReceiverActionMessage);
                   }
```

Update the OnResume and OnPause methods as:

```csharp
protected void onResume()
 {
    base.onResume();

    /** Register for broadcast action if you need to be notified when Countly message received */
    messageReceiver = new CustomBroadcastReceiver();
     IntentFilter filter = new IntentFilter();
    filter.AddAction(CountlyMessaging.GetBroadcastAction(this));
    registerReceiver(messageReceiver, filter);
}

protected void onPause() 
{
    base.onPause();
    /** Don't forget to unregister receiver */
    unregisterReceiver(messageReceiver);
}
```

### Automatic message handling

Countly handles most common message handling tasks for you. For example, it generates and shows Notifications or Dialogs and tracks conversion rates automatically. In most cases you don't need to know how it works, but if you want to customize the behavior or exchange it with your own implementation, here is a more in depth explanation of what it does:

First the received notification payload is analyzed and if it's a Countly notification (has `"c"` dictionary in payload), processes it. Otherwise, or if the notification analysis says that is a `Data-only` notification (you're responsible for message processing), it does nothing.

After that it automatically makes callbacks to Countly Messaging server to calculate number of push notifications open and number of notifications with positive reactions.

Here are explanations of common usage scenarios that are handled automatically:

- Doesn't do anything except for conversions tracking if you specify that it is a `Data-only` notification in the dashboard. This effectively sets a special flag in message payload so you could process it on your own.
- It displays a `Notification` whenever a message arrives and your application is in foreground.
- It displays a `Dialog` when a new message arrives and your application is in foreground.
- It displays a `Dialog` when a new message with a action arrives (see URL, review below), and user responds to it by swiping or tapping notification.
- It displays a `Dialog` on a next application launch if user didn't respond (tapped) to a message with a action (see URL, review below) when it arrived.

A `Dialog` always has a message, but the button set displayed depends on the message type:

- For notifications without any actions (just a text message) it displays a single Cancel button;
- For notifications with a **URL** (you ask user to open a link to some blog post, for instance) it displays Cancel & Open buttons;

### Developer-overridden message handling

You can also completely disable push notification handling made by Countly SDK. To do that just add `true` to the end of your `initMessaging()` call:

```csharp
Countly.SharedInstance()
    .Init(this, "YOUR_SERVER", "APP_KEY", null, DeviceId.Type.ADVERTISING_ID)
    .InitMessaging(this, CountlyActivity.Class, "PROJECT_NUMBER", Countly.CountlyMessagingMode.TEST, true);
```

This parameter effectively disables any UI interactions and `Activity` instantiation from Countly SDK. To enable custom processing of push notifications you can either register your own `WakefulBroadcastReceiver`, or use [our example with broadcast action](http://resources.count.ly/v1.0/docs/countly-sdk-for-android#section-integrating-countly-push-into-android-app). Once you switched off default push notification UI, please make sure to call `CountlyMessaging.recordMessageOpen(id)` whenever push notification is delivered to your device and `CountlyMessaging.recordMessageAction(id, index)` whenever user positively reacted on your notification. `id` is a message id string you can get from `c.i` key of push notification payload. `index` is optional and used to identify type of action: 0 for tap on notification in drawer, 1 for first button of rich push, 2 for second one.
