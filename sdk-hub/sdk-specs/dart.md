---
title: "Dart"
id: 25623697635356
url: https://support.countly.com/hc/en-us/articles/25623697635356-Dart
section: "SDK Specs"
edited_at: 2026-02-25T14:50:20Z
---

<p>This documentation is for the Countly Dart SDK version 26.1.X. The SDK source code repository can be found <a href="https://github.com/Countly/countly-sdk-dart" target="_blank" rel="noopener noreferrer">here.</a></p><p>This SDK is written in Dart and is intended for any platform Dart can run on (including Android, iOS, web, Windows, macOS, and Linux). Runtime-specific logic is selected with conditional imports.</p><p>To examine the example integrations, please have a look <a href="#h_01HPGP75J54BBZFVZE7S7K1N2H">here.</a></p><h1 id="h_01H930GAQ59MD94NK0NP68GNGT">Adding the SDK to the Project</h1><p>Add this to your project's <code>pubspec.yaml</code> file:</p><pre class="language-yaml">dependencies:
    countly_sdk_dart_core: ^26.1.0</pre><p>After that, install dependencies from the command line:</p><pre class="language-shell">dart pub get</pre><p>The SDK requires Dart SDK version ^3.0.0.</p><h1 id="h_01H930GAQ51K98YA1RGR2ZMKN5">SDK Integration</h1><h2 id="h_01H930GAQ5RGKSA3CTNVTBTDZF">Minimal Setup</h2><p>The shortest way to initialize the SDK is with the code below. If you don't provide a device ID, the SDK will generate one automatically.</p><pre class="language-java">import 'package:countly_sdk_dart_core/countly_sdk_dart_core.dart';

// Create the configuration with your app key and server URL
final config = CountlyConfig(
  appKey: APP_KEY,
  serverUrl: SERVER_URL,
);

// Initialize with that configuration
final sdk = await Countly.init(config);</pre><p>Please check <a href="https://support.countly.com/hc/en-us/articles/900000908046#h_01HABSX9KX44C9SF48WRPQNCP3">here</a> for more information on how to acquire your application key (APP_KEY) and server URL.</p><p>A "CountlyConfig" object is used to configure the SDK during initialization. As shown above, you would create a "CountlyConfig" object and set the desired parameters before initializing the SDK.</p><p>Click <a href="#h_01H930GAQ8P3ZQAA3DGJT0RJVE" target="_self">here</a> for more information about the "CountlyConfig" object functionalities.</p><div class="callout callout--info"><p>If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from <a href="https://support.countly.com/hc/en-us/articles/900000908046#h_01HABSX9KXE6YKVETHDWPP8J3K" target="blank">here</a>.</p></div><h2 id="h_01H930GAQ5N7MNLTPKSZ1STGTH">Multi-Instance Support</h2><p>This SDK supports running multiple SDK instances simultaneously. Each instance is identified by a unique instance key.</p><pre class="language-java">// Initialize the default instance
final defaultSdk = await Countly.init(config);

// Initialize a named instance
final secondSdk = await Countly.init(secondConfig, instanceKey: 'secondary');

// Access the default instance later
final sdk = Countly.defaultInstance;

// Access a named instance later
final sdk2 = Countly.instance('secondary');</pre><p>To dispose of instances when they are no longer needed:</p><pre class="language-java">// Dispose a specific instance
await Countly.disposeInstance('secondary');

// Dispose all instances
await Countly.disposeAll();</pre><h2 id="h_01H930GAQ5TH1KDYE8FFHE3NYC">SDK Data Storage</h2><p>The SDK stores any unsent data persistently and will send it at the next available opportunity (next app start for example). By default the SDK uses in-memory storage. Persistent storage is used when enabled through configuration with a provided storage adapter or custom storage methods.</p><h1 id="h_01H930GAQ5BDPD0XHVV8RSR0XK">SDK Logging</h1><p>If logging is enabled, the SDK will print out debug messages about its internal state and encountered problems.</p><p>We advise doing this while implementing Countly features in your application.</p><pre class="language-java">final config = CountlyConfig(
  appKey: APP_KEY,
  serverUrl: SERVER_URL,
  enableSDKLogs: true,
);</pre><h2 id="h_01H930GAQ5BDPD0XHVV8RSR0XKL">Log Levels</h2><p>SDK debug log levels can be adjusted to reduce or increase the verbosity of the logs. Available levels are:</p><ul>
<li data-list-item-id="eae3971077780f5fb6800ec3a45a2da64">
<code>LogLevel.error</code> - Only error messages</li>
<li data-list-item-id="e185bae8771ee8504352923482e1da059">
<code>LogLevel.warning</code> - Errors and warnings</li>
<li data-list-item-id="ee4c4e9fb6cdffef40ae544affeb9371b">
<code>LogLevel.info</code> - Errors, warnings, and informational messages</li>
<li data-list-item-id="e7dad4958013cbcb21578361e9d7cf480">
<code>LogLevel.debug</code> - Detailed debug information</li>
<li data-list-item-id="e127126017c1342bdabefadfb6eebeb95">
<code>LogLevel.verbose</code> (default) - All messages</li>
</ul><pre class="language-java">final config = CountlyConfig(
  appKey: APP_KEY,
  serverUrl: SERVER_URL,
  enableSDKLogs: true,
  logLevel: LogLevel.warning,
);</pre><h2 id="h_01H930GAQ5BDPD0XHVV8RSR0XKC">Custom Logger</h2><p>The SDK accepts a custom logger which can be used to save logs to a desired location or format. You need to implement the <code>SdkLogger</code> abstract class:</p><pre class="language-java">class MyCustomLogger implements SdkLogger {
  @override
  bool isEnabled(LogLevel level) = true;

  @override
  void log(LogLevel level, String message, {Object? error, StackTrace? stack}) {
    // Your custom logging logic
    print('[$level] $message');
  }
}

final config = CountlyConfig(
  appKey: APP_KEY,
  serverUrl: SERVER_URL,
  logger: MyCustomLogger(),
);</pre><h2 id="h_01H930GAQ5BDPD0XHVV8RSR0XKV">Visual Warnings</h2><p>The SDK can create UI warnings in the form of a toast for warning and error logs. This can be enabled during initialization:</p><pre class="language-java">final config = CountlyConfig(
  appKey: APP_KEY,
  serverUrl: SERVER_URL,
  enableVisualWarnings: true,
);</pre><h1 id="h_01H930GAQ5NTNH59KY6FB5CCEN">Events</h1><p><a href="https://support.countly.com/hc/en-us/articles/4403721560857">Event</a> is any type of action that you can send to a Countly instance, e.g. purchase, settings changed, view enabled and so on.</p><p>All data passed to the Countly server via SDK or API should be in UTF-8.</p><p>In the SDK all event-related functionality can be accessed from the returned interface on:</p><pre class="language-java">Countly.defaultInstance?.events</pre><p>When providing segmentation for events, the following data types are supported: "String," "int," "double," "bool," and "List". Please note that no other data types will be recorded.</p><h2 id="h_01H930GAQ5RVJC7NBPQFGPQ41Y">Recording Events</h2><p>The method signature is as follows:</p><pre class="language-java">Future&lt;void&gt; record({
  required String key,
  int? count,
  double? sum,
  double? dur,
  Map&lt;String, dynamic&gt;? segmentation,
})</pre><p>You can record an event with all possible parameters like this:</p><pre class="language-java">Map&lt;String, dynamic&gt; segmentation = {
  'country': 'Germany',
  'app_version': '1.0',
  'rating': 10,
  'precision': 324.54678,
  'clicked': false,
  'languages': ['en', 'de', 'fr'],
};

await Countly.defaultInstance?.events.record(
  key: 'purchase',
  count: 1,
  sum: 0.99,
  dur: 60.0,
  segmentation: segmentation,
);</pre><h1 id="h_01H930GAQ5METRICS">Device Metrics</h1><p>The SDK will automatically gather device metric information during initialization and send this data to the server. Device metric information gathering is at 'best effort' level without any native code, only at Dart/Flutter level.</p><p>You can override device metric values during initialization:</p><pre class="language-java">final config = CountlyConfig(
  appKey: APP_KEY,
  serverUrl: SERVER_URL,
  deviceMetricOverrides: {
    '_os': 'CustomOS',
    '_os_version': '1.0',
    '_device': 'CustomDevice',
  },
);</pre><p>You can also record device metrics manually at any time:</p><pre class="language-java">// Record metrics with SDK-gathered values
await Countly.defaultInstance?.events.recordMetrics();

// Record metrics with custom overrides
await Countly.defaultInstance?.events.recordMetrics(
  metricOverride: {'_os': 'CustomOS'},
);</pre><h1 id="h_01H930GAQ6R8N0G7CAPDJ60AN0">View Tracking</h1><p>The SDK provides access to view-related functionality through the interface returned by:</p><pre class="language-java">Countly.defaultInstance?.views</pre><h2 id="h_01H930GAQ6CANPDTP8H1K86K7W">Auto Stopped Views</h2><p>The SDK offers a method to start a view which will be automatically stopped when this method is called again to start another view. View duration is tracked automatically.</p><pre class="language-java">// Start tracking a view - any previously active view will be automatically stopped
await Countly.defaultInstance?.views.startAutoStoppedView('Dashboard');</pre><p>When a new view is started using <code>startAutoStoppedView</code>, the previously active view (if any) is automatically stopped and its duration is calculated and recorded.</p><h2 id="h_01H930GAQ6ENDVIEW">Ending the Active View</h2><p>If you need to manually end the currently active view without starting a new one, you can use:</p><pre class="language-java">await Countly.defaultInstance?.views.endActiveView();</pre><h2 id="h_01H930GAQ6VIEWRECOVERY">View State Recovery</h2><p>The SDK persists the active view state. If the app crashes or is terminated unexpectedly, the SDK will recover the active view on the next initialization and record its duration with a "recovered" flag in the segmentation.</p><h1 id="h_01H930GAQ65W1S9T2R1K2EQQFJ">Device ID Management</h1><p>A device ID is a unique identifier for your users. You may specify the device ID or allow the SDK to generate it. When providing your device ID, ensure it is unique for all users. Potential sources for such an ID include the username, email, or other internal ID used by your other systems.</p><p>You may provide your custom device ID when initializing the SDK:</p><pre class="language-java">final config = CountlyConfig(
  appKey: APP_KEY,
  serverUrl: SERVER_URL,
  deviceId: 'YOUR_DEVICE_ID',
);</pre><h2 id="h_01H930GAQ682G16Z7M570XKSPD">Changing the Device ID</h2><p>You may configure or change the device ID anytime using two approaches:</p><p><strong>1. Change with merge (same user, new ID):</strong></p><p>This will send the old device ID to the server so the user profile data can be merged under the new device ID. This is basically changing the current device ID of the user with a new one (with something you value more.)</p><pre class="language-java">await Countly.defaultInstance?.id.changeWithMerge('NEW_DEVICE_ID');</pre><div class="callout callout--warning"><p><strong>Performance risk.</strong> Changing device ID with server merging results in huge load on server as it is rewriting all the user history. This should be done only once per user.</p></div><p><strong>2. Change without merge (new user):</strong></p><p>This will flush any pending data under the old device ID, clear all queues, and start fresh as a new user. The SDK will also enter the unknown consent state and consent should be provided after.</p><pre class="language-java">await Countly.defaultInstance?.id.changeWithoutMerge('NEW_DEVICE_ID');</pre><h2 id="h_01H930GAQ6PX99Z205GC9DDZ1J">Retrieving Current Device ID</h2><p>You may want to see what the current device ID is and its type. For that, you can use the following properties:</p><pre class="language-java">// Get the current device ID
String? currentDeviceId = Countly.defaultInstance?.deviceId;

// Get the device ID type (0 = provided, 1 = generated)
int? deviceIdType = Countly.defaultInstance?.deviceIdType;</pre><h2 id="h_01H930GAQ61FQNZ1X9NS4QSA4N">Device ID Generation</h2><p>When the SDK is initialized for the first time with no device ID, it will generate a device ID that is a random UUID.</p><h1 id="h_01H930GAQ7DZQB56330E1PGK1E">User Profiles</h1><p>Using the following calls, you can set key/value to the visitors user profile. After you send user data, it can be viewed under the User Profiles menu.</p><p>You would access <code>Countly.defaultInstance?.users</code> to see the available functionality for modifying user properties.</p><h2 id="h_01H930GAQ7J7R8CVHTSYM34ZM9">Setting User Profile Values During Init</h2><p>If possible, set user properties during initialization. This way they would be sent shortly after the SDK initialization.</p><pre class="language-java">final config = CountlyConfig(
  appKey: APP_KEY,
  serverUrl: SERVER_URL,
  userProperties: {
    'name': 'Nicola Tesla',
    'username': 'nicola',
    'email': 'info@nicola.tesla',
    'tier': 'premium',
  },
);</pre><h2 class="anchor-heading" id="setting-user-profile-values">Setting User Profile Values</h2><p>The following calls can be used after init.</p><p>You can set multiple properties at the same time using:</p><pre class="language-java">Map&lt;String, dynamic&gt; userProperties = {
  'name': 'Nicola Tesla',
  'username': 'nicola',
  'email': 'info@nicola.tesla',
  'organization': 'Trust Electric Ltd',
  'phone': '+90 822 140 2546',
  'picture': 'http://example.com/picture.jpg',
  'gender': 'M',
  'byear': '1919',
  'special_value': 'something special',
};
await Countly.defaultInstance?.users.setProperties(userProperties);</pre><p>The SDK provides named constants for predefined user property keys:</p><pre class="language-java">// Available named user properties:
NamedUserProperty.name        // 'name'
NamedUserProperty.username    // 'username'
NamedUserProperty.email       // 'email'
NamedUserProperty.organization // 'organization'
NamedUserProperty.phone       // 'phone'
NamedUserProperty.picture     // 'picture'
NamedUserProperty.gender      // 'gender'
NamedUserProperty.byear       // 'byear'</pre><p>The SDK caches set properties, bundles them and sends to the server when necessary with a minimum amount of network requests.</p><h2 id="h_01H930GAQ793MEBMSC774K6VFM">Modifying Custom Data</h2><p>Additionally, you can do different manipulations on your custom data values, like storing an array of values under the same property.</p><p>Below is the list of available array operations:</p><pre class="language-java">// Add values to array (allows duplicates)
await Countly.defaultInstance?.users.pushToArray('interests', ['reading', 'coding']);

// Add unique values to array (no duplicates)
await Countly.defaultInstance?.users.addToSet('tags', ['premium', 'active']);

// Remove values from array
await Countly.defaultInstance?.users.pullFromArray('tags', ['inactive']);</pre><h1 id="h_01H930GAQ77F3QXV695Z9DE6PJ">User Consent</h1><p>For compatibility with data protection regulations, such as GDPR, the Countly Dart SDK allows developers to enable/disable data collection depending on user consent. More information about GDPR <a href="https://countly.com/blog/importance-of-gdpr" target="_self">can be found here.</a></p><div class="callout callout--info"><p>Consent in this SDK is all-or-nothing, singe consent is given to enable or disable all data collection.</p></div><h2 id="h_01H930GAQ85BFVYS2RZGN7TRA0">Setup During Init</h2><p>By default, the SDK requires consent. To give consent during initialization:</p><pre class="language-java">final config = CountlyConfig(
  appKey: APP_KEY,
  serverUrl: SERVER_URL,
  giveConsent: true,
);</pre><h2 id="h_01H930GAQ85BFVYS2RZGN7UNKN">Unknown Consent Mode</h2><p>The SDK offers an 'unknown consent mode' during initialization. This mode will keep collecting data as normal but will not send it to the server until consent is given. If consent is revoked, all collected data will be erased. If consent is given, collected data will be processed.</p><p>Data collected during this mode will be in memory only (so if the app is closed it will be lost). In this mode, the SDK can still send previously saved data from prior app usage.</p><pre class="language-java">final config = CountlyConfig(
  appKey: APP_KEY,
  serverUrl: SERVER_URL,
  startWithUnknownConsent: true,
);</pre><div class="callout callout--info"><p>SDK Behavior Setting, Health Check and Consent Report requests are excluded from consent, meaning they will be sent to the server regardless of consent state.</p></div><h2 id="h_01H930GAQ8XT5R7Q3JP2AZFSXA">Changing Consent</h2><p>The end-user can change their mind about consent at a later time. To reflect these changes in the Countly SDK, you can use the following methods:</p><pre class="language-java">// Give consent - enables all data collection
await Countly.defaultInstance?.consents.giveConsent();

// Revoke consent - stops all tracking and clears queued data
await Countly.defaultInstance?.consents.revokeConsent();</pre><h1 id="h_01H930GAQ8RHCMMEPCJGC36BR7">Security and Privacy</h1><h2 id="h_01H930GAQ8FORCEPOST">HTTP Method</h2><p>This SDK uses only POST requests for all server communication.</p><h2 id="h_01JDKS8P2TP840JX9AK318PAJW">Setting Custom Network Request Headers</h2><p>If you need to include custom network request headers in the requests sent by the SDK, you can add them during initialization:</p><pre class="language-java">final config = CountlyConfig(
  appKey: APP_KEY,
  serverUrl: SERVER_URL,
  customRequestHeaders: {
    'X-Custom-Header': 'customValue',
  },
);</pre><h1 id="h_01H930GAQ8DQ2KJTQCAFZTRHD9">Other Features and Notes</h1><h2 id="h_01H930GAQ8P3ZQAA3DGJT0RJVE">SDK Config Parameters Explained</h2><p>Here is the list of all parameters "CountlyConfig" provides:</p><ul>
<li data-list-item-id="ed90b7d4caf92afc081e066dad599bd47">
<a href="#h_01H930GAQ65W1S9T2R1K2EQQFJ" target="_self"><strong>deviceId</strong></a><strong> - </strong>A custom device ID. If not provided, the SDK generates a random UUID.</li>
<li data-list-item-id="e90e52f7f701aa8c6185c742e085ae5be">
<a href="#h_01H930GAQ5BDPD0XHVV8RSR0XK" target="_self"><strong>enableSDKLogs</strong></a><strong> - </strong>Enable SDK internal debugging logs.</li>
<li data-list-item-id="e4f0f209bf2fdfbf3399659b4573c2521">
<a href="#h_01H930GAQ5BDPD0XHVV8RSR0XKL" target="_self"><strong>logLevel</strong></a><strong> - </strong>Set the verbosity of SDK logs (error, warning, info, debug, verbose).</li>
<li data-list-item-id="ea67086f86de58e2c04723cb66773fbcd">
<a href="#h_01H930GAQ5BDPD0XHVV8RSR0XKC" target="_self"><strong>logger</strong></a><strong> - </strong>Provide a custom logger implementation.</li>
<li data-list-item-id="eb7735431c4f8e114c448e475b884417a">
<a href="#h_01H930GAQ5BDPD0XHVV8RSR0XKV" target="_self"><strong>enableVisualWarnings</strong></a><strong> - </strong>Show toast warnings for warning and error logs.</li>
<li data-list-item-id="eebc1c897fe8c199734561688e36c515a">
<a href="#h_01H930GAQ77F3QXV695Z9DE6PJ" target="_self"><strong>giveConsent</strong></a><strong> - </strong>Give consent for data collection at initialization.</li>
<li data-list-item-id="e08e6381c445b6470ac68253cdc975491">
<a href="#h_01H930GAQ85BFVYS2RZGN7UNKN" target="_self"><strong>startWithUnknownConsent</strong></a><strong> - </strong>Start in unknown consent mode, collecting data in memory until consent is given.</li>
<li data-list-item-id="e6604801f12126634065599342c92d8d6">
<a href="#h_01H930GAQ7J7R8CVHTSYM34ZM9" target="_self"><strong>userProperties</strong></a><strong> - </strong>Set initial user properties during initialization.</li>
<li data-list-item-id="e999669a6153ff2a812b7d206057dc23f">
<a href="#h_01H930GAQ5METRICS" target="_self"><strong>deviceMetricOverrides</strong></a><strong> - </strong>Override automatically gathered device metric values.</li>
<li data-list-item-id="eb145314fc8dc724f67bb7fd190f71521">
<a href="#h_01JDKS8P2TP840JX9AK318PAJW" target="_self"><strong>customRequestHeaders</strong></a><strong> - </strong>Set custom HTTP headers to be sent with each request.</li>
<li data-list-item-id="e57aaa06a22c7a98a7ea403afbbad69d4">
<a href="#h_01HAVQDM5W6FJH42AFSGV7FZ2T" target="_self"><strong>sbs</strong></a><strong> - </strong>Provide initial server behavior settings.</li>
<li data-list-item-id="e6393dac9a7f8a3b52b444ad057cae989">
<strong>disableOldDataMigration - </strong>Skip Flutter SDK data migration when set to true if you are migrating from it.</li>
</ul><h2 id="h_01HPGP75J54BBZFVZE7S7K1N2H">Example Integrations</h2><p>Below you can see steps to download and run the Countly Dart SDK <a href="https://github.com/Countly/countly-sdk-dart/tree/master/example">example</a> application. It assumes Dart is installed in your system:</p><pre class="language-bash"># clone the Countly SDK repository
git clone https://github.com/Countly/countly-sdk-dart.git

# dive into the example directory
cd countly-sdk-dart/example

# install packages and run
dart pub get
dart run main.dart</pre><p>This example application has most of the methods mentioned in this documentation, and it is an excellent way to understand how different methods work, like events, views, user profiles, consent, and device ID management.</p><h2 id="h_01HAVQDM5W6FJH42AFSGV7FZ2T">Server Configuration</h2><p>The SDK supports Server Behavior Settings (SBS) which allows you to modify SDK behavior from the server without releasing a new app or SDK update.</p><p>You can provide initial SBS values during initialization. If not provided, the SDK will fetch them from the server automatically:</p><pre class="language-java">final config = CountlyConfig(
  appKey: APP_KEY,
  serverUrl: SERVER_URL,
  sbs: {'eqs': 50, 'rqs': 500},
);</pre><p>Through SBS, you can blacklist or whitelist (mutually exclusive) recording of:</p><ul>
<li data-list-item-id="e7ad6002d919b325fb844d36abe6b50e6">Events according to event key</li>
<li data-list-item-id="ea2c14d905a06c43860adec72abb555ed">User properties according to the property key</li>
<li data-list-item-id="ebff16581e436ef4b6868b8275f57656e">Event segmentation according to segmentation key</li>
<li data-list-item-id="e2283d2d6500930d4815cc583c492b29a">Specific segmentation of an event according to the event and segmentation keys</li>
</ul><p>These are enforced at the SDK level.</p><h2 id="h_01HTF4H350DJ15WXZWCK6PBACR">SDK Internal Limits</h2><p>Countly SDK has internal limits to prevent users from unintentionally sending large amounts of data to the server. If these limits are exceeded, the data will be truncated to keep it within the limit.</p><p>The default internal limits (configurable through SBS) are:</p><ul>
<li data-list-item-id="e0c6797e5761215bd3bd1022d73f2a485">
<strong>Key Length</strong> (lkl) - Maximum size of all user set keys: 128 characters</li>
<li data-list-item-id="ec672d60910b9178ce3445b3da7ed6533">
<strong>Value Size</strong> (lvs) - Maximum size of string segmentation values: 256 characters</li>
<li data-list-item-id="e4f12a4b1e3cfc5644ad9c484f2ff0e0b">
<strong>Segmentation Values</strong> (lsv) - Maximum number of segmentation key-value pairs: 100 entries</li>
<li data-list-item-id="e352062da23fb34dd0a463ed44ca99709">
<strong>Event Queue Size</strong> (eqs) - Maximum events held before flush: 100</li>
<li data-list-item-id="ee09258573ee456563859d05a6e127d46">
<strong>Request Queue Size</strong> (rqs) - Maximum requests held: 1000</li>
<li data-list-item-id="ee4cc9a868a00cd05787e1aef4d370bc2">
<strong>User Properties Cache</strong> (upcl) - Maximum cached properties before flush: 100</li>
</ul><h2 id="h_01H930GAQ8QRF6ED3PXEF0QFAD">Caches and Queues</h2><p>The SDK has several caches and queues to optimize network usage:</p><ul>
<li data-list-item-id="ec6b9f135a12a088e1fb31790bced0eb6">
<strong>User Property Cache</strong> - Prevents sending each state of frequently changed properties to reduce request count.</li>
<li data-list-item-id="e9a0d6848e165349cd8eda7ac22e0e909">
<strong>Event Queue</strong> - Bundles events into a single request to reduce request count.</li>
<li data-list-item-id="e6ef32e9c60642dc4d741d2289bc5ee88">
<strong>Request Queue</strong> - Minimizes data loss due to internet connectivity or server downtime.</li>
</ul><p>These queues have limits that can be configured through SBS. Reaching the limit causes early bundling for the User Property cache and Event queue, but for the Request queue it means the oldest data will be removed to accommodate new ones.</p><h2 id="h_01H930GAQ8NM827P2ZCEZWCP5H">Checking if the SDK has been initialized</h2><p>In case you would like to check if the SDK has been initialized and is ready to use, you may check:</p><pre class="language-java">// Check if an instance exists and is not disposed
final sdk = Countly.defaultInstance;
if (sdk != null &amp;&amp; !sdk.isDisposed) {
  // SDK is initialized and ready
}</pre><h2 id="h_01FLUSH">Manually Flushing the Queue</h2><p>If you want to manually trigger sending all pending events and requests to the server, you can use:</p><pre class="language-java">await Countly.defaultInstance?.processEventsAndRequests();</pre><h1 id="h_01HNAP3C92TG1JKYJKG3MRBK4C">FAQ</h1><h2 id="h_01HNAP3C923GCJ1VHHFE051PXA">What Information is Collected by the SDK?</h2><p>The data that SDKs gather to carry out their tasks and implement the necessary functionalities is mentioned in <a href="https://support.countly.com/hc/en-us/articles/9290669873305#h_01HJ5MD0WB97PA9Z04NG2G0AKC">here</a>.</p><h2 id="h_01JP80V15YQ6C17KGBW2GQG727">What Platforms are Supported?</h2><p>This Dart SDK is written in pure Dart and supports the runtimes it explicitly implements via conditional imports, including Android, iOS, web, Windows, macOS, and Linux.</p>