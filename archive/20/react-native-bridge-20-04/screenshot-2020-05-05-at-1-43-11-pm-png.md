---
title: "React Native (Bridge) (20.04) > Screenshot_2020-05-05_at_1.43.11_PM.png"
id: 900003765726
url: https://support.countly.com/hc/en-us/articles/900003765726-React-Native-Bridge-20-04
section: "SDK Archive"
edited_at: 2026-05-19T16:00:54Z
page: ../react-native-bridge-20-04.md
---

## ![Screenshot_2020-05-05_at_1.43.11_PM.png](https://support.countly.com/hc/article_attachments/23482524850329)

![Screenshot_2020-05-05_at_1.43.21_PM.png](https://support.countly.com/hc/article_attachments/23482524850841)

![Screenshot_2020-05-05_at_1.43.36_PM.png](https://support.countly.com/hc/article_attachments/23482524854681)

![Screenshot_2020-05-05_at_1.43.49_PM.png](https://support.countly.com/hc/article_attachments/23482524855321)

STEP 3: Place below code in there respective files.

### AppDelegate.m

Add header file
`#import "CountlyReactNative.h"`
`#import \<UserNotifications/UserNotifications.h>`

Before `@end` add these methods:

```
  -(void)userNotificationCenter:(UNUserNotificationCenter *)center didReceiveNotificationResponse:(UNNotificationResponse
  *)response withCompletionHandler:(void (^)(void))completionHandler{

     NSLog(@"didReceiveNotificationResponse");

     NSDictionary *notification = response.notification.request.content.userInfo;

     [CountlyReactNative onNotification: notification];

     completionHandler();

  }
  
  //Called when a notification is delivered to a foreground app.

  -(void)userNotificationCenter:(UNUserNotificationCenter *)center willPresentNotification:(UNNotification
  *)notification withCompletionHandler:(void (^)(UNNotificationPresentationOptions
  options))completionHandler

  {

      NSLog(@"didReceiveNotificationResponse");

     NSDictionary *userInfo = notification.request.content.userInfo;

     [CountlyReactNative onNotification: userInfo];

     completionHandler(UNAuthorizationOptionSound | UNAuthorizationOptionAlert
  | UNAuthorizationOptionBadge);

  }
```
