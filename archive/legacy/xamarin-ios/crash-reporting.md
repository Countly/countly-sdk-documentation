---
title: "Xamarin.iOS > Crash Reporting"
id: 360037443392
url: https://support.countly.com/hc/en-us/articles/360037443392-Xamarin-iOS
section: "SDK Archive"
edited_at: 2023-09-30T18:48:21Z
page: ../xamarin-ios.md
---

## Crash Reporting

For using Countly CrashReporting, you'll need to specify **CLYCrashReporting** in features array on **CountlyConfig** object before starting Countly.

```csharp
 config.Features = new NSObject[] { Constants.CLYCrashReporting };
```

With this feature, Countly iOS SDK will generate a crash report if your application crashes due to an exception, and send it to Countly Server for further inspection. If a crash report can not be delivered to server (e.g. no internet connection, unavailable server), then Countly iOS SDK stores the crash report locally in order to try again later.

For iOS, a crash report includes following information in addition to Countly Analytics already provides:

- Exception Info:
- Exception Name
- Exception Description
- Stack Trace
- Binary Images
- Device Static Info:
- Device Type
- Device Architecture
- Resolution
- Total RAM
- Total Disk
- Device Dynamic Info:
- Used RAM
- Used Disk
- Battery Level
- Connection Type
- Device Orientation
- OS Info:
- OS Name
- OS Version
- OpenGL ES Version
- Jailbrake State
- App Info:
- App Version
- App Build Number
- Executable Name
- Time Since App Launch
- Background State
- Custom Info:
- Crash logs recorded using `recordCrashLog:` method
- Crash segmentation specified in `crashSegmentation` property

You can use `crashLog:` method to get custom logs with the crash reports.

```csharp
 Countly.SharedInstance().CrashLog("CrashLog");
```

If you want to use custom crash segmentation you can set optional **CrashSegmentation** on ConfigObject:

```csharp
  config.CrashSegmentation = new NSDictionary("Key","value");
```

You can records handled exception manually, besides automatically reported unhandled exceptions and crashes. You can also manually pass stack trace at the time of handled exception.

### Symbolication

> [!NOTE]
> **Countly Enterprise Feature**
>
> This feature is only available with [Countly Enterprise](http://count.ly/enterprise-edition) subscription.

Symbolication is the process of converting stack trace memory addresses in crash reports, into human readable useful information like class/method names, file names and line numbers.

In order to symbolicate memory addresses, dSYM files for each build needs to be uploaded to Countly Server.

#### Automatic dSYM Uploading

For Automatic dSYM Uploading, you can use `countly_dsym_uploader` script in Countly iOS SDK from git.

For this, go to `Options` section of your app then `Build -> Custom Commands`, and click on (select a project operation) drop down icon on the top left, then choose `New Run Script Phase` in the list.

![](https://count.ly/images/guide/e4550ac-Screen_Shot_2018-05-23_at_1.47.42_PM.png)

Then, add the following snippet:

```text
COUNTLY_DSYM_UPLOADER=$(/usr/bin/find $SRCROOT -name "countly_dsym_uploader.sh" | head -n 1)
sh "$COUNTLY_DSYM_UPLOADER" "https://YOUR_COUNTLY_SERVER" "YOUR_APP_KEY"
```

**Note:** Do not forget to replace your server and app key.

By default Xcode will generate dSYM files for Release build configuration, and `countly_dsym_uploader` script will handle the uploading automatically. You can check for the result at Report Navigator in Xcode. If dSYM upload is completed successfully, you will see `[Countly] dSYM upload succesfully completed.` message.

#### Manual dSYM Uploading

In case of an error with Automatic dSYM Uploading, or just if you want to upload your dSYM files manually, you can use our guide for Manual dSYM Uploading [here](https://resources.count.ly/v1.0/docs/crash-symbolication#section-uploading-the-symbol-file). You also need to use Manual dSYM Uploading if Bitcode is enabled while uploading your app to the iTunes Connect.
