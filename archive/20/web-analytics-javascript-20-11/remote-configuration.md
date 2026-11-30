---
title: "Web analytics (JavaScript) (20.11) > Remote configuration"
id: 4408793793689
url: https://support.countly.com/hc/en-us/articles/4408793793689-Web-analytics-JavaScript-20-11
section: "SDK Archive"
edited_at: 2026-10-01T21:08:16Z
page: ../web-analytics-javascript-20-11.md
---

## Remote configuration

Remote configuration functionality is disabled by default and needs to be explicitly enabled.

When remote configuration is enabled, the SDK will only try to fetch it once upon SDK initialization and will receive the initially remote configuration and persistently store it.

In the event of one of the following sessions, assuming it would not be possible to load the remote configuration from storage, you will receive an error object in the callback, but you will still have the stored values of the cached remote configuration object.

### Enabling Remote configuration

You may enable remote configuration by providing the *remote_config* setting when initializing the SDK.

If you provide a callback, it will be called when remote configuration is initially loaded and reloaded if you change the device_id.

**Asynchronous**

```javascript
//to enable remote configuration

//before loading Countly script
Countly.remote_config = true;

//or provide a callback to be notified when configs are loaded
Countly.remote_config = function(err, remoteConfigs){
    if (!err) {
        //we have our remoteConfigs here
        console.log(remoteConfigs);
    }
};
```

**Synchronous**

```javascript
//to enable remote configuration
Countly.init({
    debug:false,
    app_key:"YOUR_APP_KEY",
    device_id:"1234-1234-1234-1234",
    url: "https://try.count.ly",
    remote_config: true //this will enable loading remote configuration
});

//or provide a callback to be notified when configs are loaded
Countly.init({
    debug:false,
    app_key:"YOUR_APP_KEY",
    device_id:"1234-1234-1234-1234",
    url: "https://try.count.ly",
    remote_config: function(err, remoteConfigs){
        if (!err) {
            //we have our remoteConfigs here
            console.log(remoteConfigs);
        }
    }
});
```

### Receiving configuration values

You receive the initially loaded remote configuration values in the provided callback, but if you need to get an updated version afterward, you can manually reload it.

You may call *get_remote_config* each time you would like to receive the remote config object of a value for a specific key.

This method should be called once the remote configurations have been successfully loaded, or it will simply return an empty object or undefined values.

```javascript
//get whole remote config object
var remoteConfig = Countly.get_remote_config();

//or get value for specific key like 'test'
var test = Countly.get_remote_config("test");
```

### Reloading configuration values

Should you need to reload the remote config in order to receive the latest value, call the *fetch_remote_config* method.

By using this method, you may reload the entire object or simply reload some specific keys or omit some specific keys in order to decrease the amount of data transfer needed, assuming the values for some of the keys are large.

```javascript
//reload whole configuration object
Countly.fetch_remote_config(function(err, remoteConfigs){
    if (!err) {
        console.log(remoteConfigs);
    }
});

//reload specific keys only, as `key1` and `key2`
Countly.fetch_remote_config(["key1","key2"], function(err, remoteConfigs){
    if (!err) {
        console.log(remoteConfigs);
    }
});

//reload all key values except specific keys, as `key1` and `key2
Countly.fetch_remote_config(null, ["key1","key2"], function(err, remoteConfigs){
    if (!err) {
        console.log(remoteConfigs);
    }
});
```
