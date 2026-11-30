---
title: "iOS, watchOS, tvOS & macOS (26.1) > Other Features and Notes > SDK Config Parameters Explained"
id: 31218713837468
url: https://support.countly.com/hc/en-us/articles/31218713837468-iOS-watchOS-tvOS-macOS-26-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:23Z
page: ../../ios-watchos-tvos-macos-26-1.md
---

### SDK Config Parameters Explained

These are the methods that lets you set values in your Countly config object:

- **disableViewRestartForManualRecording** - To disable auto close/restart behavior of manual views on app background/foreground actions.

  **Objective-C**

  ```objectivec
  config.disableViewRestartForManualRecording = YES;
  ```

  **Swift**

  ```swift
  config.disableViewRestartForManualRecording = true
  ```
- **setWebviewDisplayOption: WebViewDisplayOption** - to control how Content and Feedback Widgets are presented.

  - **IMMERSIVE** mode (default): Full-screen display (except cutouts).
  - **SAFE_AREA** mode: Omits status bar, navigation bar and cutouts when displaying WebView.

  **Objective-C**

  ```objectivec
  [config.content setWebviewDisplayOption:SAFE_AREA];
  ```

  **Swift**

  ```swift
  config.content().setWebviewDisplayOption(SAFE_AREA)
  ```
