---
title: "iOS, watchOS, tvOS & macOS (20.11.3) > Notes"
id: 4410229126809
url: https://support.countly.com/hc/en-us/articles/4410229126809-iOS-watchOS-tvOS-macOS-20-11-3
section: "SDK Archive"
edited_at: 2026-06-12T20:54:05Z
page: ../ios-watchos-tvos-macos-20-11-3.md
---

## Notes

### Default Device ID

On iOS, iPadOS, and tvOS, the default device ID is the Identifier For Vendor (IDFV). On watchOS and macOS, it is a persistently stored random `NSUUID` string.

### Automatic Reference Counting (ARC)

The Countly iOS SDK uses Automatic Reference Counting (ARC). If you are integrating the Countly iOS SDK into a non-ARC project, you should add the`-fobjc-arc` compiler flag to all Countly iOS SDK implementation (`*.m`) files found under `Target` > `Build Phases` > `Compile Sources`.

### App Transport Security (ATS)

With **App Transport Security** introduced in iOS 9, connections to non-HTTPS servers which does not meet some requirements will fail with the following error: `Error: Error Domain=NSURLErrorDomain Code=-1022 "The resource could not be loaded because the App Transport Security policy requires the use of a secure connection."`. You can see details of the requirements [here](https://developer.apple.com/library/prerelease/ios/releasenotes/General/WhatsNewIniOS/Articles/iOS9.html#//apple_ref/doc/uid/TP40016198-SW14). If your Countly Server instance does not meet these requirements, you can need to add the `NSAppTransportSecurity` key into your targets' `Info.plist` files, with `NSAllowsArbitraryLoads` or `NSExceptionDomains` as the value, to communicate with your Countly Server.

### Swift Projects

For using Countly on Swift based projects, please ensure your Bridging Header File is configured properly for each target. Then import the `Countly.h` file into the Bridging Header file, after which you can seamlessly use the Countly methods in your Swift projects.

For Notification Service Extension targets, import `CountlyNotificationService.h` into the Bridging Header file.

You can view more details on how to create a Bridging Header file [here](https://developer.apple.com/library/content/documentation/Swift/Conceptual/BuildingCocoaApps/MixandMatch.html#//apple_ref/doc/uid/TP40014216-CH10-ID126).

### Updating the Countly iOS SDK

Before upgrading to a new version of the Countly iOS SDK, do not forget to remove the existing files from your project first. Then, while adding the new Countly iOS SDK files again, please ensure you have chosen the targets correctly and select the "Copy items if needed" checkbox.

### CocoaPods

> [!WARNING]
> **CocoaPods Support**
>
> While the Countly iOS SDK supports integration via CocoaPods, we can not be able to help you with issues stemming from the CocoaPods themselves, especially for some advanced use-cases.

You can integrate the Countly iOS SDK using CocoaPods. For more information, please see the [Countly CocoaPods page](https://cocoapods.org/pods/Countly). Please ensure you have the latest version of CocoaPods and your local spec repo is updated. For Notification Service Extension targets, please ensure your Podfile uses something similar to the following sub specs:

```ruby
target 'MyMainApp' do
  platform :ios,'8.0'
  pod 'Countly'
end

target 'CountlyNSE' do
  platform :ios,'10.0'
  pod 'Countly/NotificationService'
end
```

For Swift projects with Notification Service Extension, please see: [https://github.com/Countly/countly-sample-ios/issues/13#issuecomment-408652426](https://github.com/Countly/countly-sample-ios/issues/13#issuecomment-408652426)

For Crash Reporting automatic dSYM uploading, please manually add the [dSYM uploader script](https://github.com/Countly/countly-sdk-ios/blob/master/countly_dsym_uploader.sh) to your project.

### Carthage

You can integrate the Countly iOS SDK using Carthage, just add the following to your project's Cartfile:

```text
github "Countly/countly-sdk-ios"
```

### Swift Package Manager (SPM)

You can integrate the Countly iOS SDK using Swift Package Manager (SPM) using https://github.com/Countly/countly-sdk-ios.git repository URL.
