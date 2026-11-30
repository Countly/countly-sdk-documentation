---
title: "React Native (Bridge) (23.12) > Adding the SDK to the project"
id: 31332062133913
url: https://support.countly.com/hc/en-us/articles/31332062133913-React-Native-Bridge-23-12
section: "SDK Archive"
edited_at: 2026-11-03T19:15:40Z
page: ../react-native-bridge-23-12.md
---

## Adding the SDK to the project

Run the following snippet in the root directory of your React Native project to install the npm dependencies and link **native libraries**.

```
# Include the Countly Class in the file that you want to use.
npm install --save https://github.com/Countly/countly-sdk-react-native-bridge.git

# OR

npm install --save countly-sdk-react-native-bridge@latest

# Linking the library to your app

cd ios
pod install
cd ..
```
