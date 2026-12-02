---
title: "Android (20.04) > Setting up the Countly SDK"
id: 900004313263
url: https://support.countly.com/hc/en-us/articles/900004313263-Android-20-04
section: "SDK Archive"
edited_at: 2026-12-01T10:10:32Z
page: ../android-20-04.md
---

## Setting up the Countly SDK

Before you can use any functionality, you have to initiate the SDK. That is done either in your `Application` subclass (preferred), or from your main activity `onCreate` method.

The shortest way to initiate the SDK is with this call:

```
Countly.sharedInstance().init(new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
```

It is there that you provide the Android context, your appKey, and your Countly server URL.

To configure the SDK during init, a config object called "CountlyConfig" is used. Configuration is done by creating such an object and then calling it's provided function calls to enable functionality you need. Afterward that config object is provided to the "init" method.

### Providing the application key

Also called "appKey" as shorthand. The application key is used to identify for which application this information is tracked. You receive this value by creating a new application in your Countly dashboard and accessing it in its application management screen.

**Note:** Ensure you are using the App Key (found under Management -> Applications) and not the API Key. Entering the API Key will not work.

### Providing the server URL

If you are using Countly Enterprise trial servers, use `https://try.count.ly`, `https://us-try.count.ly` or `https://asia-try.count.ly` It is basically the domain from which you are accessing your trial dashboard.

If you use both Countly Lite and Countly Enterprise, use your own domain name or IP address, such as [https://example.com](https://example.com) or [https://IP](https://ip/) (if SSL has been set up).

### Enabling logging

The first thing you should do while integrating our SDK is enabling logging. If logging is enabled, then our SDK will print out debug messages about its internal state and encountered problems. Those messages may be screened in logcat and may use Androids internal log calls.

Call `setLoggingEnabled` on the config class to enable logging:

```
CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
config.setLoggingEnabled(true);
```

### Device ID

All tracked information is tied to a "device ID". A device ID is a unique identifier for your users.

One of the first things you'll need to decide is which device ID generation strategy to use. There are several options defined below:

The easiest method is letting the Countly SDK seamlessly handle the device ID on its own. You may then use the following calls. It will use the default strategy, which currently is OpenUDID (don't forget to finish setting up OpenUDID as described below).

```java
CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
Countly.sharedInstance().init(config);
```

You may specify the device ID by yourself if you have one (it has to be unique for each device). It may be an email or some other internal ID used by your other systems.

```java
CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
config.setDeviceId("YOUR_DEVICE_ID");
Countly.sharedInstance().init(config);
```

You may rely on the Google Advertising ID for device ID generation.

```java
CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
config.setIdMode(DeviceId.Type.ADVERTISING_ID);
Countly.sharedInstance().init(config);
```

In regard to the Google Advertising ID, please ensure you have Google Play services 4.0+ included in your project. Also, note that the Advertising ID silently falls back to OpenUDID in case it fails to get the Advertising ID when Google Play services are not available on a device.

You may also explicitly use OpenUDID:

```java
CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
config.setIdMode(DeviceId.Type.OPEN_UDID);
Countly.sharedInstance().init(config);
```

In the case of OpenUDID, you'll need to include the following declaration into your `AndroidManifest.xml`:

```xml
<service android:name="org.openudid.OpenUDID_service">
    <intent-filter>
        <action android:name="org.openudid.GETUDID" />
    </intent-filter>
</service>
```

### Adding callbacks

After the `Countly.sharedInstance().init(...)`call, you'll need to add the following calls to all your activities:

- Call `Countly.sharedInstance().onStart(this)` in onStart, where `this` is a link to the current Activity.
- Call `Countly.sharedInstance().onStop()` in onStop.
- Call `Countly.sharedInstance().onConfigurationChanged(newConfig)` in onConfigurationChanged if you want to track orientation changes.

If the "onStart" and "onStop" calls are not added, some functionalities will not work, e.g. automatic sessions will not be tracked. The Countly "onStart" has to be called in the activities "onStart" function, it cannot be called in "onCreate" or in any other place, otherwise, the application will receive exceptions.

![](https://count.ly/images/guide/283f96f-activity_lifecycle.png)

### Adding permissions

Additionally, ensure the *INTERNET* and *ACCESS_NETWORK_STATE* permissions are set if there aren’t any in your manifest file. Those calls should look something like this:

```
<uses-permission android:name="android.permission.INTERNET"/>
<uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
```

### Sample application

You can take a look at our sample application in the [Github repo](https://github.com/Countly/countly-sdk-android). It should show how most of the functionalities can be used.
