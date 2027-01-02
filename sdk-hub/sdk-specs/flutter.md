---
title: "Flutter"
id: 360037944212
url: https://support.countly.com/hc/en-us/articles/360037944212-Flutter
section: "SDK Specs"
edited_at: 2026-12-28T10:31:49Z
---

# Flutter

This documentation is for the Countly Flutter SDK version 26.8.X. The SDK source code repository can be found [here.](https://github.com/Countly/countly-sdk-flutter-bridge)

This SDK requires Flutter 3.16 or newer and Dart 3.2 or newer.

For iOS builds, this SDK requires a minimum Deployment Target of iOS 15.0. If your app builds its plugins with Swift Package Manager, it also requires Xcode 15.0 or newer, because the package manifest of the plugin declares `swift-tools-version:5.9`.

For Android builds, this SDK requires a minimum Android version of 5.0 (API Level 21).

For Web builds, this SDK is compatible with browsers that support ECMAScript 5. Minimum versions of major internet browsers that fully support ES5 are:

| IE* | Edge | Firefox | Firefox (Android) | Opera | Opera (Mobile) | Safari | Safari (iOS) | Chrome | Chrome (Android) |
|---|---|---|---|---|---|---|---|---|---|
| 11 | 12 | 21 | 96 | 15 | 64 | 6 | 6 | 23 | 98 |

To examine the example integrations, please have a look [here.](#example-integrations)

## Adding the SDK to the Project

Add this to your project's `pubspec.yaml` file:

```yaml
dependencies:
  countly_flutter: ^26.8.0
```

After you can install packages from the command line with Flutter:

```bash
flutter pub get
```

### Android Repository

On Android, this SDK uses the Countly Android SDK, which is published in the Countly Maven repository at `https://maven.countly.com`. The SDK adds this repository to your Android build. Add it yourself, next to `google()` and `mavenCentral()`, when:

- your app declares its repositories in `settings.gradle`,
- your app uses the Flutter module as AAR files (`flutter build aar`),
- your build downloads its dependencies through a mirror of Maven Central (add the repository to the mirror).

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

The shortest way to initialize the SDK, if you want Countly SDK to take care of device ID seamlessly, is to use the code below.

```java
// Create the configuration with your app key and server URL
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);

// Initialize with that configuration
Countly.initWithConfig(config).then((value){
  // handle extra logic after init
});
```

Please check [here](https://support.countly.com/hc/en-us/articles/900000908046#h_01HABSX9KX44C9SF48WRPQNCP3) for more information on how to acquire your application key (APP_KEY) and server URL.

A "CountlyConfig" object is used to configure the SDK during initialization. As shown above, you would create a "CountlyConfig" object and then call its provided methods to enable the functionalities you need before initializing the SDK.

Click [here](#sdk-config-parameters-explained) for more information about the "CountlyConfig" object functionalities.

> [!NOTE]
> If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from [here](https://support.countly.com/hc/en-us/articles/21273428876700).

### SDK Data Storage

SDK data storage locations are platform-specific:

- For **iOS**, the SDK data is stored in the Application Support Directory in a file named "Countly.dat"
- For **Android**, the SDK data is stored in SharedPreferences. A SharedPreferences object points to a file containing key-value pairs and provides simple reading and writing methods.
- For **Web**, the SDK data is stored in the Local Storage of the browser. The events and requests that the page has not sent yet are kept in the Session Storage of the tab while the page can send them.

### Web Builds

On the web, the SDK loads the Countly Web SDK script when you call `initWithConfig`. By default, it loads the Web SDK version that this SDK release uses from the jsDelivr CDN (`https://cdn.jsdelivr.net/npm/countly-sdk-web@26.8.0/lib/countly.min.js`). If the script does not load within 10 seconds, init fails and the Countly calls do nothing on that page. A later `initWithConfig` call can try again.

To serve the script yourself, for example because content blockers block the CDN address, give its full address during initialization. Serve the `countly.min.js` file of the same Web SDK version:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setWebSDKUrl("https://yourdomain.com/countly.min.js");
```

The SDK supports WebAssembly builds (`flutter build web --wasm`). It reports the app version from the `version.json` file of your web build.

## SDK Logging

If logging is enabled, then our SDK will print out debug messages about its internal state and encountered problems.

We advise doing this while implementing Countly features in your application.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setLoggingEnabled(true);
```

For more information on where to find the SDK logs you can check the documentation [here](https://support.countly.com/hc/en-us/articles/21273428876700#h_01HABSX9KXC5S8Q1NQWDZ33HXC).

In Android, to keep the console logs of the SDK off in release builds, even when logging is enabled, use:

```java
config.disableSDKLoggingInProduction();
```

This affects only the console output. A log listener keeps receiving the messages.

### Log Listener

To receive the log messages of the SDK in your app, for example to forward them to your own logging, set a log listener during initialization. The listener gets every log message and its level, also when logging is disabled. On the web, it gets only the messages of the Flutter layer, not the messages of the Web SDK.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setLogListener((String message, LogLevel level) {
  // forward the message to your own logging
});
```

The SDK calls the listener inside its own calls. Return quickly from the listener, and do not call the SDK from it.

## Crash Reporting

This feature allows the Countly SDK to record crash reports of either encountered issues or exceptions which cause your application to crash. Those reports will be sent to your Countly server for further inspection.

If a crash report can not be delivered to the server (e.g. no internet connection, unavailable server), then SDK stores the crash report locally in order to try again later.

### Automatic Crash Handling

If you want to enable automatic unhandled crash reporting, you need to call this before init:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.enableCrashReporting()
```

By doing that it will automatically catch all errors that are thrown from within the Flutter framework. The SDK records the errors that reach `FlutterError.onError` and `PlatformDispatcher.instance.onError`. The handlers that your app set before init keep working: the SDK calls them after it records the error. If your app sets one of these handlers after init, your handler replaces the handler of the SDK. Then report the errors from your handler with `Countly.recordDartError(error, stackTrace)`.

In iOS, the SDK also passes crashes on to the crash handlers that were installed before it, and crash tools installed after it keep working. With crash reporting enabled, a SIGPIPE signal that your app neither ignores nor handles ends the app after the SDK reports it. If your app must survive a broken pipe, ignore or handle SIGPIPE before init.

In Android, you can add the stack traces of all Java threads to the recorded crashes, the errors reported from Dart included:

```java
config.enableRecordAllThreadsWithCrash();
```

### Automatic Crash Report Segmentation

You may add a key/value segment to crash reports. For example, you could set which specific library or framework version you used in your app. You may then figure out if there is any correlation between the specific library or another segment and the crash reports.

The following call will add the provided segmentation to all recorded crashes. Use the following function for this purpose:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setCustomCrashSegment(Map<String, Object> segments);
```

### Handled Exceptions

There are multiple ways you could report a handled exception/error to Countly.

This call does not add a stacktrace automatically. If it is required, it should be provided to the function. A potential use case would be to `exception.toString()`

```java
Countly.logException(String exception, bool nonfatal, [Map<String, Object> segmentation])
```

The issue is recorded with a provided Exception object. If no stacktrace is set,`StackTrace.current` will be used.

```java
Countly.logExceptionEx(Exception exception, bool nonfatal, {StackTrace? stacktrace, Map<String, Object>? segmentation})
```

The exception/error is recorded through a string message. If no stack trace is provided, `StackTrace.current` will be used.

```java
Countly.logExceptionManual(String message, bool nonfatal, {StackTrace? stacktrace, Map<String, Object>? segmentation})
```

Below are some examples that how to log handled/nonfatal and unhandled/fatal exceptions manually.

**1. Manually report exception**

```java
bool nonfatal = true; // Set it false in case of fatal exception
// With Exception object
Countly.logExceptionEx(EXCEPTION_OBJECT, nonfatal);

// With String message
Countly.logExceptionManual("MESSAGE_STRING", nonfatal);
```

**2. Manually report exception with stack trace**

```java
bool nonfatal = true; // Set it false in case of fatal exception
// With Exception object
Countly.logExceptionEx(EXCEPTION_OBJECT, nonfatal, stacktrace: STACK_TRACE_OBJECT);

// With String message
Countly.logExceptionManual("MESSAGE_STRING", nonfatal, stacktrace: STACK_TRACE_OBJECT);
```

**3. Manually report exception with segmentation**

```java
bool nonfatal = true; // Set it false in case of fatal exception
// With Exception object
Countly.logExceptionEx(EXCEPTION_OBJECT, nonfatal, segmentation: {"_facebook_version": "0.0.1"});

// With String message
Countly.logExceptionManual("MESSAGE_STRING", nonfatal, segmentation: {"_facebook_version": "0.0.1"});
```

**4. Manually report exception with stack trace and segmentation**

```java
bool nonfatal = true; // Set it false in case of fatal exception
// With Exception object
Countly.logExceptionEx(EXCEPTION_OBJECT, nonfatal, stacktrace: STACK_TRACE_OBJECT, segmentation: {"_facebook_version": "0.0.1"});

// With String message
Countly.logExceptionManual("MESSAGE_STRING", nonfatal, stacktrace: STACK_TRACE_OBJECT, segmentation: {"_facebook_version": "0.0.1"});
```

### Crash Breadcrumbs

Throughout your app, you can leave crash breadcrumbs which would describe previous steps that were taken in your app before the crash. After a crash happens, they will be sent together with the crash report.

The following function call adds a crash breadcrumb:

```java
Countly.addCrashLog(String logs)
```

## Events

[Event](https://support.countly.com/hc/en-us/articles/4403721560857) is any type of action that you can send to a Countly instance, e.g purchase, settings changed, view enabled and so. This way it's possible to get much more information from your application compared to what is sent from Flutter SDK to Countly instance by default.

All data passed to the Countly server via SDK or API should be in UTF-8.

In the SDK all event-related functionality can be browsed from the returned interface on:

```java
Countly.instance.events
```

When providing segmentation for events, the following primitive data types are supported: "String," "int," "double," and "bool." Additionally, Lists composed of these primitive types are also supported. Please note that no other data types will be recorded.

Record events after you call `initWithConfig`. The SDK ignores the events recorded before that call, and it logs an error for them. The events recorded while an init that you did not await still runs are kept.

### Recording Events

We will be recording a **purchase** event. Here is a quick summary of what information each usage will provide us:

- Usage 1: how many times a **purchase** event occurred.
- Usage 2: how many times a **purchase** event occurred + the total amount of those purchases.
- Usage 3: how many times a **purchase** event occurred + which countries and application versions those purchases were made from.
- Usage 4: how many times a **purchase** event occurred + the total amount both of which are also available segmented into countries and application versions.
- Usage 5: how many times **purchase** event occurred + the total amount both of which are also available segmented into countries and application versions + the total duration of those events (under Timed Events topic below).

The function signature as follows

```java
Future<String?> recordEvent(String key, [Map<String, Object>? segmentation, int? count, double? sum, int? duration])
```

1. Event key and count

```java
Countly.instance.events.recordEvent('purchase', null, 1);
```

2. Event key, count and sum

```java
Countly.instance.events.recordEvent('purchase', null, 1, 0.99);
```

3. Event key and count with segmentation(s)

```java
Map<String, Object>? segmentation = {
  'country': 'Germany',
  'app_version': '1.0',
  'rating': 10,
  'precision': 324.54678,
  'timestamp': 1234567890,
  'clicked': false,
  'languages': ['en', 'de', 'fr'],
  'sub_names': ['John', 'Doe', 'Jane']
};

Countly.instance.events.recordEvent('purchase', segmentation, 1);
```

4. Event key, count and sum with segmentation(s)

```java
Map<String, Object>? segmentation = {
  'country': 'Germany',
  'app_version': '1.0',
  'rating': 10,
  'precision': 324.54678,
  'timestamp': 1234567890,
  'clicked': false,
  'languages': ['en', 'de', 'fr'],
  'sub_names': ['John', 'Doe', 'Jane']
};

Countly.instance.events.recordEvent('purchase', segmentation, 1, 0.99);
```

5. Event key, count, sum and duration with segmentation(s)

```java
Map<String, Object>? segmentation = {
  'country': 'Germany',
  'app_version': '1.0',
  'rating': 10,
  'precision': 324.54678,
  'timestamp': 1234567890,
  'clicked': false,
  'languages': ['en', 'de', 'fr'],
  'sub_names': ['John', 'Doe', 'Jane']
};

Countly.instance.events.recordEvent('purchase', segmentation, 1, 0.99, 1);
```

### Timed Events

It's possible to create timed events by defining a start and a stop moment.

```java
// Basic event
Countly.instance.events.startEvent("Timed Event");

Timer timer = Timer(new Duration(seconds: 5), () {
  Countly.instance.events.endEvent('Timed Event');
});
```

You may also provide additional information when ending an event. However, in that case, you have to provide the segmentation, count, and sum. The default values for those are "null", 1 and 0.

```java
// Event with Segment, sum and count
Countly.instance.events.startEvent("Timed Event With Segment, Sum and Count");

Timer timer = Timer(new Duration(seconds: 5), () {
  Map<String, Object>? segmentation = {
    'country': 'Germany',
    'app_version': '1.0',
    'rating': 10,
    'precision': 324.54678,
    'timestamp': 1234567890,
    'clicked': false,
    'languages': ['en', 'de', 'fr'],
    'sub_names': ['John', 'Doe', 'Jane']
  };
  
  Countly.instance.events.endEvent('Timed Event With Segment, Sum and Count', segmentation, 1, 0.99);
});
```

You may cancel the started timed event in case it is not relevant anymore:

```java
//start some event
Countly.instance.events.startEvent(eventName);

//wait some time

//cancel the event
Countly.instance.events.cancelEvent(eventName);
```

## Sessions

### Automatic Session Tracking

Automatic sessions tracks user activity with respect to the app visibility. Basically it handles making certain requests to the server to inform it about the user session. Automatic sessions are enabled by default and SDK handles the necessary calls (by sending start session, update session and end session requests) to track a session automatically. This is how it works:

- **Start/Begin session Request:** It is sent to the server when the app comes back to the foreground from the background, and it includes basic metrics.
- **Update Session Request:** It automatically sends a periodical (60 sec by default) update session request while the app is in the foreground. You can change this interval, in seconds, with `setUpdateSessionTimerDelay` on the config object. Values below 1 second are ignored.
- **End Session Request:** It is sent at the end of a session when the app goes to the background or terminates.

### Manual Sessions

> [!NOTE]
> **Platform Info**
> The Web platform supports only Hybrid mode; manual update call not supported.

Sometimes, it might be preferable to control the session manually instead of relying on the SDK.

It can be enabled during init with:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.enableManualSessionHandling();
```

Afterwards it is up to the implementer to make calls to:

- Begin session (Starts a session)
- Update session duration (By default, you would call this every 60 seconds after beginning a session so that it is not closed server side. If you would want to increase that duration, you would have to increase the "Maximal Session Duration" in your server API configuration)
- End session (Ends and updates duration)

You can use the 'sessions interface' to make these calls:

```java
Countly.instance.sessions.beginSession();
Countly.instance.sessions.updateSession();
Countly.instance.sessions.endSession();
```

#### Hybrid Mode

You can give the control of the update session calls to the SDK. Then you call only `beginSession` and `endSession`, and the SDK updates the running session by itself:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.enableManualSessionHandling();
config.enableManualSessionControlHybridMode();
```

The Web platform always uses this mode when manual session handling is enabled.

## Content Zone

The Content Zone feature enhances user engagement by delivering various types of content blocks, such as in-app messaging, ads, or user engagement prompts by utilizing Journeys. These content blocks are dynamically served from the content builder on the server, ensuring that users receive relevant and up-to-date information.

Content support for Android platform is available only on API level 28 and above.

> [!NOTE]
> For learning how you can use Journeys & Content Builder to create In-App messages you can check [this](https://support.countly.com/hc/en-us/articles/18995770340380) article.

Only thing you need to do to enable the this feature and start fetching content from the server according to your Journeys, use the following method:

```java
Countly.instance.content.enterContentZone()
```

This call will retrieve and display any available content for the user. It will also regularly check if a new content is available, and if it is, will fetch and show it to the user.

You can also enter the content zone without code, with the Content Zone setting in SDK Manager (Enable Content Zone in Countly versions before 27.0). In Android and iOS, the SDK applies this setting only when it starts, and on the very first start, when the first SDK behavior settings arrive. A change of the setting while the app runs takes effect at the next start, so the setting never exits a content zone that your app entered.

If consent is required, the content zone needs the `content` consent. On the web, when the device ID changes without merge, the SDK exits the content zone and closes the content of the previous user. Call `enterContentZone` again to show content to the new user.

### Fine Tuning Content

Content checks happen every 30 seconds by default. This can be configured while initializing the SDK. In Android and iOS, values of 15 seconds or less are ignored. On the web, values below 15 seconds are raised to 15 seconds.

```java
countlyConfig.content.setZoneTimerInterval(60) //in seconds
```

If you need to trigger a Journey and display its content after a specific user action you can use the method below to fasten the process:

```java
Countly.instance.content.refreshContentZone()
```

When you want to exit from content zone and stop SDK from checking for available content you can use this method:

```java
Countly.instance.content.exitContentZone()
```

It also closes the content that is on the screen.

To get informed when a user closes a content you can register a global content callback during SDK initialization:

> [!NOTE]
> **Platform Info**
> This feature is not supported in the Web platform.

```java
countlyConfig.content.setGlobalContentCallback((contentStatus, contentData))
```

```java
typedef ContentCallback = void Function(ContentStatus contentStatus, Map<String, dynamic> contentData);
```

The `contentStatus` will indicate either `ContentStatus.completed` or `ContentStatus.closed`.

### Content Triggers

From version 26.8.0, with Countly 27.0.1 or later, the SDK shows the content of a journey or a campaign right after the action that starts it, in Android and iOS. The server sends the list of these actions, the content triggers, with the SDK behavior settings. When your app records one of them while the content zone is entered, the SDK sends its queued data and asks for the content at once, instead of waiting for the next content check.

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

```java
config.content.disableAutoContentTriggers();
```

### Display Options

SDK offers two distinct ways for you to display your content. Immersive mode is on by default and avoids cutouts but if you find it too aggressive you can switch to safe area mode during SDK initialization to also avoid navigation bar and status bar:

```java
config.content.setWebviewDisplayOption(WebViewDisplayOption.safeArea);
// or
config.content.setWebviewDisplayOption(WebViewDisplayOption.immersive);
```

In iOS, you can also change how content is displayed. These options are experimental, and they can change in a future release:

```java
// turn off pinch and double tap zoom in the content web view
config.content.disableZoom();
// keep the content in its portrait layout whatever the device orientation is
config.content.disableRotation();
// reload content whose page does not appear while it loads, instead of closing it
config.content.enableContentReloadOnStall();
// how long content may take to appear before it is reloaded, in milliseconds (default 1000)
config.content.setContentReloadOnStallTimeout(2000);
```

> [!WARNING]
> `disableRotation` is meant for apps that lock their own orientation. In an app that rotates, the content keeps its portrait placement, which can put it outside the visible area of a landscape window.

In Android, you can turn off every feature that the SDK shows in a web view: content, feedback widgets and rating widgets:

```java
config.disableWebView();
```

When the SDK requests content, feedback widgets and rating widgets, it sends the theme that your app uses, light or dark, so that they are shown in a matching theme. This happens automatically in Android, iOS and Web.

### Global Content Segmentation

You can add a segmentation to every event that content records, and to the events of NPS, survey and rating widgets, in Android, iOS and Web:

```java
Countly.instance.content.setGlobalContentSegmentation({"app_section": "store", "plan": "pro"});

// to clear it
Countly.instance.content.setGlobalContentSegmentation({});
```

Each call replaces the previous segmentation, and an empty map clears it. The segmentation is kept while the app runs, and it is not restored after a restart. In iOS, `presentRatingWidgetWithID` does not send it.

> [!NOTE]
> This is an experimental feature, and it can change in a future release.

### Previewing Content

To show one specific content, for example while you test it, preview it by its ID, in Android and iOS. This fetches the content once and does not start periodic content updates:

```java
Countly.instance.content.previewContent("CONTENT_ID");
```

> [!NOTE]
> This is an experimental feature, and it can change in a future release.

## View Tracking

> [!NOTE]
> **Platform Info**
> The Web platform supports only the startAutoStoppedView and startView calls. On the web, both record the view as a page view, and the next view ends it.

The SDK provides access to all view-related functionality through the interface returned by:

```java
Countly.instance.views
```

### Manual View Recording

You can manually track views in your application.

When starting a view it would return an ID. This ID can be used to further interract with the view to pause, resume and stop it. You can start multiple views with the same name. The ID is used to uniquely identify the view.

Views will be automatically paused when going to the background, and resumed when coming back.

#### Auto Stopped Views

If you want to start a view that will be automatically stopped when starting another view, use the following method:

```java
// record a view on your application
final String? viewID = await Countly.instance.views.startAutoStoppedView("Dashboard");
```

You can also specify the custom segmentation key-value pairs while starting views:

```java
Map<String, Object> segmentation = {
  "country": "Germany",
  "app_version": "1.0",
  "rating": 10,
  "precision": 324.54678,
  "timestamp": 1234567890,
  "clicked": false,
  "languages": ["en", "de", "fr"],
  "sub_names": ["John", "Doe", "Jane"]
};

final String? anotherViewID = Countly.instance.views.startAutoStoppedView("HomePage", segmentation);
```

#### Regular Views

Opposed to "auto stopped views", with regular views you can have multiple of them started at the same time, and then you can control them independently. You can manually start a view using the `startView`method with a view name. This will start tracking a view and return a unique identifier, and the view will remain active until explicitly stopped using `stopViewWithName` or `stopViewWithID`

```java
// record a view on your application
Countly.instance.views.startView("HomePage");
final String? viewID = await Countly.instance.views.startView("Dashboard");
```

You can also specify the custom segmentation key-value pairs while starting views:

```java
Map<String, Object> segmentation = {
  "country": "Germany",
  "app_version": "1.0",
  "rating": 10,
  "precision": 324.54678,
  "timestamp": 1234567890,
  "clicked": false,
  "languages": ["en", "de", "fr"],
  "sub_names": ["John", "Doe", "Jane"]
};

final String? anotherViewID = Countly.instance.views.startView("HomePage", segmentation);
```

#### Stopping Views

Stopping a view can either be done using the view id or the name. If there are multiple views with the same name (they would have different identifiers) and you try to stop one with that name, the SDK would close one of those randomly.

Below you can see example ways of stopping views.

```java
Countly.instance.views.stopViewWithName("HomePage");
```

This function allows you to manually stop the tracking of a view identified by its name. You can also specify the custom segmentation key-value pairs while stopping views:

```java
Countly.instance.views.stopViewWithName("HomePage", segmentation);
```

You can also stop view tracking by its unique idetifier using `stopViewWithID`

```java
Countly.instance.views.stopViewWithID(viewID);
```

You can also specify the custom segmentation key-value pairs while stopping views:

```java
Countly.instance.views.stopViewWithID(anotherViewID, segmentation);
```

You can stop all views tracking using `stopAllViews`

```java
Countly.instance.views.stopAllViews();
```

You can also specify the custom segmentation key-value pairs while stopping all views:

```java
Countly.instance.views.stopAllViews(segmentation);
```

#### Pausing and Resuming Views

This SDK allows you to start multiple views at the same time. If you are starting multiple views at the same time it might be necessary for you to pause some views while others are still continuing. This can be achieved by using the unique identifier you get while starting a view.

You can pause view tracking by its unique identifier using `pauseViewWithID`

```java
Countly.instance.views.pauseViewWithID(viewID);
```

This function temporarily pauses the tracking of a view identified by its unique identifier.

You can resume view tracking by its unique identifier using `resumeViewWithID:`

```java
Countly.instance.views.resumeViewWithID(viewID);
```

This function resumes the tracking of a view identified by its unique identifier.

#### Adding Segmentation to Started Views

You can add segmentation values to a view before it ends. This can be done as many times as desired and the final segmentation that will be send to the server would be the cumulative sum of all segmentations.

So, once added, any segmentation key/value pairs will stay until that view ends. The only way to change it before it ends would be to provide a new value under the key you want to update. In that case, when a particular segmentation value for a specific key has been updated, only the latest value will be used.

Here is an example on how to achieve that using the view name:

```java
String viewName = 'HomePage';
await Countly.instance.views.startView(viewName);

Map<String, Object> segmentation = {
  "country": "Germany",
  "app_version": "1.0",
  "rating": 10,
  "precision": 324.54678,
  "timestamp": 1234567890,
  "clicked": false,
  "languages": ["en", "de", "fr"],
  "sub_names": ["John", "Doe", "Jane"]
};

await Countly.instance.views.addSegmentationToViewWithName(viewName, segmentation);
```

Here is an example for how to add segmentation to a view using its ID:

```java
String? viewID = await Countly.instance.views.startView('HomePage');

Map<String, Object> segmentation = {
  "country": "Germany",
  "app_version": "1.0",
  "rating": 10,
  "precision": 324.54678,
  "timestamp": 1234567890,
  "clicked": false,
  "languages": ["en", "de", "fr"],
  "sub_names": ["John", "Doe", "Jane"]
};

await Countly.instance.views.addSegmentationToViewWithID(viewID!, segmentation);
```

### Global View Segmentation

It is possible to set global segmentation for all recorded views. This can be done either during initialization or subsequently. Segmentation provided with the start or stop calls will take precedence, and neither of them can override segmentation keys used by the SDK internally for views.

For setting global segmentation values during SDK initialization, use the following method:

```java
// set global segmentation at initialization
final CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setGlobalViewSegmentation(segmentation);
```

If you want to change the segmentation after initialization, you can use one of the following methods.

The`setGlobalViewSegmentation` method will replace the previously set values..

```java
Countly.instance.views.setGlobalViewSegmentation(segmentation);
```

The `updateGlobalViewSegmentation` method will modify the previously set values and overwrite any previously set keys.

```java
Countly.instance.views.updateGlobalViewSegmentation(segmentation);
```

## Device ID Management

A device ID is a unique identifier for your users. You may specify the device ID or allow the SDK to generate it. When providing your device ID, ensure it is unique for all users. Potential sources for such an ID include the username, email, or other internal ID used by your other systems.

You may provide your custom device ID when initializing the SDK:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setDeviceId(DEVICE_ID);
```

### Changing the Device ID

> [!WARNING]
> If you need a more complicated logic or using the SDK version 24.7.0 and below then you will need to use this method mentioned [here](#extended-device-id-management).

You may configure or change the device ID anytime using:

```java
Countly.instance.deviceId.setID(DEVICE_ID);
```

When using `setID`, the SDK determines internally if the device will be counted as a new device on the server or if it will merge the new and old IDs. If the previous ID was generated by the SDK (`DeviceIDType.SDK_GENERATED`), then `setID` merges the device ID. In any other case, `setID` changes the device ID without merging.

Note: `setID` cannot be used to enter temporary ID mode.

### Temporary Device ID

> [!WARNING]
> If you need a more complicated logic or using the SDK version 24.7.0 and below then you will need to use this method mentioned [here](#temporary-device-id-1).

You may use a temporary device ID mode to keep all requests on hold until the device ID is set later.

You can enable temporary device ID mode when initializing the SDK:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.enableTemporaryDeviceIDMode();

// Initialize with that configuration
Countly.initWithConfig(config);
```

To enable a temporary device ID after initialization, you can call:

```java
Countly.instance.deviceId.enableTemporaryIDMode();
```

The SDK will be in temporary device ID mode, all requests will be on hold and they will be persistently stored.

When in temporary device ID mode, method calls for presenting feedback widgets and updating remote config will be ignored.

Later, when a new device ID is set using `Countly.instance.deviceId.setID(DEVICE_ID);` method, all requests that have been kept on hold will be sent with the new device ID.

### Clearing the Stored Device ID

The SDK stores the device ID on the first run and keeps using it on every later start, so a device ID given in the config on a later start is ignored. During development, you can make the SDK clear the stored device ID when it starts, in Android and iOS, so that it uses the device ID given with `setDeviceId`:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setDeviceId("new_device_id");
config.enableClearStoredDeviceId();
```

Without a device ID in the config, Android generates a new device ID on every start, and iOS keeps its generated device ID.

> [!WARNING]
> The cleared device ID cannot be recovered. Use this option only during development and testing.

### Retrieving Current Device ID

You may want to see what the current device ID is. For that, you can use the following call:

```java
String? currentDeviceId = await Countly.instance.deviceId.getID();
```

You can use `getIDType` method which returns a `DeviceIDType` to get the current device ID type. The ID type is an enum with the possible values of:

- "DEVELOPER_SUPPLIED" - device ID was supplied by the host app.
- "SDK_GENERATED" - device ID was generated by the SDK.
- "TEMPORARY_ID" - the SDK is in temporary device ID mode.

```java
DeviceIdType? deviceIdType = await Countly.instance.deviceId.getIDType();
```

### Device ID Generation

When the SDK is initialized for the first time with no device ID, it will generate a device ID that is a random UUID.

## Push Notifications

Countly gives you the ability to send Push Notifications to your users using your app with the Flutter SDK integration. For more information on how to best use this feature you can check [this](https://support.countly.com/hc/en-us/articles/26328315198620) article.

To make this feature work you will need to make some configurations both in your app and at your Countly server. Each platform (Android, iOS and Web) needs different steps to integrate the Push Notification feature into your application, as explained below.

### Integration

#### Android Setup

Step 1: For FCM credentials setup please follow the instruction from [here](https://support.countly.com/hc/en-us/articles/360037754031#h_01HNF9WBDT037TDHVHRSEPEMZV).

Step 2: Make sure you have `google-services.json` from [https://firebase.google.com/](https://firebase.google.com/)

Step 3: Make sure the app package name and the `google-services.json` `package_name` matches.

Step 4: Place the `google-services.json` file inside `android/app`

Step 5: Add the following line in file `android/app/src/main/AndroidManifest.xml` inside `application` tag.

```xml
<application ...>
...
  <service android:name="ly.count.dart.countly_flutter.CountlyMessagingService">
    <intent-filter>
      <action android:name="com.google.firebase.MESSAGING_EVENT" />
    </intent-filter>
  </service>
</application>
```

Step 6: Add the following line in file `android/build.gradle`

```java
buildscript {
  dependencies {
    classpath 'com.google.gms:google-services:LATEST'
    }
}
```

You can get the latest version from [here](https://firebase.google.com/support/release-notes/android#latest_sdk_versions) and [here.](https://developers.google.com/android/guides/google-services-plugin)

Step 7: Add the following lines in file `android/app/build.gradle`. Replace `ANDROID_SDK_VERSION` with the Android SDK version that your Flutter SDK version uses, which the Flutter SDK's [CHANGELOG](https://github.com/Countly/countly-sdk-flutter-bridge/blob/master/CHANGELOG.md) lists as its underlying Android SDK version. A newer Android SDK version would replace the one the Flutter SDK was built and tested with.

```java
dependencies {
  implementation 'ly.count.android:sdk:ANDROID_SDK_VERSION'
  implementation 'com.google.firebase:firebase-messaging:LATEST'
}
// Add this at the bottom of the file
apply plugin: 'com.google.gms.google-services'
```

#### iOS Setup

First, you will need to acquire Push Notification credentials from Apple. (If you don't have them you can check [this](https://support.countly.com/hc/en-us/articles/360037753511#h_01HNF5NPFR0W8WJ1BW8WVXJ5AB) article to learn how you can do it.)

Then you would need to upload these credentials to your Countly server. You can refer to [this](https://support.countly.com/hc/en-us/articles/360037753511#h_01HNF5QRPJGG0GKMMH2SZWVK85) article for learning how you can do that.

Finally, in the **Signing & Capabilities** tab of Xcode, enable **Push Notifications** and the **Remote notifications Background Mode** for your target.

For Swift projects you might need to make sure Bridging Header File is configured properly for each target as explained [here](https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RT9DP8543XYWP278JC). For this purpose you can find the `CountlyNotificationService.h/m` files in your Flutter project under:

```bash
ios/.symlinks/plugins/countly_flutter/ios/countly_flutter/Sources/countly_flutter/countly-sdk-ios/CountlyNotificationService.h/m
```

Some tips to find the files from deep hierarchy:

- You can filter the files in the navigator using a shortcut ⌥⌘J (Option-Command-J), in the filter box type "CountlyNotificationService" and it will show the related files only.
- You can find the file using the shortcut ⇧⌘O (Shift-Command-O) and then navigate to that file using the shortcut ⇧⌘J (Shift-Command-J)

You can drag and drop the file from Pod to Compile Sources.

![CountlyNotificationService.m dragged from the countly_flutter pod to Compile Sources of the extension target](https://support.countly.com/hc/article_attachments/32878707411100)

#### Web Setup

> [!NOTE]
> Web push needs a Countly server with web push support (Countly 26.10 or later, set up in the new dashboard), and your web app must be served over HTTPS (or from `localhost` while testing).

Web push works through a service worker, a script that the browser runs in the background to receive notifications and handle clicks on them.

Step 1: Generate a VAPID key pair for your application in the push settings of your Countly dashboard, as described [here](https://support.countly.com/hc/en-us/articles/360037441932#h_01M4ZQ05CEJ26NTK6TC80Q8MXH), and copy the public key.

Step 2: Copy [countly_sw.js](https://github.com/Countly/countly-sdk-flutter-bridge/blob/master/example/web/countly_sw.js) from the example app of this SDK into the `web` folder of your app. It loads the Countly service worker of the Web SDK version that this SDK uses, so update the file when you upgrade the SDK.

Step 3: Give the public key to the SDK during initialization. If consent is required, also give the `push` consent.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.push.setVapidPublicKey("YOUR_VAPID_PUBLIC_KEY");
```

Step 4: Call `Countly.askForNotificationPermission()` from a user action, for example in the handler of a button tap. Browsers show the permission prompt only in response to a user action. The SDK subscribes the visitors who already allowed notifications again on their later visits.

You can change the web push setup with these options of `config.push`:

- `setServiceWorkerPath(String path)` - where the service worker is served from, relative to the site root (default `/countly_sw.js`).
- `setServiceWorkerScope(String scope)` - the scope that the service worker is registered under (default `/countly-push/`, so that it does not replace the `flutter_service_worker.js` of your app).
- `disableAutomaticRegistration()` - subscribe only when `askForNotificationPermission` is called, also for the visitors who already allowed notifications.
- `setSubscribeTimeout(int timeout)` - how long the SDK waits for the browser to create a push subscription, in milliseconds (default 30000).

If you serve the Web SDK script yourself with `setWebSDKUrl`, change the address in `countly_sw.js` to your copy of `countly_sw.js` of the same Web SDK version. For the browsers that support web push and their limits, see [Browser Support and Limitations](https://support.countly.com/hc/en-us/articles/360037441932#h_01M4ZQ05CG92TYHH9DAFP0DRR9).

### Enabling Push

First, when setting up push for Android and iOS, you would select the push token mode. This would allow you to choose either test or production modes, push token mode should be set before init.

```java
// Set messaging mode for push notifications
Countly.pushTokenType(Countly.messagingMode["TEST"]);
```

When you are finally ready to initialize Countly push, you would call this:

```java
// This method will ask for permission, enables push notification and send push token to countly server.
Countly.askForNotificationPermission();
```

In Android 13 and newer, this call also asks the user for the notification permission. The SDK declares the `POST_NOTIFICATIONS` permission for you. On the web, call it from a user action, as described in Web Setup.

Push notifications are enabled for iOS by default. To disable them, call the `disablePushNotifications` method. In iOS, call it before init. On the web, call it after init: it removes the push subscription of the browser, and the SDK remembers this across page loads, so only another `askForNotificationPermission` call subscribes again.

```java
// Disable push notifications (iOS: before init, Web: after init)
Countly.disablePushNotifications();
```

In iOS, the SDK sends the push token only for the users who allowed notifications. To send it for all users, for example to send silent notifications, use the config option below. The users who did not allow notifications cannot see alerts, sounds or badges, but the server counts them as reachable, which changes your push statistics:

```java
config.sendPushTokenAlways();
```

In iOS, the SDK shows the Countly push notifications that arrive while the app is in the foreground. To stop this, use:

```java
config.doNotShowAlertForNotifications();
```

In Android, the SDK shows notifications with the small icon that you set in the `com.google.firebase.messaging.default_notification_icon` meta-data of your `AndroidManifest.xml`. It also shows the large icon of a push message. A message with the same collapse key as a shown notification replaces that notification. A large icon given only by a resource name is invisible to resource shrinking, so keep it with a `tools:keep` entry for release builds, for example in `android/app/src/main/res/raw/keep.xml`:

```xml
<?xml version="1.0" encoding="utf-8"?>
<resources xmlns:tools="http://schemas.android.com/tools"
    tools:keep="@drawable/notify_icon" />
```

### Removing Push and Its Dependencies

Countly Flutter SDK comes with push notification capabilities embedded. For the flavor without the push notifications features (like Firebase libraries) please check [here](https://pub.dev/packages/countly_flutter_np).

### Handling Push Callbacks

To register a Push Notification callback after initializing the SDK, use the method below. It gets each notification once, as a JSON string. In iOS, it also gets the notifications that the user clicks. On the web, it gets the notification events of the browser.

```java
Countly.onNotification((String notification) {
  print(notification);
});
```

To react when the user clicks a notification, in the same way on every platform, use `onNotificationOpened`. It gets the clicked notification as the same JSON string, and the index of the clicked action: 0 for the notification itself, 1 and up for its buttons. A click made before you set the callback, for example the click that opened the app, is delivered once you set it.

```java
Countly.onNotificationOpened((String notification, int actionIndex) {
  print('Action $actionIndex of $notification');
});
```

In Android, the callback gets the clicks that open the app. The clicks made while the app runs need a `singleTop` launcher Activity, which Flutter creates by default.

In iOS, place the code below in `AppDelegate.swift` to listen to notification receive and click events.

Import the plugin:

```swift
import countly_flutter
```

Start observing notifications in `application(_:didFinishLaunchingWithOptions:)`, before it returns:

```swift
// For push notification received and action callbacks
CountlyFlutterPlugin.startObservingNotifications()
```

Add these methods, so that the plugin also gets the notifications when your app delegate handles them:

```swift
override func userNotificationCenter(
  _ center: UNUserNotificationCenter,
  willPresent notification: UNNotification,
  withCompletionHandler completionHandler: @escaping (_ options: UNNotificationPresentationOptions) -> Void
) {
  // Called when a notification is delivered to a foreground app.
  let userInfo: NSDictionary = notification.request.content.userInfo as NSDictionary
  CountlyFlutterPlugin.onNotification(userInfo as? [AnyHashable: Any])
}

override func userNotificationCenter(
  _ center: UNUserNotificationCenter,
  didReceive response: UNNotificationResponse,
  withCompletionHandler completionHandler: @escaping () -> Void
) {
  // Called when the user clicks a notification or one of its buttons.
  CountlyFlutterPlugin.onNotificationResponse(response)
  completionHandler()
}
```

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

Data Received for iOS platform:

```json
{
  "Key": "value",
  "aps": {
    "alert": {
      "body": "Message",
      "subtitle": "subtitle",
      "title": "title"
    },
    "badge": 1,
    "mutable-content": 1,
    "sound": "custom"
  },
  "c": {
    "a": "https://count.ly/images/logos/countly-logo-mark.png",
    "e": {
      "cc": "TR",
      "dt": "mobile"
    },
    "i": "62b5b945cabedb0870e9f217",
    "l": "https://www.google.com/"
  }
}
```

## User Location

> [!NOTE]
> **Platform Info**
> The Web platform does not send GPS coordinates. It sends only the country code, city and IP address.

Countly allows you to send geolocation-based push notifications to your users. By default, the Countly Server uses the GeoIP database to deduce a user's location.

### Set User Location

If your app has a different way of detecting location, you may send this information to the Countly Server by using the `setLocation` of `CountlyConfig` during init or`setUserLocation` method after init.

When setting user location information, you would be setting these values:

- `countryCode` a string in ISO 3166-1 alpha-2 format country code
- `city` a string specifying city name
- `gpsCoordinates` a string comma-separated latitude and longitude
- `ipAddress` a string specifying an IP address in IPv4 or IPv6 formats

All values are optional, but at least one should be set.

```java
// Example for setLocation
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setLocation(countryCode: 'TR', city: 'Istanbul', gpsCoordinates: '41.0082,28.9784', ipAddress: '10.2.33.12');
```

Geolocation recording methods may also be called at any time after the Countly SDK has started. To do so, use the `setUserLocation` method as shown below.

```java
// Example for setUserLocation
Countly.setUserLocation(countryCode: 'TR', city: 'Istanbul', gpsCoordinates: '41.0082,28.9784', ipAddress: '10.2.33.12');
```

### Disable Location

To erase any cached location data from the device and stop further location tracking, use the following method. Note that if after disabling location, the `setUserLocation` is called with any non-null value, tracking will resume.

```java
//disable location tracking
Countly.disableLocation();
```

## Remote Config

Remote config allows you to modify how your app functions or looks by requesting key-value pairs from your Countly server. The returned values may be modified based on the user properties. For more details, please see the [Remote Config documentation](https://support.countly.com/hc/en-us/articles/9895605514009).

Once downloaded, Remote config values will be saved persistently and available on your device between app restarts unless they are erased.

The two ways of acquiring remote config data are enabling automatic download triggers or manual requests.

If a full download of remote config values is performed, the previous list of values is replaced with the new one. If a partial download is performed, only the retrieved keys are updated, and values that are not part of that download stay as they were. A previously valid key may return no value after a full download.

### Downloading Values

#### Automatic Remote Config Triggers

> [!NOTE]
> **Platform Info**
> The caching is not supported in the Web platform.

Automatic remote config triggers have been turned off by default; therefore, no remote config values will be requested without developer intervention.

The automatic download triggers that would trigger a full value download are:

- when the SDK has finished initializing
- after the device ID is changed without merging
- when user gets out of temp ID mode
- when `CountlyConsent.remoteConfig` consent is given after it had been removed before (if consents are enabled)

To enable the automatic triggers, you have to call `enableRemoteConfigAutomaticTriggers` on the configuration object you will provide during init.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY)
  ..enableRemoteConfigAutomaticTriggers(); // necessary to enable the feature
```

Another thing you can do is to enable value caching with the `enableRemoteConfigValueCaching` flag. If all values were not updated, you would have metadata indicating if a value belongs to the old or current user.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY)
  ..enableRemoteConfigValueCaching();
```

#### Manually Calls

There are three ways to trigger remote config value download manually:

- Manually downloading all keys
- Manually downloading specific keys
- Manually downloading, omitting (everything except) keys.

Each of these calls also has an optional parameter that you can provide a RCDownloadCallback to, which would be triggered when the download attempt has finished.

`dowloadAllKeys` is the same as the automatically triggered update - it replaces all stored values with the ones from the server (all locally stored values are deleted and replaced with new ones).

Or you might only want to update specific key values. To do so, you will need to call `downloadSpecificKeys` to downloads new values for the wanted keys. Those are provided with a String array.

Or you might want to update all the values except a few defined keys. To do so, call `downloadOmittingKeys` would update all values except the provided keys. The keys are provided with a String array.

**All Keys**

```java
Countly.instance.remoteConfig.downloadAllKeys((rResult, error, fullValueUpdate, downloadedValues) {
  if (rResult == RequestResult.success) {
    // do sth
  } else {
    // do sth
  }
});
```

**Certain Keys**

```java
Countly.instance.remoteConfig.downloadSpecificKeys(List<String> keysToInclude, (rResult, error, fullValueUpdate, downloadedValues) {
  if (rResult == RequestResult.success) {
    // do sth
  } else {
    // do sth
  }
});
```

**Omit Keys**

```java
Countly.instance.remoteConfig.downloadOmittingKeys(List<String> keysToExclude, (rResult, error, fullValueUpdate, downloadedValues) {
  if (rResult == RequestResult.success) {
    // do sth
  } else {
    // do sth
  }
});
```

When making requests with an "inclusion" or "exclusion" array, if those arrays are empty or null, they will function the same as a `dowloadAllKeys` request and will update all the values. This means it will also erase all keys not returned by the server.

### Accessing Values

To get a stored value, call `getValue` with the specified key. This returns an Future\<RCData> object that contains the value of the key and the metadata about that value's owner. If value in RCData was `null` then no value was found or the value was `null`.

```java
RCData data1 = await Countly.instance.remoteConfig.getValue("key_1");
RCData data2 = await Countly.instance.remoteConfig.getValue("key_2");
RCData data3 = await Countly.instance.remoteConfig.getValue("key_3");
RCData data4 = await Countly.instance.remoteConfig.getValue("key_4");

int intValue = data1.value as int;
double doubleValue = data2.value as double;
List<dynamic> listValue = data3.value as List<dynamic>;
Map<dynamic, dynamic> mapValue = data4.value as Map<dynamic, dynamic>;
```

If you want to get all values together you can use `getAllValues` which returns a Future\<Map\<String, RCData>>. The SDK does not know the returned value type, so, it will return the `Object`. The developer then needs to cast it to the appropriate type. A JSON array is returned as a `List`, a JSON object as a `Map`, and other values as simple values, such as `int`.

```java
Map<String, RCData> allValues = await Countly.instance.remoteConfig.getAllValues();

int intValue = allValues["key_1"]?.value as int;
double doubleValue = allValues["key_2"]?.value as double;
List<dynamic> listValue = allValues["key_3"]?.value as List<dynamic>;
Map<dynamic, dynamic> mapValue = allValues["key_4"]?.value as Map<dynamic, dynamic>;
```

RCData object has two keys: value (Object) and isCurrentUsersData (Boolean). Value holds the data sent from the server for the key that the RCData object belongs to. The isCurrentUsersData is only false when there was a device ID change, but somehow (or intentionally) a remote config value was not updated.

```java
class RCData {
  Object? value;
  bool isCurrentUsersData;
}
```

### Clearing Stored Values

> [!NOTE]
> **Platform Info**
> This feature is not supported in the Web platform.

At some point, you might like to erase all the values downloaded from the server. You will need to call one function to do so.

```java
Countly.instance.remoteConfig.clearAll();
```

### Global Download Callbacks

Also, you may provide a global callback function to be informed when the remote config download request is finished with `remoteConfigRegisterGlobalCallback` during the SDK initialization:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY)
  ..remoteConfigRegisterGlobalCallback((rResult, error, fullValueUpdate, downloadedValues) {
    if (error != null) {
      // do sth
    }
  })
```

RCDownloadCallback is called when the remote config download request is finished, and it would have the following parameters:

- `rResult`: RequestResult enum (either `error`, `success` or `networkIssue`)
- `error`: String (error message. "null" if there is no error)
- `fullValueUpdate`: boolean ("true" - all values updated, "false" - a subset of values updated)
- `downloadedValues`: Map\<String, RCData> (the whole downloaded remote config values)

```java
RCDownloadCallback {
  void callback(RequestResult rResult, String error, boolean fullValueUpdate, Map<String, RCData> downloadedValues)
}
```

`downloadedValues` would be the downloaded remote config data where the keys are remote config keys, and their value is stored in RCData class with metadata showing to which user data belongs. The data owner will always be the current user.

You can also register (or remove) callbacks to do different things after the SDK initialization. You can register these callbacks multiple times:

```java
// register a callback
Countly.instance.remoteConfig.registerDownloadCallback((rResult, error, fullValueUpdate, downloadedValues) {
  // do sth
});

// remove a callback
Countly.instance.remoteConfig.removeDownloadCallback((rResult, error, fullValueUpdate, downloadedValues) {
  // do sth
});
```

### A/B Testing

You can enroll your users into into A/B tests for certain keys or remove them from some or all existing A/B tests available.

#### Enrollment on Download

You can enroll into the A/B tests automatically whenever you download RC values from the server. To do so you have to set the following flag at the config object during initialization:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY)
..enrollABOnRCDownload();
```

#### Enrollment on Access

You can also enroll to A/B tests while getting RC values from storage. You can use `getValueAndEnroll` while getting a single value and `getAllValuesAndEnroll` while getting all values to enroll to the keys that exist. If no value was stored for those keys these functions would not enroll the user. Both of these functions works the same way with their non-enrolling variants, namely; `getValue` and `getAllValues`.

#### Enrollment on Action

To enroll a user into the A/B tests for the given keys you use the following method:

```java
Countly.instance.remoteConfig.enrollIntoABTestsForKeys(List<String> keys);
```

Here the keys array is the mandatory parameter for this method to work.

#### Exiting A/B Tests

> [!NOTE]
> **Platform Info**
> This feature is not supported in the Web platform.

If you want to remove users from A/B tests of certain keys you can use the following function:

```java
Countly.instance.remoteConfig.exitABTestsForKeys(List<String> keys);
```

Here if no keys are provided it would remove the user from all A/B tests instead.

## User Feedback

There are two ways to receive user feedback: the Star Rating Dialog and the Feedback Widgets (Survey, NPS, Rating).

The Star Rating Dialog allows users to give feedback as a rating from 1 to 5. Feedback Widgets allow for even more textual feedback from users.

### Star Rating Dialog

> [!NOTE]
> **Platform Info**
> This feature is not supported in the Web platform.

Star Rating Dialog provides a dialog for getting user's feedback about the application. It contains a title, a simple message explaining what it is for, a 1-to-5 star meter for getting users' ratings, and a dismiss button in case the user does not want to give a rating.

This star-rating has nothing to do with Google Play Store ratings and reviews. It is just for getting brief feedback from users, to be displayed on the Countly dashboard. If the user dismisses star rating dialog without giving a rating, the event will not be recorded.

```java
Countly.askForStarRating();
```

The star-rating dialog's title, message, and dismiss button text may be customized through the following functions:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setStarRatingTextTitle("Custom title"); // Only available for Android
config.setStarRatingTextMessage("Custom message");
config.setStarRatingTextDismiss("Custom message"); // Only available for Android
```

### Feedback Widget

> [!NOTE]
> Feedback Widgets is a [Countly Enterprise](https://countly.com/enterprise) plugin.

It is possible to display 3 kinds of feedback widgets: [NPS](https://support.countly.com/hc/en-us/articles/4652903481753#h_01HAY62C2QB9K7CRDJ90DSDM0D) (Countly 26.01 and earlier) [NPS](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later), [Survey,](https://support.countly.com/hc/en-us/articles/4652903481753#h_01HAY62C2Q965ZDAK31TJ6QDRY) (Countly 26.01 and earlier) [Survey,](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later) and [Rating](https://support.countly.com/hc/en-us/articles/4652903481753#h_01HAY62C2R4S05V7WJC5DEVM0N) (Countly 26.01 and earlier) [Rating](https://support.countly.com/hc/en-us/articles/30535855337756) (Countly 27.0 and later).

For more detailed information about Feedback Widgets, you can refer to [here](https://support.countly.com/hc/en-us/articles/4652903481753) (Countly 26.01 and earlier) [here](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later).

> [!WARNING]
> Before any feedback widget can be shown, you need to create them in your Countly dashboard.

After you have created widgets on your dashboard, you can reach the methods to show them from the feedback interface of your Countly instance:

```java
Countly.instance.feedback
```

You can display a random active widget for the widget type you want with one of these methods:

```java
.presentNPS([String? nameIDorTag, FeedbackCallback? feedbackCallback])
.presentRating([String? nameIDorTag, FeedbackCallback? feedbackCallback])
.presentSurvey([String? nameIDorTag, FeedbackCallback? feedbackCallback])

// Example:
Countly.instance.feedback.presentSurvey();

// Example with show a specific widget according to its name, ID or one of its tags
Countly.instance.feedback.presentRating("/home-page");

// Example about need to know when the widget you are showing is closed
Countly.instance.feedback.presentNPS("MyNetPromoterScore", FeedbackCallback(
  onClosed: () {
    print('NPS closed');
  },
  onFinished: (String error) {
    if (error.isNotEmpty) {
      print('NPS could not be shown: $error');
    }
  },
));
```

The "feedbackCallback" parameter has two callbacks: "onClosed", which is called when the feedback widget is closed, and "onFinished", which is called with an error message when the widget cannot be shown. In iOS, and for some widgets in Android, "onFinished" is also called with an empty string when the widget is shown, so treat only a non-empty string as an error.

For more in-depth information on retrieving feedback widgets, understanding object structures, or presenting them yourself, please refer to the following [resource](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HABT18WTFWFNKVPJJ6G6DEM4).

#### Manual Reporting

There might be some use-cases where you might to use the native UI or a custom UI you have created instead of our webview solution. In those cases you would have to request all the widget related information and then report the result manually.

For a sample integration, have a look at our sample app in the repo.

First you would need to retrieve the available widget list with the `getAvailableFeedbackWidgets` call. After that you would have a list of possible `CountlyPresentableFeedback` objects. You would pick the one widget you would want to display.

```java
FeedbackWidgetsResponse response = await Countly.getAvailableFeedbackWidgets();
if (response.error == null && response.presentableFeedback.isNotEmpty) {
  CountlyPresentableFeedback chosenWidget = response.presentableFeedback.first;
}
```

Having the `CountlyPresentableFeedback` object of the widget you would want to display, you could use the '`getFeedbackWidgetData`' method to retrieve the widget information with an optional 'onFinished' callback. In case you want to use with callback then you can call '`getFeedbackWidgetData`' in this way:

```java
Countly.getFeedbackWidgetData(chosenWidget, onFinished: (retrievedWidgetData, error) {
  if (error == null) {
  }
});
```

If you want to use it without a callback then you can call '`getFeedbackWidgetData`' in this way:

```java
List result = await Countly.getFeedbackWidgetData(chosenWidget);
String? error = result[1];
if (error == null) {
  Map<String, dynamic> retrievedWidgetData = result[0];
}
```

`retrievedWidgetData` would contain a Map with all of the required information to present the widget yourself.

After you have collected the required information from your users, you would package the responses into a `Map<String, Object>` and then use it, the widgetInformation and the widgetData to report the feedback result with the following call:

```java
//this contains the reported results
Map<String, Object> reportedResult = {};

//
// You would fill out the results here. That step is not displayed in this sample
//

//report the results to the SDK
Countly.reportFeedbackWidgetManually(chosenWidget, retrievedWidgetData , reportedResult);
```

If the user would have closed the widget, you would report that by passing a "null" reportedResult.

For more information regarding how to structure the reported result, you would look [here](https://support.countly.com/hc/en-us/articles/9290669873305).

### Consent

If consents are enabled, to use Feedback Widgets, you have to provide the 'feedback' consent and to use Star Rating Dialog you have to provide the 'starRating' consent for these features to work. In iOS, giving or removing the 'starRating' consent also gives or removes the 'feedback' consent.

## User Profiles

Using the following calls, you can set key/value to the visitors user profile. After you send user data, it can be viewed under the User Profiles menu.

Note that this feature is available only for Enterprise Edition.

You would call `Countly.instance.userProfile.` to see the available functionality for modifying user properties.

If a property is set as an empty string, it will be deleted from the user on the server side.

### Setting User profile values during init

If possible set user properties during initialization. This way they would be sent shortly after the SDK initialization.

Using the following call, you can set both the predefined and the custom user properties during initialization:

```java
var userProperties = {
  "customProperty": "custom Value",
  "username": "USER_NAME",
  "email": "USER_EMAIL"
};
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setUserProperties(userProperties);
```

### Setting User profile values

The following calls can be used after init.

If you want to set a single property, you can call `Countly.instance.userProfile.setProperty(key, value)`

```java
Countly.instance.userProfile.setProperty("specialProperty", "value");
```

If you want to set multiple properties at the same time, you can use: `Countly.instance.userProfile.setUserProperties(userProperties)`

```java
// example for setting user data
Map<String, Object> userProperties= {
  "name": "Nicola Tesla",
  "username": "nicola",
  "email": "info@nicola.tesla",
  "organization": "Trust Electric Ltd",
  "phone": "+90 822 140 2546",
  "picture": "https://example.com/avatar.jpg",
  "picturePath": "",
  "gender": "M", // "F"
  "byear": "1919",
  "special_value": "something special"
};
Countly.instance.userProfile.setUserProperties(userProperties);
```

`setProperty` sets a predefined property, such as "email", when you give its key, and a custom property for any other key. Before the SDK sends user properties, it sends the events that were recorded until then.

SDK caches set properties, bundles them and sends to the server when necessary with minimum amount of network requests. However if you want to manually decide when to create a request you must save it by calling `Countly.instance.userProfile.save()`. This would then create a request and send it to the server.

If you changed your mind and want to clear the currently prepared values, call `Countly.instance.userProfile.clear()`before calling "save".

### Modifying custom data

Additionally, you can do different manipulations on your custom data values, like increment current value on the server or store an array of values under the same property.

Below is the list of available methods:

```java
//increment used value by 1
Countly.instance.userProfile.increment("increment");
//increment used value by provided value
Countly.instance.userProfile.incrementBy("incrementBy", 10);
//multiply value by provided value
Countly.instance.userProfile.multiply("multiply", 20);
//save maximal value
Countly.instance.userProfile.saveMax("saveMax", 100);
//save minimal value
Countly.instance.userProfile.saveMin("saveMin", 50);
//set value if it does not exist
Countly.instance.userProfile.setOnce("setOnce", 200);

//insert value to array of unique values
Countly.instance.userProfile.pushUnique("type", "morning");
//insert value to array which can have duplicates
Countly.instance.userProfile.push("type", "morning");
//remove value from array
Countly.instance.userProfile.pull("type", "morning");
```

### Orientation Tracking

In Android and iOS, the SDK records the orientation of the device and its changes by default. To stop this, use:

```java
config.setTrackOrientationChanges(false);
```

## Application Performance Monitoring

> [!NOTE]
> **Platform Info**
> The Web platform supports only custom traces and network traces.

The SDK provides manual and automatic mechanisms for Application Performance Monitoring (APM). All of the automatic mechanisms are disabled by default and to start using them you would first need to enable them and give the required consent if it was required:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);

// this interface exposes the available APM features and their modifications.
config.apm.
```

While using APM calls, you have the ability to provide trace keys by which you can track those parameters in your dashboard.

### Custom Traces

Currently, you can use custom traces to record the duration of application processes. At the end of them, you can also provide any additionally gathered data.

The trace key uniquely identifies the thing you are tracking and the same name will be shown in the dashboard. The SDK does not support tracking multiple events with the same key.

To start a custom trace, use:

```java
Countly.startTrace(traceKey);
```

To end a custom trace, use:

```java
String traceKey = "Trace Key";
Map<String, int> customMetric = {
  "ABC": 1233,
  "C44C": 1337
};
Countly.endTrace(traceKey, customMetric);
```

In this sample, a Map of integer values is provided when ending a trace. Those will be added to that trace in the dashboard.

### Network Traces

You can use the APM to track your requests. You would record the required info for your selected approach of making network requests and then call this after your network request is done:

```java
Countly.recordNetworkTrace(networkTraceKey, responseCode, requestPayloadSize, responsePayloadSize, startTime, endTime);
```

`networkTraceKey` is a unique identifier of the API endpoint you are targeting or just the url you are targeting, all params should be stripped. You would also provide the received response code, sent payload size in bytes, received payload size in bytes, request start time timestamp in milliseconds, and request end finish timestamp in milliseconds.

### Automatic Device Traces

There are a couple of performance metrics the SDK can gather for you automatically. These are:

- App Start Time
- App Background and Foreground time

Tracking of these metrics are disabled by default and must be explicitly enabled by the developer during init.

For tracking app start time automatically you will need to enable it in SDK init config:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);

// enable it here separately with 'apm' interface.
config.apm.enableAppStartTimeTracking();
```

This calculates and records the app launch time for performance monitoring.

If you want to determine when the end time for this calculation should be you, will have to enable the usage of manual triggers together with `enableAppStartTimeTracking` during init:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);

// enable it here separately with 'apm' interface.
config.apm.enableAppStartTimeTracking().enableManualAppLoadedTrigger();
```

Now you can call `Countly.appLoadingFinished()` any time after SDK initialization to record that moment as the end of app launch time. The starting time of the app load will be automatically calculated and recorded. Note that the app launch time can be recorded only once per app launch. So, the second and following calls to this method will be ignored.

If you also want to manipulate the app launch starting time instead of using the SDK calculated value then you will need to call a third method on the config object with the timestamp (in milliseconds) of that time you want:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);

// generate the timestamp you want (or you can directly pass a ts)
int ts = DateTime.now().millisecondsSinceEpoch - 500; // 500 ms ago as an example

// this would also work with manual trigger
config.apm.enableAppStartTimeTracking().setAppStartTimestampOverride(ts);
```

Lastly if you want to enable the SDK to record the time an app is in foreground or background automatically you would need to enable this option during init:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);

// enable it here separately with 'apm' interface.
config.apm.enableForegroundBackgroundTracking();
```

## User Consent

For compatibility with data protection regulations, such as GDPR, the Countly Flutter SDK allows developers to enable/disable any feature at any time depending on user consent. More information about GDPR [can be found here.](https://countly.com/blog/importance-of-gdpr)

You can use CountlyConsent interface (e.g `CountlyConsent.sessions`) to reach all possible consent options.
Currently, available features with consent control are as follows:

- sessions - tracking when, how often and how long users use your app.
- events - allow sending events to the server.
- views - allow tracking which views user visits.
- location - allow sending location information.
- crashes - allow tracking crashes, exceptions and errors.
- attribution - allow tracking from which campaign did user come.
- users - allow collecting/providing user information, including custom properties.
- push - allow push notifications
- starRating - allow sending their rating and feedback
- apm - allow application performance monitoring
- remoteConfig - allows downloading remote config values from your server
- content - allow to enter content zone to receive contents from the server.
- feedback - allow showing feedback widgets (NPS, survey and rating widgets).
- metrics - allow sending device metrics, such as the device model and the operating system version.

### Setup During Init

By default the requirement for consent is disabled. To enable it, you have to call `setRequiresConsent` with true, before initializing Countly.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setRequiresConsent(true);
```

By default, no consent is given. That means that if no consent is enabled, Countly will not work and no network requests, related to features, will be sent. When the consent status of a feature is changed, that change will be sent to the Countly server.

To give consent during initialization, you have to call `setConsentEnabled`on the config object with an array of consent values. Or, you can use `giveAllConsents`for all consent values.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setConsentEnabled([CountlyConsent.location, CountlyConsent.sessions, CountlyConsent.attribution, CountlyConsent.push, CountlyConsent.events, CountlyConsent.views, CountlyConsent.crashes, CountlyConsent.users, CountlyConsent.starRating, CountlyConsent.apm, CountlyConsent.feedback, CountlyConsent.remoteConfig, CountlyConsent.content, CountlyConsent.metrics]);

// or give all consents
config.giveAllConsents();
```

The Countly SDK does not persistently store the status of given consents except push notifications. You are expected to handle receiving consent from end-users using proper UIs depending on your app's context. You are also expected to store them either locally or remotely. Following this step, you will need to call the `giveConsent` method on each app launch depending on the permissions you managed to get from the end-users.

Ideally you would give consent during initialization.

### Changing Consent

The end-user can change their mind about consents at a later time.

To reflect these changes in the Countly SDK, you can use the `removeConsent` or `giveConsent` methods.

```java
//give consent values after init
Countly.giveConsent([CountlyConsent.events, CountlyConsent.views, CountlyConsent.starRating, CountlyConsent.crashes]);

//remove consent values after init
Countly.removeConsent([CountlyConsent.events, CountlyConsent.views, CountlyConsent.starRating, CountlyConsent.crashes]);
```

You can also either give or remove consent to all possible SDK features:

```java
//give consent to all features
Countly.giveAllConsent();

//remove consent from all features
Countly.removeAllConsent();
```

## Security and Privacy

### Parameter Tampering Protection

You can set optional `salt` to be used for calculating checksum of request data, which will be sent with each request using `&checksum` field. You need to set exactly the same `salt` on the Countly server. If `salt` on Countly server is set, all requests would be checked for the validity of `&checksum` field before being processed.

```java
// sending data with salt
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setParameterTamperingProtectionSalt("salt");
```

Make sure not to use salt on the Countly server and not on the SDK side, otherwise, Countly won't accept any incoming requests.

### Allowed Link Schemes

In Android, the links in content, feedback widgets and push notifications cannot open the `data`, `zip`, `intent`, `file`, `content`, `javascript` and `jar` schemes. To allow only some schemes, list them without `://`. Content and feedback widgets, and push notifications, have their own lists:

```java
// links in content and feedback widgets
config.content.setAllowedIntentSchemes(["https", "myapp"]);
// links in push notifications
config.push.setAllowedIntentSchemes(["https", "myapp"]);
```

The SDK ignores the schemes that are always blocked and the entries that are not URI schemes. A list without a usable scheme is ignored.

### Using Proguard

The Android side of the SDK does not require specific proguard exclusions and can be fully obfuscated.

## Other Features and Notes

### SDK Config Parameters Explained

Here is the list of functionalities "CountlyConfig" provides:

- [**Device Id**](#device-id-management) **-** A device ID is a unique identifier for your users. You may specify the device ID yourself or allow the SDK to generate it.
- [**Enable Logging**](#sdk-logging) **-** To enable countly internal debugging logs.
- [**Enable Crash Reporting**](#automatic-crash-handling) **-** To enable uncaught crash reporting.
- [**Salt**](#parameter-tampering-protection) **-** Set the optional salt to be used for calculating the checksum of requested data which will be sent with each request.
- [**Event queue threshold**](#setting-an-event-queue-threshold) **-** Set the threshold for event grouping. Event count that is bellow the threshold will be sent on update ticks.
- **setUpdateSessionTimerDelay(int delay)** - Sets the interval, in seconds, for the automatic session update calls. Values below 1 are ignored.
- [**Custom Crash Segment**](#automatic-crash-report-segmentation) **-**Set custom crash segmentation which will be added to all recorded crashes.
- [**User consent**](#user-consent) - Set if consent should be required and give consents.
- [**Forcing HTTP POST**](#forcing-http-post) **-** When set to **true**, all requests made to the Countly server will be done using HTTP POST. Otherwise, the SDK sends all requests using the HTTP GET method. In some cases, if the data to be sent exceeds the 1800-character limit, the SDK uses the POST method. The default value is **false**.
- [**Star Rating Text**](#star-rating-dialog) **-** Set shown title, message and dismiss buttim text for the star rating dialogs. **(no Web platform support)**
- [**Application Performance Monitoring**](#application-performance-monitoring) **-** Enable APM features, which includes the recording of app start time. **(no Web platform support)**
- [**Set User Location**](#set-user-location) **-** Set user location manually instead of using Countly server to use GeoIP database to deduce a user's location.
- [**Max Queue Size Limit**](#setting-maximum-request-queue-size) **-** Set maximum size for the request queue.
- [**Manual Sessions**](#manual-sessions) **-** To enable manual session handling **(only hybrid mode on the Web platform)**
- [**Automatic Remote Config**](#automatic-remote-config-triggers) **-** If enabled, will automatically download newest remote config values.
- [**Direct Attribution**](#direct-attribution) **-** Report direct user attribution
- [**Indirect Attribution**](#indirect-attribution) **-** Report indirect user attribution **(no Web platform support)**
- **disableStoringDefaultPushConsent()** - Disable storing the default push consent on initialization on Android.
- **disableViewRestartForManualRecording()** - To disable auto close/restart behavior of manual views on app background/foreground actions.
- **enableManualSessionControlHybridMode()** - Let the SDK update the running session while manual session handling is enabled. See Hybrid Mode. **(Android and iOS)**
- **setLogListener(LogListener logListener)** - Receive every log message of the SDK and its level. See Log Listener.
- **disableSDKLoggingInProduction()** - Keep the console logs of the SDK off in release builds. **(Android)**
- **enableRecordAllThreadsWithCrash()** - Add the stack traces of all Java threads to the recorded crashes. **(Android)**
- **enableClearStoredDeviceId()** - Clear the stored device ID when the SDK starts. For development only. See Clearing the Stored Device ID. **(Android and iOS)**
- **setTrackOrientationChanges(bool shouldTrack)** - Set if the SDK records the device orientation and its changes. It does by default. **(Android and iOS)**
- **setMetricOverride(Map\<String, String> metrics)** - Override the metrics sent when a session begins, or add custom ones. See Custom Metrics. **(Android and iOS)**
- **enableRequestCompression()** - Send gzip-compressed requests to servers that accept them. See Request Compression. **(Android and iOS)**
- **disableHealthCheck()** - Stop the health check request that the SDK sends once per initialization. See Health Check. **(Android and iOS)**
- **disableWebView()** - Turn off content, feedback widgets and rating widgets, which the SDK shows in a web view. **(Android)**
- **setAppCrawlerNames(List\<String> names)** - Add device names to the app crawlers whose data the SDK ignores. See Ignoring App Crawlers. **(Android)**
- **sendPushTokenAlways()** - Send the push token also for the users who did not allow notifications. **(iOS)**
- **doNotShowAlertForNotifications()** - Do not show the Countly push notifications that arrive while the app is in the foreground. **(iOS)**
- **setWebSDKUrl(String url)** - Load the Web SDK script from your own address. See Web Builds. **(Web)**
- **content.disableAutoContentTriggers()** - Turn off content triggers. See Content Triggers. **(Android and iOS)**
- **content.setAllowedIntentSchemes(List\<String> schemes)** and **push.setAllowedIntentSchemes(List\<String> schemes)** - Limit the link schemes that content, feedback widgets and push notifications open. See Allowed Link Schemes. **(Android)**
- **sdkInternalLimits.setMaxValueSizePicture(int size)** - Limit the length of the profile picture URL. See Picture Value Size. **(Android and iOS)**

### Example Integrations

Below you can see steps to download the Countly Flutter [example](https://github.com/Countly/countly-sdk-flutter-bridge/tree/master/example) application. It assumes Flutter is installed in your system:

```bash
# clone the Countly SDK repository
git clone https://github.com/Countly/countly-sdk-flutter-bridge.git

# dive into the cloned repo

cd countly-sdk-flutter-bridge/example

# install packages and run

flutter pub get
flutter run
```

This example application has most of the methods mentioned in this documentation, and it is an excellent way to understand how different methods work, like events, custom user profiles, and views.

### Setting Maximum Request Queue Size

When you initialize Countly, you can specify a value for the setMaxRequestQueueSize flag. This flag limits the number of requests that can be stored in the request queue when the Countly server is unavailable or experiencing connection problems.

If the server is down, requests sent to it will be queued on the device. If the number of queued requests becomes excessive, it can cause problems with delivering the requests to the server, and can also take up valuable storage space on the device. To prevent this from happening, the setMaxRequestQueueSize flag limits the number of requests that can be stored in the queue.

If the number of requests in the queue reaches the setMaxRequestQueueSize limit, the oldest requests in the queue will be dropped, and the newest requests will take their place. This ensures that the queue doesn't become too large, and that the most recent requests are prioritized for delivery.

If you do not specify a value for the setMaxRequestQueueSize flag, the default setting of 1,000 will be used.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setMaxRequestQueueSize(5000);
```

### SDK Internal Limits

Countly SDKs have internal limits to prevent users from unintentionally sending large amounts of data to the server. If these limits are exceeded, the data will be truncated to keep it within the limit. You can check the exact parameters these limits effect from [here](https://support.countly.com/hc/en-us/articles/9290669873305#sdk_internal_limits).

#### Key Length

Limits the maximum size of all user set keys (default: 128 chars):

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxKeyLength(int MAX_KEY_LENGTH);
await Countly.initWithConfig(config);
```

#### Value Size

Limits the size of all user set string segmentation (or their equivalent) values (default: 256 chars):

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxValueSize(int MAX_VALUE_SIZE);
await Countly.initWithConfig(config);
```

#### Picture Value Size

Limits the size of the user profile picture URL or path, which the value size limit does not cover (default: 4096 chars), in Android and iOS:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxValueSizePicture(int MAX_PICTURE_VALUE_SIZE);
await Countly.initWithConfig(config);
```

#### Segmentation Values

Limits the amount of user set segmentation key-value pairs (default: 100 entries):

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxSegmentationValues(int MAX_SEGMENTATION_COUNT);
await Countly.initWithConfig(config);
```

#### Breadcrumb Count

Limits the amount of user set breadcrumbs that can be recorded (default: 100 entries, exceeding this deletes the oldest one):

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxBreadcrumbCount(int MAX_BREADCRUMB_COUNT);
await Countly.initWithConfig(config);
```

#### Stack Trace Lines Per Thread

Limits the stack trace lines that would be recorded per thread (default: 30 lines):

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxStackTraceLinesPerThread(int MAX_STACK_THREAD);
await Countly.initWithConfig(config);
```

#### Stack Trace Line Length

Limits the characters that are allowed per stack trace line (default: 200 chars):

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.sdkInternalLimits.setMaxStackTraceLineLength(int MAX_STACK_LENGTH);
await Countly.initWithConfig(config);
```

### Attribution

> [!NOTE]
> **Platform Info**
> Indirect attribution is not supported in the Web platform.

Countly Attribution Analytics allows you to measure your marketing campaign performance by attributing installs from specific campaigns. This feature is available for the Enterprise Edition.

There are 2 forms of attribution: direct Attribution and indirect Attribution.

#### Direct Attribution

You can pass "Campaign type" and "Campaign data". The "type" determines for what purpose the attribution data is provided. Depending on the type, the expected data will differ, but usually that will be a string representation of a JSON object.

You can use `recordDirectAttribution` to set attribution values during initialization.

```java
String campaignData = 'JSON_STRING';
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.recordDirectAttribution('CAMPAIN_TYPE', campaignData);
```

You can also use `recordDirectAttribution` function to manually report attribution later:

```java
String campaignData = 'JSON_STRING';
Countly.recordDirectAttribution('CAMPAIN_TYPE', campaignData);
```

Currently this feature is limited and accepts data only in a specific format and for a single type. That type is "countly". It will be used to record install attribution. The data also needs to be a JSON object in a specific format. Either with the campaign id or with the campaign id and campaign user id.

```java
String campaignData = '{"cid":"[PROVIDED_CAMPAIGN_ID]", "cuid":"[PROVIDED_CAMPAIGN_USER_ID]"}';
Countly.recordDirectAttribution('countly', campaignData);
```

#### Indirect Attribution

This feature would be used to report things like advertising ID's. For each platform those would be different values. For the most popular keys we have a class with predefined values to use, it is called "AttributionKey".

You can use `recordDirectAttribution` to set attribution values during initialization.

```java
Map<String, String> attributionValues = {};
if(Platform.isIOS){
  attributionValues[AttributionKey.IDFA] = 'IDFA';
}
else {
  attributionValues[AttributionKey.AdvertisingID] = 'AdvertisingID';
}

CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.recordIndirectAttribution(attributionValues);
```

You can also use `recordIndirectAttribution` function to manually report attribution later

```java
Map<String, String> attributionValues = {};
if(Platform.isIOS){
  attributionValues[AttributionKey.IDFA] = 'IDFA';
}
else {
  attributionValues[AttributionKey.AdvertisingID] = 'AdvertisingID';
}

Countly.recordIndirectAttribution(attributionValues);
```

In case you would be accessing IDFA for ios, for iOS 14+ due to the changes made by Apple, regarding Application Tracking, you need to ask the user for permission to track the Application.

### Forcing HTTP POST

If the data sent to the server is short enough, the SDK will use HTTP GET requests. In case you want an override so that HTTP POST is used in all cases, call `setHttpPostForced(true)` on the config object before init.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setHttpPostForced(true); // default is false
```

### Request Compression

From version 26.8.0, the SDK can send request bodies gzip-compressed in Android and iOS, so that devices upload less data. Compression is off by default. To turn it on:

```java
config.enableRequestCompression();
```

The SDK compresses requests only after the SDK behavior settings answer of your server says that the server accepts compressed requests. Countly 27.0.1 and later do. Older servers keep getting plain requests, so you can turn compression on before you upgrade your server. Because the permission comes with the SDK behavior settings, compression needs the settings updates to be on.

The SDK compresses only the bodies of HTTP POST requests from 1 KB to 1 MB, and only when the compressed body is smaller. Requests that upload a profile picture are never compressed. If the server, or a proxy in front of it, does not accept a compressed request, the SDK sends plain requests until the next SDK behavior settings answer allows compression again.

### Setting Custom Network Request Headers

If you need to include custom network request headers in the requests sent by the SDK, you can easily add them using the following method.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setCustomNetworkRequestHeaders({'customHeaderKey': 'customHeaderValue'});
```

To add headers after init, use:

```java
Countly.instance.addCustomNetworkRequestHeaders({'customHeaderKey': 'customHeaderValue'});
```

This allows you to specify any headers your application requires for enhanced functionality or security.

### Interacting with the internal request queue

When recording events or activities, the requests don't always get sent immediately. Events get grouped together. All the requests contain the same app key which is provided in the `init` function.

There are two ways to interact with the app key in the request queue at the moment.

1. You can replace all requests with a different app key with the current app key:

```java
//Replaces all requests with a different app key with the current app key.
Countly.replaceAllAppKeysInQueueWithCurrentAppKey();
```

In the request queue, if there are any requests whose app key is different than the current app key, these requests app key will be replaced with the current app key. 2. You can remove all requests with a different app key in the request queue:

```java
//Removes all requests with a different app key in request queue.
Countly.removeDifferentAppKeysFromQueue();
```

In the request queue, if there are any requests whose app key is different than the current app key, these requests will be removed from the request queue.

To make the SDK try to send the stored requests now, use:

```java
Countly.instance.attemptToSendStoredRequests();
```

To delete the stored requests, and the recorded events that are not in a request yet, without sending them, use the call below in Android and iOS. The started timed events are kept.

```java
Countly.instance.flushQueues();
```

### Changing the Server URL and App Key

After initialization, in Android and iOS, you can make the SDK send its requests to another server, or report to another app:

```java
Countly.instance.changeServerUrl("https://your.new.server.ly");
Countly.instance.changeAppKey("NEW_APP_KEY");
```

After a server URL change, the requests already in the queue also go to the new server, and the app key stays the same, so the new server must know the app key. An empty URL is ignored, and in Android also a URL that is not an absolute http or https URL.

Before an app key change, the SDK queues the recorded events with the old app key. The running session ends for the old app and begins again for the new one (in iOS, only with automatic session tracking). The requests already in the queue keep the app key they were created with: `replaceAllAppKeysInQueueWithCurrentAppKey` moves them to the new app, and `removeDifferentAppKeysFromQueue` drops them, as shown above. An empty app key is ignored.

Both changes are kept in memory only: the next initialization uses the server URL and app key in the config.

### Backoff Mechanism

The SDK includes a backoff mechanism that temporarily pauses sending requests when the server is slow or unresponsive. This helps reduce server load and avoid unnecessary retries. It’s enabled by default but can be disabled if needed.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.disableBackoffMechanism();
```

For a detailed explanation of how the backoff mechanism works and when it triggers, see the [full documentation here](https://support.countly.com/hc/en-us/articles/9290669873305#h_05JJ9EJ330VBFVZRZEWZYSZT30).

### Drop Old Requests

> [!NOTE]
> **Platform Info**
> This feature is not supported in the Web platform.

If you are concerned about your app being used sparsely over a long time frame, old requests inside the request queue might not be important. If, for any reason, you don't want to get data older than a certain timeframe, you can configure the SDK to drop old requests:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setRequestDropAgeHours(10); // a positive integer indicating hours
```

By using the `setRequestDropAgeHours` method while configuring the SDK initialization options, you can set a timeframe (in hours) after which the requests would be removed from the request queue. For example, by setting this option to 10, the SDK would ensure that no request older than 10 hours would be sent to the server.

### Setting an event queue threshold

In Android and iOS, events get grouped together and are sent either every minute or after the unsent event count reaches a threshold. By default it is 100. If you would like to change this, call:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setEventQueueSizeToSend(6);
```

On the web, the SDK sends the recorded events with its heartbeat, every half second, and this value sets how many events one request can carry (default 100).

### Checking if the SDK has been initialized

In case you would like to check if init has been called, you may use the following function:

```java
Countly.isInitialized();
```

### Server Configuration

Server Configuration is enabled by default. Changes that you make on **Utilities > SDK Manager > SDK Behavior Settings****Manage > General > SDKs > Behavior settings** on your server affect the SDK directly.

In all cases, the configuration may not be applied during the app’s first run. If this is a security sensitive case for the situations, you can provide the server config to the SDK during initialization.

```java
config.setSDKBehaviorSettings("json server config")
```

If you want to disable automatic config updates from the server, you can prevent the SDK from making server configuration fetch requests. This is useful if you're trying to reduce network traffic or control request counts.

```java
config.disableSDKBehaviorSettingsUpdates();
```

Content triggers and request compression also depend on the SDK behavior settings answer, so they do not work while the updates are disabled. In Android and iOS, when a setting is removed in SDK Manager, the SDK goes back to the value that you set with its `CountlyConfig` call, or to its default.

#### Log Gathering

The Countly Server can ask the SDK to send its own log lines, for example while you investigate an issue on a device. When it asks, the SDK uploads its log lines, even when logging is disabled in the config. This works in Android, iOS and Web.

> [!NOTE]
> Gathered lines can contain whole requests and server replies, including the device ID and recorded data. Until the SDK knows whether the server asks for them, it holds its log lines in memory. Consider this in your privacy disclosures. The iOS privacy manifest of the SDK declares the diagnostic data that log gathering collects.

#### Connection Test

The Countly Server can also ask the SDK to run a connection test. The SDK then checks that it can reach every endpoint it uses and reports the results to the server.

Both features are started only by the SDK behavior settings, so neither runs when you disable the server configuration updates.

### Health Check

Once per initialization, the SDK sends a health check request to the Countly Server. It reports the error and warning counts of the SDK, its log codes, the status code and error of the last failed request, the backoff counts, and which SDK features the app uses. To disable the health check in Android and iOS:

```java
config.disableHealthCheck();
```

### Ignoring App Crawlers

In Android, the SDK sends no data from app crawlers, which are not real users. It detects them by their device names, and the built-in list has the "Calypso AppCrawler" name. To add more device names to the list:

```java
config.setAppCrawlerNames(["App Crawler"]);
```

### Custom Metrics

When a session begins, the SDK sends device metrics. In Android and iOS, you can override the sent metrics, for example the application version for a specific variant, or add your own custom metrics. If you add custom metrics, you need your own server-side plugin that reads them. Without such a plugin, the server ignores them.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setMetricOverride({"SomeKey": "123", "_app_version": "custom_version-123"});
```

An overridden `_app_version` applies to every request in Android, and only to the session metrics in iOS. For the metric keys that Countly uses, see [here](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HABT18WWYQ2QYPZY3GHZBA9B).

### Experimental Config

> [!NOTE]
> **Platform Info**
> This feature is not supported in the Web platform.

The ConfigExperimental interface provides experimental configuration options for enabling advanced features like view name recording and visibility tracking. These features are currently in a testing phase and might change in future versions.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.experimental.enablePreviousNameRecording().enableVisibilityTracking();
```

This class allows enabling two experimental features:

- Previous Name Recording
- Visibility Tracking

When you enable previous name recording, it will add previous view name to the view segmentations (cly_pvn) and previous event name to the event segmentations (cly_pen).

```java
config.experimental.enablePreviousNameRecording()
```

When you enable visibility tracking, it will add a parameter (cly_v) to each recorded event's segmentation about the visibility of the app at the time of its recording.

```java
config.experimental.enableVisibilityTracking()
```

### A/B Experiment Testing

#### Variant Level Control

> [!NOTE]
> **Platform Info**
> This feature is not supported in the Web platform.

##### Downloading

You can fetch a map of all A/B testing parameters (keys) and variants associated with it:

```java
Countly.instance.remoteConfig.testingDownloadVariantInformation((rResult, error){
  // do sth
})
```

You can provide a callback (which is optional) to be called when the fetching process ends. Depending on the situation, this would return a RequestResult enum (`success`, `networkIssue`, or `error`) as the first parameter and a String error as the second parameter if there was an error ("null" otherwise).

##### Accessing

When test variants are fetched, they are saved to the memory. If the memory is erased, you must fetch the variants again. So a common flow is to use the fetched values right after fetching them. To access all fetched values, you can use:

```java
await Countly.instance.remoteConfig.testingGetAllVariants()
```

This would return a Future\<Map\<String, List\<String>>> where a test's parameter is associated with all variants under that parameter. The parameter would be the key, and its value would be a String List of variants. For example:

```java
{
  "key_1" : ["variant_1", "variant_2"],
  "key_2" : ["variant_3"]
}
```

Or instead you can get the variants of a specific key:

```java
await Countly.instance.remoteConfig.testingGetVariantsForKey(String valueKey)
```

This would only return a Future\<List\<String>> of variants for that specific key. If no variants were present for a key, it would return an empty list. A typical result would look like this:

```java
["variant_1", "variant_2"]
```

##### Enrolling / Exiting

After fetching A/B testing parameters and variants from your server, you next would like to enroll the user to a specific variant. To do this, you can use the following method:

```java
Countly.instance.remoteConfig.testingEnrollIntoVariant(String keyName, String variantName, void Function(RequestResult, String?)? callback)
```

Here the 'valueKey' would be the parameter of your A/B test, and 'variantName' is the variant you have fetched and selected to enroll for. The callback function is optional and works the same way as explained above in the Fetching Test Variants section.

#### Experiment Level Control

> [!NOTE]
> **Platform Info**
> This feature is not supported in the Web platform.

##### Downloading

You can fetch information about the A/B tests in your server including test name, description and the current variant:

```java
Countly.instance.remoteConfig.testingDownloadExperimentInformation((rResult, error){
  // do sth
})
```

You can provide a callback (which is optional) to be called when the fetching process ends. Depending on the situation, this would return a RequestResult enum (`success`, `networkIssue`, or `error`) as the first parameter and a String error as the second parameter if there was an error ("null" otherwise).

##### Accessing

After fetching the experiment information the SDK saves it in the RAM, so if the memory is erased, you must fetch the information again. You can access this information through this call:

```java
await Countly.instance.remoteConfig.testingGetAllExperimentInfo()
```

This would return a Future\<Map\<String, ExperimentInformation>> where the keys are experiment IDs as String and the values are the ExperimentInformation Class which contains information about the experiment with that ID. This Class' structure is like this:

```java
class ExperimentInformation {
  // same ID as used in the map
  String experimentID;
  // the name of the experiment
  String experimentName;
  // the description of the experiment
  String experimentDescription;
  // the name of the currently assigned variant for this user (e.g., 'Control Group', 'Variant A')
  String currentVariant;
  // variant information for this experiment
  Map<String, Map<String, Object?>> variants;
}
```

So an example data structure you might get at the end would look something similar to this:

```java
{
  some_exp_ID: {
    experimentID: some_ID,
    experimentName: some_name,
    experimentDescription: some description,
    currentVariant: variant_name,
    variants: {
      Control Group: {
        key_1: val,
        key_2: val,
      },
      Variant A: {
        key_1: val,
        key_2: val,
      }
    }
  }
}
```

##### Enrolling / Exiting

To enroll a user into the A/B experiment using experiment ID, you use the following method:

```java
Countly.instance.remoteConfig.testingEnrollIntoABExperiment(String expID);
```

If you want to remove users from A/B experiment using experiment ID, you can use the following function:

```java
Countly.instance.remoteConfig.testingExitABExperiment(String expID);
```

### Extended Device ID Management

> [!WARNING]
> **Performance risk.** Changing device id with server merging results in huge load on server as it is rewriting all the user history. This should be done only once per user.

You may configure/change the device ID anytime using:

```java
Countly.changeDeviceId(DEVICE_ID, ON_SERVER);
```

You may either allow the device to be counted as a new device or merge existing data on the server. If the`onServer` bool is set to `true`, the old device ID on the server will be replaced with the new one, and data associated with the old device ID will be merged automatically. Otherwise, if `onServer` bool is set to `false`, the device will be counted as a new device on the server.

#### Temporary Device ID

You may use a temporary device ID mode for keeping all requests on hold until the real device ID is set later.

You can enable temporary device ID when initializing the SDK:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setDeviceId(Countly.deviceIDType["TemporaryDeviceID"]);

// Initialize with that configuration
Countly.initWithConfig(config);
```

To enable a temporary device ID after init, you would call:

```java
Countly.changeDeviceId(Countly.deviceIDType["TemporaryDeviceID"], ON_SERVER);
```

**Note:** When passing `TemporaryDeviceID` for `deviceID` parameter, argument for `onServer`parameter does not matter.

As long as the device ID value is `TemporaryDeviceID`, the SDK will be in temporary device ID mode and all requests will be on hold, but they will be persistently stored.

When in temporary device ID mode, method calls for presenting feedback widgets and updating remote config will be ignored.

Later, when the real device ID is set using `Countly.changeDeviceId(DEVICE_ID, ON_SERVER);` method, all requests which have been kept on hold until that point will start with the real device ID

### Flavors

#### Flutter No Push

Flutter SDK also comes with a flavor without push notification dependencies and uses same methods as the main SDK. The no-push variant of the SDK can be reached from pub dev [here](https://pub.dev/packages/countly_flutter_np).

#### Flutter Lite

Flutter SDK uses Android and iOS SDKs underneath, however it has a lite version which uses Dart SDK instead and comes with minimal overhead and stability. You can reach Flutter Lite and its documentation from [here](https://pub.dev/packages/countly_flutter_lite).

##### Migrating from the Flutter SDK to Flutter Lite

If you are migrating from the Flutter bridge SDK (`countly_flutter`), here are the key differences:

- **Package name**: Changed from `countly_flutter` to `countly_sdk_flutter_lite`.
- **Import**: Changed from `import 'package:countly_flutter/countly_flutter.dart'` to `import 'package:countly_sdk_flutter_lite/countly_sdk_flutter_lite.dart'`.
- **Initialization**: Uses `Countly.init(config)` instead of `Countly.initWithConfig(config)`.
- **Instance access**: Uses `Countly.defaultInstance` instead of `Countly.instance`.
- **Config**: Uses named parameters instead of chained method calls.
- **Consent**: All-or-nothing consent instead of feature-specific consent.
- **Events**: Uses named parameters (`key:`, `count:`, etc.) instead of positional parameters.
- **Views**: Only `startAutoStoppedView` is available. Manual view management (startView, stopViewWithName, etc.) is not available.
- **Device ID**: Uses `id.changeWithMerge()` and `id.changeWithoutMerge()` instead of `deviceId.setID()`.
- **User profiles**: Uses `users.setProperties()` instead of `userProfile.setUserProperties()`.
- **HTTP**: Always uses POST requests (no GET option).
- **Multi-instance**: Supports running multiple SDK instances simultaneously.

The SDK will attempt to migrate data from the Flutter SDK automatically. If you want to skip this migration, set `disableOldDataMigration: true` in the config.

## FAQ

### What Information is Collected by the SDK?

The data that SDKs gather to carry out their tasks and implement the necessary functionalities is mentioned in [here](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HJ5MD0WB97PA9Z04NG2G0AKC)

### What Platforms are supported?

Currently our Flutter SDK supports Android, iOS, and Web platforms.
