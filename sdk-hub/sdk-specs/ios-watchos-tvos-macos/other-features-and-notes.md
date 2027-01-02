---
title: "iOS, watchOS, tvOS & macOS > Other Features and Notes"
id: 360037753511
url: https://support.countly.com/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS
section: "SDK Specs"
edited_at: 2026-12-28T10:32:37Z
page: ../ios-watchos-tvos-macos.md
---

## Other Features and Notes

### SDK Config Parameters Explained

These are the methods that lets you set values in your Countly config object:

- **disableViewRestartForManualRecording** - To disable auto close/restart behavior of manual views on app background/foreground actions.

  **Objective-C**

  ```objectivec
  config.disableViewRestartForManualRecording = YES;
  ```

  **Swift**

  ```swift
  config.disableViewRestartForManualRecording = true
  ```
- **setWebviewDisplayOption: WebViewDisplayOption** - to control how Content and Feedback Widgets are presented.

  - **IMMERSIVE** mode (default): Full-screen display (except cutouts).
  - **SAFE_AREA** mode: Omits status bar, navigation bar and cutouts when displaying WebView.

  **Objective-C**

  ```objectivec
  [config.content setWebviewDisplayOption:SAFE_AREA];
  ```

  **Swift**

  ```swift
  config.content().setWebviewDisplayOption(SAFE_AREA)
  ```
- **enableRequestCompression** - Sends request bodies gzip-compressed to servers that accept them. For more information on this, see Request Compression.

  **Objective-C**

  ```objectivec
  config.enableRequestCompression = YES;
  ```

  **Swift**

  ```swift
  config.enableRequestCompression = true
  ```
- **disableHealthCheck** - Stops the health check request that the SDK sends once per start. For more information on this, see Health Check.

  **Objective-C**

  ```objectivec
  config.disableHealthCheck = YES;
  ```

  **Swift**

  ```swift
  config.disableHealthCheck = true
  ```

### Changing Host and App Key

#### App Key

##### Changing App Key

You can configure the current app key after you started the SDK using `setNewAppKey:`method:

**Objective-C**

```objectivec
[Countly.sharedInstance setNewAppKey:@"NewAppKey"];
```

**Swift**

```swift
Countly.sharedInstance().setNewAppKey("NewAppKey")
```

The new app key will be used for all the new requests after setting it. Requests already queued previously, will keep using the old app key. Before switching to new app key, this method suspends the SDK and resumes it immediately after the new key is set. The new app key needs to be a non-zero length string, otherwise the method call is ignored. `recordPushNotificationToken` and `[remoteConfig downloadKeys:]` methods may need to be manually called again after the app key change.

##### Replacing App Keys in Queue

You can replace different app keys in the request queue with the current app key using `replaceAllAppKeysInQueueWithCurrentAppKey`method:

**Objective-C**

```objectivec
[Countly.sharedInstance replaceAllAppKeysInQueueWithCurrentAppKey];
```

**Swift**

```swift
Countly.sharedInstance().replaceAllAppKeysInQueueWithCurrentAppKey()
```

In request queue, if there are any request whose app key is different than the current app key, these requests' app key will be replaced with the current app key.

##### Removing App Keys from Queue

You can remove requests whose app key is different than the current app key in the request queue using `removeDifferentAppKeysFromQueue`method:

**Objective-C**

```objectivec
[Countly.sharedInstance removeDifferentAppKeysFromQueue];
```

**Swift**

```swift
Countly.sharedInstance().removeDifferentAppKeysFromQueue()
```

#### Host

##### Changing Host

You can configure the host even after you started the SDK using `setNewHost:`method:

**Objective-C**

```objectivec
[Countly.sharedInstance setNewHost:@"https://example.com"];
```

**Swift**

```swift
Countly.sharedInstance().setNewHost("https://example.com")
```

Requests that are already queued before changing the host will also be using the new host. The new host needs to be a non-zero length string, otherwise it is ignored. `recordPushNotificationToken` and `[remoteConfig downloadKeys:]` methods may need to be manually called again after the host change.

You can further specify your optional settings on the `CountlyConfig`:

### Example Integrations

The Countly iOS example integrations are located [here](https://github.com/Countly/countly-sample-ios).

[ios-swift](https://github.com/Countly/countly-sample-ios/tree/master/ios-swift) project is written in Swift and covers basic functionalities.

[ios](https://github.com/Countly/countly-sample-ios/tree/master/ios) project is written in Objective-C and covers most of the functionalities

[macos](https://github.com/Countly/countly-sample-ios/tree/master/macos) project is written in Objective-C and covers basic functionalities.

[tvos](https://github.com/Countly/countly-sample-ios/tree/master/tvos) project is written in Objective-C and covers basic functionalities.

[watchos](https://github.com/Countly/countly-sample-ios/tree/master/watchos) project is written in Objective-C and covers basic functionalities.

### Event Send Threshold

You can specify the `eventSendThreshold` on the `CountlyConfig` object before starting Countly. It is used to send **events** requests to the server when the number of recorded events reaches the threshold without waiting for the next update session request. If the `eventSendThreshold` is not explicitly set, the default setting will be at **100** on every platform.

**Objective-C**

```objectivec
config.eventSendThreshold = 5;
```

**Swift**

```swift
config.eventSendThreshold = 5
```

### Setting Maximum Request Queue Size

You can specify the `storedRequestsLimit` on the `CountlyConfig` object before starting Countly. It is used to limit the number of requests in the request queue when there is a Countly Server connection problem. If your Countly Server is down, queued requests can reach excessive numbers, causing delivery problems to the server and requests stored on the device. To prevent this from happening, the Countly iOS SDK will only store requests up to the `storedRequestsLimit`. If the number of stored requests reaches the `storedRequestsLimit`, the Countly iOS SDK will start to drop the oldest requests, storing the newest ones in their place. If the `storedRequestsLimit` is not explicitly set, the default setting will be at **1,000**.

**Objective-C**

```objectivec
config.storedRequestsLimit = 5000;
```

**Swift**

```swift
config.storedRequestsLimit = 5000
```

### Always using the POST method

You can set the `alwaysUsePOST` flag on the`CountlyConfig` object before starting Countly. This flag is used for sending all requests using the HTTP POST method, regardless of their data size. If set, all requests will be sent using the HTTP POST method. Otherwise, only the requests with a file upload or data size of more than 2,048 bytes will be sent using the HTTP POST method.

**Objective-C**

```objectivec
config.alwaysUsePOST = YES;
```

**Swift**

```swift
config.alwaysUsePOST = true
```

### Request Compression

From version 26.8.1, the SDK can send request bodies gzip-compressed, so that devices upload less data. Compression is off by default. To turn it on:

**Objective-C**

```objectivec
config.enableRequestCompression = YES;
```

**Swift**

```swift
config.enableRequestCompression = true
```

The SDK compresses requests only after the SDK behavior settings answer of your server says that the server accepts compressed requests. Countly 27.0.1 and later do. Older servers keep getting plain requests, so you can turn compression on before you upgrade your server. Because the permission comes with the SDK behavior settings, compression needs the settings updates to be on.

The SDK compresses only the bodies of HTTP POST requests from 1 KB to 1 MB, and only when the compressed body is smaller. It sends requests of more than 2,048 characters with HTTP POST, or every request when you set `alwaysUsePOST`. File uploads, such as a profile picture, are never compressed.

If the server, or a proxy in front of it, does not accept a compressed request, the SDK sends plain requests until the next SDK behavior settings answer allows compression again.

### Request Timeout Duration

The request timeout duration can be adjusted to accommodate different network conditions. The minimum allowed value is 1 second, and the default is 30 seconds.

**Objective-C**

```objectivec
config.requestTimeoutDuration = 60;
```

**Swift**

```swift
config.requestTimeoutDuration = 60
```

### Custom URLSessionConfiguration

For additional networking settings, you can optionally set a custom `URLSessionConfiguration` on the `CountlyConfig` object, to be used with all requests sent to Countly Server.

If `URLSessionConfiguration` is not set, `NSURLSessionConfiguration`'s `defaultSessionConfiguration` will be used by default.

**Objective-C**

```objectivec
config.URLSessionConfiguration = NSURLSessionConfiguration.ephemeralSessionConfiguration;
```

**Swift**

```swift
config.urlSessionConfiguration = URLSessionConfiguration.ephemeral
```

In addition to the initial configuration, you can also change URLSessionConfiguration later using:

**Objective-C**

```objectivec
[Countly.sharedInstance setNewURLSessionConfiguration:newURLSessionConfiguration];
```

**Swift**

```swift
Countly.sharedInstance().setNewURLSessionConfiguration(newURLSessionConfiguration)
```

### Custom Metrics

For overriding default metrics or adding extra ones that are sent with `begin_session` requests, you can use `customMetrics`dictionary on the `CountlyConfig` object.

Custom metrics should be an `NSDictionary`, with keys and values are both `NSString` 's only.

**Objective-C**

```objectivec
config.customMetrics = @{@"key": @"value"};
```

**Swift**

```swift
config.customMetrics = ["key": "value"];
```

For overriding default metrics, keys should be one of the `CLYMetricKey` 's:

```bash
CLYMetricKeyDevice
CLYMetricKeyOS
CLYMetricKeyOSVersion
CLYMetricKeyAppVersion
CLYMetricKeyCarrier
CLYMetricKeyResolution
CLYMetricKeyDensity
CLYMetricKeyLocale
CLYMetricKeyHasWatch
CLYMetricKeyInstalledWatchApp
```

**Objective-C**

```objectivec
config.customMetrics = @{CLYMetricKeyAppVersion: @"1.2.3"};
```

**Swift**

```swift
config.customMetrics = [CLYMetricKeyAppVersion: "1.2.3"];
```

### SDK Internal Limits

Countly SDKs have internal limits to prevent users from unintentionally sending large amounts of data to the server. If these limits are exceeded, the data will be truncated to keep it within the limit. You can check the exact parameters these limits effect from [here](https://support.countly.com/hc/en-us/articles/9290669873305#sdk_internal_limits).

#### Key Length

Limits the maximum size of all user set keys (default: 128 chars):

**Objective-C**

```objectivec
[config.sdkInternalLimits setMaxKeyLength:150];
```

**Swift**

```swift
config.sdkInternalLimits().setMaxKeyLength(150);
```

#### Value Size

Limits the size of all user set string segmentation (or their equivalent) values (default: 256 chars):

**Objective-C**

```objectivec
[config.sdkInternalLimits setMaxValueSize:200];
```

**Swift**

```swift
config.sdkInternalLimits().setMaxValueSize(200);
```

#### Picture Value Size

This limits the size of user profile picture URLs and picture paths independently of the general value size limit (default: 4096 chars):

**Objective-C**

```objectivec
[config.sdkInternalLimits setMaxValueSizePicture:2048];
```

**Swift**

```swift
config.sdkInternalLimits().setMaxValueSizePicture(2048);
```

#### Segmentation Values

Limits the amount of user set segmentation key-value pairs (default: 100 entries):

**Objective-C**

```objectivec
[config.sdkInternalLimits setMaxSegmentationValues:120];
```

**Swift**

```swift
config.sdkInternalLimits().setMaxSegmentationValues(120);
```

#### Breadcrumb Count

Limits the amount of user set breadcrumbs that can be recorded (default: 100 entries, exceeding this deletes the oldest one):

**Objective-C**

```objectivec
[config.sdkInternalLimits setMaxBreadcrumbCount:120];
```

**Swift**

```swift
config.sdkInternalLimits().setMaxBreadcrumbCount(120);
```

#### Stack Trace Lines Per Thread

Limits the stack trace lines that would be recorded per thread (default: 30 lines):

**Objective-C**

```objectivec
[config.sdkInternalLimits setMaxStackTraceLinesPerThread:50];
```

**Swift**

```swift
config.sdkInternalLimits().setMaxStackTraceLinesPerThread(50);
```

#### Stack Trace Line Length

Limits the characters that are allowed per stack trace line (default: 200 chars):

**Objective-C**

```objectivec
[config.sdkInternalLimits setMaxStackTraceLineLength:300];
```

**Swift**

```swift
config.sdkInternalLimits().setMaxStackTraceLineLength(300);
```

### Server Configuration

SDK behavior settings are enabled by default. Changes made in SDK Manager on your server affect the SDK directly, the next time it fetches the settings: at start, and when the app becomes active after the settings refresh interval (4 hours by default). They also apply to the running session, for example a running automatic session ends when automatic session tracking is turned off.

Next to the tracking switches, limits and filters, the settings can control:

- automatic session tracking, which overrides `manualSessionHandling`,
- automatic view tracking, which overrides `enableAutomaticViewTracking`,
- automatic crash reporting, which can be turned on also for an app that does not list `CLYCrashReporting` in `features` (crash consent still applies),
- the Journey Trigger Events and Views, which make the SDK ask for content right away. With Countly 27.0.1 or later, content triggers take their place (see Content Triggers),
- the consent requirement. The settings can require consent, but they never lift a requirement set with `requiresConsent`.

In all cases, the settings may not be applied during the app's first run. If this is a security sensitive case, you can provide the settings to the SDK during initialization.

**Objective-C**

```objectivec
config.sdkBehaviorSettings = @"json server config";
```

**Swift**

```swift
config.sdkBehaviorSettings = "json server config";
```

The provided settings apply only while no settings from the server are stored, so on the first run. The first answer from the server replaces them as a whole, so a setting the server does not send goes back to its value in the configuration given at start. A consent requirement that has to hold in any case belongs in `requiresConsent`.

If you want to disable automatic config updates from the server, you can prevent the SDK from making server configuration fetch requests. This is useful if you're trying to reduce network traffic or control request counts.

**Objective-C**

```objectivec
config.disableSDKBehaviorSettingsUpdates = YES;
```

**Swift**

```swift
config.disableSDKBehaviorSettingsUpdates = true
```

Content triggers and request compression also depend on the SDK behavior settings answer, so they do not work while the updates are disabled.

### Attribution

#### Direct Attribution

You can record direct attribution with campaign type and data.
Currently supported campaign types are `countly` and `_special_test`.
Campaign data has to be JSON string in `{"cid":"CAMPAIGN_ID", "cuid":"CAMPAIGN_USER_ID"}` format.
Calls to this method will be ignored if consent for `CLYConsentAttribution` is not given, while `requiresConsent` flag is set on initial configuration.

**Objective-C**

```objectivec
NSString* campaignData = @"{\"keyA\":\"valueA\",\"keyB\":\"valueB\"}";
[Countly.sharedInstance recordDirectAttributionWithCampaignType:@"countly" andCampaignData:campaignData];
```

**Swift**

```swift
let campaignData = "{\"keyA\":\"valueA\",\"keyB\":\"valueB\"}"
Countly.sharedInstance().recordDirectAttribution(withCampaignType: "countly", andCampaignData: campaignData)
```

#### Indirect Attribution

You can record indirect attribution with given key-value pairs.
Keys could be a predefined `CLYAttributionKeyIDFA` or `CLYAttributionKeyADID` or any non-zero length valid string.
Calls to this method will be ignored if consent for `CLYConsentAttribution` is not given, while `requiresConsent` flag is set on initial configuration.

**Objective-C**

```objectivec
[Countly.sharedInstance recordIndirectAttribution:@{CLYAttributionKeyADID: @"value", @"key1": @"value1", @"key2": @"value2"}];
```

**Swift**

```swift
Countly.sharedInstance().recordIndirectAttribution([CLYAttributionKey.ADID.rawValue: "value", "key1": "value1", "key2": "value2"])
```

For obtaining IDFA please see: [https://developer.apple.com/documentation/adsupport/asidentifiermanager/1614151-advertisingidentifier?language=objc](https://developer.apple.com/documentation/adsupport/asidentifiermanager/1614151-advertisingidentifier?language=objc)

And for App Tracking Transparency permission required on iOS 14.5+ please see: [https://developer.apple.com/documentation/apptrackingtransparency?language=objc](https://developer.apple.com/documentation/apptrackingtransparency?language=objc)

### Interacting with the Internal Request Queue

When recording events or user activities, requests are not always sent to the server immediately. They may be batched together for efficiency or delayed due to lack of network connectivity.

Currently, there are two ways to interact with this internal request queue:

You can force the SDK to try to send the requests immediately:

**Objective-C**

```objectivec
[Countly.sharedInstance attemptToSendStoredRequests];
```

**Swift**

```swift
Countly.sharedInstance().attemptToSendStoredRequests()
```

This approach bypasses the SDK’s internal scheduling mechanisms and initiates an immediate attempt to send all queued requests.

In certain situations, you may need to delete all stored requests from the queue. To do so, invoke the following method:

**Objective-C**

```objectivec
[Countly.sharedInstance flushQueues];
```

**Swift**

```swift
Countly.sharedInstance().flushQueues()
```

### Backoff Mechanism

The SDK includes a backoff mechanism that temporarily pauses sending requests when the server is slow or unresponsive. This helps reduce server load and avoid unnecessary retries. It’s enabled by default but can be disabled if needed.

**Objective-C**

```objectivec
CountlyConfig* config = CountlyConfig.new;
config.appKey = @"YOUR_APP_KEY";
config.host = @"https://YOUR_COUNTLY_SERVER";
config.disableBackoffMechanism = YES;
[Countly.sharedInstance startWithConfig:config];
```

**Swift**

```swift
let config: CountlyConfig = CountlyConfig()
config.appKey = "YOUR_APP_KEY"
config.host = "https://YOUR_COUNTLY_SERVER"
config.disableBackoffMechanism = true
Countly.sharedInstance().start(with: config)
```

For a detailed explanation of how the backoff mechanism works and when it triggers, see the [full documentation here](https://support.countly.com/hc/en-us/articles/9290669873305#h_05JJ9EJ330VBFVZRZEWZYSZT30).

### Health Check

Once per start, the SDK sends a health check request to the Countly server. It reports the SDK's error and warning counts, its log codes, the status code and error of the last failed request, the backoff counts, and how often the app calls the SDK's session, event, view and crash methods. With the metrics consent, it also sends the app version. While consent is required, the calls of a feature are counted only with that feature's consent. When the SDK starts in temporary device ID mode, it sends the health check once that mode ends.

From version 26.8.1, you can disable the health check:

**Objective-C**

```objectivec
config.disableHealthCheck = YES;
```

**Swift**

```swift
config.disableHealthCheck = true
```

The SDK then keeps counting, but it does not send the health check.

### Direct Request

The `addDirectRequest` method allows you to send custom key/value pairs directly to your Countly server. This method accepts a dictionary with string key/value pairs as its parameter. In order to use this method effectively, you will need to convert any data that you wish to send (such as dictionaries or arrays) into a URL encoded string before passing it to the method.

Here is a detailed example usage of `addDirectRequest`:

**Objective-C**

```objectivec
- (void) sendDirectRequest {
  NSMutableDictionary *requestMap = [[NSMutableDictionary alloc] init];
  requestMap[@"city"] = @"Istanbul";
  requestMap[@"country_code"] = @"TR";
  requestMap[@"ip_address"] = @"41.0082,28.9784";

  NSMutableDictionary *event = [[NSMutableDictionary alloc] init];
  event[@"key"] = @"test";
  event[@"count"] = @"201";
  event[@"sum"] =  @"2010";
  event[@"dur"] = @"2010";

  NSMutableDictionary *ffJson = [[NSMutableDictionary alloc] init];
  ffJson[@"type"] = @"FF";
  ffJson[@"start_time"] = [NSNumber numberWithInt:123456789];
  ffJson[@"end_time"] = [NSNumber numberWithInt:123456789];

  NSMutableDictionary *skipJson = [[NSMutableDictionary alloc] init];
  skipJson[@"type"] = @"skip";
  skipJson[@"start_time"] = [NSNumber numberWithInt:123456789];
  skipJson[@"end_time"] = [NSNumber numberWithInt:123456789];

  NSMutableDictionary *resumeJson = [[NSMutableDictionary alloc] init];
  resumeJson[@"type"] = @"resume_play";
  resumeJson[@"start_time"] = [NSNumber numberWithInt:123456789];
  resumeJson[@"end_time"] = [NSNumber numberWithInt:123456789];

  NSMutableArray *trickPlay = [[NSMutableArray alloc] init];
  [trickPlay addObject:ffJson];
  [trickPlay addObject:skipJson];
  [trickPlay addObject:resumeJson];

  NSMutableDictionary *segmentation = [[NSMutableDictionary alloc] init];
  segmentation[@"trickplay"] =  trickPlay;
  event[@"segmentation"] = segmentation;

  NSMutableArray *events = [[NSMutableArray alloc] init];
  [events addObject:event];

  NSString *eventsString = [self toString:events];

  requestMap[@"events"]  = eventsString.cly_URLEscaped;
  [Countly.sharedInstance addDirectRequest:requestMap];   
}

- (NSString *) toString: (id) dictionaryOrArrayToOutput  {
  NSError *error;
  NSData *jsonData = [NSJSONSerialization dataWithJSONObject:dictionaryOrArrayToOutput
                                                     options:0
                                                       error:&error];
  NSString *jsonString = @"";
  if (! jsonData) {
    NSLog(@"Got an error: %@", error);

  } else {
    jsonString = [[NSString alloc] initWithData:jsonData encoding:NSUTF8StringEncoding];
  }
  return jsonString;
}
```

**Swift**

```swift
func sendDirectRequest() {
    var requestMap = [String: String]()
    requestMap["city"] = "Istanbul"
    requestMap["country_code"] = "TR"
    requestMap["ip_address"] = "41.0082,28.9784"

    var event = [String: Any]()
    event["key"] = "test"
    event["count"] = "201"
    event["sum"] =  "2010"
    event["dur"] = "2010"

    var ffJson = [String: Any]()
    ffJson["type"] = "FF"
    ffJson["start_time"] = NSNumber(value: 123456789)
    ffJson["end_time"] = NSNumber(value: 123456789)

    var skipJson = [String: Any]()
    skipJson["type"] = "skip"
    skipJson["start_time"] = NSNumber(value: 123456789)
    skipJson["end_time"] = NSNumber(value: 123456789)

    var resumeJson = [String: Any]()
    resumeJson["type"] = "resume_play"
    resumeJson["start_time"] = NSNumber(value: 123456789)
    resumeJson["end_time"] = NSNumber(value: 123456789)

    var trickPlay = [[String: Any]]()
    trickPlay.append(ffJson)
    trickPlay.append(skipJson)
    trickPlay.append(resumeJson)

    var segmentation = [String: Any]()
    segmentation["trickplay"] =  trickPlay
    event["segmentation"] = segmentation

    var events = [[String: Any]]()
    events.append(event)

    let eventsString = toString(dictionaryOrArrayToOutput: events)

    if let eventsEscaped = eventsString.addingPercentEncoding(withAllowedCharacters: .urlQueryAllowed) {
        requestMap["events"] = eventsEscaped
        Countly.sharedInstance().addDirectRequest(requestMap)
    }
}

func toString(dictionaryOrArrayToOutput: Any) -> String {
    var jsonString = ""
    do {
        let jsonData = try JSONSerialization.data(withJSONObject: dictionaryOrArrayToOutput, options: [])
        jsonString = String(data: jsonData, encoding: .utf8) ?? ""
    } catch let error {
        print("Got an error: \(error)")
    }
    return jsonString
}
```

### Record Metrics

Sends a manual metrics request, allowing users to define and send custom metric data and send metrics when needed.

**Objective-C**

```objectivec
NSMutableDictionary *metricsOverride = [NSMutableDictionary dictionary];
metricsOverride[@"_app_version"] = @"5.0";
metricsOverride[@"_os"] = @"CustomOS";

[Countly.sharedInstance recordMetrics:metricsOverride];
// or
[Countly.sharedInstance recordMetrics:nil];
```

**Swift**

```swift
var metricsOverride = [String: String]()
metricsOverride["_app_version"] = "5.0"
metricsOverride["_os"] = "CustomOS"

Countly.sharedInstance().recordMetrics(metricsOverride)
// or
Countly.sharedInstance().recordMetrics(nil)
```

#### Consent

If consents are enabled, this function is controlled by 'CLYConsentMetrics' consent. This consent does not affect any other metrics included in requests sent by the SDK.

### watchOS Integration

Just like iPhones and iPads, collecting and analyzing usage statistics and analytics data from an Apple Watch is the key for offering a better experience. Fortunately, the Countly iOS SDK has watchOS support. Here you can find out how to use the Countly iOS SDK in your watchOS apps:

**1.** Open a new or existing Xcode project and add a **Watch App** target. Since Xcode 14 a watch app is a single target, so there is no separate WatchKit Extension to configure. Skip to step 3 if your project already has one.

**2.** If Xcode asks whether you would like to activate the Watch App scheme, click Activate.

**3.** Add the Countly iOS SDK to the Watch App target using one of the options in [Adding the SDK to the project](../ios-watchos-tvos-macos.md#adding-the-sdk-to-the-project). Swift Package Manager and CocoaPods both work, and if you add the source files directly, make sure the Watch App target is selected along with the **Copy items if needed** checkbox.

> [!NOTE]
> If your project also has an iPhone app target, add the SDK to both targets. The watch app and the phone app are separate installations and report their own sessions and device IDs.

**4.** Import `Countly.h` into your delegate. In an Objective-C project this is `ExtensionDelegate.m`. In a SwiftUI project, create a class conforming to `WKApplicationDelegate` and attach it with `@WKApplicationDelegateAdaptor`.

**Objective-C**

```objectivec
#import "Countly.h"
```

**Swift**

```swift
// No need to import files for Swift projects
```

**5.** Add the Countly starting code into the `applicationDidFinishLaunching` method of your delegate.

**Objective-C**

```objectivec
CountlyConfig* config = CountlyConfig.new;
config.appKey = @"YOUR_APP_KEY";
config.host = @"https://YOUR_COUNTLY_SERVER";
[Countly.sharedInstance startWithConfig:config];
```

**Swift**

```swift
let config: CountlyConfig = CountlyConfig()
config.appKey = "YOUR_APP_KEY"
config.host = "https://YOUR_COUNTLY_SERVER"
Countly.sharedInstance().start(with: config)
```

**6.** Add suspend code into the `applicationWillResignActive` method of your delegate. The SDK observes no lifecycle notifications on watchOS, so this call is what ends the session and flushes recorded events.

**Objective-C**

```objectivec
[Countly.sharedInstance suspend];
```

**Swift**

```swift
Countly.sharedInstance().suspend()
```

**7.** Add resume code into the `applicationDidBecomeActive` method of your delegate. The first `resume` call after launch is skipped on purpose, so it does not duplicate the session that `startWithConfig:` already began.

**Objective-C**

```objectivec
[Countly.sharedInstance resume];
```

**Swift**

```swift
Countly.sharedInstance().resume()
```

**8.** After adding these three lines of code into the related delegate methods, try building the project. If you run the watchOS app, you can see the session on your Countly dashboard.

> [!NOTE]
> If you use SwiftUI without a delegate, call `suspend` and `resume` from an `onChange(of: scenePhase)` handler instead: `resume` on `.active` and `suspend` on `.inactive` or `.background`.

Now you are ready to track your watchOS app with Countly.

By the way, the session concept on watchOS is slightly different than the one on the iOS, as watchOS apps are intended for brief user interaction. So, there are two values you might need to adjust depending on your watch apps’ use cases.

- The first value is `updateSessionPeriod`. Its default value is **20** seconds for watchOS and **60** seconds for iOS. This value determines how often session updating requests will be sent to the server while the app is in use.
- The second value is `eventSendThreshold`, which defaults to **100** on every platform, watchOS included. The Countly iOS SDK waits for the number of recorded events to reach this threshold to deliver them to the server before the next session update kicks in. Considering that Apple Watch is designed to be used for short sessions, lowering it is often worthwhile so events are not left behind when the app is suspended.

**Objective-C**

```objectivec
config.updateSessionPeriod = 15;
config.eventSendThreshold = 1;
```

**Swift**

```swift
config.updateSessionPeriod = 15
config.eventSendThreshold = 1
```

### tvOS Integration

tvOS is set up exactly like iOS. Analytics, custom events, user profiles, crash reporting, automatic and manual view tracking, remote config, A/B testing, application performance monitoring and user location are all available. Push notifications, feedback widgets, the star rating dialog and the content zone are not available on tvOS.

**1.** Add the SDK to your tvOS app target using any of the options in [Adding the SDK to the project](../ios-watchos-tvos-macos.md#adding-the-sdk-to-the-project).

**2.** Start the SDK at the beginning of `application:didFinishLaunchingWithOptions:`.

**Objective-C**

```objectivec
#import "Countly.h"

- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary *)launchOptions
{
  CountlyConfig* config = CountlyConfig.new;
  config.appKey = @"YOUR_APP_KEY";
  config.host = @"https://YOUR_COUNTLY_SERVER";
  config.features = @[CLYCrashReporting];
  config.enableAutomaticViewTracking = YES;
  [Countly.sharedInstance startWithConfig:config];

  return YES;
}
```

**Swift**

```swift
func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey: Any]?) -> Bool
{
  let config: CountlyConfig = CountlyConfig()
  config.appKey = "YOUR_APP_KEY"
  config.host = "https://YOUR_COUNTLY_SERVER"
  config.features = [CLYCrashReporting]
  config.enableAutomaticViewTracking = true
  Countly.sharedInstance().start(with: config)

  return true
}
```

**3.** Nothing else is required. The SDK observes the tvOS application lifecycle notifications, so sessions and views are ended when your app goes to the background and restarted when it returns to the foreground.

> [!NOTE]
> tvOS has no Application Support directory, so the SDK stores its request queue in `NSCachesDirectory`. tvOS can purge cached files when the device is low on storage, which may discard requests that have not been sent yet. Keep `eventSendThreshold` and `updateSessionPeriod` low if losing queued data matters for your use case.

### macOS Integration

Analytics, custom events, user profiles, crash reporting, push notifications, manual view recording, remote config, A/B testing, application performance monitoring and user location are available on macOS. Automatic view tracking, feedback widgets, the star rating dialog and the content zone are not available on macOS.

**1.** Add the SDK to your macOS app target using any of the options in [Adding the SDK to the project](../ios-watchos-tvos-macos.md#adding-the-sdk-to-the-project).

**2.** Start the SDK in `applicationDidFinishLaunching:`. If you use the `CLYPushNotifications` feature, also set `launchNotification` there so app launches from a notification click are attributed correctly. See [macOS launchNotification](../ios-watchos-tvos-macos.md#macos-launchnotification).

**Objective-C**

```objectivec
#import "Countly.h"

- (void)applicationDidFinishLaunching:(NSNotification *)notification
{
  CountlyConfig* config = CountlyConfig.new;
  config.appKey = @"YOUR_APP_KEY";
  config.host = @"https://YOUR_COUNTLY_SERVER";
  config.features = @[CLYCrashReporting, CLYPushNotifications];
  config.launchNotification = notification;
  [Countly.sharedInstance startWithConfig:config];
}
```

**Swift**

```swift
func applicationDidFinishLaunching(_ notification: Notification)
{
  let config: CountlyConfig = CountlyConfig()
  config.appKey = "YOUR_APP_KEY"
  config.host = "https://YOUR_COUNTLY_SERVER"
  config.features = [CLYCrashReporting, CLYPushNotifications]
  config.launchNotification = notification
  Countly.sharedInstance().start(with: config)
}
```

**3.** If you use the `CLYCrashReporting` feature, set `NSPrincipalClass` in your app's `Info.plist` to `CLYExceptionHandlingApplication`. macOS routes main thread and UI event exceptions through `NSApplication` rather than the uncaught exception handler, so without this the SDK cannot record them.

**4.** Nothing else is required for sessions. macOS has no background state, so the SDK does not end the session when your app stops being the frontmost app. The session begins when the app starts, is kept alive by update session requests, and everything queued is flushed when the app terminates.

> [!NOTE]
> If your app can be launched while it is not active, for example as a login item, hidden, or opened by another app, the session begins the first time the app becomes active rather than at `startWithConfig:`. If you need the session to start immediately regardless of activation state, use `manualSessionHandling` and call `beginSession` yourself.

### Automatic Reference Counting (ARC)

The Countly iOS SDK uses Automatic Reference Counting (ARC). If you are integrating the Countly iOS SDK into a non-ARC project, you should add the`-fobjc-arc` compiler flag to all Countly iOS SDK implementation (`*.m`) files found under `Target` > `Build Phases` > `Compile Sources`.

### App Transport Security (ATS)

With **App Transport Security** introduced in iOS 9, connections to non-HTTPS servers which does not meet some requirements will fail with the following error: `Error: Error Domain=NSURLErrorDomain Code=-1022 "The resource could not be loaded because the App Transport Security policy requires the use of a secure connection."`. You can see details of the requirements [here](https://developer.apple.com/library/prerelease/ios/releasenotes/General/WhatsNewIniOS/Articles/iOS9.html#//apple_ref/doc/uid/TP40016198-SW14). If your Countly Server instance does not meet these requirements, you can need to add the `NSAppTransportSecurity` key into your targets' `Info.plist` files, with `NSAllowsArbitraryLoads` or `NSExceptionDomains` as the value, to communicate with your Countly Server.

### Swift Projects

For using Countly on Swift based projects, please ensure your Bridging Header File is configured properly for each target. Then import the `Countly.h` file into the Bridging Header file, after which you can seamlessly use the Countly methods in your Swift projects.

For Notification Service Extension targets, import `CountlyNotificationService.h` into the Bridging Header file.

You can view more details on how to create a Bridging Header file [here](https://developer.apple.com/library/content/documentation/Swift/Conceptual/BuildingCocoaApps/MixandMatch.html#//apple_ref/doc/uid/TP40014216-CH10-ID126).

### Updating the Countly iOS SDK

Before upgrading to a new version of the Countly iOS SDK, do not forget to remove the existing files from your project first. Then, while adding the new Countly iOS SDK files again, please ensure you have chosen the targets correctly and select the "Copy items if needed" checkbox.

### CocoaPods

> [!WARNING]
> **CocoaPods Support**
>
> CocoaPods is now obsolete. The last Countly iOS SDK version published to CocoaPods is 26.1.0. For newer versions, we recommend switching to Swift Package Manager or Git-based dependency resolution.

You can integrate the Countly iOS SDK using CocoaPods. For more information, please see the [Countly CocoaPods page](https://cocoapods.org/pods/Countly). Please ensure you have the latest version of CocoaPods and your local spec repo is updated. For Notification Service Extension targets, please ensure your Podfile uses something similar to the following sub specs:

```ruby
# The Git source also gets the versions newer than the last one on CocoaPods (26.1.0).
# Keep :tag to pin a version, or remove it to follow the master branch.
countly = { :git => 'https://github.com/Countly/countly-sdk-ios.git', :tag => '26.8.1' }

target 'MyMainApp' do
  platform :ios,'15.0'
  pod 'Countly', countly
end

target 'CountlyNSE' do
  platform :ios,'15.0'
  pod 'Countly/NotificationService', countly
end
```

For Swift projects with Notification Service Extension, please see: [https://github.com/Countly/countly-sample-ios/issues/13#issuecomment-408652426](https://github.com/Countly/countly-sample-ios/issues/13#issuecomment-408652426)

For Crash Reporting automatic dSYM uploading, please manually add the [dSYM uploader script](https://github.com/Countly/countly-sdk-ios/blob/master/countly_dsym_uploader.sh) to your project.

### Carthage

You can integrate the Countly iOS SDK using Carthage, just add the following to your project's Cartfile:

```text
github "Countly/countly-sdk-ios"
```

Or, you can lock the version to the latest:

```text
github "Countly/countly-sdk-ios" == 26.8.1
```

### Swift Package Manager (SPM)

You can integrate the Countly iOS SDK with Swift Package Manager (SPM) using https://github.com/Countly/countly-sdk-ios.git repository URL. Open your XCode and go to File > Add Packages and enter the URL into the search bar. From here you can add the package by targeting the `master` branch or you can lock to the latest version `26.8.1`.

### Experimental Config

The ConfigExperimental interface provides experimental configuration options for enabling advanced features like view name recording and visibility tracking. These features are currently in a testing phase and might change in future versions.

This class allows enabling two experimental features:

- Previous Name Recording
- Visibility Tracking

When you enable previous name recording, it will add previous view name to the view segmentations (cly_pvn) and previous event name to the event segmentations (cly_pen).

**Objective-C**

```objectivec
config.experimental.enablePreviousNameRecording = YES;
```

**Swift**

```swift
config.experimental().enablePreviousNameRecording = true;
```

When you enable visibility tracking, it will add a parameter (cly_v) to each recorded event's segmentation about the visibility of the app at the time of its recording.

**Objective-C**

```objectivec
config.experimental.enableVisibiltyTracking = YES;
```

**Swift**

```swift
config.experimental().enableVisibiltyTracking = true;
```

### A/B Testing Variant Information

You can access all the A/B test variants for your Countly application within your mobile app. This information can be useful while testing your app with different variants. There are four calls you can use for fetching, accessing, and enrolling for your variants.

#### Fetching Test Variants

You can fetch a map of all A/B testing parameters (keys) and variants associated with it:

**Objective-C**

```objectivec
[Countly.sharedInstance.remoteConfig testingDownloadVariantInformation:^(CLYRequestResult _Nonnull response, NSError *_Nonnull error) {
   // do sth
}];
```

**Swift**

```swift
Countly.sharedInstance().remoteConfig().testingDownloadVariantInformation({ response, error in
   // do something
})
```

You must provide a callback to be called when the fetching process ends. Depending on the situation, this would return a RequestResponse Enum (Success, NetworkIssue, or Error) as the first parameter and a String error as the second parameter if there was an error ("null" otherwise).

#### Accessing Fetched Test Variants

When test variants are fetched, they are stored in memory. As it is not stored persistently if the memory is erased (like in the case of an app restart), you must fetch the variants again. So a common flow is to use the fetched values right after fetching them. To access all fetched values, you can use:

**Objective-C**

```objectivec
NSDictionary*allVariants = [Countly.sharedInstance.remoteConfig testingGetAllVariants];
```

**Swift**

```swift
let allVariants = Countly.sharedInstance().remoteConfig().testingGetAllVariants()
```

This would return a dictionary where a test's parameter is associated with all variants under that parameter. The parameter would be the key, and its value would be a String Array of variants. For example:

```json
{
  "key_1" : ["variant_1", "variant_2"],
  "key_2" : ["variant_3"]
}
```

Or instead you can get the variants of a specific key:

**Objective-C**

```objectivec
NSArray* variants = [Countly.sharedInstance.remoteConfig testingGetVariantsForKey:key];
```

**Swift**

```swift
let variants = Countly.sharedInstance().remoteConfig().testingGetVariants(for: key) as NSArray
```

This would only return a String array of variants for that specific key. If no variants were present for a key, it would return an empty array. A typical result would look like this:

```json
["variant_1", "variant_2"]
```

#### Enrolling For a Variant

After fetching A/B testing parameters and variants from your server, you next would like to enroll the user to a specific variant. To do this, you can use the following method:

**Objective-C**

```objectivec
[Countly.sharedInstance.remoteConfig testingEnrollIntoVariant:key variantName:variantName completionHandler:^(CLYRequestResult _Nonnull response, NSError *_Nonnull error) {
   // do sth
}];
```

**Swift**

```swift
Countly.sharedInstance().remoteConfig().testingEnroll(intoVariant: key, variantName: variantName) { response, error in
   // do sth
}
```

Here the 'valueKey' would be the parameter of your A/B test, and 'variantName' is the variant you have fetched and selected to enroll for. The callback function is mandatory and works the same way as explained above in the Fetching Test Variants section.

### Drop Old Requests

If you are concerned about your app being used sparsely over a long time frame, old requests inside the request queue might not be important. If, for any reason, you don't want to get data older than a certain timeframe, you can configure the SDK to drop old requests:

**Objective-C**

```objectivec
config.requestDropAgeHours = 10;
```

**Swift**

```swift
config.requestDropAgeHours = 10
```

By setting the `requestDropAgeHours` property while configuring the SDK initialization options, you can set a timeframe (in hours) after which the requests would be removed from the request queue. For example, by setting this option to 10, the SDK would ensure that no request older than 10 hours would be sent to the server.

### Extended Device ID Management

You can use the `changeDeviceIDWithMerge:` or `changeDeviceIDWithoutMerge:` method to change the device ID on runtime **after you start Countly**. You can either allow the device to be counted as a new device or merge existing data on the server.

With this method `changeDeviceIDWithMerge:` the old device ID on the server will be replaced with the new one, and data associated with the old device ID will be merged automatically.
With `changeDeviceIDWithoutMerge:` a new device ID created on the server.

> [!WARNING]
> **Performance risk.** Changing device id with server merging results in huge load on server as it is rewriting all the user history. This should be done only once per user.

**Objective-C**

```objectivec
//change and merge on server
[Countly.sharedInstance changeDeviceIDWithMerge:@"new_device_id"];

//no replace and merge on server, device will be counted as new
[Countly.sharedInstance changeDeviceIDWithoutMerge:@"new_device_id"];
```

**Swift**

```swift
//replace and merge on server
Countly.sharedInstance().changeDeviceID(withMerge: "new_device_id")

//no replace and merge on server, device will be counted as new
Countly.sharedInstance().changeDeviceIDWithoutMerge("new_device_id")
```

#### Temporary Device ID

You can use temporary device ID mode for keeping all requests on hold until the real device ID is set later. It can be enabled by setting `deviceID` on initial configuration as`CLYTemporaryDeviceID`:

**Objective-C**

```objectivec
config.deviceID = CLYTemporaryDeviceID;
```

**Swift**

```swift
config.deviceID = CLYTemporaryDeviceID
```

Or by passing as an argument for `deviceID` parameter on `changeDeviceIDWithoutMerge:`any time:

**Objective-C**

```objectivec
[Countly.sharedInstance changeDeviceIDWithoutMerge:CLYTemporaryDeviceID];
```

**Swift**

```swift
Countly.sharedInstance().changeDeviceIDWithoutMerge(CLYTemporaryDeviceID)
```

As long as the device ID value is `CLYTemporaryDeviceID`, the SDK will be in temporary device ID mode and all requests will be on hold, but they will be persistently stored.

Later, when the real device ID is set using `changeDeviceIDWithMerge:` or `changeDeviceIDWithoutMerge:` method, all requests which have been kept on hold until that point will start with the real device ID:

**Objective-C**

```objectivec
[Countly.sharedInstance changeDeviceIDWithMerge:@"new_device_id"];

[Countly.sharedInstance changeDeviceIDWithoutMerge:@"new_device_id"];
```

**Swift**

```swift
Countly.sharedInstance().changeDeviceID(withMerge: "new_device_id")

Countly.sharedInstance().changeDeviceIDWithoutMerge("new_device_id")
```

**Note:** When setting real device ID while the current device ID is `CLYTemporaryDeviceID`, with merge or without merge does not matter.
