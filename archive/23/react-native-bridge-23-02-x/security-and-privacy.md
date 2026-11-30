---
title: "React Native (Bridge) (23.02.X) > Security and privacy"
id: 23707508848025
url: https://support.countly.com/hc/en-us/articles/23707508848025-React-Native-Bridge-23-02-X
section: "SDK Archive"
edited_at: 2023-10-05T16:46:11Z
page: ../react-native-bridge-23-02-x.md
---

## Security and privacy

### Parameter tampering protection

You can set optional `salt` to be used for calculating checksum of request data, which will be sent with each request using `&checksum` field. You need to set exactly the same `salt` on the Countly server. If `salt` on Countly server is set, all requests would be checked for the validity of `&checksum` field before being processed.

```javascript
const countlyConfig = new CountlyConfig("https://try.count.ly", "YOUR_APP_KEY");
// ...
countlyConfig.enableParameterTamperingProtection("salt"); // Enable tamper protection salt
await Countly.initWithConfig(countlyConfig); // Initialize the countly SDK with config.
```

Make sure not to use salt on the Countly server and not on the SDK side, otherwise, Countly won't accept any incoming requests.

### Pinned Certificate (Call this method before initialization)

**Terminal**

```
openssl s_client -connect try.count.ly:443 -showcerts
```

Run the above command and copy the content inside the begin certificate and the end certificate.

Example files: [Android](https://github.com/Countly/countly-sdk-react-native-bridge/blob/dev-nicolson/example/android.count.ly.cer) and [iOS](https://github.com/Countly/countly-sdk-react-native-bridge/blob/dev-nicolson/example/ios.count.ly.cer). Note that Android needs the certificate string, while iOS needs the entire .cer file.

**Android**

```
cd AwesomeProject
ls
count.ly.cer
mkdir -p ./android/app/src/main/assets/
cp ./count.ly.cer ./android/app/src/main/assets/
```

**iOS**

```
open ./ios/AwesomeProject.xcworkspace
Right click on AwesomeProject and select `New Group` (ScreenShot 1).
Name it `Resources`.
Drag and Drop count.ly.cer file under that folder (ScreenShot 2).
Make sure copy bundle resources has your certificate (Screenshot 4).
```

![Screenshot_Pinned_Certificate_2.png](https://support.countly.com/hc/article_attachments/23707486901273)

**JavaScript**

```
Countly.pinnedCertificates("count.ly.cer");
```

Note that `count.ly.cer` is the name of the file. Replace this file with the one you have.

### Using Proguard

If you are using Countly Messaging in your Android application, it is recommended to obfuscate the Countly Messaging classes using Proguard. To do so, please follow the instructions below:

1. Locate the app/proguard-rules.pro file within the /android/app/ folder.
2. Add the following lines to the file:

```kotlin
-keep class ly.count.android.sdk.** { *; }
```

1. If Proguard is not yet configured, you must first enable shrinking and obfuscation in the build file. To do so, locate the build.gradle file within the /android/app/ folder.
2. Add the following lines in bold to the build.gradle file:

```
...

buildTypes {
        release { // Enables code shrinking, obfuscation, and optimization for only your project's release build type.
            ...
            minifyEnabled true
            shrinkResources true
            proguardFiles getDefaultProguardFile('proguard-android-optimize.txt'), 'proguard-rules.pro'
        }
    }
...
```

By following these steps, the Countly Messaging classes will be obfuscated using Proguard and your application will be better protected against reverse engineering.
