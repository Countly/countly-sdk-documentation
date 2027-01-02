---
title: "Android > Push Notifications"
id: 360037754031
url: https://support.countly.com/hc/en-us/articles/360037754031-Android
section: "SDK Specs"
edited_at: 2026-12-28T10:31:45Z
page: ../android.md
---

## Push Notifications

> [!NOTE]
> For Android 13 (API 33) and higher you have to declare push notification permissions in you app's manifest file. For related documentation you can check [here](https://developer.android.com/develop/ui/views/notifications/notification-permission#declare).
>
> Also starting from Android 12 (API 31) notification trampoline is restricted. For more information you can click [here](https://developer.android.com/about/versions/12/behavior-changes-12#notification-trampolines).

Countly supports FCM (Firebase Cloud Messaging) and Huawei Push Kit as push notification service providers. The SDK doesn't have any direct dependencies on FCM or HMS libraries and uses reflection instead, so **it's up to application developers to ensure correct dependencies are present** (please refer to our [Demo app build.gradle](https://github.com/Countly/countly-sdk-android/blob/master/app/build.gradle) for reference).

By default Countly SDK uses FCM as push notification provider. If FCM is not present in the system, Countly would try to get HMS token instead. It's possible to alter this behaviour by supplying HMS as a preferred provider:

```java
CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this).setProvider(Countly.CountlyMessagingProvider.HMS);
CountlyPush.init(countlyConfigPush);
```

### Integration

To have the best experience with push notifications, the SDK should be initialized in your Application subclass' "onCreate" method. Android O and later models require the use of `NotificationChannel`s. Use `CountlyPush.CHANNEL_ID` for Countly-displayed notifications:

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

    CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL)
      .setLoggingEnabled(true);
    Countly.sharedInstance().init(config);

    CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this)
      .setProvider(Countly.CountlyMessagingProvider.FCM);
    CountlyPush.init(countlyConfigPush);
    
    FirebaseMessaging.getInstance().getToken().addOnCompleteListener(new OnCompleteListener() {
      @Override
      public void onComplete(@NonNull Task task) {
        if (!task.isSuccessful()) {
          Log.w(Countly.TAG, "Fetching FCM registration token failed", task.getException());
          return;
        }

        // Get new FCM registration token
        String token = task.getResult();
        CountlyPush.onTokenRefresh(token);
      }
    });
  }
}
```

You should add this permission entry into your app manifest:

```java
<uses-permission android:name="${applicationId}.CountlyPush.BROADCAST_PERMISSION" />
```

#### Additional Intent Redirection checks

Intent Redirection Vulnerability is an issue that lets your app allow malicious apps to access private app components or files. Google removes apps from Google Play that is susceptible to Intent Redirection Vulnerability. For Push Notifications, we are also using Intent Redirection in our SDK, so for that reason, we have also implemented additional Intent Redirection protection.

You can enable the additional intent redirection checks on the push config object for intent redirect security:

```java
CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this)
  .enableAdditionalIntentRedirectionChecks();
CountlyPush.init(countlyConfigPush);
```

When these are enabled the SDK will enforce additional security checks. More info can be found [here](https://support.google.com/faqs/answer/9267555?hl=en).

> [!WARNING]
> The static field `CountlyPush.useAdditionalIntentRedirectionChecks` is deprecated as of 26.1.4 and no longer has any effect. Use `CountlyConfigPush.enableAdditionalIntentRedirectionChecks()` instead, otherwise the stricter push intent redirection checks stay disabled.

When the additional checks are enabled, the intent's target class must be allow-listed explicitly, even when it belongs to your own application package. If, for some reason, the 'activity name' does not start with the 'application package name' (for e.g if you are using Android Product/Build Flavors to create multiple apps with the same code base), then you need to provide the additional allowed class and package names for Intent Redirection manually.

You can set the allowed package and class names for Intent Redirection using this call:

```java
List<String> allowedClassNames = new ArrayList<>();
allowedClassNames.add("MainActivity");
List<String> allowedPackageNames = new ArrayList<>();
allowedPackageNames.add(getPackageName());

CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this)
  .enableAdditionalIntentRedirectionChecks()
  .setAllowedIntentClassNames(allowedClassNames)
  .setAllowedIntentPackageNames(allowedPackageNames);
CountlyPush.init(countlyConfigPush);
```

You can also restrict which URI schemes notification links are allowed to open through `ACTION_VIEW`. When you provide a non-empty list, only links whose scheme is in the list are opened. When left empty (the default), any scheme except the known-dangerous ones ("file", "content", "javascript", "jar") is allowed, so http(s) and deep links keep working. Schemes are matched case-insensitively.

```java
List<String> allowedSchemes = new ArrayList<>();
allowedSchemes.add("https");
allowedSchemes.add("myapp");

CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this)
  .setAllowedIntentSchemes(allowedSchemes);
CountlyPush.init(countlyConfigPush);
```

As of 26.1.5, you can apply the recommended push hardening in a single call with `CountlyConfigPush.enableRecommendedSecuritySettings(List)`, which enables the additional intent redirection checks and allow-lists the activity classes you provide. See [Recommended Security Settings](../android.md#recommended-security-settings).

Please follow provider-specific instructions for Firebase and / or Huawei Push Kit below.

#### Firebase

Before implementing FCM to your application you would need to get Push Notification credentials from your Firebase Console and upload them to your Countly server. (If you have not done that already you can follow [this](../android.md#setting-up-credentials) guide.)

##### Integrating FCM into Your App

Please review our [Demo app](https://github.com/Countly/countly-sdk-android/tree/master/app) for a complete integration example.

Once you have followed the Google's guide for [Adding Firebase to your project](https://firebase.google.com/docs/android/setup), setting up the Countly FCM is quite easy.

**Adding dependencies**

Add the following dependency to your `build.gradle` (**use latest Firebase version**):

```java
//latest firebase-messaging version that is available
implementation 'com.google.firebase:firebase-messaging:LATEST'
```

Now, we will need to add the `Service`. Add a service definition to your `AndroidManifest.xml`:

```java
<service android:name=".DemoFirebaseMessagingService">
  <intent-filter>
    <action android:name="com.google.firebase.MESSAGING_EVENT" />
  </intent-filter>
</service>
```

... and add a class for it as well (for Flutter and React-Native project this step is not needed as the SDK adds the service files implicitly):

```java
public class DemoFirebaseMessagingService extends FirebaseMessagingService {
  private static final String TAG = "DemoMessagingService";

  @Override
  public void onNewToken(@NotNull String token) {
    super.onNewToken(token);

    Log.d("DemoFirebaseService", "got new token: " + token);
    CountlyPush.onTokenRefresh(token);
  }

  @Override
  public void onMessageReceived(@NotNull RemoteMessage remoteMessage) {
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

```java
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

#### Huawei Push Kit

Before implementing HMS to your application you would need to get Push Notification credentials for the Push Kit and upload them to your Countly server. (If you have not done that already you can follow [this](../android.md#setting-up-credentials) guide.)

##### Integrating HMS into Your App

HMS implementation in Countly SDK looks very much like FCM: add dependencies, add service definition and the service class. Please refer to our [Demo app](https://github.com/Countly/countly-sdk-android/tree/master/app) for a reference implementation. Assuming you've already integrated [HMS Core](https://developer.huawei.com/consumer/en/doc/development/HMSCore-Guides/android-integrating-sdk-0000001050040084) into your app, all you need to do is add a dependency into build.gradle (**use latest dependency version!**):

```java
implementation 'com.huawei.hms:push:4.0.3.301'
```

... add service definition into AndroidManifest.xml:

```java
<service 
  android:name=".DemoHuaweiMessagingService"
  android:exported="false">
  <intent-filter>
    <action android:name="com.huawei.push.action.MESSAGING_EVENT" />
  </intent-filter>
</service>
```

... and the service itself:

```java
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

### Customizing Push Messages

#### Custom Notification Sound

> [!WARNING]
> If you would like to use a custom sound in your push notifications, they must be present on the device. They cannot be linked from the internet.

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

#### Large Icons and Collapse Keys

A push message can carry a large icon, which is shown next to the notification text, and a collapse key. A notification whose message has the same collapse key as a notification that is already shown replaces that notification instead of being shown next to it. You can read both values from a received message with `message.largeIcon()` and `message.collapseKey()`.

The large icon is either an http(s) URL of an image or the name of a drawable or mipmap resource in your app. A resource that is referenced only by its name is invisible to resource shrinking, so keep it with a `tools:keep` entry in `res/raw/keep.xml`:

```xml
<?xml version="1.0" encoding="utf-8"?>
<resources xmlns:tools="http://schemas.android.com/tools"
    tools:keep="@drawable/push_large_icon" />
```

#### Setting the Notification Accent Color

To set the accent color of the notifications the SDK shows on Android 5.1 (API Level 22) and later, provide its alpha, red, green, and blue components, each from 0 to 255:

```java
CountlyPush.setNotificationAccentColor(255, 0, 120, 215);
```

#### Automatic Message Handling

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

#### Reading Message Data

When you handle a message yourself, `CountlyPush.decodeMessage` gives you a `CountlyPush.Message`. The methods for single values, such as `title()` or `badge()`, return `null` when the message does not carry that value:

- **id()** - The Countly message ID.
- **title()** and **message()** - The title and the text of the message.
- **sound()** - "default" for the default sound, otherwise the URI of a sound in your app's resources.
- **badge()** - The badge number.
- **link()** - The default link to open.
- **media()** - The URL of a JPEG or PNG image.
- **largeIcon()** and **collapseKey()** - The large icon and the collapse key, explained [here](../android.md#large-icons-and-collapse-keys).
- **buttons()** - The buttons of the message. Each button has an `index()` starting from 1, a `title()`, and a `link()`.
- **dataKeys()**, **has(String key)**, and **data(String key)** - The keys in the message data, including standard keys such as "title" and "message", and their values.

To record that the user acted on the message, call `message.recordAction(context)`. For a button, call `message.recordAction(context, buttonIndex)` or `button.recordAction(context)`.

### Deep Links

When using Countly push notifications, you may benefit from Android deep links in your application for the buttons you provide. Those are basically links for specific activities of your application. A link may either be a generic 'http' link, such as `http://www.oneexample.com/survey`, or a link with a custom URI (Uniform Resource Identifier) scheme, such as `otherexample://things`.

In order for Android deep links to work, you will need to specify the intent filters in your application's manifest for the specific groups of links you would like to use.

A deeper guide on how to configure your application to use deep links may be found [here](https://developer.android.com/training/app-links/deep-linking.html).

When a user clicks a push notification or its buttons, an intent is launched to open the provided link. This may be a web page URL or a deep link.

#### Custom URL Handler

You can set a custom URL handler to intercept and handle notification button URLs yourself. If the handler returns `true`, the URL is considered handled and the SDK will not perform any default action. If it returns `false`, the SDK will handle the URL normally.

```java
public interface CountlyNotificationButtonURLHandler {
  // true if it is handled, false otherwise
  boolean onClick(String url);
}

CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this)
  .setNotificationButtonURLHandler(url - {
    if(url.contains("myschema://myUrl")){
      return true;
    }
    return false;
  });
CountlyPush.init(countlyConfigPush);
```

### Setting up Credentials

To use Push Notifications in your application you would need to acquire credentials from the PN service of your choice (Firebase or Huawei) and then upload these credentials to your Countly server.

#### Acquiring Credentials

##### Firebase

In order to be able to send notifications through FCM, Countly server needs a FCM service account file. In order to get one please follow these steps mentioned [here](https://support.countly.com/hc/en-us/articles/9290669873305#h_01JDMZ7F8TKB254YF62DTWC2JP).

##### Huawei

Assuming you have followed Huawei's guide of [setting up an application](https://developer.huawei.com/consumer/en/doc/distribution/app/agc-help-createapp-0000001146718717), next step would be to [enable PushKit](https://developer.huawei.com/consumer/en/doc/distribution/app/agc-enable_service#enable-service). Then [enable Receipt status](https://developer.huawei.com/consumer/en/doc/development/HMS-Guides/push-receipt):

- enter `https://YOUR_COUNTLY_SERVER/i/pushes/huawei` into the callback address field, while replacing YOUR_COUNTLY_SERVER with actual server address;
- and enter your certificate in PEM format (only your certificate, without the rest of the chain; usually first one in `openssl s_client -connect YOUR_COUNTLY_SERVER:443 -showcerts`).

Then you'd need to get your App ID & App secret from **AppGallery Connect > My Apps**.

#### Setting up the Dashboard

##### Firebase

Upload the service account file from your Firebase console to your Countly server:

Go to **Management > Applications**, select your app, and open **Push Notifications**. Under **Android (Google FCM)**, choose the file for **Service account JSON file**, then select **Save changes**.

Go to **Manage > General > Projects**, select your project, and open **Push Settings**. Select **Configure** next to **Android**, choose the **Service account file (.json)**, then select **Save credentials**.

##### Huawei

Enter the App ID and the App secret from AppGallery Connect in your Countly server:

Go to **Management > Applications**, select your app, and open **Push Notifications**. Under **Android (Huawei Push Kit)**, enter the **App ID** and the **App Secret**, then select **Save changes**.

Go to **Manage > General > Projects**, select your project, and open **Push Settings**. Select **Configure** next to **Huawei**, enter the **App ID** and the **App secret**, then select **Save credentials**.
