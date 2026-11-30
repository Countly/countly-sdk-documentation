---
title: "React Native (Bridge) > Adding the SDK to the Project"
id: 360037813231
url: https://support.countly.com/hc/en-us/articles/360037813231-React-Native-Bridge
section: "SDK Specs"
edited_at: 2026-11-30T13:15:36Z
page: ../react-native-bridge.md
---

## Adding the SDK to the Project

Run the following snippet in the root directory of your React Native project to install the npm dependencies and link **native libraries**.

```bash
# Include the Countly Class in the file that you want to use.
npm install --save https://github.com/Countly/countly-sdk-react-native-bridge.git

# OR

npm install --save countly-sdk-react-native-bridge@latest
# for non push version countly-sdk-react-native-bridge-np

# Linking the library to your app

cd ios
pod install
cd ..
```
