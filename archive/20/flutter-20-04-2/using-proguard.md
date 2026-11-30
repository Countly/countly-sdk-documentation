---
title: "Flutter (20.04.2) > Using Proguard"
id: 900005264923
url: https://support.countly.com/hc/en-us/articles/900005264923-Flutter-20-04-2
section: "SDK Archive"
edited_at: 2026-05-19T16:04:48Z
page: ../flutter-20-04-2.md
---

## Using Proguard

Proguard obfuscates the OpenUDID & Countly Messaging classes. If you use OpenUDID or Countly Messaging in your application, find **app/proguard-rules.pro** file which sits inside **/android/app/** folder and adds the following lines:

```java
-keep class org.openudid.** { *; }
-keep class ly.count.android.sdk.** { *; }
```

If Proguard is not already configured then first, enable shrinking and obfuscation in the build file. Find **build.gradle** file which sits inside **/android/app/** folder and adds lines in bold

```
android {
    buildTypes {
        release {
            // Enables code shrinking, obfuscation, and optimization for only
            // your project's release build type.
            minifyEnabled true

            // Enables resource shrinking, which is performed by the
            // Android Gradle plugin.
            shrinkResources true

            // Includes the default ProGuard rules files that are packaged with
            // the Android Gradle plugin. To learn more, go to the section about
            // R8 configuration files.
            proguardFiles getDefaultProguardFile(
                    'proguard-android-optimize.txt'),
                    'proguard-rules.pro'
        }
    }
    ...
}
```

Next create a configuration that will preserve the entire Flutter wrapper code. Create **/android/app/proguard-rules.pro** file and insert inside:

```
#Flutter Wrapper
-keep class io.flutter.app.** { *; }
-keep class io.flutter.plugin.**  { *; }
-keep class io.flutter.util.**  { *; }
-keep class io.flutter.view.**  { *; }
-keep class io.flutter.**  { *; }
-keep class io.flutter.plugins.**  { *; }
```

More info related to code shrinking can be found here for [flutter](https://flutter.dev/docs/deployment/android#shrinking-your-code-with-r8) and [android](https://developer.android.com/studio/build/shrink-code#keep-code).
