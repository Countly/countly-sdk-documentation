---
title: "iOS, watchOS, tvOS & macOS (24.1.X) > Application Performance Monitoring"
id: 30852863549849
url: https://support.countly.com/hc/en-us/articles/30852863549849-iOS-watchOS-tvOS-macOS-24-1-X
section: "SDK Archive"
edited_at: 2024-04-05T12:36:02Z
page: ../ios-watchos-tvos-macos-24-1-x.md
---

## Application Performance Monitoring

Performance Monitoring feature allows you to analyze your application's performance on various aspects. For more details please see [Performance Monitoring documentation](https://support.count.ly/hc/en-us/articles/900000819806-Performance-monitoring).

Here is how you can utilize Performance Monitoring feature in your iOS apps:

### App Background and Foreground Time

You need to enable App Background and Foreground Time tracking feature on the initial configuration:

**Objective-C**

```objectivec
config.apm.enableForegroundBackgroundTracking = YES;
```

**Swift**

```swift
config.apm().enableForegroundBackgroundTracking = true
```

With this, Countly iOS SDK will start measuring the app foreground time, app background time.

### App Start Time

Currently iOS SDK support manual app start time tracking. For the app start time to be recorded, you need to set `enableAppStartTimeTracking` and `enableManualAppLoadedTrigger` on the initial configuration:

**Objective-C**

```objectivec
config.apm.enableAppStartTimeTracking = YES;
config.apm.enableManualAppLoadedTrigger = YES;
```

**Swift**

```swift
config.apm().enableAppStartTimeTracking = true
config.apm().enableManualAppLoadedTrigger = true
```

And then you need to call `appLoadingFinished` method.

It calculates and records the app launch time for performance monitoring.
It should be called when the app is loaded and it successfully displayed its first user-facing view. E.g. `viewDidAppear:` method of the root view controller or whatever place is suitable for the app's flow. Time passed since the app has started to launch will be automatically calculated and recorded for performance monitoring. App launch time can be recorded only once per app launch. So, the second and following calls to this method will be ignored.

**Objective-C**

```objectivec
[Countly.sharedInstance appLoadingFinished];
```

**Swift**

```swift
Countly.sharedInstance().appLoadingFinished()
```

If you also want to manipulate the app launch starting time instead of using the SDK calculated value then you will need to call a third method on the config object with the timestamp (in milliseconds) of that time you want:

**Objective-C**

```objectivec
long long timestamp = floor(NSDate.date.timeIntervalSince1970 * 1000) - 500;
[config.apm setAppStartTimestampOverride:timestamp];
```

**Swift**

```swift
long long timestamp = floor(NSDate.date.timeIntervalSince1970 * 1000) - 500;
config.apm().setAppStartTimestampOverride(timestamp)
```

### Manual Network Traces

You can record manual network traces using the`recordNetworkTrace:requestPayloadSize:responsePayloadSize:responseStatusCode:startTime:endTime:` method.

A network trace is a collection of measured information about a network request.
When a network request is completed, a network trace can be recorded manually to be analyzed in the Performance Monitoring feature later with the following parameters:

- `traceName`: A non-zero length valid string
- `requestPayloadSize`: Size of the request's payload in bytes
- `responsePayloadSize`: Size of the received response's payload in bytes
- `responseStatusCode`: HTTP status code of the received response
- `startTime`: UNIX time stamp in milliseconds for the starting time of the request
- `endTime`: UNIX time stamp in milliseconds for the ending time of the request

**Objective-C**

```objectivec
[Countly.sharedInstance recordNetworkTrace:@"/test/endpoint" requestPayloadSize:3445 responsePayloadSize:1290 responseStatusCode:200 startTime:1593418666954 endTime:1593418667384];
```

**Swift**

```
Countly.sharedInstance().recordNetworkTrace("/test/api", requestPayloadSize:3445, responsePayloadSize:1290, responseStatusCode:200, startTime:1593418666954, endTime:1593418667384)
```

### Custom Traces

You can also measure any operation you want and record it using custom traces. First, you need to start a trace by using the `startCustomTrace` method:

**Objective-C**

```objectivec
[Countly.sharedInstance startCustomTrace:@"unzipping_saved_files"];
```

**Swift**

```
Countly.sharedInstance().startCustomTrace("unzipping_saved_files")
```

Then you can end it using the `endCustomTrace:metrics:`method, optionally passing any metrics as key-value pairs:

**Objective-C**

```objectivec
[Countly.sharedInstance endCustomTrace:@"unzipping_saved_files" metrics:@{@"total_file_size": @1655700}];
```

**Swift**

```
Countly.sharedInstance().startCustomTrace("unzipping_saved_files", metrics:["total_file_size": 1655700])
```

The duration of the custom trace will be automatically calculated on ending. Trace names should be non-zero length valid strings. Trying to start a custom trace with the already started name will have no effect. Trying to end a custom trace with already ended (or not yet started) name will have no effect.

You can also cancel any custom trace you started, using `cancelCustomTrace:`method:

**Objective-C**

```objectivec
[Countly.sharedInstance cancelCustomTrace:@"unzipping_saved_files"];
```

**Swift**

```
Countly.sharedInstance().cancelCustomTrace("unzipping_saved_files")
```

Additionally, if you need you can cancel all custom traces you started, using the `clearAllCustomTraces`method:
