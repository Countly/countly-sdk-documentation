---
title: "Android (23.8) > Remote Config"
id: 26446610705049
url: https://support.countly.com/hc/en-us/articles/26446610705049-Android-23-8
section: "SDK Archive"
edited_at: 2026-05-19T12:56:41Z
page: ../android-23-8.md
---

## Remote Config

Remote config allows you to modify how your app functions or looks by requesting key-value pairs from your Countly server. The returned values may be modified based on the user properties. For more details, please see the [Remote Config documentation](https://resources.count.ly/docs/remote-config).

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

```java
CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.enableRemoteConfigAutomaticTriggers(); // necessary to enable the feature
Countly.sharedInstance().init(config);
```

Another thing you can do is to enable value caching with the `enableRemoteConfigValueCaching` flag. If all values were not updated, you would have metadata indicating if a value belongs to the old or current user.

```java
CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.enableRemoteConfigValueCaching();
Countly.sharedInstance().init(config);
```

#### Manual Calls

There are three ways to trigger remote config value download manually:

- Manually downloading all keys
- Manually downloading specific keys
- Manually downloading, omitting (everything except) keys.

Each of these calls also has an optional parameter that you can provide a RCDownloadCallback to, which would be triggered when the download attempt has finished.

`dowloadAllKeys` is the same as the automatically triggered update - it replaces all stored values with the ones from the server (all locally stored values are deleted and replaced with new ones).

Or you might only want to update specific key values. To do so, you will need to call `downloadSpecificKeys` to downloads new values for the wanted keys. Those are provided with a String array.

Or you might want to update all the values except a few defined keys. To do so, call `downloadOmittingKeys` would update all values except the provided keys. The keys are provided with a String array.

**All Keys**

```java
Countly.sharedInstance().remoteConfig().downloadAllKeys(new RCDownloadCallback() {
    @Override
    public void callback(RequestResult rResult, String error, boolean fullValueUpdate, Map<String, RCData> downloadedValues) {
        if (rResult == RequestResult.Success) {
            // do sth
        } else {
            // do sth
        }
    }
});
```

**Certain Keys**

```java
Countly.sharedInstance().remoteConfig().downloadSpecificKeys(String[] keysToInclude, new RCDownloadCallback() {
    @Override
    public void callback(RequestResult rResult, String error, boolean fullValueUpdate, Map<String, RCData> downloadedValues) {
        if (rResult == RequestResult.Success) {
            // do sth
        } else {
            // do sth
        }
    }
});
```

**Omit Keys**

```java
Countly.sharedInstance().remoteConfig().downloadOmittingKeys(String[] keysToOmit, new RCDownloadCallback() {
    @Override
    public void callback(RequestResult rResult, String error, boolean fullValueUpdate, Map<String, RCData> downloadedValues) {
        if (rResult == RequestResult.Success) {
            // do sth
        } else {
            // do sth
        }
    }
});
```

When making requests with an "inclusion" or "exclusion" array, if those arrays are empty or null, they will function the same as a `dowloadAllKeys` request and will update all the values. This means it will also erase all keys not returned by the server.

### Accessing Values

To get a stored value, call `getValue` with the specified key. This returns an RCData object that contains the value of the key and the metadata about that value's owner. If value in RCData was `null` then no value was found or the value was `null`.

```java
Object value_1 = Countly.sharedInstance().remoteConfig().getValue("key_1").value;
Object value_2 = Countly.sharedInstance().remoteConfig().getValue("key_2").value;
Object value_3 = Countly.sharedInstance().remoteConfig().getValue("key_3").value;
Object value_4 = Countly.sharedInstance().remoteConfig().getValue("key_4").value;

int int_value = (int) value_1;
double double_value = (double) value_2;
JSONArray jArray = (JSONArray) value_3;
JSONObject jobj = (JSONObject) value_4;
```

If you want to get all values together you can use `getAllValues` which returns a Map\<String, RCData>. The SDK does not know the returned value type, so, it will return the `Object`. The developer then needs to cast it to the appropriate type. The returned values may also be `JSONArray`, `JSONObject`, or just a simple value, such as `int`.

```java
Map<String, RCData> allValues = Countly.sharedInstance().remoteConfig().getAllValues();

int int_value = (int) allValues["key_1"].value ;
double double_value = (double) allValues["key_2"].value;
JSONArray jArray = (JSONArray) allValues["key_3"].value;
JSONObject jobj = (JSONObject) allValues["key_4"].value;
```

RCData object has two keys: value (Object) and isCurrentUsersData (Boolean). Value holds the data sent from the server for the key that the RCData object belongs to. The isCurrentUsersData is only false when there was a device ID change, but somehow (or intentionally) a remote config value was not updated.

```java
Class RCData {
  Object value;
  Boolean isCurrentUsersData;
}
```

### Clearing Stored Values

At some point, you might like to erase all the values downloaded from the server. You will need to call one function to do so.

```java
Countly.sharedInstance().remoteConfig().clearAll();
```

### Global Download Callbacks

Also, you may provide a global callback function to be informed when the remote config download request is finished with `remoteConfigRegisterGlobalCallback` during the SDK initialization:

```java
CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.remoteConfigRegisterGlobalCallback(RCDownloadCallback callback);
Countly.sharedInstance().init(config);
```

RCDownloadCallback is called when the remote config download request is finished, and it would have the following parameters:

- `rResult`: RequestResult Enum (either Error, Success or NetworkIssue)
- `error`: String (error message. "null" if there is no error)
- `fullValueUpdate`: boolean ("true" - all values updated, "false" - a subset of values updated)
- `downloadedValues`: Map\<String, RCData> (the whole downloaded remote config values)

```java
RCDownloadCallback {
  void callback(RequestResult rResult, String error, boolean fullValueUpdate, Map<String, RCData> downloadedValues)
}
```

`downloadedValues` would be the downloaded remote config data where the keys are remote config keys, and their value is stored in RCData class with metadata showing to which user data belongs. The data owner will always be the current user.

You can also register (or remove) callbacks to do different things after the SDK initialization. You can register these callbacks multiple times:

```java
// register a callback
Countly.sharedInstance().remoteConfig().registerDownloadCallback(RCDownloadCallback callback);

// remove a callback
Countly.sharedInstance().remoteConfig().removeDownloadCallback(RCDownloadCallback callback);
```

### A/B Testing

Your users' participation in A/B tests can be coupled with or decoupled from the Remote Config feature in multiple ways. Possible ways to enroll or remove your users for A/B tests are listed below.

#### Enrollment on Download

You can enroll to available experiments when downloading the Remote Config values automatically. To do this you should call `enrollABOnRCDownload` method on the CountlyConfig object you pass for the initialization:

```java
CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.enrollABOnRCDownload ();
Countly.sharedInstance().init(config);
```

#### Enrollment on Access

> [!WARNING]
> Available starting from version 23.8.3

You can enroll to A/B tests while getting RC values from storage. You can use `getValueAndEnroll` while getting a single value and `getAllValuesAndEnroll` while getting all values to enroll to the keys that exist. If no value was stored for those keys these functions would not enroll the user. Both of these functions works the same way with their non-enrolling variants mentioned above, namely; `getValue` and `getValues`.

#### Enrollment on Action

To enroll a user into the A/B tests for the given keys you use the following method:

```java
Countly.sharedInstance().remoteConfig().enrollIntoABTestsForKeys(String[] keys);
```

Here the keys array is the mandatory parameter for this method to work.

#### Exiting A/B Tests

If you want to remove users from A/B tests of certain keys you can use the following function:

```java
Countly.sharedInstance().remoteConfig().exitABTestsForKeys(String[] keys);
```

Here if no keys are provided it would remove the user from all A/B tests instead.
