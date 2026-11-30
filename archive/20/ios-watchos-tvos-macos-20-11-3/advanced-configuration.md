---
title: "iOS, watchOS, tvOS & macOS (20.11.3) > Advanced Configuration"
id: 4410229126809
url: https://support.countly.com/hc/en-us/articles/4410229126809-iOS-watchOS-tvOS-macOS-20-11-3
section: "SDK Archive"
edited_at: 2026-06-12T20:54:05Z
page: ../ios-watchos-tvos-macos-20-11-3.md
---

## Advanced Configuration

> [!NOTE]
> **Countly Code Generator**
>
> [The Countly Code Generator](https://code.count.ly) can be used to generate Countly iOS SDK code snippets easily and fast. You can provide values for your events, user profiles, or just start with basic integration. It will generate the necessary code for you.

### Debug Mode

If you would like to enable the Countly iOS SDK to debug mode, which logs internal info, errors, and warnings into your console, you can set the `enableDebug` flag on the `CountlyConfig` object before starting Countly.

**Objective-C**

```objectivec
config.enableDebug = YES;
```

**Swift**

```swift
config.enableDebug = true
```

Internal logging works only for Development environment where `DEBUG` flag is set in target's Build Settings.

#### Logger Delegate

For receiving the Countly iOS SDK's internal logs even in production builds, you can set `loggerDelegate` property on the `CountlyConfig` object. If set, the Countly iOS SDK will forward its internal logs to this delegate object regardless of `enableDebug` initial config value.

**Objective-C**

```objectivec
config.loggerDelegate = self; //or any other object to act as CountlyLoggerDelegate
```

**Swift**

```swift
config.loggerDelegate = self //or any other object to act as CountlyLoggerDelegate
```

`internalLog:` method declared as `required` in `CountlyLoggerDelegate` protocol will be called with log `NSString`.

**Objective-C**

```objectivec
// CountlyLoggerDelegate protocol method
- (void)internalLog:(NSString *)log
{

}
```

**Swift**

```swift
// CountlyLoggerDelegate protocol method
func internalLog(_ log: String)
{

}
```

### Additional Features

If you would like to use additional features, such as **PushNotifications**, **CrashReporting,** and **AutoViewTracking,** you can specify them in the `features` array on the `CountlyConfig` object before you start:

**Objective-C**

```objectivec
- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary *)launchOptions
{
    CountlyConfig* config = CountlyConfig.new;
    config.appKey = @"YOUR_APP_KEY";
    config.host = @"https://YOUR_COUNTLY_SERVER";
  
    //You can specify additional features you want here
    config.features = @[CLYPushNotifications, CLYCrashReporting, CLYAutoViewTracking];
 
    [Countly.sharedInstance startWithConfig:config];

    // your code
  
    return YES;
}
```

**Swift**

```swift
func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplicationLaunchOptionsKey: Any]?) -> Bool
{
    let config: CountlyConfig = CountlyConfig()
    config.appKey = "YOUR_APP_KEY"
    config.host = "https://YOUR_COUNTLY_SERVER"

    //You can specify additional features you want here
    config.features = [CLYPushNotifications, CLYCrashReporting, CLYAutoViewTracking]

    Countly.sharedInstance().start(with: config)
    
    // your code

    return true
}
```

Available additional features per platform:

```
iOS
  CLYPushNotifications
  CLYCrashReporting
  CLYAutoViewTracking

watchOS
  CLYCrashReporting

tvOS
  CLYCrashReporting
  CLYAutoViewTracking

macOS
  CLYPushNotifications
  CLYCrashReporting
```

### Device ID

You can configure the device ID using the `CountlyConfig` object and helper methods:

#### Using a Custom Device ID

If you would like to use a custom device ID, you can set the `deviceID` property on the `CountlyConfig` object. If the `deviceID` property is not set explicitly, a [default device ID](https://support.count.ly/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS#default-device-id) will be used depending on the platform.

**Objective-C**

```objectivec
config.deviceID = @"customDeviceID";  //Optional custom device ID
```

**Swift**

```swift
config.deviceID = "customDeviceID"  //Optional custom device ID
```

**Note:** Once set, the device ID will be persistently stored on the device after the first app launch, and the `deviceID` property will be ignored on the following app launches, until the app is deleted and re-installed or a `resetStoredDeviceID` flag is set. For further details, please see the [Resetting Stored Device ID](https://support.count.ly/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS#resetting-stored-device-id) section.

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

Or by passing as an argument for `deviceID` parameter on `setNewDeviceID:onServer`method any time:

**Objective-C**

```objectivec
[Countly.sharedInstance setNewDeviceID:CLYTemporaryDeviceID onServer:NO];
```

**Swift**

```swift
Countly.sharedInstance().setNewDeviceID(CLYTemporaryDeviceID, onServer:false)
```

**Note:** When passing `CLYTemporaryDeviceID` for `deviceID` parameter, argument for `onServer`parameter does not matter.

As long as the device ID value is `CLYTemporaryDeviceID`, the SDK will be in temporary device ID mode and all requests will be on hold, but they will be persistently stored.

When in temporary device ID mode, method calls for presenting feedback widgets and updating remote config will be ignored.

Later, when the real device ID is set using `setNewDeviceID:onServer` method, all requests which have been kept on hold until that point will start with the real device ID:

**Objective-C**

```objectivec
[Countly.sharedInstance setNewDeviceID:@"real_device_id" onServer:NO];
```

**Swift**

```swift
Countly.sharedInstance().setNewDeviceID("real_device_id", onServer:false)
```

**Note:** When setting real device ID while the current device ID is `CLYTemporaryDeviceID`, argument for the `onServer` parameter does not matter.

#### Changing Device ID

You can use the `setNewDeviceID:onServer` method to change the device ID on runtime **after you start Countly**. You can either allow the device to be counted as a new device or merge existing data on the server.

If the`onServer` bool is set, the old device ID on the server will be replaced with the new one, and data associated with the old device ID will be merged automatically.

**Objective-C**

```objectivec
[Countly.sharedInstance setNewDeviceID:@"new_device_id" onServer:YES];
//replace and merge on server
```

**Swift**

```swift
Countly.sharedInstance().setNewDeviceID("new_device_id", onServer:true)
//replace and merge on server
```

Otherwise, if `onServer` bool is **not** set, the device will be counted as a new device on the server.

**Objective-C**

```objectivec
[Countly.sharedInstance setNewDeviceID:@"new_device_id" onServer:NO];
//no replace and merge on server, device will be counted as new
```

**Swift**

```swift
Countly.sharedInstance().setNewDeviceID("new_device_id", onServer:false)
//no replace and merge on server, device will be counted as new
```

**Note:** To switch back to the default device ID, you can pass `CLYDefaultDeviceID`.

#### Handling User Login and Logout

If your app allows users to login, logged-in users can be tracked with a custom user ID (such as accountID, username, memberID, email, etc.) instead of a device ID. For these cases, you can use the `userLoggedIn` and `userLoggedOut` convenience methods for changing the device ID.

The`userLoggedIn` method handles switching from the device ID to a custom user ID for logged-in users. It is just a convenience method that sets passed user IDs as a new device ID and merges the existing data on the server.

**Objective-C**

```objectivec
[Countly.sharedInstance userLoggedIn:@"UserID"];
```

**Swift**

```swift
Countly.sharedInstance().userLogged(in:"UserID")
```

The`userLoggedOut` method handles switching from the custom user ID to a default device ID for logged-out users. It is just a convenience method that handles setting the device ID to a default one and starting a new session. Afterwards, logged-out user's data will be tracked using the default device ID.

**Objective-C**

```objectivec
[Countly.sharedInstance userLoggedOut];
```

**Swift**

```swift
Countly.sharedInstance().userLoggedOut()
```

#### Resetting Stored Device ID

In order to handle device ID changes for logged-in and logged-out users, the device ID specified in the `CountlyConfig` object of the `deviceID` property (or the default device ID, if not specified) will be persistently stored as well as the device ID passed to the `setNewDeviceID:onServer`method at any time upon the first app launch. By this point, until you delete and re-install the app, the Countly iOS SDK will continue to use the stored device ID and ignore the `deviceID` property. So, if you set the `deviceID` property to something different upon future app launches during development, it will have no effect. In this case, you can set the `resetStoredDeviceID` flag on the `CountlyConfig` object in order to reset the stored device ID. This will reset the initially stored device ID and the Countly iOS SDK will work as if it is the first app launch.

**Objective-C**

```objectivec
config.resetStoredDeviceID = YES;
```

**Swift**

```swift
config.resetStoredDeviceID = true
```

After you start Countly once with the `resetStoredDeviceID` flag while developing, you can remove that line. The `resetStoredDeviceID` flag is not meant for production. It is only for debugging purposes while performing development and not being able to delete and re-install the app.

#### Getting Device ID

You can use `deviceID`method to get current device ID:

**Objective-C**

```objectivec
[Countly.sharedInstance deviceID];
```

**Swift**

```swift
Countly.sharedInstance().deviceID()
```

It can be used for handling data export and/or removal requests as part of your app's data privacy compliance.

#### Device ID Type

You can use `deviceIDType` method which returns a `CLYDeviceIDType` to get current device ID type:

**Objective-C**

```objectivec
[Countly.sharedInstance deviceIDType];
```

**Swift**

```swift
Countly.sharedInstance().deviceIDType()
```

Device ID type can be one of the following:
`CLYDeviceIDTypeCustom` : Custom device ID set by app developer.
`CLYDeviceIDTypeTemporary` : Temporary device ID.
`CLYDeviceIDTypeIDFV` : Default device ID type used by the SDK on iOS and tvOS.
`CLYDeviceIDTypeNSUUID` : Default device ID type used by the SDK on watchOS and macOS.

### App Key

#### Changing App Key

You can configure the current app key after you started the SDK using `setNewAppKey:`method:

**Objective-C**

```objectivec
[Countly.sharedInstance setNewAppKey:@"NewAppKey"];
```

**Swift**

```swift
Countly.sharedInstance().setNewAppKey("NewAppKey")
```

The new app key will be used for all the new requests after setting it. Requests already queued previously will keep using the old app key. Before switching to new app key, this method suspends the SDK and resumes it immediately after. The new app key needs to be a non-zero length string, otherwise the method call is ignored. `recordPushNotificationToken` and `updateRemoteConfigWithCompletionHandler:` methods can need to be manually called again after the app key change.

#### Replacing App Keys in Queue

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

#### Removing App Keys from Queue

You can remove requests whose app key is different than the current app key in the request queue using `removeDifferentAppKeysFromQueue`method:

**Objective-C**

```objectivec
[Countly.sharedInstance removeDifferentAppKeysFromQueue];
```

**Swift**

```swift
Countly.sharedInstance().removeDifferentAppKeysFromQueue()
```

### Security

You can specify extra security features on the `CountlyConfig` object:

#### Pinned Certificates

You can use optional `pinnedCertificates` on the `CountlyConfig` object for specifying bundled certificates to be used for public key pinning. Certificates from your Countly Server must be DER encoded and should have a `.der`, `.cer` or `.crt` extension. They must also be added to your project and be included in the Copy Bundles Resources.

**Objective-C**

```objectivec
config.pinnedCertificates = @[@"mycertificate.cer"];
```

**Swift**

```swift
config.pinnedCertificates = ["mycertificate.cer"]
```

#### Custom Header Field

You can set the optional `customHeaderFieldName` to be sent with every request. This can be useful if your server requires special headers to be sent for security reasons. Every request sent to the Countly Server will have this custom HTTP header and its value will be what you specify as the `customHeaderFieldValue`property.

**Objective-C**

```objectivec
config.customHeaderFieldName = @"X-My-Custom-Field";
config.customHeaderFieldValue = @"my_custom_value";
```

**Swift**

```swift
config.customHeaderFieldName = "X-My-Custom-Field"
config.customHeaderFieldValue = "my_custom_value"
```

If you do not set the `customHeaderFieldValue` value while setting the `customHeaderFieldName` upon the initial Countly configuration (in case the value is not available upon app launch and has to be retrieved later on), requests will not start until you set it using the `setCustomHeaderFieldValue`method at a later time.

**Objective-C**

```objectivec
[Countly.sharedInstance setCustomHeaderFieldValue:@"my_custom_value"];
```

**Swift**

```swift
Countly.sharedInstance().setCustomHeaderFieldValue("my_custom_value")
```

#### Parameter Tampering Protection

You can set the optional `secretSalt` to be used for calculating the checksum of the request data which will be sent with each request using the `&checksum256` field. You will need to set the exact same `secretSalt`on the Countly Server. If the `secretSalt`on the Countly Server is set, all requests would be checked for validity of the `&checksum256`field before being processed.

**Objective-C**

```objectivec
config.secretSalt = @"mysecretsalt";
```

**Swift**

```swift
config.secretSalt = "mysecretsalt"
```

### Other Settings

You can further specify your optional settings on the `CountlyConfig`:

#### Update Session Period

You can specify the `updateSessionPeriod` on the `CountlyConfig` object before starting Countly. It is used for session updating and periodically sending queued events to the server. If the `updateSessionPeriod` is not explicitly set, the default setting will be at **60 seconds** for iOS, tvOS & macOS, and **20 seconds** for watchOS.

**Objective-C**

```objectivec
config.updateSessionPeriod = 300;
```

**Swift**

```swift
config.updateSessionPeriod = 300
```

#### Event Send Threshold

You can specify the `eventSendThreshold` on the `CountlyConfig` object before starting Countly. It is used to send **events** requests to the server when the number of recorded events reaches the threshold without waiting for the next update session request. If the `eventSendThreshold` is not explicitly set, the default setting will be at **10** for iOS, tvOS & macOS, and **3** for watchOS.

**Objective-C**

```objectivec
config.eventSendThreshold = 5;
```

**Swift**

```swift
config.eventSendThreshold = 5
```

#### Stored Requests Limit

You can specify the `storedRequestsLimit` on the `CountlyConfig` object before starting Countly. It is used to limit the number of requests stored when there is a Countly Server connection problem. If your Countly Server is down, queued requests can reach excessive numbers, causing delivery problems to the server and requests stored on the device. To prevent this from happening, the Countly iOS SDK will only store requests up to the `storedRequestsLimit`. If the number of stored requests reaches the `storedRequestsLimit`, the Countly iOS SDK will start to drop the oldest requests, storing the newest ones in their place. If the `storedRequestsLimit` is not explicitly set, the default setting will be at **1,000**.

**Objective-C**

```objectivec
config.storedRequestsLimit = 5000;
```

**Swift**

```swift
config.storedRequestsLimit = 5000
```

#### Always use the POST method

You can set the `alwaysUsePOST` flag on the`CountlyConfig` object before starting Countly. This flag is used for sending all requests using the HTTP POST method, regardless of their data size. If set, all requests will be sent using the HTTP POST method. Otherwise, only the requests with a file upload or data size of more than 2,048 bytes will be sent using the HTTP POST method.

**Objective-C**

```objectivec
config.alwaysUsePOST = YES;
```

**Swift**

```swift
config.alwaysUsePOST = true
```

#### Custom URLSessionConfiguration

For additional networking settings, you can optionally set a custom `URLSessionConfiguration` on the `CountlyConfig` object, to be used with all requests sent to Countly Server.

If `URLSessionConfiguration` is not set, `NSURLSessionConfiguration`'s `defaultSessionConfiguration` will be used by default.

**Objective-C**

```objectivec
config.URLSessionConfiguration = NSURLSessionConfiguration.ephemeralSessionConfiguration;
```

**Swift**

```
config.URLSessionConfiguration = URLSessionConfiguration.ephemeral
```

#### Manual Session Handling

You can set the `manualSessionHandling` flag on the `CountlyConfig` object before starting Countly to handle sessions manually.

**Objective-C**

```objectivec
config.manualSessionHandling = YES;
```

**Swift**

```swift
config.manualSessionHandling = true
```

By default, the Countly iOS SDK tracks sessions automatically and sends the `begin_session`request upon initialization, the `end_session` request when the app goes to the background, and the `begin_session` request again when the app comes back to the foreground. In addition, the Countly iOS SDK automatically sends a periodical (60 sec by default) update session request while the app is in the foreground.

If the `manualSessionHandling` flag is set, the Countly iOS SDK does not send these requests automatically, meaning you will need to manually call the `beginSession`, `updateSession` and `endSession` methods after you start Countly, depending on your own definition of a session.

**Objective-C**

```objectivec
[Countly.sharedInstance beginSession];
[Countly.sharedInstance updateSession];
[Countly.sharedInstance endSession];
```

**Swift**

```swift
Countly.sharedInstance().beginSession()
Countly.sharedInstance().updateSession()
Countly.sharedInstance().endSession()
```

#### Custom Metrics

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

```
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

#### Attribution

You can use `attributionID` property on `CountlyConfig` object to specify IDFA for campaign attribution before starting the SDK. If set, it will be sent with every `begin_session` request.

**Objective-C**

```objectivec
config.attributionID = @"IDFA_VALUE_YOU_GET_FROM_THE_SYSTEM";
```

**Swift**

```swift
config.attributionID = "IDFA_VALUE_YOU_GET_FROM_THE_SYSTEM"
```

You can also use `recordAttributionID:` method to specify it later:

**Objective-C**

```objectivec
[Countly.sharedInstance recordAttributionID:@"IDFA_VALUE_YOU_GET_FROM_THE_SYSTEM"];
```

**Swift**

```swift
Countly.sharedInstance().recordAttributionID("IDFA_VALUE_YOU_GET_FROM_THE_SYSTEM")
```

This method overrides `attributionID` property specified on initial configuration, and sends an immediate request.

For obtaining IDFA please see: [https://developer.apple.com/documentation/adsupport/asidentifiermanager/1614151-advertisingidentifier?language=objc](https://developer.apple.com/documentation/adsupport/asidentifiermanager/1614151-advertisingidentifier?language=objc)

And for App Tracking Transparency permission required on iOS 14.5+ please see: [https://developer.apple.com/documentation/apptrackingtransparency?language=objc](https://developer.apple.com/documentation/apptrackingtransparency?language=objc)
