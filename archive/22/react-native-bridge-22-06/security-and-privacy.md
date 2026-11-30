---
title: "React Native (Bridge) (22.06) > Security and privacy"
id: 17931615262745
url: https://support.countly.com/hc/en-us/articles/17931615262745-React-Native-Bridge-22-06
section: "SDK Archive"
edited_at: 2026-05-19T15:56:41Z
page: ../react-native-bridge-22-06.md
---

## Security and privacy

### Parameter tampering protection

You can set optional `salt` to be used for calculating checksum of request data, which will be sent with each request using `&checksum` field. You need to set exactly the same `salt` on the Countly server. If `salt` on Countly server is set, all requests would be checked for the validity of `&checksum` field before being processed.

```javascript
// sending data with salt
Countly.enableParameterTamperingProtection("salt");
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

![Screenshot_Pinned_Certificate_2.png](https://support.countly.com/hc/article_attachments/27569166936988)

**JavaScript**

```
Countly.pinnedCertificates("count.ly.cer");
```

Note that `count.ly.cer` is the name of the file. Replace this file with the one you have.
