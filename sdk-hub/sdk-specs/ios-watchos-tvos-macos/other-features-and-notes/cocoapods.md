---
title: "iOS, watchOS, tvOS & macOS > Other Features and Notes > CocoaPods"
id: 360037753511
url: https://support.countly.com/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS
section: "SDK Specs"
edited_at: 2026-12-02T01:37:49Z
page: ../../ios-watchos-tvos-macos.md
---

### CocoaPods

> [!WARNING]
> **CocoaPods Support**
>
> CocoaPods is now obsolete. The last Countly iOS SDK version published to CocoaPods is 26.1.0. For newer versions, we recommend switching to Swift Package Manager or Git-based dependency resolution.

You can integrate the Countly iOS SDK using CocoaPods. For more information, please see the [Countly CocoaPods page](https://cocoapods.org/pods/Countly). Please ensure you have the latest version of CocoaPods and your local spec repo is updated. For Notification Service Extension targets, please ensure your Podfile uses something similar to the following sub specs:

```ruby
# The Git source also gets the versions newer than the last one on CocoaPods (26.1.0).
# Keep :tag to pin a version, or remove it to follow the master branch.
countly = { :git => 'https://github.com/Countly/countly-sdk-ios.git', :tag => '26.8.1' }

target 'MyMainApp' do
  platform :ios,'15.0'
  pod 'Countly', countly
end

target 'CountlyNSE' do
  platform :ios,'15.0'
  pod 'Countly/NotificationService', countly
end
```

For Swift projects with Notification Service Extension, please see: [https://github.com/Countly/countly-sample-ios/issues/13#issuecomment-408652426](https://github.com/Countly/countly-sample-ios/issues/13#issuecomment-408652426)

For Crash Reporting automatic dSYM uploading, please manually add the [dSYM uploader script](https://github.com/Countly/countly-sdk-ios/blob/master/countly_dsym_uploader.sh) to your project.
