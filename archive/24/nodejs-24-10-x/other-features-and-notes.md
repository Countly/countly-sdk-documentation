---
title: "NodeJS (24.10.X) > Other Features and Notes"
id: 31155373645468
url: https://support.countly.com/hc/en-us/articles/31155373645468-NodeJS-24-10-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:23Z
page: ../nodejs-24-10-x.md
---

## Other Features and Notes

### SDK Config Parameters Explained

Here are the properties you can setup on Countly initialization

- **app_key** - Mandatory! The App Key for your app which created in Countly.
- **url** - Mandatory! Countly server URL. You must use your server URL here!
- **device_id** - To identify a visitor, SDK will auto-generate if not provided!
- **app_version** - Version of your app or website.
- **country_code** - Country code for your visitor.
- **city** - Name of the city of your visitor.
- **ip_address** - IP address of your visitor.
- **debug** - Output debug info into the console (default: false).
- **interval** - Set an interval how often to check if there is any data to report and report it (default: 500 ms).
- **fail_timeout** - Set time in seconds to wait after a failed connection to the server (default: 60 seconds).
- **session_update** - How often in seconds should session be extended (default: 60 seconds).
- **max_events** - Maximum amount of events to send in one batch (default: 10).
- **force_post** - Force using the post method for all requests (default: false)
- **storage_path** - Where SDK would store data, including id, queues, etc. (default: "../data/").
- **storage_type** - Determines which storage type will be applied. Built-in storage type options are:

  - File Storage: `Countly.StorageTypes.FILE`
  - Memory Storage: `Countly.StorageTypes.MEMORY`

  If custom_storage_method will be used, do not use the storage type. If the user didn't set the storage type, SDK applies the default. Default is: `Countly.StorageTypes.FILE`
- **custom_storage_method** - User-given storage methods that can be used instead of the default File Storage or the optional Memory Storage methods.

  - If no storage_path is provided with the custom method, the storage path will be the default path! (default: "../data/")
  - The object must contain storeGet, storeSet, and storeRemove functions!

  > [!NOTE]
  > Before applying this configuration option, read [this section of the document](../nodejs-24-10-x.md#providing-custom-storage-methods) to get more information about providing your storage methods
- **require_consent** - pass true if you are implementing GDPR compatible consent management. It would prevent running any functionality without proper consent (default: false).
- **remote_config** - Enable automatic remote config fetching, provide callback function to be notified when fetching done (default: false).
- **http_options** - Function to get http options by reference and overwrite them, before running each request.
- **max_breadcrumb_count** - Maximum amount of breadcrumbs to store for crash logs (default: 100)
- **metrics** - Provide metrics override or custom metrics for this user. For more information on the specific metric keys used by Countly, check [here](https://support.count.ly/hc/en-us/articles/9290669873305#h_01HABT18WWYQ2QYPZY3GHZBA9B).

Setting up properties in Countly NodeJS SDK is as follows

```javascript
Countly.init({
  debug:false,
  app_key:"YOUR_APP_KEY",
  device_id:"1234-1234-1234-1234",
  url: "https://your.server.ly",
  app_version: "1.2",
  country_code: "LV",
  city: "Riga",
  storage_type: Countly.StorageTypes.MEMORY,
  ip_address: "83.140.15.1",
  http_options: function(options){
    options.headers["user-agent"] = "Test";
  },
  metrics:{
    _os: "Ubuntu",
    _os_version: "16.04",
    _device: "aws-server"
  }
});
```

### Example Integrations

[apm_example](https://github.com/Countly/countly-sdk-nodejs/blob/master/examples/apm_example.js) is a simple APM integration.
[bulk_import_example](https://github.com/Countly/countly-sdk-nodejs/blob/master/examples/bulk_import_example.js) is a simple bulk import example.
[example](https://github.com/Countly/countly-sdk-nodejs/blob/master/examples/example.js) covers most of the functionalities.
[multi-process](https://github.com/Countly/countly-sdk-nodejs/blob/master/examples/multi-process.js) is a simple demonstration for multi-instancing the Countly SDK.

### SDK Internal Limits

If values or keys provided by the user exceeds certain internal limits, they will be truncated. Please have a look [here](https://support.countly.com/hc/en-us/articles/9290669873305#sdk_internal_limits) for the list of properties effected by these limits.

You can override these internal limits during initialization.

#### Key Length

`max_key_length` - 128 chars by default. Keys that exceed this limit will be truncated.

```javascript
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "YOUR_SERVER_URL",
  max_key_length: 50
});
```

#### Value Size

`max_value_size` - 256 chars by default. Values that exceed this limit will be truncated.

```javascript
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "YOUR_SERVER_URL",
  max_value_size: 12
});
```

#### Segmentation Values

`max_segmentation_values` - 100 dev entries by default. Key/value pairs that exceed this limit in a single event will be removed.

```javascript
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "YOUR_SERVER_URL",
  max_segmentation_values: 67
});
```

#### Breadcrumb Count

`max_breadcrumb_count` - 100 entries by default. If the limit is exceeded, the oldest entry will be removed from stored breadcrumbs.

```javascript
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "YOUR_SERVER_URL",
  max_breadcrumb_count: 45
});
```

#### Stack Trace Lines Per Thread

`max_stack_trace_lines_per_thread` - 30 lines by default. Crash stack trace lines that exceed this limit (per thread) will be removed.

```javascript
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "YOUR_SERVER_URL",
  max_stack_trace_lines_per_thread: 23
});
```

#### Stack Trace Line Length

`max_stack_trace_line_length` - 200 chars by default. Crash stack trace lines that exceed this limit will be truncated.

```javascript
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "YOUR_SERVER_URL",
  max_stack_trace_line_length: 10
});
```

### Setting Maximum Request Queue Size

When you initialize Countly, you can specify a value for the queueSize flag. This flag limits the number of requests that can be stored in the request queue when the Countly server is unavailable or experiencing connection problems.

If the server is down, requests sent to it will be queued on the device. If the number of queued requests becomes excessive, it can cause problems with delivering the requests to the server, and can also take up valuable storage space on the device. To prevent this from happening, the queueSize flag limits the number of requests that can be stored in the queue.

If the number of requests in the queue reaches the queueSize limit, the oldest requests in the queue will be dropped, and the newest requests will take their place. This ensures that the queue doesn't become too large, and that the most recent requests are prioritized for delivery.

If you do not specify a value for the queueSize flag, the default setting of 1,000 will be used.

```javascript
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "https://try.count.ly",
  queueSize: 5000
});
```

### Attribution

When using Countly attribution analytics, you can also report conversion to Countly server, for e.g., when visitor purchased something or registered.

Note: that conversion for each user may be reported only once, all other conversions will be ignored for this same user

```javascript
//or provide campaign id yourself
Countly.report_conversion("MyCampaignID");
```

### Make Direct Request

If you are switching between users a lot, or changing some other data, which is hard to handle over multiple processes, etc. You can simply make a raw request with all possible SDK parameters described in [API reference](https://api.count.ly/api/core/bulk/ingestion)

```javascript
Countly.request({
  app_key:"somekey", 
  devide_id:"someid", 
  events:"[{'key':'val','count':1}]", 
  metrics:"{'_os':'Linux'}",
  begin_session:1
});
```

### Providing Custom Storage Methods

Countly NodeJS SDK permits the user to use their storage methods. To replace the SDK's built-in storage options (File and Memory) during configuration, you can provide preferred storage methods within an object to the `custom_storage_method` parameter.

The custom object must contain the storeSet, storeGet, and storeRemove functions for the SDK to accept the user-given methods and function correctly!

Objects containing the methods with correct naming will be evaluated as valid objects, and the SDK will use the provided custom methods as internal storage methods.

While evaluating objects, SDK checks for, if:

- an object is provided
- that object has the valid keys (storeSet, storeGet, storeRemove)
- the values are functions

In cases where an invalid object is provided as the custom method, SDK will ignore the provided object and switch back to the default storage type, File storage.

Keep in mind that passing the internal validity check for the methods does not guarantee that the custom logic applied is correct. You must ensure that your custom implementation functions properly and that the SDK runs without issues when integrated with the custom methods.

If custom storage methods are provided, do not fill `storage_type` parameters during configuration.

If, during configuration, `storage_path` parameter is not provided, SDK will use the default storage path. The default storage path is ("../data/"). This parameter must be provided to use custom methods with other desired paths!

Custom Storage Object must contain the 3 main methods SDK uses internally;

- **storeSet(key, value, callback)** - must save the provided key/value pair into the storage. Callback is a function that is invoked to indicate the result of the operation after the operation is complete or failed. Parameters:

  - **key(string)** - the key to associate with the value.
  - **value(null | boolean | number | string | object)** - the value to store (can be null, primitive, or an object).
  - **callback(function)** - after the value is stored under the given key, you should call the callback if given, with the error object of the failed operation or with null if the operation succeeds.
- **storeGet(key, def)** - must return the value for the provided key. If the value for the key does not exist, it should return the def value. Parameters:

  - **key(string)** - the key that's associated with the value.
  - **def(null | boolean | number | string | object)** - default value to use if it doesn't set (can be null, primitive, or an object).
- **storeRemove(key)** - must remove the key and value from the storage for the provided key. Parameters:

  - **key(string)** - the key that's associated with the value to remove.

Custom Storage Method object should be like this:

```javascript
const customStorageMethods = {
    /**
     * @example
     * customStorageMethods.storeSet('myKey', 'myValue', function(error) {
     *   if (error) {
     *     console.error('Failed to store value:', error);
     *   } else {
     *     console.log('Value stored successfully.');
     *   }
     * });
     */
    storeSet: function(key, value, callback) {
        // your storeSet method
    },
    /**
     * @example
     * let value = customStorageMethods.storeGet('myKey', 'defaultValue');
     * console.log('Retrieved value:', value);
     */
    storeGet: function(key, def) {
        // your storeGet method
    },
    /**
     * @example
     * customStorageMethods.storeRemove('myKey');
     */
    storeRemove: function(key) {
        // your storeRemove method
    },
};
```

### Extended Device ID Management

In some cases you may want to change the ID of the user/device that you provided or Countly generated automatically, for example, when user was changed.

```javascript
Countly.change_id("myNewId");
```

> [!WARNING]
> If device ID is changed without merging and consent was enabled, all previously given consent will be removed. This means that all features will cease to function until new consent has been given again for that new device ID.

In some cases, you may also need to change user's device ID in a way, that server will merge data of both user IDs (existing and new ID you provided) on the server, for e.g., when user used website without authenticating and have recorded some data, and then authenticated and you want to change ID to your internal id of this user, to keep tracking it across multiple devices.

This call will merge any data recorded for current ID and save it as user with new provided ID.

```javascript
Countly.change_id("myNewId", true);
```
