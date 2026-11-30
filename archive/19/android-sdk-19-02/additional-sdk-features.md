---
title: "Android SDK (19.02) > Additional SDK features"
id: 360038842151
url: https://support.countly.com/hc/en-us/articles/360038842151-Android-SDK-19-02
section: "SDK Archive"
edited_at: 2026-05-19T13:49:09Z
page: ../android-sdk-19-02.md
---

## Additional SDK features

### Testing

You've probably noticed that we used `Countly.CountlyMessagingMode.TEST` in our example. That is because we're building the application for testing purposes for now. Countly separates users who run apps built for test and for release. This way you'll be able to test messages before sending them to all your users. When you're releasing the app, please use `Countly.CountlyMessagingMode.PRODUCTION`.

### Push Notifications localization

While push notification messages in Countly Messaging are properly localized, you can also localize the way notifications are displayed. By default, Countly uses your application name for a title of notification alert and the English word "Open" for the alert button name. If you want to customize it, pass an array of `String`s, where the button name is the first value, to `initMessaging` call:

```java
String[] pushLocalizationArray = new String[]{"Open"};
Countly.sharedInstance()
    .init(this, "YOUR_SERVER", "APP_KEY", null, DeviceId.Type.ADVERTISING_ID)
    .initMessaging(this, CountlyActivity.class, "PROJECT_ID", Countly.CountlyMessagingMode.TEST, pushLocalizationArray);
```

### Geolocation-aware notifications (Enterprise Edition only)

You can send notifications to users located at predefined locations. By default, Countly uses geoip database in order to bind your app users to their location. But if your app has access to better location data, you can submit it to the server:

```java
String latitude = "57.708358";
String longitude = "11.974950";

Countly.sharedInstance().setLocation(null, null, latitude + "," + longitude, null)
```

### View tracking

View tracking is a means to report every screen view to Countly dashboard. In order to enable automatic view tracking, call:

```java
Countly.sharedInstance().setViewTracking(true);
```

The tracked views will use the full activity names which includes their package name. It would look similar to "com.my.company.activityname".

> [!WARNING]
> **Short view names available after version 17.09**

It is possible to use short view names which will use the simple activity name. That would look like "activityname". To use this functionality, call this before calling init:

```java
Countly.sharedInstance().setAutoTrackingUseShortName(true);
```

Also you can track custom views with following code snippet:

```java
Countly.sharedInstance().recordView("View name")
```

To review the resulting data, open the dashboard and go to `Analytics > Views`. For more information on how to use view tracking data to it's fullest potential, look for more information [here](http://resources.count.ly/docs/view-analytics).

![](https://count.ly/images/guide/1059a04-3.PNG)

### Receiving and showing badge number from push notifications

> [!NOTE]
> **Minimum Countly Server Version**
>
> This feature is supported only on servers with the minimum version 16.12.2.

While showing badges isn't supported natively for versions before Android O, there are some devices and launchers that support it. Therefore you may want to implement such a feature in your app but not that not all devices will support badges.

While creating a new message in the messaging overview and preparing it's content, there is a optional option called "Add iOS badge". You can use that to send badges also to Android devices.

![](https://count.ly/images/guide/5fbc4a2-Ekran_Resmi_2017-01-27_07.15.34.png)

In order to receive this badge number in your application, you have to subscribe to the broadcasts about received messages. There, you are informed about all received push notifications using Message and bundle. The badge number is sent with the key "badge". You can use that to extract the badge number from the received bundle and then use it to display badge numbers with your implementation of choice.

In the below example we will use a badge library called [ShortcutBadger](https://github.com/leolin310148/ShortcutBadger), which is used to show badges on Android. Follow their instructions [in this link](https://github.com/leolin310148/ShortcutBadger#usage) on how to use it in your Android project.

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

### Checking if init has been called

In case you want to check if init has been called, you can just use the following function:

```java
Countly.sharedInstance().isInitialized();
```

### Checking if onStart has been called

For some applications there might a use case where the developer would like to check if the Countly sdk`onStart` function has been called. For that they can use the following call:

```java
Countly.sharedInstance().hasBeenCalledOnStart();
```

### Ignoring app crawlers

Sometimes server data might be polluted with app crawlers which are not real users, and you would like to ignore them. Starting from the 17.05 release it's possible to do that filtering on the app level. The current version does that using device names. Internally the Countly sdk has a list for crawler device names, if a device name matches one from that list, no information is sent to the server. At the moment that list has only one entry: "Calypso AppCrawler". In the future we might add more crawler device names if such are reported. If you have encountered a crawler that is not in that list, but you would like to ignore, you can add it to your sdk list yourself by calling `addAppCrawlerName`. Currently by default the sdk is ignoring crawlers, if you would like to change that, use `ifShouldIgnoreCrawlers`. If you want to check if the current device was detected as a crawler, use `isDeviceAppCrawler`. Detection is done in the init function, so you would have to add the crawler names before that and do the check after that.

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

### Setting Custom HTTP header values

In case you want to add custom header key/value pairs to each request sent to the countly server, you can make the following call:

```text
HashMap<String, String> customHeaderValues = new HashMap<>();
customHeaderValues.put("foo", "bar");

Countly.sharedInstance().addCustomNetworkRequestHeaders(customHeaderValues);
```

The provided values will override any previously stored value pairs. In case you want to erase previously stored pairs, provide `null`.
