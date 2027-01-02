---
title: "Android"
id: 360037754031
url: https://support.countly.com/hc/en-us/articles/360037754031-Android
section: "SDK Specs"
edited_at: 2026-12-28T10:31:45Z
---

# Android

This documentation is for the Countly Android SDK version 26.8.X. The SDK source code repository can be found [here](https://github.com/Countly/countly-sdk-android).

The Countly Android SDK requires a minimum Android version of 5.0 (API Level 21).

To examine the example integrations please have a look [here](#example-integrations).

## Adding the SDK to the Project

The SDK is published to the Countly Maven repository at `https://maven.countly.com`. Add the repository once, next to `google()` and `mavenCentral()`, in the `dependencyResolutionManagement` block of your `settings.gradle` file (or in the `allprojects` block of the root `build.gradle` file in older projects):

**settings.gradle**

```java
dependencyResolutionManagement {
  repositories {
    google()
    mavenCentral()
    maven {
      url = 'https://maven.countly.com'
      content { includeGroupByRegex 'ly\\.count\\..*' }
    }
  }
}
```

**settings.gradle.kts**

```java
dependencyResolutionManagement {
  repositories {
    google()
    mavenCentral()
    maven {
      url = uri("https://maven.countly.com")
      content { includeGroupByRegex("ly\\.count\\..*") }
    }
  }
}
```

> [!NOTE]
> Versions up to 26.1.6 remain available on Maven Central, and newer versions are published only to the Countly Maven repository. The files are signed with the same key as before (`FC8DB0DE234A273BA45E562FB8C83A079A5BBD0C`). With the `content` filter, Gradle looks up only Countly packages in this repository.

Now, add the Countly SDK dependency (**use the latest SDK version currently available, not specifically the one shown in the sample below**).

```java
dependencies {
  implementation 'ly.count.android:sdk:26.8.1'
}
```

> [!NOTE]
> The SDK supports API levels up to 37. Your project needs a `compileSdk` of 24 or higher, and the minimum supported Android version is 5.0 (API Level 21).

## SDK Integration

Before you can use any functionality, you have to initialize the SDK. That can be done either in your `Application` subclass (preferred), or from your main activity `onCreate` method.

### Minimal Setup

The shortest way to initialize the SDK is with this call:

```java
Countly.sharedInstance().init(new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
```

Using the Application class is the recommended approach for integrating the Countly Android SDK. When provided, the SDK automatically registers for lifecycle callbacks, eliminating the need for manual `onStart` and `onStop` calls. This simplifies setup and management.

It is there that you provide the Android context, your appKey, and your Countly server URL. Please check [here](https://support.countly.com/hc/en-us/articles/900000908046#h_01HABSX9KX44C9SF48WRPQNCP3) for more information on how to acquire your application key (APP_KEY) and server URL.

To configure the SDK during init, a config object called "CountlyConfig" is used. Configuration is done by creating such an object and then calling it's provided function calls to enable the functionality that you need. Afterwards, the particular config object is provided to the "init" method.

> [!NOTE]
> If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from [here](https://support.countly.com/hc/en-us/articles/21273428876700).

### Adding callbacks

After the `Countly.sharedInstance().init(...)`call, you'll need to add the following calls to all your activities. If Application class is provided during init you can omit this step:

- Call `Countly.sharedInstance().onStart(this)` in onStart, where `this` is a link to the current Activity.
- Call `Countly.sharedInstance().onStop()` in onStop.
- Call `Countly.sharedInstance().onConfigurationChanged(newConfig)` in onConfigurationChanged if you want to track the orientation changes.

If the "onStart" and "onStop" calls are not added, some functionalities will not work, e.g. automatic sessions will not be tracked. The Countly "onStart" has to be called in the activities "onStart" function, it cannot be called in "onCreate" or in any other place, otherwise, the application will receive exceptions.

![The activity lifecycle from onCreate to onDestroy, with Countly onStart(this) called in onStart and Countly onStop() called in onStop](https://support.countly.com/hc/article_attachments/32878669199772)

### Required App Permissions

Additionally, ensure the *INTERNET* and *ACCESS_NETWORK_STATE* permissions are set if there aren’t any, in your manifest file. Those calls should look something like this:

```java
<uses-permission android:name="android.permission.INTERNET"/>
<uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
```

## Managing Multiple Instances

An app can report to more than one Countly app at the same time, for example to your own app and to a partner's. Next to the default instance from `Countly.sharedInstance()`, you can create named instances. Each named instance has its own config, storage, request and event queues, device ID, session, and consent state.

```java
CountlyConfig partnerConfig = new CountlyConfig(this, PARTNER_APP_KEY, PARTNER_SERVER_URL);
Countly partner = Countly.instance("partner");
partner.init(partnerConfig);

// each instance records on its own
Countly.sharedInstance().events().recordEvent("event_a");
partner.events().recordEvent("event_b");
```

The name is the only identity of an instance: calling `Countly.instance(name)` again with the same name returns the same instance. Any stable string works as a name. A `null` or empty name returns the default instance.

> [!WARNING]
> A named instance starts with empty storage. It does not reuse the device ID of the default instance, so unless its config gives one, it generates a device ID and the Countly Server sees a new user. It also does not send what the default instance has queued. Do not move an existing integration from `Countly.sharedInstance()` onto a named instance. Keep the default instance as your primary one and add named instances next to it.

### Accessing Instances

`Countly.instance(name)` creates the instance when it does not exist yet. To get an instance without creating one, use `Countly.getInstance(name)`, which returns `null` for an unknown name. `Countly.listInstances()` returns the names of the instances that have been created so far, whether or not they are initialized.

```java
Countly partner = Countly.getInstance("partner");
if (partner != null && partner.isInitialized()) {
  partner.events().recordEvent("purchase");
}

List<String> instanceNames = Countly.listInstances();
```

### Removing an Instance

When you no longer need a named instance, remove it:

```java
Countly.removeInstance("partner");
```

Removing stops the instance and frees it, but keeps its stored data. Its queued requests and events, device ID, consent state, and cached remote config values stay on the device. To use the name again, get a new instance with `Countly.instance(name)` and initialize it, and it continues from the stored data. A reference that you kept from before the removal no longer works: its `init` call is ignored. The default instance cannot be removed.

### Limitations

- Push notifications and native crash reporting stay with the default instance. Set them up on `Countly.sharedInstance()`.
- One content or feedback widget is shown at a time across all instances.
- A named instance records unhandled crashes only when its own config enables crash reporting.
- Each initialized instance has its own threads, timers, and storage files. Use a few fixed names instead of creating instances from unbounded dynamic names.
- Give each instance its own `CountlyConfig` object. Sharing one config object works, but a change made to it later can also affect the other instances.

## SDK Logging

The first thing you should do while integrating our SDK is enable logging. If logging is enabled, then our SDK will print out debug messages about its internal state and encountered problems. Those messages may be screened in logcat and may use Android's internal log calls.

Call `setLoggingEnabled` on the config class to enable logging:

```java
CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
config.setLoggingEnabled(true);
```

For more information on where to find the SDK logs you can check the documentation [here](https://support.countly.com/hc/en-us/articles/21273428876700#h_01HABSX9KXC5S8Q1NQWDZ33HXC).

If you want to make sure the SDK keeps its console (logcat) logging disabled in production builds, even when logging is enabled through `setLoggingEnabled`, call this on the config object:

```java
config.disableSDKLoggingInProduction();
```

A production build is detected as one that is not flagged debuggable in its application info. This only affects console output. A log listener provided through `setLogListener` keeps receiving logs.

To check whether logging is enabled:

```java
boolean loggingEnabled = Countly.sharedInstance().isLoggingEnabled();
```

## Crash Reporting

The Countly SDK for Android has the ability to collect [crash reports](https://support.countly.com/hc/en-us/articles/4404213566105), which you may examine and resolve later on the server.

In the SDK all crash-related functionality can be browsed from the returned interface on:

```java
Countly.sharedInstance().crashes()
```

### Automatic Crash Handling

To enable automatic crash reporting, call the following function on the config object. After init, this will enable crash reporting, which will automatically catch uncaught Java exceptions. They will be sent to the dashboard once the app is launched again and the SDK is initialized.

Another Crash SDK can be used alongside Countly Android SDK. Android only allows one uncaught exception handler, though handlers can be chained. Since there is no guarantee the OS will allow enough time for all handlers to process, initialize Countly last to use automatic crash handling on a best-effort basis.

```java
config.crashes.enableCrashReporting();
```

### Automatic Crash Report Segmentation

You may add a key/value segment to crash reports. For example, you could set which specific library or framework version you used in your app. You may then figure out if there is any correlation between the specific library or another segment and the crash reports.

Use the following function for this purpose:

```java
config.crashes.setCustomCrashSegmentation(Map<String, Object> segmentation)
```

### Handled Exceptions

You might catch an exception or similar error during your app’s runtime.

You may also log these handled exceptions to monitor how and when they are happening with the following command:

```java
Countly.sharedInstance().crashes().recordHandledException(Exception exception);
```

If you have handled an exception and it turns out to be fatal to your app, you may use this call:

```java
Countly.sharedInstance().crashes().recordUnhandledException(Exception exception);
```

### Crash Breadcrumbs

Throughout your app you can leave crash breadcrumbs which would describe previous steps that were taken in your app before the crash. After a crash happens, they will be sent together with the crash report.

Following the command adds crash breadcrumb:

```java
Countly.sharedInstance().crashes().addCrashBreadcrumb(String record)
```

### Crash Filtering

There might be cases where a crash could contain sensitive information. For such situations, there is a crash filtering option that can discard or modify a crash.

To filter a crash you should provide a callback to the config object using the `crashes.setGlobalCrashFilterCallback` method during initialization. This callback will be called every time a crash is recorded.

The callback receives a `CrashData` object, which contains all the information about the crash that would be sent to the server:

```java
class CrashData {
  String stackTrace;
  Map<String, Object> crashSegmentation;
  List<String> breadcrumbs;
  boolean fatal;
  Map<String, Object> crashMetrics;
}
```

- **stackTrace**: Concatenated stack trace with new lines.

- **crashSegmentation**: Combination of automatic crash report segmentation and segmentation given while recording the crash.

- **breadcrumbs**: List of recorded breadcrumbs.

- **fatal**: Indicates whether or not a crash is unhandled.

- **crashMetrics**: Crash related [metrics](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HJ5V4WX0XFP7FC8ETDC3B96M) recorded by the SDK.

You can modify or filter the crash using the getter and setter methods provided by the CrashData. For example, `setFatal` changes whether the crash is marked as fatal. After modifying the crash, to send the crash to the server, you should return 'false.' If the callback returns 'true' the crash will be discarded.

This example masks a secret in the stack trace and in the crash segmentation:

```java
config.crashes.setGlobalCrashFilterCallback(new GlobalCrashFilterCallback() {
  @Override
  public boolean filterCrash(CrashData crash) {
    // Mask the secret wherever the stack trace shows it
    crash.setStackTrace(crash.getStackTrace().replace("secret", "*****"));
    // Mask the value of the "secret" key in the crash segmentation
    if (crash.getCrashSegmentation().containsKey("secret")) {
      crash.getCrashSegmentation().put("secret", "*****");
    }
    // Send the crash
    return false;
  }
});
```

This example sends crashes only from one device model and discards all others. Use it only while testing, not in the app you release:

```java
config.crashes.setGlobalCrashFilterCallback(new GlobalCrashFilterCallback() {
  @Override
  public boolean filterCrash(CrashData crash) {
    // "_device" holds Build.MODEL. Replace "Pixel 8" with the model of your test device
    return !"Pixel 8".equals(crash.getCrashMetrics().get("_device"));
  }
});
```

### Recording all threads

If you would like to record the state of all other threads during an uncaught exception or during the recording of a handled exception, you can call this during init:

```java
config.crashes.enableRecordAllThreadsWithCrash();
```

### Native C++ Crash Reporting

> [!WARNING]
> Due to the limitations of the `dump_syms` binary, C++ symbol extraction and automatic upoload of them is only supported on Linux devices.

Countly uses [Google's Breakpad open source library](https://github.com/google/breakpad) to be able to report crashes that occurred within the C++ components of your application, assuming there are any. Breakpad provides:

- a tool for creating symbol files from your object files (`dump_syms`)
- the ability to detect and record crashes via compact minidump files (crash handler)
- a tool for generating human readable stack traces by using symbol files and crash minidump files.

![The build makes a symbol file, the device makes a minidump file when the app crashes, and the Countly server combines both into a readable stack trace](https://support.countly.com/hc/article_attachments/32878700183580)

Countly provides the [sdk_native](https://github.com/Countly/countly-sdk-android/tree/master/sdk-native) Android library to add crash handler to your native code and create crash minidump files. The SDK will check for those minidump files and send them automatically to your Countly server upon application start. You would download `sdk_native` from the Countly Maven repository and include it in your project, the same way you include the SDK (see [Adding the SDK to the Project](#adding-the-sdk-to-the-project) for the repository). `sdk-native` has its own version number, which can differ from the SDK's version because it is released only when it changes. Use its latest version (currently 26.8.0):

```java
dependencies {
  implementation 'ly.count.android:sdk-native:26.8.0'
}
```

Then call our init method as early as possible in your application life cycle to be able to catch crashes that occur during initialization:

```java
import ly.count.android.sdknative.CountlyNative;

CountlyNative.initNative(getApplicationContext());
```

`getApplicationContext()` is needed to determine a storage place for minidump files.

### Symbolication

You may create Breakpad symbol files yourself and upload them to your Countly server using our UI. They will be needed to create stack traces from minidump files. Countly also developed a Gradle plugin to automate this process. To use the upload plugin in Studio, you first need to include it:

#### Automatic symbol file upload

The upload plugin is published to the Countly Maven repository and has its own version number, which is released only when the plugin changes. Gradle looks for plugins in the `pluginManagement` repositories, so add the repository there as well (or to `buildscript { repositories { } }` when you put the plugin on the buildscript classpath):

**settings.gradle**

```java
pluginManagement {
  repositories {
    gradlePluginPortal()
    google()
    mavenCentral()
    maven {
      url = 'https://maven.countly.com'
      content { includeGroupByRegex 'ly\\.count\\..*' }
    }
  }
}
```

**settings.gradle.kts**

```java
pluginManagement {
  repositories {
    gradlePluginPortal()
    google()
    mavenCentral()
    maven {
      url = uri("https://maven.countly.com")
      content { includeGroupByRegex("ly\\.count\\..*") }
    }
  }
}
```

Then apply the plugin:

**build.gradle**

```java
plugins {
  id "ly.count.android.plugins.upload-symbols" version "26.8.1"
}
```

**build.gradle.kts**

```java
plugins {
  id("ly.count.android.plugins.upload-symbols") version "26.8.1"
}
```

If you have root level gradle file and want to enable the plugin for sub-projects, add `apply false` to the end of the lines. And in sub-projects add it to `plugins` block without version part.

**build.gradle**

```java
// in root level gradle file
plugins {
  id "ly.count.android.plugins.upload-symbols" version "26.8.1" apply false
}
    
// in sub-project gradle file
plugins {
  id "ly.count.android.plugins.upload-symbols"
}
```

**build.gradle.kts**

```java
// in root level gradle file
plugins {
  id("ly.count.android.plugins.upload-symbols") version "26.8.1" apply false
}
    
// in sub-project gradle file
plugins {
  id("ly.count.android.plugins.upload-symbols")
}
```

If you do not have `plugins` block in sub-projects, you can add them via:

**build.gradle**

```java
apply plugin: ly.count.android.plugins.UploadSymbolsPlugin
```

**build.gradle.kts**

```java
apply(plugin = "ly.count.android.plugins.upload-symbols")
```

Then you will need to configure a Gradle Countly block for the plugin:

**build.gradle**

```java
countly {
  server "https://YOUR_SERVER"
  app_key "YOUR_APP_KEY"  
}
```

**build.gradle.kts**

```java
countly {
  server = "https://YOUR_SERVER"
  app_key = "YOUR_APP_KEY"  
}
```

Next, you will have two new Gradle tasks available to you: `uploadJavaSymbols` and `uploadNativeSymbols`. `uploadJavaSymbols` is for uploading the `mapping.txt` file generated by Proguard. Both tasks fail the build when the server rejects the upload or when an upload makes no progress for 300 seconds (see `uploadTimeout` below), and `uploadJavaSymbols` also fails it when the mapping file is missing. After building your project, you may run these tasks through Studio's Gradle tool window (1). They will be available under your app (2) and grouped as Countly tasks (3).

![The Gradle tool window with the uploadJavaSymbols and uploadNativeSymbols tasks in the countly group of the app](https://support.countly.com/hc/article_attachments/32878700122524)

Another option is to run them from the command line:

```java
./gradlew uploadNativeSymbols

// or if you have subprojects

./gradlew :project-name:uploadNativeSymbols
```

You may also configure your build so these tasks will run after every release build (leave out the task which is not required for you):

```java
tasks.whenTaskAdded { task ->
  if (task.name == 'assembleRelease' || task.name == 'bundleRelease') {
    //this would upload your Java mapping file
    task.finalizedBy('uploadJavaSymbols')

    //this would upload your native (c++) symbols
    task.finalizedBy('uploadNativeSymbols')
  }
}
```

In addition, you may also override some default values in the Countly block in an effort to specify your server and app info.

**build.gradle**

```java
countly {
  // required by both tasks
  server "https://try.count.ly"
  app_key "XXXXXX"  // same app_key used for SDK integration

  // optional property for both tasks. Shown is the default value.

  // seconds an upload may go without progress before it fails the build,
  // available from plugin version 26.8.1
  uploadTimeout 300

  // optional properties for uploadJavaSymbols. Shown are the default values.

  // location of mapping.txt file relative to project build directory
  mappingFile "outputs/mapping/release/mapping.txt"

  // note that will be saved with the upload and can be checked in the UI
  noteJava "sdk-plugin automatic upload of mapping.txt"

  // optional properties for uploadNativeSymbols. Shown are the default values.

  // directory of .so files relative to project build directory.
  // set it only when your .so files are elsewhere, by default the plugin
  // uses the ones merged into your app.
  // you can check the tar.gz file created under intermediates/countly
  // BUILD_TYPE could be debug or release
  // nativeObjectFilesDir "path/to/BUILD_TYPE/libs"
  
  // directory of the breakpad tool dump_syms
  dumpSymsPath "/usr/bin"

  // note that will be saved with the upload and can be checked in the UI
  noteNative "sdk-plugin automatic upload of breakpad symbols"
}
```

**build.gradle.kts**

```java
countly {
  // required by both tasks
  server = "https://try.count.ly"
  app_key = "XXXXXX"  // same app_key used for SDK integration

  // optional property for both tasks. Shown is the default value.

  // seconds an upload may go without progress before it fails the build,
  // available from plugin version 26.8.1
  uploadTimeout = 300

  // optional properties for uploadJavaSymbols. Shown are the default values.

  // location of mapping.txt file relative to project build directory
  mappingFile = "outputs/mapping/release/mapping.txt"

  // note that will be saved with the upload and can be checked in the UI
  noteJava = "sdk-plugin automatic upload of mapping.txt"

  // optional properties for uploadNativeSymbols. Shown are the default values.

  // directory of .so files relative to project build directory.
  // set it only when your .so files are elsewhere, by default the plugin
  // uses the ones merged into your app.
  // you can check the tar.gz file created under intermediates/countly
  // BUILD_TYPE could be debug or release
  // nativeObjectFilesDir = "path/to/BUILD_TYPE/libs"

  // directory of the breakpad tool dump_syms
  dumpSymsPath = "/usr/bin"

  // note that will be saved with the upload and can be checked in the UI
  noteNative = "sdk-plugin automatic upload of breakpad symbols"
}
```

It is possible that `dumpSymsPath` will need to be configured manually. `uploadNativeSymbols` uploads the symbols of your release builds. To test it for debug builds, run `uploadNativeSymbolsDebug` instead. This task needs version 8.1 or later of the Android Gradle Plugin. With older versions, set `nativeObjectFilesDir` to `"intermediates/merged_native_libs/debug"` and run `uploadNativeSymbols` after a debug build.

We created a [sample app](https://github.com/Countly/countly-sdk-android/tree/master/app-native) in our github repo that demonstrates both how to use SDK-native and our upload plugin.

## Events

An[event](https://support.countly.com/hc/en-us/articles/4403721560857) is any type of action that you can send to a Countly instance, e.g. purchases, changed settings, view enabled, and so on. This way it's possible to get much more information from your application compared to what is sent from the Android SDK to the Countly instance by default.

All data passed to the Countly server via the SDK or API should be in UTF-8.

In the SDK all event-related functionality can be browsed from the returned interface on:

```java
Countly.sharedInstance().events()
```

When providing segmentation for events, the following primitive data types are supported: "String," "Integer," "Double," and "Boolean." Additionally, arrays, Lists, and JSONArrays composed of these primitive types are also supported. Please note that no other data types will be recorded.

### Recording Events

We have provided an example of recording a **purchase** event below. Here is a quick summary of the information with which each usage will provide us:

- Usage 1: how many times the **purchase** event occurred.
- Usage 2: how many times the **purchase** event occurred + the total amount of those purchases.
- Usage 3: how many times the **purchase** event occurred + from which countries and application versions those purchases were made.
- Usage 4: how many times the **purchase** event occurred + the total amount, both of which are also available, segmented into countries and application versions.
- Usage 5: how many times the **purchase** event occurred + the total amount, both of which are also available, segmented into countries and application versions + the total duration of those events.

**1. Event key and count**

```java
Countly.sharedInstance().events().recordEvent("purchase", 1);
```

**2. Event key, count, and sum**

```java
Countly.sharedInstance().events().recordEvent("purchase", 1, 0.99);
```

**3. Event key and count with segmentation(s)**

```java
Map<String, Object> segmentation = new ConcurrentHashMap<>();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));

Countly.sharedInstance().events().recordEvent("purchase", segmentation, 1);
```

**4. Event key, count, and sum with segmentation(s)**

```java
Map<String, Object> segmentation = new ConcurrentHashMap<>();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));

Countly.sharedInstance().events().recordEvent("purchase", segmentation, 1, 0.99);
```

**5. Event key, count, sum, and duration with segmentation(s)**

```java
Map<String, Object> segmentation = new ConcurrentHashMap<>();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));

Countly.sharedInstance().events().recordEvent("purchase", segmentation, 1, 0.99, 60);
```

Those are only a few examples of what you can do with events. You may extend those examples and use Country, app_version, game_level, time_of_day, and any other segmentation that will provide you with valuable insights.

### Timed Events

It's possible to create timed events by defining a start and a stop moment.

```java
String eventName = "Some event";

//start some event
Countly.sharedInstance().events().startEvent(eventName);
//wait some time

//end the event
Countly.sharedInstance().events().endEvent(eventName);
```

You may also provide additional information when ending an event. However, in that case, you have to provide the segmentation, count, and sum. The default values for those are "null", 1 and 0.

```java
String eventName = "Some event";

//start some event
Countly.sharedInstance().events().startEvent(eventName);
//wait some time

Map<String, String> segmentation = new HashMap<>();
segmentation.put("wall", "orange");

//end the event while also providing segmentation information, count and sum
Countly.sharedInstance().events().endEvent(eventName, segmentation, 4, 34);
```

You may cancel the started timed event in case it is not relevant anymore:

```java
//start some event
Countly.sharedInstance().events().startEvent(eventName);
//wait some time

//cancel the event
Countly.sharedInstance().events().cancelEvent(eventName);
```

### Past Events

In the previous examples, the event creation time is recorded once the event is created.

In some use cases, you might want to cache and store events by yourself and then record them in the SDK with a past timestamp. The timestamp is a Unix timestamp stored in milliseconds. For that you would use:

```java
Countly.sharedInstance().events().recordPastEvent(key, segmentation, count, sum, dur, timestamp)
```

## Sessions

### Automatic Sessions

Countly Android SDK comes with built in automatic session tracking functionality. Only thing necessary for this functionality to work is to add the proper calls to your activities after initializing the SDK. For more information you can check [here](#adding-callbacks).

### Manual Sessions

Sometimes it might be preferable to control the session manually instead of relying on the SDK.

It can be enabled during init with:

```java
config.enableManualSessionControl();
```

Afterwards it is up to the implementer to make calls to:

- Begin session
- Update session duration
- End session (also updates duration)

The appropriate call to do that are:

```java
Countly.sharedInstance().sessions().beginSession();
Countly.sharedInstance().sessions().updateSession();
Countly.sharedInstance().sessions().endSession();
```

By default, you should do some session call every 60 seconds after beginning a session so that it is not closed server side. If you would want to increase that duration, you would have to increase the "Maximal Session Duration" in your server API configuration.

#### Hybrid Mode

You can modify the manual session control by giving the control of `updateSession` calls to the SDK. This way you would only need to call `beginSession` and `endSession` methods and SDK would handle the rest.

```java
// after enabling manual sessions
config.enableManualSessionControlHybridMode();
```

## Content Zone

The Content Zone feature enhances user engagement by delivering various types of content blocks, such as in-app messaging, ads, or user engagement prompts by utilizing Journeys. These content blocks are dynamically served from the content builder on the server, ensuring that users receive relevant and up-to-date information.

Content support is available only on Android API level 28 and above.

> [!WARNING]
> If you want the SDK to never use a WebView, use the `ly.count.android:sdk-nw` artifact. That build keeps every WebView based interface disabled, so it does not show content blocks, and the configuration can not turn the behavior back on. The `ly.count.android:sdk` artifact shows them as documented here.

> [!NOTE]
> For learning how you can use Journeys & Content Builder to create In-App messages you can check [this](https://support.countly.com/hc/en-us/articles/18995770340380) article.

Only thing you need to do to enable the this feature and start fetching content from the server according to your Journeys, use the following method:

```java
Countly.sharedInstance().contents().enterContentZone()
```

This call will retrieve and display any available content for the user. It will also regularly check if a new content is available, and if it is, will fetch and show it to the user.

You can also enter the content zone without code, with the Content Zone setting in SDK Manager (Enable Content Zone in Countly versions before 27.0). The SDK applies this setting only when it starts, and on the very first start, when the first SDK behavior settings arrive. A change of the setting while the app runs takes effect at the next start, so the setting never exits a content zone that your app entered.

### Fine Tuning Content

Content checks happen every 30 seconds by default. This can be configured while initializing the SDK. Values of 15 seconds or less are ignored.

```java
countlyConfig.content.setZoneTimerInterval(60); //in seconds
```

If you need to trigger a Journey and display its content after a specific user action you can use the method below to fasten the process:

```java
Countly.sharedInstance().contents().refreshContentZone()
```

When you want to exit from content zone and stop SDK from checking for available content you can use this method:

```java
Countly.sharedInstance().contents().exitContentZone()
```

To get informed when a user closes a content you can register a global content callback during SDK initialization:

```java
countlyConfig.content.setGlobalContentCallback(callback);
```

```java
interface ContentCallback {
  void onContentCallback(ContentStatus contentStatus, Map<String, Object> contentData);
}
```

The `contentStatus` will indicate either `COMPLETED` or `CLOSED`.

### Content Triggers

From version 26.8.1, with Countly 27.0.1 or later, the SDK shows the content of a journey or a campaign right after the action that starts it. The server sends the list of these actions, the content triggers, with the SDK behavior settings. When your app records one of them while the content zone is entered, the SDK sends its queued data and asks for the content at once, instead of waiting for the next content check.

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
countlyConfig.content.disableAutoContentTriggers();
```

This call is experimental, and it can change in a future release.

### Deep Links

You can create deep links with content buttons on Journey creation screen:

![](https://support.countly.com/hc/article_attachments/24856982028956)

This will work on the same principles with Push Notifications so you can check out our [documentation below](#deep-links-1) to see what you need (like **intent filters.**) In addition to that, if you would like the content to be closed during intent redirection you can add `&close=1` to the end of your deep links.

> [!NOTE]
> As of 26.1.5, links that carry their own query parameters, such as deep links with parameters, are parsed correctly. On earlier versions those query additions were not supported.

You can restrict which URI schemes content and Feedback Widget overlay links are allowed to open through `ACTION_VIEW`. When you provide a non-empty list, only links whose scheme is in the list are opened. When left empty (the default), any scheme except the known-dangerous ones ("file", "content", "javascript", "jar", "data") is allowed, so http(s) and deep links keep working. Schemes are matched case-insensitively.

```java
List<String> allowedSchemes = new ArrayList<>();
allowedSchemes.add("https");
allowedSchemes.add("myapp");
countlyConfig.content.setAllowedIntentSchemes(allowedSchemes);
```

#### Handling Links in Your App

By default, the SDK opens a link from the content or Feedback Widget web view with an `ACTION_VIEW` intent, which hands the link over to the system browser or to whichever app claims it. If you would rather route the link yourself, for example to send your own deep links straight to the correct screen, provide a handler during initialization. Return `true` from the handler when your app has handled the URL. Returning `false`, or not providing a handler at all, makes the SDK open the URL as usual.

```java
countlyConfig.content.setContentUrlHandler(new ContentUrlHandler() {
  @Override
  public boolean onContentUrl(String url) {
    if (url.startsWith("myapp://")) {
      navigateToScreen(url); // route the deep link inside your app
      return true;
    }
    return false; // let the SDK open the link
  }
});
```

> [!WARNING]
> This is an experimental feature, so it may receive breaking changes.

### Display Options

SDK offers two distinct ways for you to display your content. Immersive mode is on by default and avoids cutouts but if you find it too aggressive you can switch to safe area mode during SDK initialization to also avoid navigation bar and status bar:

```java
// IMMERSIVE or SAFE_AREA
config.setWebviewDisplayOption(WebViewDisplayOption);
```

![](https://support.countly.com/hc/article_attachments/25626859477020)

If you want to turn off all WebView-based UI in the SDK, you can disable it during initialization. When disabled, the SDK never creates or shows a WebView for any feature. This covers the Content feature overlay, Feedback Widgets (surveys, NPS, and rating widgets), and the rating popup. WebView UI is enabled by default.

```java
config.disableWebView();
```

As of 26.1.5, the SDK also reports the theme your app is currently rendering with, light or dark, when it requests content, Feedback Widgets, and rating widgets, so they are displayed in matching conditions. This happens automatically and requires no configuration. When the theme cannot be resolved, the widget is displayed with its default appearance.

### Global Content Segmentation

You can add segmentation to every content event and to the feedback widget events that the SDK records:

```java
Map<String, Object> segmentation = new HashMap<>();
segmentation.put("campaign", "spring");
Countly.sharedInstance().contents().setGlobalContentSegmentation(segmentation);

// to clear it
Countly.sharedInstance().contents().setGlobalContentSegmentation(null);
```

The segmentation is kept while the app runs, also when a session ends and a new one starts, and it is not stored. It is not added to the events of the `ratings()` interface, such as a rating recorded with `recordRatingWidgetWithID`. Keys that these events use themselves, such as "rating", "closed", "dismissed", and answer keys, are dropped from it.

> [!NOTE]
> This is an experimental feature, and it can change in a future release.

### Previewing Content

To show one specific content, for example while you test it, preview it by its ID. This fetches the content once and does not start periodic content updates:

```java
Countly.sharedInstance().contents().previewContent("CONTENT_ID");
```

> [!NOTE]
> This is an experimental feature, and it can change in a future release.

## View Tracking

In the SDK all view related functionality can be browsed from the returned interface on:

```java
Countly.sharedInstance().views()
```

While going to the background, all running views will be automatically stopped, and while coming to the foreground, all stopped views will be automatically started.

### Automatic Views

View tracking is a way to report every screen view to the Countly dashboard. In order to enable automatic view tracking, call:

```java
config.enableAutomaticViewTracking();
```

The tracked views will use the full activity names which include their package name. It would look similar to "com.my.company.activityname".

It is possible to use short view names that make use of the simple activity name. This would look like "activityname". To use this functionality, call this before calling init:

```java
config.enableAutomaticViewShortNames();
```

If you want to add segmentation to all your automatic views, please have a look [here](#global-view-segmentation).

If you want to exclude certain activities from automatic view tracking, you can let the SDK know during initialization by passing them in an array:

```java
config.setAutomaticViewTrackingExclusions(Class[] exclusions);
```

### Manual View Recording

The SDK provides various ways to track views. You can have a single view at a given time or track multiple views according to your needs. Each view would have its own unique view ID which could be used for manipulating the view further.

#### Auto Stopped Views

An easy way to track views is with using the auto stopped views. These views would stop if another view starts. You can start an auto stopped view with or without segmentation like this:

```java
// without segmentation
Countly.sharedInstance().views().startAutoStoppedView("View Name");
  
// Or with segmentation
Map<String, Object> segmentation = new ConcurrentHashMap<>();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));

Countly.sharedInstance().views().startAutoStoppedView("View Name", segmentation);
```

It would return a string view ID:

```java
String id = Countly.sharedInstance().views().startAutoStoppedView("View Name");
```

#### Regular Views

Opposed to "auto stopped views", with regular views you can have multiple of them started at the same time, and then you can control them independently.

You can start a view that would not close when another views starts like this:

```java
Countly.sharedInstance().views().startView("View Name");
```

While manually tracking views, you may add your custom segmentation to them like this:

```java
Map<String, Object> segmentation = new ConcurrentHashMap<>();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));
  
Countly.sharedInstance().views().startView("View Name", segmentation);
```

These views would also return a string view ID when they are called.

#### Stopping Views

You can stop a view with its name or its view ID. To stop it with its name:

```java
Countly.sharedInstance().views().stopViewWithName("View Name");
```

You can provide a segmentation while doing so:

```java
Map<String, Object> segmentation = new ConcurrentHashMap<>();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));

Countly.sharedInstance().views().stopViewWithName("View Name", segmentation);
```

If there are multiple views with the same name (they would have different identifiers) but if you try to stop one with that name the SDK would close one of those randomly.

To stop a view with its view ID:

```java
Countly.sharedInstance().views().stopViewWithID("View ID");
```

You can provide a segmentation while doing so:

```java
Map<String, Object> segmentation = new ConcurrentHashMap<>();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));

Countly.sharedInstance().views().stopViewWithID("View ID", segmentation);
```

You can also stop all running views at once with a segmentation:

```java
Map<String, Object> segmentation = new ConcurrentHashMap<>();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));
  
Countly.sharedInstance().views().stopAllViews(segmentation);
```

#### Pausing and Resuming Views

If you are starting multiple views at the same time it might be necessary for you to pause some views while others are still continuing. This can be achieved by using the unique identifier you get while starting a view.

Pausing and resuming views will only impact a single view, ensuring it receives the correct duration.

To pause a view with its ID:

```java
Countly.sharedInstance().views().pauseViewWithID("View ID");
```

To resume a view with its ID:

```java
Countly.sharedInstance().views().resumeViewWithID("View ID");
```

#### Adding Segmentation to Started Views

You can add segmentation values to a view before it ends. This can be done as many times as desired and the final segmentation that will be send to the server would be the cumulative sum of all segmentations. However if a certain segmentation value for a specific key has been updated, the latest value will be used.

To add segmentation to a view using its view ID:

```java
String viewID = Countly.sharedInstance().views().startView("View Name");

Map<String, Object> segmentation = new ConcurrentHashMap<>();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));
  
Countly.sharedInstance().views().addSegmentationToViewWithID(viewID, segmentation);
```

To add segmentation to a view using its name:

```java
String viewName = "View Name";
Countly.sharedInstance().views().startView(viewName);
  
Map<String, Object> segmentation = new ConcurrentHashMap<>();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));
  
Countly.sharedInstance().views().addSegmentationToViewWithName(viewName, segmentation);
```

### Global View Segmentation

You can set a global segmentation to be send with all views when it ends:

```java
Map<String, Object> segmentation = new ConcurrentHashMap<>();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));

Countly.sharedInstance().views().setGlobalViewSegmentation(segmentation);
```

You can update this segmentation any time you want:

```java
Map<String, Object> segmentation = new ConcurrentHashMap<>();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));
  
Countly.sharedInstance().views().updateGlobalViewSegmentation(segmentation);
```

To review the resulting data from view tracking, open the dashboard and go to `Analytics > Views`. For more information on how to use view tracking data to its fullest potential, click [here](https://support.countly.com/hc/en-us/articles/4431589003545#h_01HAWAJ8QP89XMBYDBPWBPQ14C) (Countly 26.01 and earlier) [here](https://support.countly.com/hc/en-us/articles/30020293856156) (Countly 27.0 and later).

## Device ID Management

All tracked information is tied to a "device ID". A device ID is a unique identifier for your users. When the SDK is initialized the first time and no custom device ID is provided, a random one will be generated. For most use cases that is enough as it provides a random identity to one of your apps users.

One of the first things you'll need to decide is which device ID generation strategy to use. There are several options defined below:

The easiest method is letting the Countly SDK seamlessly handle the device ID on its own. You may then use the following calls. It will use the default strategy, which currently is UUID.

```java
CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
Countly.sharedInstance().init(config);
```

You may specify the device ID by yourself if you have one (it has to be unique for each device). It may be an email or some other internal ID used by your other systems.

```java
CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
config.setDeviceId("YOUR_DEVICE_ID");
Countly.sharedInstance().init(config);
```

### Changing Device ID

You can change the device ID of an user with setID method:

```java
Countly.sharedInstance().deviceId().setID("newId");
```

This method's effect on the server will be different according to the type of the current ID stored in the SDK at the time you call it:

- If current stored ID is `DeviceIdType.OPEN_UDID` then in the server all the information recorded for that device ID will be merged to the new ID you provide and old user with the `DeviceIdType.OPEN_UDID` ID will be erased.
- If the current stored ID is `DeviceIdType.DEVELOPER_SUPPLIED` or `DeviceIdType.TEMPORARY_ID` then in the server it will also create a new user with this new ID if it does not exist.

> [!NOTE]
> If you need a more complicated logic or using the SDK version 24.4.1 and below then you will need to use this method mentioned [here](#extended-device-id-management) instead.

NOTE: The call will reject invalid device ID values. A valid value is not null and is not an empty string.

### Temporary Device ID

In the previous ID management approaches, data is still sent to your server, but it adds user inflation risk if badly managed. The use of a temporary ID can help to mitigate such problems.

During app start or any time after init, you can enter a temporary device ID mode. All requests will be stored internally and not sent to your server until a new device ID is provided. In that case, all events created during this temporary ID mode will be associated with the new device ID and sent to the server.

To enable this mode during init, you would call this on your config object before init:

```java
countlyConfig.enableTemporaryDeviceIdMode();
```

To enable temporary id after init, you would call:

```java
Countly.sharedInstance().deviceId().enableTemporaryIdMode();
```

To exit temporary id mode, you would call "setID" or init the SDK with a developer supplied device ID.

### Clearing the Stored Device ID

The SDK stores the device ID on the first run and keeps using it on every later start, so a device ID given in the config on a later start is ignored. To make the SDK resolve the device ID again during initialization, enable clearing the stored device ID:

```java
CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.setDeviceId("new_device_id");
config.enableClearStoredDeviceId();
```

The SDK then uses the device ID given with `setDeviceId`, or generates a new one when none is given. Only the device ID is cleared, and no merge request is sent. Recorded events that are not in a request yet, and requests held back by temporary device ID mode, are sent under the new device ID. Requests that are already in the queue keep the previous device ID.

> [!WARNING]
> The cleared device ID cannot be recovered. When the SDK generates the device ID, leaving this option enabled in a released app creates a new user on every app start. Use it only during development and testing.

### Retrieving Current Device ID

You may want to see what device id Countly is assigning for the specific device and what the source of that id is. For that, you may use the following calls. The id type is an enum with the possible values of: "DEVELOPER_SUPPLIED", "OPEN_UDID", "TEMPORARY_ID".

```java
String usedId = Countly.sharedInstance().deviceId().getID();
DeviceIdType idType = Countly.sharedInstance().deviceId().getType();
```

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

As of 26.1.5, you can apply the recommended push hardening in a single call with `CountlyConfigPush.enableRecommendedSecuritySettings(List)`, which enables the additional intent redirection checks and allow-lists the activity classes you provide. See [Recommended Security Settings](#recommended-security-settings).

Please follow provider-specific instructions for Firebase and / or Huawei Push Kit below.

#### Firebase

Before implementing FCM to your application you would need to get Push Notification credentials from your Firebase Console and upload them to your Countly server. (If you have not done that already you can follow [this](#setting-up-credentials) guide.)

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

Before implementing HMS to your application you would need to get Push Notification credentials for the Push Kit and upload them to your Countly server. (If you have not done that already you can follow [this](#setting-up-credentials) guide.)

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
- **largeIcon()** and **collapseKey()** - The large icon and the collapse key, explained [here](#large-icons-and-collapse-keys).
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

## User Location

While integrating this SDK into your application, you might want to track your user location. You could use this information to better know your app’s user base or to send them tailored push notifications based on their coordinates. There are 4 fields that may be provided:

- Country code in the two-letter, ISO standard
- City name (must be set together with the country code)
- Latitude and longitude values separated by a comma, e.g. "56.42345,123.45325"
- Your user’s IP address

### Setting Location

During init you can set location info that will be sent during the start of the user session:

```java
config.setLocation(countryCode, city, gpsCoordinates, ipAddress);
```

Note that the ipAddress will only be updated if set through the init process.

```java
//set user location
String countryCode = "us";
String city = "Houston";
String latitude = "29.634933";
String longitude = "-95.220255";
String ipAddress = null;

Countly.sharedInstance().location().setLocation(countryCode, city, latitude + "," + longitude, ipAddress);
```

When those values are set, a separate request will be created to send them sent. Except for ip address, because Countly Server processes IP address only when starting a session.

If you don't want to set specific fields, set them to null.

### Disabling Location

Also during init, you can disable location:

```java
config.setDisableLocation();
```

Users might want to opt-out of location tracking. To do so, call:

```java
//disable location
Countly.sharedInstance().location().disableLocation();
```

This action will erase the cached location data from the device and the server.

## Remote Config

Remote config allows you to modify how your app functions or looks by requesting key-value pairs from your Countly server. The returned values may be modified based on the user properties. For more details, please see the [Remote Config documentation](https://support.countly.com/hc/en-us/articles/9895605514009).

Once downloaded, Remote config values will be saved persistently and available on your device between app restarts unless they are erased.

The two ways of acquiring remote config data are enabling automatic download triggers or manual requests.

If a full download of remote config values is performed, the previous list of values is replaced with the new one. If a partial download is performed, only the retrieved keys are updated, and values that are not part of that download stay as they were. A previously valid key may return no value after a full download.

### Downloading Values

#### Automatic Remote Config Triggers

Automatic remote config triggers have been turned off by default; therefore, no remote config values will be requested without developer intervention.

The automatic download triggers that would trigger a full value download are:

- when the SDK has finished initializing
- after the device ID is changed without merging
- when user gets out of temp ID mode
- when 'remote-config' consent is given after it had been removed before (if consents are enabled)

To enable the automatic triggers, you have to call `enableRemoteConfigAutomaticTriggers` on the configuration object you will provide during init.

```java
CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.enableRemoteConfigAutomaticTriggers(); // necessary to enable the feature
Countly.sharedInstance().init(config);
```

Another thing you can do is to enable value caching with the `enableRemoteConfigValueCaching` flag. If all values were not updated, you would have metadata indicating if a value belongs to the old or current user.

```java
CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.enableRemoteConfigValueCaching();
Countly.sharedInstance().init(config);
```

#### Manual Calls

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
Countly.sharedInstance().remoteConfig().downloadAllKeys(new RCDownloadCallback() {
  @Override
  public void callback(RequestResult rResult, String error, boolean fullValueUpdate, Map<String, RCData> downloadedValues) {
    if (rResult == RequestResult.Success) {
      // do sth
    } else {
      // do sth
    }
  }
});
```

**Certain Keys**

```java
Countly.sharedInstance().remoteConfig().downloadSpecificKeys(String[] keysToInclude, new RCDownloadCallback() {
  @Override
  public void callback(RequestResult rResult, String error, boolean fullValueUpdate, Map<String, RCData> downloadedValues) {
    if (rResult == RequestResult.Success) {
      // do sth
    } else {
      // do sth
    }
  }
});
```

**Omit Keys**

```java
Countly.sharedInstance().remoteConfig().downloadOmittingKeys(String[] keysToOmit, new RCDownloadCallback() {
  @Override
  public void callback(RequestResult rResult, String error, boolean fullValueUpdate, Map<String, RCData> downloadedValues) {
    if (rResult == RequestResult.Success) {
      // do sth
    } else {
      // do sth
    }
  }
});
```

When making requests with an "inclusion" or "exclusion" array, if those arrays are empty or null, they will function the same as a `dowloadAllKeys` request and will update all the values. This means it will also erase all keys not returned by the server.

### Accessing Values

To get a stored value, call `getValue` with the specified key. This returns an RCData object that contains the value of the key and the metadata about that value's owner. If value in RCData was `null` then no value was found or the value was `null`.

```java
Object value_1 = Countly.sharedInstance().remoteConfig().getValue("key_1").value;
Object value_2 = Countly.sharedInstance().remoteConfig().getValue("key_2").value;
Object value_3 = Countly.sharedInstance().remoteConfig().getValue("key_3").value;
Object value_4 = Countly.sharedInstance().remoteConfig().getValue("key_4").value;

int int_value = (int) value_1;
double double_value = (double) value_2;
JSONArray jArray = (JSONArray) value_3;
JSONObject jobj = (JSONObject) value_4;
```

If you want to get all values together you can use `getValues` which returns a Map\<String, RCData>. The SDK does not know the returned value type, so, it will return the `Object`. The developer then needs to cast it to the appropriate type. The returned values may also be `JSONArray`, `JSONObject`, or just a simple value, such as `int`.

```java
Map<String, RCData> allValues = Countly.sharedInstance().remoteConfig().getValues();

int int_value = (int) allValues["key_1"].value ;
double double_value = (double) allValues["key_2"].value;
JSONArray jArray = (JSONArray) allValues["key_3"].value;
JSONObject jobj = (JSONObject) allValues["key_4"].value;
```

RCData object has two keys: value (Object) and isCurrentUsersData (Boolean). Value holds the data sent from the server for the key that the RCData object belongs to. The isCurrentUsersData is only false when there was a device ID change, but somehow (or intentionally) a remote config value was not updated.

```java
Class RCData {
  Object value;
  Boolean isCurrentUsersData;
}
```

### Clearing Stored Values

At some point, you might like to erase all the values downloaded from the server. You will need to call one function to do so.

```java
Countly.sharedInstance().remoteConfig().clearAll();
```

### Global Download Callbacks

Also, you may provide a global callback function to be informed when the remote config download request is finished with `RemoteConfigRegisterGlobalCallback` during the SDK initialization:

```java
CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.RemoteConfigRegisterGlobalCallback(RCDownloadCallback callback);
Countly.sharedInstance().init(config);
```

RCDownloadCallback is called when the remote config download request is finished, and it would have the following parameters:

- `rResult`: RequestResult Enum (either Error, Success or NetworkIssue)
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
Countly.sharedInstance().remoteConfig().registerDownloadCallback(RCDownloadCallback callback);

// remove a callback
Countly.sharedInstance().remoteConfig().removeDownloadCallback(RCDownloadCallback callback);
```

### A/B Testing

Your users' participation in A/B tests can be coupled with or decoupled from the Remote Config feature in multiple ways. Possible ways to enroll or remove your users for A/B tests are listed below.

#### Enrollment on Download

You can enroll to available experiments when downloading the Remote Config values automatically. To do this you should call `enrollABOnRCDownload` method on the CountlyConfig object you pass for the initialization:

```java
CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.enrollABOnRCDownload ();
Countly.sharedInstance().init(config);
```

#### Enrollment on Access

You can enroll to A/B tests while getting RC values from storage. You can use `getValueAndEnroll` while getting a single value and `getAllValuesAndEnroll` while getting all values to enroll to the keys that exist. If no value was stored for those keys these functions would not enroll the user. Both of these functions works the same way with their non-enrolling variants mentioned above, namely; `getValue` and `getValues`.

#### Enrollment on Action

To enroll a user into the A/B tests for the given keys you use the following method:

```java
Countly.sharedInstance().remoteConfig().enrollIntoABTestsForKeys(String[] keys);
```

Here the keys array is the mandatory parameter for this method to work.

#### Exiting A/B Tests

If you want to remove users from A/B tests of certain keys you can use the following function:

```java
Countly.sharedInstance().remoteConfig().exitABTestsForKeys(String[] keys);
```

Here if no keys are provided it would remove the user from all A/B tests instead.

## User Feedback

There are several ways to receive user feedback: the Star Rating Dialog and the Feedback Widgets (Survey, NPS, Rating).

Star Rating Dialog allows users to give feedback by rating it from 1 to 5. Feedback Widgets (Survey, NPS, Rating) allow for even more textual feedback from users.

### Star Rating Dialog

Star-rating integration provides a dialog for receiving users’ feedback about the application. It contains a title, a simple message explaining its uses, a 1-to-5-star meter for receiving users’ ratings, and a dismiss button in case the user does not want to give a rating.

This star rating has nothing to do with the Google Play Store ratings and reviews. It is just for getting brief feedback from users to be displayed on the Countly dashboard. If the user dismisses the star-rating dialog without providing a rating, the event will not be recorded.

The star-rating dialog's title, message, and dismiss button text may be customized through the countly configuration.

```java
CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.setStarRatingSessionLimit(LIMIT);
config.setStarRatingCallback(new StarRatingCallback() {
    @Override public void onRate(int rating) {
        Log.i(Countly.TAG, "Rating: " + rating);
    }

    @Override public void onDismiss() {
        Log.i(Countly.TAG, "Rating dialog was dismissed");
    }
});
config.setStarRatingTextTitle("Custom title");
config.setStarRatingTextMessage("Custom message");
config.setStarRatingTextDismiss("Custom dismiss button text");

Countly.sharedInstance().init(config);
```

The star-rating dialog can be displayed in 2 ways:

- Manually by the developer
- Automatically, depending on the session count

In order to display the star-rating dialog manually, you must call the `ShowStarRating` function. Optionally, you may provide the callback functions. There is no limit on how many times the star-rating dialog may be displayed manually.

```java
//show the star rating without a callback
Countly.sharedInstance().ratings().showStarRating(activity, null);

//show the star rating with a callback
Countly.sharedInstance().ratings().showStarRating(activity, callback)
```

The star-rating dialog will be displayed automatically when an application's session count reaches the specified limit, i.e. once for each new version of the application. This session count limit may be specified upon initial configuration or through the `SetAutomaticStarRatingSessionLimit` function. The default limit is 5. Once the star-rating dialog has been displayed automatically, it will not be displayed again, unless a new app version comes along.

You will need to pass the activity context during init to show the automatic star-rating dialog.

```java
//set the rating limit through the configuration
int starRatingLimit = 5;
config.setStarRatingSessionLimit(starRatingLimit);
```

If you would like to enable the automatic star-rating function, use the `SetIfStarRatingShownAutomatically` function, it is disabled by default.

```java
//enable automatic star rating
config.setIfStarRatingShownAutomatically(true);

//disable automatic star rating
config.setIfStarRatingShownAutomatically(false);
```

If you would like to have the star rating shown only once per app's lifetime and not for each new version, use the `SetStarRatingDisableAskingForEachAppVersion` function.

```java
//disable star rating for each new version
config.setStarRatingDisableAskingForEachAppVersion(true);

//enable star rating for each new version
config.setStarRatingDisableAskingForEachAppVersion(false);
```

The star-rating callback provides functions for two events. `OnRate` is called when the user chooses a rating. `OnDismiss` is called when the user clicks the back button, clicks outside the dialog, or clicks the "Dismiss" button. The callback provided in the init function is only used when displaying the automatic star rating. Only the provided callback will be used for the manual star rating.

```java
StarRatingCallback callback = new StarRatingCallback() {
  @Override
  public void onRate(int rating) {
    //the user rated the app
  }

  @Override
  public void onDismiss() {
    //the star rating dialog was dismissed
  }
};
```

To read the session count that the automatic star rating has counted for the current app version, or the session limit, or to reset the count to 0:

```java
int sessionCount = Countly.sharedInstance().ratings().getCurrentVersionsSessionCount();
int sessionLimit = Countly.sharedInstance().ratings().getAutomaticStarRatingSessionLimit();

Countly.sharedInstance().ratings().clearAutomaticStarRatingSessionCount();
```

### Rating Widget

To show a rating widget that you created in Countly, pass its widget ID:

```java
Countly.sharedInstance().ratings().presentRatingWidgetWithID(widgetId, "Close", activity, new FeedbackRatingCallback() {
  @Override
  public void callback(String error) {
    if (error != null) {
      // the widget could not be shown
    }
  }
});
```

If you show your own rating UI instead, record the result for the widget manually:

```java
Countly.sharedInstance().ratings().recordRatingWidgetWithID(widgetId, 4, "user@example.com", "Great app", true);
```

The rating is a value from 1 to 5, and a value outside that range is recorded as 1 or 5. The e-mail and the comment can be `null`, and the last parameter tells whether the user agreed to be contacted. A `null` or empty widget ID throws an `IllegalStateException`.

### Feedback Widget

> [!NOTE]
> Feedback Widgets is a [Countly Enterprise](https://countly.com/enterprise) plugin.

> [!WARNING]
> If you want the SDK to never use a WebView, use the `ly.count.android:sdk-nw` artifact. That build keeps every WebView based interface disabled, so it does not display Feedback Widgets, and the configuration can not turn the behavior back on. Retrieving the list of available widgets and reporting results manually are still supported there, so you may present your own interface and report the results with the manual reporting methods described below.

It is possible to display 3 kinds of feedback widgets: [NPS](https://support.countly.com/hc/en-us/articles/4652903481753#h_01HAY62C2QB9K7CRDJ90DSDM0D) (Countly 26.01 and earlier) [NPS](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later), [Survey,](https://support.countly.com/hc/en-us/articles/4652903481753#h_01HAY62C2Q965ZDAK31TJ6QDRY) (Countly 26.01 and earlier) [Survey,](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later) and [Rating](https://support.countly.com/hc/en-us/articles/4652903481753#h_01HAY62C2R4S05V7WJC5DEVM0N) (Countly 26.01 and earlier) [Rating](https://support.countly.com/hc/en-us/articles/30535855337756) (Countly 27.0 and later).

For more detailed information about Feedback Widgets, you can refer to [here](https://support.countly.com/hc/en-us/articles/4652903481753) (Countly 26.01 and earlier) [here](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later).

> [!WARNING]
> Before any feedback widget can be shown, you need to create them in your Countly dashboard.

After you have created widgets on your dashboard, you can reach the methods to show them from the feedback interface of your Countly instance:

```java
Countly.sharedInstance().feedback()
```

You can display a random active widget for the widget type you want with one of these methods:

```java
.presentNPS(Context context)
.presentRating(Context context)
.presentSurvey(Context context)

// Example:
Countly.sharedInstance().feedback().presentNPS(this);
```

If you want to show a specific widget according to its name, ID or one of its tags then you can use these methods:

```java
.presentNPS(Context context, String nameIDorTag)
.presentRating(Context context, String nameIDorTag)
.presentSurvey(Context context, String nameIDorTag)

// Example:
Countly.sharedInstance().feedback().presentNPS(this, "/home-page");
```

If an empty nameIDorTag is provided it will show the first feedback widget by its type.

If you need to know when the widget you are showing is closed you can use these methods to provide a callback which will be called when the widget closes:

```java
.presentNPS(Context context, String nameIDorTag, FeedbackCallback devCallback)
.presentRating(Context context, String nameIDorTag, FeedbackCallback devCallback)
.presentSurvey(Context context, String nameIDorTag, FeedbackCallback devCallback)

// Example:
Countly.sharedInstance().feedback().presentNPS(this, "MyNetPromoterScore", new ModuleFeedback.FeedbackCallback() {
  @Override public void onClosed() {
    Toast.makeText(ActivityExampleFeedback.this, "The feedback widget was closed", Toast.LENGTH_LONG).show();
  }

  @Override public void onFinished(String error) {
    if (error != null) {
      Toast.makeText(ActivityExampleFeedback.this, "Encountered error while presenting the feedback widget: [" + error + "]", Toast.LENGTH_LONG).show();
    }
  }
});
```

The "devCallback" parameter has two callbacks: - "onClosed" which will be called when the feedback widget is closed - "onFinished" which will be called on some internal errors and it will direct the error via "error" parameter.

For more in-depth information on retrieving feedback widgets, understanding object structures, or presenting them yourself, please refer to the following [resource](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HABT18WTFWFNKVPJJ6G6DEM4).

To choose the widget yourself, retrieve the list of available widgets with `getAvailableFeedbackWidgets` and pass the one you want to `presentFeedbackWidget`:

```java
Countly.sharedInstance().feedback().getAvailableFeedbackWidgets(new ModuleFeedback.RetrieveFeedbackWidgets() {
  @Override
  public void onFinished(List<ModuleFeedback.CountlyFeedbackWidget> retrievedWidgets, String error) {
    if (error != null || retrievedWidgets.isEmpty()) {
      return;
    }

    ModuleFeedback.CountlyFeedbackWidget chosenWidget = retrievedWidgets.get(0);
    Countly.sharedInstance().feedback().presentFeedbackWidget(chosenWidget, context, new ModuleFeedback.FeedbackCallback() {
      @Override
      public void onClosed() {
        // the widget was closed
      }

      @Override
      public void onFinished(String error) {
        // "error" is null when there was no error
      }
    });
  }
});
```

#### Manual Reporting

There might be some cases where you might want to use the native UI or a custom UI you have created instead of our webview solution. At those times you would want to request all the information related to that widget and then report the result manually.

> [!NOTE]
> For a sample integration, have a look at our [sample app](https://github.com/Countly/countly-sdk-android/blob/master/app/src/main/java/ly/count/android/demo/ActivityExampleFeedback.java#L232) at our github repo.

Initial steps for manually reporing your widget results are same with the steps you take to display a rating widget. First you would need to retrieve the available widget list with the previously mentioned `getAvailableFeedbackWidgets` method. After that you would have a list of possible `CountlyFeedbackWidget` objects. You would pick the widget you want to display and pass that widget object to the function below as the first parameter. Secong paramater is a callback that would return the widget data as first parameter and the error as second:

```java
Countly.sharedInstance().feedback().getFeedbackWidgetData(chosenWidget, new RetrieveFeedbackWidgetData() {
  @Override 
  public void onFinished(JSONObject retrievedWidgetData, String error) {

  }
}
```

Here the retrievedWidgetData would yield to a JSON Object with all of the information you would need to present the widget by yourself.

> [!NOTE]
> For how this retrievedWidgetData would look like and in depth information on this topic please check our detailed article [here](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HABT18WT0D08H8DR2BAD77T2).

After you have collected the required information from your users with the help of the `retrievedWidgetData` you have recieved, you would then package the responses into a Map\<String, Object>, and then pass it (reportedResult) together with the widget object you picked from the retrieved widget list (widgetToReport) and the `retrievedWidgetData` to report the feedback result with the following call:

```java
//this contains the reported results
Map<String, Object> reportedResult = new HashMap<>();

//
// You would fill out the results here. That step is not displayed in this sample check the detailed documentation linked above
//

//report the results to the SDK
Countly.sharedInstance().feedback().reportFeedbackWidgetManually(widgetToReport, retrievedWidgetData, reportedResult);
```

If the user has closed the widget, you would report that by passing a "null" as the reported result.

### Consent

If consents are enabled, to use Feedback Widgets, you have to provide the 'feedback' and to use Star Rating Dialog you have to provide the 'starRating' consent for these features to work.

## User Profiles

> [!NOTE]
> User Profiles is a [Countly Enterprise](https://countly.com/enterprise) plugin and built-in [Flex](https://countly.com/flex).

User Profiles is a tool for identifying users, their devices, event timelines, and application crash information. It may contain any information you collect or that is collected automatically by the Countly SDK.

You may send user-related information to Countly and let the Countly Dashboard show and segment this data. You may also send a notification to a group of users. For more information about User Profiles, review [this documentation](https://support.countly.com/hc/en-us/articles/4403281285913)

### Setting User Properties

In the SDK, the typical workflow involves using the following methods to provide information about the current user:

```java
// Provide multiple properties at once within a map
Countly.sharedInstance().userProfile().setProperties(Map<String, Object> userProperties);

// Provide single user property as key and value
Countly.sharedInstance().userProfile().setProperty(String key, Object value);
```

These methods allow you to set predefined fields or any custom fields you wish to include. While saving User Profile data by calling `Countly.sharedInstance().userProfile().save()` is not mandatory; if required, manually saving User Profile data by that call can still be applied. Recorded User Profile data is automatically sent when:

- An event is recorded
- A session update occurs
- The device ID changes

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
| gender | String | User's gender as M for male and F for female |
| byear | int | User's year of birth as integer |

Using "" for strings or a negative number for 'byear' will effectively delete that property.

When providing properties, the following primitive data types are supported: "String," "Integer," "Double," and "Boolean." Additionally, arrays, Lists, and JSONArrays composed of these primitive types are also supported. Please note that no other data types will be recorded.

```java
// Update the user profile with multiple values
Map<String, Object> userInformation = new HashMap<>();
userInformation.put("byear", 2024);
userInformation.put("name", "Beduk");
userInformation.put("level", 56);
userInformation.put("languages", new String[] { "en", "de", "fr" });
userInformation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
userInformation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));
// Set user information
// ...

Countly.sharedInstance().userProfile().setProperties(userInformation);
Countly.sharedInstance().userProfile().save();
```

**You may use any key values to be stored and displayed on your Countly backend for custom user properties.** **Note: keys with . or $ symbols will have those symbols removed.**

### Modifying Data

Additionally, you may perform different manipulations on your custom data values, such as incrementing the current value on a server or storing an array of values under the same property.

You will find the list of available methods below:

```java
//set one custom properties
Countly.sharedInstance().userProfile().setProperty("test", "test");
//increment used value by 1
Countly.sharedInstance().userProfile().increment("used");
//increment used value by provided value
Countly.sharedInstance().userProfile().incrementBy("used", 2);
//multiply value by provided value
Countly.sharedInstance().userProfile().multiply("used", 3);
//save maximal value
Countly.sharedInstance().userProfile().saveMax("highscore", 300);
//save minimal value
Countly.sharedInstance().userProfile().saveMin("best_time",60);
//set value if it does not exist
Countly.sharedInstance().userProfile().setOnce("tag", "test");
//insert value to array of unique values
Countly.sharedInstance().userProfile().pushUnique("type", "morning");
//insert value to array which can have duplicates
Countly.sharedInstance().userProfile().push("type", "morning");
//remove value from array
Countly.sharedInstance().userProfile().pull("type", "morning");

//send provided values to server
Countly.sharedInstance().userProfile().save();
```

To drop the property changes that you made but did not save yet:

```java
Countly.sharedInstance().userProfile().clear();
```

### Orientation Tracking

Tracking of orientation changes is enabled by default. To stop recording your application's orientation changes, you need to disable it on your init object like:

```java
config.setTrackOrientationChanges(false);
```

You need to add this to all of your activities where you want to track orientation:

```java
android:configChanges="orientation|screenSize"
```

Inside of your manifest, it would look something like this:

```java
<activity
  android:name=".ActivityExample"
  android:label="@string/activity_name"
  android:configChanges="orientation|screenSize">
</activity>
```

To finish your setup for orientation tracking, you need to provide an application class to the config object via "setApplication." This will automatically catch orientation changes for all activities connected to the given application class.

Otherwise, you must set up the Android callback to "onConfigurationChanged." In those, you would have to call "Countly.sharedInstance().onConfigurationChanged(newConfig)". You may set it up similarly to this:

```java
@Override
public void onConfigurationChanged (Configuration newConfig){
  super.onConfigurationChanged(newConfig);
  Countly.sharedInstance().onConfigurationChanged(newConfig);
}
```

## Application Performance Monitoring

This SDK provides a few mechanisms for APM. To browse some of the provided functionality, check the returned interface from here:

```java
Countly.sharedInstance().apm()
```

While using APM calls, you have the ability to provide trace keys by which you can track those parameters in your dashboard. Those keys have to abide by the following regex:

```java
/^[a-zA-Z][a-zA-Z0-9_]*$/
```

In short, only Latin letters, numbers, and underscores can be used. The key can not start with an underscore or number. The key also has to be shorter than 32 characters.

### Custom Traces

Currently, you can use custom traces to record the duration of application processes. At the end of them, you can also provide any additionally gathered data.

The trace key uniquely identifies the thing you are tracking and the same name will be shown in the dashboard. The SDK does not support tracking multiple events with the same key.

To start a custom trace, use:

```java
Countly.sharedInstance().apm().startTrace(String traceKey);
```

To end a custom trace, use:

```java
Map<String, Integer> customMetric = new HashMap();
customMetric.put("ABC", 1233);
customMetric.put("C44C", 1337);

Countly.sharedInstance().apm().endTrace(String traceKey, customMetric);
```

The provided Map of integer values that will be added to that trace in the dashboard.

To cancel a started trace without recording it, or to cancel all started traces:

```java
Countly.sharedInstance().apm().cancelTrace("Some_trace_key");
Countly.sharedInstance().apm().cancelAllTraces();
```

### Network Traces

You can use the APM to track your requests.

Call this just before making your network request:

```java
Countly.sharedInstance().apm().startNetworkRequest(String networkTraceKey, String uniqueId);
```

`NetworkTraceKey` would be a unique identifier of the API endpoint you are targeting. `UniqueId` is an identifier for requests for a specific traceKey. In case you have overlapping network requests, you would have a unique id for each of the requests. `NetworkTraceKey` and `UniqueId` are used as a pair to uniquely identify the request you are making.

Call this after your network request is done:

```java
Countly.sharedInstance().apm().endNetworkRequest(String networkTraceKey, String uniqueId, int responseCode, int requestPayloadSize, int responsePayloadSize);
```

You would provide the same `NetworkTraceKey` and `UniqueId` as starting the request and then also provided the received response code, sent payload size in bytes, and received payload size in bytes.

If you measure the request yourself, record the whole network trace with one call, giving the start and end timestamps in milliseconds:

```java
Countly.sharedInstance().apm().recordNetworkTrace("api/endpoint.com", 200, 450, 1200, requestStartTimestampMs, requestEndTimestampMs);
```

The parameters are the trace key, the response code, the request and response payload sizes in bytes, and the start and end timestamps.

### Automatic Device Traces

Currently, the Android SDK provides 3 automatic traces:

- App start time
- App time in the background
- App time in foreground

To record app start time you need to implement 2 things.

First, you must enable this feature in config on init:

```java
config.apm.enableAppStartTimeTracking()
```

Second, you must initialize countly in your apps Application onStart callback.

If you do this, you will get the correct on start times.

By default, the app counts as loaded when its first activity starts. If your app finishes loading later, enable the manual trigger and report that moment yourself:

```java
config.apm.enableAppStartTimeTracking();
config.apm.enableManualAppLoadedTrigger();

// when your app has finished loading
Countly.sharedInstance().apm().setAppIsLoaded();
```

If your app starts before the SDK can measure it, you can give the app start timestamp in milliseconds yourself:

```java
config.apm.setAppStartTimestampOverride(appStartTimestampMs);
```

### App Time in Background / Foreground

Countly will record the time your users spend in the foreground and background. For this to work, your users need to be given any consent and enable foreground/background tracking. You also need to provide your Application class to your config object with "setApplication" during init. Enable this feature on init:

```java
config.apm.enableForegroundBackgroundTracking()
```

## User Consent

In an effort to comply with GDPR Countly provides ways to toggle different Countly features on/off depending on the given consent.

More information about GDPR can be found [here](https://medium.com/countly/countly-the-gdpr-how-worlds-leading-mobile-and-web-analytics-platform-can-help-organizations-5015042fab27).

### Setup During Init

The requirement for consent is disabled by default. To enable it, you will have to call `setRequiresConsent` with `true` before initializing Countly.

```java
CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.setRequiresConsent(true);
Countly.sharedInstance().init(config);
```

By default, no consent is given. That means that if no consent is enabled, Countly will not work and no network requests related to its features will be sent. When the consent status of a feature is changed, that change will be sent to the Countly server.
With below calls, consents for features will be given while initializing the SDK.

```java
// give all consents for all features
config.giveAllConsents()

// give consents for the features which specified below
config.setConsentEnabled(String[] featureNames)
```

For all features, except `push`, consent is not persistent and will have to be set each time before Countly init. Therefore, the storage and persistence of the given consent falls on the SDK integrator.

Consent for features may be given and revoked at any time, but if it is given after Countly init, some features may only work in part.

If consent is removed, but the appropriate function can't be called before the app closes, it should be done upon the next app start, so that any relevant server-side features may be disabled (such as the reverse geo IP for location).

Feature names in the Android SDK are stored as static fields in the class called `CountlyFeatureNames`.

The current features are:

* `sessions` - tracking when, how often and how long users use your app.

*`events` - allow sending events to the server.

* `views` - allow the tracking of which views user visits.

*`location` - allow the sending of location information.

* `crashes` - allow the tracking of crashes, exceptions, and errors.

*`attribution` - allow tracking of which campaign did the user come from.

* `users` - allow the collecting/providing of user information, including custom properties.

*`push` - allow push notifications.

* `starRating` - allow their rating and feedback to be sent.

*`apm` - allow usage of APM features and collection of APM related. data

* `feedback` - allow to show the survey and nps feedback widgets.

* `remoteConfig` - allow to download remote config values from your server.

* `content` - allow to enter content zone to receive contents from the server.

* `metrics` - allow to send manual metrics data

### Changing Consent

There are 4 ways of changing feature consent:

- `giveConsentAll`/`removeConsentAll`

```java
// give consent for all features
Countly.sharedInstance().consent().giveConsentAll()

// remove consent for all features
Countly.sharedInstance().consent().removeConsentAll()
```

- `giveConsent`/`removeConsent` - gives or removes consent to a specific feature.

```java
// give consent to "sessions" feature
Countly.sharedInstance().consent().giveConsent(new String[]{Countly.CountlyFeatureNames.sessions});

// remove consent from "sessions" feature
Countly.sharedInstance().consent().removeConsent(new String[]{Countly.CountlyFeatureNames.sessions});
```

- `setConsent` - set consent to a specific (true/false) value

```java
// give consent to "sessions" feature
Countly.sharedInstance().consent().setConsent(new String[]{Countly.CountlyFeatureNames.sessions}, true);

// remove consent from "sessions" feature
Countly.sharedInstance().consent().setConsent(new String[]{Countly.CountlyFeatureNames.sessions}, false);
```

- `setConsentFeatureGroup` - set consent for a feature group to a specific (true/false) value

```java
// prepare features that should be added to the group
// features groups need to be created before setting consent for them, see below
String[] groupFeatures = new String[]{ Countly.CountlyFeatureNames.sessions, Countly.CountlyFeatureNames.location };

String groupName = "featureGroup1";

// give consent to "sessions" and "location" feature with a single consent group call
Countly.sharedInstance().consent().setConsentFeatureGroup(groupName, true);

// remove consent from "sessions" and "location" feature with a single consent group call
Countly.sharedInstance().consent().setConsentFeatureGroup(groupName, false);
```

To check whether a feature has consent:

```java
boolean eventsAllowed = Countly.sharedInstance().consent().getConsent(Countly.CountlyFeatureNames.events);
```

To print the consent state of every feature to the SDK log, for example while debugging (logging must be enabled):

```java
Countly.sharedInstance().consent().checkAllConsent();
```

### Feature Groups

Features may be put into groups. By doing this, you may give/remove consent to multiple features in the same call. They may be created using `createFeatureGroup`. Those groups are not persistent and must be created on every restart.

```java
// prepare features that should be added to the group
String[] groupFeatures = new String[]{ Countly.CountlyFeatureNames.sessions, Countly.CountlyFeatureNames.location };

// create the feature group
Countly.sharedInstance().consent().createFeatureGroup("groupName", groupFeatures);
```

## Security and Privacy

### Parameter Tamper Protection

You may set the optional `salt` to be used for calculating the checksum of requested data which will be sent with each request, using the `&checksum` field. You will need to set exactly the same `salt` on the Countly server. If the `salt` on the Countly server is set, all requests would be checked for the validity of the `&checksum` field before being processed.

```java
CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.setParameterTamperingProtectionSalt("salt");
Countly.sharedInstance().init(config);
```

### SSL Certificate Pinning

Public key and certificate pinning are techniques that improve communication security by eliminating the threat of [man-in-the-middle attack (MiM)](https://en.wikipedia.org/wiki/Man-in-the-middle_attack) in SSL connections.

When you supply a list of acceptable SSL certificates to Countly SDK with either `countlyConfig.enablePublicKeyPinning()` or `countlyConfig.enableCertificatePinning()`, it will ensure that connection is made with one of the public keys specified or one of the certificates specified respectively. Using whole certificate pinning is somewhat safer, but using public key pinning is preferred since certificates can be rotated and do expire while public keys don't (assuming you don't change your CA).

Pinning is done during init through the CountlyConfig object.

For more information on how to acquire the public key or the certificate, have a look [here](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HDNHXZ2Y30VG0D1TKCYPHJXT).

Here is an example of public key pinning for a example server.

```java
//sample certificate for the countly try server
String[] certificates = new String[] {
  "MIIGnjCCBYagAwIBAgIRAN73cVA7Y1nD+S8rToAqBpQwDQYJKoZIhvcNAQELBQAwgY8xCzAJ"
    + "BgNVBAYTAkdCMRswGQYDVQQIExJHcmVhdGVyIE1hbmNoZXN0ZXIxEDAOBgNVBAcTB1"
    + "NhbGZvcmQxGDAWBgNVBAoTD1NlY3RpZ28gTGltaXRlZDE3MDUGA1UEAxMuU2VjdGln"
    + "byBSU0EgRG9tYWluIFZhbGlkYXRpb24gU2VjdXJlIFNlcnZlciBDQTAeFw0yMDA2MD"
    + "EwMDAwMDBaFw0yMjA5MDMwMDAwMDBaMBUxEzARBgNVBAMMCiouY291bnQubHkwggEi"
    + "MA0GCSqGSIb3DQEBAQUAA4IBDwAwggEKAoIBAQCl9zmATVRwrGRtRQJcmBmA+zc/ZL"
    + "io3YfkwXO2w8u9lnw60J4JpPNn9OnGcxdM+sqbXKU3jTdjY4j3yaA6NlWibq2jU2x6"
    + "HT2sS+I5gFFE/6tO53WqjoMk48i3FkyoJDittwtQrVaRGcP8RjJH0pfXaP+JLrLAgg"
    + "HuW3tCFqYzkWi3uLGVjQbSIRNiXsM3FI0UMEa/x1I3U4hLjMjH28KagZbZLWnHOvks"
    + "AvGLg3xQkS+GSQ+6ARZ2/bGh5O9q4hCCCk0/PpwAXmrOnWtwrNuwHcCDOvuB22JxLd"
    + "t8jQDYrjwtJIvq4Yut8FQPv/75SKoETWWHyxe0x5NsB34UwA/BAgMBAAGjggNsMIID"
    + "aDAfBgNVHSMEGDAWgBSNjF7EVK2K4Xfpm/mbBeG4AY1h4TAdBgNVHQ4EFgQU8uf/ND"
    + "Rt8cu+AwARVIGXPMfxGbQwDgYDVR0PAQH/BAQDAgWgMAwGA1UdEwEB/wQCMAAwHQYD"
    + "VR0lBBYwFAYIKwYBBQUHAwEGCCsGAQUFBwMCMEkGA1UdIARCMEAwNAYLKwYBBAGyMQ"
    + "ECAgcwJTAjBggrBgEFBQcCARYXaHR0cHM6Ly9zZWN0aWdvLmNvbS9DUFMwCAYGZ4EM"
    + "AQIBMIGEBggrBgEFBQcBAQR4MHYwTwYIKwYBBQUHMAKGQ2h0dHA6Ly9jcnQuc2VjdG"
    + "lnby5jb20vU2VjdGlnb1JTQURvbWFpblZhbGlkYXRpb25TZWN1cmVTZXJ2ZXJDQS5j"
    + "cnQwIwYIKwYBBQUHMAGGF2h0dHA6Ly9vY3NwLnNlY3RpZ28uY29tMB8GA1UdEQQYMB"
    + "aCCiouY291bnQubHmCCGNvdW50Lmx5MIIB9AYKKwYBBAHWeQIEAgSCAeQEggHgAd4A"
    + "dQBGpVXrdfqRIDC1oolp9PN9ESxBdL79SbiFq/L8cP5tRwAAAXJwTJ0kAAAEAwBGME"
    + "QCIEErTN/aGJ8LV9brGklKeGAXMg1EN/FUxXDu13kNfXhcAiBrKMYe+W4flPyuLNm5"
    + "jp6FJwtUTZPNpZ+TmM40dRdwjQB0AN+lXqtogk8fbK3uuF9OPlrqzaISpGpejjsSwC"
    + "BEXCpzAAABcnBMncsAAAQDAEUwQwIfEYSpsSDtKpmj9ZmRWsx73G622N74v09JDjzP"
    + "bkg9RQIgUelIqSwqu69JanH7losrqTTsjwNv+3QJBNJ6GxJKkh0AdgBvU3asMfAxGd"
    + "iZAKRRFf93FRwR2QLBACkGjbIImjfZEwAAAXJwTJ0YAAAEAwBHMEUCIQCMBaaQAoua"
    + "97R+z2zONMUq1XsDP5aoAiutZG4XxuQ6wAIgW1p6XS3az4CCqjwbDKxL9qEnw8fWd+"
    + "yLx2skviSsTS0AdwApeb7wnjk5IfBWc59jpXflvld9nGAK+PlNXSZcJV3HhAAAAXJw"
    + "TJ1PAAAEAwBIMEYCIQDg1YFbJPPKDIyrFZJ9rtrUklkh2k/wpgwjDuIp7tPtOgIhAL"
    + "dZl9s/qISsFm2E64ruYbdE4HKR1ZJ0zbIXOZcds7XXMA0GCSqGSIb3DQEBCwUAA4IB"
    + "AQB2Ar1h2X/S4qsVlw0gEbXO//6Rj8mTB4BFW6c5r84n0vTwvA78h003eX00y0ymxO"
    + "i5hkqB8gd1IUSWP1R1ijYtBVPdFi+SsMjUsB5NKquQNlWpo0GlFjRlcXnDC6R6toN2"
    + "QixJb47VM40Vmn2g0ZuMGfy1XoQKvIyRosT92jGm1YcF+nLEHBDr+89apZ8sUpFfWo"
    + "AnCom+8sBGwje6zP10eBbprHyzM8snvdwo/QNLAzLcvVNKP+Sr4H7HKzec3g1+THI0"
    + "M72TzoguJcOZQEI6Pd+FIP5Xad53rq4jCtRGwYrsieH49a3orBnkkJvUKni+mtkxMb"
    + "PTJ7eeMmX9g/0h"
};

CountlyConfig countlyConfig = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
countlyConfig.enablePublicKeyPinning(certificates);
Countly.sharedInstance().init(countlyConfig);
```

In case you get a `CertificateException` with `"Public keys didn't pass checks"` that means the certificate or public key for the reached server did not match to any one of the provided ones. Usually, it means that your provided certificate is wrong.

In case you still have issues, have a look [here](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HDNJK8PAE5GEQWRFDS4KD6S6).

### Custom SSL Socket Factory

If your app must route the SDK's traffic through your own TLS provider, for example a FIPS 140-3 validated cryptographic module, or must enforce a specific TLS protocol version or cipher suite, you can provide your own `SSLSocketFactory` during initialization. The SDK then uses it for all of its HTTPS requests, which covers session, event, remote config, feedback, rating, content availability, health check, and preflight requests.

```java
SSLSocketFactory sslSocketFactory = myTlsProvider.createSocketFactory();

CountlyConfig countlyConfig = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
countlyConfig.setCustomSSLSocketFactory(sslSocketFactory);
Countly.sharedInstance().init(countlyConfig);
```

Protocol and cipher suite restrictions must be applied inside the factory you supply, for example by wrapping it and calling `setEnabledProtocols` and `setEnabledCipherSuites` on every socket it creates, or through `SSLParameters`. The SDK applies the factory as it is. Passing a null value leaves the default behavior unchanged.

The following limits apply:

- The factory is used only for `https://` server URLs. It has no effect on a plain `http://` server URL.
- It takes precedence over public key and certificate pinning. When you provide both, the SDK uses your factory and does not apply its built-in pinning trust manager, so add pinning to your own factory if you need it.
- It does not cover the WebView that renders content, Feedback Widgets, and rating widgets, because the Android WebView uses its own network stack. It also does not cover push notification image downloads.

### UI and Intent Security

The SDK opens links and shows WebView-based UI for several features. The following configuration options let you harden and, where needed, disable this behavior. Each option is documented in full in its feature section:

- **Additional push intent redirection checks** - enable `CountlyConfigPush.enableAdditionalIntentRedirectionChecks()` so a notification action is only dispatched when the intent's target package and class are allow-listed. See [Additional Intent Redirection checks](#additional-intent-redirection-checks).
- **Allowed intent schemes** - restrict which URI schemes links may open through `ACTION_VIEW`. Available for push notifications ([Push Notifications](#additional-intent-redirection-checks), `CountlyConfigPush.setAllowedIntentSchemes(List)`) and for content and Feedback Widget overlays ([Content Deep Links](#deep-links), `content.setAllowedIntentSchemes(List)`). When left empty, any scheme except the known-dangerous ones ("file", "content", "javascript", "jar") is allowed.
- **Disabling WebView-based UI** - call `config.disableWebView()` to stop the SDK from ever creating or showing a WebView, covering the Content overlay, Feedback Widgets, and the rating popup. See [Display Options](#display-options).
- **Disabling console logging in production** - call `config.disableSDKLoggingInProduction()` to keep the SDK's logcat output disabled in non-debuggable builds, even when logging is enabled. See [SDK Logging](#sdk-logging).
- **Handling content links in your app** - provide `content.setContentUrlHandler(ContentUrlHandler)` so your app routes links opened from the content and Feedback Widget web view instead of the SDK handing them to an `ACTION_VIEW` intent. See [Handling Links in Your App](#handling-links-in-your-app).

#### Recommended Security Settings

If you want the recommended hardening without setting each option by hand, you can apply it in a single call. On the main config object, this disables all WebView-based UI and keeps console logging off in production, non-debuggable builds:

```java
countlyConfig.enableRecommendedSecuritySettings();
```

Use this only when your app does not use the SDK's Content, Feedback Widget, or rating widget UI, because the call disables that UI. If your app does use it, set the individual options you need instead.

Push notifications have their own call, which enables the additional intent redirection checks and allow-lists the activity classes your notifications may open:

```java
List<String> allowedClassNames = new ArrayList<>();
allowedClassNames.add("ly.count.android.demo.MainActivity");

CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this)
  .enableRecommendedSecuritySettings(allowedClassNames);
CountlyPush.init(countlyConfigPush);
```

> [!WARNING]
> Provide every activity your notifications may open, using fully qualified class names. When the list is empty, every matching notification click is rejected.

### Using Proguard

The Countly Android SDK does not require specific proguard exclusions and can be fully obfuscated.

If you are using the Huawei Push Kit for Push Notifications, make sure to add these recommended proguard rules

```java
-ignorewarnings
-keepattributes *Annotation*
-keepattributes Exceptions
-keepattributes InnerClasses
-keepattributes Signature
-keepattributes SourceFile,LineNumberTable
-keep class com.huawei.hianalytics.**{*;}
-keep class com.huawei.updatesdk.**{*;}
-keep class com.huawei.hms.**{*;}
```

For the most up-to-date Huawei Push Kit proguard rules recommendations, have a look [here](https://developer.huawei.com/consumer/en/doc/HMSCore-Guides/android-config-obfuscation-scripts-0000001050176973).

More info about proguard, obfuscation, and code shrinking can be found [here](https://developer.android.com/studio/build/shrink-code#keep-code).

## SDK Footprint and Performance

The SDK is a guest in your app, so we measure what it costs your app on every change we make to it. This section lists what it adds to an app and how we keep those numbers small.

### What the SDK Adds to Your App

We build a minimal app twice: once with the SDK started in `Application.onCreate`, with automatic sessions, view tracking, and crash reporting, and once without the SDK at all. The difference between the two is what the SDK costs an app.

| What | Cost | How it is measured |
|---|---|---|
| App size | About 97 kB | Release build with R8 shrinking, the APK with the SDK compared with the APK without it |
| Memory | About 0.6 MB of heap | Heap size right after the first cold start, on an emulator (API level 33) |
| Main thread at init | About 4 ms | Time `init` takes on the main thread during a cold start, on an emulator (API level 33) |
| Cold start time | No measurable difference | Time to the first frame, cold starts interleaved with the app without the SDK, on an emulator (API level 33) |
| Native crash reporting | About 0.9 MB to 1.4 MB per ABI | Only if you add the optional `sdk-native` module; Google Play delivers one ABI to each device |

Emulator numbers show the difference the SDK makes, not the exact numbers of a given phone. The size numbers are exact and do not depend on the device.

### How We Keep It Small

Every change to the SDK goes through these checks:

- **Size:** before the change is merged, the size of the library and of its native libraries is compared with the previous version, and a change that grows it by more than 2% needs an explicit approval.
- **Work:** for fixed scenarios (a session, views, a crash, consent changes, and device ID changes), the number of storage writes, the bytes written, and the requests and bytes queued must stay exactly the same unless the change is deliberate.
- **Call cost:** the time and memory that `init`, `recordEvent`, view tracking, saving a user profile, adding a request to a full queue, sending the stored requests, and one tick of the SDK timer take are compared with the previous version on the same device.
- **Leaks:** the whole test suite runs with a leak detector, and any Activity or View the SDK keeps after it is gone fails the check.
- **App impact:** after the change is merged, cold starts, cold starts with a full request queue after a long time offline, memory, and frame times while moving between screens are measured with and without the SDK.

The SDK also keeps its own work off your app's way: it sends requests from a background thread, batches events into requests, can compress requests when you enable `enableRequestCompression` and your server supports it, and wakes up once a minute by default to send what is queued.

### Measuring the SDK in Your App

To see what the SDK costs in your own app, you can wrap its initialization in a trace section and look at it with the Android Studio profiler or a Macrobenchmark test:

```java
Trace.beginSection("Countly.init");
try {
    Countly.sharedInstance().init(config);
} finally {
    Trace.endSection();
}
```

To compare startup and memory with and without the SDK, build your app once without the SDK and measure both builds the same way, on the same device.

## Other Features and Notes

### SDK Config Parameters Explained

These are the methods that lets you set values in your Countly config object:

- **setContext(Context context)** - Mandatory. Sets Android context.
- **setServerURL(String serverURL)** - Mandatory. Sets the URL of the Countly server to submit data to.
- **setAppKey(String appKey)** - Mandatory. Sets the app key for the application being tracked.
- **setDeviceId(String deviceID)** - Sets the unique ID for the device the app is running on. Null means that Countly will use the random UUID generation method.
- **setStarRatingSessionLimit(int starRatingLimit)** - Sets the limit after how many sessions the automatic star rating dialog is shown.
- **setStarRatingCallback(StarRatingCallback starRatingCallback)** - Sets the callback function that will be called from the automatic star rating dialog.
- **setStarRatingTextTitle(String starRatingTextTitle)** - Sets the title text for the star rating dialogs.
- **setStarRatingTextMessage(String starRatingTextMessage)** - Sets the message text for the star rating dialogs.
- **setStarRatingTextDismiss(String starRatingTextDismiss)** - Sets the dismiss button text for the star rating dialogs.
- **setLoggingEnabled(boolean enabled)** - Enables or disables internal debugging logs.
- **crashes.enableCrashReporting()** - Enables uncaught crash reporting.
- **setGlobalViewSegmentation(Map\<String, Object> segmentation)** - Sets the global view segmentation to be added all views.
- **setAutomaticViewTrackingExclusions(Class[] exceptions)** - Sets activities to be excluded from automatic view tracking.
- **addCustomNetworkRequestHeaders(Map\<String, String> customHeaderValues)** - Adds custom header key/value pairs to each request.
- **setPushIntentAddMetadata(boolean enable)** - Enables or disables adding metadata to push intents.
- **setRequiresConsent(boolean shouldRequireConsent)** - Set if consent should be required.
- **setConsentEnabled(String[] featureNames)** - Sets which features are enabled in case consent is required.
- **setHttpPostForced(boolean isForced)** - Set the override for forcing to use HTTP POST for all connections to the server.
- **enableTemporaryDeviceIdMode()** - Enable temporary device ID mode.
- **setParameterTamperingProtectionSalt(String salt)** - Set parameter tampering protection salt.
- **setTrackOrientationChanges(boolean shouldTrackOrientation)** - Set track orientation changes.
- **enablePublicKeyPinning()** - Allows public key pinning by providing a list of SSL certificates.
- **enableCertificatePinning()** - Allows certificate pinning by providing a list of SSL certificates.
- **setShouldIgnoreAppCrawlers()** - Specifies if the Countly SDK should ignore app crawlers.
- **setAppCrawlerNames()** - Specifies the names of app crawlers to be ignored.
- **setEventQueueSizeToSend()** - Sets the threshold for event grouping.
- **enableManualSessionControl()** - Enables manual session control.
- **setUpdateSessionTimerDelay(int delay)** - Sets the interval for the automatic session update calls (min value 1 sec, max value 10 min).
- **setIfStarRatingDialogIsCancellable(boolean isCancellable)** - Sets if the star rating dialog is cancellable.
- **setIfStarRatingShownAutomatically(boolean isShownAutomatically)** - Sets if the star rating should be shown automatically.
- **setStarRatingDisableAskingForEachAppVersion(boolean disableAsking)** - Sets if the star rating is shown only once per app lifetime.
- **setApplication(Application application)** - Sets the link to the application class.
- **apm.enableAppStartTimeTracking()** - Enables the recording of the app start time.
- **setDisableLocation()** - Disables location tracking.
- **setLocation(String country_code, String city, String gpsCoordinates, String ipAddress)** - Sets location parameters.
- **setMetricOverride(Map\<String, String> providedMetricOverride)** - Sets the metrics you want to override or additional custom metrics you want to provide. For more information on this, check [here](#custom-metrics).
- **apm.setAppStartTimestampOverride(long appStartTimestampOverride)** - Overrides the app start timestamp.
- **apm.enableManualAppLoadedTrigger()** - Enables manual trigger of the moment when the app has finished loading.
- **apm.enableForegroundBackgroundTracking()** - Enables automatic control of triggers.
- **setLogListener(ModuleLog.LogCallback logCallback)** - Adds a log callback that duplicates all logs done by the SDK.
- **setMaxRequestQueueSize(int newMaxSize)** - Sets the new maximum size for the request queue.
- **setDirectAttribution(String campaignType, String campaignData)** - Reports direct user attribution.
- **setIndirectAttribution(Map\<String, String> attributionValues)** - Reports indirect user attribution.
- **disableGradualRequestCleaner()** - When enabled, all overflowing requests are removed at once instead of in batches.
- **setUserProperties(Map\<String, Object> userProperties)** - Provides user properties that would be sent as soon as possible.
- **setUseSerialExecutor(boolean useSerial)** - to select immediate requests' executor type.
- **setWebviewDisplayOption(WebViewDisplayOption)** - to control how Content and Feedback Widgets are displayed.

  - **IMMERSIVE** (default): Full-screen display (except cutouts).
  - **SAFE_AREA**: Omits status bar, navigation bar and cutouts when displaying WebView.
- **enableExplicitStorageMode()** - If this mode is enabled then the SDK not write the request and event queues to disk until the explicit write signal is given.
- **setRequestTimeoutDuration(int requestTimeoutDuration)** - Set the request's timeout duration in seconds. Mininum is 1 second, default is 30 seconds.
- **disableStoringDefaultPushConsent()** - Disable storing the default push consent on initialization. By default, if consent is required and push consent is not set, the SDK was storing push consent as false on initialization.
- **disableViewRestartForManualRecording()** - To disable auto close/restart behavior of manual views on app background/foreground actions.
- **disableSDKLoggingInProduction()** - Keeps the SDK's console (logcat) logging disabled in production (non-debuggable) builds, even when logging is enabled. Does not affect a registered log listener.
- **disableWebView()** - Disables all WebView-based UI in the SDK (Content overlay, Feedback Widgets, and the rating popup). WebView UI is enabled by default.
- **content.setAllowedIntentSchemes(List\<String> allowedIntentSchemes)** - Restricts which URI schemes content and Feedback Widget overlay links may open. Empty (the default) allows any scheme except the known-dangerous ones.
- **setCustomSSLSocketFactory(SSLSocketFactory sslSocketFactory)** - Provides a custom `SSLSocketFactory` that the SDK uses for all of its HTTPS requests. Takes precedence over public key and certificate pinning. For more information on this, check [here](#custom-ssl-socket-factory).
- **enableRecommendedSecuritySettings()** - Applies the recommended security hardening in a single call: disables all WebView-based UI and keeps console logging off in production, non-debuggable builds. For more information on this, check [here](#recommended-security-settings).
- **content.setContentUrlHandler(ContentUrlHandler contentUrlHandler)** - Provides a handler that is called when a link is opened from the content or Feedback Widget web view, so your app can route it instead of the SDK opening it. For more information on this, check [here](#handling-links-in-your-app).
- **enableClearStoredDeviceId()** - Clears the device ID stored by a previous run during initialization, so the SDK uses the device ID given in the config or generates a new one. Meant for development and testing. For more information on this, check [here](#clearing-the-stored-device-id).
- **disableHealthCheck()** - Disables the health check request that the SDK sends once per initialization. For more information on this, check [here](#health-check).
- **setMetricProvider(MetricProvider metricProvider)** - Provides your own values for individual device metrics. For more information on this, check [here](#custom-metrics).
- **enableRequestCompression()** - Sends request bodies gzip-compressed to servers that accept them. For more information on this, see Request Compression.
- **content.disableAutoContentTriggers()** - Stops the SDK from asking for the content of a journey or a campaign right after the action that starts it. For more information on this, see Content Triggers.

### Example Integrations

[app](https://github.com/Countly/countly-sdk-android/tree/master/app) module is an example integration that is written in Java. It covers most of the functionalities.

[app-kotlin](https://github.com/Countly/countly-sdk-android/tree/master/app-kotlin) module is an example integration that is written in Kotlin.

[app-native](https://github.com/Countly/countly-sdk-android/tree/master/app-native) module is an example demonstration of native crash reporting in Java.

### Setting Event Queue Threshold

Events get grouped together and are sent either every minute or after the unsent event count reaches a threshold. By default it is 100. If you would like to change this, call:

```java
config.setEventQueueSizeToSend(6);
```

### Setting Maximum Request Queue Size

When you initialize Countly, you can specify a value for the setMaxRequestQueueSize flag. This flag limits the number of requests that can be stored in the request queue when the Countly server is unavailable or experiencing connection problems.

If the server is down, requests sent to it will be queued on the device. If the number of queued requests becomes excessive, it can cause problems with delivering the requests to the server, and can also take up valuable storage space on the device. To prevent this from happening, the setMaxRequestQueueSize flag limits the number of requests that can be stored in the queue.

If the number of requests in the queue reaches the setMaxRequestQueueSize limit, the oldest requests in the queue will be dropped, and the newest requests will take their place. This ensures that the queue doesn't become too large, and that the most recent requests are prioritized for delivery.

If you do not specify a value for the setMaxRequestQueueSize flag, the default setting of 1,000 will be used.

```java
config.setMaxRequestQueueSize(5000);
```

### Checking If the SDK Has Been Initialized

In case you would like to check if init has been called, you may use the following function:

```java
Countly.sharedInstance().isInitialized();
```

### SDK Internal Limits

Countly SDKs have internal limits to prevent users from unintentionally sending large amounts of data to the server. If these limits are exceeded, the data will be truncated to keep it within the limit. You can check the exact parameters these limits affect from [here](https://support.countly.com/hc/en-us/articles/9290669873305#sdk_internal_limits).

#### Key Length

Limits the maximum size of all user set keys (default: 128 chars):

```java
CountlyConfig config = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.sdkInternalLimits.setMaxKeyLength(32);
```

#### Value Size

Limits the size of all user-set string segmentation (or their equivalent) values (default: 256 chars):

```java
CountlyConfig config = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.sdkInternalLimits.setMaxValueSize(128);
```

#### Picture URL Length

Limits the size of the user profile picture URL or path, which the value size limit does not cover because a picture URL is usually longer than other values (default: 4096 chars):

```java
CountlyConfig config = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.sdkInternalLimits.setMaxValueSizePicture(2048);
```

#### Segmentation Values

Limits the amount of user-set segmentation key-value pairs (default: 100 entries):

```java
CountlyConfig config = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.sdkInternalLimits.setMaxSegmentationValues(50);
```

#### Breadcrumb Count

Limits the amount of user-set breadcrumbs that can be recorded (default: 100 entries, exceeding this deletes the oldest one):

```java
CountlyConfig config = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.sdkInternalLimits.setMaxBreadcrumbCount(50);
```

#### Stack Trace Lines Per Thread

Limits the stack trace lines that would be recorded per thread (default: 30 lines):

```java
CountlyConfig config = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.sdkInternalLimits.setMaxStackTraceLinesPerThread(10);
```

#### Stack Trace Line Length

Limits the characters that are allowed per stack trace line (default: 200 chars):

```java
CountlyConfig config = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.sdkInternalLimits.setMaxStackTraceLineLength(100);
```

### Attribution

This feature is available for the [Countly Enterprise](https://countly.com/enterprise), but currently server side support for this is limited.

To report install attribution, you would perform the following request:

```java
Countly.sharedInstance().attribution().recordDirectAttribution("countly", "{'cid':'campaign_id', 'cuid':'campaign_user_id'}");
```

For information on how to get these install attribution values, we recommend looking into ["InstallReferrerClient".](https://developer.android.com/reference/com/android/installreferrer/api/InstallReferrerClient)

If you would want to record the advertising ID of the user, you would execute the following code with the retrieved value:

```java
Map<String, String> attributionValues = new HashMap<>();
attributionValues.put(AttributionIndirectKey.AdvertisingID, "valid_advertising_id_value");
Countly.sharedInstance().attribution().recordIndirectAttribution(attributionValues);
```

### Forcing HTTP POST

If the data sent to the server is short enough, the SDK will use HTTP GET requests. To override that behavior so that HTTP POST requests are used in all cases, you will need to set "setHttpPostForced" flag as true in your init config.

```java
// enable it at your init config
CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
config.setHttpPostForced(true);

// or set it to false
config.setHttpPostForced(false);
```

To check whether HTTP POST is forced:

```java
boolean postForced = Countly.sharedInstance().requestQueue().isHttpPostForced();
```

### Request Compression

From version 26.8.1, the SDK can send request bodies gzip-compressed, so that devices upload less data. Compression is off by default. To turn it on:

```java
config.enableRequestCompression();
```

The SDK compresses requests only after the SDK behavior settings answer of your server says that the server accepts compressed requests. Countly 27.0.1 and later do. Older servers keep getting plain requests, so you can turn compression on before you upgrade your server. Because the permission comes with the SDK behavior settings, compression needs the settings updates to be on.

The SDK compresses only the bodies of HTTP POST requests from 1 KB to 1 MB, and only when the compressed body is smaller. It sends requests of 2,048 characters or more and crash reports with HTTP POST, or every request when you force HTTP POST. Requests that upload a profile picture are never compressed.

If the server, or a proxy in front of it, does not accept a compressed request, the SDK sends plain requests until the next SDK behavior settings answer allows compression again.

### Custom HTTP Header Values

In case you would like to add custom header key/value pairs to each request sent to the Countly server, you may make the following call:

```java
HashMap<String, String> customHeaderValues = new HashMap<>();
customHeaderValues.put("foo", "bar");

config.addCustomNetworkRequestHeaders(customHeaderValues);
// or after init
Countly.sharedInstance().requestQueue().addCustomNetworkRequestHeaders(customHeaderValues)
```

The provided values will override any previously stored value pairs. In case you would like to erase any previously stored pairs, provide `null`.

The SDK copies the headers given in the config during initialization, so later changes to that map are not picked up. To add or override headers after initialization, use `requestQueue().addCustomNetworkRequestHeaders`. It ignores a `null` or empty map, and it cannot remove a header.

### Custom Metrics

During some specific circumstances, like beginning a session or requesting remote config, the SDK is sending device metrics.

It is possible for you to either override the sent metrics (like the application version for some specific variant) or provide either your own custom metrics. If you are providing your own custom metrics, you would need your own custom plugin server-side which would interpret it appropriately. If there is no plugin to handle those custom values, they will be ignored. You can set these custom metrics while initializing the Countly SDK.

```java
//provide custom metric values
CountlyConfig config = ... // configuration related to implementation

Map<String, String> metricOverride = new HashMap<>();
metricOverride.put("SomeKey", "123");
metricOverride.put("_app_version", "custom_version-123");

config.setMetricOverride(metricOverride);
```

For more information on the specific metric keys used by Countly, check [here](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HABT18WWYQ2QYPZY3GHZBA9B).

To replace individual device metrics with your own values, provide a custom metric provider. Only the methods you override replace the SDK's values, and a method that returns `null` falls back to the SDK's own value:

```java
config.setMetricProvider(new MetricProvider() {
  @Override
  public String getAppVersion(Context context) {
    return "1.2.3-custom";
  }
});
```

### Log Listener

Android SDK lets you handle its internal logs by allowing you to provide a callback to listen to its log output. This callback must be put inside the Countly config object with the help of the `setLogListener()` method. This callback should return two parameters: first, the String log message, and second, the log level enum. Using these two pieces of information, you should be able to do anything you see fit with these logs.

An example usage:

```java
 CountlyConfig config = (new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL))
  .setLoggingEnabled(true)
  .setLogListener(new ModuleLog.LogCallback() {
    @Override public void LogHappened(String logMessage, ModuleLog.LogLevel logLevel) {
      // do something according to the log level
      switch (logLevel) {
        case Verbose:
          // do something
          break;
        case Debug:
          // do something
          break;
        case Info:
          // do something
          break;
        case Warning:
          // do something
          break;
        case Error:
          // do something
          break;
      }
    }
  });
```

### Ignoring App Crawlers

Sometimes server data might be polluted with app crawlers which are not real users, and you would like to ignore them. Starting from the 17.05 release, it's possible to ignore app crawlers by filtering on the app level. The current version does that, using device names. Internally, the Countly SDK has a list of crawler device names. If a device name matches one from that list, no information is sent to the server.

At the moment, that list has only one entry: "Calypso AppCrawler". In the future we might add more crawler device names if such are reported. If you have encountered a crawler that is not on that list, and you would like to ignore it, you may add it to your SDK list yourself by calling `addAppCrawlerName`.

Currently, the SDK ignores crawlers by default. If you would like to change this setting, use `ifShouldIgnoreCrawlers`. If you would like to check if the current device was detected as a crawler, use `isDeviceAppCrawler`. Detection is done in the init function, meaning you would have to add the crawler names before that and perform the check after.

```java
CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);

//set that the sdk should ignore app crawlers
config.setShouldIgnoreAppCrawlers(true);

//set that the sdk should not ignore app crawlers
config.setShouldIgnoreAppCrawlers(false);

//add app crawler device names to ignore
config.setAppCrawlerNames(new String[] { "App Crawler" });

//returns true if this device is detected as a app crawler and false otherwise
Countly.sharedInstance().requestQueue().isDeviceAppCrawler();
```

### Interacting with the Internal Request Queue

When recording events or user activities, requests are not always sent to the server immediately. They may be batched together for efficiency or delayed due to lack of network connectivity.

You can force the SDK to try to send the requests immediately:

```java
//Doing internally stored requests
Countly.sharedInstance().requestQueue().attemptToSendStoredRequests();
```

This approach bypasses the SDK’s internal scheduling mechanisms and initiates an immediate attempt to send all queued requests.

In certain situations, you may need to delete all stored requests from the queue. This also deletes the recorded events that are not in a request yet, while started timed events are kept. To do so, invoke the following method:

```java
//Delete all stored requests and recorded events
Countly.sharedInstance().requestQueue().flushQueues();
```

In some situations, the app key might change while the request queue still contains requests from the previous application. If that application has been deleted or the server URL has changed, these outdated requests will fail and block the queue from processing further.

You have two options to resolve this depending on your use case:

If you have migrated your application or server, overwrite all queued requests with the new app key. This preserves your data by redirecting existing requests to the correct application.

If you have changed your data model, want to start with a clean state, or do not want data from the old application to be imported, remove all requests that do not match the current app key.

```java
// Overwrite the app key in all queued requests with the current app key
Countly.sharedInstance().requestQueue().overwriteAppKeys();

// Remove all queued requests that do not match the current app key
Countly.sharedInstance().requestQueue().eraseWrongAppKeyRequests();
```

### Changing the Server URL and App Key

After initialization, you can move the SDK to another server, or make it report to another app:

```java
Countly.sharedInstance().requestQueue().changeServerUrl("https://your.new.server.ly");
Countly.sharedInstance().requestQueue().changeAppKey("NEW_APP_KEY");
```

After a server URL change, every request goes to the new server, the queued ones included. A request that is already on its way finishes at the old server. The app key, the salt, and the custom headers stay the same, so the new server must know the app key. An invalid URL is ignored, and so is an "http" URL while certificate or public key pinning is configured.

Before an app key change, the SDK closes what belongs to the old app: it stops the running views, and it queues the recorded events, the pending user profile changes, and the end of the running session under the old app key. Then it begins a new session for the new app if one was running, and starts the views again. If you use `disableViewRestartForManualRecording()` without automatic view tracking, the views stay stopped.

Requests that are still in the queue keep the old app key, including the ones that the change queued to close the old app. `overwriteAppKeys()` moves all of them to the new app, and `eraseWrongAppKeyRequests()` drops all of them, as shown above. Call either one only when the old app does not need that data.

After either change, the SDK sends the push token and, while consent is required, the consent state again. It also fetches the SDK behavior settings from the new destination and, with automatic remote config triggers, downloads remote config again. An app key change clears the stored remote config values first, or marks them as cached when you use `enableRemoteConfigValueCaching()`. Both changes are kept in memory only: the next initialization uses the server URL and app key in the config.

### Backoff Mechanism

The SDK includes a backoff mechanism that temporarily pauses sending requests when the server is slow or unresponsive. This helps reduce server load and avoid unnecessary retries. It’s enabled by default but can be disabled if needed.

```java
CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
config.disableBackoffMechanism();
Countly.sharedInstance().init(config);
```

For a detailed explanation of how the backoff mechanism works and when it triggers, see the [full documentation here](https://support.countly.com/hc/en-us/articles/9290669873305#h_05JJ9EJ330VBFVZRZEWZYSZT30).

### Direct Request

This feature allows you to create custom functionality or implement features that the SDK might be lacking at that moment.

This feature should not be used lightly as improper usage can lead to problems.

This exposes a call where you can provide custom key/value pairs with `Map<String, String>`. These will be added to a base request created by the SDK. The base parameters will have things like time-related fields, device ID, app key, checksums, etc. These base parameters are protected fields and can't be overridden.

If consent would be required then the SDK will make sure that any consent has been given. The SDK will not perform any additional consent checks. It is up to the developer to make sure that they have the right consent to record the information they are trying to record.

These key/value pairs should be of simple string or stringified JSON. The simplest way to pass a stringified JSON is to create a JSONObject/JSONArray and call the toString() function on it to convert it to a stringified JSON.

```java
Map<String, String> requestMap = new HashMap<>();
requestMap.put("city", "Istanbul");
requestMap.put("country_code", "TR");
requestMap.put("ip_address", "41.0082,28.9784");

try {
  JSONObject event = new JSONObject();
  event.putOpt("key", "test");
  event.putOpt("count", "5");
  event.putOpt("sum", "2");
  event.putOpt("dur", "2000");

  JSONObject ffJson = new JSONObject();
  ffJson.putOpt("type", "FF");
  ffJson.putOpt("start_time", 123456789);
  ffJson.putOpt("end_time", 123456789);

  JSONObject skipJson = new JSONObject();
  skipJson.putOpt("type", "skip");
  skipJson.putOpt("start_time", 123456789);
  skipJson.putOpt("end_time", 123456789);

  JSONObject resumeJson = new JSONObject();
  resumeJson.putOpt("type", "resume_play");
  resumeJson.putOpt("start_time", 123456789);
  resumeJson.putOpt("end_time", 123456789);

  JSONArray trickPlay = new JSONArray();
  trickPlay.put(ffJson);
  trickPlay.put(skipJson);
  trickPlay.put(resumeJson);

  JSONObject segmentation = new JSONObject();
  segmentation.putOpt("trickplay", trickPlay);
  event.putOpt("segmentation", segmentation);

  JSONArray events = new JSONArray();
  events.put(event);
  requestMap.put("events",events.toString());
} catch (JSONException e) {
  e.printStackTrace();
}
Countly.sharedInstance().requestQueue().addDirectRequest(requestMap);
```

### Record Metrics

Sends a manual metrics request, allowing users to define and send custom metric data and send metrics when needed.

```java
Map<String, String> metricsOverride = new ConcurrentHashMap<String, String>();
metricsOverride.put("_app_version", "5.0");
metricsOverride.put("_os", "CustomOS");

Countly.sharedInstance().requestQueue().recordMetrics(metricsOverride);
// or
Countly.sharedInstance().requestQueue().recordMetrics(null);
```

#### Consent

If consents are enabled, this function is controlled by 'metrics' consent. This consent does not affect any other metrics included in requests sent by the SDK.

### Explicit Storage Mode

The Explicit Storage Mode is a feature that allows you to control the frequency of writes to your device's storage.

With this mode enabled, the Countly SDK's request and event queues will be stored only in memory and will not be automatically persisted to storage when changes occur. Instead, the host app must explicitly signal when the queues should be persisted to storage.

Please note that using this mode increases the risk of data loss and data duplication if persistence synchronization is not implemented correctly.

To enable Explicit Storage Mode during initialization, use the following configuration option:

```java
config.enableExplicitStorageMode();
```

To write the memory queues to storage, use the following method:

```java
Countly.sharedInstance().requestQueue().esWriteCachesToPersistence();
```

If you want know if any writes were performed, you can also use the following variant. It allows you to set a callback that would inform you if anything was written to storage. If your memory cache state would be the same as your perisent storage state, no writes would be performed.

```java
Countly.sharedInstance().requestQueue().esWriteCachesToPersistence(new ExplicitStorageCallback() {
  @Override public void WriteToStorageFinished(boolean writeWasPerformed) {
    if (writeWasPerformed) {
      Log.d(Countly.TAG, "Memory cache ouf of sync with persistent storage. New state was written to storage.");
    } else {
      Log.d(Countly.TAG, "Memory cache matches persistent storage. No writes were performed.");
    }
  }
});
```

Like mentioned before, inpropper usage can lead to data loss or data duplication.

Data loss can occur when you have recorded new data and there is no or slow connection to your server. If your app would crash or exit before the SDK is able to send that data or before you had the ability to call `esWriteCacheToStorage` , that information would be lost.

Data duplication can occur when you have recorded data and have called `esWriteCacheToStorage` before it is sent to your server. This would then persist the "full" queues to storage. After this point the data would have been successfully sent to your server, but then no call would be made to `esWriteCacheToStorage` before the app crashes or exits. During the next init of the SDK it would then load the persistent state from storage to memory and try sending those requests. When that would happen, the SDK would attempt to send requests that were already successfully sent to the server.

We recommend using Explicit Storage Mode only in scenarios where reducing the frequency of writes to storage is critical to the performance of your app. In other scenarios, we recommend using the default storage behavior provided by the Countly SDK.

### Server Configuration

Server Configuration is enabled by default. Changes that you make on **Utilities > SDK Manager > SDK Behavior Settings****Manage > General > SDKs > Behavior settings** on your server affect the SDK directly.

In all cases, the configuration may not be applied during the app’s first run. If this is a security sensitive case for the situations, you can provide the server config to the SDK during initialization.

```java
config.setSDKBehaviorSettings("json server config");
```

If you want to disable automatic config updates from the server, you can prevent the SDK from making server configuration fetch requests. This is useful if you're trying to reduce network traffic or control request counts.

```java
config.disableSDKBehaviorSettingsUpdates();
```

Content triggers and request compression also depend on the SDK behavior settings answer, so they do not work while the updates are disabled.

When a setting is removed in SDK Manager, the SDK goes back to the value that you set with its `CountlyConfig` call, or to its default. A value given with `setSDKBehaviorSettings` is not used for this.

#### Log Gathering

The Countly Server can ask the SDK to send its own log lines, for example while you investigate an issue on a device. When it asks, the SDK uploads its log lines, even when logging is disabled in the config. While consent is required, each line waits for the consent of the feature it belongs to, or for both the "events" and the "users" consents when it belongs to no single feature.

> [!NOTE]
> Gathered lines can contain whole requests and server replies, including the device ID and recorded data. Until the SDK knows whether the server asks for them, it holds its log lines in memory. Consider this in your privacy disclosures.

#### Connection Test

The Countly Server can also ask the SDK to run a connection test. The SDK then checks that it can reach every endpoint it uses and reports the results to the server. The report needs no consent and, like every request, carries the device ID.

Both features are started only by the SDK behavior settings, so neither runs when you disable the server configuration updates.

### Health Check

Once per initialization, the SDK sends a health check request to the Countly Server. It reports the SDK's error and warning counts, its log codes, the last failed request's status code and error, the backoff counts, and which SDK features the app uses. With the metrics consent, it also sends the device metrics. While consent is required, the calls of a feature are counted only with that feature's consent. To disable the health check:

```java
config.disableHealthCheck();
```

### Experimental Config

The ConfigExperimental interface provides experimental configuration options for enabling advanced features like previous view name recording and visibility tracking. These features are currently in a testing phase and might change in future versions.

```java
CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.experimental.enablePreviousNameRecording().enableVisibilityTracking();
```

This class allows enabling two experimental features:

- Previous Name Recording
- Visibility Tracking

When you enable previous name recording, it will add previous view name to the view segmentations (cly_pvn) and previous event name to the event segmentations (cly_pen).

```java
countlyConfig.experimental.enablePreviousNameRecording()
```

When you enable visibility tracking, it will add a parameter (cly_v) to each recorded event's segmentation about the visibility of the app at the time of its recording.

```java
countlyConfig.experimental.enableVisibilityTracking()
```

### A/B Testing Variant Information

You can access all the A/B test variants for your Countly application within your mobile app. This information can be useful while testing your app with different variants. There are four calls you can use for downloading, accessing, and enrolling for your variants.

#### Downloading Test Variants

You can download a map of all A/B testing parameters (keys) and variants associated with it:

```java
Countly.sharedInstance().remoteConfig().testingDownloadVariantInformation(RCVariantCallback completionCallback)
```

You can provide an RCVariantCallback (which is optional) to be called when the fetching process ends. Depending on the situation, this would return a RequestResult Enum (Success, NetworkIssue, or Error) as the first parameter and a String error as the second parameter if there was an error ("null" otherwise). A sample usage would be like this:

```java
Countly.sharedInstance().remoteConfig().testingDownloadVariantInformation(new RCVariantCallback() {
  @Override
  public void callback(RequestResult result, String error) {
    if (result == RequestResult.Success) {
      // do sth after the success
    } else {
      // do sth after failure
    }
  }
});
```

#### Accessing Fetched Test Variants

When test variants are downloaded, they are saved to the memory. If the memory is erased, you must download the variants again. So a common flow is to use the fetched values right after fetching them. To access all fetched values, you can use:

```java
Countly.sharedInstance().remoteConfig().testingGetAllVariants()
```

This would return a Map\<String, String[]> where a test's parameter is associated with all variants under that parameter. The parameter would be the key, and its value would be a String Array of variants. For example:

```java
{
  "key_1" : ["variant_1", "variant_2"],
  "key_2" : ["variant_3"]
}
```

Or instead you can get the variants of a specific key:

```java
Countly.sharedInstance().remoteConfig().testingGetVariantsForKey(String valueKey)
```

This would only return a String Array (String[]) of variants for that specific key. If no variants were present for a key, it would return an empty array. A typical result would look like this:

```java
["variant_1", "variant_2"]
```

#### Enrolling For a Variant

After fetching A/B testing parameters and variants from your server, next you would like to enroll the user to a specific variant. To do this, you can use the following method:

```java
Countly.sharedInstance().remoteConfig().testingEnrollIntoVariant(String keyName, String variantName, RCVariantCallback completionCallback)
```

Here the 'valueKey' would be the parameter of your A/B test, and 'variantName' is the variant you have fetched and selected to enroll for. The RCVariantCallback callback function is optional and works the same way as explained above in the Downloading Test Variants section.

#### Accessing Experiment Information

You can also download the information of all A/B testing experiments, such as their names, descriptions, and variants, and read it after the download finishes:

```java
Countly.sharedInstance().remoteConfig().testingDownloadExperimentInformation(new RCVariantCallback() {
  @Override
  public void callback(RequestResult result, String error) {
    if (result == RequestResult.Success) {
      Map<String, ExperimentInformation> experiments = Countly.sharedInstance().remoteConfig().testingGetAllExperimentInfo();
    }
  }
});
```

Each `ExperimentInformation` holds the experiment's ID, name, description, current variant, and variants. Like the calls above, these calls are meant for testing your A/B tests, not for production use.

### Drop Old Requests

If you are concerned about your app being used sparsely over a long time frame, old requests inside the request queue might not be important. If, for any reason, you don't want to get data older than a certain timeframe, you can configure the SDK to drop old requests:

```java
config.setRequestDropAgeHours(10)
```

By using the `setRequestDropAgeHours` method while configuring the SDK initialization options, you can set a timeframe (in hours) after which the requests would be removed from the request queue. For example, by setting this option to 10, the SDK would ensure that no request older than 10 hours would be sent to the server.

### Extended Device ID Management

In case your application authenticates users, you might want to change the ID to the one in your backend after he has logged in. This helps you identify a specific user with a specific ID on a device he logs in, and the same scenario can also be used in cases this user logs in using a different way (e.g another tablet, another mobile phone, or web). In this case, any data stored in your Countly server database associated with the current device ID will be transferred (merged) into user profile with device id you specified in the following method call:

> [!WARNING]
> **Performance risk.** Changing device id with server merging results in huge load on server as it is rewriting all the user history. This should be done only once per user.

```java
Countly.sharedInstance().deviceId().changeWithMerge("new device ID")
```

In other circumstances, you might want to track information about another separate user that starts using your app (changing apps account), or your app enters a state where you no longer can verify the identity of the current user (user logs out). In that case, you can change the current device ID to a new one without merging their data. You would call:

```java
Countly.sharedInstance().deviceId().changeWithoutMerge("new device ID")
```

Doing it this way, will not merge the previously acquired data with the new id.

Do note that every time you change your deviceId without a merge, it will be interpreted as a new user. Therefore implementing id management in a bad way could inflate the users count by quite a lot.

The worst would be to not merge device id on login and generate a new random ID on logout. This way, by repeatedly logging in and out one could generate an infinite amount of users.

So the recommendation is (depending on your apps use case) either to keep the same deviceId even if the user logs out or to have a predetermined deviceId for when the users on the specific device logs out. The first method would not inflate the user count, but not viable for single device, multiple users use case. The second would create a "multi-user" id for every device and possibly slightly inflate the user count.

### Setting the Initial Activity for Cross-Platform Frameworks

The SDK includes a `CountlyInitProvider` ContentProvider that automatically registers activity lifecycle callbacks before `Application.onCreate()` runs. This ensures that the SDK captures the current foreground activity even when initialization happens after the activity has already started. This is a common scenario in cross-platform frameworks such as Flutter and React Native, and in single-activity apps with deferred initialization.

This is handled automatically and requires no additional setup. The provider is declared in the SDK's `AndroidManifest.xml` and is merged into your app via manifest merging.

If you are initializing the SDK from a cross-platform framework wrapper, you can also explicitly provide the current activity during initialization for additional reliability:

```java
CountlyConfig config = new CountlyConfig(context, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.setApplication(activity.getApplication());
config.setInitialActivity(activity);
Countly.sharedInstance().init(config);
```

This ensures that SDK features requiring an activity reference, such as Content overlays and Feedback widgets, can display immediately after initialization without waiting for the next activity lifecycle event.

> [!NOTE]
> For standard native Android apps that initialize from `Application.onCreate()`, calling `setInitialActivity` is not needed. The `CountlyInitProvider` handles initial activity tracking automatically.

> [!WARNING]
> If you need to disable the automatic `CountlyInitProvider`, you can remove it via manifest merger in your app's `AndroidManifest.xml`:
>
> ```xml
> <provider
>     android:name="ly.count.android.sdk.CountlyInitProvider"
>     android:authorities="${applicationId}.countlyInitProvider"
>     tools:node="remove" />
> ```

## FAQ

### What Information is Collected by the SDK

The following description mentions data that is collected by SDK's to perform their functions and implement the required features. Before any of it is sent to the server, it is stored locally. For further information please have a look to the [collected informations](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HJ5MD0WB97PA9Z04NG2G0AKC) for all SDKs.

### How can I build the Android SDK?

If you need to customize our Android SDK to fit your needs, you may find it [here](https://github.com/Countly/countly-sdk-android) among our Countly Github repositories as an Android Studio project. Modules included in the project are:

| Module Name | Description |
|---|---|
| `sdk` | Countly Android SDK. |
| `app` | Sample app to test `sdk` |
| `sdk-native` | Module needed for [Native C++ crash reporting](#native-c-crash-reporting) |
| `app-native` | Sample app to test `sdk-native` |

Recently, Android Studio versions have a [bug](https://github.com/Countly/countly-sdk-android/issues/96#issuecomment-492327285) which you may encounter when building your project in Studio. If you see a build error such as `SIMPLE: Error configuring`, please check your text view for the build Gradle output. If you see this error `CMake was unable to find a build program corresponding to "Ninja". CMAKE_MAKE_PROGRAM is not set`, then you need to make `ninja` available in your PATH. If you are using `cmake` embedded in Studio, `ninja` may be found in the `<sdk_location>/cmake/<cmake_version>/bin` directory.

There is a build step for the `sdk-native` module which takes place outside of Studio. You may find the related code and build scripts in `sdk-native/src/cpp_precompilation`. We are working on building a breakpad library with an appropriate ndk version to integrate this step into your Studio build. Meanwhile, it seems OK to use the library files in `sdk-native/src/main/jniLibs/` that are externally built.

### Which Operating Systems are Supported?

Our Android SDK should be able support Android based operating systems without issues. It should also work without any major issues on devices that don't have Google services, for example, on Huawei devices which have the HarmonyOS operating system.

### Is it Possible to Use Android SDK with Another Crash SDK?

It should be fine to use Countly together with another crash SDK. If you would like to track caught exception, you would just pass them to both SDKs. When catching uncaught exceptions with both, there are some uncertainties. Although in Android there can be only one uncaught exception handler, you can save the previous handler and when receiving an uncaught exception, pass it also to the saved one. We can't be certain how other SDKs are implemented or if the OS would give enough time to propagate the exception through all handlers. Therefore, if you want to use Countly with another crash SDK, we advise to initialize Countly as the last one.

### How Can I Tell Which Countly Android SDK Version I am Using?

The Countly class has a public static string called `COUNTLY_SDK_VERSION_STRING` that contains the current SDK version. You can access it by calling `Countly.COUNTLY_SDK_VERSION_STRING`. It would return something similar to "20.11.10".
