---
title: "Crash Tracking"
id: 21694463321756
url: https://support.countly.com/hc/en-us/articles/21694463321756-Crash-Tracking
section: "Quick Access"
edited_at: 2026-12-28T08:34:46Z
---

# Crash Tracking

> [!NOTE]
> This integration guide includes selected snippets from the SDK spec documentation. For more detail, always check the spec documentation of your specific SDK.

You can send information about errors and crashes you experience in you application to your Countly server to investigate them later.

To understand how you can leverage Crashes in your dashboard, check the guide below:

- [Crashes & Errors](https://support.countly.com/hc/en-us/articles/4404213566105)

---

### Handled Error Reporting

These are anticipated errors handled within your application without causing any crashes (non fatal).

**For Web:**

**Asynchronous**

```javascript
try{
  ...
}
catch(ex){
  Countly.q.push(['log_error', ex, {"custom key":"custom value"}]);
}
```

**Synchronous**

```javascript
try{
  ...
}
catch(ex){
  Countly.log_error(ex, {"custom key":"custom value"});
}
```

**For Android:**

```java
Countly.sharedInstance().crashes().recordHandledException(Exception exception);
```

**For iOS:**

**Objective-C**

```objectivec
NSException* myException = [NSException exceptionWithName:@"MyException" reason:@"MyReason" userInfo:@{@"custom key":@"custom value"}];

[Countly.sharedInstance recordException:myException];
```

**Swift**

```swift
let myException : NSException = NSException.init(name:NSExceptionName(rawValue: "MyException"), reason:"MyReason", userInfo:["custom key":"custom value"])

Countly.sharedInstance().record(myException)
```

**For Swift:**

```swift
let exception = NSException(name: NSExceptionName("MyException"), reason: "MyReason", userInfo: ["custom key": "custom value"])
Countly.shared.crashes.recordException(exception)
```

**For Node:**

```javascript
try{
  ...
}
catch(ex){
  Countly.log_error(ex);
}
```

**For Flutter:**

```java
Countly.logException(String exception, bool nonfatal, [Map<String, Object> segmentation])
```

**For HarmonyOS:**

```typescript
try {
  ...
} catch (e) {
  await Countly.sharedInstance().crashes.recordHandledException(e as Error, { 'custom key': 'custom value' });
}
```

**For React Native:**

```javascript
Countly.logException(stack, nonfatal, customSegments);
```

**For Windows:**

```csharp
Dictionary<string, string> customInfo = new Dictionary<string, string>{
  { "custom key", "custom value" }
};

try {
  ...
} catch (Exception ex) {
  Countly.RecordException(ex.Message, ex.StackTrace, customInfo, false);
}
```

**For Unity:**

```csharp
await Countly.Instance.CrashReports.SendCrashReportAsync(ex.Message, ex.StackTrace, null, false);
```

**For Java:**

```java
Countly.instance().crashes().recordHandledException(Throwable t, Map<String, Object> segment);
```

**For C++:**

```cpp
std::map<std::string, std::string> segmentation = {
  {"custom key", "custom value"},
};

std::map<std::string, std::any> crashMetrics;

/*mandatory values*/
crashMetrics["_os"] = "Android"; # your OS info
crashMetrics["_app_version"] = "1.22";

/*any optional info*/
crashMetrics["_cpu"] = "armv7"; 

/*If you somehow can capture unhandled errors set third param to false*/
countly.crash().recordException("title", "stackTrace", true, crashMetrics, segmentation);
```

**For GTM:**

Not supported.

**For API Call:**

```bash
curl --request POST \
  --url 'https://YOUR_SERVER/i?app_key=APP_KEY&device_id=DEVICE_ID' \
  --header 'Accept: application/json' \
  --header 'Content-Type: application/json' \
  --data '{
    "crash": {
      "_os": "Android",
      "_os_version": "4.1",
      "_manufacture": "Samsung",
      "_device": "Galaxy S4",
      "_resolution": "1900x1080",
      "_app_version": "2.1",
      "_cpu": "armv7",
      "_opengl": "2.1",

      "_ram_current": 1024,
      "_ram_total": 4096,
      "_disk_current": 3000,
      "_disk_total": 10240,
      "_bat": 99,
      "_orientation": "portrait",

      "_root": false,
      "_online": true,
      "_muted": false,
      "_background": false,

      "_name": "Null Pointer exception",
      "_error": "Some error stack here",
      "_nonfatal": true,
      "_logs": "logs provided here",
      "_run": 180,

      "_custom": {
        "facebook_sdk": "3.5",
        "admob": "6.5"
      }
    }
  }'
```

You should expect the response to be:

```bash
# 200
{
  "result": "Success"
}
```

### Unhandled Error Reporting

**For Web, Android, iOS, Swift, Node, Flutter, HarmonyOS, React Native, Unity, Java, GTM:**

These are unexpected errors which stem can from your application, operating system or even hardware. These will usually result in a crash (fatal) unless they are handled with an intermediary mechanism (like a framework). These are collected automatically by SDK (if possible) after you enable the feature.

**For Web:**

**Asynchronous**

```javascript
Countly.q.push(['track_errors', {"custom key": "custom value"}])
```

**Synchronous**

```javascript
Countly.track_errors({"custom key": "custom value"})
```

**For Android:**

```java
config.crashes.enableCrashReporting();
```

You can use Android SDK alongside another crash SDK. For handled errors, simply pass them to both. For unhandled errors, Android only allows one handler, though handlers can be chained. Since there's no guarantee the OS will allow enough time for all handlers to process, initialize Countly last.

**For iOS:**

**Objective-C**

```objectivec
config.features = @[CLYCrashReporting];
```

**Swift**

```swift
config.features = [CLYCrashReporting]
```

**For Swift:**

```swift
config.features = [.crashReporting]
```

**For Android, iOS, Swift:**

> [!WARNING]
> **Out of Memory (OOM) Crashes:** Terminations due to low memory cannot be considered regular exceptions in iOS or Android, so it is not possible to catch and report them through standard crash handling.

**For Node:**

```javascript
Countly.track_errors()
```

**For Flutter:**

```java
config.enableCrashReporting()
```

**For HarmonyOS:**

```typescript
config.crashes.enableCrashReporting();
```

Enabling crash reporting also installs the unhandled exception listener automatically.

**For React Native:**

```javascript
config.enableCrashReporting();
```

**For Windows:**

Not supported.

**For Unity, Java:**

Enabled by default. Can be disabled via:

**For Unity:**

```java
config.DisableAutomaticCrashReporting();
```

**For Java:**

```java
config.disableUnhandledCrashReporting();
```

**For C++:**

Not supported.

**For GTM:**

Unhandled error tracking can be enabled from initialization template:

![The Initialize the SDK action of the GTM template with the server URL, the app key, and the tracking options](https://support.countly.com/hc/article_attachments/32879300916892)

**For API Call:**

Same with handled errors but to report an error as unhandled, set the `_nonfatal` parameter to `false`.

```bash
curl --request POST \
  --url 'https://YOUR_SERVER/i?app_key=APP_KEY&device_id=DEVICE_ID' \
  --header 'Accept: application/json' \
  --header 'Content-Type: application/json' \
  --data '{
    "crash": {
      ...
      "_nonfatal": true,
      ...
    }
  }'
```

You should expect the response to be:

```bash
# 200
{
  "result": "Success"
}
```

**For Web, Android, iOS, Swift, Node, Flutter, HarmonyOS, React Native, Windows, Unity, Java, C++, GTM:**

If you want to learn more about the feature integration and settings, have a look at the SDK documentation below:

**For Web:**

- [Crash Reporting](https://support.countly.com/hc/en-us/articles/360037441932#h_01HABTQ4378NGJPGEYQX8X1CWZ)

**For Android:**

- [Crash Reporting](https://support.countly.com/hc/en-us/articles/360037754031#h_01HAVQDM5SSRZASQPBFV5YG0QV)

**For iOS:**

- [Crash Reporting](https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RNQ5ESJGQW3FFQBDHV)

**For Swift:**

- [Crash Reporting](https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNDMRMXZJ6W45SP4JQ42)

**For Node:**

- [Crash Reporting](https://support.countly.com/hc/en-us/articles/360037442892#h_01HABTSEDF3VWA2BT8QJQH6NJ7)

**For Flutter:**

- [Crash Reporting](https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ5G76N9W9XM7JACE5B)

**For HarmonyOS:**

- [Crash Reporting](https://support.countly.com/hc/en-us/articles/27089854037276#h_01HND_CRASH)

**For React Native:**

- [Crash Reporting](https://support.countly.com/hc/en-us/articles/360037813231#h_01HAVQNJQQ54VGN5SK3J9YZYCN)

**For Windows:**

- [Crash Reporting](https://support.countly.com/hc/en-us/articles/360037754691#h_01HABTXQF82Z61FH639NC5FGSV)

**For Unity:**

- [Crash Reporting](https://support.countly.com/hc/en-us/articles/360037813851#h_01HABTZ31464JJFMECCZEH8F4C)

**For Java:**

- [Crash Reporting](https://support.countly.com/hc/en-us/articles/360037813891#h_01HD1AJNNA11E9NMY0K0S5B3XN)

**For C++:**

- [Crash Reporting](https://support.countly.com/hc/en-us/articles/4416163384857#h_01HABV267T02RKF3WAAXMPRWKS)

**For GTM:**

- [Crash Reporting](https://support.countly.com/hc/en-us/articles/26404933988121#h_01HHNRWK1D3WCXZW2H3WQKGX42)

To turn the stack traces you collect into readable code locations, check the guide below:

- [Uploading the Symbol File](https://support.countly.com/hc/en-us/articles/21316747100953#h_01HBP8F7FPH163ZP0BP3E7YGYG)
