---
title: "Android (20.11) > Crash reporting"
id: 4409196247065
url: https://support.countly.com/hc/en-us/articles/4409196247065-Android-20-11
section: "SDK Archive"
edited_at: 2026-05-19T13:17:05Z
page: ../android-20-11.md
---

## Crash reporting

The Countly SDK for Android has the ability to collect [crash reports](http://resources.count.ly/docs/introduction-to-crash-reporting-and-analytics), which you may examine and resolve later on the server.

### Enabling automatic crash reporting

To enable automatic crash reporting, call the following function on the config object. After init, this will enable crash reporting, which will automatically catch uncaught Java exceptions. They will be sent to the dashboard once the app is launched again and the SDK is initiated.

```java
config.enableCrashReporting();
```

### Adding a custom key-value segment to a crash report

You may add a key/value segment to crash reports. For example, you could set which specific library or framework version you used in your app. You may then figure out if there is any correlation between the specific library or another segment and the crash reports.

Use the following function for this purpose:

```java
config.setCustomCrashSegment(Map<String, String> segments)
```

### Accessing crash-related functionality

In the SDK all crash-related functionality can be browsed from the returned interface on:

```java
Countly.sharedInstance().crashes()
```

### Adding breadcrumbs

Throughout your app you can leave crash breadcrumbs which would describe previous steps that were taken in your app before the crash. After a crash happens, they will be sent together with the crash report.

Following the command adds crash breadcrumb:

```java
Countly.sharedInstance().crashes().addCrashBreadcrumb(String record)
```

### Logging handled exceptions

You might catch an exception or similar error during your app’s runtime.

You may also log these handled exceptions to monitor how and when they are happening with the following command:

```java
Countly.sharedInstance().crashes().recordHandledException(Exception exception);
```

If you have handled an exception and it turns out to be fatal to your app, you may use this call:

```java
Countly.sharedInstance().crashes().recordUnhandledException(Exception exception);
```

### Recording all threads

If you would like to record the state of all other threads during an uncaught exception or during the recording of a handled exception, you can call this during init:

```
config.setRecordAllThreadsWithCrash();
```

### Crash filtering

There might be cases where a crash could contain sensitive information. For such situations, there is a crash filtering option. You can provide a callback which will be called every time a crash is recorded. It gets the string value of the crash, which would be sent to the server, and should return "true" if the crash should not be sent to the server:

```
config.setCrashFilterCallback(new CrashFilterCallback() {
    @Override
    public boolean filterCrash(String crash) {
        //returns true if the crash should be ignored
        return crash.contains("secret");
    }
})
```

### Native C++ Crash Reporting

> [!WARNING]
> Due to the limitations of the `dump_syms` binary, C++ symbol extraction and automatic upoload of them is only supported on Linux devices.

Countly uses [Google's Breakpad open source library](https://github.com/google/breakpad) to be able to report crashes that occurred within the C++ components of your application, assuming there are any. Breakpad provides:

- a tool for creating symbol files from your object files (`dump_syms`)
- the ability to detect and record crashes via compact minidump files (crash handler)
- a tool for generating human readable stack traces by using symbol files and crash minidump files.

![](https://count.ly/images/guide/7cbb985-breakpad.png)

Countly provides the [sdk_native](https://github.com/Countly/countly-sdk-android/tree/master/sdk-native) Android library to add crash handler to your native code and create crash minidump files. The SDK will check for those minidump files and send them automatically to your Countly server upon application start. You would download `sdk_native` from the MavenCentral repository and include it in your project, similar to how you included our SDK (please change the `LATEST_VERSION` below by checking our Maven [page](https://search.maven.org/artifact/ly.count.android/sdk), currently 20.11.12):

```java
// build gradle file 

repositories {
    mavenCentral()
}

dependencies {
    implementation 'ly.count.android:sdk-native:LATEST_VERSION'
}
```

Then call our init method as early as possible in your application life cycle to be able to catch crashes that occur during initialization:

```java
import ly.count.android.sdknative.CountlyNative;

CountlyNative.initNative(getApplicationContext());
```

`getApplicationContext()` is needed to determine a storage place for minidump files.

### Automatic symbol file upload

You may create Breakpad symbol files yourself and upload them to your Countly server using our UI. They will be needed to create stack traces from minidump files. Countly also developed a Gradle plugin to automate this process. To use the upload plugin in Studio, you first need to include it (the LATEST_VERSION is currently 20.11.12):

```java
apply plugin: ly.count.android.plugins.UploadSymbolsPlugin 

buildscript {
    repositories {
        mavenCentral()
    }
    // for LATEST_VERSION check https://search.maven.org/artifact/ly.count.android/sdk
    dependencies {
        classpath group: 'ly.count.android', 'name': 'sdk-plugin', 'version': 'LATEST_VERSION'
    }
}
```

Then you will need to configure a Gradle Countly block for the plugin:

```java
countly {
    server "https://YOUR_SERVER" 
    app_key "YOUR_APP_KEY"  
}
```

Next, you will have two new Gradle tasks available to you: `uploadJavaSymbols` and `uploadNativeSymbols`. `uploadJavaSymbols` is for uploading the `mapping.txt` file generated by Proguard. After building your project, you may run these tasks through Studio's Gradle tool window (1). They will be available under your app (2) and grouped as Countly tasks (3).

![](https://count.ly/images/guide/6ddc195-Selection_006.png)

Another option is to run them from the command line:

```java
./gradlew uploadNativeSymbols

// or if you have subprojects

./gradlew :project-name:uploadNativeSymbols
```

You may also configure your build so these tasks will run after every build (leave out the task which is not required for you):

```java
tasks.whenTaskAdded { task ->
    if (task.name.startsWith('assemble')) {
        //this would upload your Java mapping file
        task.dependsOn('uploadJaveSymbols')
        
        //this would upload your native (c++) symbols
        task.dependsOn('uploadNativeSymbols')
    }
}
```

In addition, you may also override some default values in the Countly block in an effort to specify your server and app info.

```java
countly {
  // required by both tasks
  server "https://try.count.ly"
  app_key "XXXXXX"  // same app_key used for SDK integration

  // optional properties for uploadJavaSymbols. Shown are the default values.

  // location of mapping.txt file relative to project build directory
  mappingFile "outputs/mapping/release/mapping.txt"

  // note that will be saved with the upload and can be checked in the UI
  noteJava "sdk-plugin automatic upload of mapping.txt"

  // optional properties for uploadNativeSymbols. Shown are the default values.

  // directory of .so files relative to project build directory.
  // you can check the tar.gz file created under intermediates/countly
  // BUILD_TYPE could be debug or release
  nativeObjectFilesDir "intermediates/merged_native_libs/BUILD_TYPE"
  
  // path for breakpad tool dump_syms executable 
  dumpSymsPath "/usr/bin/dump_syms" // note that will be saved with the upload and can be checked in the UI noteNative "sdk-plugin automatic upload of breakpad symbols" }
```

It is possible that two of these properties will need to be configured manually: `dumpSymsPath` and `nativeObjectFilesDir`. The plugin assumes you will run the task after a release build. To test it for debug builds, please change `nativeObjectFilesDir` to `"intermediates/cmake/debug/obj"` (or to wherever your build process puts .so files under the build directory).

We created a [sample app](https://github.com/Countly/countly-sdk-android/tree/master/app-native) in our github repo that demonstrates both how to use SDK-native and our upload plugin.
