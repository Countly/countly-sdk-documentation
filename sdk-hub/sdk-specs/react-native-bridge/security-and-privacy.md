---
title: "React Native (Bridge) > Security and Privacy"
id: 360037813231
url: https://support.countly.com/hc/en-us/articles/360037813231-React-Native-Bridge
section: "SDK Specs"
edited_at: 2026-12-02T05:24:20Z
page: ../react-native-bridge.md
---

## Security and Privacy

### Parameter Tampering Protection

You can set optional `salt` to be used for calculating checksum of request data, which will be sent with each request using `&checksum` field. You need to set exactly the same `salt` on the Countly server. If `salt` on Countly server is set, all requests would be checked for the validity of `&checksum` field before being processed.

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
// ...
countlyConfig.enableParameterTamperingProtection("salt"); // Enable tamper protection salt
await Countly.initWithConfig(countlyConfig); // Initialize the countly SDK with config.
```

Make sure not to use salt on the Countly server and not on the SDK side, otherwise, Countly won't accept any incoming requests.

### Pinned Certificate (Call this method before initialization)

**Terminal**

```bash
openssl s_client -connect try.count.ly:443 -showcerts
```

Run the above command and copy the content inside the begin certificate and the end certificate.

Example files: [Android](https://github.com/Countly/countly-sdk-react-native-bridge/blob/master/example/PushNotificationAssets/android.count.ly.cer) and [iOS](https://github.com/Countly/countly-sdk-react-native-bridge/blob/master/example/PushNotificationAssets/ios.count.ly.cer). Note that Android needs the certificate string, while iOS needs the entire .cer file.

**Android**

```bash
cd AwesomeProject
ls
count.ly.cer
mkdir -p ./android/app/src/main/assets/
cp ./count.ly.cer ./android/app/src/main/assets/
```

**iOS**

```javascript
open ./ios/AwesomeProject.xcworkspace
Right click on AwesomeProject and select `New Group` (ScreenShot 1).
Name it `Resources`.
Drag and Drop count.ly.cer file under that folder (ScreenShot 2).
Make sure copy bundle resources has your certificate (Screenshot 4).
```

![Screenshot_Pinned_Certificate_2.png](https://support.countly.com/hc/article_attachments/900001515983)

**JavaScript**

```javascript
Countly.pinnedCertificates("count.ly.cer");
```

Note that `count.ly.cer` is the name of the file. Replace this file with the one you have.

### Blocked Link Schemes

In Android, the links in content, feedback widgets and push notifications cannot open the `data`, `zip`, `intent`, `file`, `content`, `javascript` and `jar` schemes, and the web views of the SDK do not load resources from them.

### Using Proguard

The Android side of the SDK does not require specific proguard exclusions and can be fully obfuscated.
