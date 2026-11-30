---
title: "React Native (Bridge) (25.1.X) > Remote Config"
id: 20834348324380
url: https://support.countly.com/hc/en-us/articles/20834348324380-React-Native-Bridge-25-1-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:30Z
page: ../react-native-bridge-25-1-x.md
---

## Remote Config

Remote config allows you to modify how your app functions or looks by requesting key-value pairs from your Countly server. The returned values may be modified based on the user profile. For more details, please see the [Remote Config documentation](https://support.count.ly/hc/en-us/articles/9895605514009-Remote-Config).

### Manual Remote Config Download

There are three ways for manually requesting a remote config update:

- Manually updating everything
- Manually updating specific keys
- Manually updating everything except specific keys.

Each of these requests also has a callback. If the callback returns a non-null value, the request will encounter an error and fail.

The `remoteConfigUpdate` replaces all stored values with the ones from the server (all locally stored values are deleted and replaced with new ones). The advantage is that you can make the request whenever it is desirable for you. It has a callback to let you know when it has finished.

```javascript
Countly.remoteConfigUpdate(function(data){
  console.log(data);
});
```

Or you might only want to update specific key values. To do so, you will need to call `updateRemoteConfigForKeysOnly` with the list of keys you would like to be updated. That list is an array with the string values of those keys. It has a callback to let you know when the request has finished.

```javascript
Countly.updateRemoteConfigForKeysOnly(){
Countly.updateRemoteConfigForKeysOnly(["aa", "bb"],function(data){
  console.log(data);
});
```

Or you might want to update all the values except a few defined keys. To do so, call `updateRemoteConfigExceptKeys`. The key list is an array with string values of the keys. It has a callback to let you know when the request has finished.

```javascript
Countly.updateRemoteConfigExceptKeys(["aa", "bb"],function(data){
  console.log(data);
});
```

When making requests with an "inclusion" or "exclusion" array, if those arrays are empty or null, they will function the same as a simple manual request and will update all the values. This means it will also erase all keys not returned by the server.

### Getting Remote Config Values

To request a stored value, call `getRemoteConfigValueForKey` or `getRemoteConfigValueForKeyP` with the specified key.

```javascript
Countly.getRemoteConfigValueForKey("KeyName", function(data){
  console.log(data);
});

var data = await Countly.getRemoteConfigValueForKeyP("KeyName");
```

### Clearing Stored Remote Config Values

At some point, you might like to erase all the values downloaded from the server. You will need to call one function to do so.

```javascript
Countly.remoteConfigClearValues();
```
