---
title: "Unity (22.02.0) > Other features"
id: 13578391556121
url: https://support.countly.com/hc/en-us/articles/13578391556121-Unity-22-02-0
section: "SDK Archive"
edited_at: 2026-05-19T16:10:27Z
page: ../unity-22-02-0.md
---

## Other features

### Setting event queue threshold

In SDK configuration, you may limit the number of events that can be recorded internally by the system before they can all be sent together in one request.
Example:

```
CountlyConfiguration configuration = new CountlyConfiguration {
ServerUrl = "https://try.count.ly/",
AppKey = "YOUR_APP_KEY",
EnableConsoleLogging = true,
NotificationMode = TestMode.AndroidTestToken,
EventThreshold = 1000
};

Countly.Instance.Init(configuration);
```

Once the threshold limit is reached, the system groups all recorded events and sends them to the server.

### Checking if the SDK has been initialized

In case you would like to check if init has been called, you may use the following property:

```java
Countly.Instance.IsSDKInitialized;
```

### SDK config parameters explained

To change the Configuration, update the values of parameters in the "**CountlyConfiguration"** object. Here are the details of the optional parameters:

**DeviceId -** (Optional, string) Your Device ID. It is an optional parameter. **Example:** f16e5af2-8a2a-4f37-965d-qwer5678ui98.

Below you can find details of each parameter:

**Salt -** (Optional, string) Used to prevent parameter tampering. The default value is **NULL**.

**EnablePost -** (bool) When set to **true**, all requests made to the Countly server will be done using HTTP POST. Otherwise, the SDK sends all requests using the HTTP GET method. In some cases, if the data to be sent exceeds the 1800-character limit, the SDK uses the POST method. The default value is **false**.

**EnableTestMode -** (Optional, bool) This parameter is useful in development when you don't want to send requests to the Countly server. The default value is **false**.

**RequiresConsent -** (Optional, bool) This is useful during the app run when the user wants to opt-out of SDK features.

**EnableConsoleLogging -** (Optional, bool) This parameter is useful when you are debugging your application. When set to **true**, it basically turns on Logging.

**SessionDuration -** (Optional, int) Sets the interval (in seconds) after which the application will automatically extend the session, providing the manual session is disabled. This interval is also used to process requests in the queue. The default value is **60** (seconds).

**EventThreshold -** (Optional, int) Sets a threshold value that limits the number of events that can be recorded internally by the system before they can all be sent together in one request. Once the threshold limit is reached, the system groups all recorded events and sends them to the server. The default value is **100.**

**StoredRequestLimit -** (Optional, int) Sets a threshold value that limits the number of requests that can be stored internally by the system. The system processes these requests after every session duration interval has passed. The default value is **1000.**

**NotificationMode -** (Optional, enum) When **None**, the SDK disables Push Notifications for the device. Use an **iOS Test Token** or an **Android Test Token** for testing purposes, and in production use a **Production** **Token.** The SDK uses the supplied mode for sending Push Notifications. The default value is **None.**

**EnableAutomaticCrashReporting -** (Optional, bool) Used to turn on/off Automatic Crash Reporting. When set to **true**, the SDK will catch exceptions and automatically report them to the Countly server. The default value is **true.**

### SDK Internal Limits

SDK does have configurable fields to manipulate the internal SDK value and key limits. If values or keys provided by the user, would exceed the limits, they would be truncated. Here are the details of these configurable fields:

**MaxKeyLength -** (int) Maximum size of all string keys. The default value is **128**.

**MaxValueSize -** (int) Maximum size of all values in our key-value pairs. The default value is **256**.

**MaxSegmentationValues -** (int) Max amount of custom (dev provided) segmentation in one event. The default value is **30**.

**MaxStackTraceLinesPerThread -** (int) Limits how many stack trace lines would be recorded per thread. The default value is **30**.

**MaxStackTraceLineLength -** (int) Limits how many characters are allowed per stack trace line. The default value is **200**.
