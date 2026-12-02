---
title: "Integrating Push Notifications > SDK Side Setup"
id: 26328315198620
url: https://support.countly.com/hc/en-us/articles/26328315198620-Integrating-Push-Notifications
section: "Integrating Features"
edited_at: 2026-12-02T01:06:10Z
page: ../integrating-push-notifications.md
---

### SDK Side Setup

> [!NOTE]
> All code samples assume you have already integrated the Countly SDK into your project. If you haven't, please refer to the [Getting Started with SDKs](https://support.countly.com/hc/en-us/articles/900000908046-Getting-Started-with-SDKs) guide first.

Select an SDK:

**Android**

Make sure you have followed [Google's guide for adding Firebase to your project](https://firebase.google.com/docs/android/setup). Then add the Firebase Messaging dependency to your app-level `build.gradle`:

```java
// app/build.gradle
// use the latest firebase-messaging version that is available
implementation 'com.google.firebase:firebase-messaging:LATEST_VERSION'
```

Add a service definition to your `AndroidManifest.xml`:

```xml
<service android:name=".DemoFirebaseMessagingService">
    <intent-filter>
        <action android:name="com.google.firebase.MESSAGING_EVENT" />
    </intent-filter>
</service>
```

Add a class for the service:

```java
public class DemoFirebaseMessagingService extends FirebaseMessagingService {

    @Override
    public void onNewToken(@NonNull String token) {
        super.onNewToken(token);
        CountlyPush.onTokenRefresh(token);
    }

    @Override
    public void onMessageReceived(@NonNull RemoteMessage remoteMessage) {
        super.onMessageReceived(remoteMessage);
        CountlyPush.Message message = CountlyPush.decodeMessage(remoteMessage.getData());
        if (message != null) {
            message.recordAction(getApplicationContext());
            CountlyPush.displayMessage(getApplicationContext(), message, R.drawable.ic_message, null);
        }
    }
}
```

Initialize `CountlyPush` in your `Application` class. Then initialize the Countly SDK as usual:

```java
// In your Application.onCreate()
CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this);
CountlyPush.init(countlyConfigPush);

CountlyConfig config = new CountlyConfig(this, "APP_KEY", "https://YOUR_SERVER");
Countly.sharedInstance().init(config);
```

**Intent Redirection Security**

By default, the Countly Android SDK enables additional intent redirection checks to protect against [Intent Redirection Vulnerability](https://support.google.com/faqs/answer/9267555). You can allowlist specific intents if needed:

```java
CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this)
    .setAllowedIntentClassNames(allowedClassNames)
    .setAllowedIntentPackageNames(allowedPackageNames);
CountlyPush.init(countlyConfigPush);
```

**Flutter**

This section covers the Android (FCM) side of Flutter push notification setup. For the iOS (APNs) side, select the **APN** provider tab above.

**SDK Configuration**

Set the push token mode **before** initializing the SDK:

```java
Countly.pushTokenType(Countly.messagingMode["PRODUCTION"]);

CountlyConfig config = CountlyConfig("https://YOUR_SERVER", "APP_KEY");
await Countly.initWithConfig(config);

Countly.askForNotificationPermission();
```

**Setup**

1. Place `google-services.json` in your `android/app/` directory.
2. Add the following at the bottom of `android/app/build.gradle`:

   ```xml
   // At the bottom of the file
   apply plugin: 'com.google.gms.google-services'
   ```
3. Add the Countly messaging service to your `android/app/src/main/AndroidManifest.xml` inside the `<application>` tag:

   ```xml
   <service android:name="ly.count.dart.countly_flutter.CountlyMessagingService">
       <intent-filter>
           <action android:name="com.google.firebase.MESSAGING_EVENT" />
       </intent-filter>
   </service>
   ```

**React Native**

This section covers the Android (FCM) side of React Native push notification setup. For the iOS (APNs) side, select the **APN** provider tab above.

**SDK Configuration**

```javascript
import Countly from 'countly-sdk-react-native-bridge';
import CountlyConfig from 'countly-sdk-react-native-bridge/CountlyConfig';

const countlyConfig = new CountlyConfig("https://YOUR_SERVER", "APP_KEY");

// Android: Set notification channel info
countlyConfig.setPushNotificationChannelInformation(
  "Channel Name",
  "Channel Description"
);

await Countly.initWithConfig(countlyConfig);
```

**Setup**

1. Place `google-services.json` in `android/app/`.
2. Add the following at the bottom of `android/app/build.gradle`:

   ```java
   apply plugin: 'com.google.gms.google-services'
   ```

> [!WARNING]
> **Multiple messaging services:** If you use other plugins for push notifications alongside Countly, you need to handle multiple FCM services. Please follow the instructions from the [React Native Bridge documentation](https://support.countly.com/hc/en-us/articles/360037813231-React-Native-Bridge).

**Intent Redirection Security**

By default, additional intent redirection protection is enabled. You can disable it if needed (not recommended):

```javascript
countlyConfig.disableAdditionalIntentRedirectionChecks();
```

**Unity**

The Countly Unity SDK uses FCM for Android. It does **not** support Huawei Push Kit. For the iOS (APNs) side, select the **APN** provider tab above.

**SDK Configuration**

```csharp
CountlyConfiguration configuration = new CountlyConfiguration("APP_KEY", "https://YOUR_SERVER");

// Set notification mode
configuration.SetNotificationMode(TestMode.ProductionToken);

Countly.Instance.Init(configuration);
```

**Setup**

1. Download `google-services.json` from your Firebase Console.
2. Convert it to `google-services.xml`. You can use an [online converter](https://dandar3.github.io/android/google-services-json-to-xml.html).
3. Place the XML file in `Assets/Plugins/Android/Notifications/res/values/` (replace the existing file if necessary).

**Removing Dependencies**

If you don't need push notifications on Android, delete the `Assets/Plugins/Android/Notifications` folder. Re-import the Unity package to restore. Don't forget to change the notification mode to `TestMode.None` after removing push notification dependencies.

Select an SDK:

**iOS**

**Xcode Configuration**

Under the **Signing & Capabilities** section of Xcode, enable the following for your target:

1. Click **+ Capability** and add **Push Notifications**.
2. Click **+ Capability** again and add **Background Modes**. Enable **Remote notifications**.

**SDK Initialization**

Start Countly in the `application:didFinishLaunchingWithOptions:` method of your app. Do not forget to specify `CLYPushNotifications` in the features array on the `CountlyConfig` object:

```objectivec
#import "Countly.h"

- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary *)launchOptions
{
    CountlyConfig* config = CountlyConfig.new;
    config.appKey = @"APP_KEY";
    config.host = @"https://YOUR_COUNTLY_SERVER";
    config.features = @[CLYPushNotifications];
    [Countly.sharedInstance startWithConfig:config];

    return YES;
}
```

**Note:** Make sure you start Countly iOS SDK on the main thread.

> [!NOTE]
> The Countly iOS SDK handles everything automatically - requesting notification permission, retrieving the device token, processing incoming notifications, and managing Notification Service Extensions for rich push (media attachments and custom action buttons).

**Swift**

**Xcode Configuration**

Under the **Signing & Capabilities** section of Xcode, enable the following for your target:

1. Click **+ Capability** and add **Push Notifications**.
2. Click **+ Capability** again and add **Background Modes**. Enable **Remote notifications**.

**SDK Initialization**

Start Countly as early as possible, on the main thread, with `.pushNotifications` in the `features` of the `CountlyConfig` object. Then ask for the user's permission when it suits your app:

```swift
import Countly

let config = CountlyConfig(appKey: "APP_KEY", host: "https://YOUR_COUNTLY_SERVER")
config.features = [.pushNotifications]
Countly.shared.start(with: config)

Countly.shared.push.askForNotificationPermission()
```

> [!NOTE]
> The Countly Swift SDK handles the device token, incoming notifications, and taps automatically on iOS, visionOS, and macOS. For action buttons and media attachments, add a notification service extension that uses the `CountlyNotificationService` library, as described in the Swift SDK documentation.

**Flutter**

This section covers the iOS (APNs) side of Flutter push notification setup. For the Android (FCM) side, select the **FCM** provider tab above.

**SDK Configuration**

Set the push token mode **before** initializing the SDK:

```java
Countly.pushTokenType(Countly.messagingMode["PRODUCTION"]);

CountlyConfig config = CountlyConfig("https://YOUR_SERVER", "APP_KEY");
await Countly.initWithConfig(config);

Countly.askForNotificationPermission();
```

**Setup**

Open the iOS project in Xcode (`ios/Runner.xcworkspace`) and add the **Push Notifications** capability and enable the **Remote notifications** background mode, as described in the iOS section.

**React Native**

This section covers the iOS (APNs) side of React Native push notification setup. For the Android (FCM) side, select the **FCM** provider tab above.

**SDK Configuration**

```javascript
import Countly from 'countly-sdk-react-native-bridge';
import CountlyConfig from 'countly-sdk-react-native-bridge/CountlyConfig';

const countlyConfig = new CountlyConfig("https://YOUR_SERVER", "APP_KEY");

// iOS: Set token type
countlyConfig.setPushTokenType(Countly.messagingMode.PRODUCTION);
// Options: PRODUCTION, DEVELOPMENT, ADHOC

await Countly.initWithConfig(countlyConfig);
```

**Setup**

Open the iOS project in Xcode and add the **Push Notifications** capability and enable the **Remote notifications** background mode, as described in the iOS section.

**Unity**

The Countly Unity SDK uses APNs for iOS. For the Android (FCM) side, select the **FCM** provider tab above.

**SDK Configuration**

```csharp
CountlyConfiguration configuration = new CountlyConfiguration("APP_KEY", "https://YOUR_SERVER");

// Set notification mode
configuration.SetNotificationMode(TestMode.ProductionToken);

Countly.Instance.Init(configuration);
```

**Setup**

1. In Unity, go to **Player Settings > Other Settings** and add the `COUNTLY_ENABLE_IOS_PUSH` symbol to **Scripting Define Symbols**.
2. After exporting the iOS project, open it in Xcode and add the **Push Notifications** capability.

**Removing Dependencies**

If you don't need push notifications on iOS, delete the `Assets/Plugins/iOS` folder and remove the `COUNTLY_ENABLE_IOS_PUSH` symbol from Scripting Define Symbols. Re-import the Unity package to restore. Don't forget to change the notification mode to `TestMode.None` after removing push notification dependencies.

> [!NOTE]
> The Unity SDK does not support Huawei Push Kit.

Select an SDK:

**Android**

Assuming you have already integrated HMS Core into your app, add the Huawei Push Kit dependency to your app-level `build.gradle` (use the latest dependency version):

```xml
implementation 'com.huawei.hms:push:LATEST_VERSION'
```

Add a service definition to `AndroidManifest.xml`:

```xml
<service
    android:name=".DemoHuaweiMessagingService"
    android:exported="false">
    <intent-filter>
        <action android:name="com.huawei.push.action.MESSAGING_EVENT" />
    </intent-filter>
</service>
```

Add the service class:

```java
public class DemoHuaweiMessagingService extends HmsMessageService {

    @Override
    public void onNewToken(String token) {
        super.onNewToken(token);
        CountlyPush.onTokenRefresh(token, Countly.CountlyMessagingProvider.HMS);
    }

    @Override
    public void onMessageReceived(RemoteMessage remoteMessage) {
        super.onMessageReceived(remoteMessage);
        CountlyPush.Message message = CountlyPush.decodeMessage(remoteMessage.getDataOfMap());
        if (message != null) {
            message.recordAction(getApplicationContext());
            CountlyPush.displayMessage(getApplicationContext(), message, R.drawable.ic_message, null);
        }
    }
}
```

Initialize `CountlyPush` with HMS as the preferred provider, then initialize the Countly SDK:

```java
// In your Application.onCreate()
CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this)
    .setProvider(Countly.CountlyMessagingProvider.HMS);
CountlyPush.init(countlyConfigPush);

CountlyConfig config = new CountlyConfig(this, "APP_KEY", "https://YOUR_SERVER");
Countly.sharedInstance().init(config);
```

**Flutter**

The Flutter SDK ships a built-in `FirebaseMessagingService` but does not include an HMS service. You can add HMS support by creating a native Android service in your Flutter project.

**Setup**

1. Add the HMS Push Kit dependency to your `android/app/build.gradle`. Your service uses classes of the Countly Android SDK, so also add the Countly Android SDK, with the version that your Flutter SDK version uses. The Flutter SDK CHANGELOG lists it as the underlying Android SDK version:

   ```xml
   implementation 'com.huawei.hms:push:LATEST_VERSION'
   // the underlying Android SDK version of your Flutter SDK version, 26.8.1 for Flutter SDK 26.8.0
   implementation 'ly.count.android:sdk:26.8.1'
   ```
2. Create a new Java file at `android/app/src/main/java/YOUR_PACKAGE/HuaweiMessagingService.java`:

   ```java
   package YOUR_PACKAGE;

   import com.huawei.hms.push.HmsMessageService;
   import com.huawei.hms.push.RemoteMessage;

   import ly.count.android.sdk.messaging.CountlyPush;
   import ly.count.android.sdk.Countly;

   public class HuaweiMessagingService extends HmsMessageService {

       @Override
       public void onNewToken(String token) {
           super.onNewToken(token);
           if (Countly.sharedInstance().isInitialized()) {
               CountlyPush.onTokenRefresh(token, Countly.CountlyMessagingProvider.HMS);
           }
       }

       @Override
       public void onMessageReceived(RemoteMessage remoteMessage) {
           super.onMessageReceived(remoteMessage);
           CountlyPush.Message message = CountlyPush.decodeMessage(remoteMessage.getDataOfMap());
           if (message != null) {
               CountlyPush.displayMessage(getApplicationContext(), message,
                   getApplicationContext().getApplicationInfo().icon, null);
           }
       }
   }
   ```
3. Register the service in your `android/app/src/main/AndroidManifest.xml` inside the `<application>` tag:

   ```xml
   <service
       android:name=".HuaweiMessagingService"
       android:exported="false">
       <intent-filter>
           <action android:name="com.huawei.push.action.MESSAGING_EVENT" />
       </intent-filter>
   </service>
   ```
4. Set the push token mode before SDK init as usual:

   ```java
   Countly.pushTokenType(Countly.messagingMode["PRODUCTION"]);

   CountlyConfig config = CountlyConfig("https://YOUR_SERVER", "APP_KEY");
   await Countly.initWithConfig(config);

   Countly.askForNotificationPermission();
   ```

> [!NOTE]
> The native Android SDK detects HMS via reflection. If FCM is not available on the device, it will automatically try HMS. You can keep both the built-in `CountlyMessagingService` (FCM) and your custom `HuaweiMessagingService` (HMS) registered simultaneously to support both device types.

**React Native**

The React Native SDK ships a built-in `FirebaseMessagingService` but does not include an HMS service. You can add HMS support by creating a native Android service in your React Native project.

**Setup**

1. Add the HMS Push Kit dependency to your `android/app/build.gradle`. Your service uses classes of the Countly Android SDK, so also add the Countly Android SDK, with the version that your React Native SDK version uses. The React Native SDK CHANGELOG lists it as the underlying Android SDK version:

   ```xml
   implementation 'com.huawei.hms:push:LATEST_VERSION'
   // the underlying Android SDK version of your React Native SDK version, 26.8.1 for React Native SDK 26.8.0
   implementation 'ly.count.android:sdk:26.8.1'
   ```
2. Create a new Java file at `android/app/src/main/java/YOUR_PACKAGE/HuaweiMessagingService.java`:

   ```java
   package YOUR_PACKAGE;

   import android.content.Context;

   import com.huawei.hms.push.HmsMessageService;
   import com.huawei.hms.push.RemoteMessage;

   import ly.count.android.sdk.messaging.CountlyPush;
   import ly.count.android.sdk.Countly;

   public class HuaweiMessagingService extends HmsMessageService {

       @Override
       public void onNewToken(String token) {
           super.onNewToken(token);
           if (Countly.sharedInstance().isInitialized()) {
               CountlyPush.onTokenRefresh(token, Countly.CountlyMessagingProvider.HMS);
           }
       }

       @Override
       public void onMessageReceived(RemoteMessage remoteMessage) {
           super.onMessageReceived(remoteMessage);
           CountlyPush.Message message = CountlyPush.decodeMessage(remoteMessage.getDataOfMap());
           if (message != null) {
               Context context = getApplicationContext();
               CountlyPush.displayMessage(context, message,
                   context.getApplicationInfo().icon, null);
           }
       }
   }
   ```
3. Register the service in your `android/app/src/main/AndroidManifest.xml` inside the `<application>` tag:

   ```xml
   <service
       android:name=".HuaweiMessagingService"
       android:exported="false">
       <intent-filter>
           <action android:name="com.huawei.push.action.MESSAGING_EVENT" />
       </intent-filter>
   </service>
   ```
4. Configure the SDK as usual:

   ```javascript
   import Countly from 'countly-sdk-react-native-bridge';
   import CountlyConfig from 'countly-sdk-react-native-bridge/CountlyConfig';

   const countlyConfig = new CountlyConfig("https://YOUR_SERVER", "APP_KEY");
   countlyConfig.setPushNotificationChannelInformation("Channel Name", "Channel Description");

   await Countly.initWithConfig(countlyConfig);
   ```

> [!NOTE]
> The native Android SDK detects HMS via reflection. If FCM is not available on the device, it will automatically try HMS. You can keep both the built-in `CountlyMessagingService` (FCM) and your custom `HuaweiMessagingService` (HMS) registered simultaneously to support both device types.

> [!NOTE]
> For a Flutter web app, use the Countly Flutter SDK 26.8.0 or later instead of the steps below. See Web Setup under [Push Notifications Integration](https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ6AQ5REWTYT4CB27CQ) in the Flutter SDK documentation.

Web push needs Countly Web SDK 26.8.0 or later and a site served over HTTPS (`localhost` also works for testing). It works in browsers that support the Push API: Chrome, Edge, Firefox, Opera, Samsung Internet and Safari 16.1 or later on macOS 13 or later. On iPhone and iPad (iOS/iPadOS 16.4 or later), it works only for sites added to the Home Screen. See [Browser Support and Limitations](https://support.countly.com/hc/en-us/articles/360037441932#h_01M4ZQ05CG92TYHH9DAFP0DRR9).

1. Serve the Countly service worker from your own site. Take `lib/countly_sw.js` of the SDK version your pages use, from the `countly-sdk-web` npm package or from the SDK's [GitHub repository](https://github.com/Countly/countly-sdk-web/tree/master/lib), and serve it from the root of your site, for example as `https://your-site.com/countly_sw.js`. Replace it with the new copy whenever you upgrade the SDK.
2. Give the SDK your VAPID public key during initialization:

   ```javascript
   Countly.init({
     app_key: "YOUR_APP_KEY",
     url: "https://YOUR_SERVER",
     push_vapid_public_key: "YOUR_VAPID_PUBLIC_KEY",
     // only needed if the file is not served at /countly_sw.js
     push_service_worker_path: "/countly_sw.js"
   });
   ```
3. Ask for permission from a button the visitor clicks:

   ```javascript
   document.getElementById("enable-push").addEventListener("click", function () {
     Countly.enable_push_notifications().then(function (result) {
       // result.subscribed is true on success, otherwise result.reason says why
     });
   });
   ```

> [!NOTE]
> Browsers show the notification permission prompt only while handling a click or tap. Call `enable_push_notifications` directly in the click handler, after the SDK has loaded, not through `Countly.q`. Visitors who already allowed notifications are registered again silently on later visits, and notification clicks are recorded automatically. See [Enabling Push](https://support.countly.com/hc/en-us/articles/360037441932#h_01M4ZQ05C9GR0ZG98V6G39HKF2).

> [!NOTE]
> The SDK registers `countly_sw.js` under its own scope (`/countly-push/`), so it does not interfere with a service worker your site already has. To run Countly push inside your own service worker instead, import `countly_sw.js` into it and pass its registration as `push_service_worker_registration`. See [Using Your Own Service Worker](https://support.countly.com/hc/en-us/articles/360037441932#h_01M4ZQ05CDZRPTAAEE1KV0DJHY).
