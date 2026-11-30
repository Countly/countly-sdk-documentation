---
title: "React Native (Bridge) (20.04) > Installing the Countly SDK"
id: 900003765726
url: https://support.countly.com/hc/en-us/articles/900003765726-React-Native-Bridge-20-04
section: "SDK Archive"
edited_at: 2026-05-19T16:00:54Z
page: ../react-native-bridge-20-04.md
---

## Installing the Countly SDK

Run the following snippet in the root directory of your React Native project to install the npm dependencies and link **native libraries**.

```
# Include the Countly Class in the file that you want to use.
npm install --save https://github.com/Countly/countly-sdk-react-native-bridge.git
# OR 
npm install --save countly-sdk-react-native-bridge@19.8.5

# Linking the library to your app

# react-native < 0.60. For both Android and iOS
react-native link countly-sdk-react-native-bridge
cd node_modules/countly-sdk-react-native-bridge/ios/
pod install 
cd ../../../

# react-native >= 0.60 for iOS (Android will autolink)
cd ios 
pod install
cd ..
```
