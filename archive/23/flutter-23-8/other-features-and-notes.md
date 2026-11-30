---
title: "Flutter (23.8) > Other Features and Notes"
id: 26449309263769
url: https://support.countly.com/hc/en-us/articles/26449309263769-Flutter-23-8
section: "SDK Archive"
edited_at: 2023-12-15T14:57:38Z
page: ../flutter-23-8.md
---

## Other Features and Notes

### SDK Config Parameters Explained

Here is the list of functionalities "CountlyConfig" provides:

- **[Device Id](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#h_01H930GAQ65W1S9T2R1K2EQQFJ) -** A device ID is a unique identifier for your users. You may specify the device ID yourself or allow the SDK to generate it.
- **[Enable Logging](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#h_01H930GAQ5BDPD0XHVV8RSR0XK) -** To enable countly internal debugging logs.
- **[Enable Crash Reporting](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#h_01H930GAQ55ZND3R5TD6WWP4R6) -** To enable uncaught crash reporting.
- **[Salt](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#h_01H930GAQ865YY5RAJN9ZYP7H2) -** Set the optional salt to be used for calculating the checksum of requested data which will be sent with each request.
- **[Event queue threshold](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#h_01H930GAQ8GF1RMBD9MPWBBZ5J) -** Set the threshold for event grouping. Event count that is bellow the threshold will be sent on update ticks.
- **Update Session Timer -** Sets the interval for the automatic session update calls.
- **[Custom Crash Segment](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#h_01H930GAQ524KXJKJ2FQYVH075) -**Set custom crash segmentation which will be added to all recorded crashes.
- [**User consent**](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#h_01H930GAQ77F3QXV695Z9DE6PJ) - Set if consent should be required and give consents.
- **[Forcing HTTP POST](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#h_01H930GAQ8WN5X15PVGKP5VYJZ) -** When set to **true**, all requests made to the Countly server will be done using HTTP POST. Otherwise, the SDK sends all requests using the HTTP GET method. In some cases, if the data to be sent exceeds the 1800-character limit, the SDK uses the POST method. The default value is **false**.
- **[Star Rating Text](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#h_01H930GAQ74F34S2RYAVJFPG53) -** Set shown title, message and dismiss buttim text for the star rating dialogs.
- **[Application Performance Monitoring](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#h_01H930GAQ7PNW0DA85DV7PK2EJ) -** Enable APM features, which includes the recording of app start time.
- **[Set User Location](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#h_01H930GAQ6EQZ7TBJWV2KWWSVN) -** Set user location manually instead of using Countly server to use GeoIP database to deduce a user's location.
- **[Max Queue Size Limit](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#h_01H930GAQ81R7TMXJ7Z7RRBZ7A) -** Set maximum size for the request queue.
- **[Manual Sessions](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#h_01HGDN3SPBVME2S4HP5GM2D7NG) -** To enable manual session handling
- **[Automatic Remote Config](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#h_01H930GAQ7BDR4FWH4NCATN7B4) -** If enabled, will automatically download newest remote config values.
- **[Direct Attribution](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#h_01H930GAQ8A62X8BFPAWQPZ1DA) -** Report direct user attribution
- **[Indirect Attribution](https://support.count.ly/hc/en-us/articles/360037944212-Flutter#h_01H930GAQ8QNMCJGCMC0TS6CEV) -** Report indirect user attribution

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

[Countly Attribution Analytics](https://support.count.ly/hc/en-us/articles/360037639271-Attribution-Analytics) allows you to measure your marketing campaign performance by attributing installs from specific campaigns. This feature is available for the Enterprise Edition.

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

### Drop Old Requests

> [!WARNING]
> Available starting from version 23.8.3

If you are concerned about your app being used sparsely over a long time frame, old requests inside the request queue might not be important. If, for any reason, you don't want to get data older than a certain timeframe, you can configure the SDK to drop old requests:

```javascript
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setRequestDropAgeHours(10); // a positive integer indicating hours
```

By using the `setRequestDropAgeHours` method while configuring the SDK initialization options, you can set a timeframe (in hours) after which the requests would be removed from the request queue. For example, by setting this option to 10, the SDK would ensure that no request older than 10 hours would be sent to the server.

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

### A/B Experiment Testing

#### Variant Level Control

##### Downloading

You can fetch a map of all A/B testing parameters (keys) and variants associated with it:

```java
Countly.instance.remoteConfig.testingDownloadVariantInformation((rResult, error){
  // do sth
})
```

You can provide a callback (which is optional) to be called when the fetching process ends. Depending on the situation, this would return a RequestResponse Enum (Success, NetworkIssue, or Error) as the first parameter and a String error as the second parameter if there was an error ("null" otherwise).

##### Accessing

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

##### Enrolling / Exiting

After fetching A/B testing parameters and variants from your server, you next would like to enroll the user to a specific variant. To do this, you can use the following method:

```java
Countly.instance.remoteConfig.testingEnrollIntoVariant(String keyName, String variantName, void Function(RequestResult, String?)? callback)
```

Here the 'valueKey' would be the parameter of your A/B test, and 'variantName' is the variant you have fetched and selected to enroll for. The callback function is optional and works the same way as explained above in the Fetching Test Variants section.

#### Experiment Level Control

##### Downloading

You can fetch information about the A/B tests in your server including test name, description and the current variant:

```java
Countly.instance.remoteConfig.testingDownloadExperimentInformation((rResult, error){
  // do sth
})
```

You can provide a callback (which is optional) to be called when the fetching process ends. Depending on the situation, this would return a RequestResponse Enum (Success, NetworkIssue, or Error) as the first parameter and a String error as the second parameter if there was an error ("null" otherwise).

##### Accessing

After fetching the experiment information the SDK saves it in the RAM, so if the memory is erased, you must fetch the information again. You can access this information through this call:

```java
Countly.sharedInstance().remoteConfig().testingGetAllExperimentInfo()
```

This would return a Future\<Map\<String, ExperimentInformation>> where the keys are experiment IDs as String and the values are the ExperimentInformation Class which contains information about the experiment with that ID. This Class' structure is like this:

```
class ExperimentInformation {
   // same ID as used in the map
   String experimentID;
   // the name of the experiment
   String experimentName;
   // the description of the experiment
   String experimentDescription;
   // the name of the currently assigned variant for this user (e.g., 'Control Group', 'Variant A')
   String currentVariant;
   // variant information for this experiment
   Map<String, Map<String, Object?>> variants;
}
```

So an example data structure you might get at the end would look something similar to this:

```
{
   some_exp_ID: {
     experimentID: some_ID,
     experimentName: some_name,
     experimentDescription: some description,
     currentVariant: variant_name,
     variants: {
       Control Group: {
         key_1: val,
         key_2: val,
       },
       Variant A: {
         key_1: val,
         key_2: val,
       }
     }
   }
}
```

##### Enrolling / Exiting

> [!WARNING]
> Available starting from version 23.8.4

To enroll a user into the A/B experiment using experiment ID, you use the following method:

```
Countly.instance.remoteConfig.testingEnrollIntoABExperiment(String expID);
```

If you want to remove users from A/B experiment using experiment ID, you can use the following function:

```
Countly.instance.remoteConfig.testingExitABExperiment(String expID);
```
