---
title: "Java"
id: 360037813891
url: https://support.countly.com/hc/en-us/articles/360037813891-Java
section: "SDK Specs"
edited_at: 2026-11-30T13:35:26Z
---

# Java

This documentation is for the Countly Java SDK version 26.12.X. The SDK source code repository can be found [here.](https://github.com/Countly/countly-sdk-java)

The Countly Java SDK minimum supported target version is Java 8.

To examine the example integrations please have a look [here.](#example-integrations)

## Adding the SDK to the Project

The SDK is published to the Countly Maven repository at `https://maven.countly.com`. For Gradle, add the repository once, next to `mavenCentral()`, in the `dependencyResolutionManagement` block of your `settings.gradle` file (or in the `allprojects` block of the root `build.gradle` file in older projects). For Maven, add it to the `repositories` block of your `pom.xml` file:

**settings.gradle**

```java
dependencyResolutionManagement {
  repositories {
    mavenCentral()
    maven {
      url = 'https://maven.countly.com'
      content { includeGroupByRegex 'ly\\.count\\..*' }
    }
  }
}
```

**settings.gradle.kts**

```java
dependencyResolutionManagement {
  repositories {
    mavenCentral()
    maven {
      url = uri("https://maven.countly.com")
      content { includeGroupByRegex("ly\\.count\\..*") }
    }
  }
}
```

**pom.xml**

```xml
<repositories>
  <repository>
    <id>countly</id>
    <url>https://maven.countly.com</url>
    <releases><enabled>true</enabled></releases>
    <snapshots><enabled>false</enabled></snapshots>
  </repository>
</repositories>
```

> [!NOTE]
> Versions up to 26.8.0 remain available on Maven Central, and newer versions are published only to the Countly Maven repository. The files are signed with the same key as before (`FC8DB0DE234A273BA45E562FB8C83A079A5BBD0C`). Keep `mavenCentral()` in your Gradle repositories: the JSON library the SDK uses, JavaFX, and SDK versions up to 26.8.0 come from there. With the `content` filter, Gradle looks up only Countly packages in the Countly Maven repository.

Then add the dependency (**use the latest SDK version currently available, not specifically the one shown in the sample below**):

```java
dependencies {
  implementation "ly.count.sdk:java:26.12.0"
}
```

Or as:

```xml
<dependency>
  <groupId>ly.count.sdk</groupId>
  <artifactId>java</artifactId>
  <version>26.12.0</version>
</dependency>
```

### Adding the JavaFX UI

The `ly.count.sdk:java` artifact contains the whole SDK and does not draw anything. If your application is a JavaFX desktop application and you want the SDK to show [Feedback Widgets](#feedback-widgets) and [Content](#content-zone) on screen, also add the separately published `ly.count.sdk:java-ui` artifact, from the same Countly Maven repository. It pulls the core artifact in as a dependency.

The UI artifact has its own version numbers and is released only when it changes, so its version does not follow the version of the core SDK. Use the latest version of each artifact. Each UI version needs a minimum core SDK version (version 26.12.0 of the UI artifact needs core SDK 26.8.0 or newer), so when you also declare `ly.count.sdk:java`, declare that version or a newer one:

```java
dependencies {
  implementation "ly.count.sdk:java:26.12.0"
  implementation "ly.count.sdk:java-ui:26.12.0"
}
```

Or as:

```xml
<dependency>
  <groupId>ly.count.sdk</groupId>
  <artifactId>java</artifactId>
  <version>26.12.0</version>
</dependency>
<dependency>
  <groupId>ly.count.sdk</groupId>
  <artifactId>java-ui</artifactId>
  <version>26.12.0</version>
</dependency>
```

> [!NOTE]
> The core SDK runs on Java 8 and newer. The UI artifact requires Java 17 and JavaFX 20 or newer with the `javafx.controls` and `javafx.web` modules, because it needs JavaFX's public API for a transparent web view. A backend service or a console application never needs it.

## SDK Integration

### Minimal Setup

Before you can use any functionality, you have to initiate the SDK.

The shortest way to initiate the SDK is with this code snippet:

```java
File targetFolder = new File("d:\\__COUNTLY\\java_test\\");

Config config = new Config("http://YOUR.SERVER.COM", "YOUR_APP_KEY", targetFolder)
  .setLoggingLevel(Config.LoggingLevel.DEBUG)
  .enableFeatures(Config.Feature.Events, Config.Feature.Sessions, Config.Feature.CrashReporting, Config.Feature.UserProfiles)
  .setDeviceIdStrategy(Config.DeviceIdStrategy.UUID);

Countly.instance().init(config);
```

This code will initiate the SDK in test mode with logging enabled. Here you would also need to provide your application key and server URL. Please check [here](https://support.countly.com/hc/en-us/articles/900000908046-Getting-started-with-SDKs#h_01HABSX9KX44C9SF48WRPQNCP3) for more information on how to acquire your application key (APP_KEY) and server URL.

> [!NOTE]
> If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from [here](https://support.countly.com/hc/en-us/articles/21273428876700).

### SDK Data Storage

Countly SDK stores serialized versions of the following classes: `InternalConfig`, `SessionImpl`, `EventQueue`, `Request`, `CrashImpl`, `UserImpl` `TimedEvents`. All those are stored in device memory, in binary form, in separate files with filenames prefixed with `[CLY]_`.

### SDK Notes

#### Test Mode

To ensure correct SDK behavior, please use `Config.enableTestMode()` when your app is in development and testing. In test mode, Countly SDK raises `RuntimeException`s whenever is in an inconsistent state. Once you remove `Config.enableTestMode()` call from your initialization sequence, SDK stops raising any `Exception`s and switches to logging errors instead (if logging wasn't specifically turned off). Without having test mode on during development you may encounter some important issues with data consistency in production.

## SDK Logging Mode

The first thing you should do while integrating our SDK is enable logging. If logging is enabled, the Countly Java SDK will print out debug messages about its internal state and encountered problems. The SDK will print these debug messages to the console.

Set `setLoggingLevel` on the config object to enable logging:

```java
File targetFolder = new File("d:\\__COUNTLY\\java_test\\");

Config config = new Config("http://YOUR.SERVER.COM", "YOUR_APP_KEY", targetFolder)
  .setLoggingLevel(Config.LoggingLevel.DEBUG);
```

This logging level would not influence the log listener. That will always receive all the printed logs event if the logging level is "OFF."

### Log Listener

To listen to the SDK's internal logs, you can call `setLogListener` on the `Config` Object. If set, SDK will forward its internal logs to this listener regardless of SDK's `loggingLevel` .

```java
config.setLogListener((logMessage, logLevel) -> {
  //print log
});
```

## Crash Reporting

The Countly Java SDK has the ability to collect [crash reports](https://support.countly.com/hc/en-us/articles/4404213566105), which you may examine and resolve later on the server. The SDK can collect unhandled exceptions by default if the consent for crash reporting is given. You can reach all crash-related functionality from the returned interface on:

```java
Countly.instance().crashes()
```

### Automatic Crash Handling

Automatic crash handling is enabled by default. To disable it call this method on the config object during initialization:

```java
config.disableUnhandledCrashReporting();
```

### Handled Exceptions

You might catch an exception or similar error during your app’s runtime. To report them use the following method:

```java
Countly.instance().crashes().recordHandledException(Throwable t);

// Or you can also add segment to be recorded with the error
Countly.instance().crashes().recordHandledException(Throwable t, Map<String, Object> segment);
```

If you have handled an exception and it turns out to be fatal to your app, you may use this call:

```java
Countly.instance().crashes().recordUnhandledException(Throwable t);

// Or you can also add segment to be recorded with the error
Countly.instance().crashes().recordUnhandledException(Throwable t, Map<String, Object> segment);
```

### Crash Breadcrumbs

Throughout your app you can leave crash breadcrumbs which would describe previous steps that were taken in your app before the crash. After a crash happens, they will be sent together with the crash report.

Following command adds crash breadcrumb:

```java
Countly.instance().crashes().addCrashBreadcrumb(String record);
```

The maximum breadcrumb limit is 100. To change the maximum limit use this method during initialization:

```java
config.setMaxBreadcrumbCount(int maxBreadcrumbCount);
```

## Events

[Events](https://support.countly.com/hc/en-us/articles/4403721560857) in Countly represent some meaningful event user performed in your application within a `Session`. Please avoid recording everything like all taps or clicks users performed. In case you do, it will be very hard to extract valuable information from generated analytics.

An `Event` object contains the following data types:

- `name`, or event key. Required. A unique string that identifies the event.
- `count` - number of times. Required, 1 by default. Like a number of goods added to the shopping basket.
- `sum` - sum of something, amount. Optional. Like a total sum of the basket.
- `dur` - duration of the event. Optional. For example how much time users spent checking out.
- `segmentation` - some data associated with the event. Optional. It's a Map\<String, Object> which can be filled with arbitrary data like {"category": "Pants", "size": "M"}. The valid data types for segmentation are: "String", "Integer", "Double", "Boolean", "Long" and "Float". All other types will be ignored.

### Recording Events

The standard way of recording events is through your `Countly` instance's `events` interface:

```java
Map<String, Object> segmentation = new HashMap<String, Object>();
segmentation.put("Time Spent", 60);
segmentation.put("Retry Attempts", 60);

Countly.instance().events().recordEvent("purchase", segmentation, 2, 19.98, 35.0);
```

The example above results in a new event being recorded in the current session. The event won't be sent to the server right away. Instead, Countly SDK will wait until one of the following happens:

- `Config.sendUpdateEachSeconds` seconds passed since begin or last update request in case of automatic session control.
- `Config.eventsBufferSize` events have been already recorded and not sent yet.
- `Session.update()` have been called by the developer.
- `Session.end()` have been called by the developer or by Countly SDK in case of automatic session control.

We have provided an example of recording a **purchase** event below. Here is a quick summary of the information with which each usage will provide us:

- Usage 1: how many times the **purchase** event occurred.
- Usage 2: how many times the **purchase** event occurred + the total amount of those purchases.
- Usage 3: how many times the **purchase** event occurred + from which countries and application versions those purchases were made.
- Usage 4: how many times the **purchase** event occurred + the total amount, both of which are also available, segmented into countries and application versions.
- Usage 5: how many times the **purchase** event occurred + the total amount, both of which are also available, segmented into countries and application versions + the total duration of those events.

**1. Event key and count**

```java
Countly.instance().events().recordEvent("purchase", 1);
```

**2. Event key, count, and sum**

```java
Countly.instance().events().recordEvent("purchase", 1, 20.3);
```

**3. Event key and count with segmentation(s)**

```java
HashMap<String, Object> segmentation = new HashMap<String, Object>();
segmentation.put("country", "Germany");
segmentation.put("app_version", 1.0);

Countly.instance().events().recordEvent("purchase", segmentation, 1);
```

**4. Event key, count, and sum with segmentation(s)**

```java
HashMap<String, Object> segmentation = new HashMap<String, Object>();
segmentation.put("country", "Germany");
segmentation.put("app_version", 1.0);

Countly.instance().events().recordEvent("purchase", segmentation, 1, 34.5);
```

**5. Event key, count, sum, and duration with segmentation(s)**

```java
HashMap<String, Object> segmentation = new HashMap<String, Object>();
segmentation.put("country", "Germany");
segmentation.put("app_version", 1.0);

Countly.instance().events().recordEvent("purchase", segmentation, 1, 34.5, 5.3);
```

Those are only a few examples of what you can do with events. You may extend those examples and use Country, app_version, game_level, time_of_day, and any other segmentation that will provide you with valuable insights.

### Timed Events

There is also a special type of `Event` supported by Countly - timed events. Timed events help you to track long continuous interactions when keeping an `Event` instance is not very convenient.

The basic use case for timed events is following:

- User starts playing a level "37" of your game, you call `Countly.instance().events().startEvent("LevelTime")` to start tracking how much time a user spends on this level. Also keep your segmentation values in a map like

```java
HashMap<String, Object> segmentation = new HashMap<String, Object>();
segmentation.put("level", 37);
```

- Then, something happens when the user is at that level; for example, the user buys some coins. Along with the regular "Purchase" event, you decide you want to segment the "LevelTime" event with purchase information. While ending the event, you also pass the sum value as the purchase amount to the function call.
- Once the user stops playing, you need to stop this event and call: `Countly.instance().events().endEvent("LevelTime",segmentation, 1, 9.99)`
- If you decide to cancel the event you can call: `Countly.instance().events().cancelEvent("LevelTime")`

Once this event is sent to the server, you'll see:

- how much time users spend on each level (duration per `level` segmentation);
- which levels are generating the most revenue (sum per `level` segmentation);
- which levels are not generating revenue at all since you don't show ad there (0 sums in `level` segmentation).

With timed events, there is one thing to keep in mind: you have to end timed event for it to be recorded. Without `endEvent("LevelTime")` call, nothing will happen.

## Sessions

Session tracking is a tool to track the specific time period that the end user is using the application. It is a timeframe with a start and end.

### Manual Sessions

Session tracking does not happen automatically. It has to be started. After that the elapsed session duration will be sent every 60 seconds.

`Session` lifecycle methods include:

- `session.begin()` must be called when you want to send begin session request to the server. This request contains all device metrics: device, model, carrier, etc.
- `session.update()` can be called to send a session duration update to the server along with any events, user properties, and any other data types supported by Countly SDK. Called each Config.sendUpdateEachSeconds seconds automatically. It can also be called more often manually.
- `session.end()` must be called to mark the end of the session. All the data recorded since the last `session.update()` or since `session.begin()` in case no updates have been sent yet, is sent in this request as well.

## View Tracking

You can track the views of your application with the Java SDK. With views feature, you can also create [flows](https://support.countly.com/hc/en-us/articles/4444616740249) to see view transitions. Public interface of the views can be accessed via:

```java
Countly.instance().views()
```

### Manual View Reporting

The SDK provides various ways to track views. You can have a single view at a given time or track multiple views according to your needs. Each view would have its own unique view ID which could be used for manipulating the view further.

#### Auto Stopped Views

An easy way to track views is with using the auto stopped views. These views would stop if another view starts. You can start an auto stopped view with or without segmentation like this:

```java
// without segmentation, use view id for further manipulation of views
String viewID = Countly.instance().views().startAutoStoppedView("View Name");
  
// Or with segmentation
Map<String, Object> viewSegmentation = new HashMap<>();
viewSegmentation.put("Cats", 123);
viewSegmentation.put("Moons", 9.98d);
viewSegmentation.put("Moose", "Deer");

// use view id for further manipulation of views
String view2ID = Countly.instance().views().startAutoStoppedView("View Name", viewSegmentation);
```

#### Regular Views

As opposed to the "auto stopped views", with regular views you can have multiple of them started at the same time, and then you can control them independently.

You can start a view that would not close when another view starts, like this:

```java
Countly.instance().views().startView("View Name");
```

While manually tracking views, you may add your custom segmentation to them like this:

```java
Map<String, Object> viewSegmentation = new HashMap<>();
viewSegmentation.put("Cats", 123);
viewSegmentation.put("Moons", 9.98d);
viewSegmentation.put("Moose", "Deer");

Countly.instance().views().startView("View Name", viewSegmentation);
```

These views would also return a string view ID when they are called.

#### Stopping Views

You can stop a view with its name or its view ID. To stop it with its name:

```java
Countly.instance().views().stopViewWithName("View Name");
```

You can provide a segmentation while doing so:

```java
Map<String, Object> viewSegmentation = new HashMap<>();
viewSegmentation.put("Cats", 123);
viewSegmentation.put("Moons", 9.98d);
viewSegmentation.put("Moose", "Deer");

Countly.instance().views().stopViewWithName("View Name", viewSegmentation);
```

If there are multiple views with the same name then `stopViewWithName` would close the one that has started first. These views would have different identifiers even though their names are same.

To stop a view with its view ID:

```java
Countly.instance().views().stopViewWithID("View ID");
```

You can provide a segmentation while doing so:

```java
Map<String, Object> viewSegmentation = new HashMap<>();
viewSegmentation.put("Cats", 123);
viewSegmentation.put("Moons", 9.98d);
viewSegmentation.put("Moose", "Deer");

Countly.instance().views().stopViewWithID("View ID", viewSegmentation);
```

You can also stop all running views at once with a segmentation:

```java
Map<String, Object> viewSegmentation = new HashMap<>();
viewSegmentation.put("Cats", 123);
viewSegmentation.put("Moons", 9.98d);
viewSegmentation.put("Moose", "Deer");

Countly.instance().views().stopAllViews(viewSegmentation); // pass null if no segmentation
```

#### Pausing and Resuming Views

If you are starting multiple views at the same time it might be necessary for you to pause some views while others are still continuing. This can be achieved by using the unique identifier you get while starting a view.

To pause a view with its ID:

```java
Countly.instance().views().pauseViewWithID("View ID");
```

To resume a view with its ID:

```java
Countly.instance().views().resumeViewWithID("View ID");
```

#### Adding Segmentation to Started Views

You can add segmentation values to a view before it ends. This can be done as many times as desired and the final segmentation that will be send to the server would be the cumulative sum of all segmentations. However if a certain segmentation value for a specific key has been updated, the latest value will be used.

To add segmentation to a view using its view ID:

```java
String viewID = Countly.instance().views().startView("View Name");
Map<String, Object> viewSegmentation = new HashMap<>();
viewSegmentation.put("Cats", 123);
viewSegmentation.put("Moons", 9.98d);
viewSegmentation.put("Moose", "Deer");

Countly.instance().views().addSegmentationToViewWithID(viewID, viewSegmentation);
```

To add segmentation to a view using its name:

```java
String viewName = "View Name";
Countly.instance().views().startView(viewName);
Map<String, Object> viewSegmentation = new HashMap<>();
viewSegmentation.put("Cats", 123);
viewSegmentation.put("Moons", 9.98d);
viewSegmentation.put("Moose", "Deer");

Countly.instance().views().addSegmentationToViewWithName(viewName, viewSegmentation);
```

## Device ID Management

A device ID is a unique identifier for your users. You may specify the device ID yourself or allow the SDK to generate it. When providing one yourself, keep in mind that it has to be unique for all users. Some potential sources for such an id may be the users username, email or some other internal ID used by your other systems.

### Retrieving Current Device ID

You may want to see what device id and device id type Countly is assigning for the specific device. For that, you may use the following calls. Current device id types are 'DEVELOPER_SUPPLIED', 'SDK_GENERATED'.

```java
Countly.instance().deviceId().getID() // will return String
Countly.instance().deviceId().getType() // will return DeviceIdType enum
```

### Changing Device ID

You can change the device ID of an user with setID method:

```java
Countly.instance().deviceId().setID("newId");
```

This method's effect on the server will be different according to the type of the current ID stored in the SDK at the time you call it:

- If current stored ID is `DeviceIdType.SDK_GENERATED` then in the server all the information recorded for that device ID will be merged to the new ID you provide and old user with the `DeviceIdType.SDK_GENERATED` ID will be erased.
- If the current stored ID is `DeviceIdType.DEVELOPER_SUPPLIED` then in the server it will also create a new user with this new ID if it does not exist.

> [!NOTE]
> If you need a more complicated logic or using the SDK version 24.1.0 and below then you will need to use this method mentioned [here](#extended-device-id-management) instead.

NOTE: The call will reject invalid device ID values. A valid value is not null and is not an empty string.

### Device ID Generation

When initializing Countly, If no custom ID is provided, the Countly Java SDK generates a unique device ID. The SDK uses a random UUID string for the device ID generation. For example, after you init the SDK without providing a custom id, this call will return something like this:

```java
Countly.instance().deviceId().getID(); // CLY_1930183b-77b7-48ce-882a-87a14056c73e
```

## User Location

You can track your users' location with Countly Java SDK. This information can then be used for various tasks in your Countly server, like creating cohorts or sending push notifications depending on the location. You can only provide these four parameters regarding a user's location:

- Country code in the two-letter, ISO standard, e.g. "en-US", "zh-CN"
- City name (must be set together with the country code), e.g. "Reykjavik"
- Latitude and longitude values, separated by a comma, e.g. "56.42345,123.45325"
- Your user’s IP address, e.g. "192.168.1.1"

### Setting Location

If you set the user location during SDK initialization it will be sent to the server during the start of the user session:

```java
config.setLocation(countryCode, city, gpsCoordinates, ipAddress);
```

As server side location calculations depends on the location info coming at the beginning of a user session, providing this info at init time is recommended.

If you get your users' location info after SDK initialization, you can still provide them with the following call:

```java
//set user location
String countryCode = "us";
String city = "Houston";
String latitude = "29.634933";
String longitude = "-95.220255";
String ipAddress = null; // IP address must only be provided during init.

Countly.instance().location().setLocation(countryCode, city, latitude + "," + longitude, ipAddress);
```

Here you if you don't want to set specific fields, you should set them to null.

When these values are set, a separate request will be created to send them to the server and these values would be cached for location tracking later, so at the start of the next user session they would be used in server side calculations.

### Disabling Location

To turn off location tracking during init, use this method. Otherwise the location tracking is enabled by default:

```java
config.disableLocation();
```

To turn off location tracking after init you can use this method:

```java
Countly.instance().location().disableLocation();
```

This action will erase the cached location data from the device and the server.

## Remote Config

Remote config allows you to modify the app by requesting key-value pairs from the Countly server. The returned values can be changed based on the users. For more details, please see the Remote Config [documentation](https://support.countly.com/hc/en-us/articles/9895605514009-Remote-Config). It is accessible through `Countly.instance().remoteConfig()` interface. Remote config values are stored when downloaded unless they are deleted. Also, if values downloaded with full update, stored values are overwritten by newly downloaded values.;

### Downloading values

#### Automatic Remote Config Triggers

Automatic remote config triggers are disabled by default so there is no need for disable action. If you enable it by `enableRemoteConfigAutomaticTriggers`, the remote config values are going to be fully updated.

```java
Config config = new Config(COUNTLY_SERVER_URL, COUNTLY_APP_KEY, sdkStorageRootDirectory);
config.enableRemoteConfigAutomaticTriggers();
...
```

Remote configs are going to be downloaded from scratch in these triggers:

- Just after initialization of the Countly Java SDK
- After a device id change

#### Manual Calls

There are three ways to trigger remote config value download manually:

- Manually downloading all keys
- Manually downloading specific keys
- Manually downloading, omitting (everything except) keys.

Each of these calls also has an optional RCDownloadCallback callback parameter which would be called when the download has finished.

`downloadAllKeys` is the same as the automatic update - it replaces all stored values with the ones from the server (all locally stored values are deleted and replaced with new ones).

Or downloading values of only specific keys might be needed. To do so, calling `downloadSpecificKeys` to download new values for the specific keys would update only those keys which are provided with a String array.

Or downloading values of only a few keys might not be needed. To do so, calling `downloadOmittingKeys` would update all values except the provided keys. The keys are provided with a String array.

**All Keys**

```java
Countly.instance().remoteConfig().downloadAllKeys((requestResult, error, fullValueUpdate, downloadedValues) -> {
  if(requestResult.equals(RequestResult.Success){
    //do sth
  }
});
```

**Include Keys**

```java
Countly.instance().remoteConfig().downloadSpecificKeys(String[] keysToInclude, (requestResult, error, fullValueUpdate, downloadedValues) -> {
  if(requestResult.equals(RequestResult.Success){
    //do sth
  }
});
```

**Omit Keys**

```java
Countly.instance().remoteConfig().downloadOmittingKeys(String[] keysToOmit, (requestResult, error, fullValueUpdate, downloadedValues) -> {
  if(requestResult.equals(RequestResult.Success){
    //do sth
  }
});
```

When making requests with an "keysToInclude" or "keysToOmit" array, if those arrays are empty or null, they will function the same as a `downloadAllKeys` request and will update all the values. This means it will also erase all keys not returned by the server.

### Accessing Values

There is two way to access remote config values. Either all values can be gathered, or a value can be obtained for a specific key.

```java
//Which will return map of all stored remote config values
Map<String,RCData> allValues = Countly.instance().remoteConfig().getValues();
Object valueOfKey = allValues.get("key").value;
```

RCData looks like this:

```java
class RCData {
  //value that is downloaded from the server for that key
  Object value;
  //metadata about ownership of the value
  //it is false when device id changed but that key's value is not updated
  boolean isCurrentUsersData;
}
```

Why value is in Object class? Because all data types supported by JSON can be a stored. For example it can be a JSONArray, JSONObject, Integer, Boolean, Float, String, Double, Long. So it is needed to cast to appropriate data type. If value is null then there is no value for that key found.

To get a value's of a specific key:

```java
RCData data = Countly.instance().remoteConfig().getValue("key");
RCData data1 = Countly.instance().remoteConfig().getValue("key1");
RCData data2 = Countly.instance().remoteConfig().getValue("key2");
JSONObject json = (JSONObject) data.value;
JSONArray jArray = (JSONArray) data1.value;
Integer intValue = (Integer) data2.value;
```

### Clearing Stored Values

Clearing the remote config values might be needed at some case, so by this call you can clean the remote config values:

```java
Countly.instance().remoteConfig().clearAll();
```

### Global Download Callbacks

A callback function might be needed after remote config values downloaded. Remote config download callback functions can be registered during initialization of Countly or via remoteConfig interface.

```java
//during initialization
Config config = new Config(COUNTLY_SERVER_URL, COUNTLY_APP_KEY, sdkStorageRootDirectory);
config.remoteConfigRegisterGlobalCallback(RCDownloadCallback callback);
...
```

RCDownloadCallback is called when the remote config download request is finished, and it would have the following parameters:

- `rResult`: RequestResult Enum (either Error, Success or NetworkIssue)
- `error`: String (error message. "null" if there is no error)
- `fullValueUpdate`: boolean ("true" - all values updated, "false" - a subset of values updated)
- `downloadedValues`: Map\<String, RCData> (the whole downloaded remote config values from server)

```java
RCDownloadCallback {
  void callback(RequestResult rResult, String error, boolean fullValueUpdate, Map<String, RCData> downloadedValues);
}
```

Via remoteConfig interface, already registered callback can be also removed

```java
//register a download callback
Countly.instance().remoteConfig().registerDownloadCallback(RCDownloadCallback callback);

//remove already registered download callback
Countly.instance().remoteConfig().removeDownloadCallback(RCDownloadCallback callback);
```

### A/B Testing

User's participation in [A/B](https://support.countly.com/hc/en-us/articles/4416496362393) (Countly 26.01 and earlier) [A/B](https://support.countly.com/hc/en-us/articles/30510236105756) (Countly 27.0 and later) tests can be accessed from the Remote Config feature in multiple ways. Possible ways to enroll or remove your users for A/B tests are listed below.

#### Enrollment on Download

Enrollment to A/B tests can be done automatically when downloading remote config values. This can be enabled on the initialization of the Countly.

```java
//during initialization
Config config = new Config(COUNTLY_SERVER_URL, COUNTLY_APP_KEY, sdkStorageRootDirectory);
config.enrollABOnRCDownload();
...
```

#### Enrollment on Access

A/B tests can be enrolled while getting remote config values from storage. If there is no key exists functions does not enroll user to A/B tests:

```java
//This call returns RCData, works same way with non-enrolling variant getValue 
Countly.instance().remoteConfig().getValueAndEnroll(String key); 
  
//This call returns Map<String,RCData>, works same way with non-enrolling variant getValues 
Countly.instance().remoteConfig().getAllValuesAndEnroll();
```

#### Enrollment on Action

To enroll a user into the A/B tests for the given keys following method should be used:

```java
Countly.instance().remoteConfig().enrollIntoABTestsForKeys(String[] keys);
```

Keys array is the required parameter. If it is not given this function does nothing.

#### Exiting A/B Tests

To remove users from A/B tests of certain keys, following function should be used:

```java
Countly.instance().remoteConfig().exitABTestsForKeys(String[] keys);
```

Keys array is the required parameter. If it is not given, user is going to be removed from all tests.

## User Feedback

You can receive feedback from your users with NPS, Survey and Rating, Feedback Widgets.

The Rating Feedback Widget, allows users to rate using the 1 to 5 rating system as well as leave a text comment. Survey and NPS Feedback Widgets allow for even more textual feedback from users.

### Feedback Widgets

> [!NOTE]
> Feedback Widgets is a [Countly Enterprise](https://countly.com/enterprise) plugin.

It is possible to display 3 kinds of feedback widgets: [NPS](https://support.countly.com/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-#h_01HAY62C2QB9K7CRDJ90DSDM0D) (Countly 26.01 and earlier) [NPS](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later), [Survey](https://support.countly.com/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-#h_01HAY62C2Q965ZDAK31TJ6QDRY) (Countly 26.01 and earlier) [Survey](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later) and [Rating](https://support.countly.com/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-#h_01HAY62C2R4S05V7WJC5DEVM0N) (Countly 26.01 and earlier) [Rating](https://support.countly.com/hc/en-us/articles/30535855337756) (Countly 27.0 and later). All widgets have their generated URL to be shown in a webview and should be approached using the same methods.

For more detailed information about Feedback Widgets, you can refer to [here](https://support.countly.com/hc/en-us/articles/4652903481753-Feedback-Overview) (Countly 26.01 and earlier) [here](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later).

> [!WARNING]
> Before any feedback widget can be shown, you need to create them in your Countly dashboard.

#### Getting Available Widgets

After you have created widgets at your dashboard you can reach their related information as a list, corresponding to the current user's device ID, by providing a callback to the getAvailableFeedbackWidgets method, which returns the list as the first parameter and error as the second:

```java
Countly.instance().feedback().getAvailableFeedbackWidgets((retrievedWidgets, error) -> {
  // handle error
  // do something with the returned list here like pick a widget and then show that widget etc...
});
```

The objects in the returned list would look like this:

```java
class CountlyFeedbackWidget {
  public String widgetId;
  public FeedbackWidgetType type;
  public String name;
  public String[] tags;
}
```

Here all the values are same with the values that can be seen at your Countly server like the widget ID, widget type, widget name and the tags you have passed while creating the widget. Tags can contain information that you would like to have in order to keep track of the widget you have created. Its usage is totally left to the developer.

Potential 'type' values are:

```java
FeedbackWidgetType {survey, nps, rating}
```

#### Presenting A Widget

If your application is a JavaFX application and you have added the `ly.count.sdk:java-ui` artifact, the SDK can fetch the widget list, pick a widget and show it as a card in one call:

```java
CountlyWebView.presentNPS(stage);
CountlyWebView.presentSurvey(stage, "onboarding");
CountlyWebView.presentRating(stage, "", () -> System.out.println("dismissed"));
```

The first parameter is the window the card belongs to. The second is a widget ID, a widget name or one of the widget's tags; leave it out, or pass an empty string, to show the first available widget of that type. The optional callback runs once when the card is gone, and also when no widget matched or the list could not be retrieved. These calls are safe from any thread.

To show a widget you picked from the list yourself:

```java
Countly.instance().feedback().getAvailableFeedbackWidgets((retrievedWidgets, error) -> {
  if (error != null || retrievedWidgets.isEmpty()) {
    return;
  }
  CountlyWebView.presentFeedbackWidget(stage, retrievedWidgets.get(0), () -> System.out.println("closed"));
});
```

The card takes the size the widget asks for and is anchored the way that widget type is anchored on the web: an NPS at the bottom centre, a survey at the side its appearance settings say, and a rating as a centred card. By default cards are laid out inside the application window and move with it; see [Display Options](#display-options) for the alternatives.

To show the widget in a web view of your own instead, construct its URL. Pass the size of the area you will show it in, so the widget can lay itself out against it:

```java
String widgetUrl = Countly.instance().feedback().constructFeedbackWidgetUrl(chosenWidget, width, height);
```

Your web view then has to react to the page's own signals: a navigation to `https://countly_action_event/` with `cly_widget_command=1` and `close=1` means the widget was closed, a link carrying `cly_x_int=1` should be opened in the system browser, and the page posts `resize_me` messages with the card size it needs. The `java-ui` artifact handles all of these for you.

#### Manual Reporting

There might be some cases where you might want to use the native UI or a custom UI you have created. At those times you would want to request all the information related to that widget and then report the result manually. You can see more information about manual reporting from [here](https://support.countly.com/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HABT18WT0D08H8DR2BAD77T2).

> [!NOTE]
> For a sample integration, have a look at our [sample code](https://github.com/Countly/countly-sdk-java/blob/master/app-java/src/main/java/ly/count/java/demo/Example.java) at our github repo.

##### Getting Feedback Widget Data

Initial steps for manually reporting your widget results, first you would need to retrieve the available widget list with the `getAvailableFeedbackWidgets` method. After that you would have a list of possible `CountlyFeedbackWidget` objects. You would pick the widget you want to display and pass that widget object to the function below as the first parameter. Second parameter is a callback that would return the widget data as first parameter and the error as second:

```java
Countly.instance().feedback().getFeedbackWidgetData(chosenWidget, (retrievedWidgetData, error) -> {
  // handle data and error here
});
```

Here the retrievedWidgetData would yield to a JSON Object with all of the information you would need to present the widget by yourself.

> [!NOTE]
> For how this retrievedWidgetData would look like and in depth information on this topic please check our detailed article [here](https://support.countly.com/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HABT18WT0D08H8DR2BAD77T2).

##### Reporting Widget Result Manually

After you have collected the required information from your users with the help of the `retrievedWidgetData` you have received, you would then package the responses into a Map\<String, Object>, and then pass it (reportedResult) together with the widget object you picked from the retrieved widget list (widgetToReport) and the `retrievedWidgetData` to report the feedback result with the following call:

```java
//this contains the reported results
Map<String, Object> reportedResult = new HashMap<>();

//
// You would fill out the results here. That step is not displayed in this sample check the detailed documentation linked above
//

//report the results to the SDK
Countly.instance().feedback().reportFeedbackWidgetManually(widgetToReport, retrievedWidgetData, reportedResult);
```

If the user would have closed the widget, you would report that by passing a "null" as the reportedResult.

## Content Zone

The Content Zone feature enhances user engagement by delivering various types of content blocks, such as in-app messaging or user engagement prompts, by utilizing Journeys. These content blocks are dynamically served from the Content Builder on the server, so users receive relevant and up-to-date information.

> [!NOTE]
> For learning how you can use Journeys & Content Builder to create In-App messages you can check [this](https://support.countly.com/hc/en-us/articles/18995770340380) article.

Content is fetched by the core SDK and drawn by the `ly.count.sdk:java-ui` artifact (Java 17 and JavaFX 20 or newer, see [Adding the JavaFX UI](#adding-the-javafx-ui)), or by a display of your own. Enable the feature when initializing the SDK:

```java
Config config = new Config("http://YOUR.SERVER.COM", "YOUR_APP_KEY", targetFolder)
  .enableFeatures(Config.Feature.Sessions, Config.Feature.Events, Config.Feature.Content);

Countly.instance().init(config);
```

Then, from your JavaFX application, enter the content zone:

```java
CountlyWebView.enableContentZone();
```

This call registers the JavaFX display, retrieves and shows any available content for the user, and regularly checks whether new content is available. Content is placed against the window your application is using and follows it if it is moved to another monitor. If your application has several windows, pass the one content should follow:

```java
CountlyWebView.enableContentZone(myWindow);
```

The events a content block records are sent to the server right away, so a Journey can react to them. Only one content block or feedback widget is on screen at a time.

If consent is required, this feature uses the `Config.Feature.Content` consent.

### Fine Tuning Content

Content checks happen every 30 seconds by default. The interval can be changed while initializing the SDK; values below 15 seconds are ignored:

```java
config.content.setZoneTimerInterval(60); // in seconds
```

If you need to trigger a Journey and display its content after a specific user action, you can use the method below to flush the event queue and check again right away:

```java
Countly.instance().content().refreshContentZone();
```

When you want to exit the content zone and stop the SDK from checking for available content, use this method. A content block that is already on screen stays there so the user can finish with it:

```java
CountlyWebView.disableContentZone();
```

While building content you can show one specific content block by its ID, bypassing the server's targeting:

```java
Countly.instance().content().previewContent("CONTENT_ID");
```

### Content Triggers

From version 26.12.0, the SDK shows the content of a journey or a campaign right after the action that starts it. The server sends the list of these actions, the content triggers, with the [SDK behavior settings](#sdk-behavior-settings). When your application records one of them while the content zone is entered, the SDK sends its queued requests and asks for the content at once, instead of waiting for the next content check.

A content trigger can be:

- an event, by its key,
- a view, when it starts or when it ends,
- the start of a session,
- a change of user properties,
- a handled exception.

For the same content trigger, the SDK asks for content at most once in 10 seconds. When a journey starts on any view, any user property change, or any error, this limit is 60 seconds. If none of the queued requests can be sent for 2.5 seconds, for example while the backoff mechanism holds them back, the SDK does not ask for the content, and the next regular content check gets it. If the server has no content yet, the SDK asks again after 1 second, up to 3 requests in total.

Content triggers arrive with the SDK behavior settings, so they need the settings updates to be on. When the server sends no content triggers, or when you turn them off, only the event keys and view names in the Journey Trigger Events and Journey Trigger Views settings of SDK Manager make the SDK ask for content in this way.

To turn content triggers off:

```java
config.content.disableAutoContentTriggers();
```

This call is experimental, and it can change in a future release.

### Content Callbacks

To get informed when a user closes or completes a content block you can register a global content callback during SDK initialization:

```java
config.content.setGlobalContentCallback(callback);
```

```java
interface ContentCallback {
  void onContentCallback(ContentStatus contentStatus, Map<String, Object> contentData);
}
```

The `contentStatus` will indicate either `COMPLETED` or `CLOSED`, and `contentData` holds the parameters the content block sent along when it ended.

### Handling Links

By default, a link in a content block or a Feedback Widget is opened in the system browser: through `java.awt.Desktop` on macOS and Windows, and on Linux through the desktop's own launchers (`xdg-open` and its relatives; set the `BROWSER` environment variable to force a particular browser). A link that also carries `&close=1` closes the content block when it is opened.

If you would rather route links yourself, for example to send your own deep links straight to the correct screen, provide a handler during initialization. Return `true` when your application has handled the URL. Returning `false`, or not providing a handler, makes the SDK open the URL as usual. The handler is consulted for Feedback Widget links as well.

```java
config.content.setContentUrlHandler(url -> {
  if (url.startsWith("myapp://")) {
    navigateToScreen(url); // route the deep link inside your app
    return true;
  }
  return false; // let the SDK open the link
});
```

### Display Options

By default, content blocks and feedback widget cards are laid out inside the application window, as borderless windows that belong to it and move with it. To lay them out over the work area of the screen the application is on instead, where they stay in place and on top when the application window moves, set this once before anything is shown:

```java
CountlyWebView.setShowWidgetsWithinApp(false);
```

Inside the application window, a content block that covers the whole window is clipped to rounded corners so it does not paint past the corners of your window. The default radius is 10 pixels; match it to your window, or pass `0` for square windows:

```java
CountlyWebView.setOverlayCornerRadius(12);
```

If a widget or a content block does not look the way it should, turn on page diagnostics to log what each page managed to load, including failed images and font loading status:

```java
CountlyWebView.setWebViewDiagnosticsEnabled(true);
```

### Using Your Own Display

`CountlyWebView` is a convenience for JavaFX. To draw content with another toolkit, implement `ly.count.sdk.java.internal.ContentDisplay` and register it before entering the content zone:

```java
Countly.instance().content().setContentDisplay(myDisplay);
Countly.instance().content().enterContentZone();
```

```java
interface ContentDisplay {
  // the width and height, in pixels, of the area content will be laid out on
  ContentScreen getScreen();
  // show the block; call onClosed exactly once when it is gone, also when it could not be shown
  void present(ContentData content, ContentCloseCallback onClosed);
}
```

A display must call the `onClosed` callback it is handed exactly once, otherwise the content zone never resumes fetching. Events the content asks to record are handed to `Countly.instance().content().recordContentEvents(eventsJson)`.

## User Profiles

For information about User Profiles, review [this documentation](http://resources.count.ly/docs/user-profiles). You can access user profiles via `Countly.instance().userProfile()`.

### Setting User Properties

If a property is set as an empty string, it will be deleted from the user on server side.

#### Setting Custom Values

To set custom properties, call setProperty(). To send modification operations, call the corresponding methods and ensure to call `Countly.instance().userProfile().save()` to send the configured user properties to the server after setting them:

```java
Countly.instance().userProfile().setProperty("mostFavoritePet", "dog");
Countly.instance().userProfile().increment("phoneCalls"); // increments by 1
Countly.instance().userProfile().pushUnique("tags", "fan");
Countly.instance().userProfile().pushUnique("skill", "singer");
Countly.instance().userProfile().save();
```

#### Setting Predefined Values

The Countly Java SDK allows you to upload specific data related to a user to the Countly server. You may set the following predefined data for a particular user:

- **Name**: Full name of the user.
- **Username**: Username of the user.
- **Email**: Email address of the user.
- **Organization**: Organization the user is working in.
- **Phone**: Phone number.
- **Picture**: Picture path for the user’s profile.
- **Gender**: Gender of the user (use only single char like ‘M’ for Male and ‘F’ for Female).
- **BirthYear**: Birth year of the user.

The SDK allows you to upload user details using the methods listed below.

To set standard properties, call respective methods and ensure to call `Countly.instance().userProfile().save()` to send the configured user properties to the server after setting them:

```java
Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.NAME, "Firstname Lastname");
Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.EMAIL, "test@test.com");
Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.USERNAME, "nickname");
Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.ORGANIZATION, "Tester");
Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.PHONE, "+123456789");
Countly.instance().userProfile().save();
```

### Setting User Picture

You can either upload a profile picture by this call:

```java
Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.PICTURE, BYTE_IMAGE)
```

or you can provide a picture url or local file path to set (only JPG, JPEG files are supported by the Java SDK):

```java
Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.PICTURE_PATH, String)
```

### User Property Modificators

Here is the list of property modificators:

```java
//set a custom property
Countly.instance().userProfile().setProperty("money", 1000);
//increment money by 50
Countly.instance().userProfile().incrementBy("money", 50);
//multiply money with 2
Countly.instance().userProfile().multiply("money", 2);
//save maximum value
Countly.instance().userProfile().saveMax("score", 400);
//save minimum value
Countly.instance().userProfile().saveMin("time", 60);
//add property to array which can have unique values
Countly.instance().userProfile().pushUnique("currency", "dollar");
//add property to array which can be duplicate
Countly.instance().userProfile().push("currency", "dollar");
//remove value from array
Countly.instance().userProfile().pull("currency","dollar");
//set only a value
Countly.instance().userProfile().setOnce("bank","TestBank");
//save changes
Countly.instance().userProfile().save();
```

## User Consent

If your application has to ask its users for consent before it records their data, make the SDK require consent during initialization. While consent is required, a feature runs only after its consent is given, and a consent counts only for the features you enabled with `enableFeatures`:

```java
Config config = new Config("http://YOUR.SERVER.COM", "YOUR_APP_KEY", targetFolder)
  .enableFeatures(Config.Feature.Events, Config.Feature.Sessions, Config.Feature.Views)
  .setRequiresConsent(true);

Countly.instance().init(config);
```

To give consent for one or more features after initialization:

```java
Countly.onConsent(Config.Feature.Events, Config.Feature.Sessions);
```

To remove the consent of one or more features:

```java
Countly.onConsentRemoval(Config.Feature.Views);
```

Removing a consent stops only the features you name. The other features keep running with their queued data.

### Checking Whether a Feature Runs

From version 26.12.0, the feature interfaces of `Countly.instance()` (`events()`, `views()`, `crashes()`, `location()`, `userProfile()`, `remoteConfig()`, `feedback()`, `content()`, and `deviceId()`) never return `null`. Before initialization, while the consent of a feature is not given, or when a feature is not enabled, they return an interface that ignores calls until the feature runs, and passes an error to the callbacks of the calls it ignores. An interface you keep sends its calls to the feature once it runs.

To check whether a feature runs:

```java
boolean eventsRun = Countly.isTracking(Config.Feature.Events);
```

## Security and Privacy

### Parameter Tamper Protection

You may set the optional `salt` to be used for calculating the checksum of requested data, which will be sent with each request, using the `checksum` field. You will need to set the same salt on the Countly server. If the salt on the Countly server is selected, all requests will be checked for the validity of the `checksum` field before being processed.

### SSL Certificate Pinning

Public key and certificate pinning are techniques that improve communication security by eliminating the threat of [man-in-the-middle attack (MiM)](https://en.wikipedia.org/wiki/Man-in-the-middle_attack) in SSL connections

When you supply a list of acceptable SSL certificates to Countly SDK with either`config.addPublicKeyPin(String)` or `config.addCertificatePin(String)`, it will ensure that connection is made with one of the public keys specified or one of the certificates specified, respectively. Using whole certificate pinning is somewhat safer, but using public key pinning is preferred since certificates can be rotated and do expire while public keys don't (assuming you don't change your CA).

Pinning is done during init through the Config object.

The provided public key or certificate should be in PEM-encoded format.

For more information on how to acquire the public key or the certificate, have a look [here](https://support.countly.com/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HDNHXZ2Y30VG0D1TKCYPHJXT).

Here is an example of public key pinning for an example server.

```java
Config config = new Config(COUNTLY_SERVER_URL, COUNTLY_APP_KEY, sdkStorageRootDirectory)
  .addPublicKeyPin(
    "oIssIjsNsgkqhkiG9s0BAQEFAAsCAs8AMIIBCsgKCAQEtmTk89AsQboS+sMbVoOJ\n"
    + "cXsOz0TWJqNs9M00atZasr//WcNTQvmGps66hWqhYglPFH76CWlsq34aOsHXoHyS\n"
    + "zxuywsIWtp9s559bbCsPoEhL7bTZWMuu/SnJ0yOLAN3+yUxPurlFLg2TG2330+nx\n"
    + "v2n3ksuoLd/s6NXW2sUW3tpdDDgFRm3IDoTsWPG1/zVas/WNIRSNsCCoDH0seANz\n"
    + "sQIDsQAs\n")
  .addCertificatePin("MIIE6zCCA9OgAwIBAgISBOnD4DLsF/BN6DfX48OHnxJeMA0GCSqGSIb3DQEBCwUA\n"
    + "ihXZ0bqI3D3luTIsKb4ld3Fwzs9E1iajevTNNGrWWqq//1nDU0L5hqbOuoVqoWIJ\n"
    + "AQIBMIIBBAYKKwYBBAHWeQIEAgSB9QSB8gDwAHYAouK/1h7eLy8HoNZObTen3GVD\n"
    + "gPrHsflTEp2qE7kf5UGLlpbljJyyaNKLa6COi4TmHxUdc44mYglPWMd+FUp9PdZz\n"
    + "OkZ6BfFtZ8n+IQLS8u310cjEhGnCdV3c6ShkbeKL4xzphf9izDzTPMie22JIB+PM\n"
    + "/slMT7q5RS4Nkxh4w9Pp8aiQZrLsUDLLHF81+phEc/NSpaKJKt63eipTVNDssxNv\n"
    + "TxR++glpbKt+GjvR16B8ks8bssEyFrafSOefW2wrj6BIS+202VjLrv0pydMjiwDd\n"
    + "jYuULqgPlvynDMFMG+mB\n");
            
Countly.instance().init(config);
```

In case you get a `CertificateException`, which means the certificate or public key for the reached server did not match any of the provided ones. Usually, it means that the certificate you provided is wrong.

In case you still have issues, have a look [here](https://support.countly.com/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HDNJK8PAE5GEQWRFDS4KD6S6).

## Other Features and Notes

### SDK Config Parameters Explained

These are the methods that lets you set values in your Countly config object:

- **setUpdateSessionTimerDelay(int delay)** - Sets the interval, in seconds, for the automatic session update calls. Default is 60. 0 turns the time based updates off, and negative values are ignored.
- **setEventQueueSizeToSend()** - Sets the threshold for event grouping.
- **setSdkPlatform(String platform)** - Sets the SDK platform if it is used in multiple platforms. Default value is OS name.
- **setRequiresConsent(boolean requiresConsent)** - Enable GDPR compliance by disallowing SDK to record any data until corresponding consent calls are made. Default is false.
- **setMetricOverride(Map\<String, String> metricOverride)** - Mechanism for overriding metrics that are sent together with "begin session" requests and remote.
- **setApplicationVersion(String version)** - Change application version reported to Countly server.
- **setApplicationName(String name)** - Change application name reported to Countly server.
- **setLoggingLevel(LoggingLevel loggingLevel)** - Logging level for Countly SDK. Default is OFF.
- **enableParameterTamperingProtection(String salt)** - Enable parameter tampering protection.
- **setRequestQueueMaxSize(int requestQueueMaxSize)** - In backend mode set the in memory request queue size. Default is 1000.
- **enableForcedHTTPPost()** - Force usage of POST method for all requests.
- **setCustomDeviceId(String customDeviceId)** - Set device id to specific string and strategy to `DeviceIdStrategy.CUSTOM_ID`.
- **setLogListener(LogCallback logCallback)** - Add a log callback that will duplicate all logs done by the SDK.
- **enrollABOnRCDownload()** - Enables A/B tests enrollment when remote config keys downloaded
- **remoteConfigRegisterGlobalCallback(RCDownloadCallback callback)** - Register a callback to be called when remote config values is downloaded
- **enableRemoteConfigValueCaching()** - Enable caching of remote config values
- **enableRemoteConfigAutomaticTriggers()** - Enable automatic download of remote config values on triggers
- **disableLocation()** - Disable location tracking
- **setLocation(String countryCode, String city, String geoLocation, String ipAddress)** - Set location parameters to be sent with session begin
- **setMaxBreadcrumbCount(int maxBreadcrumbCount)** - To change maximum limit of crash breadcrumb
- **disableUnhandledCrashReporting()** - To disable unhandled crash reporting
- **addCustomNetworkRequestHeaders(Map\<String, String> customHeaderValues)** - Adds custom header key/value pairs to each request.
- **disableAutoSendUserProperties()** - Disable automatic sending of user properties on triggers: when an event recorded, during an internal tick, when a session call made.
- **content.setZoneTimerInterval(int seconds)** - How often the SDK checks for content while it is in a content zone. Default is 30 seconds, values below 15 are ignored.
- **content.setGlobalContentCallback(ContentCallback callback)** - Register a callback that is called when a content block is completed or closed.
- **content.setContentUrlHandler(ContentUrlHandler handler)** - Take over opening the links that content blocks and feedback widgets ask to open.
- **content.disableAutoContentTriggers()** - Turn off the [content triggers](#content-triggers).
- **setMaxKeyLength(int maxKeyLength)** - Limit the length of the keys the SDK records. There is no limit by default.
- **setSdkBehaviorSettings(String sdkBehaviorSettings)** - Provide [SDK behavior settings](#sdk-behavior-settings) to apply at initialization.
- **disableSdkBehaviorSettingsUpdates()** - Stop the SDK from requesting SDK behavior settings from the server.
- **enableRequestCompression()** - Send request bodies gzip-compressed once the server says that it accepts them.
- **disableBackoffMechanism()** - Turn off the backoff mechanism.
- **disableHealthCheck()** - Turn off the health check request.

### Example Integrations

[app-java](https://github.com/Countly/countly-sdk-java/tree/master/app-java) module contains example use cases for the Countly Java SDK

- [Example](https://github.com/Countly/countly-sdk-java/blob/master/app-java/src/main/java/ly/count/java/demo/Example.java) is a java application that covers most of the functionalities.

- [BackendModeExample](https://github.com/Countly/countly-sdk-java/blob/master/app-java/src/main/java/ly/count/java/demo/BackendModeExample.java) is a java application of an example usage of the BackendMode

[app-javafx](https://github.com/Countly/countly-sdk-java/tree/staging/app-javafx) module contains example use cases for the Countly Java SDK with a GUI, showing feedback widgets and content through the `java-ui` artifact.

### SDK storage and Requests

#### Setting Event Queue Threshold

Events get grouped together and are sent either every minute or after the unsent event count reaches a threshold. By default it is 10. If you would like to change this, call:

```java
config.setEventQueueSizeToSend(6);
```

#### Setting Maximum Request Queue Size

In backend mode, the SDK keeps up to 1000 requests in memory by default, and drops the oldest request when this limit is exceeded. You can change this limit by:

```java
config.setRequestQueueMaxSize(56);
```

Outside backend mode, the stored request queue has no size limit unless the [SDK behavior settings](#sdk-behavior-settings) set one. When they do, the SDK drops the oldest requests over that size.

### Forcing HTTP POST

You can force HTTP POST request for all requests by:

```java
config.enableForcedHTTPPost();
```

### Custom HTTP Header Values

If you want to include custom header key/value pairs in each network request sent to the Countly server, you can use the addCustomNetworkRequestHeaders method during configuration:

```java
HashMap<String, String> customHeaderValues = new HashMap<>();
customHeaderValues.put("foo", "bar");

config.addCustomNetworkRequestHeaders(customHeaderValues);
```

### Custom Metrics

> [!WARNING]
> This functionality is available since SDK version 22.09.1.

During some specific circumstances, like beginning a session or requesting remote config, the SDK is sending device metrics.

It is possible for you to either override the sent metrics (like the application version for some specific variant) or provide either your own custom metrics. If you are providing your own custom metrics, you would need your own custom plugin server-side which would interpret it appropriately. If there is no plugin to handle those custom values, they will be ignored.

```java
Map<String, String> metricOverride = new HashMap<>();
metricOverride.put("SomeKey", "123");
metricOverride.put("_locale", "xx_yy");

Config config = new Config(COUNTLY_SERVER_URL, COUNTLY_APP_KEY, targetFolder)
  .setMetricOverride(metricOverride);

Countly.instance().init(config);
```

For more information on the specific metric keys used by Countly, check [here](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HABT18WWYQ2QYPZY3GHZBA9B).

### SDK Internal Limits

The SDK can limit the length of the keys you record, so that your application does not send unintentionally large data to the server. Longer keys are truncated. You can check the exact data each limit affects [here](https://support.countly.com/hc/en-us/articles/9290669873305#sdk_internal_limits).

#### Key Length

Limits the length of event keys, view names, segmentation keys, custom user property keys, and the keys of custom user property modifiers. There is no limit by default, and the value must be at least 1:

```java
config.setMaxKeyLength(128);
```

The key length limit of the SDK behavior settings overrides this value. The other internal limits, for value size, segmentation value count, stack trace lines per thread, and stack trace line length, apply only when the SDK behavior settings set them. The breadcrumb count can also be set with `setMaxBreadcrumbCount`. Backend mode does not apply these limits.

### Request Compression

From version 26.12.0, the SDK can send request bodies gzip-compressed, so that your application uploads less data. Compression is off by default. To turn it on:

```java
config.enableRequestCompression();
```

The SDK compresses requests only after the SDK behavior settings answer of your server says that the server accepts compressed requests. Older servers keep getting plain requests, so you can turn compression on before you upgrade your server. Because the permission comes with the SDK behavior settings, compression needs the settings updates to be on, and it does not apply in backend mode.

The SDK compresses only the bodies of HTTP POST requests from 1 KB to 1 MB, and only when the compressed body is smaller. It sends a request with HTTP POST when the request, together with the server URL, is about 1,024 characters or longer, or every request when you force HTTP POST. Requests that upload a profile picture are never compressed.

If the server, or a proxy in front of it, does not accept a compressed request, the SDK sends plain requests until the next SDK behavior settings answer allows compression again, or until the next initialization.

### Interacting with the Internal Request Queue

When recording events or user activities, requests are not always sent to the server immediately. They may be batched together for efficiency or delayed due to lack of network connectivity.

You can force the SDK to try to send the requests immediately. The SDK then packs the queued events into a request and starts sending the request queue, without waiting for the next timer tick. During a backoff pause, or while the SDK behavior settings turn networking off, sending waits as usual:

```java
Countly.instance().attemptToSendStoredRequests();
```

To delete all stored requests and recorded events that are not in a request yet, use the call below. Started timed events, running views, and pending user profile changes are kept, and a request that is being sent is not stopped:

```java
Countly.instance().flushQueues();
```

In some situations, the app key might change while the request queue still contains requests from the previous application. If that application has been deleted or the server URL has changed, these outdated requests will fail and block the queue from processing further.

If you have migrated your application or server, overwrite all queued requests with the current app key. This preserves your data by sending the existing requests to the correct application. If you want to start with a clean state, or do not want the data of the old application to be imported, remove all requests that do not match the current app key:

```java
// Overwrite the app key in all queued requests with the current app key
Countly.instance().replaceAllAppKeysInQueueWithCurrentAppKey();

// Remove all queued requests that do not match the current app key
Countly.instance().removeDifferentAppKeysFromQueue();
```

`flushQueues`, `replaceAllAppKeysInQueueWithCurrentAppKey`, and `removeDifferentAppKeysFromQueue` are ignored in backend mode.

### Changing the Server URL and App Key

After initialization, you can move the SDK to another server, or make it report to another app:

```java
Countly.instance().changeServerUrl("https://your.new.server.ly");
Countly.instance().changeAppKey("NEW_APP_KEY");
```

After a server URL change, every request goes to the new server, the queued ones included. A request that is already on its way finishes at the old server. The app key, the salt, and the custom headers stay the same, so the new server must know the app key. An invalid URL is ignored, and so is an "http" URL while certificate or public key pinning is configured.

Before an app key change, the SDK closes what belongs to the old app: it stops the running views, and it queues the recorded events, the pending user profile changes, and the end of the running session under the old app key. Then, if a session was running, it begins a new one under the new app key. An empty app key, the key in use, and any call in backend mode are ignored.

Requests that are still in the queue keep the old app key, including the ones that the change queued to close the old app. `replaceAllAppKeysInQueueWithCurrentAppKey()` moves all of them to the new app, and `removeDifferentAppKeysFromQueue()` drops all of them, as shown above. Call either one only when the old app does not need that data.

After either change, the SDK fetches the SDK behavior settings from the new destination and, with automatic remote config triggers, downloads remote config again. An app key change clears the stored remote config values first, or marks them as cached when you use `enableRemoteConfigValueCaching()`. Both changes are kept in memory only: the next initialization uses the server URL and app key in the config.

### Backoff Mechanism

The SDK includes a backoff mechanism that temporarily pauses sending requests when the server is slow, which gives a busy server room to recover. It is enabled by default. When the server takes 10 seconds or longer to answer a request, the request is not older than 24 hours, and at most half of the request queue size is still queued, the SDK pauses sending for 60 seconds. The SDK behavior settings can change these values and turn the mechanism on or off. It does not apply in backend mode.

To disable it:

```java
config.disableBackoffMechanism();
```

For a detailed explanation of how the backoff mechanism works and when it triggers, see the [full documentation here](https://support.countly.com/hc/en-us/articles/9290669873305#h_05JJ9EJ330VBFVZRZEWZYSZT30).

### SDK Behavior Settings

From version 26.12.0, SDK behavior settings are enabled by default. The SDK fetches them from the server at initialization and every 4 hours by default, so changes made in SDK Manager on your server affect the SDK behavior directly. They are not used in backend mode.

The settings can control:

- switches for tracking, networking, sessions, views, custom events, crash reporting, automatic crash reporting, location, and console logging,
- the event queue size, the request queue size, the session update interval, and the settings refresh interval,
- the consent requirement, applied on the next initialization,
- the SDK internal limits for key length, value size, segmentation value count, stack trace lines per thread, stack trace line length, and breadcrumb count,
- listing filters (blacklist and whitelist) for events, segmentation keys, event specific segmentation keys, and user properties, plus a user property cache limit,
- entering the content zone at initialization, refreshing it, and its fetch interval, plus Journey Trigger Events and Journey Trigger Views,
- the backoff mechanism,
- dropping requests older than a given age.

The settings may not be applied during the first run of your application, before the first answer of the server arrives. If this matters for your case, you can provide the settings during initialization, in the same JSON format that the server sends:

```java
config.setSdkBehaviorSettings("SDK_BEHAVIOR_SETTINGS_JSON");
```

The provided settings are used only while the SDK has no stored settings, and the first answer of the server replaces them. A consent requirement given this way can be lifted by that answer, so use `setRequiresConsent(true)` for a requirement that must hold.

If you want to disable the settings updates from the server, you can prevent the SDK from making these requests. Provided or previously stored settings still apply at initialization:

```java
config.disableSdkBehaviorSettingsUpdates();
```

Content triggers, request compression, log gathering, and the connection test also depend on the SDK behavior settings answer, so they do not work while the updates are disabled.

When a setting is removed in SDK Manager, the SDK goes back to the value that you set with its `Config` call, or to its default. A value given with `setSdkBehaviorSettings` is not used for this.

#### Log Gathering

The Countly Server can ask the SDK to send its own log lines, for example while you investigate an issue on a device. When it asks, the SDK uploads its log lines, even when logging is disabled in the config. While consent is required, each line waits for the consent of the feature it belongs to, or for both the `Config.Feature.Events` and the `Config.Feature.UserProfiles` consents when it belongs to no single feature.

> [!NOTE]
> Gathered lines can contain whole requests and server replies, including the device ID and recorded data. Until the SDK knows whether the server asks for them, it holds its log lines in memory. Consider this in your privacy disclosures.

#### Connection Test

The Countly Server can also ask the SDK to run a connection test. The SDK then checks that it can reach every endpoint it uses and reports the results to the server. The report needs no consent and, like every request, carries the device ID. The test does not run while the SDK behavior settings turn networking off.

Both features are started only by the SDK behavior settings, so neither runs when you disable the settings updates, or in backend mode.

### Health Check

Once per initialization, the SDK sends a health check request to the Countly Server, which shows it in SDK Manager. It reports how many warnings and errors the SDK logged, the last request the server refused, how often the SDK paused for a slow server, how often its session, event, view, and crash methods were called, and which known problems occurred. It carries no data that your application recorded. With the `Config.Feature.Sessions` consent, it also sends the application version. While consent is required, the calls of a feature are counted only with that feature's consent. The health check is not sent in backend mode. To disable it:

```java
config.disableHealthCheck();
```

### Backend Mode

The SDK provides a special mode to transfer data to your Countly Server, called 'Backend Mode'. This mode disables the regular API of the SDK and offers an alternative interface to record user data. This alternative approach would be useful when integrated in backend scenarios or when importing data into countly from a different source.

Data recorded with this mode is kept in memory queues and is not stored persistently. This means that any data, that was not yet sent to the server when the app is closed/killed, will be lost.

#### Enabling Backend Mode

To enable Backend Mode you should create a config class and call `enableBackendMode`on this object, and later you should pass it to the `init` method.

```java
Config config = new Config("http://YOUR.SERVER.COM", "YOUR_APP_KEY", targetFolder)
  .enableBackendMode()
  .setRequestQueueMaxSize(500)
  .setLoggingLevel(Config.LoggingLevel.DEBUG);

Countly.instance().init(config);
```

If the Backend Mode is enabled the SDK stores up to a maximum of 1000 requests by default. Then when this limit is exceeded the SDK will drop the oldest request from the queue in the memory. To change this request queue limit, call `setRequestQueueMaxSize` on the `Config`object before the SDK init.

#### Recording Data

In order to record data using the SDK, users are required to provide a device ID and may optionally include a timestamp, specified in milliseconds. It is important to note that the device ID is a mandatory field and cannot be set to null or omitted.

It is also worth noting that if a timestamp value is not provided or is less than 1, the SDK will automatically update the value to the current time, specified in milliseconds. This ensures that all recorded data is accurately timestamped and prevents data duplication.

##### Recording an Event

You may record as many events as you want.

There are a couple of values that can be set when recording an event.

- **deviceID-** Device id is mandatory, it can not be empty or null.
- **key-** This is the main property which would be the identifier/name for that event. It is mandatory and it can not be empty or null.
- **count -** A whole positive numerical number value that marks how many times this event has happened. It is optional and if it is provided and its value is less than **1**, SDK will automatically set it to **1**.
- **sum -** This value will be summed up across all events in the dashboard. It is optional you may set it **null**.
- **duration -** This value is used for recording and tracking the duration of events. Set it to **0** if you don't want to report any duration.
- **segmentation -** A map where you can provide custom data for your events to track additional information. It is not a mandatory field, so you may set it to **null** or **empty**. It is a map that consists of key and value pairs. The accepted data types for the values are "String", "Integer", "Double", and "Boolean". All other types will be ignored.

Example:

```java
Map<String, Object> segment = new HashMap<String, Object>();
segment.put("Time Spent", "60");
segment.put("Retry Attempts", "60");

Countly.instance().backendM().recordEvent("device-id", "Event Key", 1, 10.5, 5.0, segment, 1646640780130L);
```

**Note:** Device ID and 'key' both are mandatory. The event will not be recorded if any of these two parameters is null or empty.;

##### Recording a View

You may record views by providing the view details in segmentation with a timestamp.

There are a couple of values that can be set when recording an event.

- **deviceID -** Device id is mandatory, if it is null or empty data will not be recorded.
- **name -** It is the name of the view and it must not be empty or null.
- **segmentation -** A map where you can provide custom data for your view to track additional information. It is not a mandatory field, you may set it to **null** or leave it **empty**. It is a map of key/value pairs and the accepted data types are "String", "Integer", "Double", and "Boolean". All other types will be ignored.
- **timestamp -** It is time in milliseconds. It is not mandatory, and you may set it to null.

Example:

```java
Map<String, Object> segmentation = new HashMap<String, Object>();
segmentation.put("visit", "1");
segmentation.put("segment", "Windows");
segmentation.put("start", "1");

Countly.instance().backendM().recordView("device-id", "SampleView", segmentation, 1646640780130L);
```

**Note:** Device ID and 'name' both are mandatory. The view will not be recorded if any of these two parameters is null or empty.

##### Recording a Crash

To report exceptions provide the following detail:

- **deviceID -** Device id is mandatory, and if it is null or not provided no data will be recorded.
- **message -** This is the main property which would be the identifier/name for that event. It should not be null or empty.
- **stacktrace -** A string that describes the contents of the call stack. It is mandatory, and should not be null or empty.
- **segmentation -** A map where you can provide custom data for your view to track additional information. It is not a mandatory field, so you may set it to **null** or leave it **empty**. It is a map of key/value pairs and the accepted data types are "String", "Integer", "Double", and "Boolean". All other types will be ignored.
- **crashDetail -** It is not a mandatory field, so you may set it to **null** or leave it **empty**. It is a map of key/value pairs. To know more about crash parameters, [click here](https://support.countly.com/hc/en-us/articles/360037753291-SDK-development-guide#01H821RTQ20M61EKN76EY6RJ84).
- **timestamp -** It is time in milliseconds. It is not mandatory, and you may set it to null.

```java
Map<String, Object> segmentation = new HashMap<String, Object>();
segmentation.put("login page", "authenticate request");

Map<String, String> crashDetails = new HashMap<String, String>();
crashDetails.put("_os", "Windows 11");
crashDetails.put("_os_version", "11.202");
crashDetails.put("_logs", "main page");

Countly.instance().backendM().recordException("device-id", "message", "stacktrace", segmentation, crashDetails, null);
```

You may also pass an instance of an exception instead of the message and the stack trace to record a crash.

For example:

```java
Map<String, Object> segmentation = new HashMap<String, Object>();
segmentation.put("login page", "authenticate request");

Map<String, String> crashDetails = new HashMap<String, String>();
crashDetails.put("_os", "Windows 11");
crashDetails.put("_os_version", "11.202");
crashDetails.put("_logs", "main page");

try {
  int a = 10 / 0;
} catch(Exception e) {
  Countly.instance().backendM().recordException("device-id", e, segmentation, crashDetails, null);
}
```

**Note:** Throwable is a mandatory parameter, the crash will not be recorded if it is null.

##### Recording Sessions

To start a session please provide the following details:

- **deviceID -** Device id is mandatory, if it is null or empty data will not be recorded.
- **metrics -** It is a map that contains device and app information as key-value pairs. It can be null or empty and the accepted data type for the pairs is "String".
- **location -** It is not a mandatory field, so you may set it to **null** or leave it **empty**. It is a map of key/value pairs and the accepted keys are "city", "country_code", "ip_address", and "location".
- **timestamp -** It is time in milliseconds. It is not mandatory, and you may set it to **null**.

Example:

```java
Map<String, String> metrics = new HashMap<String, String>();
metrics.put("_os", "Android");
metrics.put("_os_version", "10");
metrics.put("_app_version", "1.2");

Map<String, String> location = new HashMap<String, String>();
location.put("ip_address", "192.168.1.1");
location.put("city", "Lahore");
location.put("country_code", "PK");
location.put("location", "31.5204,74.3587");

Countly.instance().backendM().sessionBegin("device-id", metrics, location, 1646640780130L);
```

**Note:** In above example '_os', '_os_version' and '_app_version' are predefined metrics keys. To know more about metrics, click [here.](https://support.countly.com/hc/en-us/articles/360037753291-SDK-development-guide#01H821RTQ2TZF21BH3ZSR8XHNW)

To update or end a session please provide the following details:

- **deviceID -** Device id is mandatory, if it is null or empty no action will be taken.
- **duration -** It is the duration of a session, you may pass **0** if you don't want to submit a duration.
- **timestamp -** It is time in milliseconds. It is not mandatory, and you may set it to **null**.

Session update:

```java
double duration = 60;
Countly.instance().backendM().sessionUpdate("device-id", duration, null);
```

Session end:

```java
double duration = 20;
Countly.instance().backendM().sessionEnd("device-id", duration, 1223456767L);
```

**Note:** Java SDK automatically sets the duration to 0 if you have provided a value that is less than 0.

##### Recording User Properties

If you want to record some user information the SDK lets you do so by passing data as user details and custom properties.

- **deviceID -** Device id is mandatory, if it is null or empty no data will be recorded.
- **userProperties -** It is a map of key/value pairs and it should not be null or empty. The accepted data types as a value are "String", "Integer", "Double", and "Boolean". All other types will be ignored.
- **timestamp -** It is time in milliseconds. It is not mandatory, and you may set it to **null**.

For example:

```java
Map<String, Object> userDetail = new HashMap<>();
userDetail.put("name", "Full Name");
userDetail.put("username", "username1");
userDetail.put("email", "user@gmail.com");
userDetail.put("organization", "Countly");
userDetail.put("phone", "000-111-000");
userDetail.put("gender", "M");
userDetail.put("byear", "1991");

//custom detail
userDetail.put("hair", "black");
userDetail.put("height", 5.9);
userDetail.put("marks", "{$inc: 1}");

Countly.instance().backendM().recordUserProperties("device-id", userDetail, 0L);
```

You may also perform certain manipulations to your custom property values, such as incrementing the current value on a server by a certain amount or storing an array of values under the same property.

For example:

```java
Map<String, Object> operation = new HashMap<>();
operation.put("fav-colors", "{$push: black}");
operation.put("marks", "{$inc: 1}");

Countly.instance().backendM().recordUserProperties("device-id", operation, 0L);
```

The keys for predefined modification operations are as follows:

| Key | Description |
|---|---|
| $inc | increment used value by 1 |
| $mul | multiply value by the provided value |
| $min | minimum value |
| $max | maximal value |
| $setOnce | set value if it does not exist |
| $pull | remove value from an array |
| $push | insert value to an array |
| $addToSet | insert value to an array of unique values |

##### Recording Direct Requests

The SDK allows you to record direct requests to the server. To record a request you should provide the request data along with the device id and timestamp. Here are the details:

- **deviceID -** Device id is mandatory, so if it is null or empty no data will be recorded.
- **requestData -** It is a map of key/value pairs and it should not be null or empty. The accepted data type for the value is "String".
- **timestamp -** It is time in milliseconds. It is not mandatory, and you may set it to **null**.

For example:

```java
Map<String, String> requestData = new HashMap<>();
requestData.put("device_id", "device-id-2");
requestData.put("timestamp", "1646640780130");
requestData.put("key-name", "data");

Countly.instance().backendM().recordDirectRequest("device-id-1", requestData, 1646640780130L);
```

Values in the 'requestData' map will override the base request's respective values. In the above example, 'timestamp' and 'device_id' will be overridden by their respective values in the base request.

**Note:** 'sdk_name', 'sdk_version', and 'checksum256' are protected by default and their values will not be overridden by 'requestData'.

#### Getting the Request Queue Size

In case you would like to get the size of the request queue, you can use:

```java
int queueSize = Countly.instance().backendM().getQueueSize();
```

It will return the number of requests in the memory request queue.

### Extended Device ID Management

The SDK allows you to change the Device ID at any point in time. You can use any of the following two methods to changing the Device ID, depending on your needs.

**Changing Device ID with server merge**

In case your application authenticates users, you might want to change the ID to the one in your backend after he has logged in. This helps you identify a specific user with a specific ID on a device he logs in, and the same scenario can also be used in cases this user logs in using a different way. In this case, any data stored in your Countly server database associated with the current device ID will be transferred (merged) into the user profile with the device id you specified in the following method call:

```java
Countly.instance().deviceId().changeWithMerge("New Device Id");
```

**Changing Device ID without server merge**

You might want to track information about another separate user that starts using your app (changing apps account), or your app enters a state where you no longer can verify the identity of the current user (user logs out). In that case, you can change the current device ID to a new one without merging their data. You would call:

```java
Countly.instance().deviceId().changeWithoutMerge("New Device Id");
```

Doing it this way, will not merge the previously acquired data with the new id.

Do note that every time you change your deviceId without a merge, it will be interpreted as a new user. Therefore implementing id management in a bad way could inflate the users count by quite a lot.

## FAQ

### Where Does the SDK Store the Data?

The Countly Java SDK stores data in a directory/file structure. All SDK-related files are stored inside the directory given with **sdkStorageRootDirectory** parameter to the Config class during init. The SDK creates files for sessions, users, event queues, requests, crashes, and JSON storage to keep the device ID, migration version, etc.

### What Information Is Collected by the SDK?

The data that SDKs gather to carry out their tasks and implement the necessary functionalities is mentioned in [here](https://support.countly.com/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HJ5MD0WB97PA9Z04NG2G0AKC). It is saved locally before any of it is transferred to the server.
