---
title: "Java > Other Features and Notes > Backend Mode"
id: 360037813891
url: https://support.countly.com/hc/en-us/articles/360037813891-Java
section: "SDK Specs"
edited_at: 2026-11-30T13:35:26Z
page: ../../java.md
---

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
