---
title: "Android SDK (19.02) > Building Android SDK"
id: 360038842151
url: https://support.countly.com/hc/en-us/articles/360038842151-Android-SDK-19-02
section: "SDK Archive"
edited_at: 2026-12-01T10:10:33Z
page: ../android-sdk-19-02.md
---

## Building Android SDK

If you need to customize our Android SDK for your needs, you can find it [here](https://github.com/Countly/countly-sdk-android) among our Countly Github repositories as an Android Studio project. Modules included in the project are:

| Module Name | Description |
|---|---|
| `sdk` | Main functionality of Android SDK. No push notifcation |
| `app` | Sample app to test `sdk` |
| `sdk-messaging` | `sdk` + [Push notifications](https://resources.count.ly/docs/countly-sdk-for-android#section-setting-up-push-notifications) (GCM integration). May be removed in upcoming releases. |
| `app-messaging` | Sample app to test `sdk-messaging` |
| `sdk-messaging-fcm` | Push notifications ( FCM integration). |
| `app-messaging-fcm` | Sample app to test `sdk-messaging-fcm` |
| `sdk-native` | Module needed for [Native C++ crash reporting](https://resources.count.ly/docs/countly-sdk-for-android#section-native-c-crash-reporting) |
| `app-native` | Sample app to test `sdk-native` |

In recent Android Studio versions there is a [bug](https://github.com/Countly/countly-sdk-android/issues/96#issuecomment-492327285) you may encounter when you build the project in Studio. If you see a build error like `SIMPLE: Error configuring` please check your text view for build gradle output. If there is an error about `CMake was unable to find a build program corresponding to "Ninja". CMAKE_MAKE_PROGRAM is not set` then you need `ninja` to be available in your `PATH`. If you are using `cmake` embedded in Studio, `ninja` can be found at `<sdk_location>/cmake/<cmake_version>/bin` directory.

For the `sdk-native` module there is a build step which happens outside of Studio. You may find the related code and build scripts in `sdk-native/src/cpp_precompilation`. We are working on building breakpad library with an appropriate ndk version to integrate this step into Studio build. Meanwhile, it seems OK to use the library files in `sdk-native/src/main/jniLibs/` that are externally built.
