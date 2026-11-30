---
title: "React Native (Bridge) (22.06) > Adding the SDK to the project"
id: 17931615262745
url: https://support.countly.com/hc/en-us/articles/17931615262745-React-Native-Bridge-22-06
section: "SDK Archive"
edited_at: 2026-05-19T15:56:41Z
page: ../react-native-bridge-22-06.md
---

## Adding the SDK to the project

In order to use the React Native SDK, please use the following commands to create a new React Native application.

```bash
npm install -g react-native-cli     # Install React Native
react-native init AwesomeProject    # Create a new project

cd AwesomeProject                   # Go to that directory
react-native run-android # OR       # Run the android project
react-native run-ios                # Run the iOS project

# New terminal
adb reverse tcp:8081 tcp:8081       # Link Android port
npm start                           # Run the build server
```

Run the following snippet in the root directory of your React Native project to install the npm dependencies and link **native libraries**. **Note:** use the latest SDK version currently available, not specifically the one shown in the sample below.

```
# Include the Countly Class in the file that you want to use.
npm install --save https://github.com/Countly/countly-sdk-react-native-bridge.git
# OR 
npm install --save countly-sdk-react-native-bridge@20.11.0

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
