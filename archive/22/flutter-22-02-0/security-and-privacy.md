---
title: "Flutter  (22.02.0) > Security and privacy"
id: 15911440344601
url: https://support.countly.com/hc/en-us/articles/15911440344601-Flutter-22-02-0
section: "SDK Archive"
edited_at: 2026-05-19T16:02:47Z
page: ../flutter-22-02-0.md
---

## Security and privacy

### Parameter tampering protection

You can set optional `salt` to be used for calculating checksum of request data, which will be sent with each request using `&checksum` field. You need to set exactly the same `salt` on the Countly server. If `salt` on Countly server is set, all requests would be checked for the validity of `&checksum` field before being processed.

```javascript
// sending data with salt
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setParameterTamperingProtectionSalt("salt");
```

Make sure not to use salt on the Countly server and not on the SDK side, otherwise, Countly won't accept any incoming requests.

### Using Proguard

Proguard obfuscates the OpenUDID & Countly Messaging classes. If you use OpenUDID or Countly Messaging in your application, find **app/proguard-rules.pro** file which sits inside **/android/app/** folder and adds the following lines:

```javascript
-keep class org.openudid.** { *; }
-keep class ly.count.android.sdk.** { *; }
```

If Proguard is not already configured then first, enable shrinking and obfuscation in the build file. Find **build.gradle** file which sits inside **/android/app/** folder and adds lines in bold

```javascript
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

```javascript
#Flutter Wrapper
-keep class io.flutter.app.** { *; }
-keep class io.flutter.plugin.**  { *; }
-keep class io.flutter.util.**  { *; }
-keep class io.flutter.view.**  { *; }
-keep class io.flutter.**  { *; }
-keep class io.flutter.plugins.**  { *; }
```

More info related to code shrinking can be found here for [flutter](https://flutter.dev/docs/deployment/android#shrinking-your-code-with-r8) and [android](https://developer.android.com/studio/build/shrink-code#keep-code).
