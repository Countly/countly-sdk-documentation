---
title: "React Native (Bridge)"
id: 360037813231
url: https://support.countly.com/hc/en-us/articles/360037813231-React-Native-Bridge
section: "SDK Specs"
edited_at: 2026-12-28T10:31:51Z
---

# React Native (Bridge)

This documentation is for the Countly React Native SDK version 26.8.X. The SDK source code repository can be found [here.](https://github.com/Countly/countly-sdk-react-native-bridge/)

This is the Countly SDK for React Native applications. It features 'bridging', meaning it uses Countly Android and iOS SDKs underneath.

For this reason, Countly Android and iOS SDK system requirements are also extended to React Native SDK:

For iOS builds, this SDK requires a minimum Deployment Target of iOS 15.0, and it requires Xcode 13.0+.

For Android builds, this SDK requires a minimum Android version of 5.0 (API Level 21).

This SDK also depends on the react-native library for communicating with the native side. It supports React Native 0.65 and newer, with the New Architecture and with the old architecture.

To examine the example integrations, please have a look [here.](#example-integrations)

## Adding the SDK to the Project

Run the following snippet in the root directory of your React Native project to install the npm dependencies and link **native libraries**.

```bash
# Include the Countly Class in the file that you want to use.
npm install --save https://github.com/Countly/countly-sdk-react-native-bridge.git

# OR

npm install --save countly-sdk-react-native-bridge@latest
# for non push version countly-sdk-react-native-bridge-np

# Linking the library to your app

cd ios
pod install
cd ..
```

The pod needs iOS 15.0 or newer. If the `platform :ios` line of your `ios/Podfile` sets a lower version, for example in apps created with React Native 0.75 or older, set it to 15.0 before you run `pod install`:

```ruby
platform :ios, '15.0'
```

### Android Repository

On Android, this SDK uses the Countly Android SDK, which is published in the Countly Maven repository at `https://maven.countly.com`. The SDK adds this repository to the Android projects of your app. If your app declares its repositories in `settings.gradle`, add the repository there yourself, next to `google()` and `mavenCentral()`:

```java
maven {
  url = 'https://maven.countly.com'
  content { includeGroupByRegex 'ly\\.count\\..*' }
}
```

In `settings.gradle.kts`, use this form:

```java
maven {
  url = uri("https://maven.countly.com")
  content { includeGroupByRegex("ly\\.count\\..*") }
}
```

## SDK Integration

### Minimal Setup

We will need to call `initWithConfig` in order to set up our SDK. This method should only be called once during the app's lifecycle and should be done as early as possible. Your main app component's `componentDidMount`method may be a good place.

```javascript
import Countly from 'countly-sdk-react-native-bridge';
import CountlyConfig from 'countly-sdk-react-native-bridge/CountlyConfig';

// create Countly config object
const countlyConfig = new CountlyConfig("Server_URL", "YOUR_APP_KEY");
await Countly.initWithConfig(countlyConfig); // Initialize the Countly SDK with config.
```

Please check [here](https://support.countly.com/hc/en-us/articles/900000908046-Getting-started-with-SDKs#h_01HABSX9KX44C9SF48WRPQNCP3) for more information on how to acquire your application key (APP_KEY) and server URL.

After `initWithConfig` has been called once, you may use the commands in the rest of this document to send additional data and metrics to your server.

> [!NOTE]
> If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from [here](https://support.countly.com/hc/en-us/articles/21273428876700).

## SDK Logging

The first thing you should do while integrating our SDK is enable logging. If logging is enabled, then our SDK will print out debug messages to your IDE's console about its internal state and encountered problems.

Call `setLoggingEnabled` on the config object to enable logging:

```javascript
// create Countly config object
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
// ...
countlyConfig.setLoggingEnabled(true); // Enable countly internal debugging logs
await Countly.initWithConfig(countlyConfig); // Initialize the countly SDK with config.
```

For more information on where to find the SDK logs you can check the documentation [here](https://support.countly.com/hc/en-us/articles/21273428876700#h_01HABSX9KXC5S8Q1NQWDZ33HXC).

### Log Listener

To receive the log messages of the SDK in your app, for example to forward them to your own logging, set a log listener during initialization. The listener gets every log message of the native SDK and of the React Native layer, with its level, also when logging is disabled.

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
countlyConfig.setLogListener((message, level) => {
  // level is "error", "warning", "info", "debug" or "verbose"
  // forward the message to your own logging
});
await Countly.initWithConfig(countlyConfig);
```

The SDK calls the listener inside its own calls. Return quickly from the listener, and do not call the SDK from it.

## Crash Reporting

The Countly SDK has the ability to collect [crash reports](https://support.countly.com/hc/en-us/articles/4404213566105), which you may examine and resolve later on the server.

### Automatic Crash Handling

With this feature, the Countly SDK will generate a crash report if your application crashes due to an exception and will send it to the Countly server for further inspection.

If a crash report cannot be delivered to the server (e.g. no internet connection, unavailable server, etc.), then the SDK stores the crash report locally in order to send the report again, when the connection to server is restored.

You will need to call the following method before calling `initWithConfig` in order to activate automatic crash reporting.

```javascript
// create Countly config object
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
// ...
countlyConfig.enableCrashReporting(); // Enable crash reports
await Countly.initWithConfig(countlyConfig); // Initialize the countly SDK with config.
```

The SDK records uncaught JavaScript errors. When such an error ends a release build of your app, the SDK records it once, as a fatal crash with its JavaScript stack. The crash title names the function and the bundle file that the error came from. After it records an error, the SDK calls the global JavaScript error handler that your app set before init.

In iOS, crashes are also passed on to the crash reporting tools that your app started before the SDK. A SIGPIPE signal that your app neither ignores nor handles itself ends the app after the crash is reported, as it would without the SDK. If your app has to survive a broken pipe, ignore or handle SIGPIPE before `initWithConfig`.

### Automatic Crash Report Segmentation

You may add a key/value segment to crash reports. For example, you could set which specific library or framework version you used in your app. You may then figure out if there is any correlation between the specific library or another segment and the crash reports.

Set the segmentation during initialization. The SDK adds it to every recorded crash, handled and unhandled:

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
countlyConfig.setCustomCrashSegmentation({"Key": "Value"});
await Countly.initWithConfig(countlyConfig);
```

Values can be texts, numbers or booleans. Other values are skipped with a warning.

You can also use `Countly.setCustomCrashSegments`. Call it before `initWithConfig`: the native SDKs read crash segments only at init, so the SDK refuses calls after init.

```javascript
var segment = {"Key": "Value"};
Countly.setCustomCrashSegments(segment);
```

### Handled Exceptions

You might catch an exception or similar error during your app’s runtime.

You may also log these handled exceptions to monitor how and when they are happening with the following command:

```javascript
Countly.logException(stack, nonfatal, customSegments);
```

The method `logException` takes the exception, a `nonfatal` flag, and a segments dictionary to add additional data to your crash report. The exception can be a string, such as a stack trace, or an `Error` object, whose stack (or name and message) is reported. With `nonfatal` set to `false`, the exception is recorded as a fatal crash; any other value records it as non-fatal. Segment values that are `null` or `undefined` are skipped.

Below are some examples that how to log handled/nonfatal and unhandled/fatal exceptions manually.

**1. Manually report handled exception**

```javascript
Countly.logException("STACK_TRACE_STRING", true);
```

**2. Manually report handled exception with segmentation**

```javascript
Countly.logException("STACK_TRACE_STRING", true, {"_facebook_version": "0.0.1"});
```

**3. Manually report fatal exception**

```javascript
Countly.logException("STACK_TRACE_STRING", false);
```

**4. Manually report fatal exception with segmentation**

```javascript
Countly.logException("STACK_TRACE_STRING", false, {"_facebook_version": "0.0.1"});
```

**5. Manually report a caught Error object**

```javascript
try {
  JSON.parse("{invalid json");
} catch (error) {
  Countly.logException(error, true, {"screen": "settings"});
}
```

### Crash Breadcrumbs

Throughout your app, you can leave crash breadcrumbs which would describe previous steps that were taken in your app before the crash. After a crash happens, they will be sent together with the crash report.

Following the command adds crash breadcrumb:

```javascript
Countly.addCrashLog("User tapped the checkout button");
```

### Native C++ Crash Reporting

If you have C++ libraries in your React Native Android app, the React Native Bridge SDK allows you to record possible crashes in your Countly server by integrating the `sdk-native`developed within our [Android SDK](https://github.com/Countly/countly-sdk-android). Find more information [here](https://support.countly.com/hc/en-us/articles/360037754031-Android-SDK#h_01HAVQDM5TFKEHBN5G8J9VSP37).

As this feature is optional, you will need to do some changes in your react native android project files, to make it available.

Go to `YOUR_REACT_NATIVE_PROJECT_PATH/android/app/build.gradle`and add the package dependency (please change the `LATEST_VERSION` below to the latest `sdk-native` version):

```bash
dependencies {
  implementation 'ly.count.android:sdk-native:LATEST_VERSION'
}
```

Versions of `sdk-native` up to 26.1.6 are on [Maven Central](https://central.sonatype.com/artifact/ly.count.android/sdk-native/versions). Newer versions are published only to the Countly Maven repository. This SDK adds that repository to your Android build, except when your app declares its repositories in `settings.gradle` (see Android Repository above).

Then call `CountlyNative.initNative(getApplicationContext())` method as early as possible in your react native android project to be able to catch setup time crashes, it should be preferably in the "onCreate" callback of the Application class.

You may find `MainApplication.java` (`MainApplication.kt` in apps created with React Native 0.73 or newer) at this path:

`YOUR_REACT_NATIVE_PROJECT_PATH/android/app/src/main/java/com/PROJECT_NAME`

```java
// import this in your Application class
import ly.count.android.sdknative.CountlyNative;

// call this function in "onCreate" callback of Application class
CountlyNative.initNative(getApplicationContext());
```

In Kotlin, call `CountlyNative.initNative(applicationContext)`.

`getApplicationContext()` is needed to determine a storage place for minidump files.

Sending crash dump files to the server will be taken care of by the SDK during the next app initialization. We also provide a Gradle plugin that automatically uploads symbol files to your server (these are needed for the symbolication of crash dumps). Integrate it into your React Native project as explained in the relevant Android documentation [page](https://support.countly.com/hc/en-us/articles/360037754031-Android#h_01HAVQDM5TFKEHBN5G8J9VSP37).

This is what the debug logs will look like if you use this feature:

```bash
$ adb logcat -s Countly:V countly_breakpad_cpp:V

# when CountlyNative.initNative() is called

D/countly_breakpad_cpp(123): breakpad initialize succeeded. dump files will be saved at /Countly/CrashDumps

# when a crash occurs (you may trigger one by CountlyNative.crash())

D/countly_breakpad_cpp(123): DumpCallback started
D/countly_breakpad_cpp(123): DumpCallback ==> succeeded path=/Countly/CrashDumps/30f6d9b8-b3b2-1553-2efe0ba2-36588990.dmp

# when app is run again after the crash

D/Countly (124): Initializing...
D/Countly (124): Checking for native crash dumps
D/Countly (124): Native crash folder exists, checking for dumps
D/Countly (124): Crash dump folder contains [1] files
D/Countly (124): Recording native crash dump: [30f6d9b8-b3b2-1553-2efe0ba2-36588990.dmp]
```

## Events

An [Event](https://support.countly.com/hc/en-us/articles/4403721560857-Events) is any type of action or data that you can send to a Countly instance, e.g. purchases, changed settings, view enabled, and so on. This way it's possible to get much more information from your application compared to what is sent from the SDK to the Countly instance by default.

Here are the details about the properties which you can send with an event:

- `eventName` name of the event at server (String) (**mandatory**)
- `segmentation` key-value pairs that can be used to track additional information (Object)
- `eventCount` number of times this event occurred. Total count can be viewed at server (Number)
- `eventSum` any numerical data tied to an event. Total sum can be viewed at server (Number)

> [!WARNING]
> **Data passed should be in UTF-8**
>
> All data passed to the Countly server via the SDK or API should be in UTF-8.

### Recording Events

We will be recording a **purchase** event below. Here is a quick summary of the information with which each usage will provide us:

- Usage 1: how many times the **purchase** event occurred.
- Usage 2: how many times the **purchase** event occurred + the total amount of those purchases.
- Usage 3: how many times the **purchase** event occurred + from which countries and application versions those purchases were made.
- Usage 4: how many times the **purchase** event occurred + the total amount, both of which are also available, segmented into countries and application versions.

**1. Event key and count**

```javascript
Countly.events.recordEvent("Purchase", undefined, 1);
```

**2. Event key, count, and sum**

```javascript
Countly.events.recordEvent("Purchase", undefined, 1, 0.99);
```

**3. Event key and count with segmentation(s)**

```javascript
Countly.events.recordEvent("Purchase", { Country: "Germany" }, 1 )
```

**4. Event key, count, and sum with segmentation(s)**

```javascript
Countly.events.recordEvent("Purchase", { Country: "Germany" }, 1, 0.99)
```

Those are only a few examples of what you can do with events. You may extend those examples and use Country, game_level, time_of_day, and any other segmentation that will provide you with valuable insights.

### Timed Events

It's possible to create timed events by calling start and stop methods. This would calculate the duration between those two calls and record it as the duration of the event. However the start method only serves as a timer and unless the end method is called no event will be recorded.

```javascript
//start a timed event
Countly.events.startEvent("Event name");
//wait some time

//end the event
Countly.events.endEvent("Event name");
```

You may also provide additional information when ending an event:

```javascript
//start a timed event
Countly.events.startEvent("Event name");
//wait some time

//end the event
Countly.events.endEvent("Event name", { Country: "Germany", Age: "21" }, 1, 0.99);
```

You may cancel the started timed event in case it is not relevant anymore. Also restarting the app would cancel a started timed event.

```javascript
//start a timed event
Countly.events.startEvent("Event name");
//wait some time

// cancels the timed event
Countly.events.cancelEvent("Event name");

// now this will not work
Countly.events.endEvent("Event name");
```

## Sessions

### Automatic Session Tracking

This is enabled by default and tracks the user's session with respect to the app visibility.

The SDK will automatically handle all required requests (begin session, update session and end session).

While the app is in the foreground, the SDK sends an update session request, together with the queued events, every 60 seconds by default. To change this interval, in seconds, use `setUpdateSessionTimerDelay` during initialization. A value that is not a whole number from 1 to 2147483647 is ignored with a warning.

```javascript
countlyConfig.setUpdateSessionTimerDelay(30);
```

### Manual Session Tracking

If you need to control session lifetime yourself, enable manual session handling during initialization:

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
countlyConfig.enableManualSessionControl();
await Countly.initWithConfig(countlyConfig);
```

After initialization, use the dedicated session interface:

```javascript
Countly.sessions.beginSession();
Countly.sessions.updateSession();
Countly.sessions.endSession();
```

While a manual session is active, you can call `Countly.sessions.updateSession()` regularly to update the session time on the server.

#### Hybrid Mode

If you want to start and end sessions manually but let the SDK handle periodic update calls, enable hybrid mode during initialization:

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
countlyConfig.enableManualSessionControlHybridMode();
await Countly.initWithConfig(countlyConfig);
```

After initialization, you only need to call `Countly.sessions.beginSession()` and `Countly.sessions.endSession()`. The SDK handles the update calls in between.

## Content Zone

The Content Zone feature enhances user engagement by delivering various types of content blocks, such as in-app messaging, ads, or user engagement prompts by utilizing Journeys. These content blocks are dynamically served from the content builder on the server, ensuring that users receive relevant and up-to-date information.

Content support for Android platform is available only on API level 28 and above.

> [!NOTE]
> For learning how you can use Journeys & Content Builder to create In-App messages you can check [this](https://support.countly.com/hc/en-us/articles/18995770340380) article.

Only thing you need to do to enable this feature and start fetching content from the server according to your Journeys, use the following method:

```javascript
Countly.content.enterContentZone();
```

This call will retrieve and display any available content for the user. It will also regularly check if a new content is available, and if it is, will fetch and show it to the user.

You can also enter the content zone without code, with the Content Zone setting in SDK Manager (Enable Content Zone in Countly versions before 27.0). The SDK applies this setting only when it starts, and on the very first start, when the first SDK behavior settings arrive. A change of the setting while the app runs takes effect at the next start, so the setting never exits a content zone that your app entered.

If consent is required, the content zone needs the `content` consent.

### Fine Tuning Content

Content checks happen every 30 seconds by default. This can be configured while initializing the SDK. Values of 15 seconds or less are ignored.

```javascript
countlyConfig.content.setZoneTimerInterval(60); // in seconds
```

If you need to trigger a Journey and display its content after a specific user action you can use the method below to speed up the process:

```javascript
Countly.content.refreshContentZone();
```

When you want to exit from the content zone and stop the SDK from checking for available content you can use this method:

```javascript
Countly.content.exitContentZone();
```

It also closes the content that is on the screen.

To get informed when a user closes a content you can register a global content callback during SDK initialization:

```javascript
countlyConfig.content.setGlobalContentCallback((status, data) => {
  // status is "COMPLETED" or "CLOSED"
});
```

The callback gets the status, `"COMPLETED"` or `"CLOSED"` on both Android and iOS, and the content data.

### Content Triggers

From version 26.8.0, with Countly 27.0.1 or later, the SDK shows the content of a journey or a campaign right after the action that starts it. The server sends the list of these actions, the content triggers, with the SDK behavior settings. When your app records one of them while the content zone is entered, the SDK sends its queued data and asks for the content at once, instead of waiting for the next content check.

A content trigger can be:

- an event, by its key,
- a view, when it starts or when it ends,
- the start of a session,
- a change of user properties,
- a handled exception,
- a change of consent.

For the same content trigger, the SDK asks for content at most once in 10 seconds. When a journey starts on any view, any user property change or any error, this limit is 60 seconds. If none of the queued requests can be sent for 2.5 seconds, for example while the backoff mechanism holds them back, the SDK does not ask for the content, and the next regular content check gets it. If the server has no content yet, the SDK asks again after 1 second, up to 3 requests in total.

Content triggers arrive with the SDK behavior settings, so they need the settings updates to be on. With an older server, or when you turn content triggers off, only the event keys and view names in the Journey Trigger Events and Journey Trigger Views settings of SDK Manager make the SDK ask for content in this way. Countly 27.0.1 marks these two settings as deprecated.

To turn content triggers off:

```javascript
countlyConfig.content.disableAutoContentTriggers();
```

### Content Preview

If you want to preview a specific content directly, without entering the content zone, use:

```javascript
Countly.content.previewContent("CONTENT_ID");
```

### Display Options

Content and feedback widgets are displayed in immersive mode by default. If you want the SDK to respect the safe area instead, choose a display option during initialization:

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
countlyConfig.content.setWebViewDisplayOption(Countly.webViewDisplayOption.SAFE_AREA);
await Countly.initWithConfig(countlyConfig);
```

When the SDK requests content, feedback widgets and rating widgets, it sends the theme that your app uses, light or dark, so that they are shown in a matching theme. This happens automatically.

## View Tracking

SDK exposes view tracking under `Countly.views`. You can enable automatic native view tracking or record views manually.

### Automatic View Tracking

To track native screen transitions automatically, enable it during initialization:

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
countlyConfig.enableAutomaticViewTracking();
await Countly.initWithConfig(countlyConfig);
```

If you want to exclude specific native screens, provide their class names during initialization. On Android these should be fully qualified activity names.

```javascript
countlyConfig.setAutomaticViewTrackingExclusionList([
  "com.example.DebugActivity",
  "com.example.InternalActivity",
]);
```

### Manual View Recording

For custom flows, you can start views manually. Auto-stopped views end automatically when another auto-stopped view begins.

```javascript
const viewID = await Countly.views.startAutoStoppedView("Home Screen");
const segmentedViewID = await Countly.views.startAutoStoppedView("Checkout", {
  step: "shipping",
  plan: "pro",
});
```

`startAutoStoppedView` and `startView` resolve with the view ID, or with `null` when the SDK does not start the view, for example without the `views` consent. Check the ID before you pass it to the calls below.

#### Multi View Tracking

If you need multiple views to stay active at the same time, start them explicitly and stop them by name or by the returned view ID:

```javascript
const feedViewID = await Countly.views.startView("Feed");
const modalViewID = await Countly.views.startView("Promo Modal", { campaign: "spring" });

// later
Countly.views.stopViewWithID(modalViewID, { result: "dismissed" });
Countly.views.stopViewWithName("Feed");
Countly.views.stopAllViews();
```

#### Pausing and Resuming Views

You can pause and resume individual views by their IDs:

```javascript
const viewID = await Countly.views.startView("Checkout");
Countly.views.pauseViewWithID(viewID);
// ...
Countly.views.resumeViewWithID(viewID);
```

#### Adding Segmentation to Started Views

You can enrich an active view before it ends by adding or overriding segmentation values:

```javascript
const viewID = await Countly.views.startView("Checkout");
Countly.views.addSegmentationToViewWithID(viewID, { step: "payment" });
Countly.views.addSegmentationToViewWithName("Checkout", { coupon: "SPRING" });
```

### Global View Segmentation

You can attach default segmentation to all views during initialization or update it at runtime:

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
countlyConfig.setGlobalViewSegmentation({ app_version: "1.0.0" });

await Countly.initWithConfig(countlyConfig);

Countly.views.setGlobalViewSegmentation({ region: "eu" });
Countly.views.updateGlobalViewSegmentation({ plan: "pro" });
```

By default, manually recorded views are restarted automatically when the app returns to the foreground. If you manage that lifecycle yourself, disable the restart behavior during initialization:

```javascript
countlyConfig.disableViewRestartForManualRecording();
```

To review the resulting data, open the dashboard and go to `Analytics > Views`

## Device ID Management

Countly server identifies each user according to their device ID. Each request the SDK sends to the server includes this value. So the uniqueness of this value is important if you plan to change it.

The SDK generates a random UUID during the first initialization. If you want to override it you can use this config method:

```javascript
countlyConfig.setDeviceID("newID");
```

[SDK Device ID Logic and Rules](https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide#h_01GYC5WK7X17JTDEJEWMYFTYSA)

### Retrieving Current Device ID

You can get the current device ID of the user with these calls:

```javascript
const currentDeviceId = await Countly.deviceId.getID();
const currentDeviceIdType = await Countly.deviceId.getType();
```

You can use `deviceId.getType` method which returns a value identifying the current device ID type. The possible types are:

- DEVELOPER_SUPPLIED - device ID was supplied by the host developer.
- SDK_GENERATED - device ID was generated by the SDK.
- TEMPORARY_ID - the SDK is in temporary device ID mode.

### Changing Device ID

To change the user's current device ID you can use this method:

```javascript
Countly.deviceId.setID("newID");
```

This method's effect on the server will be different according to the type of the current ID stored in the SDK at the time you call it:

- If current stored ID is `SDK_GENERATED` then in the server all the information recorded for that device ID will be merged to the new ID you provide and old user with the `SDK_GENERATED` ID will be erased.
- If the current stored ID is `DEVELOPER_SUPPLIED` or `TEMPORARY_ID` then in the server it will also create a new user with this new ID if it does not exist.

> [!NOTE]
> If you need explicit control over whether the old and new IDs are merged on the server, use the method mentioned [here](#extended-device-id-management) instead.

### Temporary Device ID

You may use a temporary device ID mode for keeping all requests on hold until the real device ID is set later.

To enable this when initializing the SDK, use the method below.

```javascript
// create Countly config object
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
//...
countlyConfig.enableTemporaryDeviceIDMode(); // Start in temporary device ID mode
await Countly.initWithConfig(countlyConfig); // Initialize the countly SDK with config.
```

A device ID set with `setDeviceID` takes precedence, and the SDK then does not start in this mode. Setting `Countly.TemporaryDeviceIDString` as the device ID of the config also starts this mode.

To enable a temporary device ID **after** initialization, use the method below.

```javascript
Countly.deviceId.setID(Countly.TemporaryDeviceIDString);
```

As long as the device ID value is `Countly.TemporaryDeviceIDString`, the SDK will be in temporary device ID mode and all requests will be on hold, but they will be persistently stored.

When in temporary device ID mode, method calls for presenting feedback widgets will be ignored, and remote config updates complete with an error.

Later, when the real device ID is set using `Countly.deviceId.setID("REAL_DEVICE_ID")` or `Countly.deviceId.changeID("REAL_DEVICE_ID", true)`, all requests which have been kept on hold until that point will start with the real device ID.

### Clearing the Stored Device ID

The SDK stores the device ID on the first run and keeps using it on every later start, so a device ID given in the config on a later start is ignored. During development, you can make the SDK clear the stored device ID when it starts, so that it uses the device ID given with `setDeviceID`:

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
countlyConfig.setDeviceID("new_device_id");
countlyConfig.enableClearStoredDeviceID();
await Countly.initWithConfig(countlyConfig);
```

Without a device ID in the config, Android generates a new device ID on every start, and iOS keeps its generated device ID.

> [!WARNING]
> The cleared device ID cannot be recovered, and every start with a new device ID counts as a new user. Use this option only during development and testing.

### Device ID Generation

When the SDK is initialized the first time and no custom device ID is provided, a random UUID will be generated on both iOS and Android. An empty device ID in the config is treated the same way.

## Push Notifications

Please first check our [Push Notifications documentation](https://support.countly.com/hc/en-us/articles/26328315198620) to see how you can use this feature. Since Android and iOS handles notifications differently (from how you can send them externally to how they are handled in native code), we need to provide different instructions for these two platforms.

### General Setup

Android and iOS devices require different setups to enable the push notifications. Android uses the `setPushNotificationChannelInformation`, whereas iOS uses the `setPushTokenType` method on the CountlyConfig object. Both of these methods must be called before initializing the SDK.

**iOS**

```javascript
// create Countly config object
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
// Set the token types: DEVELOPMENT, PRODUCTION or ADHOC
countlyConfig.setPushTokenType(Countly.messagingMode.DEVELOPMENT);
// Initialize the countly SDK with config.
await Countly.initWithConfig(countlyConfig);
```

**Android**

```javascript
// create Countly config object
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
// Method to set the push channel name and description.
countlyConfig.setPushNotificationChannelInformation("Channel Name", "Channel Description");
// Initialize the countly SDK with config.
await Countly.initWithConfig(countlyConfig);
```

When you are ready to initialize Countly Push, call `Countly.askForNotificationPermission()` after `initWithConfig`, using the method below. This method will ask for permission, and send push token to Countly server. In Android 13 and newer, it shows the system notification permission prompt; the SDK declares the `POST_NOTIFICATIONS` permission for you.

```javascript
Countly.askForNotificationPermission();
```

`setPushTokenType` also accepts the names `"DEVELOPMENT"`, `"PRODUCTION"` and `"ADHOC"`.

If your app gets the push token itself, for example from another push library, give the token to the SDK after init:

```javascript
Countly.sendPushToken({ token: "PUSH_TOKEN" });
```

In Android, the SDK then registers the token without an `askForNotificationPermission` call. In iOS, it sends the token with the token type set by `setPushTokenType`, also when Countly push notifications are disabled.

#### Push Notification Customization

##### Notification Accent Color

Currently, push notification customization is only supported for Android devices. You can only select the accent color of your notifications and provide a custom notification sound.

You can provide a color in hexadecimal color system to the CountlyConfig object with the `setPushNotificationAccentColor` method before the SDK initialization.

```javascript
// Set notification accent color
countlyConfig.setPushNotificationAccentColor("#000000");
```

##### Custom Sound

Currently custom sound feature is only available for Android.

To use a custom sound for your notifications in Android you should provide a path to your sound file and pass it as the first parameter of the `askForNotificationPermission` method.

```javascript
// CUSTOM_SOUND_PATH is an optional parameter and currently only supported for Android.
Countly.askForNotificationPermission("CUSTOM_SOUND_PATH");
```

We will use this custom sound path to create a soundUri and set the sound of notification channel.

> [!WARNING]
> If you would like to use a custom sound in your push notifications, they must be present on the device. They cannot be linked from the Internet.

We recommend to add the custom sound file in your Android project res/raw folder. Always create a "raw" folder by right clicking on Resources (res) folder and select New -> Android Resource Directory.
Your custom sound path will be like this after adding it in res/raw folder:
"android.resource://PACKAGE_NAME/raw/NAME_OF_SOUND_WITHOUT_EXTENSION";

For more information about custom push notification sounds in Android check [this section](https://support.countly.com/hc/en-us/articles/360037754031-Android#h_01HAVQDM5TZ37DMR7CVMDRHDX6) of Android article.

##### Large Icons and Collapse Keys

In Android, the SDK shows the large icon of a push message, and a message with the same collapse key as a shown notification replaces that notification. A large icon given only by a resource name is invisible to resource shrinking, so keep it with a `tools:keep` entry for release builds, for example in `android/app/src/main/res/raw/keep.xml`:

```xml
<?xml version="1.0" encoding="utf-8"?>
<resources xmlns:tools="http://schemas.android.com/tools"
    tools:keep="@drawable/notify_icon" />
```

### Android Setup

Step 1: For FCM credentials setup please follow the instruction from this [URL](https://support.countly.com/hc/en-us/articles/360037754031-Android#h_01HAVQDM5TN4XSRHM5NPVQ8THG)

Step 2: Make sure you have `google-services.json` from [Firebase](https://firebase.google.com/) website

Step 3: Make sure the app package name and the `google-services.json` `package_name` matches.

Step 4: Place the `google-services.json` file inside `android/app`

Step 5: Use google services latest version from [this link](https://developers.google.com/android/guides/google-services-plugin)

Step 6: Add the following line in the file `android/build.gradle`

```javascript
buildscript {
  dependencies {
    classpath 'com.google.gms:google-services:4.3.2'
  }
}
```

Step 7: Add the following line in file `android/app/build.gradle`

```javascript
// Add this at the bottom of the file
apply plugin: 'com.google.gms.google-services'
```

The SDK uses Firebase Cloud Messaging from the Firebase BoM 32.8.1 (`firebase-messaging` 23.4.1). If your app uses an older Firebase BoM, its Firebase libraries get the versions of BoM 32.8.1.

**Note:** You need to take additional steps to handle multiple messaging services. If you are using other plugins for push notifications, please follow the instructions from this URL:
[Handling multiple FCM services](https://support.countly.com/hc/en-us/articles/4412005896217)

**Additional Intent Redirection Checks**

Intent Redirection Vulnerability is an issue that lets your app allow malicious apps to access private app components or files. Google removes apps from Google Play that is susceptible to Intent Redirection Vulnerability. For Push Notifications, we are also using Intent Redirection in our SDK, so for that reason, we have also implemented additional Intent Redirection protection.

By default additional intent redirection is enabled for intent redirect security, you can disable the additional intent redirection with `disableAdditionalIntentRedirectionChecks`:

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
// ...
countlyConfig.disableAdditionalIntentRedirectionChecks(); // Disable intent redirection security
await Countly.initWithConfig(countlyConfig); // Initialize the countly SDK with config.
```

If these are enabled then the SDK will enforce additional security checks. More info can be found [here](https://support.google.com/faqs/answer/9267555?hl=en).

If, for some reason, the 'activity name' does not start with the 'application package name' (for e.g if you are using Android Product/Build Flavors to create multiple apps with the same code base), then you need to provide the additional allowed class and package names for Intent Redirection manually.

You can set the allowed package and class names for Intent Redirection using this call:

```javascript
// create Countly config object
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
// ...
countlyConfig.configureIntentRedirectionCheck(["MainActivity"], ["com.countly.demo"]);
// configure redirection check
await Countly.initWithConfig(countlyConfig); // Initialize the countly SDK with config.
```

### iOS Setup

Push notifications are enabled by default for iOS, but if you wish to disable them, you can define the macro "COUNTLY_EXCLUDE_PUSHNOTIFICATIONS" in the project's preprocessor macros setting. The location of this setting may vary depending on the development environment you are using.

For example, in Xcode, you can define this macro by navigating to the project settings, selecting the build target, and then selecting the "Build Settings" tab. Under the "Apple LLVM - Preprocessing" section, you will find the "Preprocessor Macros" where you can add the macro "COUNTLY_EXCLUDE_PUSHNOTIFICATIONS" to the Debug and/or Release fields. This will exclude push notifications from the build.

For iOS push notification integration please follow the instructions from [here](https://support.countly.com/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS#h_01HAVHW0RQD3WBN560GAKTB77T)

For React Native you can find `CountlyNotificationService.h/m` file under `Pods/Development Pods/CountlyReactNative/CountlyNotificationService.h/m`

**Pro Tips to find the files from deep hierarchy:**

- You can filter the files in the navigator using a shortcut ⌥⌘J (Option-Command-J), in the filter box type "CountlyNotificationService" and it will show the related files only.
- You can find the file using the shortcut ⇧⌘O (Shift-Command-O) and then navigate to that file using the shortcut ⇧⌘J (Shift-Command-J)

You can drag and drop both .h and .m files from Pod to Compile Sources.

![CountlyNotificationService.h and CountlyNotificationService.m dragged from the CountlyReactNative pod to Compile Sources of the extension target](https://support.countly.com/hc/article_attachments/32878692703900)

### Removing Push and Its Dependencies

Countly React Native SDK comes with embedded push notification capabilities. For the flavor without these features (like Firebase libraries), please check [here](https://www.npmjs.com/package/countly-sdk-react-native-bridge-np). In that package, push notification calls and push config options are ignored with a warning log.

### Handling Push Callbacks

Use the method below to register a Push Notification callback after initializing the SDK. In Android, it is called when a push arrives. In iOS, it is called when a push arrives while the app is open, and when the user taps a push. Registering again replaces the previous listener.

```javascript
Countly.registerForNotification(function(theNotification){
  console.log(JSON.stringify(theNotification));
});
```

To react when the user taps a notification, in the same way on Android and iOS, for example to open a deep link, use `registerForNotificationOpened`. It gets the tapped notification and the index of the tapped action: 0 for the notification itself, 1 and up for its buttons. A tap that opened the app before you registered the listener is delivered once you register it. Registering again replaces the previous listener.

```javascript
Countly.registerForNotificationOpened((notification, actionIndex) => {
  console.log("Action " + actionIndex + " of " + JSON.stringify(notification));
});
```

Both calls return a subscription. Call its `remove()` method to stop the listener.

In Android, when the system has stopped your app in the background, a tap reaches the app before React Native is ready. To keep and deliver such a tap too, call `setIntent(intent)` in the `onNewIntent` method of your `MainActivity`. In `MainActivity.kt`:

```java
import android.content.Intent

override fun onNewIntent(intent: Intent) {
  super.onNewIntent(intent)
  setIntent(intent)
}
```

In `MainActivity.java`:

```java
import android.content.Intent;

@Override
public void onNewIntent(Intent intent) {
  super.onNewIntent(intent);
  setIntent(intent);
}
```

To listen to notifications received and the click events in iOS, add the code below in your Objective-C app delegate, `AppDelegate.m` or `AppDelegate.mm`.

Add header files

```objectivec
#import "CountlyReactNative.h"
#import <UserNotifications/UserNotifications.h>
```

Add this call `[CountlyReactNative startObservingNotifications];` in `didFinishLaunchingWithOptions:` method to handle push notification receive and action callbacks when SDK is not initialized.

```objectivec
- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary*)launchOptions
{
  // For push notification received and action callbacks. Add this line before the method's existing return statement.
  [CountlyReactNative startObservingNotifications];
}
```

Before `@end` add these methods

```objectivec
// Required for the notification event. You must call the completion handler after handling the remote notification.
- (void)application:(UIApplication *)application didReceiveRemoteNotification:(NSDictionary*)userInfo fetchCompletionHandler:(void (^)(UIBackgroundFetchResult))completionHandler
{
  [CountlyReactNative onNotification: userInfo];
  completionHandler(0);
}

// Countly passes notification taps here. Passing them on to the bridge delivers them to the JS listeners; a tap is still counted once.
- (void)userNotificationCenter:(UNUserNotificationCenter *)center didReceiveNotificationResponse:(UNNotificationResponse*)response withCompletionHandler:(void (^)(void))completionHandler{
  [CountlyReactNative onNotificationResponse: response];
  completionHandler();
}

// Countly passes notifications that arrive while the app is open here. Passing them on to the bridge delivers them to the JS listener.
- (void)userNotificationCenter:(UNUserNotificationCenter *)center willPresentNotification:(UNNotification*)notification withCompletionHandler:(void (^)(UNNotificationPresentationOptions options))completionHandler{
  [CountlyReactNative onNotification: notification.request.content.userInfo];
  completionHandler(0);
}
```

If your app delegate is written in Swift (`AppDelegate.swift`, the default from React Native 0.77), make the bridge visible to Swift with a bridging header. Create a header file, for example `YourApp-Bridging-Header.h`, with the line below, and set its path in the **Objective-C Bridging Header** build setting of your app target:

```objectivec
#import "CountlyReactNative.h"
```

In `application(_:didFinishLaunchingWithOptions:)`, call this before the method returns:

```swift
CountlyReactNative.startObservingNotifications()
```

Add this method to the `AppDelegate` class. In apps created with React Native 0.77 or 0.78, where `AppDelegate` extends `RCTAppDelegate`, write `override func` instead of `func`:

```swift
func application(_ application: UIApplication, didReceiveRemoteNotification userInfo: [AnyHashable: Any], fetchCompletionHandler completionHandler: @escaping (UIBackgroundFetchResult) -> Void) {
  CountlyReactNative.onNotification(userInfo)
  completionHandler(.noData)
}
```

Add `import UserNotifications` at the top of the file, and this extension after the class. The SDK passes the notifications that arrive while the app is open, and the taps, to these methods, so they must be there:

```swift
extension AppDelegate: UNUserNotificationCenterDelegate {
  func userNotificationCenter(_ center: UNUserNotificationCenter, didReceive response: UNNotificationResponse, withCompletionHandler completionHandler: @escaping () -> Void) {
    CountlyReactNative.onNotificationResponse(response)
    completionHandler()
  }

  func userNotificationCenter(_ center: UNUserNotificationCenter, willPresent notification: UNNotification, withCompletionHandler completionHandler: @escaping (UNNotificationPresentationOptions) -> Void) {
    CountlyReactNative.onNotification(notification.request.content.userInfo)
    completionHandler([])
  }
}
```

With both the Objective-C and the Swift code, turn on **Remote notifications** under **Background Modes** in the **Signing & Capabilities** tab of your app target, so that iOS calls the `didReceiveRemoteNotification` method.

#### Data Structure Received in Push Callbacks

Each field of the message arrives in the push callbacks under its own key:

| Field of the message | Key on Android | Key on iOS |
|---|---|---|
| Message title | `title` | `aps.alert.title` |
| Message text | `message` | `aps.alert.body` |
| Subtitle | Not sent | `aps.alert.subtitle` |
| Media URL | `c.m` | `c.a` |
| On-click URL | `c.l` | `c.l` |
| Buttons | `c.b` | `c.b` |
| Icon | `c.li` | Not sent |
| Sound file name | `sound` | `aps.sound` |
| Badge number | `badge` | `aps.badge` |
| Your own JSON | Your own keys | Your own keys |
| User properties | `c.e.<property>` | `c.e.<property>` |
| Message ID, set by Countly | `c.i` | `c.i` |

Example of the data received on Android:

```json
{
  "c.e.cc": "TR",
  "c.e.dt": "mobile",
  "Key": "value",
  "c.i": "62b59b979f05a1f5e5592036",
  "c.l": "https:\/\/www.google.com\/",
  "c.m": "https:\/\/count.ly\/images\/logos\/countly-logo-mark.png?v2",
  "c.li": "notify_icon",
  "badge": "1",
  "sound": "custom",
  "title": "title",
  "message": "Message"
}
```

Data Received for iOS Platform:

```json
{
 "c": {
  "i": "62b5b945cabedb0870e9f217",
  "l": "https:\/\/www.google.com\/",
  "e": {
   "dt": "mobile",
   "cc": "TR"
  },
  "a": "https:\/\/count.ly\/images\/logos\/countly-logo-mark.png"
 },
 "aps": {
  "mutable-content": 1,
  "alert": {
   "title": "title",
   "subtitle": "subtitle",
   "body": "Message"
  },
  "badge": 1,
  "sound": "custom"
 },
 "Key": "value"
}
```

## User Location

Countly allows you to send geolocation-based push notifications to your users. By default, the Countly Server uses the GeoIP database to deduce a user's location.

### Set User Location

If your app has a different way of detecting location, you may send this information to the Countly Server by using the `countlyConfig.setLocation` or`Countly.setLocation` methods.

We recommend using the `countlyConfig.setLocation` method before initialization to send location. This includes:

- `countryCode` a string in ISO 3166-1 alpha-2 format country code
- `city` a string specifying city name
- `location` a string comma-separated latitude and longitude
- `IP` a string specifying an IP address in IPv4 or IPv6 formats

```javascript
// create Countly config object
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
//...
var countryCode = "us";
var city = "Houston";
var latitude = "29.634933";
var longitude = "-95.220255";
var ipAddress = "103.238.105.167";

countlyConfig.setLocation(countryCode, city, latitude + "," + longitude, ipAddress);
// Set location
await Countly.initWithConfig(countlyConfig); // Initialize the countly SDK with config.
```

Geolocation recording methods may also be called at any time after the Countly SDK has started. To do so, use the `setLocation` method as shown below.

```javascript
// Example for setLocation
var countryCode = "us";
var city = "Houston";
var latitude = "29.634933";
var longitude = "-95.220255";
var ipAddress = "103.238.105.167";

Countly.setLocation(countryCode, city, latitude + "," + longitude, ipAddress);
```

### Disable Location

To erase any cached location data from the device and stop further location tracking, use the following method. Note that if after disabling location, the `setLocation`is called with any non-null value, tracking will resume.

```javascript
//disable location tracking
Countly.disableLocation();
```

To start the SDK with location tracking off, use this config option. A location set with `setLocation` on the config is then not used, and a later `Countly.setLocation` call turns location tracking on again:

```javascript
countlyConfig.disableLocation();
```

## Remote Config

Remote config allows you to modify how your app functions or looks by requesting key-value pairs from your Countly server. The returned values may be modified based on the user profile. For more details, please see the [Remote Config documentation](https://support.countly.com/hc/en-us/articles/9895605514009-Remote-Config).

In the React Native bridge, Remote Config is exposed through the async `Countly.remoteConfig` interface.

### Manual Remote Config Download

There are three ways for manually requesting a remote config update:

- Manually updating everything
- Manually updating specific keys
- Manually updating everything except specific keys.

These calls are async. Normal runtime issues are logged by the SDK and do not throw back into your app code. Each call resolves with a result: `success` is `true` when new values were downloaded, and `error` tells why no values were downloaded (`null` on success).

```javascript
const result = await Countly.remoteConfig.update();
if (!result.success) {
  console.log("Remote config update failed: " + result.error);
}
await Countly.remoteConfig.updateForKeysOnly(["aa", "bb"]);
await Countly.remoteConfig.updateExceptKeys(["aa", "bb"]);
```

### Getting Remote Config Values

To request a stored value, call `Countly.remoteConfig.getValue` with the specified key.

```javascript
const data = await Countly.remoteConfig.getValue("KeyName");
```

If the key does not exist or the value cannot be resolved, this call returns `null`.

### Clearing Stored Remote Config Values

At some point, you might like to erase all the values downloaded from the server. Use:

```javascript
await Countly.remoteConfig.clearValues();
```

### Automatic Downloads and Caching

By default, the SDK downloads remote config values only when you call the update methods. To let the SDK download all values by itself, enable the automatic triggers during initialization. The SDK then downloads all values when it has finished initializing, after the device ID changes without merge, when the SDK leaves temporary device ID mode, and when the `remote-config` consent is given after it had been removed.

```javascript
countlyConfig.enableRemoteConfigAutomaticTriggers();
```

When the device ID changes without merge, the SDK clears the downloaded values. To keep them readable until the next download replaces them, enable value caching:

```javascript
countlyConfig.enableRemoteConfigValueCaching();
```

### Global Download Callbacks

To learn when a download ends, also an automatic one, register a callback during initialization. You can register several callbacks:

```javascript
countlyConfig.remoteConfigRegisterGlobalCallback((requestResult, error, fullValueUpdate, downloadedValues) => {
  if (requestResult === "SUCCESS") {
    // downloadedValues is an object like { key: { value, isCurrentUsersData } }
  }
});
```

The callback gets these parameters:

- `requestResult`: `"SUCCESS"`, `"NETWORK_ISSUE"` when the server could not be reached, or `"ERROR"` for every other failure.
- `error`: the error message, or `null`.
- `fullValueUpdate`: `true` when all values were downloaded, `false` for a download of some keys.
- `downloadedValues`: the values this download returned. Each one has the `value` and `isCurrentUsersData`, which is `false` for a value that was downloaded for an earlier device ID.

### A/B Testing

From version 26.8.0, a remote config download does not enroll the user in A/B tests. To enroll the user in the A/B tests of the downloaded keys with every download, as earlier versions did, use this config option:

```javascript
countlyConfig.enrollABOnRCDownload();
```

## User Feedback

There are several ways to receive user feedback: the Star Rating Dialog and the Feedback Widgets (Survey, NPS, Rating).

In Countly Lite, Star Rating Dialog allows users to give feedback of a rating from 1 to 5. In Countly Enterprise, Feedback Widgets (Survey, NPS, Rating) allow for even more textual feedback from users.

### Star Rating Dialog

The Star-rating integration provides a dialog for getting user feedback about an application. It contains a title, a simple message explaining its purpose, a 1 through 5-star meter for getting users' ratings, and a dismiss button in case the user does not want to give a rating.

This star rating has nothing to do with Google Play Store ratings and reviews. It is simply for getting brief user feedback to be displayed on the Countly dashboard. If the user dismisses the star-rating dialog without giving a rating, the event will not be recorded.

```javascript
Countly.showStarRating();
```

The star-rating dialog's title, message, and dismiss button text may be customized through the `setStarRatingDialogTexts` method. The title and the dismiss button text are used in Android only; iOS shows the message with its own title and close button.

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
// ...
countlyConfig.setStarRatingDialogTexts("Custom title", "Custom message", "Custom dismiss button text");
// Set dialog texts
await Countly.initWithConfig(countlyConfig); // Initialize the countly SDK with config.
```

### Feedback Widget

> [!NOTE]
> Feedback Widgets is a [Countly Enterprise](https://countly.com/enterprise) plugin.

It is possible to display 3 kinds of Feedback widgets: [NPS](https://support.countly.com/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-#h_01HAY62C2QB9K7CRDJ90DSDM0D) (Countly 26.01 and earlier) [NPS](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later), [Surveys](https://support.countly.com/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-#h_01HAY62C2Q965ZDAK31TJ6QDRY) (Countly 26.01 and earlier) [Surveys](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later) and [Rating](https://support.countly.com/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-#h_01HAY62C2R4S05V7WJC5DEVM0N) (Countly 26.01 and earlier) [Rating](https://support.countly.com/hc/en-us/articles/30535855337756) (Countly 27.0 and later). All widgets are shown as webviews, and the same methods are used to present them.

For more detailed information about Feedback Widgets, you can refer to [here](https://support.countly.com/hc/en-us/articles/4652903481753-Feedback-Overview) (Countly 26.01 and earlier) [here](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later).

> [!WARNING]
> Before any feedback widget can be shown, you need to create them in your Countly dashboard.

To show feedback widgets you should use the direct presentation helpers shown below. They show the first available widget with the given selector and, if none matches, a widget of that type. You can optionally provide separate callbacks for when the widget is shown and when it is closed.

```javascript
Countly.feedback.presentNPS(nameIDorTag?: string, widgetShownCallback?: WidgetCallback, widgetClosedCallback?: WidgetCallback): void
Countly.feedback.presentSurvey(nameIDorTag?: string, widgetShownCallback?: WidgetCallback, widgetClosedCallback?: WidgetCallback): void
Countly.feedback.presentRating(nameIDorTag?: string, widgetShownCallback?: WidgetCallback, widgetClosedCallback?: WidgetCallback): void
```

```javascript
Countly.feedback.presentSurvey("onboarding", function() {
  console.log("Widget shown");
}, function() {
  console.log("Widget closed");
});
```

> [!NOTE]
> If you need a more complex logic to display your widgets you can check extended documentation from [here](#extended-feedback-widget-options).

#### Manual Reporting

If you have a custom UI where you collect user feedback or you already have some feedback data in your system you can report that information to specific feedback widgets that you have created in your dashboard through the SDK manually.

This process consists of three steps:

- Retrieving the list of available widgets and picking one. This is the same initial step while using the feedback widgets and reuses the same call to retrieve them.
- Download widget data from the server (here you would use a widget you pick at step one).
- Report the feedback result (for that single widget according to the data from the previous step).

To get your available widget list, use the call below.

```javascript
// with callback
Countly.feedback.getAvailableFeedbackWidgets(function(retrivedWidgets, error){
  if (error != null) {
    console.log("Error : " + error);
  }
  else {
    console.log(retrivedWidgets)
  }
});

//OR async
const response = await Countly.feedback.getAvailableFeedbackWidgets();
if (!response.error) {
  // pick a widget from response.data array
  const widgetInfo = response.data[0];
}
```

To download the widget data use:

```javascript
// with callback
Countly.feedback.getFeedbackWidgetData(widgetInfo, function(retrivedWidgetData, error){
  if (error != null) {
    console.log("Error : " + error);
  }
  else {
    console.log(retrivedWidgetData)
  }
});

//OR async
const response = await Countly.feedback.getFeedbackWidgetData(widgetInfo);
if (!response.error) {
// check the response.data Object to learn what is needed to be reported
  const widgetData = response.data;
}
```

Then after these two steps you would need to create a widgetResult Object and pass it to the function below with the other information you have gathered so far. You can check [this](https://support.countly.com/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HABT18WT0D08H8DR2BAD77T2) in-depth guide to learn how to form this object:

```javascript
Countly.feedback.reportFeedbackWidgetManually(widgetInfo, widgetData, widgetResult);
```

## User Profiles

> [!NOTE]
> User Profiles is a [Countly Enterprise](https://countly.com/enterprise) plugin and built-in [Flex](https://countly.com/flex).

You can provide Countly any details about your users. This will allow you to distinguish the user on the "User Profiles" tab beyond the device ID of the user. For more information, please check the [User Profiles documentation](https://support.countly.com/hc/en-us/articles/4403281285913-User-Profiles).

While the device ID serves as the unique identifier for a user—much like DNA—the User Profile functions as the 'attire' that provides a more personalized, human-readable distinction between users. The backend relies solely on the device ID for identification purposes. However, User Properties allow you to customize and differentiate users in a more meaningful way. Importantly, modifying the User Properties does not affect the underlying user data or their historical information.

### Setting User Properties

> [!WARNING]
> If a property is set as an empty string, it will be deleted on the server side.

#### During Initialization

If possible, set user properties during initialization. The SDK then saves them and sends them right after init:

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
countlyConfig.setUserProperties({
  "username": "USER_NAME",
  "email": "USER_EMAIL",
  "customProperty": "custom value",
});
await Countly.initWithConfig(countlyConfig);
```

The keys name, username, email, organization, phone, picture, picturePath, gender and byear set the predefined properties, and every other key sets a custom property. Values can be texts, numbers, booleans, or lists of those. Other values are skipped with a warning.

#### Custom Values

Custom user properties are any arbitrary values that you would like to store under your user's profile.

```javascript
var data = {};

data.customValueA = "customVal_1";
data.customValueB = "customVal_2";
// ...

Countly.setUserData(data);
```

#### Predefined Values

Predefined user properties are a set of default keys that are commonly used in visitor data collection.

The keys for predefined user data fields are as follows:

| Key | Type | Description |
|---|---|---|
| name | String | User's full name |
| username | String | User's nickname |
| email | String | User's email address |
| organization | String | User's organization name |
| phone | String | User's phone number |
| picture | String | URL to avatar or profile picture of the user |
| picturePath | String | Local path to the user's avatar or profile picture |
| gender | String | User's gender |
| byear | int | User's year of birth as integer |

Bellow you can see how these can be set:

```javascript
var options = {};

options.name = "Nicola Tesla";
options.username = "nicola";
options.email = "info@nicola.tesla";
options.organization = "Trust Electric Ltd";
options.phone = "+90 822 140 2546";
options.picture = "http://www.trust.electric/images/people/nicola.png";
options.picturePath = "";
options.gender = "M";
options.byear = 1919;

Countly.setUserData(options);
```

### Modifying Data

Additionally, you can modify these custom values in various ways like increasing a number, pushing new values to an array, etc. You can see the whole range of operations below.

```javascript
Countly.userData.setProperty("keyName", "keyValue"); //set custom property
Countly.userData.setOnce("keyName", 200); //set custom property only if property does not exist
Countly.userData.increment("keyName"); //increment value in key by one
Countly.userData.incrementBy("keyName", 10); //increment value in key by provided value
Countly.userData.multiply("keyName", 20); //multiply value in key by provided value
Countly.userData.saveMax("keyName", 100); //save max value between current and provided
Countly.userData.saveMin("keyName", 50); //save min value between current and provided
Countly.userData.pushUniqueValue("type", "morning");//insert value to array of unique values
Countly.userData.pushValue("type", "morning");//insert value to array which can have duplicates
Countly.userData.pullValue("type", "morning");//remove value from array
```

`setProperty` sets a predefined property, such as "email", when you give its key, and a custom property for any other key. `incrementBy`, `multiply`, `saveMax` and `saveMin` take whole numbers from -2147483648 to 2147483647. They refuse decimals and larger numbers with an error message.

## Application Performance Monitoring

The Performance Monitoring feature allows you to analyze your application's performance on various aspects. For more details, please review the [Performance Monitoring documentation](https://support.countly.com/hc/en-us/articles/4734457847705-Performance).

The SDK provides manual and automatic mechanisms for Application Performance Monitoring (APM). All of the automatic mechanisms are disabled by default and to start using them you would first need to enable them and give the required consent if it was required:

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
// ...
// this interface exposes the available APM features and their modifications.
countlyConfig.apm.
```

### Custom Traces

You may measure any operation you want and record it using custom traces. First, you need to start a trace by using the `startTrace(traceKey)` method:

```javascript
Countly.startTrace(traceKey);
```

Then you may end it using the `endTrace(traceKey, customMetric)`method, optionally passing any metrics as key-value pairs:

```javascript
const traceKey = "Trace Key";
const customMetric = {
  "ABC": 1233,
  "C44C": 1337
};
Countly.endTrace(traceKey, customMetric);
```

The duration of the custom trace will be automatically calculated upon ending.

Trace names should be non-zero length valid strings, and custom metric values can only be numbers. Trying to start a custom trace with the already started name will have no effect. Trying to end a custom trace with already ended (or not yet started) name will have no effect.

You may also cancel any custom trace you started using the `cancelTrace(traceKey)`method:

```javascript
Countly.cancelTrace(traceKey);
```

Additionally, if you need you may cancel **all** custom traces you started, using the `clearAllTraces()`method:

```javascript
Countly.clearAllTraces();
```

### Network Traces

You may record manual network traces using the `recordNetworkTrace(networkTraceKey, responseCode, requestPayloadSize, responsePayloadSize, startTime, endTime)` method.

A network trace is a collection of measured information about a network request. When a network request is completed, a network trace can be recorded manually to be analyzed via Performance Monitoring later using the following parameters:

- `networkTraceKey`: A non-zero length valid string - `responseCode`: HTTP status code of the received response - `requestPayloadSize`: Size of the request's payload in bytes - `responsePayloadSize`: Size of the received response's payload in bytes - `startTime`: UNIX timestamp in milliseconds for the starting time of the request - `endTime`: UNIX timestamp in milliseconds for the ending time of the request

```javascript
Countly.recordNetworkTrace(networkTraceKey, responseCode, requestPayloadSize, responsePayloadSize, startTime, endTime);
```

### Automatic Device Traces

SDK can automatically track the app start time for you. Tracking of app start time is disabled by default and must be explicitly enabled by the developer during init.

For tracking app start time automatically you will need to enable it in SDK init config:

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");

// enable it here separately with 'apm' interface.
countlyConfig.apm.enableAppStartTimeTracking();
```

This calculates and records the app launch time for performance monitoring.

If you want to determine when the end time for this calculation should be you will have to enable the usage of manual triggers together with enableAppStartTimeTracking during init:

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");

// enable it here separately with 'apm' interface.
countlyConfig.apm.enableAppStartTimeTracking().enableManualAppLoadedTrigger();
```

Now you can call Countly.appLoadingFinished() any time after SDK initialization ( E.g. `componentDidMount` method) to record that moment as the end of app launch time. The starting time of the app load will be automatically calculated and recorded. Note that the app launch time can be recorded only once per app launch. So, the second and following calls to this method will be ignored.

If you also want to manipulate the app launch starting time instead of using the SDK calculated value then you will need to call a third method on the config object with the timestamp (in milliseconds) of that time you want:

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");

// generate the timestamp you want (or you can directly pass a ts)
let ts = Date.now() - 500; // 500 ms before now

// this would also work with manual trigger
countlyConfig.apm.enableAppStartTimeTracking().setAppStartTimestampOverride(ts);
```

### App Time in Background / Foreground

Lastly if you want to enable the SDK to record the time an app is in foreground or background automatically you would need to enable this option during init:

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");

// enable it here separately with 'apm' interface.
countlyConfig.apm.enableForegroundBackgroundTracking();
```

## User Consent

Being compliant with GDPR and other data privacy regulations, Countly provides ways to toggle different Countly tracking features on or off depending on a user's given consent. For more details, please review the [Compliance Hub plugin](https://support.countly.com/hc/en-us/articles/4404570865433-Utilities#h_01HBC3FWCBVBZDYS0NSSGQN5F0) documentation.

Currently, available features with consent control are as follows:

- sessions - tracking when, how often, and how long users use your app
- events - allows sending events to the server
- views - allows tracking which views user visits
- location - allows sending location information
- crashes - allows tracking crashes, exceptions, and errors
- attribution - allows tracking from which campaign did the user come.
- users - allows collecting and providing user information, including custom properties.
- push - allows push notifications,
- metrics - allows sending separate metrics data
- star-rating - allows sending the results from Rating Feedback widgets.
- feedback - allows showing the results from Survey and NPS® Feedback widgets.
- apm - allows application performance monitoring.
- remote-config - allows downloading remote config values from your server.
- content - allows entering the content zone to receive content from the server.

### Setup During Init

The requirement for consent is disabled by default. To enable it, you will have to call `setRequiresConsent` with `true` during initializing Countly.

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
// Enable consent requirement
countlyConfig.setRequiresConsent(true);
```

By default, no consent is given. That means that if no consent is enabled, Countly will not work and no network requests related to its features will be sent.

To give consent during initialization, you have to call `giveConsent` on the config object with an array of consent values. Or, you can use `giveAllConsents` for all consent values.

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
countlyConfig.setRequiresConsent(true);
countlyConfig.giveConsent(["events", "views", "star-rating", "crashes"]);

// or give all consents
countlyConfig.giveAllConsents();
```

The Countly SDK does not persistently store the status of given consents except push notifications. You are expected to handle receiving consent from end-users using proper UIs depending on your app's context. You are also expected to store them either locally or remotely. Following this step, you will need to call the `giveConsent` method on each app launch depending on the permissions you managed to get from the end-users.

Ideally you would give consent during initialization.

### Changing Consent

The end-user can change their mind about consents at a later time.

To reflect these changes in the Countly SDK, you can use the removeConsent or giveConsent methods.

```javascript
// To add/remove consent for a single feature (string parameter)
Countly.giveConsent("events");
Countly.removeConsent("events");

// To add/remove consent for a subset of features (array of strings parameters)
Countly.giveConsent(["events", "views", "star-rating", "crashes"]);
Countly.removeConsent(["events", "views", "star-rating", "crashes"]);
```

You can also either give or remove consent to all possible SDK features:

```javascript
// To add/remove consent for all available features
Countly.giveAllConsent();
Countly.removeAllConsent();
```

## Security and Privacy

### Parameter Tampering Protection

You can set optional `salt` to be used for calculating checksum of request data, which will be sent with each request using `&checksum` field. You need to set exactly the same `salt` on the Countly server. If `salt` on Countly server is set, all requests would be checked for the validity of `&checksum` field before being processed.

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
// ...
countlyConfig.enableParameterTamperingProtection("salt"); // Enable tamper protection salt
await Countly.initWithConfig(countlyConfig); // Initialize the countly SDK with config.
```

Make sure not to use salt on the Countly server and not on the SDK side, otherwise, Countly won't accept any incoming requests.

### Pinned Certificate (Call this method before initialization)

**Terminal**

```bash
openssl s_client -connect try.count.ly:443 -showcerts
```

Run the above command and copy the content inside the begin certificate and the end certificate.

Example files: [Android](https://github.com/Countly/countly-sdk-react-native-bridge/blob/master/example/PushNotificationAssets/android.count.ly.cer) and [iOS](https://github.com/Countly/countly-sdk-react-native-bridge/blob/master/example/PushNotificationAssets/ios.count.ly.cer). Note that Android needs the certificate string, while iOS needs the entire .cer file.

**Android**

```bash
cd AwesomeProject
ls
count.ly.cer
mkdir -p ./android/app/src/main/assets/
cp ./count.ly.cer ./android/app/src/main/assets/
```

**iOS**

1. Open `./ios/AwesomeProject.xcworkspace` in Xcode.
2. Right-click **AwesomeProject**, select **New Group**, and name the group `Resources`.
3. Drag the `count.ly.cer` file into the `Resources` group.
4. Open **Build Phases > Copy Bundle Resources** of your app target, and make sure that `count.ly.cer` is in the list.

**JavaScript**

```javascript
Countly.pinnedCertificates("count.ly.cer");
```

Note that `count.ly.cer` is the name of the file. Replace this file with the one you have.

### Blocked Link Schemes

In Android, the links in content, feedback widgets and push notifications cannot open the `data`, `zip`, `intent`, `file`, `content`, `javascript` and `jar` schemes, and the web views of the SDK do not load resources from them.

### Using Proguard

The Android side of the SDK does not require specific proguard exclusions and can be fully obfuscated.

## Other Features and Notes

### SDK Config Parameters Explained

You may provide your own custom device ID when initializing the SDK using the method below.

```javascript
// create Countly config object
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
// ...
countlyConfig.setDeviceID(DEVICE_ID); // Set device ID
await Countly.initWithConfig(countlyConfig); // Initialize the countly SDK with config.
```

### Example Integrations

You can take a look at our example application in [this GitHub repo](https://github.com/Countly/countly-sdk-react-native-bridge/tree/staging/example). It shows how the majority of the SDK functionality can be used. After you have cloned the repo you can use the python script there to build the example.

### SDK Internal Limits

Countly SDKs have internal limits to prevent users from unintentionally sending large amounts of data to the server. If these limits are exceeded, the data will be truncated to keep it within the limit. You can check the exact parameters these limits affect from [here](https://support.countly.com/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#sdk_internal_limits).

The SDK Internal Limit functions can be accessed via an interface called `sdkInternalLimits`, which is available through the `CountlyConfig` object, as demonstrated in the examples.

#### Key Length

Limits the maximum size of all user set keys (default: 128 chars):

```javascript
const config = new CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxKeyLength(64);
await Countly.initWithConfig(config);
```

#### Value Size

Limits the size of all user-set string segmentation (or their equivalent) values (default: 256 chars):

```javascript
const config = new CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxValueSize(512);
await Countly.initWithConfig(config);
```

#### Picture Value Size

Limits the size of the user profile picture URL or path, which the value size limit does not cover (default: 4096 chars):

```javascript
const config = new CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxValueSizePicture(8192);
await Countly.initWithConfig(config);
```

#### Segmentation Values

Limits the amount of user-set segmentation key-value pairs (default: 100 entries):

```javascript
const config = new CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxSegmentationValues(50);
await Countly.initWithConfig(config);
```

#### Breadcrumb Count

Limits the amount of user-set breadcrumbs that can be recorded (default: 100 entries; exceeding this deletes the oldest one):

```javascript
const config = new CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxBreadcrumbCount(50);
await Countly.initWithConfig(config);
```

#### Stack Trace Lines Per Thread

Limits the stack trace lines that would be recorded per thread (default: 30 lines):

```javascript
const config = new CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxStackTraceLinesPerThread(20);
await Countly.initWithConfig(config);
```

#### Stack Trace Line Length

Limits the characters that are allowed per stack trace line (default: 200 chars):

```javascript
const config = new CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxStackTraceLineLength(300);
await Countly.initWithConfig(config);
```

### SDK Storage and Requests

For iOS: SDK data is stored in Application Support Directory in a file named "Countly.dat" For Android: SDK data is stored in SharedPreferences. A SharedPreferences object points to a file containing key-value pairs and provides simple methods to read and write them.

#### Setting Event Queue Threshold

Events get grouped together and are sent either with the next session update (every 60 seconds by default) or when the number of recorded events reaches a threshold. By default it is 100. To change it, use this config option:

```javascript
countlyConfig.setEventQueueSizeToSend(6);
```

A value that is not a whole number from 1 to 2147483647 is ignored with a warning. `Countly.setEventSendThreshold(6)`, called before `initWithConfig`, does the same.

#### Request Queue Size

While the server cannot be reached, the SDK stores up to 1000 requests by default. When the queue is full, the oldest requests are dropped. To change the limit:

```javascript
countlyConfig.setMaxRequestQueueSize(5000);
```

#### Dropping Old Requests

To drop stored requests that are older than a number of hours instead of sending them, use the config option below. The default, 0, keeps requests of any age:

```javascript
countlyConfig.setRequestDropAgeHours(10);
```

#### Forcing HTTP POST

From version 26.8.0, the SDK sends every request as an HTTP POST request. `Countly.setHttpPostForced` is deprecated and has no effect.

#### Interacting with the Internal Request Queue

When recording events or activities, the requests don't always get sent immediately. Events get grouped together. All the requests contain the same app key which is provided in the `initWithConfig` function.

There are two ways to interact with the app key in the request queue at the moment.

1. You can replace all requests with a different app key with the current app key:

```javascript
//Replaces all requests with a different app key with the current app key.
Countly.replaceAllAppKeysInQueueWithCurrentAppKey();
```

In the request queue, if there are any requests whose app key is different than the current app key, these requests app key will be replaced with the current app key. 2. You can remove all requests with a different app key in the request queue:

```javascript
//Removes all requests with a different app key in request queue.
Countly.removeDifferentAppKeysFromQueue();
```

In the request queue, if there are any requests whose app key is different than the current app key, these requests will be removed from the request queue.

To pack the recorded events into a request and start sending the stored requests now, without waiting for the next timer tick, use the call below. The backoff mechanism and the temporary device ID mode still hold the requests back.

```javascript
Countly.attemptToSendStoredRequests();
```

To delete the stored requests, and the recorded events that are not in a request yet, without sending them, use the call below. Started timed events, running views and pending user property changes are kept, and a request already on its way is not stopped.

```javascript
Countly.flushQueues();
```

### Checking If the SDK Has Been Initialized

In the event you would like to check if initWithConfig has been called, use the function below.

```javascript
Countly.isInitialized().then(result => console.log(result)); // true or false
```

### Attribution

This feature is available for the Enterprise Edition.

There are 2 forms of attribution: direct Attribution and indirect Attribution.

#### Direct Attribution

You can pass "Campaign type" and "Campaign data". The "type" determines for what purpose the attribution data is provided. Depending on the type, the expected data will differ, but usually that will be a string representation of a JSON object.

You can use `recordDirectAttribution` to set attribution values during initialization.

```javascript
const campaignData = 'JSON_STRING';
const config = new CountlyConfig(SERVER_URL, APP_KEY);
config.recordDirectAttribution('CAMPAIGN_TYPE', campaignData);
```

You can also use `recordDirectAttribution` function to manually report attribution later:

```javascript
const campaignData = 'JSON_STRING';
Countly.recordDirectAttribution('CAMPAIGN_TYPE', campaignData);
```

Currently this feature is limited and accepts data only in a specific format and for a single type. That type is "countly". It will be used to record install attribution. The data also needs to be a JSON object in a specific format. Either with the campaign id or with the campaign id and campaign user id.

```javascript
const campaignData = '{"cid":"[PROVIDED_CAMPAIGN_ID]", "cuid":"[PROVIDED_CAMPAIGN_USER_ID]"}';
Countly.recordDirectAttribution('countly', campaignData);
```

From version 26.8.0, you can also give the campaign data as an object, here and in the config. The SDK sends it as JSON text:

```javascript
Countly.recordDirectAttribution("countly", { cid: "[PROVIDED_CAMPAIGN_ID]", cuid: "[PROVIDED_CAMPAIGN_USER_ID]" });
```

#### Indirect Attribution

This feature would be used to report things like advertising ID's. For each platform those would be different values. Use the key `idfa` for the advertising identifier of iOS (IDFA), and `adid` for the advertising ID of Android. Values are sent as text, and `null` values are skipped.

You can use `recordIndirectAttribution` to set attribution values during initialization.

```javascript
const attributionValues = {};
if(Platform.OS.match('ios')){
  attributionValues['idfa'] = 'IDFA';
} else {
  attributionValues['adid'] = 'ADVERTISING_ID';
}

const config = new CountlyConfig(SERVER_URL, APP_KEY);
config.recordIndirectAttribution(attributionValues);
```

You can also use `recordIndirectAttribution` function to manually report attribution later

```javascript
const attributionValues = {};
if(Platform.OS.match('ios')){
  attributionValues['idfa'] = 'IDFA';
} else {
  attributionValues['adid'] = 'ADVERTISING_ID';
}

Countly.recordIndirectAttribution(attributionValues);
```

In case you would be accessing IDFA for ios, for iOS 14+ due to the changes made by Apple, regarding Application Tracking, you need to ask the user for permission to track the Application.

### Custom Metrics

To override the device metrics that the SDK sends when a session begins, or to add custom ones, use this config option:

```javascript
countlyConfig.setMetricOverride({"_carrier": "custom carrier", "_app_version": "2.1"});
```

Values must be non-empty texts. Other values are skipped with a warning. An overridden `_app_version` applies to every request in Android, and only to the session metrics in iOS. If you add custom metrics, you need your own server-side plugin that reads them. Without such a plugin, the server ignores them.

For overriding default metrics or adding extra ones that are sent with begin_session requests, you can use pass 'customMetric' Object to the function `Countly.setCustomMetrics(customMetric)`, 'customMetric' should be an Object with keys and values that are both Strings only. Note that the custom metrics should be set before initialization.

```javascript
var customMetric = {"key": "value"};
Countly.setCustomMetrics(customMetric);
```

For more information on the specific metric keys used by Countly, check [here](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HABT18WWYQ2QYPZY3GHZBA9B).

Example to override 'Carrier' and 'App Version'

```javascript
var customMetric = {"_carrier": "custom carrier", "_app_version": "2.1"};
Countly.setCustomMetrics(customMetric);
```

### Extended Device ID Management

> [!WARNING]
> **Performance risk.** Changing device id with server merging results in huge load on the server as it rewrites all the user history. This should be done only once per user.

You may configure or change the device ID anytime using the method below when you need explicit merge control.

```javascript
Countly.deviceId.changeID(DEVICE_ID, MERGE);
```

You may either allow the device to be counted as a new device or merge it with the existing data on the server. If `MERGE` is set to `true`, the old device ID on the server will be replaced with the new one, and data associated with the old device ID will be merged automatically. Otherwise, if `MERGE` is set to `false`, the device will be counted as a new device on the server.

If you do not need to choose the merge behavior explicitly, use `Countly.deviceId.setID(...)` instead.

### Extended Feedback Widget Options

When the widgets are created, you need to use 2 calls in your SDK to show them: one to get all available widgets for a user and another to display a chosen widget.

To get your available widget list, use the call below.

```javascript
Countly.feedback.getAvailableFeedbackWidgets(function(retrivedWidgets, error){
 if (error != null) {
  console.log("Error : " + error);
 }
 else {
  console.log(retrivedWidgets.length)
 }
});
```

From the callback, get the list of all available widgets that apply to the current device ID.

The objects in the returned list look like this:

```json
{
  "id": "WIDGET_ID",
  "type": "WIDGET_TYPE",
  "name": "WIDGET_NAME",
  "tags": ["WIDGET_TAG"],
  "widgetVersion": "WIDGET_VERSION"
}
```

To determine what kind of widget that is, check the "type" value. The potential values are `survey`, `nps` and `rating`.

Then use the widget type and description (which is the same as provided in the Dashboard) to decide which widget to show.

Pass the retrieved widget object back unchanged when presenting it so metadata such as `widgetVersion` is preserved.

After you have decided which widget you want to display, call the function below.

```javascript
Countly.feedback.presentFeedbackWidget(RETRIEVED_WIDGET_OBJECT, "CLOSE_BUTTON_TEXT", function() {
  console.log("Widgetshown");
},
function() {
  console.log("Widgetclosed");
})
```

The SDK does not use the second parameter. In Android, widgets without a widget version show a close button with the text "Close".

### Server Configuration

Server Configuration is enabled by default. Changes that you make on **Utilities > SDK Manager > SDK Behavior Settings****Manage > General > SDKs > Behavior settings** on your server affect the SDK directly.

In all cases, the configuration may not be applied during the app’s first run. If this is a security sensitive case for the situations, you can provide the server config to the SDK during initialization.

```javascript
config.setSDKBehaviorSettings(configObject: object);
```

If you want to disable automatic config updates from the server, you can prevent the SDK from making server configuration fetch requests. This is useful if you're trying to reduce network traffic or control request counts.

```javascript
countlyConfig.disableSDKBehaviorSettingsUpdates();
```

The settings in SDK Manager also control automatic session tracking, automatic view tracking, automatic crash reporting and the Journey Trigger Views. When a setting is removed in SDK Manager, the SDK goes back to the value that you set with its `CountlyConfig` call, or to its default. Content triggers and request compression also depend on the SDK behavior settings answer, so they do not work while the updates are disabled.

#### Log Gathering

The Countly Server can ask the SDK to send its own log lines, for example while you investigate an issue on a device. When it asks, the SDK uploads its log lines, even when logging is disabled in the config.

> [!NOTE]
> Gathered lines can contain whole requests and server replies, including the device ID and recorded data. Until the SDK knows whether the server asks for them, it holds its log lines in memory. Consider this in your privacy disclosures. The iOS privacy manifest of the SDK declares the diagnostic data that log gathering collects.

#### Connection Test

The Countly Server can also ask the SDK to run a connection test. The SDK then checks that it can reach every endpoint it uses and reports the results to the server.

Both features are started only by the SDK behavior settings, so neither runs when you disable the server configuration updates.

### Backoff Mechanism

SDK would detect if a server is under load and hold off sending requests for a short time if there is no urgency to do so. If you want to disable this behavior you can use this config option:

```javascript
countlyConfig.disableBackoffMechanism();
```

### Request Timeout Duration

Each request the SDK makes has a 30 seconds default timeout duration. If you find it too restrictive or during testing you can change this value by:

```javascript
countlyConfig.setRequestTimeoutDuration(seconds: number);
```

### Custom Network Request Headers

You can add request headers either during initialization or later at runtime.

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
countlyConfig.addCustomNetworkRequestHeaders({
  Authorization: "Bearer token",
  "X-Client": "rn-app",
});

await Countly.initWithConfig(countlyConfig);

Countly.addCustomNetworkRequestHeaders({
  "X-Trace-ID": "12345",
  "X-Environment": "staging",
});
```

Header values are stringified before they are sent. Entries with `null` or `undefined` values are ignored.

### Android Request Queue Cleaner

On Android, the SDK gradually cleans old request data by default. If you need to disable that behavior during initialization, use:

```javascript
countlyConfig.disableGradualRequestCleaner();
```

### Request Compression

From version 26.8.0, the SDK can send request bodies gzip-compressed, so that devices upload less data. Compression is off by default. To turn it on:

```javascript
countlyConfig.enableRequestCompression();
```

The SDK compresses requests only after the SDK behavior settings answer of your server says that the server accepts compressed requests. Countly 27.0.1 and later do. Older servers keep getting plain requests, so you can turn compression on before you upgrade your server. Because the permission comes with the SDK behavior settings, compression needs the settings updates to be on.

The SDK compresses only request bodies from 1 KB to 1 MB, and only when the compressed body is smaller. Requests that upload a profile picture are never compressed. If the server, or a proxy in front of it, does not accept a compressed request, the SDK sends plain requests until the next SDK behavior settings answer allows compression again.

### Changing the Server URL and App Key

After initialization, you can make the SDK send its requests to another server, or report to another app:

```javascript
Countly.changeServerUrl("https://your.new.server.ly");
Countly.changeAppKey("NEW_APP_KEY");
```

After a server URL change, the requests already in the queue, the immediate requests and the web views opened after the call also use the new server. The app key stays the same, so the new server must know the app key. In Android, an invalid URL, or an "http" URL while certificate pinning is set, is ignored with an error log. After a change, the Android SDK sends the push token and the consent state to the new server and fetches the SDK behavior settings and the remote config values from it. In iOS, the URL is used as given, so pass a valid one, and call `sendPushToken` and `remoteConfig.update` again when the new server needs them.

Before an app key change, the running views stop, the recorded events are packed into a request and the running session ends, all with the old app key. After it, a session begins for the new app if one was running. The requests already in the queue keep the app key they were created with: `replaceAllAppKeysInQueueWithCurrentAppKey` moves them to the new app, and `removeDifferentAppKeysFromQueue` drops them. In Android, the "YOUR_APP_KEY" placeholder and the current key are ignored. In iOS, only an automatic session ends and begins again, running custom traces are cancelled, and `sendPushToken` and `remoteConfig.update` have to be called again when the new app needs them.

Both changes are kept in memory only: the next initialization uses the server URL and app key in the config.

### Health Check

Once per initialization, the SDK sends a health check request to the Countly Server. It reports the error and warning counts of the SDK, its log codes, the status code and error of the last failed request, the backoff counts, and which SDK features the app uses. If consent is required, it needs the `metrics` consent. To disable the health check:

```javascript
countlyConfig.disableHealthCheck();
```

### Orientation Tracking

The SDK records the orientation of the device and its changes by default. To stop this, use:

```javascript
countlyConfig.setTrackOrientationChanges(false);
```

### Recording Metrics

You can send device metrics with a separate call if needed. If you do not provide any override the SDK will collect this data internally:

```javascript
Countly.recordMetrics(metricsOverride?: Record<string, string>): void;
```

You can check possible values you can override from [here](https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts#h_01HABT18WWYQ2QYPZY3GHZBA9B).
