---
title: "Android (22.02) > Other Features and Notes"
id: 11104014467737
url: https://support.countly.com/hc/en-us/articles/11104014467737-Android-22-02
section: "SDK Archive"
edited_at: 2026-05-19T13:01:43Z
page: ../android-22-02.md
---

## Other Features and Notes

### Setting Event Queue Threshold

Events get grouped together and are sent either every minute or after the unsent event count reaches a threshold. By default it is 10. If you would like to change this, call:

```
config.setEventQueueSizeToSend(6);
```

### Checking If the SDK Has Been Initialized

In case you would like to check if init has been called, you may use the following function:

```java
Countly.sharedInstance().isInitialized();
```

### Attribution

[Countly Attribution Analytics](https://support.count.ly/hc/en-us/articles/360037639271-Attribution-Analytics) allows you to measure your marketing campaign performance by attributing installs from specific campaigns. This feature is available for the Enterprise Edition, but currently server side support for this is limited.

**For more information about how to set up your campaigns, please** [**review this documentation**](https://support.count.ly/hc/en-us/articles/360037639271-Attribution-Analytics)**.**

**To report install attribution, you would perform the following request:**

```
Countly.sharedInstance().attribution().recordDirectAttribution("countly", "{'cid':'campaign_id', 'cuid':'campaign_user_id'}");
```

**In the place of "campaign_id" you would put your retrieved campaign ID value, and in place of "campaign_user_id" you would put your campaign user ID.**

**For information on how to get these install attribution values, we recommend looking into** [**"InstallReferrerClient".**](https://developer.android.com/reference/com/android/installreferrer/api/InstallReferrerClient)

**If you would want to record the advertising ID of the user, you would execute the following code with the retrieved value:**

```
Map<String, String> attributionValues = new HashMap<>();
attributionValues.put(AttributionIndirectKey.AdvertisingID, "valid_advertising_id_value");
Countly.sharedInstance().attribution().recordIndirectAttribution(attributionValues);
```

### Forcing HTTP POST

If the data sent to the server is short enough, the SDK will use HTTP GET requests. In case you would like an override so that HTTP POST is used in all cases, call the "setHttpPostForced" function after you call "init". You may use the same function later in the app’s life cycle to disable the override. This function must be called every time the app starts.

```java
//the init call before the override
Countly.sharedInstance().init(this, "https://YOUR_SERVER", "YOUR_APP_KEY", "YOUR_DEVICE_ID")
  
//enabling the override
Countly.sharedInstance().setHttpPostForced(true);
  
//disabling the override
Countly.sharedInstance().setHttpPostForced(false);
```

### Custom HTTP Header Values

In case you would like to add custom header key/value pairs to each request sent to the Countly server, you may make the following call:

```java
HashMap<String, String> customHeaderValues = new HashMap<>();
customHeaderValues.put("foo", "bar");

Countly.sharedInstance().addCustomNetworkRequestHeaders(customHeaderValues);
```

The provided values will override any previously stored value pairs. In case you would like to erase any previously stored pairs, provide `null`.

### Custom Metrics

During some specific circumstances, like beginning a session or requesting remote config, the SDK is sending device metrics.

It is possible for you to either override the sent metrics (like the application version for some specific variant) or provide either your own custom metrics. If you are providing your own custom metrics, you would need your own custom plugin server-side which would interpret it appropriately. If there is no plugin to handle those custom values, they will be ignored.

```
//provide custom metric values
Map<String, String> metricOverride = new HashMap<>();
metricOverride.put("SomeKey", "123");
metricOverride.put("_app_version", "custom_version-123");

setMetricOverride(metricOverride);
```

### Receiving and Showing Badge Numbers from Push Notifications

While showing badges isn't supported natively for versions before Android O, there are some devices and launchers that support it. Therefore, you may want to implement such a feature in your app. However, not all devices will support badges.

While creating a new message in the messaging overview and preparing its content, there is an optional prompt called "Add iOS badge". You may use this prompt to also send badges to Android devices.

![](https://count.ly/images/guide/5fbc4a2-Ekran_Resmi_2017-01-27_07.15.34.png)

In order to receive this badge number in your application, you must subscribe to the broadcasts about received messages. There you will be informed about all received push notifications using Message and the bundle. The badge number is sent with the key "badge". You may use it to extract the badge number from the bundle received and then use it to display badge numbers with your implementation of choice.

In the example below, we use a badge library called [ShortcutBadger](https://github.com/leolin310148/ShortcutBadger), which is used for showing badge notifications on Android devices. You can reach instructions on how to implement it into your Android project [here](https://github.com/leolin310148/ShortcutBadger#usage).

```java
/** Register for broadcast action if you need to be notified when Countly message received */
messageReceiver = new BroadcastReceiver() {
    @Override
    public void onReceive(Context context, Intent intent) {
        Message message = intent.getParcelableExtra(CountlyMessaging.BROADCAST_RECEIVER_ACTION_MESSAGE);
        Log.i("CountlyActivity", "Got a message with data: " + message.getData());

        //Badge related things
        Bundle data = message.getData();
        String badgeString = data.getString("badge");
        try {
            int badgeCount = Integer.parseInt(badgeString);

            boolean succeded = ShortcutBadger.applyCount(getApplicationContext(), badgeCount);
            if(!succeded) {
                Toast.makeText(getApplicationContext(), "Unable to put badge", Toast.LENGTH_SHORT).show();
            }
        } catch (NumberFormatException exception) {
            Toast.makeText(getApplicationContext(), "Unable to parse given badge number", Toast.LENGTH_SHORT).show();
        }
    }
};
IntentFilter filter = new IntentFilter();
filter.addAction(CountlyMessaging.getBroadcastAction(getApplicationContext()));
registerReceiver(messageReceiver, filter);
```

### Checking If onStart Has Been Called

For some applications, there might a use case where the developer would like to check if the Countly SDK `onStart` function has been called. To do so, they may use the following call:

```java
Countly.sharedInstance().hasBeenCalledOnStart();
```

### Ignoring App Crawlers

Sometimes server data might be polluted with app crawlers which are not real users, and you would like to ignore them. Starting from the 17.05 release, it's possible to ignore app crawlers by filtering on the app level. The current version does that, using device names. Internally, the Countly SDK has a list of crawler device names. If a device name matches one from that list, no information is sent to the server.

At the moment, that list has only one entry: "Calypso AppCrawler". In the future we might add more crawler device names if such are reported. If you have encountered a crawler that is not on that list, and you would like to ignore it, you may add it to your SDK list yourself by calling `addAppCrawlerName`.

Currently, the SDK ignores crawlers by default. If you would like to change this setting, use `ifShouldIgnoreCrawlers`. If you would like to check if the current device was detected as a crawler, use `isDeviceAppCrawler`. Detection is done in the init function, meaning you would have to add the crawler names before that and perform the check after.

```java
//set that the sdk should ignore app crawlers
Countly.sharedInstance().ifShouldIgnoreCrawlers(true);

//set that the sdk should not ignore app crawlers
Countly.sharedInstance().ifShouldIgnoreCrawlers(false);

//add another app crawler device name to ignore
Countly.sharedInstance().addAppCrawlerName("App crawler");

//returns true if this device is detected as a app crawler and false otherwise
Countly.sharedInstance().isDeviceAppCrawler();f
```

### Interacting with the Internal Request Queue

When recording events or activities, the requests don't always get sent immediately. Events get grouped together and sometimes there is no connection to the server and the requests can't be sent.

There are two ways how to interact with this request queue at the moment.

You can force the SDK to try to send the requests immediately:

```
//Doing internally stored requests
Countly.sharedInstance().doStoredRequests();
```

This way the SDK will not wait for its internal triggers and it will try to empty the queue on demand.

There are some circumstances where you would want to delete all stored requests. Then you would call:

```
//Delete all stored requests in queue
Countly.sharedInstance().flushRequestQueues();
```

### Direct Request

You may send direct requests to the server with custom key/value pairs of `Map<String, String>`. These key/value pairs should be of simple string or stringified JSON. The simplest way to pass a stringified JSON is to create a JSONObject/JSONArray and call the toString() function on it to convert it to a stringified JSON.

```
Map<String, String> requestMap = new HashMap<>();
requestMap.put("city", "Istanbul");
requestMap.put("country_code", "TR");
requestMap.put("ip_address", "41.0082,28.9784");

try {
    JSONObject event = new JSONObject();
    event.putOpt("key", "test");
    event.putOpt("count", "5");
    event.putOpt("sum", "2");
    event.putOpt("dur", "2000");

    JSONObject ffJson = new JSONObject();
    ffJson.putOpt("type", "FF");
    ffJson.putOpt("start_time", 123456789);
    ffJson.putOpt("end_time", 123456789);

    JSONObject skipJson = new JSONObject();
    skipJson.putOpt("type", "skip");
    skipJson.putOpt("start_time", 123456789);
    skipJson.putOpt("end_time", 123456789);

    JSONObject resumeJson = new JSONObject();
    resumeJson.putOpt("type", "resume_play");
    resumeJson.putOpt("start_time", 123456789);
    resumeJson.putOpt("end_time", 123456789);

    JSONArray trickPlay = new JSONArray();
    trickPlay.put(ffJson);
    trickPlay.put(skipJson);
    trickPlay.put(resumeJson);

    JSONObject segmentation = new JSONObject();
    segmentation.putOpt("trickplay", trickPlay);
    event.putOpt("segmentation", segmentation);

    JSONArray events = new JSONArray();
    events.put(event);
    requestMap.put("events",events.toString());
} catch (JSONException e) {
    e.printStackTrace();
}
Countly.sharedInstance().requestQueue().addDirectRequest(requestMap);
```
