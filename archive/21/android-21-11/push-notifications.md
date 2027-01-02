---
title: "Android (21.11) > Push notifications"
id: 11104063417241
url: https://support.countly.com/hc/en-us/articles/11104063417241-Android-21-11
section: "SDK Archive"
edited_at: 2026-12-28T10:31:23Z
page: ../android-21-11.md
---

## Push notifications

Countly supports FCM (Firebase Cloud Messaging) and Huawei Push Kit as push notification service providers. The SDK doesn't have any direct dependencies on FCM or HMS libraries and uses reflection instead, so **it's up to application developers to ensure correct dependencies are present** (please refer to our [Demo app build.gradle](https://github.com/Countly/countly-sdk-android/blob/master/app/build.gradle) for a reference).

By default Countly SDK uses FCM as push notification provider. If FCM is not present in the system, Countly would try to get HMS token instead. It's possible to alter this behaviour by supplying HMS as a preferred provider:

```
CountlyPush.init(this, 
    Countly.CountlyMessagingMode.PRODUCTION, 
    Countly.CountlyMessagingProvider.HMS)
```

### General SDK initialisation

To have the best experience with push notifications, the SDK should be initialised in the your Application subclass' "onCreate" method. Don't forget that Android O and later models require the use of `NotificationChannel`s. Use `CountlyPush.CHANNEL_ID` for Countly-displayed notifications:

```java
public class App extends Application {

    @Override
    public void onCreate() {
        super.onCreate();

        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {

            // Register the channel with the system; you can't change the importance
            // or other notification behaviors after this
            NotificationManager notificationManager = (NotificationManager) getSystemService(NOTIFICATION_SERVICE);
            if (notificationManager != null) {
                // Create the NotificationChannel
                NotificationChannel channel = new NotificationChannel(CountlyPush.CHANNEL_ID, getString(R.string.countly_hannel_name), NotificationManager.IMPORTANCE_DEFAULT);
                channel.setDescription(getString(R.string.countly_channel_description));
                notificationManager.createNotificationChannel(channel);
            }
        }

        Countly.sharedInstance()
                .setLoggingEnabled(true)
                .init(this, "http://try.count.ly", "APP_KEY");

        CountlyPush.init(this, Countly.CountlyMessagingMode.PRODUCTION);

        FirebaseInstanceId.getInstance().getInstanceId()
                .addOnCompleteListener(new OnCompleteListener<InstanceIdResult>() {
                    @Override
                    public void onComplete(@NonNull Task<InstanceIdResult> task) {
                        if (!task.isSuccessful()) {
                            Log.w(TAG, "getInstanceId failed", task.getException());
                            return;
                        }

                        // Get new Instance ID token
                        String token = task.getResult().getToken();
                        CountlyPush.onTokenRefresh(token);
                    }
                });
    }
}
```

Please note second parameter in `CountlyPush.init()` call, it defines whether a particular device would be handled as a test setup or a production one. It's quite handy to separate test devices from production ones by changing `CountlyMessagingMode`, so you could test your notifications before sending them to all your users.

You should add this permision entry into your app manifest:

```
<uses-permission android:name="${applicationId}.CountlyPush.BROADCAST_PERMISSION" />
```

Please follow provider-specific instructions for Firebase and / or Huawei PushKit below.

### Firebase

#### Getting FCM credentials

In order to be able to send notifications through FCM, Countly server needs a FCM server key. In order to get one, open Project settings in [Firebase console](https://console.firebase.google.com):

![](https://count.ly/images/guide/57c5e32-Screenshot_2018-04-21_17.20.16.png)

Select Cloud Messaging tab

![The Cloud Messaging tab of the Firebase project settings, with the server key and the legacy server key covered](https://support.countly.com/hc/article_attachments/32882436657948)

Copy & paste the FCM key into your application FCM credentials upload form in the Countly dashboard, select “Validate”, and eventually “Save changes”.

![The application settings in Countly with the GCM and FCM credentials field, its value covered](https://support.countly.com/hc/article_attachments/32882472478364)

#### Integrating FCM into your app

Please review our [Demo app](https://github.com/Countly/countly-sdk-android/tree/master/app) for a complete integration example.

Once you have followed the Google's guide for [Adding Firebase to your project](https://firebase.google.com/docs/android/setup), setting up the Countly FCM is quite easy.

**Adding dependencies**

Add the following dependency to your `build.gradle` (**use latest Firebase version**):

```java
implementation 'com.google.firebase:firebase-messaging:22.0.0'
```

Then add `CountlyPush.init()` call to your `Application` subclass. Don't forget that Android O and later models require the use of `NotificationChannel`s. Use `CountlyPush.CHANNEL_ID` for Countly-displayed notifications:

```java
public class App extends Application {

    @Override
    public void onCreate() {
        super.onCreate();

        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {

            // Register the channel with the system; you can't change the importance
            // or other notification behaviors after this
            NotificationManager notificationManager = (NotificationManager) getSystemService(NOTIFICATION_SERVICE);
            if (notificationManager != null) {
                // Create the NotificationChannel
                NotificationChannel channel = new NotificationChannel(CountlyPush.CHANNEL_ID, getString(R.string.countly_hannel_name), NotificationManager.IMPORTANCE_DEFAULT);
                channel.setDescription(getString(R.string.countly_channel_description));
                notificationManager.createNotificationChannel(channel);
            }
        }

        Countly.sharedInstance()
                .setLoggingEnabled(true)
                .init(this, "http://try.count.ly", "APP_KEY");

        CountlyPush.init(this, Countly.CountlyMessagingMode.PRODUCTION);

        FirebaseInstanceId.getInstance().getInstanceId()
                .addOnCompleteListener(new OnCompleteListener<InstanceIdResult>() {
                    @Override
                    public void onComplete(@NonNull Task<InstanceIdResult> task) {
                        if (!task.isSuccessful()) {
                            Log.w(TAG, "getInstanceId failed", task.getException());
                            return;
                        }

                        // Get new Instance ID token
                        String token = task.getResult().getToken();
                        CountlyPush.onTokenRefresh(token);
                    }
                });
    }
}
```

Please note that in `CountlyPush.init()` you will also specify the mode of your token - test or production. It's quite handy to separate the test devices from production devices by changing `CountlyMessagingMode`, so you may test your notifications before sending them to all your users.

Now, we will need to add the `Service`. Add a service definition to your `AndroidManifest.xml`:

```xml
<service android:name=".DemoFirebaseMessagingService">
    <intent-filter>
        <action android:name="com.google.firebase.MESSAGING_EVENT" />
    </intent-filter>
</service>
```

... and add a class for it as well:

```java
public class DemoFirebaseMessagingService extends FirebaseMessagingService {
    private static final String TAG = "DemoMessagingService";

    @Override
    public void onNewToken(String token) {
        super.onNewToken(token);

        Log.d("DemoFirebaseService", "got new token: " + token);
        CountlyPush.onTokenRefresh(token);
    }

    @Override
    public void onMessageReceived(RemoteMessage remoteMessage) {
        super.onMessageReceived(remoteMessage);

        Log.d("DemoFirebaseService", "got new message: " + remoteMessage.getData());

        // decode message data and extract meaningful information from it: title, body, badge, etc.
        CountlyPush.Message message = CountlyPush.decodeMessage(remoteMessage.getData());

        if (message != null && message.has("typ")) {
            // custom handling only for messages with specific "typ" keys
            message.recordAction(getApplicationContext());
            return;
        }

        Intent notificationIntent = null;
        if (message.has("anotherActivity")) {
            notificationIntent = new Intent(getApplicationContext(), AnotherActivity.class);
        }
      
        Boolean result = CountlyPush.displayMessage(getApplicationContext(), message, R.drawable.ic_message, notificationIntent);
        if (result == null) {
            Log.i(TAG, "Message wasn't sent from Countly server, so it cannot be handled by Countly SDK");
        } else if (result) {
            Log.i(TAG, "Message was handled by Countly SDK");
        } else {
            Log.i(TAG, "Message wasn't handled by Countly SDK because API level is too low for Notification support or because currentActivity is null (not enough lifecycle method calls)");
        }
    }

    @Override
    public void onDeletedMessages() {
        super.onDeletedMessages();
    }
}
```

This class is responsible for token changes and message handling logic. Countly provides default UI for your notifications, which would display a `Notification`, if your app is in the background, or `Dialog`, if your app is active. It will also automatically report button clicks back to the server for Actioned metric conversion tracking. However, it is completely up to you, whether you would like to use this class or not. Let's have an overview of the `onMessageReceived` method:

1. It calls `CountlyPush.decodeMessage()` to decode a message from the Countly-specific format. In this way, you'll have a method of accessing standard fields, such as a badge, URL, or your custom data keys.
2. Then it checks if the message has a `typ`custom data key, and if it does, it only records the Actioned metric. Let's assume your custom notification is to preload some data from a remote server. Our demo app has a more in-depth scenario for this case.
3. In case the message also has `anotherActivity` custom data key, it creates a `notificationIntent` to launch the activity, named `AnotherActivity`. This intent is only used as default content intent for the user tap on a `Notification`. It is not used for`Dialog`.
4. Then the service calls `CountlyPush.displayMessage()`to perform a standard Countly notification displaying logic - `Notification`, assuming your app is in the background or not running, and the `Dialog` is in the foreground. Note that this method takes an `int` resource parameter. It must be compatible with the corresponding version of the Android notification small icon.

Apart from that which is listed above, the SDK also exposes methods `CountlyPush.displayNotification()` & `CountlyPush.displayDialog()` in case you only need `Notification` and don't want `Dialog` or vice versa.

This is an example of a push notification payload sent from the Countly server:

```json
{
  collapse_key: “collapse_key”, // if present
  time_to_live: 123,
  data: {
    message: “message string”, // if present
    title: “title string”, // if present
    sound: “sound string”, // if present
    badge: 123, // if present
    c.i: “message id string”,
    c.l: “http://message-wide-url”, // if present
    c.m: “http://rich.media.url.jpg”, // if present
    c.s: “true”, // if sound & message absent
    c.b: [ // if present
      {t: “Button 1 title”, l: “http://button.1.url”},
      {t: “Button 2 title”, l: “http://button.2.url”} // if present
    ],
    // any other data properties if present
  }
}
```

### **Huawei PushKit**

#### Getting Huawei credentials

Assuming you have followed Huawei's guide of [setting up an application](https://developer.huawei.com/consumer/en/doc/development/HMSCore-Guides/android-dev-process-0000001050263396), next step would be to [enable PushKit](https://developer.huawei.com/consumer/en/doc/distribution/app/agc-enable_service#enable-service). Then [enable Receipt status](https://developer.huawei.com/consumer/en/doc/development/HMS-Guides/push-receipt):

- enter `https://YOUR_COUNTLY_SERVER/i/pushes/huawei` into the callback address field, while replacing YOUR_COUNTLY_SERVER with actual server address;
- and enter your certificate in PEM format (only your certificate, without the rest of the chain; usually first one in `openssl s_client -connect YOUR_COUNTLY_SERVER:443 -showcerts`).

![Screenshot_2020-08-25_at_15.52.49.png](https://support.countly.com/hc/article_attachments/27563996424092)

Then you'd need to get your App ID & App secret from AppGallery Connect -> My Apps:

![Screenshot_2020-08-25_at_15.49.12.png](https://support.countly.com/hc/article_attachments/27564013228060)

Copy your App ID & the secret and paste it into Countly dashboard :

![Screenshot_2020-08-25_at_16.04.29.png](https://support.countly.com/hc/article_attachments/27564013229724)

#### Integrating HMS into your app

HMS implementation in Countly SDK looks very much like FCM: add dependencies, add service definition and the service class. Please refer to our [Demo app](https://github.com/Countly/countly-sdk-android/tree/master/app) for a reference implementation. Assuming you've already integrated [HMS Core](https://developer.huawei.com/consumer/en/doc/development/HMSCore-Guides/android-integrating-sdk-0000001050040084) into your app, all you need to do is add a dependency into build.gradle (**use latest dependency version!**):

```
implementation 'com.huawei.hms:push:4.0.3.301'
```

... add service definition into AndroidManifest.xml:

```
<service
    android:name=".DemoHuaweiMessagingService"
    android:exported="false">
    <intent-filter>
        <action android:name="com.huawei.push.action.MESSAGING_EVENT" />
    </intent-filter>
</service>
```

... and the service itself:

```
public class DemoHuaweiMessagingService extends HmsMessageService {
    private static final String TAG = "DemoHuaweiMessagingService";

    @Override
    public void onNewToken(String token) {
        super.onNewToken(token);

        CountlyPush.onTokenRefresh(token, Countly.CountlyMessagingProvider.HMS);
    }

    @SuppressLint("LongLogTag")
    @Override
    public void onMessageReceived(RemoteMessage remoteMessage) {
        super.onMessageReceived(remoteMessage);

        Log.d(TAG, "got new message: " + remoteMessage.getDataOfMap());

        // decode message data and extract meaningful information from it: title, body, badge, etc.
        CountlyPush.Message message = CountlyPush.decodeMessage(remoteMessage.getDataOfMap());
        if (message == null) {
            Log.d(TAG, "Not a Countly message");
            return;
        }

        if (message.has("typ")) {
            // custom handling only for messages with specific "typ" keys
            if (message.data("typ").equals("download")) {
                message.recordAction(getApplicationContext());
                return;
            } else if (message.data("typ").equals("promo")) {
                return;
            }
        }

        Intent intent = null;
        if (message.has("another")) {
            intent = new Intent(getApplicationContext(), ActivityExampleOthers.class);
        }
        Boolean result = CountlyPush.displayMessage(getApplicationContext(), message, R.drawable.ic_message, intent);
        if (result == null) {
            Log.i(TAG, "Message doesn't have anything to display or wasn't sent from Countly server, so it cannot be handled by Countly SDK");
        } else if (result) {
            Log.i(TAG, "Message was handled by Countly SDK");
        } else {
            Log.i(TAG, "Message wasn't handled by Countly SDK because API level is too low for Notification support or because currentActivity is null (not enough lifecycle method calls)");
        }
    }
}
```

... which is almost identical to the FCM demo service.

### Advanced features

#### Custom notification sound

> [!WARNING]
> If you would like to use a custom sound in your push notifications, they must be present on the device. They may not be stored somewhere on the internet and then linked from there.

For you to use a custom notification sound, there are 2 things you will need to do.

First, you will need to prepare the URI that will link to the resource on your device. It would look something like this:

```java
String soundUri = ContentResolver.SCHEME_ANDROID_RESOURCE + "://"+ getApplicationContext().getPackageName() + "/" + R.raw.notif_sound;
```

You would then send this URI as part of the push notification, using the "Send sound" field. This should cover devices with the Android SDK version less than 26.

For devices with the SDK version 26+, you will also need to provide this URI during the notification channel setup. It would look something like this:

```java
AudioAttributes audioAttributes = new AudioAttributes.Builder()
           .setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION)
           .setUsage(AudioAttributes.USAGE_NOTIFICATION)
           .build();

channel.setSound(soundUri, audioAttributes);
```

More info about that here: [https://stackoverflow.com/questions/48986856/android-notification-setsound-is-not-working](https://stackoverflow.com/questions/48986856/android-notification-setsound-is-not-working)

#### Automatic message handling

Countly handles most common message handling tasks for you. For example, it generates and shows `Notification` or `Dialog` and tracks conversion rates automatically. In most cases, it’s not necessary for you to know how it works, but if you would like to customize the behavior or exchange it with your own implementation, here is a more in-depth explanation of what it does.

First, the received notification payload is analyzed and, if it's a Countly notification (if it has a `"c"` dictionary in the payload), it processes it. Otherwise, or if the notification analysis says it is a `Data-only` notification (you're the one responsible for message processing), it does nothing.

Next, it automatically makes callbacks to the Countly Messaging server to calculate the number of open push notifications which got open and the number of notifications with positive reactions.

Here are the explanations of common usage scenarios that are handled automatically:

- It doesn't do anything, apart from conversion tracking if you specify it as a `Data-only` notification in the dashboard. This effectively sets a special flag in the message payload, so you may process it on your own.
- It displays a `Notification` whenever a message arrives, and your application is in the background.
- It displays `Dialog` when a new message arrives, and your application is in the foreground.
- It displays `Dialog` when a new message with an action arrives (open URL), and the user responds to it by swiping or tapping the notification.

A `Dialog` always has a message, but the set of displayed buttons depends on the message type:

- It displays a single ‘Cancel’ button for notifications without any actions (only a text message).
- For notifications with a **URL** (for instance, you ask the user to open a link to some blog post), it displays both the ‘Cancel’ & ‘Open’ buttons.
- It displays the corresponding buttons for notifications with custom buttons.

#### Using Android deep links

When using Countly push notifications, you may benefit from Android deep links in your application for the buttons you provide. Those are basically links for specific activities of your application. A link may either be a generic ‘http’ link, such as `http://www.oneexample.com/survey`, or a link with a custom URI (uniform resource indicator) scheme, such as `otherexample://things`.

In order for Android deep links to work, you will need to specify the intent filters in your application's manifest for the specific groups of links you would like to use.

A deeper guide on how to configure your application to use deep links may be found [here](https://developer.android.com/training/app-links/deep-linking.html).

#### Developer-overridden message handling

You may also completely disable the push notification handling made by the Countly SDK. To do so, just add `true` to the end of your `initMessaging()`call:

```java
Countly.sharedInstance()
    .init(this, "YOUR_SERVER", "APP_KEY", null, DeviceId.Type.ADVERTISING_ID)
    .initMessaging(this, CountlyActivity.class, "PROJECT_NUMBER", Countly.CountlyMessagingMode.TEST, true);
```

This parameter effectively disables any UI interactions and `Activity` instantiation from the Countly SDK. To enable the custom processing of push notifications, you may either register your own `WakefulBroadcastReceiver` or use [our example with the broadcast action](http://resources.count.ly/v1.0/docs/countly-sdk-for-android#section-integrating-push-notifications-into-android-application). Once you have switched off the default push notification UI, please make sure to call `CountlyMessaging.recordMessageOpen(id)`whenever a push notification is delivered to your device, and `CountlyMessaging.recordMessageAction(id, index)`, whenever a user positively reacts to your notification. `id` is a message ID string you may receive from the `c.i` key of the push notification payload. `index` is optional and used to identify the type of action as follows: 0 for the tap on the notification in drawer, 1 for tap on first button of rich push, 2 for tap on the second button if there is any.

#### Handling button or push clicks

When receiving a push notification, the user may click the notification directly or they may click the button. When a user clicks anywhere on the push notification, an intent is launched to open the provided link. This may be a web page URL or a deep link. If you have configured your app, so that opening this intent will open an activity of your app, it should be possible to track which button was pressed.

There is also the option to add additional metadata to those intents. The included meta information contains data, such as which button was pressed, which link was given in the notification, the title, and the message of the notification.

This functionality is disabled by default, and the additional metadata might be added as extras to the intent.

In order to enable this functionality, you will need to call the following function before initializing Countly messaging:

```java
Countly.sharedInstance().setPushIntentAddMetadata(true);
```

To access those extras from the intent, you should use these names:

```java
ProxyActivity.intentExtraButtonLink
ProxyActivity.intentExtraMessageText
ProxyActivity.intentExtraMessageTitle
ProxyActivity.intentExtraWhichButton
```

To read the extra from the intent, you would use something similar to this:

```java
String buttonUrl = intent.getStringExtra(ProxyActivity.intentExtraButtonLink);
```

### Testing

You've probably noticed that we used `Countly.CountlyMessagingMode.TEST` in our example. That is because we are currently building the application only for testing purposes. Countly separates users who run apps built for test and for release. This way you'll be able to test messages before sending them to all your users. When releasing your app, please use `Countly.CountlyMessagingMode.PRODUCTION`.
