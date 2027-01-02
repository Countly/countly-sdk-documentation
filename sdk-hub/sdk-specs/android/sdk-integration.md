---
title: "Android > SDK Integration"
id: 360037754031
url: https://support.countly.com/hc/en-us/articles/360037754031-Android
section: "SDK Specs"
edited_at: 2026-12-28T10:31:45Z
page: ../android.md
---

## SDK Integration

Before you can use any functionality, you have to initialize the SDK. That can be done either in your `Application` subclass (preferred), or from your main activity `onCreate` method.

### Minimal Setup

The shortest way to initialize the SDK is with this call:

```java
Countly.sharedInstance().init(new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
```

Using the Application class is the recommended approach for integrating the Countly Android SDK. When provided, the SDK automatically registers for lifecycle callbacks, eliminating the need for manual `onStart` and `onStop` calls. This simplifies setup and management.

It is there that you provide the Android context, your appKey, and your Countly server URL. Please check [here](https://support.countly.com/hc/en-us/articles/900000908046#h_01HABSX9KX44C9SF48WRPQNCP3) for more information on how to acquire your application key (APP_KEY) and server URL.

To configure the SDK during init, a config object called "CountlyConfig" is used. Configuration is done by creating such an object and then calling it's provided function calls to enable the functionality that you need. Afterwards, the particular config object is provided to the "init" method.

> [!NOTE]
> If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from [here](https://support.countly.com/hc/en-us/articles/21273428876700).

### Adding callbacks

After the `Countly.sharedInstance().init(...)`call, you'll need to add the following calls to all your activities. If Application class is provided during init you can omit this step:

- Call `Countly.sharedInstance().onStart(this)` in onStart, where `this` is a link to the current Activity.
- Call `Countly.sharedInstance().onStop()` in onStop.
- Call `Countly.sharedInstance().onConfigurationChanged(newConfig)` in onConfigurationChanged if you want to track the orientation changes.

If the "onStart" and "onStop" calls are not added, some functionalities will not work, e.g. automatic sessions will not be tracked. The Countly "onStart" has to be called in the activities "onStart" function, it cannot be called in "onCreate" or in any other place, otherwise, the application will receive exceptions.

![The activity lifecycle from onCreate to onDestroy, with Countly onStart(this) called in onStart and Countly onStop() called in onStop](https://support.countly.com/hc/article_attachments/32878669199772)

### Required App Permissions

Additionally, ensure the *INTERNET* and *ACCESS_NETWORK_STATE* permissions are set if there aren’t any, in your manifest file. Those calls should look something like this:

```java
<uses-permission android:name="android.permission.INTERNET"/>
<uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
```
