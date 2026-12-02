---
title: "Android (20.04) > Building an Android SDK"
id: 900004313263
url: https://support.countly.com/hc/en-us/articles/900004313263-Android-20-04
section: "SDK Archive"
edited_at: 2026-12-01T10:10:32Z
page: ../android-20-04.md
---

## Building an Android SDK

If you need to customize our Android SDK to fit your needs, you may find it [here](https://github.com/Countly/countly-sdk-android) among our Countly Github repositories as an Android Studio project. Modules included in the project are:

| Module Name | Description |
|---|---|
| `sdk` | Countly Android SDK. |
| `app` | Sample app to test `sdk` |
| `sdk-native` | Module needed for [Native C++ crash reporting](https://resources.count.ly/docs/countly-sdk-for-android#section-native-c-crash-reporting) |
| `app-native` | Sample app to test `sdk-native` |

Recently, Android Studio versions have a [bug](https://github.com/Countly/countly-sdk-android/issues/96#issuecomment-492327285) which you may encounter when building your project in Studio. If you see a build error such as `SIMPLE: Error configuring`, please check your text view for the build Gradle output. If you see this error `CMake was unable to find a build program corresponding to "Ninja". CMAKE_MAKE_PROGRAM is not set`, then you need to make `ninja` available in your PATH. If you are using `cmake` embedded in Studio, `ninja` may be found in the `<sdk_location>/cmake/<cmake_version>/bin` directory.

There is a build step for the `sdk-native` module which takes place outside of Studio. You may find the related code and build scripts in `sdk-native/src/cpp_precompilation`. We are working on building a breakpad library with an appropriate ndk version to integrate this step into your Studio build. Meanwhile, it seems OK to use the library files in `sdk-native/src/main/jniLibs/` that are externally built.
