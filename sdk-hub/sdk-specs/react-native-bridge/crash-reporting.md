---
title: "React Native (Bridge) > Crash Reporting"
id: 360037813231
url: https://support.countly.com/hc/en-us/articles/360037813231-React-Native-Bridge
section: "SDK Specs"
edited_at: 2026-12-02T05:24:20Z
page: ../react-native-bridge.md
---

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
