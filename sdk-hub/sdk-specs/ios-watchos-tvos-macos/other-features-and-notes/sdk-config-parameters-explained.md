---
title: "iOS, watchOS, tvOS & macOS > Other Features and Notes > SDK Config Parameters Explained"
id: 360037753511
url: https://support.countly.com/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS
section: "SDK Specs"
edited_at: 2026-12-02T01:37:49Z
page: ../../ios-watchos-tvos-macos.md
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
- **enableRequestCompression** - Sends request bodies gzip-compressed to servers that accept them. For more information on this, see Request Compression.

  **Objective-C**

  ```objectivec
  config.enableRequestCompression = YES;
  ```

  **Swift**

  ```swift
  config.enableRequestCompression = true
  ```
- **disableHealthCheck** - Stops the health check request that the SDK sends once per start. For more information on this, see Health Check.

  **Objective-C**

  ```objectivec
  config.disableHealthCheck = YES;
  ```

  **Swift**

  ```swift
  config.disableHealthCheck = true
  ```
