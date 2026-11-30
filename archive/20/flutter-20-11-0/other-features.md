---
title: "Flutter (20.11.0) > Other features"
id: 4409295642137
url: https://support.countly.com/hc/en-us/articles/4409295642137-Flutter-20-11-0
section: "SDK Archive"
edited_at: 2026-05-19T16:04:16Z
page: ../flutter-20-11-0.md
---

## Other features

### Attribution

[Countly Attribution Analytics](https://count.ly/attribution-analytics) allows you to measure your marketing campaign performance by attributing installs from specific campaigns. This feature is available for the Enterprise Edition.

Call this before init.

```javascript
// Enable to measure your marketing campaign performance by attributing installs from specific campaigns.
Countly.enableAttribution();
```

For iOS 14+ use the `recordAttributionID("IDFA")` function instead of `Countly.enableAttribution()`

You can use `recordAttributionID` function to specify IDFA for campaign attribution

```javascript
Countly.recordAttributionID("IDFA_VALUE_YOU_GET_FROM_THE_SYSTEM");
```

For iOS 14+ due to Apple changes regarding Application Tracking, you need to ask the user for permission to track the Application.

### Forcing HTTP POST

If the data sent to the server is short enough, the SDK will use HTTP GET requests. In case you want an override so that HTTP POST is used in all cases, call the `setHttpPostForced` function after you called `init`. You can use the same function later in the app's life cycle to disable the override. This function has to be called every time the app starts.

```javascript
 Countly.setHttpPostForced(true); // default is false
```

### Interacting with the internal request queue

When recording events or activities, the requests don't always get sent immediately. Events get grouped together. All the requests contain the same app key which is provided in the `init` function.

There are two ways to interact with the app key in the request queue at the moment.

1. You can replace all requests with a different app key with the current app key:

```javascript
//Replaces all requests with a different app key with the current app key.
Countly.replaceAllAppKeysInQueueWithCurrentAppKey();
```

In the request queue, if there are any requests whose app key is different than the current app key, these requests app key will be replaced with the current app key. 2. You can remove all requests with a different app key in the request queue:

```javascript
//Removes all requests with a different app key in request queue.
Countly.removeDifferentAppKeysFromQueue();
```

In the request queue, if there are any requests whose app key is different than the current app key, these requests will be removed from the request queue.

### Setting an event queue threshold

Events get grouped together and are sent either every minute or after the unsent event count reaches a threshold. By default it is 10. If you would like to change this, call:

```javascript
Countly.eventSendThreshold(6);
```

### Checking if the SDK has been initialized

In case you would like to check if init has been called, you may use the following function:

```javascript
Countly.isInitialized();
```

### Optional parameters during initialization

You can provide optional parameters that will be used during begin_session request. They must be set right after the `init` function so that they are set before the request is sent to the server. To set them, use the `setOptionalParametersForInitialization` function. If you want to set those optional parameters, this function has to be called every time the app starts. If you don't want to set one off those values, leave that field `null`.

The optional parameters are:

- Country code: ISO Country code for the user's country
- City: Name of the user's city
- Location: Comma separate latitude and longitude values, for example "56.42345,123.45325"
- Your user’s IP address

```javascript
//setting optional parameters
Map<String, Object> options = {
    "city": "Tampa",
    "country": "US",
    "latitude": "28.006324",
    "longitude": "-82.7166183",
    "ipAddress": "255.255.255.255"
};
Countly.setOptionalParametersForInitialization(options);

//and then call the below code
Countly.init(this, "https://YOUR_SERVER", "YOUR_APP_KEY", "YOUR_DEVICE_ID")
```
