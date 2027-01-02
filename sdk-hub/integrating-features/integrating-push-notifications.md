---
title: "Integrating Push Notifications"
id: 26328315198620
url: https://support.countly.com/hc/en-us/articles/26328315198620-Integrating-Push-Notifications
section: "Integrating Features"
edited_at: 2026-12-28T10:31:43Z
---

# Integrating Push Notifications

> [!NOTE]
> This integration guide includes selected snippets from the SDK spec documentation. For more detail, always check the spec documentation of your specific SDK.

Push Notifications are a great way to keep your users engaged with your application. Countly Push Notifications gives product managers, marketers, and developers a simple way to send, manage, and analyze push notifications for applications on the world's most popular platforms - iOS, Android, Huawei devices, and web browsers.

Countly relies on platform-specific push notification providers to deliver messages:

- **APN** (Apple Push Notification service) - for iOS, iPadOS, watchOS, tvOS, and macOS apps
- **FCM** (Firebase Cloud Messaging) - for Android apps with Google Play Services
- **HMS** (Huawei Mobile Services) - for Huawei devices without Google Play Services
- **Web Push** (VAPID) - for websites, delivered through the push service of each visitor's browser

This guide walks you through the complete setup - from acquiring provider credentials and uploading them to your Countly Server, to integrating the SDK in your application.

> [!NOTE]
> **Availability:** Push Notifications are available in Countly Lite, Countly Enterprise, and as an add-on in Flex. Countly Lite has limited feature and view availability. Enterprise Edition includes additional geolocations support.

To understand how you can leverage Push Notifications in your dashboard, check the guide below:

- [Push Notification Introduction](https://support.countly.com/hc/en-us/articles/26412512035484)

### How Push Notifications Work

When a user opens your app for the first time, the Countly SDK automatically retrieves a **device token** from the respective push notification provider (Firebase or Huawei Push Kit for Android, APN for iOS) and sends it to your Countly Server for storage. A token is unique to a device, meaning it identifies that particular device.

On websites, the Web SDK creates a push subscription (the web equivalent of a device token) once the visitor allows notifications, and sends it to your Countly Server the same way.

The high-level flow is:

1. **Your App (SDK)** - retrieves a device token from the provider on first launch.
2. **APN / FCM / HMS** - issues the token to the device.
3. **Countly Server** - stores the token and uses your uploaded credentials to send notification payloads.
4. **APN / FCM / HMS** - delivers the notification to the user's device.

> [!NOTE]
> Token retrieval and submission to the Countly Server are handled **automatically** by the Countly SDK. You won't need to worry about this process once you have integrated the Countly SDK properly as shown in the steps below. On websites, your page asks the visitor for permission once, from a click; the Web SDK handles everything after that, including visitors who allowed notifications on an earlier visit.

Select your provider:

FCM

APN

HMS

Web Push

### Server Side Setup

To send push notifications to Android devices, you need a [Firebase project](https://console.firebase.google.com/) with your Android app registered and the Firebase Cloud Messaging API (V1) enabled. Countly uses the FCM HTTP v1 API, which requires a **Service Account JSON** file from your Firebase project.

1. Open the [Firebase Console](https://console.firebase.google.com/) and select your project.
2. Go to **Project Settings** (gear icon) > **Service accounts** tab.
3. Click **Generate new private key** and confirm. A JSON file will be downloaded - store it securely.
4. Ensure that the **Firebase Cloud Messaging API (V1)** is enabled for your project. You can verify this in the [Google Cloud Console API Library](https://console.cloud.google.com/apis/library/fcm.googleapis.com).
5. In the Countly Dashboard, navigate to **Management > Applications > Your App > Push NotificationsManage > General > Projects > Your project > Push Settings**. Upload the Service Account JSON file under **Android (Google FCM)**for **Android** and click **Save changesSave credentials**.

> [!WARNING]
> **Important:** Do not confuse `google-services.json` (used by the client SDK in your app) with the **Service Account JSON** (used by the server to send notifications). They are different files. The Service Account JSON is the one downloaded from the *Service accounts* tab in the Firebase Console.

To send push notifications to iOS devices, you need an active [Apple Developer Account](https://developer.apple.com/account). Countly supports two authentication methods for APN: **Auth Key (.p8)** and **Certificate (.p12)**. We strongly recommend using the Auth Key approach - it does not expire, works for both sandbox and production environments, and is simpler to manage.

**Auth Key (.p8) - Recommended**

1. Sign in to the [Apple Developer Portal](https://developer.apple.com/account) and navigate to **Certificates, Identifiers & Profiles > Keys**.
2. Click the **+** button to create a new key. Enable **Apple Push Notifications service (APNs)**, give it a name, and click **Register**.
3. Download the `.p8` file. **You can only download this file once**, so store it securely.
4. Note the **Key ID** (shown on the key details page), your **Team ID** (found under *Membership Details*), and the **Bundle ID** of your app.
5. In the Countly Dashboard, go to **Management > Applications > Your App > Push NotificationsManage > General > Projects > Your project > Push Settings**. Upload the `.p8` file, and fill in the Key ID, Team ID, and Bundle ID fields. Click **Save changesSave credentials**.

> [!NOTE]
> Countly will validate the credentials by initiating a test connection to APN. If validation fails, double-check that the Key ID, Team ID, and Bundle ID are correct.

**Certificate (.p12)**

If you need to use the certificate-based approach, you will need a **Universal (Sandbox & Production)** push certificate exported as a `.p12` file **without a password**.

1. In the [Apple Developer Portal](https://developer.apple.com/account), navigate to **Certificates, Identifiers & Profiles > Certificates**.
2. Click **+** and choose **Apple Push Notification service SSL (Sandbox & Production)**.
3. Select the App ID for your application and follow the wizard to generate the certificate.
4. Download the certificate and install it in your Keychain.
5. In Keychain Access, find the certificate, expand it to reveal the private key, select both, right-click and choose **Export 2 items...** as a `.p12` file. **Do not set a password**.
6. Upload the `.p12` file to the Countly Dashboard under **Management > Applications > Your App > Push NotificationsManage > General > Projects > Your project > Push Settings**.

> [!WARNING]
> **Note:** Certificates expire after one year and must be renewed. Auth Keys do not expire. Countly does not support development-only certificates - always use a Universal (Sandbox & Production) certificate.

To send push notifications to Huawei devices, you need a [Huawei AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) project with Push Kit enabled.

1. Sign in to [Huawei AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), select your project, and navigate to **Grow > Push Kit**.
2. Enable **Push Kit** if it is not already enabled.
3. Navigate to **Project settings > General information** to find your **App ID** and **App Secret** (under *App information*).
4. In the Countly Dashboard, navigate to **Management > Applications > Your App > Push NotificationsManage > General > Projects > Your project > Push Settings**. Enter the App ID and App Secret under **Android (Huawei Push Kit)**for **Huawei** and click **Save changesSave credentials**.

To send push notifications to websites, Countly uses the standard Web Push service of each browser, authenticated with a VAPID key pair. You do not need an account with a push provider: Countly generates the keys for you. Web push needs Countly 26.10 or later, set up in the new dashboard.

1. In the Countly Dashboard, go to **Manage > Projects**, select your project and open its **Settings**. Under **Push Settings**, click **Configure** next to **Web Push (VAPID)**.
2. Enter a **Contact (VAPID subject)**: a `mailto:` address or an `https://` URL the push services can use to reach you.
3. Click **Generate keypair**, then **Download keys** and store the file securely.
4. Click **Save credentials**.
5. Click **Copy public key**. You will give this VAPID public key to the Web SDK in the SDK side setup.

> [!WARNING]
> **Important:** The private key cannot be recovered from the dashboard after you save. If it is lost, or if you generate new keys, existing subscribers stop receiving notifications until they visit your site again: with the new public key set as `push_vapid_public_key`, the Web SDK moves returning visitors who allowed notifications to the new key.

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

### User Consent

If your app requires GDPR compliance or uses Countly's consent management feature, you must grant the **push** consent for push notifications to function. Without this consent, the SDK will not send the device token to the server.

**Android**

```java
// Give push consent during initialization
config.setConsentEnabled(new String[]{"push"});

// Or after initialization
Countly.sharedInstance().consent().giveConsent(new String[]{"push"});

// Revoke consent
Countly.sharedInstance().consent().removeConsent(new String[]{"push"});
```

**iOS**

```objectivec
// Give push consent during initialization
config.consents = @[CLYConsentPushNotifications];

// Or after initialization
[Countly.sharedInstance giveConsentForFeature:CLYConsentPushNotifications];

// Revoke consent
[Countly.sharedInstance cancelConsentForFeature:CLYConsentPushNotifications];
```

**Swift**

```swift
// Give push consent during initialization
config.consents = [.pushNotifications]

// Or after initialization
Countly.shared.consent.giveConsent(for: .pushNotifications)

// Revoke consent
Countly.shared.consent.cancelConsent(for: .pushNotifications)
```

**Flutter**

```java
// Give push consent during initialization
config.setConsentEnabled([CountlyConsent.push]);

// Or after initialization
Countly.giveConsent([CountlyConsent.push]);

// Revoke consent
Countly.removeConsent([CountlyConsent.push]);
```

**React Native**

```javascript
// Give push consent during initialization
countlyConfig.giveConsent(["push"]);

// Or after initialization
Countly.giveConsent(["push"]);

// Revoke consent
Countly.removeConsent(["push"]);
```

**Unity**

```csharp
// Give push consent during initialization
configuration.GiveConsent(new Consents[] { Consents.Push });

// Revoke consent
Countly.Instance.Consents.RemoveConsent(new Consents[] { Consents.Push });
```

**Web**

```javascript
// Require consent during initialization
Countly.init({
  app_key: "YOUR_APP_KEY",
  url: "https://YOUR_SERVER",
  require_consent: true
});

// Give push consent
Countly.add_consent("push");

// Revoke consent (also unsubscribes the browser from push notifications)
Countly.remove_consent("push");
```

> [!NOTE]
> The Countly SDK does not persistently store the status of given consents except for push notifications. You are expected to handle receiving consent from end-users using proper UIs depending on your app's context, and call the `giveConsent` method on each app launch depending on the permissions you managed to get from the end-users. The Web SDK does not store any consent, push included: give the consents again on every page load.

#### Separating Marketing and Informative Push Notifications

SDK consent acts as a channel-wide gate. When the `push` consent is not granted, no notifications reach the device, including informative ones such as transaction receipts or service status updates. To deliver informative push to every user while reserving marketing pushes for opted-in users, grant SDK consent unconditionally and segment campaigns on the server through a custom user property.

1. **Grant SDK consent unconditionally.** Regardless of the user's marketing preference, grant the `push` consent shown above. This keeps the device eligible to receive any push notification, whether informative or marketing.
2. **Track the marketing preference as a custom user property.** When the user accepts or declines marketing communications in your app, record that decision as a user property such as `marketing_consent`:

   ```java
   // Android
   Countly.sharedInstance().userProfile().setProperty("marketing_consent", "true");
   Countly.sharedInstance().userProfile().save();
   ```

   Equivalent user-profile methods exist in every Countly SDK. See the User Profile section of the SDK documentation for your platform.
3. **Segment campaigns in Countly.** Use `marketing_consent` as a segmentation filter when creating a push notification:

   - **Informative campaigns** (transactional messages, service updates): no filter on `marketing_consent`, so every push-enabled user is reachable.
   - **Marketing campaigns** (promotions, news): filter by `marketing_consent = "true"`, so only opted-in users receive them.

> [!WARNING]
> Set `marketing_consent` explicitly for every user during onboarding, even when the user skips the consent prompt. If the property is never recorded, those users may unintentionally pass through marketing filters depending on how the dashboard condition is configured.

### Testing Push Notifications

After completing both the server-side credential upload and SDK integration, follow these steps to verify everything is working:

1. **Run your app** on a physical device (push notifications do not work on most simulators/emulators). On iOS, accept the notification permission prompt when it appears.
2. **Check the Countly Dashboard.** Navigate to **Push Notifications**. You should see at least 1 push-enabled user for your platform. This confirms that the device token was successfully sent to the Countly Server.
3. **Send a test notification.** Click **+ New Message**, select the platform, compose a message, and choose **Send to test users**. The notification should appear on your test device within seconds.
4. **Websites:** open your site over HTTPS (or on `localhost`) in a supported browser, click the button that calls `enable_push_notifications` and allow notifications. In the new dashboard, create a push with **New push**, select **Web** and send it to your test users. With `debug: true`, the browser console shows each step, including the service worker's lines marked `[SW]`.

> [!NOTE]
> **Test users** can be defined in the Countly Dashboard under **Management > Applications > Your App > Push NotificationsManage > General > Projects > Your project > Push Settings**. This allows you to send test push notifications to specific devices before targeting your full audience.

### Troubleshooting & FAQ

For common issues, error codes, and frequently asked questions about push notifications, see our dedicated troubleshooting page:

- [Push Notifications Troubleshooting & FAQ](https://support.countly.com/hc/en-us/articles/22713884683164)

For the full Push Notifications reference, check the SDK documentation of your platform:

- [Android](https://support.countly.com/hc/en-us/articles/360037754031#h_01HAVQDM5TNGS4ZR4109W4S5TK)
- [Swift](https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNEVMYZF3H97C1CFEYEN)
- [iOS](https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RQD3WBN560GAKTB77T)
- [Flutter](https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ6K5T1NRS29Z3Y8WSY)
- [React Native](https://support.countly.com/hc/en-us/articles/360037813231#01JJ4DBW377XGBDH1A3YZ4AYNJ)
- [Unity](https://support.countly.com/hc/en-us/articles/360037813851#h_01HABTZ3157PQZHXH7YT210DJQ)
- [Web](https://support.countly.com/hc/en-us/articles/360037441932#h_01M4ZQ05C7VEDVPND6JAGJF671)
