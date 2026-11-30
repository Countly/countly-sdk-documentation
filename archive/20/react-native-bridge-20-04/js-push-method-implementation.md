---
title: "React Native (Bridge) (20.04) > JS Push Method Implementation"
id: 900003765726
url: https://support.countly.com/hc/en-us/articles/900003765726-React-Native-Bridge-20-04
section: "SDK Archive"
edited_at: 2026-05-19T16:00:54Z
page: ../react-native-bridge-20-04.md
---

## JS Push Method Implementation

First, when setting up push for the React Native SDK, you would first select the push token mode. This would allow you to choose either test or production modes, push token mode should be set before init.

```
// Important call this method before init method
Countly.pushTokenType(Countly.messagingMode.DEVELOPMENT, "Channel Name", "Channel Description");
// Countly.messagingMode.DEVELOPMENT
// Countly.messagingMode.PRODUCTION
// Countly.messagingMode.ADHOC
```

When you are finally ready to initialise Countly push, you would call Countly.askForNotificationPermission(), this function should be call after init.

```
// Call this method any time.
Countly.askForNotificationPermission();
// This method will ask for permission, 
// and send push token to countly server.
```

React Native JS code to receive notification data. Call anywhere or event before init.

```
Countly.registerForNotification(function(theNotification){
console.log(JSON.stringify(theNotification));
});
```
