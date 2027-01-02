---
title: "Android SDK (19.02) > Setting up push notifications"
id: 360038842151
url: https://support.countly.com/hc/en-us/articles/360038842151-Android-SDK-19-02
section: "SDK Archive"
edited_at: 2026-12-28T10:31:37Z
page: ../android-sdk-19-02.md
---

## Setting up push notifications

> [!CAUTION]
> **Read this important notice before integrating push notifications**
>
> In order to use push notifications for Android, you'll need to include a different version of SDK into your project. We have 3 library projects on GitHub: `sdk`, `sdk-messaging` & `sdk-messaging-fcm` for no push integration needed, GCM integration & FCM integration respectively. If you want messaging support, include second one (it also adds a dependency on "play-services-gcm") or third one (you'll need to add Firebase to your dependencies yourself).

Countly SDK versions prior to 18.04 supported only GCM notifications, while version 18.04 implements both: GCM (`sdk-messaging` dependency) and FCM integration (`sdk-messaging-fcm` dependency). We recommend switching to FCM as soon as possible. Migration is seamless since old GCM users will continue to receive your notifications even after you update SDK & server key.

To upgrade SDK from GCM to FCM, you'll need to follow these steps:

- Migrate your GCM project to Firebase if not done yet.
- Remove old GCM server key from Countly dashboard (Applications -> Management) and add FCM server key.
- Update your app by including [Firebase SDK into it](https://firebase.google.com/docs/android/setup).
- Remove `sdk-messaging` dependency from your app and add `sdk-messaging-fcm` one.

### Getting GCM / FCM credentials

Countly needs server key to authenticate with GCM or FCM. In case your app is still not migrated to Firebase, please do that.

Then open [Firebase console](https://console.firebase.google.com) and open Project settings:

![](https://count.ly/images/guide/57c5e32-Screenshot_2018-04-21_17.20.16.png)

Select Cloud Messaging tab

![The Cloud Messaging tab of the Firebase project settings, with the server key and the legacy server key covered](https://support.countly.com/hc/article_attachments/32882453199004)

Copy & paste either GCM key (deprecated), or FCM key (only SDK 18.04+) into your application GCM/FCM credentials upload form in Countly dashboard, hit Validate and eventually save changes. For GCM (deprecated) you'll also need Sender ID to pass into `initMessaging` SDK call.

![The application settings in Countly with the GCM and FCM credentials field, its value covered](https://support.countly.com/hc/article_attachments/32882473815324)

### FCM integration (recommended)

Once you followed Google guide for [Adding Firebase to your project](https://firebase.google.com/docs/android/setup), setting up Countly FCM is quite easy.

**Adding dependencies**

At first, add required dependencies to your `build.gradle`: (**use latest SDK version below**).

```java
implementation 'ly.count.android:sdk-messaging-fcm:19.02.3'
implementation 'com.google.firebase:firebase-messaging:12.0.1'
```

Then add `CountlyPush.init()` call to your `Application` subclass or main activity `onCreate()`. Here we use `Application` subclass called `App`. Don't forget that Android O and later require use of `NotificationChannel`s. Use `CountlyPush.CHANNEL_ID` for Countly-displayed notifications:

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

Please note that in `CountlyPush.init()` you also specify mode of your token - test or production. It's quite handy to separate test devices from production ones by changing `CountlyMessagingMode` so you could test notifications before sending to all users.

Now we need to add the `Service`. Add a service definition to your `AndroidManifest.xml`:

```xml
<service android:name=".DemoFirebaseMessagingService">
    <intent-filter>
        <action android:name="com.google.firebase.MESSAGING_EVENT" />
    </intent-filter>
</service>
```

... and a class for it:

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

This class is responsible for token changes and message handling logic. Countly provides default UI for your notifications which would display a `Notification` if your app is in background or `Dialog` if it's active. It will also automatically report button clicks back to the server for Actioned metric conversion tracking. But using it or not is completely up to you. Let's have an overview of `onMessageReceived` method:

1. It calls `CountlyPush.decodeMessage()` to decode message from Countly-specific format. This way you'll have way to access standard fields like badge, url or your custom data keys.
2. Then it checks if message has `typ` custom data key and if it does, just records Actioned metric. Let's assume it's your custom notification to preload some data from remote server. Our demo app has a more in-depth scenario for this case.
3. In case message also has `anotherActivity` custom data key, it creates a `notificationIntent` to launch activity named `AnotherActivity`. This intent is only used as default content intent for user tap on a `Notification`. For `Dialog` case it's not used.
4. Then the service calls `CountlyPush.displayMessage()` to perform standard Countly notification displaying logic - `Notification` if your app is in background or not running and `Dialog` if it's in foreground. Note that this method takes an `int` resource parameter. It must be a compatible with corresponding version of Android notification small icon.

Apart from listed above, SDK also exposes methods `CountlyPush.displayNotification()` & `CountlyPush.displayDialog()` in case you only need `Notification`s and don't want `Dialog` or vice versa.

Example push notification payload sent from Countly server:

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

### Legacy GCM integration (deprecated)

For GCM integration (`sdk-messaging` dependency) you'll need Sender ID. You can get one either from Firebase console (see above), or, in case you haven't yet migrated to Firebase, from [Google Developers Console](https://console.developers.google.com). Project Number below is your Sender ID. Note that this is different from the Project ID.

Check that GCM (Google Cloud Messaging) service is enabled for your application:

As the final step, get a server token from Credentials menu of APIs & auth section:

Make sure you don't enter any IP address restrictions or make sure those restrictions you've entered play nice with your Countly server.

**Add extra lines in** `AndroidManifest.xml`

Make sure your application requests these permissions (replace `ly.count.android.demo.messaging` with your app package) in the apps manifest file, as shown below:

```xml
<permission android:name="ly.count.android.demo.messaging.permission.C2D_MESSAGE" android:protectionLevel="signature" />
<uses-permission android:name="ly.count.android.demo.messaging.permission.C2D_MESSAGE" />
```

Note that we use Advertising ID for device ID generation purposes in this example.

And then, change the way you init Countly by adding an additional call to `initMessaging`:

```java
Countly.sharedInstance()
    .init(this, "YOUR_SERVER", "APP_KEY", null, DeviceId.Type.ADVERTISING_ID)
    .initMessaging(this, YourActivity.class, "PROJECT_NUMBER", Countly.CountlyMessagingMode.TEST);
```

Here, starting with line `.initMessaging`, first parameter is an activity which would be started when user clicks on notification, second parameter is its class, and `PROJECT_NUMBER` is Project Number retrieved from your Google Developers Console. Last parameter controls whether this device is recorded as a test device on Countly server, or as a production device. This would allow you to send messages either to test (using `.TEST`), or to production (using `.PRODUCTION`) users only, so you could separate user bases in order to make initial tests.

Behind the scenes, Countly will add latest Google Play Services dependency and add some configuration options to your `AndroidManifest.xml` during manifest merging by gradle. See `sdk-messaging`'s build.gradle and AndroidManifest.xml for details.

If you want to get notified whenever new message arrives (optional step), register your `BroadcastReceiver` like this:

```java
@Override
protected void onResume() {
    super.onResume();

    /** Register for broadcast action if you need to be notified when Countly message received */
    messageReceiver = new BroadcastReceiver() {
        @Override
        public void onReceive(Context context, Intent intent) {
            Message message = intent.getParcelableExtra(CountlyMessaging.BROADCAST_RECEIVER_ACTION_MESSAGE);
            Log.i("CountlyActivity", "Got a message with data: " + message.getData());
        }
    };
    IntentFilter filter = new IntentFilter();
    filter.addAction(CountlyMessaging.getBroadcastAction(getApplicationContext()));
    registerReceiver(messageReceiver, filter);
}

@Override
protected void onPause() {
    super.onPause();

    /** Don't forget to unregister receiver */
    unregisterReceiver(messageReceiver);
}
```

**Automatic message handling**

Countly handles most common message handling tasks for you. For example, it generates and shows `Notification`s or `Dialog`s and tracks conversion rates automatically. In most cases you don't need to know how it works, but if you want to customize the behavior or exchange it with your own implementation, here is a more in depth explanation of what it does:

First the received notification payload is analyzed and if it's a Countly notification (has `"c"` dictionary in payload), processes it. Otherwise, or if the notification analysis says that is a `Data-only` notification (you're responsible for message processing), it does nothing.

After that it automatically makes callbacks to Countly Messaging server to calculate number of push notifications open and number of notifications with positive reactions.

Here are explanations of common usage scenarios that are handled automatically: * Doesn't do anything except for conversions tracking if you specify that it is a `Data-only` notification in the dashboard. This effectively sets a special flag in message payload so you could process it on your own. * It displays a `Notification` whenever a message arrives and your application is in background. * It displays a `Dialog` when a new message arrives and your application is in foreground. * It displays a `Dialog` when a new message with a action arrives (open URL), and user responds to it by swiping or tapping notification.

A `Dialog` always has a message, but the buttons set displayed depends on the message type:

- For notifications without any actions (just a text message) it displays a single Cancel button.
- For notifications with a **URL** (you ask user to open a link to some blog post, for instance) it displays Cancel & Open buttons.
- For notifications with custom buttons it displays corresponding buttons.

**Using Android deep links**

When using Countly push notifications, you can benefit from Android deep links in your application for the buttons you provide. Those are basically links for specific activities of your application. A link can either be generic http link like `http://www.oneexample.com/survey` or a link with a custom URI (uniform resource indicator) scheme like `otherexample://things`.

In order for Android deep links to work, you need to specify intent filters in your application's manifest for specific groups of links you want to use.

A deeper guide on how to configure your application to use deep links can be found [here](https://developer.android.com/training/app-links/deep-linking.html).

**Developer-overridden message handling**

You can also completely disable push notification handling made by Countly SDK. To do that just add `true` to the end of your `initMessaging()` call:

```java
Countly.sharedInstance()
    .init(this, "YOUR_SERVER", "APP_KEY", null, DeviceId.Type.ADVERTISING_ID)
    .initMessaging(this, CountlyActivity.class, "PROJECT_NUMBER", Countly.CountlyMessagingMode.TEST, true);
```

This parameter effectively disables any UI interactions and `Activity` instantiation from Countly SDK. To enable custom processing of push notifications you can either register your own `WakefulBroadcastReceiver`, or use [our example with broadcast action](http://resources.count.ly/v1.0/docs/countly-sdk-for-android#section-integrating-push-notifications-into-android-application). Once you switched off default push notification UI, please make sure to call `CountlyMessaging.recordMessageOpen(id)` whenever push notification is delivered to your device and `CountlyMessaging.recordMessageAction(id, index)` whenever user positively reacted on your notification. `id` is a message id string you can get from `c.i` key of push notification payload. `index` is optional and used to identify type of action: 0 for tap on notification in drawer, 1 for first button of rich push, 2 for second one.

**Handling button or push clicks**

When receiving a push notification, the user can click directly on it, or a button it has. When user clicks on anywhere in the push notification, an intent is launched to open the provided link. This can be a web page URL or a deep link. If you have configured your app so that opening launching this intent will open a activity of your app, it should be possible to track which buttons was pressed.

There is is also the option to add additional meta data to those intents. The included meta information contains information such as which buttons is pressed, the link given in the notification, the title and the message of the notification.

By default this functionality is disabled and they are added as extras to the intent.

> [!WARNING]
> **Available after version 17.09**
>
> This feature is available for Android SDK 17.09 or later

In order to enable this functionality, you need to call this function before initializing Countly messaging:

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

To read the extra from the Intent, you would use something similar to this:

```java
String buttonUrl = intent.getStringExtra(ProxyActivity.intentExtraButtonLink);
```
