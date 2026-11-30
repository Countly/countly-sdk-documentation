---
title: "Android (22.09) > Remote Config"
id: 20128936020633
url: https://support.countly.com/hc/en-us/articles/20128936020633-Android-22-09
section: "SDK Archive"
edited_at: 2026-05-19T13:00:28Z
page: ../android-22-09.md
---

## Remote Config

Remote config allows you to modify how your app functions or looks by requesting key-value pairs from your Countly server. The returned values may be modified based on the user profile. For more details, please see the [Remote Config documentation](https://resources.count.ly/docs/remote-config).

### Automatic Remote Config

There are two ways of acquiring remote config data: automatic download or manual request. Automatic remote config has been disabled by default and, therefore, without developer intervention, no remote config values will be requested.

Automatic value download happens when the SDK is initiated or when the device ID is changed. You have to call `setRemoteConfigAutomaticDownload` on the configuration object that you will provide during init to enable it. As an optional value, you may provide a callback to be informed when the request is finished.

```java
CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.setRemoteConfigAutomaticDownload(true, new RemoteConfigCallback() {
    @Override public void callback(String error) {
        if (error == null) {
            Log.d(Countly.TAG, "Automatic remote config download has completed. " + Countly.sharedInstance().remoteConfig().getAllValues());
        } else {
            Log.d(Countly.TAG, "Automatic remote config download encountered a problem, " + error);
        }
    }
});
Countly.sharedInstance().init(config);
```

If the callback returns a non-null value, you can expect that the request failed and no values were updated.

When performing an automatic update, all locally stored values are replaced with the ones received (all locally stored values are deleted and replaced by new ones). It is possible that a previously valid key will return no value after an update.

### Manual Remote Config

There are three ways for manually requesting a remote config update: *Manually updating everything* Manually updating specific keys * Manually updating everything except specific keys.

Each of these requests also has a callback. If the callback returns a non-null value, the request will encounter an error and fail.

Functionally, the manual update for everything `remoteConfigUpdate` is the same as the automatic update - it replaces all stored values with the ones from the server (all locally stored values are deleted and replaced with new ones). The advantage is that you can make the request whenever it is desirable for you. It has a callback to let you know when it has finished.

```java
Countly.sharedInstance().remoteConfigUpdate(new RemoteConfig.RemoteConfigCallback() {
            @Override
            public void callback(String error) {
                if(error == null) {
                    Toast.makeText(activity, "Update finished", Toast.LENGTH_SHORT).show();
                } else {
                    Toast.makeText(activity, "Error: " + error, Toast.LENGTH_SHORT).show();
                }
            }
        });
```

Or you might only want to update specific key values. To do so, you will need to call `updateRemoteConfigForKeysOnly` with the list of keys you would like to be updated. That list is an array with the string values of those keys. It has a callback to let you know when the request has finished.

```java
Countly.sharedInstance().updateRemoteConfigForKeysOnly(new String[]{"aa", "dd"}, new RemoteConfig.RemoteConfigCallback() {
            @Override
            public void callback(String error) {
                if(error == null) {
                    Toast.makeText(activity, "Update with inclusion finished", Toast.LENGTH_SHORT).show();
                } else {
                    Toast.makeText(activity, "Error: " + error, Toast.LENGTH_SHORT).show();
                }
            }
        });
```

Or you might want to update all the values except a few defined keys. To do so, call `updateRemoteConfigExceptKeys`. The key list is an array with string values of the keys. It has a callback to let you know when the request has finished.

```java
Countly.sharedInstance().updateRemoteConfigExceptKeys(new String[]{"aa", "dd"}, new RemoteConfig.RemoteConfigCallback() {
            @Override
            public void callback(String error) {
                if (error == null) {
                    Toast.makeText(activity, "Update with exclusion finished", Toast.LENGTH_SHORT).show();
                } else {
                    Toast.makeText(activity, "Error: " + error, Toast.LENGTH_SHORT).show();
                }
            }
        });
```

When making requests with an "inclusion" or "exclusion" array, if those arrays are empty or null, they will function the same as a simple manual request and will update all the values. This means it will also erase all keys not returned by the server.

### Accessing Remote Config Values

To request a stored value, call `getRemoteConfigValueForKey` with the specified key. If it returns `null` then no value was found. The SDK has no knowledge of the returned value type, and therefore, it will return the `Object` . The developer then needs to cast it to the appropriate type. The returned values may also be `JSONArray`, `JSONObject`, or just a simple value, such as `int`.

```java
Object value_1 = Countly.sharedInstance().getRemoteConfigValueForKey("aa");
Object value_2 = Countly.sharedInstance().getRemoteConfigValueForKey("bb");
Object value_3 = Countly.sharedInstance().getRemoteConfigValueForKey("cc");
Object value_4 = Countly.sharedInstance().getRemoteConfigValueForKey("dd");

int int_value = (int) value_1;
double double_value = (double) value_2;
JSONArray jArray = (JSONArray) value_3;
JSONObject jobj = (JSONObject) value_4;
```

### Clearing Stored Values

At some point, you might like to erase all the values downloaded from the server. You will need to call one function to do so.

```java
Countly.sharedInstance().remoteConfigClearValues();
```
