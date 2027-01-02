---
title: "React Native (Bridge) (20.04) > Rich Push Notification"
id: 900003765726
url: https://support.countly.com/hc/en-us/articles/900003765726-React-Native-Bridge-20-04
section: "SDK Archive"
edited_at: 2026-12-28T10:30:57Z
page: ../react-native-bridge-20-04.md
---

## Rich Push Notification

STEP 1: Creating Notification Service Extension
Editor -> Add Target ->
Make sure `ios` is selected
Make sure `Notification Service Extension` is selected
Click `Next`
Enter Product Name e.g. `CountlyNSE`
Language `Objective-C`
Click `Finish`
It will ask for a modal / popup `Activate “CountlyNSE” scheme?`
Choose `Cancel`

![b0b0f12-f62249f-screen-1.png](https://support.countly.com/hc/article_attachments/23482524856089)

![The Notification Service Extension template selected for a new target, then the options with CountlyNSE as the product name and a team selected](https://support.countly.com/hc/article_attachments/32882449775004)

STEP 2: Adding Compile Source
Under `TARGETS` select `CountlyNSE`
Select `Build Phases`
Expand `Compile Sources`
Drag and Drop `CountlyNotificationService.h` and `CountlyNotificationService.m` file
Note: Make sure you have checked "Copy if necessary"
Note: You may also find this file in `Xcode` under `Pods(Project) -> Pods(Folder) -> Countly`
Note: You may also find this file in `Finder` under `AwesomeProject/ios/Pods/Countly`
Note: You may also find this file in `Xcode` under `AwesomeProject(Project) -> Libraries(Folder) -> countly-sdk-react-native-bridge(Project)->src(Folder)`
Note: You may also find this file in `Finder` under `node_modules/countly-sdk-react-native-bridge/ios/Pods/Countly`

![Screenshot_2020-05-05_at_1.44.05_PM.png](https://support.countly.com/hc/article_attachments/23482524859801)

STEP 3: Updating NotificationService file
Under `AwesomeProject(Project) -> CountlyNSE(Folder) -> NotificationService.m`
Add import header `#import "CountlyNotificationService.h"`
Add the following line at the end of `didReceiveNotificationRequest:withContentHandler:`

```
    - (void)didReceiveNotificationRequest:(UNNotificationRequest *)request withContentHandler:(void (^)(UNNotificationContent * _Nonnull))contentHandler
    {
        self.contentHandler = contentHandler;
        self.bestAttemptContent = [request.content mutableCopy];    
        //delete existing template code, and add this line
        [CountlyNotificationService didReceiveNotificationRequest:request withContentHandler:contentHandler];
    }
    

    Note: Please make sure you configure App Transport Security setting in extension's Info.plist file also, just like the main application. Otherwise media attachments from non-https sources can not be loaded.
    
    Note: Please make sure you check Deployment Target version of extension target is 10, not 10.3 (or whatever minor version Xcode set automatically). Otherwise users running iOS versions lower than Deployment Target value can not get rich push notifications.

    Note: To send push messages to applications that are Debug build use Countly.messagingMode.DEVELOPMENT, for App Store built ones use Countly.messagingMode.PRODUCTION, and for TestFlight/Ad Hoc builds use Countly.messagingMode.ADHOC.
```
