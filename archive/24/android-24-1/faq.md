---
title: "Android (24.1) > FAQ"
id: 30761919688729
url: https://support.countly.com/hc/en-us/articles/30761919688729-Android-24-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:40Z
page: ../android-24-1.md
---

## FAQ

### What Information is Collected by the SDK

The following description mentions data that is collected by SDK's to perform their functions and implement the required features. Before any of it is sent to the server, it is stored locally. For further information please have a look to the [collected informations](https://support.count.ly/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HJ5MD0WB97PA9Z04NG2G0AKC) for all SDKs.

* If push notification are used:
- The devices push notification token
- If the user clicks on the notification then the time of the click and on which button the user has clicked on

* If automatic view tracking is enabled, it will collect:
- activity class name

* If feedback or rating widgets are used, it will collect the users input and time of the widgets completion

* When events are recorded, the time of when the event is recorded, will be collected

* If the consent feature is used, the SDK will collect and send what consent has been given to the SDK or removed from the SDK

Any other information like data in custom events, location, user profile information or other manual requests depends on what the developer decides to provide and is not collected by the SDK itself.

### How can I build the Android SDK?

If you need to customize our Android SDK to fit your needs, you may find it [here](https://github.com/Countly/countly-sdk-android) among our Countly Github repositories as an Android Studio project. Modules included in the project are:

| Module Name | Description |
|---|---|
| `sdk` | Countly Android SDK. |
| `app` | Sample app to test `sdk` |
| `sdk-native` | Module needed for [Native C++ crash reporting](https://support.count.ly/hc/en-us/articles/360037754031-Android-SDK#h_01HAVQDM5TFKEHBN5G8J9VSP37) |
| `app-native` | Sample app to test `sdk-native` |

Recently, Android Studio versions have a [bug](https://github.com/Countly/countly-sdk-android/issues/96#issuecomment-492327285) which you may encounter when building your project in Studio. If you see a build error such as `SIMPLE: Error configuring`, please check your text view for the build Gradle output. If you see this error `CMake was unable to find a build program corresponding to "Ninja". CMAKE_MAKE_PROGRAM is not set`, then you need to make `ninja` available in your PATH. If you are using `cmake` embedded in Studio, `ninja` may be found in the `<sdk_location>/cmake/<cmake_version>/bin` directory.

There is a build step for the `sdk-native` module which takes place outside of Studio. You may find the related code and build scripts in `sdk-native/src/cpp_precompilation`. We are working on building a breakpad library with an appropriate ndk version to integrate this step into your Studio build. Meanwhile, it seems OK to use the library files in `sdk-native/src/main/jniLibs/` that are externally built.

### Which Operating Systems are Supported?

Our Android SDK should be able support Android based operating systems without issues. It should also work without any major issues on devices that don't have Google services, for example, on Huawei devices which have the HarmonyOS operating system.

### Is it Possible to Use Android SDK with Another Crash SDK?

It should be fine to use Countly together with another crash SDK. If you would like to track caught exception, you would just pass them to both SDKs. When catching uncaught exceptions with both, there are some uncertainties. Although in Android there can be only one uncaught exception handler, you can save the previous handler and when receiving an uncaught exception, pass it also to the saved one. We can't be certain how other SDKs are implemented or if the OS would give enough time to propagate the exception through all handlers. Therefore, if you want to use Countly with another crash SDK, we advise to initialize Countly as the last one.

### How Can I Tell Which Countly Android SDK Version I am Using?

The Countly class has a public static string called `COUNTLY_SDK_VERSION_STRING` that contains the current SDK version. You can access it by calling `Countly.COUNTLY_SDK_VERSION_STRING`. It would return something similar to "20.11.10".
