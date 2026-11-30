---
title: "Flutter  (22.02.0) > Remote config"
id: 15911440344601
url: https://support.countly.com/hc/en-us/articles/15911440344601-Flutter-22-02-0
section: "SDK Archive"
edited_at: 2026-05-19T16:02:47Z
page: ../flutter-22-02-0.md
---

## Remote config

Remote config allows you to modify how your app functions or looks by requesting key-value pairs from your Countly server. The returned values can be modified based on the user profile. For more details please see Remote Config documentation.

### Automatic remote config

There are two ways of acquiring remote config data, by automatic download or manual request. By default, automatic remote config is disabled and therefore without developer intervention no remote config values will be requested.

Automatic value download happens when the SDK is initiated or when the device ID is changed. To enable it, you have to call `setRemoteConfigAutomaticDownload` before init. As an optional value you can provide a callback to be informed when the request is finished.

```javascript
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setRemoteConfigAutomaticDownload(true, (error) {
   print(error);
});
```

If the callback returns a non-null value, then you can expect that the request failed and no values were updated.

When doing an automatic update, all locally stored values are replaced with the ones received (all locally stored ones are deleted and in their place are put new ones). It is possible that a previously valid key returns no value after an update.

### Manual remote config

There are three ways for manually requesting remote config update:

- Manually updating everything
- Manually updating specific keys
- Manually updating everything except specific keys

Each of these requests also has a callback. If that returns a non-null value, the request encountered some error and failed.

Functionally the manual update for everything `remoteConfigUpdate` is the same as the automatic update - replaces all stored values with the ones from the server (all locally stored ones are deleted and in their place are put new ones). The advantage is that you can make the request whenever it is desirable for you. It has a callback to let you know when it has finished.

```javascript
Countly.remoteConfigUpdate((result){
  print(result);
});
```

You might want to update only specific key values. For that you need to call `updateRemoteConfigForKeysOnly` with a list of keys you want to be updated. That list is an array with string values of those keys. It has a callback to let you know when the request has finished.

```javascript
Countly.updateRemoteConfigForKeysOnly(["name"],(result){
  print(result);
});
```

You might want to update all values except a few defined keys, for that call `updateRemoteConfigExceptKeys`. The key list is an array with string values of the keys. It has a callback to let you know when the request has finished.

```javascript
Countly.updateRemoteConfigExceptKeys(["url"],(result){
  print(result);
});
```

When making requests with an "inclusion" or "exclusion" array, if those arrays are empty or null, they will function the same as a simple manual request and will update all values. This means that it will also erase all keys not returned by the server.

### Getting remote config values

To request a stored value, call getRemoteConfigValueForKey with the specified key. If it returns null then no value was found. The SDK has no knowledge of the returned value type and therefore returns an Object. The developer needs to cast it to the appropriate type. The returned values can also be a JSONArray, JSONObject or just a simple value like int.

```javascript
Countly.getRemoteConfigValueForKey("name", (result){
  print(result);
});
```

### Clearing stored remote config values

At some point you might want to erase all values downloaded from the server. To achieve that you need to call one function.

```javascript
Countly.remoteConfigClearValues((result){
  print(result);
});
```
