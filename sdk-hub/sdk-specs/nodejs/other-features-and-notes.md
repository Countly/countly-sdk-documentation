---
title: "NodeJS > Other Features and Notes"
id: 360037442892
url: https://support.countly.com/hc/en-us/articles/360037442892-NodeJS
section: "SDK Specs"
edited_at: 2026-12-28T10:31:55Z
page: ../nodejs.md
---

## Other Features and Notes

### SDK Config Parameters Explained

Here are the properties you can set up on Countly initialization:

- **app_key**: Mandatory! The App Key for your app which created in Countly.
- **url**: Mandatory! Countly server URL. You must use your server URL here!
- **device_id**: To identify a visitor, SDK will auto-generate if not provided!
- **clear_stored_device_id**: Erases the device ID stored by an earlier run, so that the `device_id` you provide is used (default: false).
- **app_version**: Version of your app or website.
- **country_code**: Country code for your visitor.
- **city**: Name of the city of your visitor.
- **ip_address**: IP address of your visitor.
- **debug**: Output debug info into the console (default: false).
- **interval**: Set an interval how often to check if there is any data to report and report it (default: 500 ms).
- **fail_timeout**: Set time in seconds to wait after a failed connection to the server (default: 60 seconds).
- **request_timeout**: Time in seconds to wait for the server's answer. After that, the request counts as failed and is sent again later (default: 30 seconds, minimum: 1 second).
- **session_update**: How often in seconds should session be extended (default: 60 seconds).
- **max_events**: Maximum amount of events to send in one batch (default: 100).
- **queue_size**: Maximum amount of requests to store while they cannot be sent (default: 1000).
- **force_post**: Force using the post method for all requests (default: false)
- **salt**: Secret used to add a checksum to every request. See the Parameter Tamper Protection section above.
- **storage_path**: Where SDK would store data, including id, queues, etc. A relative path is resolved against the app's working directory (default: ".countly-storage").
- **storage_type**: Determines which storage type will be applied. Built-in storage type options are:

  - File Storage: `Countly.StorageTypes.FILE`
  - Memory Storage: `Countly.StorageTypes.MEMORY`

  If custom_storage_method will be used, do not use the storage type. If the user did not set the storage type, SDK applies the default. Default is: `Countly.StorageTypes.FILE`
- **custom_storage_method**: User-given storage methods that can be used instead of the default File Storage or the optional Memory Storage methods.

  - If no storage_path is provided with the custom method, the storage path will be the default path! (default: ".countly-storage")
  - The object must contain storeGet, storeSet, and storeRemove functions!

  > [!NOTE]
  > Before applying this configuration option, read [this section of the document](../nodejs.md#providing-custom-storage-methods) to get more information about providing your storage methods
- **require_consent**: pass true if you are implementing GDPR compatible consent management. It would prevent running any functionality without proper consent (default: false).
- **remote_config**: Enable automatic remote config fetching, provide callback function to be notified when fetching done (default: false).
- **http_options**: Function to get http options by reference and overwrite them, before running each request.
- **max_breadcrumb_count**: Maximum amount of breadcrumbs to store for crash logs (default: 100)
- **metrics**: Provide metrics override or custom metrics for this user. For more information on the specific metric keys used by Countly, check [here](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HABT18WWYQ2QYPZY3GHZBA9B).
- **standalone_worker**: In a cluster worker, send the worker's data directly instead of handing it to the main process. Needed when the main process does not run the SDK, for example in PM2 cluster mode (default: false). See the Clusters and PM2 section below.
- **behavior_settings**: SDK behavior settings to use until the settings have been fetched from the server once, in the format SDK Manager exports. See the SDK Behavior Settings section below.
- **disable_sdk_behavior_settings_updates**: Do not fetch the SDK behavior settings from the server (default: false).
- **disable_health_check**: Do not send the health check at start (default: false).
- **disable_backoff_mechanism**: Never pause sending when the server answers slowly (default: false).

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

These limits apply to the data you record. Countly's own events, such as views, star ratings, and feedback, keep their keys and segmentation, so that the server recognizes them. The segmentation you give to `track_view` is still limited.

You can override these internal limits during initialization. SDK Manager can change them as well, as described in the SDK Behavior Settings section below.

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

When you initialize Countly, you can specify a value for the `queue_size` flag. This flag limits the number of requests that can be stored in the request queue when the Countly server is unavailable or experiencing connection problems.

If the server is down, requests sent to it will be queued on the device. If the number of queued requests becomes excessive, it can cause problems with delivering the requests to the server, and can also take up valuable storage space on the device. To prevent this from happening, the `queue_size` flag limits the number of requests that can be stored in the queue.

If the number of requests in the queue reaches the `queue_size` limit, the oldest requests in the queue will be dropped, and the newest requests will take their place. This ensures that the queue does not become too large, and that the most recent requests are prioritized for delivery. Raw requests made with `request` count towards this limit as well.

If you do not specify a value for the `queue_size` flag, the default setting of 1,000 will be used. SDK Manager can change it with **Request Queue Size**.

```javascript
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "https://try.count.ly",
  queue_size: 5000
});
```

### Request Timeout Duration

A request fails when the server sends nothing for 30 seconds, or when the connection closes before the whole answer arrives. The SDK then sends the request again later. To change the time, set `request_timeout` in seconds. The minimum is one second. The option works the same way in CountlyBulk.

```javascript
Countly.init({
  app_key: "YOUR-APP-KEY",
  url: "https://your_server_url/",
  request_timeout: 60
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
  device_id:"someid", 
  events:"[{'key':'val','count':1}]", 
  metrics:"{'_os':'Linux'}",
  begin_session:1
});
```

The SDK sends these values as they are, without applying the internal limits, and the request counts towards the request queue size.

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

If, during configuration, `storage_path` parameter is not provided, SDK will use the default storage path, a `.countly-storage` folder in the app's working directory. This parameter must be provided to use custom methods with other desired paths!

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

When you change the device ID without merging, the SDK first sends the previous user's open view duration and unsaved custom property changes under the previous device ID. It also clears the stored remote config values, the crash breadcrumbs, and the calls waiting for consent, so that nothing of the previous user carries over to the new one. Remote config values that were still downloading for the previous user are ignored, and the `fetch_remote_config` callback receives an error. An empty device ID is ignored with a warning.

In some cases, you may also need to change user's device ID in a way, that server will merge data of both user IDs (existing and new ID you provided) on the server, for e.g., when user used website without authenticating and have recorded some data, and then authenticated and you want to change ID to your internal id of this user, to keep tracking it across multiple devices.

This call will merge any data recorded for current ID and save it as user with new provided ID.

```javascript
Countly.change_id("myNewId", true);
```

### Clusters and PM2

In a Node.js cluster, the workers hand their data to the main process, which sends it, so the main process must run the SDK too. When it does not, for example in PM2 cluster mode, a worker prints a warning, also when logging is off, and nothing it records is sent. In that case, set `standalone_worker` so that each worker sends its own data:

```javascript
Countly.init({
  app_key: "YOUR-APP-KEY",
  url: "https://your_server_url/",
  standalone_worker: true,
  device_id: "my-service"
});
```

Each worker then keeps its data in its own `worker-<number>` folder inside the storage folder. The folder is numbered by PM2's instance number, or else by the cluster worker ID. The cluster worker ID changes when a worker restarts, so pass a `device_id` to keep one device ID.

The workers and the main process exchange messages that have a `cly` property. Your own `message` handlers in the main process and in workers receive these messages as well, so ignore messages with a `cly` property. In a worker that hands its data to the main process, `flush` resolves `false`, because the main process sends the data.

### SDK Behavior Settings

The SDK follows the SDK behavior settings set for your app. In Countly, go to **Utilities > SDK Manager > SDK Behavior SettingsManage > General > SDKs > Behavior settings**. The SDK fetches the settings at start, every four hours by default, and after a device ID change. It stores them, so they also apply from the next start on, before the server answers.

A setting set in SDK Manager takes precedence over the matching init option. When the setting is removed from SDK Manager, the init option or the default applies again. For more information on how the settings work, see [How SDKs Work](https://support.countly.com/hc/en-us/articles/21551709869980#h_01K01WEVMX2JA8N8SW0QKE7X8C).

> [!NOTE]
> **Availability**
>
> All of the settings below need Countly 26.01 or later. Countly 25.03 offers Allow Tracking and Allow Networking. On older servers, the SDK keeps its init options and defaults.

The Node.js SDK follows these settings:

- **Allow Tracking**: when it is turned off, the SDK records nothing new, including consent changes and `request` calls. Data recorded before is still sent.
- **Allow Networking**: when it is turned off, the SDK keeps new data stored and sends it once networking is turned on again. Meanwhile, `flush` resolves `false` right away, and `fetch_remote_config` calls its callback with an error.
- **Allow Session Tracking**, **Allow View Tracking**, **Allow Custom Event Tracking**, **Allow Crash Tracking**, and **Allow Location Tracking**, each on its own.
- **Require Consent**: SDK Manager can make consent required, or lift a requirement set with `require_consent`. When SDK Manager does not set it, `require_consent` applies.
- **Request Queue Size**, **Event Queue Size**, and **Session Update Interval**.
- The SDK limits: **Max Key Length**, **Max Value Size**, **Max Number of Segments**, **Max Breadcrumb Count**, **Max Trace Line Per Thread**, and **Max Trace Length Per Line**.
- **Request Drop Age**: queued requests older than this number of hours are dropped instead of sent, and a `flush` call waiting for them resolves `false`. It is off by default.
- The backoff settings described in the Backoff Mechanism section below, and **SDK Behavior Update Interval**.

The settings request is sent also when consent is required and not given, and while networking is turned off, so that a change in SDK Manager always reaches the SDK.

#### Providing Settings

Until the SDK has fetched the settings once, it uses its init options. To apply settings from the very first start, for example for a process that must not send anything until SDK Manager allows it, download them with the **Download Config** button in SDK Manager, which saves an `sdk-config.json` file. Then pass its content with `behavior_settings`. Settings fetched and stored from the server take precedence over them.

```javascript
Countly.init({
  app_key: "YOUR-APP-KEY",
  url: "https://your_server_url/",
  // the file saved with Download Config
  behavior_settings: require("./sdk-config.json")
});
```

You can also write the settings yourself, in the same format, for example `{ c: { tracking: false } }`.

#### Disabling Updates

To keep the SDK from fetching the settings, set `disable_sdk_behavior_settings_updates`. Settings stored earlier and settings passed with `behavior_settings` still apply.

```javascript
Countly.init({
  app_key: "YOUR-APP-KEY",
  url: "https://your_server_url/",
  disable_sdk_behavior_settings_updates: true
});
```

### SDK Health Check

Once per start, after fetching the SDK behavior settings, the SDK sends a health check. It reports the number of errors and warnings the SDK logged, also when logging is off, and the status code and answer of the last request the server refused. It also reports how often sending paused because the server answered slowly, and the app version.

You can see the results in the Health Check tab of SDK Manager, which helps you find out why data is missing. The SDK keeps the numbers until the server confirms them. The health check is sent also when consent is required and not given, and not while networking is turned off. For more information, see [How SDKs Work](https://support.countly.com/hc/en-us/articles/21551709869980#h_01K01WF6DNARCG2YS6FQ56MK72).

To turn the health check off, set `disable_health_check`:

```javascript
Countly.init({
  app_key: "YOUR-APP-KEY",
  url: "https://your_server_url/",
  disable_health_check: true
});
```

### Backoff Mechanism

When the server needs 10 seconds or more to answer a request, the SDK pauses sending for 60 seconds, so that a busy server can recover. It pauses only when its request queue is at most half full and the request was recorded within the last 24 hours, so a large backlog is still sent without pauses. `flush` does not wait for a pause.

SDK Manager can change these values with **Backoff Timeout Limit**, **Backoff Requests Queue Percentage**, **Backoff Requests Age**, and **Backoff Delay**, or turn the mechanism off with **Enable Backoff Mechanism**. For a detailed explanation, see [A Deeper Look at SDK Concepts](https://support.countly.com/hc/en-us/articles/9290669873305#h_05JJ9EJ330VBFVZRZEWZYSZT30).

To never pause, whatever the SDK Manager settings are, set `disable_backoff_mechanism`:

```javascript
Countly.init({
  app_key: "YOUR-APP-KEY",
  url: "https://your_server_url/",
  disable_backoff_mechanism: true
});
```
