---
title: "Integrating Push Notifications"
id: 26328315198620
url: https://support.countly.com/hc/en-us/articles/26328315198620-Integrating-Push-Notifications
section: "Integrating Features"
edited_at: 2026-11-12T08:19:02Z
---

<style>
    /* Cards: keep the theme's look and the whole-card click target if the editor moves the link inside the card */
    .card-grid > .card { flex: 1 1 calc(50% - 16px); max-width: calc(50% - 16px); box-sizing: border-box; position: relative; }
    .card-grid.three-cols > .card { flex: 1 1 calc(33.333% - 16px); max-width: calc(33.333% - 16px); }
    .card-icon a, .card-icon a:hover, .card-icon a:focus { color: inherit; text-decoration: none; }
    .card-text a, .card-text a:hover, .card-text a:focus { color: var(--color-text-primary, #333); text-decoration: none; }
    .card-text a::after { content: ""; position: absolute; top: 0; right: 0; bottom: 0; left: 0; }
    @media (max-width: 768px) {
      .card-grid > .card { flex: 1 1 100%; max-width: 100%; }
    }
  </style><div class="callout callout--info"><p>This integration guide includes selected snippets from the SDK spec documentation. For more detail, always check the spec documentation of your specific SDK.</p></div><p>Push Notifications are a great way to keep your users engaged with your application. Countly Push Notifications gives product managers, marketers, and developers a simple way to send, manage, and analyze push notifications for applications on the world's most popular platforms - iOS, Android, Huawei devices, and web browsers.</p><p>Countly relies on platform-specific push notification providers to deliver messages:</p><ul>
<li data-list-item-id="eaba86135187cf30cfd98459914ea4206">
<strong>APN</strong> (Apple Push Notification service) - for iOS, iPadOS, watchOS, tvOS, and macOS apps</li>
<li data-list-item-id="ed5ce4306c04bb1c0496cf49e6bf39884">
<strong>FCM</strong> (Firebase Cloud Messaging) - for Android apps with Google Play Services</li>
<li data-list-item-id="ee4dc55fa3131f5bcec61bcd28569a03a">
<strong>HMS</strong> (Huawei Mobile Services) - for Huawei devices without Google Play Services</li>
<li data-list-item-id="eafcea4491194a9545203301c5381ae05">
<strong>Web Push</strong> (VAPID) - for websites, delivered through the push service of each visitor's browser</li>
</ul><p>This guide walks you through the complete setup - from acquiring provider credentials and uploading them to your Countly Server, to integrating the SDK in your application.</p><div class="callout callout--info"><p><strong>Availability:</strong> Push Notifications are available in Countly Lite, Countly Enterprise, and as an add-on in Flex. Countly Lite has limited feature and view availability. Enterprise Edition includes additional geolocations support.</p></div><p>To understand how you can leverage Push Notifications in your dashboard, check the guide below:</p><div class="card-grid">
  <a href="https://support.countly.com/hc/en-us/articles/26412512035484" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-solid fa-bell"></em></div>
      <p class="card-text">Push Notification Introduction</p>
    </div>
  </a>
</div><h2 id="h_01_how_push_works">How Push Notifications Work</h2><p>When a user opens your app for the first time, the Countly SDK automatically retrieves a <strong>device token</strong> from the respective push notification provider (Firebase or Huawei Push Kit for Android, APN for iOS) and sends it to your Countly Server for storage. A token is unique to a device, meaning it identifies that particular device.</p><p>On websites, the Web SDK creates a push subscription (the web equivalent of a device token) once the visitor allows notifications, and sends it to your Countly Server the same way.</p><p>The high-level flow is:</p><ol>
<li data-list-item-id="ee46a53fa5d74e10fb0e4131a29ddd5f2">
<strong>Your App (SDK)</strong> - retrieves a device token from the provider on first launch.</li>
<li data-list-item-id="e775132e3c07b1582c15293381b1d1bf7">
<strong>APN / FCM / HMS</strong> - issues the token to the device.</li>
<li data-list-item-id="ee44033f543796bec6b9b6faa0d83f6c3">
<strong>Countly Server</strong> - stores the token and uses your uploaded credentials to send notification payloads.</li>
<li data-list-item-id="e0979c4079ffb33cddbe923c881053c8c">
<strong>APN / FCM / HMS</strong> - delivers the notification to the user's device.</li>
</ol><div class="callout callout--info"><p>Token retrieval and submission to the Countly Server are handled <strong>automatically</strong> by the Countly SDK. You won't need to worry about this process once you have integrated the Countly SDK properly as shown in the steps below. On websites, your page asks the visitor for permission once, from a click; the Web SDK handles everything after that, including visitors who allowed notifications on an earlier visit.</p></div><p>Select your provider:</p><style>
    .provider-tabs {
      display: flex;
      flex-wrap: wrap;
      flex-direction: row;
    }
    .provider-tab {
      padding: 10px 20px;
      cursor: pointer;
      font-size: var(--text-base, 1rem);
      font-family: var(--font-family-body, 'Plus Jakarta Sans', sans-serif);
      font-weight: var(--font-weight-bold, 600);
      color: var(--color-text-secondary, #646f7f);
      border: none;
      border-bottom: 3px solid transparent;
      background: none;
      transition: all 0.15s ease;
    }
    .provider-tab:hover {
      color: var(--color-text-primary, #151515);
    }
    .provider-tab.active {
      color: var(--color-brand-primary, #21b566);
      border-bottom-color: var(--color-brand-primary, #21b566);
    }
    .provider-content { display: none; }
    .provider-content.active { display: block; }
  </style><div class="provider-tabs" id="providerTabs">
<div class="provider-tab active" data-provider="fcm">FCM</div>
<div class="provider-tab" data-provider="apn">APN</div>
<div class="provider-tab" data-provider="hms">HMS</div>
<div class="provider-tab" data-provider="web">Web Push</div>
</div><h2 id="h_01_server_side_setup">Server Side Setup</h2><div class="provider-content active" data-provider="fcm">
<p>To send push notifications to Android devices, you need a <a href="https://console.firebase.google.com/" target="_blank" rel="noopener noreferrer">Firebase project</a> with your Android app registered and the Firebase Cloud Messaging API (V1) enabled. Countly uses the FCM HTTP v1 API, which requires a <strong>Service Account JSON</strong> file from your Firebase project.</p>
<ol>
<li data-list-item-id="e8b175dd7f15fff342ba513d258759f09">Open the <a href="https://console.firebase.google.com/" target="_blank" rel="noopener noreferrer">Firebase Console</a> and select your project.</li>
<li data-list-item-id="e1d0afd5c6abffbb008d0270584b30488">Go to <strong>Project Settings</strong> (gear icon) &gt; <strong>Service accounts</strong> tab.</li>
<li data-list-item-id="ee5d8661e601057e1f978dacb347516c7">Click <strong>Generate new private key</strong> and confirm. A JSON file will be downloaded - store it securely.</li>
<li data-list-item-id="e109831d37ffeec798c52c959d08530d0">Ensure that the <strong>Firebase Cloud Messaging API (V1)</strong> is enabled for your project. You can verify this in the <a href="https://console.cloud.google.com/apis/library/fcm.googleapis.com" target="_blank" rel="noopener noreferrer">Google Cloud Console API Library</a>.</li>
<li data-list-item-id="e44c7df49a31f32ae463ca1a37989f5d4">In the Countly Dashboard, navigate to <strong>Management &gt; Applications &gt; Your App &gt; Push Notifications</strong>. Upload the Service Account JSON file under the FCM section and click <strong>Save changes</strong>.</li>
</ol>
<div class="callout callout--warning"><p><strong>Important:</strong> Do not confuse <code>google-services.json</code> (used by the client SDK in your app) with the <strong>Service Account JSON</strong> (used by the server to send notifications). They are different files. The Service Account JSON is the one downloaded from the <em>Service accounts</em> tab in the Firebase Console.</p></div>
</div><div class="provider-content" data-provider="apn">
<p>To send push notifications to iOS devices, you need an active <a href="https://developer.apple.com/account" target="_blank" rel="noopener noreferrer">Apple Developer Account</a>. Countly supports two authentication methods for APN: <strong>Auth Key (.p8)</strong> and <strong>Certificate (.p12)</strong>. We strongly recommend using the Auth Key approach - it does not expire, works for both sandbox and production environments, and is simpler to manage.</p>
<div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Auth Key (.p8) - Recommended</span> <span class="tabs-link">Certificate (.p12)</span>
</div>
<div class="tab">
<ol>
<li data-list-item-id="e136a63867bb81b2678713c34b0b0e943">Sign in to the <a href="https://developer.apple.com/account" target="_blank" rel="noopener noreferrer">Apple Developer Portal</a> and navigate to <strong>Certificates, Identifiers &amp; Profiles &gt; Keys</strong>.</li>
<li data-list-item-id="e5681303bd90f5831389dafb98b7c7a96">Click the <strong>+</strong> button to create a new key. Enable <strong>Apple Push Notifications service (APNs)</strong>, give it a name, and click <strong>Register</strong>.</li>
<li data-list-item-id="ef5081ff78d47306fda0a105e7e1171c8">Download the <code>.p8</code> file. <strong>You can only download this file once</strong>, so store it securely.</li>
<li data-list-item-id="ec1aa2a1a1cc52f43f4c4ac4dab3e1f7a">Note the <strong>Key ID</strong> (shown on the key details page), your <strong>Team ID</strong> (found under <em>Membership Details</em>), and the <strong>Bundle ID</strong> of your app.</li>
<li data-list-item-id="e3300ecb074fed09dac7ed4c84af023d3">In the Countly Dashboard, go to <strong>Management &gt; Applications &gt; Your App &gt; Push Notifications</strong>. Upload the <code>.p8</code> file, and fill in the Key ID, Team ID, and Bundle ID fields. Click <strong>Save changes</strong>.</li>
</ol>
<div class="callout callout--info"><p>Countly will validate the credentials by initiating a test connection to APN. If validation fails, double-check that the Key ID, Team ID, and Bundle ID are correct.</p></div>
</div>
<div class="tab is-hidden">
<p>If you need to use the certificate-based approach, you will need a <strong>Universal (Sandbox &amp; Production)</strong> push certificate exported as a <code>.p12</code> file <strong>without a password</strong>.</p>
<ol>
<li data-list-item-id="eb042ed6c8726a77ad9a091c011496d42">In the <a href="https://developer.apple.com/account" target="_blank" rel="noopener noreferrer">Apple Developer Portal</a>, navigate to <strong>Certificates, Identifiers &amp; Profiles &gt; Certificates</strong>.</li>
<li data-list-item-id="e3fd4b47d01b190cf561da490a1626412">Click <strong>+</strong> and choose <strong>Apple Push Notification service SSL (Sandbox &amp; Production)</strong>.</li>
<li data-list-item-id="e4079abe6e40909007278a1a2c67a4c0a">Select the App ID for your application and follow the wizard to generate the certificate.</li>
<li data-list-item-id="ea8ca63db4b3ade6a2dfb1f215b9f78ac">Download the certificate and install it in your Keychain.</li>
<li data-list-item-id="e7c05281d42e73ff71eb02e54d8f99972">In Keychain Access, find the certificate, expand it to reveal the private key, select both, right-click and choose <strong>Export 2 items...</strong> as a <code>.p12</code> file. <strong>Do not set a password</strong>.</li>
<li data-list-item-id="e248beda50cc409f85c2ca3db14933095">Upload the <code>.p12</code> file to the Countly Dashboard under <strong>Management &gt; Applications &gt; Your App &gt; Push Notifications</strong>.</li>
</ol>
<div class="callout callout--warning"><p><strong>Note:</strong> Certificates expire after one year and must be renewed. Auth Keys do not expire. Countly does not support development-only certificates - always use a Universal (Sandbox &amp; Production) certificate.</p></div>
</div>
</div>
</div><div class="provider-content" data-provider="hms">
<p>To send push notifications to Huawei devices, you need a <a href="https://developer.huawei.com/consumer/en/service/josp/agc/index.html" target="_blank" rel="noopener noreferrer">Huawei AppGallery Connect</a> project with Push Kit enabled.</p>
<ol>
<li data-list-item-id="e44548e0d8fe8673aeb93c174d9e84f08">Sign in to <a href="https://developer.huawei.com/consumer/en/service/josp/agc/index.html" target="_blank" rel="noopener noreferrer">Huawei AppGallery Connect</a>, select your project, and navigate to <strong>Grow &gt; Push Kit</strong>.</li>
<li data-list-item-id="ee6336ac2a58cff21ecae7700784bc1c0">Enable <strong>Push Kit</strong> if it is not already enabled.</li>
<li data-list-item-id="e1d03ab7e8d7b1bca0c9dcf65da0980dc">Navigate to <strong>Project settings &gt; General information</strong> to find your <strong>App ID</strong> and <strong>App Secret</strong> (under <em>App information</em>).</li>
<li data-list-item-id="e17efe6082ed561e92ca89119354f4578">In the Countly Dashboard, navigate to <strong>Management &gt; Applications &gt; Your App &gt; Push Notifications</strong>. Enter the App ID and App Secret under the HMS section and click <strong>Save changes</strong>.</li>
</ol>
</div><div class="provider-content" data-provider="web">
<p>To send push notifications to websites, Countly uses the standard Web Push service of each browser, authenticated with a VAPID key pair. You do not need an account with a push provider: Countly generates the keys for you. Web push needs Countly 26.10 or later, set up in the new dashboard.</p>
<ol>
<li data-list-item-id="e6fce712f06005c108c95970991b26b48">In the Countly Dashboard, go to <strong>Manage &gt; Projects</strong>, select your project and open its <strong>Settings</strong>. Under <strong>Push Settings</strong>, click <strong>Configure</strong> next to <strong>Web Push (VAPID)</strong>.</li>
<li data-list-item-id="e72fab63a5797210c65ae2b4c8a23d20a">Enter a <strong>Contact (VAPID subject)</strong>: a <code>mailto:</code> address or an <code>https://</code> URL the push services can use to reach you.</li>
<li data-list-item-id="e4b032bbb82180368a5d5cf5bfc73fed2">Click <strong>Generate keypair</strong>, then <strong>Download keys</strong> and store the file securely.</li>
<li data-list-item-id="e6bb4dc14f6bb6e8717b081ac8cbddb66">Click <strong>Save credentials</strong>.</li>
<li data-list-item-id="e6170dd58d4d553a7f13a72ac7f3fae9f">Click <strong>Copy public key</strong>. You will give this VAPID public key to the Web SDK in the SDK side setup.</li>
</ol>
<div class="callout callout--warning"><p><strong>Important:</strong> The private key cannot be recovered from the dashboard after you save. If it is lost, or if you generate new keys, existing subscribers stop receiving notifications until they visit your site again: with the new public key set as <code>push_vapid_public_key</code>, the Web SDK moves returning visitors who allowed notifications to the new key.</p></div>
</div><h2 id="h_01_sdk_side_setup">SDK Side Setup</h2><div class="callout callout--info"><p>All code samples assume you have already integrated the Countly SDK into your project. If you haven't, please refer to the <a href="https://support.countly.com/hc/en-us/articles/900000908046-Getting-Started-with-SDKs" target="_blank" rel="noopener noreferrer">Getting Started with SDKs</a> guide first.</p></div><div class="provider-content active" data-provider="fcm">
<p>Select an SDK:</p>
<div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Android</span> <span class="tabs-link">Flutter</span> <span class="tabs-link">React Native</span> <span class="tabs-link">Unity</span>
</div>
<div class="tab">
<p>Make sure you have followed <a href="https://firebase.google.com/docs/android/setup" target="_blank" rel="noopener noreferrer">Google's guide for adding Firebase to your project</a>. Then add the Firebase Messaging dependency to your app-level <code>build.gradle</code>:</p>
<pre class="wysiwyg-code-block"><code class="language-java">// app/build.gradle
// use the latest firebase-messaging version that is available
implementation 'com.google.firebase:firebase-messaging:LATEST_VERSION'</code></pre>
<p>Add a service definition to your <code>AndroidManifest.xml</code>:</p>
<pre class="wysiwyg-code-block"><code class="language-xml">&lt;service android:name=".DemoFirebaseMessagingService"&gt;
    &lt;intent-filter&gt;
        &lt;action android:name="com.google.firebase.MESSAGING_EVENT" /&gt;
    &lt;/intent-filter&gt;
&lt;/service&gt;</code></pre>
<p>Add a class for the service:</p>
<pre class="wysiwyg-code-block"><code class="language-java">public class DemoFirebaseMessagingService extends FirebaseMessagingService {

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
}</code></pre>
<p>Initialize <code>CountlyPush</code> in your <code>Application</code> class. Then initialize the Countly SDK as usual:</p>
<pre class="wysiwyg-code-block"><code class="language-java">// In your Application.onCreate()
CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this);
CountlyPush.init(countlyConfigPush);

CountlyConfig config = new CountlyConfig(this, "APP_KEY", "https://YOUR_SERVER");
Countly.sharedInstance().init(config);</code></pre>
<p><strong>Intent Redirection Security</strong></p>
<p>By default, the Countly Android SDK enables additional intent redirection checks to protect against <a href="https://support.google.com/faqs/answer/9267555" target="_blank" rel="noopener noreferrer">Intent Redirection Vulnerability</a>. You can allowlist specific intents if needed:</p>
<pre class="wysiwyg-code-block"><code class="language-java">CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this)
    .setAllowedIntentClassNames(allowedClassNames)
    .setAllowedIntentPackageNames(allowedPackageNames);
CountlyPush.init(countlyConfigPush);</code></pre>
</div>
<div class="tab is-hidden">
<p>This section covers the Android (FCM) side of Flutter push notification setup. For the iOS (APNs) side, select the <strong>APN</strong> provider tab above.</p>
<p><strong>SDK Configuration</strong></p>
<p>Set the push token mode <strong>before</strong> initializing the SDK:</p>
<pre class="wysiwyg-code-block"><code class="language-java">Countly.pushTokenType(Countly.messagingMode["PRODUCTION"]);

CountlyConfig config = CountlyConfig("https://YOUR_SERVER", "APP_KEY");
await Countly.initWithConfig(config);

Countly.askForNotificationPermission();</code></pre>
<p><strong>Setup</strong></p>
<ol>
<li data-list-item-id="e0319d59906dc0ca59b03b4b4a8ca3290">Place <code>google-services.json</code> in your <code>android/app/</code> directory.</li>
<li data-list-item-id="e083405f8eb107638c035694b2a3ba7f9">
<p>Add the following at the bottom of <code>android/app/build.gradle</code>:</p>
<pre class="wysiwyg-code-block"><code class="language-xml">// At the bottom of the file
apply plugin: 'com.google.gms.google-services'</code></pre>
</li>
<li data-list-item-id="e20275c486e05146627a564a74c3a4ea9">
<p>Add the Countly messaging service to your <code>android/app/src/main/AndroidManifest.xml</code> inside the <code>&lt;application&gt;</code> tag:</p>
<pre class="wysiwyg-code-block"><code class="language-xml">&lt;service android:name="ly.count.dart.countly_flutter.CountlyMessagingService"&gt;
    &lt;intent-filter&gt;
        &lt;action android:name="com.google.firebase.MESSAGING_EVENT" /&gt;
    &lt;/intent-filter&gt;
&lt;/service&gt;</code></pre>
</li>
</ol>
</div>
<div class="tab is-hidden">
<p>This section covers the Android (FCM) side of React Native push notification setup. For the iOS (APNs) side, select the <strong>APN</strong> provider tab above.</p>
<p><strong>SDK Configuration</strong></p>
<pre class="wysiwyg-code-block"><code class="language-javascript">import Countly from 'countly-sdk-react-native-bridge';
import CountlyConfig from 'countly-sdk-react-native-bridge/CountlyConfig';

const countlyConfig = new CountlyConfig("https://YOUR_SERVER", "APP_KEY");

// Android: Set notification channel info
countlyConfig.setPushNotificationChannelInformation(
  "Channel Name",
  "Channel Description"
);

await Countly.initWithConfig(countlyConfig);</code></pre>
<p><strong>Setup</strong></p>
<ol>
<li data-list-item-id="e8eb63a9ad7a7f605873171f469747ee4">Place <code>google-services.json</code> in <code>android/app/</code>.</li>
<li data-list-item-id="ebfc61f0ee1e61ea846cb605af54a71e0">
<p>Add the following at the bottom of <code>android/app/build.gradle</code>:</p>
<pre class="wysiwyg-code-block"><code class="language-java">apply plugin: 'com.google.gms.google-services'</code></pre>
</li>
</ol>
<p> </p>
<div class="callout callout--warning"><p><strong>Multiple messaging services:</strong> If you use other plugins for push notifications alongside Countly, you need to handle multiple FCM services. Please follow the instructions from the <a href="https://support.countly.com/hc/en-us/articles/360037813231-React-Native-Bridge" target="_blank" rel="noopener noreferrer">React Native Bridge documentation</a>.</p></div>
<p><strong>Intent Redirection Security</strong></p>
<p>By default, additional intent redirection protection is enabled. You can disable it if needed (not recommended):</p>
<pre class="wysiwyg-code-block"><code class="language-javascript">countlyConfig.disableAdditionalIntentRedirectionChecks();</code></pre>
</div>
<div class="tab is-hidden">
<p>The Countly Unity SDK uses FCM for Android. It does <strong>not</strong> support Huawei Push Kit. For the iOS (APNs) side, select the <strong>APN</strong> provider tab above.</p>
<p><strong>SDK Configuration</strong></p>
<pre class="wysiwyg-code-block"><code class="language-csharp">CountlyConfiguration configuration = new CountlyConfiguration("APP_KEY", "https://YOUR_SERVER");

// Set notification mode
configuration.SetNotificationMode(TestMode.ProductionToken);

Countly.Instance.Init(configuration);</code></pre>
<p><strong>Setup</strong></p>
<ol>
<li data-list-item-id="ed60e53e071f060a7d43092356d270d06">Download <code>google-services.json</code> from your Firebase Console.</li>
<li data-list-item-id="ecc4a13079f18be704c68ad147350c0b0">Convert it to <code>google-services.xml</code>. You can use an <a href="https://dandar3.github.io/android/google-services-json-to-xml.html" target="_blank" rel="noopener noreferrer">online converter</a>.</li>
<li data-list-item-id="e0f4b054e85c888320d3279c24915e27d">Place the XML file in <code>Assets/Plugins/Android/Notifications/res/values/</code> (replace the existing file if necessary).</li>
</ol>
<p><strong>Removing Dependencies</strong></p>
<p>If you don't need push notifications on Android, delete the <code>Assets/Plugins/Android/Notifications</code> folder. Re-import the Unity package to restore. Don't forget to change the notification mode to <code>TestMode.None</code> after removing push notification dependencies.</p>
</div>
</div>
</div><div class="provider-content" data-provider="apn">
<p>Select an SDK:</p>
<div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">iOS</span> <span class="tabs-link">Swift</span> <span class="tabs-link">Flutter</span> <span class="tabs-link">React Native</span> <span class="tabs-link">Unity</span>
</div>
<div class="tab">
<p><strong>Xcode Configuration</strong></p>
<p>Under the <strong>Signing &amp; Capabilities</strong> section of Xcode, enable the following for your target:</p>
<ol>
<li data-list-item-id="e415b40f078962a67a72a7310728bb7d6">Click <strong>+ Capability</strong> and add <strong>Push Notifications</strong>.</li>
<li data-list-item-id="ee9ef53da8768ad254c7c359a35edec4c">Click <strong>+ Capability</strong> again and add <strong>Background Modes</strong>. Enable <strong>Remote notifications</strong>.</li>
</ol>
<p><strong>SDK Initialization</strong></p>
<p>Start Countly in the <code>application:didFinishLaunchingWithOptions:</code> method of your app. Do not forget to specify <code>CLYPushNotifications</code> in the features array on the <code>CountlyConfig</code> object:</p>
<pre class="wysiwyg-code-block"><code class="language-objectivec">#import "Countly.h"

- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary *)launchOptions
{
    CountlyConfig* config = CountlyConfig.new;
    config.appKey = @"APP_KEY";
    config.host = @"https://YOUR_COUNTLY_SERVER";
    config.features = @[CLYPushNotifications];
    [Countly.sharedInstance startWithConfig:config];

    return YES;
}</code></pre>
<p><strong>Note:</strong> Make sure you start Countly iOS SDK on the main thread.</p>
<div class="callout callout--info"><p>The Countly iOS SDK handles everything automatically - requesting notification permission, retrieving the device token, processing incoming notifications, and managing Notification Service Extensions for rich push (media attachments and custom action buttons).</p></div>
</div>
<div class="tab is-hidden">
<p><strong>Xcode Configuration</strong></p>
<p>Under the <strong>Signing &amp; Capabilities</strong> section of Xcode, enable the following for your target:</p>
<ol>
<li data-list-item-id="ed6ac8bbd4e4d8a08aa0379fa8f46dc5c">Click <strong>+ Capability</strong> and add <strong>Push Notifications</strong>.</li>
<li data-list-item-id="e9c734dfcf4f8a1a53b696f756fc197a8">Click <strong>+ Capability</strong> again and add <strong>Background Modes</strong>. Enable <strong>Remote notifications</strong>.</li>
</ol>
<p><strong>SDK Initialization</strong></p>
<p>Start Countly as early as possible, on the main thread, with <code>.pushNotifications</code> in the <code>features</code> of the <code>CountlyConfig</code> object. Then ask for the user's permission when it suits your app:</p>
<pre class="wysiwyg-code-block"><code class="language-swift">import Countly

let config = CountlyConfig(appKey: "APP_KEY", host: "https://YOUR_COUNTLY_SERVER")
config.features = [.pushNotifications]
Countly.shared.start(with: config)

Countly.shared.push.askForNotificationPermission()</code></pre>
<div class="callout callout--info"><p>The Countly Swift SDK handles the device token, incoming notifications, and taps automatically on iOS, visionOS, and macOS. For action buttons and media attachments, add a notification service extension that uses the <code>CountlyNotificationService</code> library, as described in the Swift SDK documentation.</p></div>
</div>
<div class="tab is-hidden">
<p>This section covers the iOS (APNs) side of Flutter push notification setup. For the Android (FCM) side, select the <strong>FCM</strong> provider tab above.</p>
<p><strong>SDK Configuration</strong></p>
<p>Set the push token mode <strong>before</strong> initializing the SDK:</p>
<pre class="wysiwyg-code-block"><code class="language-java">Countly.pushTokenType(Countly.messagingMode["PRODUCTION"]);

CountlyConfig config = CountlyConfig("https://YOUR_SERVER", "APP_KEY");
await Countly.initWithConfig(config);

Countly.askForNotificationPermission();</code></pre>
<p><strong>Setup</strong></p>
<p>Open the iOS project in Xcode (<code>ios/Runner.xcworkspace</code>) and add the <strong>Push Notifications</strong> capability and enable the <strong>Remote notifications</strong> background mode, as described in the iOS section.</p>
</div>
<div class="tab is-hidden">
<p>This section covers the iOS (APNs) side of React Native push notification setup. For the Android (FCM) side, select the <strong>FCM</strong> provider tab above.</p>
<p><strong>SDK Configuration</strong></p>
<pre class="wysiwyg-code-block"><code class="language-javascript">import Countly from 'countly-sdk-react-native-bridge';
import CountlyConfig from 'countly-sdk-react-native-bridge/CountlyConfig';

const countlyConfig = new CountlyConfig("https://YOUR_SERVER", "APP_KEY");

// iOS: Set token type
countlyConfig.setPushTokenType(Countly.messagingMode.PRODUCTION);
// Options: PRODUCTION, DEVELOPMENT, ADHOC

await Countly.initWithConfig(countlyConfig);</code></pre>
<p><strong>Setup</strong></p>
<p>Open the iOS project in Xcode and add the <strong>Push Notifications</strong> capability and enable the <strong>Remote notifications</strong> background mode, as described in the iOS section.</p>
</div>
<div class="tab is-hidden">
<p>The Countly Unity SDK uses APNs for iOS. For the Android (FCM) side, select the <strong>FCM</strong> provider tab above.</p>
<p><strong>SDK Configuration</strong></p>
<pre class="wysiwyg-code-block"><code class="language-csharp">CountlyConfiguration configuration = new CountlyConfiguration("APP_KEY", "https://YOUR_SERVER");

// Set notification mode
configuration.SetNotificationMode(TestMode.ProductionToken);

Countly.Instance.Init(configuration);</code></pre>
<p><strong>Setup</strong></p>
<ol>
<li data-list-item-id="e8bb0f6fa68bc393ebc9c7b2d27cf5277">In Unity, go to <strong>Player Settings &gt; Other Settings</strong> and add the <code>COUNTLY_ENABLE_IOS_PUSH</code> symbol to <strong>Scripting Define Symbols</strong>.</li>
<li data-list-item-id="e2ea04f54d2710a762a75f744bcbeb801">After exporting the iOS project, open it in Xcode and add the <strong>Push Notifications</strong> capability.</li>
</ol>
<p><strong>Removing Dependencies</strong></p>
<p>If you don't need push notifications on iOS, delete the <code>Assets/Plugins/iOS</code> folder and remove the <code>COUNTLY_ENABLE_IOS_PUSH</code> symbol from Scripting Define Symbols. Re-import the Unity package to restore. Don't forget to change the notification mode to <code>TestMode.None</code> after removing push notification dependencies.</p>
</div>
</div>
</div><div class="provider-content" data-provider="hms">
<div class="callout callout--info"><p>The Unity SDK does not support Huawei Push Kit.</p></div>
<p>Select an SDK:</p>
<div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Android</span> <span class="tabs-link">Flutter</span> <span class="tabs-link">React Native</span>
</div>
<div class="tab">
<p>Assuming you have already integrated HMS Core into your app, add the Huawei Push Kit dependency to your app-level <code>build.gradle</code> (use the latest dependency version):</p>
<pre class="wysiwyg-code-block"><code class="language-xml">implementation 'com.huawei.hms:push:LATEST_VERSION'</code></pre>
<p>Add a service definition to <code>AndroidManifest.xml</code>:</p>
<pre class="wysiwyg-code-block"><code class="language-xml">&lt;service
    android:name=".DemoHuaweiMessagingService"
    android:exported="false"&gt;
    &lt;intent-filter&gt;
        &lt;action android:name="com.huawei.push.action.MESSAGING_EVENT" /&gt;
    &lt;/intent-filter&gt;
&lt;/service&gt;</code></pre>
<p>Add the service class:</p>
<pre class="wysiwyg-code-block"><code class="language-java">public class DemoHuaweiMessagingService extends HmsMessageService {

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
}</code></pre>
<p>Initialize <code>CountlyPush</code> with HMS as the preferred provider, then initialize the Countly SDK:</p>
<pre class="wysiwyg-code-block"><code class="language-java">// In your Application.onCreate()
CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this)
    .setProvider(Countly.CountlyMessagingProvider.HMS);
CountlyPush.init(countlyConfigPush);

CountlyConfig config = new CountlyConfig(this, "APP_KEY", "https://YOUR_SERVER");
Countly.sharedInstance().init(config);</code></pre>
</div>
<div class="tab is-hidden">
<p>The Flutter SDK ships a built-in <code>FirebaseMessagingService</code> but does not include an HMS service. You can add HMS support by creating a native Android service in your Flutter project.</p>
<p><strong>Setup</strong></p>
<ol>
<li data-list-item-id="ea7c27b07334f60a5e5558a404ba335d4">
<p>Add the HMS Push Kit dependency to your <code>android/app/build.gradle</code>:</p>
<pre class="wysiwyg-code-block"><code class="language-xml">implementation 'com.huawei.hms:push:LATEST_VERSION'</code></pre>
</li>
<li data-list-item-id="e4a49a905cd0c5f69304190249e537a87">
<p>Create a new Java file at <code>android/app/src/main/java/YOUR_PACKAGE/HuaweiMessagingService.java</code>:</p>
<pre class="wysiwyg-code-block"><code class="language-java">package YOUR_PACKAGE;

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
}</code></pre>
</li>
<li data-list-item-id="e4aa29bcb2571cd7bd209ccc7d2aa2db3">
<p>Register the service in your <code>android/app/src/main/AndroidManifest.xml</code> inside the <code>&lt;application&gt;</code> tag:</p>
<pre class="wysiwyg-code-block"><code class="language-xml">&lt;service
    android:name=".HuaweiMessagingService"
    android:exported="false"&gt;
    &lt;intent-filter&gt;
        &lt;action android:name="com.huawei.push.action.MESSAGING_EVENT" /&gt;
    &lt;/intent-filter&gt;
&lt;/service&gt;</code></pre>
</li>
<li data-list-item-id="e776466d782de6e815e41bfdc29a3d1c3">
<p>Set the push token mode before SDK init as usual:</p>
<pre class="wysiwyg-code-block"><code class="language-java">Countly.pushTokenType(Countly.messagingMode["PRODUCTION"]);

CountlyConfig config = CountlyConfig("https://YOUR_SERVER", "APP_KEY");
await Countly.initWithConfig(config);

Countly.askForNotificationPermission();</code></pre>
</li>
</ol>
<p> </p>
<div class="callout callout--info"><p>The native Android SDK detects HMS via reflection. If FCM is not available on the device, it will automatically try HMS. You can keep both the built-in <code>CountlyMessagingService</code> (FCM) and your custom <code>HuaweiMessagingService</code> (HMS) registered simultaneously to support both device types.</p></div>
</div>
<div class="tab is-hidden">
<p>The React Native SDK ships a built-in <code>FirebaseMessagingService</code> but does not include an HMS service. You can add HMS support by creating a native Android service in your React Native project.</p>
<p><strong>Setup</strong></p>
<ol>
<li data-list-item-id="e798dff704e8222e240a1e81847d52b80">
<p>Add the HMS Push Kit dependency to your <code>android/app/build.gradle</code>:</p>
<pre class="wysiwyg-code-block"><code class="language-xml">implementation 'com.huawei.hms:push:LATEST_VERSION'</code></pre>
</li>
<li data-list-item-id="ee0e2ef8c69990fe4867391b9ff287077">
<p>Create a new Java file at <code>android/app/src/main/java/YOUR_PACKAGE/HuaweiMessagingService.java</code>:</p>
<pre class="wysiwyg-code-block"><code class="language-java">package YOUR_PACKAGE;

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
}</code></pre>
</li>
<li data-list-item-id="e1f1a0dd9cfebcf2242561ff88095052e">
<p>Register the service in your <code>android/app/src/main/AndroidManifest.xml</code> inside the <code>&lt;application&gt;</code> tag:</p>
<pre class="wysiwyg-code-block"><code class="language-xml">&lt;service
    android:name=".HuaweiMessagingService"
    android:exported="false"&gt;
    &lt;intent-filter&gt;
        &lt;action android:name="com.huawei.push.action.MESSAGING_EVENT" /&gt;
    &lt;/intent-filter&gt;
&lt;/service&gt;</code></pre>
</li>
<li data-list-item-id="e59f7fa8eb33b3c0e502df56ba4bf12ab">
<p>Configure the SDK as usual:</p>
<pre class="wysiwyg-code-block"><code class="language-javascript">import Countly from 'countly-sdk-react-native-bridge';
import CountlyConfig from 'countly-sdk-react-native-bridge/CountlyConfig';

const countlyConfig = new CountlyConfig("https://YOUR_SERVER", "APP_KEY");
countlyConfig.setPushNotificationChannelInformation("Channel Name", "Channel Description");

await Countly.initWithConfig(countlyConfig);</code></pre>
</li>
</ol>
<div class="callout callout--info"><p>The native Android SDK detects HMS via reflection. If FCM is not available on the device, it will automatically try HMS. You can keep both the built-in <code>CountlyMessagingService</code> (FCM) and your custom <code>HuaweiMessagingService</code> (HMS) registered simultaneously to support both device types.</p></div>
</div>
</div>
</div><div class="provider-content" data-provider="web">
<p>Web push needs Countly Web SDK 26.8.0 or later and a site served over HTTPS (<code>localhost</code> also works for testing). It works in browsers that support the Push API: Chrome, Edge, Firefox, Opera, Samsung Internet and Safari 16.1 or later on macOS 13 or later. On iPhone and iPad (iOS/iPadOS 16.4 or later), it works only for sites added to the Home Screen. See <a href="https://support.countly.com/hc/en-us/articles/360037441932#h_01M4ZQ05CG92TYHH9DAFP0DRR9" target="_blank" rel="noopener noreferrer">Browser Support and Limitations</a>.</p>
<ol>
<li data-list-item-id="ed12ad5534af57d5b2ecd92240d63d2d4">Serve the Countly service worker from your own site. Take <code>lib/countly_sw.js</code> of the SDK version your pages use, from the <code>countly-sdk-web</code> npm package or from the SDK's <a href="https://github.com/Countly/countly-sdk-web/tree/master/lib" target="_blank" rel="noopener noreferrer">GitHub repository</a>, and serve it from the root of your site, for example as <code>https://your-site.com/countly_sw.js</code>. Replace it with the new copy whenever you upgrade the SDK.</li>
<li data-list-item-id="e31eac9a0dc300cade3fd3cd4d8789de7">
<p>Give the SDK your VAPID public key during initialization:</p>
<pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key: "YOUR_APP_KEY",
  url: "https://YOUR_SERVER",
  push_vapid_public_key: "YOUR_VAPID_PUBLIC_KEY",
  // only needed if the file is not served at /countly_sw.js
  push_service_worker_path: "/countly_sw.js"
});</code></pre>
</li>
<li data-list-item-id="e32b8085768238574f037f78a9fc8c026">
<p>Ask for permission from a button the visitor clicks:</p>
<pre class="wysiwyg-code-block"><code class="language-javascript">document.getElementById("enable-push").addEventListener("click", function () {
  Countly.enable_push_notifications().then(function (result) {
    // result.subscribed is true on success, otherwise result.reason says why
  });
});</code></pre>
</li>
</ol>
<div class="callout callout--info"><p>Browsers show the notification permission prompt only while handling a click or tap. Call <code>enable_push_notifications</code> directly in the click handler, after the SDK has loaded, not through <code>Countly.q</code>. Visitors who already allowed notifications are registered again silently on later visits, and notification clicks are recorded automatically. See <a href="https://support.countly.com/hc/en-us/articles/360037441932#h_01M4ZQ05C9GR0ZG98V6G39HKF2" target="_blank" rel="noopener noreferrer">Enabling Push</a>.</p></div>
<div class="callout callout--info"><p>The SDK registers <code>countly_sw.js</code> under its own scope (<code>/countly-push/</code>), so it does not interfere with a service worker your site already has. To run Countly push inside your own service worker instead, import <code>countly_sw.js</code> into it and pass its registration as <code>push_service_worker_registration</code>. See <a href="https://support.countly.com/hc/en-us/articles/360037441932#h_01M4ZQ05CDZRPTAAEE1KV0DJHY" target="_blank" rel="noopener noreferrer">Using Your Own Service Worker</a>.</p></div>
</div><h2 id="h_01_custom_sound">Customizing Notification Sound</h2><p>Countly supports custom notification sounds on every platform that exposes a native sound API. The sound file must be present on the device — push payloads can reference it by name or URI, but cannot link to an audio file on the internet. The device-side setup is described below per platform; sending the sound is then done from the Countly Dashboard <strong>Send sound</strong> field when creating a push notification.</p><p>Web browsers always use the system's notification sound; custom sounds are not available for web push.</p><div class="callout callout--warning"><p>Custom sound files must ship inside the app bundle (iOS) or under the Android <code>res/raw</code> resource folder. They cannot be downloaded at notification time.</p></div><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Android</span> <span class="tabs-link">iOS</span> <span class="tabs-link">Swift</span> <span class="tabs-link">Flutter</span> <span class="tabs-link">React Native</span> <span class="tabs-link">Unity</span>
</div>
<div class="tab">
<p>Place the sound file in your Android project's <code>res/raw</code> folder, then build the resource URI:</p>
<pre class="wysiwyg-code-block"><code class="language-java">String soundUri = ContentResolver.SCHEME_ANDROID_RESOURCE + "://" + getApplicationContext().getPackageName() + "/" + R.raw.notif_sound;</code></pre>
<p>Send this URI in the <strong>Send sound</strong> field of the Countly Dashboard when creating a push notification. This covers devices running Android with SDK version below 26.</p>
<p>For Android SDK 26 and above, the sound is bound to the notification channel rather than the individual notification. Provide the same URI when you create the notification channel:</p>
<pre class="wysiwyg-code-block"><code class="language-java">AudioAttributes audioAttributes = new AudioAttributes.Builder()
    .setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION)
    .setUsage(AudioAttributes.USAGE_NOTIFICATION)
    .build();

channel.setSound(soundUri, audioAttributes);</code></pre>
</div>
<div class="tab is-hidden">
<p>iOS handles notification sound playback natively, so the supported audio formats are dictated by iOS itself: Linear PCM, MA4 (IMA/ADPCM), µLaw, and aLaw, packaged as <code>aiff</code>, <code>wav</code>, or <code>caf</code> files. See Apple's <a href="https://developer.apple.com/library/archive/documentation/NetworkingInternet/Conceptual/RemoteNotificationsPG/SupportingNotificationsinYourApp.html" target="_blank" rel="noopener noreferrer">Preparing Custom Alert Sounds</a> for the full list of constraints.</p>
<p>Add the audio file to your application target in Xcode (for example, <code>exampleSound.wav</code>), then enter the same filename in the <strong>Send sound</strong> field of the Countly Dashboard when creating a push notification.</p>
<p>Sound is also one of the permission types your app must request. When asking for notification permission with preferred types, include <code>UNAuthorizationOptionSound</code> in the authorization options:</p>
<pre class="wysiwyg-code-block"><code class="language-objectivec">UNAuthorizationOptions authorizationOptions = UNAuthorizationOptionBadge | UNAuthorizationOptionSound | UNAuthorizationOptionAlert;

[Countly.sharedInstance askForNotificationPermissionWithOptions:authorizationOptions completionHandler:^(BOOL granted, NSError *error) { /* handle result */ }];</code></pre>
</div>
<div class="tab is-hidden">
<p>iOS handles notification sound playback natively, so the supported audio formats are dictated by iOS itself: Linear PCM, MA4 (IMA/ADPCM), µLaw, and aLaw, packaged as <code>aiff</code>, <code>wav</code>, or <code>caf</code> files. See Apple's <a href="https://developer.apple.com/library/archive/documentation/NetworkingInternet/Conceptual/RemoteNotificationsPG/SupportingNotificationsinYourApp.html" target="_blank" rel="noopener noreferrer">Preparing Custom Alert Sounds</a> for the full list of constraints.</p>
<p>Add the audio file to your application target in Xcode (for example, <code>exampleSound.wav</code>), then enter the same filename in the <strong>Send sound</strong> field of the Countly Dashboard when creating a push notification.</p>
<p>Sound is also one of the permission types your app must request. When asking for notification permission with preferred types, include <code>UNAuthorizationOptionSound</code> in the authorization options:</p>
<pre class="wysiwyg-code-block"><code class="language-objectivec">UNAuthorizationOptions authorizationOptions = UNAuthorizationOptionBadge | UNAuthorizationOptionSound | UNAuthorizationOptionAlert;

[Countly.sharedInstance askForNotificationPermissionWithOptions:authorizationOptions completionHandler:^(BOOL granted, NSError *error) { /* handle result */ }];</code></pre>
</div>
<div class="tab is-hidden">
<p>Custom notification sound is currently supported on the Android side of Flutter only. Place the sound file in your Android project's <code>res/raw</code> folder, then pass the resource URI as the first parameter of <code>Countly.askForNotificationPermission</code>:</p>
<pre class="wysiwyg-code-block"><code class="language-java">Countly.askForNotificationPermission("android.resource://PACKAGE_NAME/raw/NAME_OF_SOUND_WITHOUT_EXTENSION");</code></pre>
<p>The SDK uses this URI to construct the channel sound on Android SDK 26 and above. Send the same sound name in the <strong>Send sound</strong> field of the Countly Dashboard when creating a push notification.</p>
<p>For the iOS side of a Flutter app, follow the iOS tab above: add the audio file to the iOS target and enter the filename in the <strong>Send sound</strong> field.</p>
</div>
<div class="tab is-hidden">
<p>Custom notification sound is currently supported on the Android side of React Native only. Place the sound file in your Android project's <code>res/raw</code> folder, then pass the resource URI as the first parameter of <code>Countly.askForNotificationPermission</code>:</p>
<pre class="wysiwyg-code-block"><code class="language-javascript">// CUSTOM_SOUND_PATH is an optional parameter and is currently supported only for Android.
Countly.askForNotificationPermission("android.resource://PACKAGE_NAME/raw/NAME_OF_SOUND_WITHOUT_EXTENSION");</code></pre>
<p>The SDK uses this URI to construct the channel sound on Android SDK 26 and above. Send the same sound name in the <strong>Send sound</strong> field of the Countly Dashboard when creating a push notification.</p>
<p>For the iOS side of a React Native app, follow the iOS tab above: add the audio file to the iOS target and enter the filename in the <strong>Send sound</strong> field.</p>
</div>
<div class="tab is-hidden">
<p>For Android, replace the default notification sound file inside <code>Assets/Plugins/Android/Notifications/res</code> in your Unity project. The notification channel name and description can be customized through the <code>strings.xml</code> file located at <code>Assets/Plugins/Android/Notifications/res/values</code>.</p>
<p>For iOS, add the audio file to the exported iOS project's app target in Xcode, then enter the filename in the <strong>Send sound</strong> field of the Countly Dashboard when creating a push notification.</p>
</div>
</div><h2 id="h_01_user_consent">User Consent</h2><p>If your app requires GDPR compliance or uses Countly's consent management feature, you must grant the <strong>push</strong> consent for push notifications to function. Without this consent, the SDK will not send the device token to the server.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Android</span> <span class="tabs-link">iOS</span> <span class="tabs-link">Swift</span> <span class="tabs-link">Flutter</span> <span class="tabs-link">React Native</span> <span class="tabs-link">Unity</span> <span class="tabs-link">Web</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-java">// Give push consent during initialization
config.setConsentEnabled(new String[]{"push"});

// Or after initialization
Countly.sharedInstance().consent().giveConsent(new String[]{"push"});

// Revoke consent
Countly.sharedInstance().consent().removeConsent(new String[]{"push"});</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-objectivec">// Give push consent during initialization
config.consents = @[CLYConsentPushNotifications];

// Or after initialization
[Countly.sharedInstance giveConsentForFeature:CLYConsentPushNotifications];

// Revoke consent
[Countly.sharedInstance cancelConsentForFeature:CLYConsentPushNotifications];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift">// Give push consent during initialization
config.consents = [.pushNotifications]

// Or after initialization
Countly.shared.consent.giveConsent(for: .pushNotifications)

// Revoke consent
Countly.shared.consent.cancelConsent(for: .pushNotifications)</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-java">// Give push consent during initialization
config.setConsentEnabled([CountlyConsent.push]);

// Or after initialization
Countly.giveConsent([CountlyConsent.push]);

// Revoke consent
Countly.removeConsent([CountlyConsent.push]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">// Give push consent during initialization
countlyConfig.giveConsent(["push"]);

// Or after initialization
Countly.giveConsent(["push"]);

// Revoke consent
Countly.removeConsent(["push"]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-csharp">// Give push consent during initialization
configuration.GiveConsent(new Consents[] { Consents.Push });

// Revoke consent
Countly.Instance.Consents.RemoveConsent(new Consents[] { Consents.Push });</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">// Require consent during initialization
Countly.init({
  app_key: "YOUR_APP_KEY",
  url: "https://YOUR_SERVER",
  require_consent: true
});

// Give push consent
Countly.add_consent("push");

// Revoke consent (also unsubscribes the browser from push notifications)
Countly.remove_consent("push");</code></pre></div>
</div><div class="callout callout--info"><p>The Countly SDK does not persistently store the status of given consents except for push notifications. You are expected to handle receiving consent from end-users using proper UIs depending on your app's context, and call the <code>giveConsent</code> method on each app launch depending on the permissions you managed to get from the end-users. The Web SDK does not store any consent, push included: give the consents again on every page load.</p></div><h3 id="h_01_marketing_vs_informative_push">Separating Marketing and Informative Push Notifications</h3><p>SDK consent acts as a channel-wide gate. When the <code>push</code> consent is not granted, no notifications reach the device, including informative ones such as transaction receipts or service status updates. To deliver informative push to every user while reserving marketing pushes for opted-in users, grant SDK consent unconditionally and segment campaigns on the server through a custom user property.</p><ol>
<li data-list-item-id="efc29295b39c2cfc65cd82edbce9b1b5d">
<strong>Grant SDK consent unconditionally.</strong> Regardless of the user's marketing preference, grant the <code>push</code> consent shown above. This keeps the device eligible to receive any push notification, whether informative or marketing.</li>
<li data-list-item-id="efa4d69c4361b595999118d17558bc8b7">
<p><strong>Track the marketing preference as a custom user property.</strong> When the user accepts or declines marketing communications in your app, record that decision as a user property such as <code>marketing_consent</code>:</p>
<pre class="wysiwyg-code-block"><code class="language-java">// Android
Countly.sharedInstance().userProfile().setProperty("marketing_consent", "true");
Countly.sharedInstance().userProfile().save();</code></pre>
<p>Equivalent user-profile methods exist in every Countly SDK. See the User Profile section of the SDK documentation for your platform.</p>
</li>
<li data-list-item-id="efac522a107c3a672e2ebaab560c16fe0">
<strong>Segment campaigns in Countly.</strong> Use <code>marketing_consent</code> as a segmentation filter when creating a push notification:<ul>
<li data-list-item-id="e1d9ae0f71554b4082019a768dbd6db0c">
<strong>Informative campaigns</strong> (transactional messages, service updates): no filter on <code>marketing_consent</code>, so every push-enabled user is reachable.</li>
<li data-list-item-id="e38d33888e25cb1cfd87c5444ba0e578d">
<strong>Marketing campaigns</strong> (promotions, news): filter by <code>marketing_consent = "true"</code>, so only opted-in users receive them.</li>
</ul>
</li>
</ol><div class="callout callout--warning"><p>Set <code>marketing_consent</code> explicitly for every user during onboarding, even when the user skips the consent prompt. If the property is never recorded, those users may unintentionally pass through marketing filters depending on how the dashboard condition is configured.</p></div><h2 id="h_01_testing">Testing Push Notifications</h2><p>After completing both the server-side credential upload and SDK integration, follow these steps to verify everything is working:</p><ol>
<li data-list-item-id="ed1007cf7763b977cb2872f2723c93600">
<strong>Run your app</strong> on a physical device (push notifications do not work on most simulators/emulators). On iOS, accept the notification permission prompt when it appears.</li>
<li data-list-item-id="e14c5669cae16f6e126a467ebdc34cf86">
<strong>Check the Countly Dashboard.</strong> Navigate to <strong>Push Notifications</strong>. You should see at least 1 push-enabled user for your platform. This confirms that the device token was successfully sent to the Countly Server.</li>
<li data-list-item-id="e846ac9c2b4b1b1fea1a760c3b902d579">
<strong>Send a test notification.</strong> Click <strong>+ New Message</strong>, select the platform, compose a message, and choose <strong>Send to test users</strong>. The notification should appear on your test device within seconds.</li>
<li data-list-item-id="e7d9d0ce0c3d7d0ffbe317c2e0598548e">
<strong>Websites:</strong> open your site over HTTPS (or on <code>localhost</code>) in a supported browser, click the button that calls <code>enable_push_notifications</code> and allow notifications. In the new dashboard, create a push with <strong>New push</strong>, select <strong>Web</strong> and send it to your test users. With <code>debug: true</code>, the browser console shows each step, including the service worker's lines marked <code>[SW]</code>.</li>
</ol><div class="callout callout--info"><p><strong>Test users</strong> can be defined in the Countly Dashboard under <strong>Management &gt; Applications &gt; Your App &gt; Push Notifications</strong> settings. This allows you to send test push notifications to specific devices before targeting your full audience.</p></div><h2 id="h_01_troubleshooting">Troubleshooting &amp; FAQ</h2><p>For common issues, error codes, and frequently asked questions about push notifications, see our dedicated troubleshooting page:</p><div class="card-grid">
  <a href="https://support.countly.com/hc/en-us/articles/22713884683164" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-solid fa-circle-question"></em></div>
      <p class="card-text">Push Notifications Troubleshooting &amp; FAQ</p>
    </div>
  </a>
</div><script>
    (function() {
      var tabs = document.querySelectorAll('#providerTabs .provider-tab');
      var contents = document.querySelectorAll('.provider-content');

      tabs.forEach(function(tab) {
        tab.addEventListener('click', function() {
          var provider = this.getAttribute('data-provider');

          tabs.forEach(function(t) { t.classList.remove('active'); });
          this.classList.add('active');

          contents.forEach(function(c) {
            if (c.getAttribute('data-provider') === provider) {
              c.classList.add('active');
            } else {
              c.classList.remove('active');
            }
          });
        });
      });
    })();
  </script><p>For the full Push Notifications reference, check the SDK documentation of your platform:</p><div class="card-grid three-cols">
  <a href="https://support.countly.com/hc/en-us/articles/360037754031#h_01HAVQDM5TNGS4ZR4109W4S5TK" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-brands fa-android"></em></div>
      <p class="card-text">Android</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNEVMYZF3H97C1CFEYEN" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-brands fa-swift"></em></div>
      <p class="card-text">Swift</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RQD3WBN560GAKTB77T" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
            <path fill="currentColor" d="M 15 3 C 8.3845336 3 3 8.3845336 3 15 L 3 35 C 3 41.615466 8.3845336 47 15 47 L 35 47 C 41.615466 47 47 41.615466 47 35 L 47 15 C 47 8.3845336 41.615466 3 35 3 L 15 3 z M 15 5 L 35 5 C 40.534534 5 45 9.465466 45 15 L 45 35 C 45 40.534534 40.534534 45 35 45 L 15 45 C 9.4654664 45 5 40.534534 5 35 L 5 15 C 5 9.4654664 9.4654664 5 15 5 z M 11.615234 18.066406 C 10.912234 18.066406 10.394531 18.567563 10.394531 19.226562 C 10.394531 19.876563 10.912234 20.376953 11.615234 20.376953 C 12.318234 20.376953 12.837891 19.876562 12.837891 19.226562 C 12.837891 18.567562 12.318234 18.066406 11.615234 18.066406 z M 22.037109 18.636719 C 18.398109 18.636719 16.113281 21.18525 16.113281 25.28125 C 16.113281 29.36825 18.354109 31.933594 22.037109 31.933594 C 25.711109 31.933594 27.943359 29.35925 27.943359 25.28125 C 27.943359 21.19425 25.693109 18.637719 22.037109 18.636719 z M 34.966797 18.636719 C 32.198797 18.636719 30.351562 20.139437 30.351562 22.398438 C 30.351562 24.261437 31.397406 25.37025 33.691406 25.90625 L 35.326172 26.302734 C 37.005172 26.697734 37.744141 27.277141 37.744141 28.244141 C 37.744141 29.369141 36.583953 30.185547 35.001953 30.185547 C 33.306858 30.185547 32.128927 29.421639 31.960938 28.21875 L 30.007812 28.21875 C 30.148813 30.48675 32.037609 31.935547 34.849609 31.935547 C 37.855609 31.935547 39.736328 30.416234 39.736328 27.990234 C 39.736328 26.083234 38.6645 25.027875 36.0625 24.421875 L 34.666016 24.078125 C 33.014016 23.691125 32.345703 23.172578 32.345703 22.267578 C 32.345703 21.124578 33.383453 20.378906 34.939453 20.378906 C 36.416453 20.378906 37.434141 21.106391 37.619141 22.275391 L 39.535156 22.275391 C 39.421156 20.139391 37.541797 18.636719 34.966797 18.636719 z M 22.037109 20.472656 C 24.446109 20.472656 25.931641 22.33725 25.931641 25.28125 C 25.931641 28.20725 24.445109 30.097656 22.037109 30.097656 C 19.603109 30.097656 18.126953 28.20825 18.126953 25.28125 C 18.126953 22.33725 19.646109 20.473656 22.037109 20.472656 z M 10.675781 22.056641 L 10.675781 31.626953 L 12.556641 31.626953 L 12.556641 22.056641 L 10.675781 22.056641 z"></path></svg></div>
      <p class="card-text">iOS</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ6K5T1NRS29Z3Y8WSY" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
            <path fill="currentColor" d="M 27 3 A 1.0001 1.0001 0 0 0 26.292969 3.2929688 L 5.2929688 24.292969 A 1.0001 1.0001 0 0 0 5.2929688 25.707031 L 11.292969 31.707031 A 1.0001 1.0001 0 0 0 12.707031 31.707031 L 39.707031 4.7070312 A 1.0001 1.0001 0 0 0 39 3 L 27 3 z M 27.414062 5 L 36.585938 5 L 12 29.585938 L 7.4140625 25 L 27.414062 5 z M 28 22 A 1.0001 1.0001 0 0 0 27.292969 22.292969 L 15.292969 34.292969 A 1.0001 1.0001 0 0 0 15.292969 35.707031 L 21.292969 41.707031 L 27.292969 47.707031 A 1.0001 1.0001 0 0 0 28 48 L 40 48 A 1.0001 1.0001 0 0 0 40.707031 46.292969 L 29.414062 35 L 40.707031 23.707031 A 1.0001 1.0001 0 0 0 40 22 L 28 22 z M 28.414062 24 L 37.585938 24 L 22 39.585938 L 17.414062 35 L 28.414062 24 z M 28 36.414062 L 37.585938 46 L 28.414062 46 L 23.414062 41 L 28 36.414062 z"></path></svg></div>
      <p class="card-text">Flutter</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/360037813231#01JJ4DBW377XGBDH1A3YZ4AYNJ" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-brands fa-react"></em></div>
      <p class="card-text">React Native</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/360037813851#h_01HABTZ3157PQZHXH7YT210DJQ" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-brands fa-unity"></em></div>
      <p class="card-text">Unity</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/360037441932#h_01M4ZQ05C7VEDVPND6JAGJF671" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-brands fa-js"></em></div>
      <p class="card-text">Web</p>
    </div>
  </a>
</div>