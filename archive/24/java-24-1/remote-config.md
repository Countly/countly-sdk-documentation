---
title: "Java (24.1) > Remote Config"
id: 30154812116508
url: https://support.countly.com/hc/en-us/articles/30154812116508-Java-24-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:25Z
page: ../java-24-1.md
---

## Remote Config

Remote config allows you to modify the app by requesting key-value pairs from the Countly server. The returned values can be changed based on the users. For more details, please see the Remote Config [documentation](https://support.count.ly/hc/en-us/articles/9895605514009-Remote-Config). It is accessible through `Countly.instance().remoteConfig()` interface. Remote config values are stored when downloaded unless they are deleted. Also, if values downloaded with full update, stored values are overwritten by newly downloaded values.;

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

`dowloadAllKeys` is the same as the automatic update - it replaces all stored values with the ones from the server (all locally stored values are deleted and replaced with new ones).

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

When making requests with an "keysToInclude" or "keysToOmit" array, if those arrays are empty or null, they will function the same as a `dowloadAllKeys` request and will update all the values. This means it will also erase all keys not returned by the server.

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
