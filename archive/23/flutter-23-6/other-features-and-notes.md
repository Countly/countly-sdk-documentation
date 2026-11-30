---
title: "Flutter (23.6) > Other Features and Notes"
id: 22712581413273
url: https://support.countly.com/hc/en-us/articles/22712581413273-Flutter-23-6
section: "SDK Archive"
edited_at: 2023-09-07T08:37:01Z
page: ../flutter-23-6.md
---

## Other Features and Notes

### SDK Config Parameters Explained

To configure the SDK during init, a config object called "CountlyConfig" is used. Configuration is done by creating such an object and then calling it's provided function calls to enable functionality you need.
Here is the list of functionalities "CountlyConfig" provided:

- **[Device Id](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#device-id-management) -** A device ID is a unique identifier for your users. You may specify the device ID yourself or allow the SDK to generate it.
- **[Enable Logging](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#enable-logging) -** To enable countly internal debugging logs.
- **[Enable Crash Reporting](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#automatic-crash-handling) -** To enable uncaught crash reporting.
- **[Salt](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#parameter-tampering-protection) -** Set the optional salt to be used for calculating the checksum of requested data which will be sent with each request.
- **[Event queue threshold](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#setting-an-event-queue-threshold) -** Set the threshold for event grouping. Event count that is bellow the threshold will be sent on update ticks.
- **Update Session Timer -** Sets the interval for the automatic session update calls.
- **[Custom Crash Segment](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#automatic-crash-report-segmentation) -**Set custom crash segmentation which will be added to all recorded crashes.
- [**User consent**](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#user-consent) - Set if consent should be required and give consents.
- **[Forcing HTTP POST](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#forcing-http-post) -** When set to **true**, all requests made to the Countly server will be done using HTTP POST. Otherwise, the SDK sends all requests using the HTTP GET method. In some cases, if the data to be sent exceeds the 1800-character limit, the SDK uses the POST method. The default value is **false**.
- **[Star Rating Text](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#star-rating-dialog) -** Set shown title, message and dismiss buttim text for the star rating dialogs.
- **[Application Performance Monitoring](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#application-performance-monitoring) -** Enable APM features, which includes the recording of app start time.
- **[Set User Location](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#set-user-location) -** Set user location manually instead of using Countly server to use GeoIP database to deduce a user's location.
- **[Max Queue Size Limit](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#setting-max-queue-size-limit) -** Set maximum size for the request queue.
- **[Manual Sessions](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#manual-sessions) -** To enable manual session handling
- **[Automatic Remote Config](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#automatic-remote-config) -** If enabled, will automatically download newest remote config values.
- **[Direct Attribution](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#direct-attribution) -** Report direct user attribution
- **[Indirect Attribution](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#indirect-attribution) -** Report indirect user attribution

### Setting Maximum Request Queue Size

When you initialize Countly, you can specify a value for the setMaxRequestQueueSize flag. This flag limits the number of requests that can be stored in the request queue when the Countly server is unavailable or experiencing connection problems.

If the server is down, requests sent to it will be queued on the device. If the number of queued requests becomes excessive, it can cause problems with delivering the requests to the server, and can also take up valuable storage space on the device. To prevent this from happening, the setMaxRequestQueueSize flag limits the number of requests that can be stored in the queue.

If the number of requests in the queue reaches the setMaxRequestQueueSize limit, the oldest requests in the queue will be dropped, and the newest requests will take their place. This ensures that the queue doesn't become too large, and that the most recent requests are prioritized for delivery.

If you do not specify a value for the setMaxRequestQueueSize flag, the default setting of 1,000 will be used.

```javascript
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setMaxRequestQueueSize(5000);
```

### Attribution

[Countly Attribution Analytics](https://count.ly/attribution-analytics) allows you to measure your marketing campaign performance by attributing installs from specific campaigns. This feature is available for the Enterprise Edition.

There are 2 forms of attribution: direct Attribution and indirect Attribution.

#### Direct Attribution

> [!NOTE]
> Currently, direct attribution is only available for Android.

You can pass "Campaign type" and "Campaign data". The "type" determines for what purpose the attribution data is provided. Depending on the type, the expected data will differ, but usually that will be a string representation of a JSON object.

You can use `recordDirectAttribution` to set attribution values during initialization.

```javascript
String campaignData = 'JSON_STRING';
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.recordDirectAttribution('CAMPAIN_TYPE', campaignData);
```

You can also use `recordDirectAttribution` function to manually report attribution later:

```javascript
String campaignData = 'JSON_STRING';
Countly.recordDirectAttribution('CAMPAIN_TYPE', campaignData);
```

Currently this feature is limited and accepts data only in a specific format and for a single type. That type is "countly". It will be used to record install attribution. The data also needs to be formatted in a specific way. Either with the campaign id or with the campaign id and campaign user id.

```javascript
String campaignData = '{cid:"[PROVIDED_CAMPAIGN_ID]", cuid:"[PROVIDED_CAMPAIGN_USER_ID]"}';
Countly.recordDirectAttribution('countly', campaignData);
```

#### Indirect Attribution

This feature would be used to report things like advertising ID's. For each platform those would be different values. For the most popular keys we have a class with predefined values to use, it is called "AttributionKey".

You can use `recordDirectAttribution` to set attribution values during initialization.

```javascript
Map<String, String> attributionValues = {};
if(Platform.isIOS){
  attributionValues[AttributionKey.IDFA] = 'IDFA';
}
else {
  attributionValues[AttributionKey.AdvertisingID] = 'AdvertisingID';
}

CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.recordIndirectAttribution(attributionValues);
```

You can also use `recordIndirectAttribution` function to manually report attribution later

```javascript
Map<String, String> attributionValues = {};
if(Platform.isIOS){
  attributionValues[AttributionKey.IDFA] = 'IDFA';
}
else {
  attributionValues[AttributionKey.AdvertisingID] = 'AdvertisingID';
}

Countly.recordIndirectAttribution(attributionValues);
```

In case you would be accessing IDFA for ios, for iOS 14+ due to the changes made by Apple, regarding Application Tracking, you need to ask the user for permission to track the Application.

### Forcing HTTP POST

If the data sent to the server is short enough, the SDK will use HTTP GET requests. In case you want an override so that HTTP POST is used in all cases, call the `setHttpPostForced` function after you called `init`. You can use the same function later in the app's life cycle to disable the override. This function has to be called every time the app starts.

```javascript
 CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setHttpPostForced(true); // default is false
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
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setEventQueueSizeToSend(6);
```

### Checking if the SDK has been initialized

In case you would like to check if init has been called, you may use the following function:

```javascript
Countly.isInitialized();
```

### A/B Testing Variant Information

You can access all the A/B test variants for your Countly application within your mobile app. This information can be useful while testing your app with different variants. There are four calls you can use for fetching, accessing, and enrolling for your variants.

#### Fetching Test Variants

You can fetch a map of all A/B testing parameters (keys) and variants associated with it:

```java
Countly.instance.remoteConfig.testingDownloadVariantInformation((rResult, error){
    // do sth
})
```

You can provide an callback (which is optional) to be called when the fetching process ends. Depending on the situation, this would return a RequestResponse Enum (Success, NetworkIssue, or Error) as the first parameter and a String error as the second parameter if there was an error ("null" otherwise).

#### Accessing Fetched Test Variants

When test variants are fetched, they are saved to the memory. If the memory is erased, you must fetch the variants again. So a common flow is to use the fetched values right after fetching them. To access all fetched values, you can use:

```java
Countly.sharedInstance().remoteConfig().testingGetAllVariants()
```

This would return a Future\<Map\<String, List\<String>>> where a test's parameter is associated with all variants under that parameter. The parameter would be the key, and its value would be a String List of variants. For example:

```java
{
  "key_1" : ["variant_1", "variant_2"],
  "key_2" : ["variant_3"]
}
```

Or instead you can get the variants of a specific key:

```java
Countly.sharedInstance().remoteConfig().testingGetVariantsForKey(String valueKey)
```

This would only return a Future\<List\<String>> of variants for that specific key. If no variants were present for a key, it would return an empty list. A typical result would look like this:

```java
["variant_1", "variant_2"]
```

#### Enrolling For a Variant

After fetching A/B testing parameters and variants from your server, you next would like to enroll the user to a specific variant. To do this, you can use the following method:

```java
Countly.instance.remoteConfig.testingEnrollIntoVariant(String keyName, String variantName, void Function(RequestResult, String?)? callback)
```

Here the 'valueKey' would be the parameter of your A/B test, and 'variantName' is the variant you have fetched and selected to enroll for. The callback function is optional and works the same way as explained above in the Fetching Test Variants section.
