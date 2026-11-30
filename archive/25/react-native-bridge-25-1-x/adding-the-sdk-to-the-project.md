---
title: "React Native (Bridge) (25.1.X) > Adding the SDK to the Project"
id: 20834348324380
url: https://support.countly.com/hc/en-us/articles/20834348324380-React-Native-Bridge-25-1-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:30Z
page: ../react-native-bridge-25-1-x.md
---

## Adding the SDK to the Project

Run the following snippet in the root directory of your React Native project to install the npm dependencies and link **native libraries**.

```bash
# Include the Countly Class in the file that you want to use.
npm install --save https://github.com/Countly/countly-sdk-react-native-bridge.git

# OR

npm install --save countly-sdk-react-native-bridge@latest

# Linking the library to your app

cd ios
pod install
cd ..
```
