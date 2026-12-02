---
title: "React Native (Bridge) > Adding the SDK to the Project"
id: 360037813231
url: https://support.countly.com/hc/en-us/articles/360037813231-React-Native-Bridge
section: "SDK Specs"
edited_at: 2026-12-02T05:24:20Z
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

The pod needs iOS 15.0 or newer. If the `platform :ios` line of your `ios/Podfile` sets a lower version, for example in apps created with React Native 0.75 or older, set it to 15.0 before you run `pod install`:

```ruby
platform :ios, '15.0'
```

### Android Repository

On Android, this SDK uses the Countly Android SDK, which is published in the Countly Maven repository at `https://maven.countly.com`. The SDK adds this repository to the Android projects of your app. If your app declares its repositories in `settings.gradle`, add the repository there yourself, next to `google()` and `mavenCentral()`:

```java
maven {
  url = 'https://maven.countly.com'
  content { includeGroupByRegex 'ly\\.count\\..*' }
}
```

In `settings.gradle.kts`, use this form:

```java
maven {
  url = uri("https://maven.countly.com")
  content { includeGroupByRegex("ly\\.count\\..*") }
}
```
