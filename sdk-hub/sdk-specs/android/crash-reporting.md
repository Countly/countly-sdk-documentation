---
title: "Android > Crash Reporting"
id: 360037754031
url: https://support.countly.com/hc/en-us/articles/360037754031-Android
section: "SDK Specs"
edited_at: 2026-12-28T10:31:45Z
page: ../android.md
---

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

Countly provides the [sdk_native](https://github.com/Countly/countly-sdk-android/tree/master/sdk-native) Android library to add crash handler to your native code and create crash minidump files. The SDK will check for those minidump files and send them automatically to your Countly server upon application start. You would download `sdk_native` from the Countly Maven repository and include it in your project, the same way you include the SDK (see [Adding the SDK to the Project](../android.md#adding-the-sdk-to-the-project) for the repository). `sdk-native` has its own version number, which can differ from the SDK's version because it is released only when it changes. Use its latest version (currently 26.8.0):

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
