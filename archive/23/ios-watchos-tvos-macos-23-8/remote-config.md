---
title: "iOS, watchOS, tvOS & macOS (23.8) > Remote Config"
id: 26447578557465
url: https://support.countly.com/hc/en-us/articles/26447578557465-iOS-watchOS-tvOS-macOS-23-8
section: "SDK Archive"
edited_at: 2026-05-19T12:49:23Z
page: ../ios-watchos-tvos-macos-23-8.md
---

## Remote Config

Remote config allows you to modify how your app functions or looks by requesting key-value pairs from your Countly server. The returned values may be modified based on the user properties. For more details, please see the [Remote Config documentation](https://support.count.ly/hc/en-us/articles/360037270492-Remote-config).

Once downloaded, Remote config values will be saved persistently and available on your device between app restarts unless they are erased.

The two ways of acquiring remote config data are enabling automatic download triggers or manual requests.

If a full download of remote config values is performed, the previous list of values is replaced with the new one. If a partial download is performed, only the retrieved keys are updated, and values that are not part of that download stay as they were. A previously valid key may return no value after a full download.

### Downloading Values

#### Automatic Remote Config Triggers

Automatic remote config triggers have been turned off by default; therefore, no remote config values will be requested without developer intervention.

The automatic download triggers that would trigger a full value download are:

- when the SDK has finished initializing
- after the device ID is changed without merging
- when user gets out of temp ID mode
- when 'remote-config' consent is given after it had been removed before (if consents are enabled)

To enable the automatic triggers, you have to call `enableRemoteConfigAutomaticTriggers` on the configuration object you will provide during init.

**Objective-C**

```objectivec
config.enableRemoteConfigAutomaticTriggers = YES;
```

**Swift**

```swift
config.enableRemoteConfigAutomaticTriggers = true
```

Another thing you can do is to enable value caching with the `enableRemoteConfigValueCaching` flag. If all values were not updated, you would have metadata indicating if a value belongs to the old or current user.

**Objective-C**

```objectivec
config.enableRemoteConfigValueCaching = YES;
```

**Swift**

```swift
config.enableRemoteConfigValueCaching = true
```

#### Manual Calls

There are three ways to trigger remote config value download manually:

- Manually downloading all keys
- Manually downloading specific keys
- Manually downloading, omitting (everything except) keys.

Each of these calls also has an optional parameter that you can provide a RCDownloadCallback to, which would be triggered when the download attempt has finished.

`downloadKeys` is the same as the automatically triggered update - it replaces all stored values with the ones from the server (all locally stored values are deleted and replaced with new ones).

**Objective-C**

```objectivec
[Countly.sharedInstance.remoteConfig downloadKeys:^(CLYRequestResult _Nonnull response, NSError * _Nonnull error, BOOL fullValueUpdate, NSDictionary<NSString *,CountlyRCData *> * _Nonnull downloadedValues) {
   //...
}];
```

**Swift**

```swift
Countly.sharedInstance().remoteConfig.downloadKeys { response, error, fullValueUpdate, downloadedValues in
   //...
}
```

Or you might only want to update specific key values. To do so, you will need to call `downloadSpecificKeys` to downloads new values for the wanted keys. Those are provided with a String array.

**Objective-C**

```objectivec
[Countly.sharedInstance.remoteConfig downloadSpecificKeys:NSArray *keys completionHandler:^(CLYRequestResult _Nonnull response, NSError * _Nonnull error, BOOL fullValueUpdate, NSDictionary<NSString *,CountlyRCData *> * _Nonnull downloadedValues) {
   //...
}];
```

**Swift**

```swift
Countly.sharedInstance().remoteConfig.downloadSpecificKeys(keys, completionHandler: { response, error, fullValueUpdate, downloadedValues in
   //...
})
```

Or you might want to update all the values except a few defined keys. To do so, call `downloadOmittingKeys` would update all values except the provided keys. The keys are provided with a String array.

**Objective-C**

```objectivec
[Countly.sharedInstance.remoteConfig downloadOmittingKeys:NSArray *omitKeys completionHandler:^(CLYRequestResult _Nonnull response, NSError * _Nonnull error, BOOL fullValueUpdate, NSDictionary<NSString *,CountlyRCData *> * _Nonnull downloadedValues) {
   //...
}];
```

**Swift**

```swift
Countly.sharedInstance.remoteConfig.downloadOmittingKeys(omitKeys, completionHandler: { response, error, fullValueUpdate, downloadedValues in
   //...
})
```

When making requests with an "inclusion" or "exclusion" array, if those arrays are empty or null, they will function the same as an update all request and will update all the values. This means it will also erase all keys not returned by the server.

### Accessing Values

To get a stored value, call `getValue` with the specified key. This returns an CountlyRCData object that contains the value of the key and the metadata about that value's owner. If value in CountlyRCData was `null` then no value was found or the value was `null`.

**Objective-C**

```objectivec
id value_1 = [Countly.sharedInstance.remoteConfig getValue:@"key_1"].value;
id value_2 = [Countly.sharedInstance.remoteConfig getValue:@"key_2"].value;
id value_3 = [Countly.sharedInstance.remoteConfig getValue:@"key_3"].value;
id value_4 = [Countly.sharedInstance.remoteConfig getValue:@"key_4"].value;

int intValue = [value_1 isKindOfClass:[NSNumber class]] ? [(NSNumber *)value_1 intValue] : 0;
double doubleValue = [value_2 isKindOfClass:[NSNumber class]] ? [(NSNumber *)value_2 doubleValue] : 0.0;
NSArray *jArray = [value_3 isKindOfClass:[NSArray class]] ? (NSArray*)value_3 : @[];
NSDictionary *jObj = [value_4 isKindOfClass:[NSDictionary class]] ? (NSDictionary*)value_4 : @{};
```

**Swift**

```swift
let value_1 = Countly.sharedInstance().remoteConfig.getValue("key_1")?.value
let value_2 = Countly.sharedInstance().remoteConfig.getValue("key_2")?.value
let value_3 = Countly.sharedInstance().remoteConfig.getValue("key_3")?.value
let value_4 = Countly.sharedInstance().remoteConfig.getValue("key_4")?.value

let intValue = value_1 as? Int ?? 0
let doubleValue = value_2 as? Double ?? 0.0
let jArray = value_3 as? [Any] ?? []
let jObj = value_4 as? [String: Any] ?? [:]
```

If you want to get all values together you can use `getAllValues` which returns an NSDictionary\<NSString *, CountlyRCData*>. The SDK does not know the returned value type, so, it will return the `Any`. The developer then needs to cast it to the appropriate type. The returned values may also be `JSONArray`, `JSONObject`, or just a simple value, such as `NSNumber`.

**Objective-C**

```objectivec
NSDictionary<NSString*, CountlyRCData*> *allValues = [Countly.sharedInstance.remoteConfig getAllValues];

int intValue = [(NSNumber *)allValues[@"key_1"] intValue];
double doubleValue = [(NSNumber *)allValues[@"key_2"] doubleValue];
NSArray*jArray = (NSArray *)allValues[@"key_3"];
NSDictionary*jObj = (NSDictionary *)allValues[@"key_4"];
```

**Swift**

```swift
let allValues = Countly.sharedInstance().remoteConfig.getAllValues()

let intValue = (allValues["key_1"] as? NSNumber)?.intValue ?? 0
let doubleValue = (allValues["key_2"] as? NSNumber)?.doubleValue ?? 0.0
let jArray = allValues["key_3"] as? [Any] ?? []
let jObj = allValues["key_4"] as? [String: Any] ?? [:]
```

CountlyRCData object has two keys: value (Any) and isCurrentUsersData (Bool). Value holds the data sent from the server for the key that the CountlyRCData object belongs to. The isCurrentUsersData is only false when there was a device ID change, but somehow (or intentionally) a remote config value was not updated.

**Objective-C**

```objectivec
@interface CountlyRCData : NSObject

@property (nonatomic) id value;
@property (nonatomic) BOOL isCurrentUsersData;

@end
```

**Swift**

```swift
class CountlyRCData {
    var value: Any
    var isCurrentUsersData: Bool
}
```

### Clearing Stored Values

At some point, you might like to erase all the values downloaded from the server. You will need to call one function to do so.

**Objective-C**

```objectivec
[Countly.sharedInstance.remoteConfig clearAll];
```

**Swift**

```swift
Countly.sharedInstance().remoteConfig.clearAll()
```

### Global Download Callbacks

Also, you may provide callback functions to be informed when the request is finished with `remoteConfigRegisterGlobalCallback`method during SDK initialization:

**Objective-C**

```objectivec
[config remoteConfigRegisterGlobalCallback:^(CLYRequestResult _Nonnull response, NSError * _Nonnull error, BOOL fullValueUpdate, NSDictionary<NSString *,CountlyRCData *> * _Nonnull downloadedValues) {
    // ...
}]
```

**Swift**

```swift
config.remoteConfigRegisterGlobalCallback { response, error, fullValueUpdate, downloadedValues in
    // ...
}
```

RCDownloadCallback is called when the remote config download request is finished, and it would have the following parameters:

- `response`: CLYRequestResult Enum (either CLYResponseError, CLYResponseSuccess or CLYResponseNetworkIssue)
- `error`: NSError (error message. "null" if there is no error)
- `fullValueUpdate`: BOOL ("true" - all values updated, "false" - a subset of values updated)
- `downloadedValues`: NSDictionary\<NSString *,CountlyRCData*> (the whole downloaded remote config values)

**Objective-C**

```objectivec
typedef void (^RCDownloadCallback)(CLYRequestResult response, NSError *_Nullable error, BOOL fullValueUpdate, NSDictionary<NSString*, CountlyRCData *>* downloadedValues);
```

**Swift**

```swift
typealias RCDownloadCallback = (CLYRequestResult, Error?, Bool, [String: CountlyRCData]?) -> Void
```

`downloadedValues` would be the downloaded remote config data where the keys are remote config keys, and their value is stored in CountlyRCData class with metadata showing to which user data belongs. The data owner will always be the current user if caching is not enabled.

You can also register (or remove) RCDownloadCallbacks to do different things after the SDK initialization. You can register callbacks multiple times:

**Objective-C**

```objectivec
// register a callback
[Countly.sharedInstance.remoteConfig registerDownloadCallback:^(CLYRequestResult _Nonnull response, NSError *_Nonnull error, BOOL fullValueUpdate, NSDictionary<NSString *,CountlyRCData*> * _Nonnull downloadedValues) {
   //...
}];

// remove a callback
[Countly.sharedInstance.remoteConfig removeDownloadCallback:^(CLYRequestResult _Nonnull response, NSError *_Nonnull error, BOOL fullValueUpdate, NSDictionary<NSString *,CountlyRCData*> * _Nonnull downloadedValues) {
   //...
}];
```

**Swift**

```swift
// register a callback
Countly.sharedInstance().remoteConfig.removeDownloadCallback{ response, error, fullValueUpdate, downloadedValues in
   //...
}

// remove a callback
Countly.sharedInstance().remoteConfig.removeDownloadCallback{ response, error, fullValueUpdate, downloadedValues in
   //...
}
```

### A/B Testing

You can enroll your users into into A/B tests for certain keys or remove them from some or all existing A/B tests available.

#### Enrollment on Download

You can enroll to available experiments when downloading the Remote Config values automatically. To do this you should call `enrollABOnRCDownload` method on the configuration object you pass for the initialization:

```objectivec
config.enrollABOnRCDownload= YES;
```

#### Enrollment on Access

> [!WARNING]
> Available starting from version 23.8.3

You can also enroll to A/B tests while getting RC values from storage. You can use `getValueAndEnroll` while getting a single value and `getAllValuesAndEnroll` while getting all values to enroll to the keys that exist. If no value was stored for those keys these functions would not enroll the user. Both of these functions works the same way with their non-enrolling variants, namely; `getValue` and `getAllValues`.

#### Enrollment on Action

To enroll a user into the A/B tests for the given keys you use the following method:

**Objective-C**

```objectivec
[Countly.sharedInstance.remoteConfig enrollIntoABTestsForKeys:NSArray *keys];
```

**Swift**

```swift
Countly.sharedInstance().remoteConfig.enrollIntoABTests(forKeys: keys as [String])
```

Here the keys array is the mandatory parameter for this method to work.

#### Exiting A/B Tests

If you want to remove users from A/B tests of certain keys you can use the following function:

**Objective-C**

```objectivec
[Countly.sharedInstance.remoteConfig exitABTestsForKeys:NSArray *keys];
```

**Swift**

```swift
Countly.sharedInstance().remoteConfig.exitABTestsForKeys(forKeys: keys as [String])
```

Here if no keys are provided it would remove the user from all A/B tests instead.
