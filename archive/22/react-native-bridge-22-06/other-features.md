---
title: "React Native (Bridge) (22.06) > Other features"
id: 17931615262745
url: https://support.countly.com/hc/en-us/articles/17931615262745-React-Native-Bridge-22-06
section: "SDK Archive"
edited_at: 2026-05-19T15:56:41Z
page: ../react-native-bridge-22-06.md
---

## Other features

### Custom Metrics

> [!NOTE]
> **Minimum Countly SDK Version**
>
> This feature is only supported by the minimum SDK version 20.11.7.

For overriding default metrics or adding extra ones that are sent with begin_session requests, you can use pass 'customMetric' Object to the function `Countly.setCustomMetrics(customMetric)`, 'customMetric' should be an Object with keys and values that are both Strings only. Note that the custom metrics should be set before initialization.

```javascript
var customMetric = {"key": "value"};
Countly.setCustomMetrics(customMetric);
```

For overriding default metrics, keys should be one of the below String value's:

```
"_device"
"_device_type"
"_os"
"_os_version"
"_app_version"
"_carrier"
"_resolution"
"_density"
"_locale"
```

Example to override 'Carrier' and 'App Version'

```javascript
var customMetric = {"_carrier": "custom carrier", "_app_version": "2.1"};
Countly.setCustomMetrics(customMetric);
```

### Attribution analytics & install campaigns

[Countly Attribution Analytics](https://support.count.ly/hc/en-us/articles/360037639271-Attribution-Analytics) allows you to measure the performance of your marketing campaign by attributing installs from specific campaigns. This feature is available for the Enterprise Edition.

For version 20.11.4 and greater we highly recommend allowing Countly to listen to the **INSTALL_REFERRER** intent in order to receive more precise attribution on Android, something you may do by adding the following XML code to your **AndroidManifest.xml** file inside the **application** tag.

```xml
<receiver android:name="ly.count.android.sdk.ReferrerReceiver" android:exported="true">
  <intent-filter>
    <action android:name="com.android.vending.INSTALL_REFERRER" />
  </intent-filter>
</receiver>
```

**For more information about how to set up your campaigns, please** [**review this documentation**](https://support.count.ly/hc/en-us/articles/360037639271-Attribution-Analytics)**.**

Call the method below before initialization.

```
// Enable to measure your marketing campaign performance by attributing installs from specific campaigns.
Countly.enableAttribution();
```

For iOS 14+ use the `recordAttributionID("IDFA")` function instead of `Countly.enableAttribution()`

You can use `Countly.recordAttributionID` function to specify IDFA for campaign attribution

```
Countly.recordAttributionID("IDFA_VALUE_YOU_GET_FROM_THE_SYSTEM");
```

For iOS 14+, due to the changes made by Apple regarding Application Tracking, you need to ask the user for permission to track the Application.

For IDFA you can use this Plugin, which also supports iOS 14+ changes for Application tracking permission: [https://github.com/ijunaid/react-native-advertising-id.git](https://github.com/ijunaid/react-native-advertising-id.git)

Here is how to use this plugin with the Countly attribution feature:

```
npm install --save https://github.com/ijunaid/react-native-advertising-id.git

cd ./ios
pod install

NSUserTrackingUsageDescription
Add "Privacy - Tracking Usage Description" in your ios info.plist file.

#Example Code for Countly attribution feature to support iOS 14+.

import RNAdvertisingId from 'react-native-advertising-id';

if (Platform.OS.match("ios")) {
RNAdvertisingId.getAdvertisingId()
.then(response => {
Countly.recordAttributionID(response.advertisingId);
})
.catch(error => console.error(error));
}
else {
Countly.enableAttribution(); // Enable to measure your marketing campaign performance by attributing installs from specific campaigns.
}
```

### Forcing HTTP POST

If the data sent to the server is short enough, the SDK will use HTTP GET requests. In the event you would like an override so that HTTP POST may be used in all cases, call the `setHttpPostForced` function after you have called `init`. You may use the same function later in the app’s life cycle to disable the override. This function has to be called every time the app starts, using the method below.

```javascript
  
// enabling the override
Countly.setHttpPostForced(true);
  
// disabling the override
Countly.setHttpPostForced(false);
```

### Checking if init has been called

In the event you would like to check if init has been called, use the function below.

```javascript
Countly.isInitialized().then(result => console.log(result)); // true or false
```

### Checking if onStart has been called

For some applications, there might be a use case where the developer would like to check if the Countly SDK onStart function has been called. To do so, use the call below.

```javascript
Countly.hasBeenCalledOnStart().then(result => console.log(result)); // true or false
```

### Interacting with the internal request queue

When recording events or activities, the requests don't always get sent immediately. Events get grouped together. All the requests contain the same app key which is provided in the `init` function.

There are two ways to interact with the app key in the request queue at the moment.

1. You can replace all requests with a different app key with the current app key:

```
//Replaces all requests with a different app key with the current app key.
Countly.replaceAllAppKeysInQueueWithCurrentAppKey();
```

In the request queue, if there are any requests whose app key is different than the current app key, these requests app key will be replaced with the current app key. 2. You can remove all requests with a different app key in the request queue:

```
//Removes all requests with a different app key in request queue.
Countly.removeDifferentAppKeysFromQueue();
```

In the request queue, if there are any requests whose app key is different than the current app key, these requests will be removed from the request queue.

### Setting an event queue threshold

Events get grouped together and are sent either every minute or after the unsent event count reaches a threshold. By default it is 10. If you would like to change this, call:

```
Countly.setEventSendThreshold(6);
```
