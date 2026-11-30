---
title: "C++ > Other Features and Notes"
id: 4416163384857
url: https://support.countly.com/hc/en-us/articles/4416163384857-C
section: "SDK Specs"
edited_at: 2026-11-30T13:15:46Z
page: ../cpp.md
---

## Other Features and Notes

### SDK Config Parameters Explained

These are the methods that lets you configure the Countly SDK. They need to be called before SDK is initialized.

- **disableAutoEventsOnUserProperties()** - Disables sending events on user property calls.
- **setUpdateInterval(size_t milliseconds)** - By default SDK processes request queue and event queue in every 3 seconds. It can be configurable via this method.
- **alwaysUsePost(bool value)** - Set to send all requests made to the Countly server using HTTP POST. By default it is HTTP GET.
- **setMaxRequestQueueSize(unsigned int requestQueueSize)** - Sets the new maximum size for the request queue.
- **setHTTPClient(HTTPClientFunction fun)** - It is possible to provide custom HTTP client for the SDK.
- **enableImmediateRequestOnStop()** - Enables the use of a condition variable in the update loop, allowing `stop()` and `setUpdateInterval()` to take effect immediately instead of waiting for the current sleep interval to expire. Disabled by default.
- **setMaxKeyLength / setMaxValueSize / setMaxSegmentationValues / setMaxBreadcrumbCount / setMaxStackTraceLinesPerThread / setMaxStackTraceLineLength** - configure the SDK internal limits, see [Internal Limits](../cpp.md#internal-limits).

### Internal Limits

To keep recorded data sane and consistent, the SDK enforces internal limits across events, views, crashes, and user properties. Keys and values longer than their limit are truncated, and segmentation maps larger than the allowed number of entries keep only that many entries. The defaults below can be overridden by server-side SDK Behavior Settings, or set during init with these methods (they need to be called before the SDK is initialized):

- **setMaxKeyLength(unsigned int)** - maximum length of keys and view names. Default: 128.
- **setMaxValueSize(unsigned int)** - maximum size of segmentation and user property values. Default: 256.
- **setMaxSegmentationValues(unsigned int)** - maximum number of segmentation entries per event. Default: 100.
- **setMaxBreadcrumbCount(unsigned int)** - maximum number of stored crash breadcrumbs. Default: 100.
- **setMaxStackTraceLinesPerThread(unsigned int)** - maximum stack trace lines kept per thread. Default: 30.
- **setMaxStackTraceLineLength(unsigned int)** - maximum length of each stack trace line. Default: 200.

### Request Timeouts

The SDK's own HTTP client gives up on a request that the server does not answer in time, and tries it again later, so a server that stops answering does not hold back the requests that follow. On Linux and macOS (libcurl), connecting may take up to 10 seconds and the whole request up to 30 seconds. On Windows (WinHTTP), each step of a request, such as resolving the server name, connecting, sending and receiving, may take up to 10 seconds. A custom HTTP client sets its own timeouts.

### Custom HTTP Client

It is possible to provide a custom HTTP client for the SDK. This is useful when you need to handle networking in a specific way for your platform or when you are using the `COUNTLY_USE_CUSTOM_HTTP` build option.

Your custom HTTP client function must match the `HTTPClientFunction` signature and return an `HTTPResponse` struct:

```cpp
// HTTPResponse structure
struct HTTPResponse {
  bool success;
  nlohmann::json data;
};

// Custom HTTP client function
cly::HTTPResponse myHTTPClient(bool is_post, const std::string& url, const std::string& data) {
  cly::HTTPResponse response;
  response.success = false;

  // Implement your HTTP logic here
  // 'is_post' indicates whether to use POST or GET
  // 'url' is the full URL to send the request to
  // 'data' is the request payload

  // On success, set response.success = true
  // and parse the server response into response.data

  return response;
}

// Set the custom HTTP client before starting the SDK
cly::Countly::getInstance().setHTTPClient(myHTTPClient);
```

The custom HTTP client needs to be set before the SDK is initialized.

### SDK Behavior Settings

The SDK periodically fetches behavior settings from the server to adjust its internal configuration. If you want to disable these periodic updates, you can call the following method before SDK initialization:

```cpp
cly::Countly::getInstance().disableSDKBehaviorSettingsUpdates();
```

Alternatively, you can provide SDK behavior settings manually in JSON format before SDK initialization:

```cpp
std::string settings = "{\"your_settings_json\": \"value\"}";
cly::Countly::getInstance().setSDKBehaviorSettings(settings);
```

Both methods need to be called before the SDK is initialized.

### Immediate Request On Stop

By default, the SDK's internal update loop uses a polling-based sleep mechanism. This means that when you call `stop()` or `setUpdateInterval()`, the change does not take effect until the current sleep interval expires (default is 3 seconds).

If you enable `enableImmediateRequestOnStop()`, the update loop switches to using a condition variable instead of polling. This allows `stop()` and `setUpdateInterval()` to wake the update loop immediately, so changes take effect without waiting for the current interval to finish.

This method must be called before the SDK is initialized:

```cpp
cly::Countly& countly = cly::Countly::getInstance();
countly.enableImmediateRequestOnStop();
countly.start("YOUR_APP_KEY", "https://try.count.ly", 443, true);
```

When this feature is enabled:

- Calling `stop()` will immediately wake the update loop and shut down the SDK without waiting for the remaining sleep duration.
- Calling `setUpdateInterval()` will immediately wake the update loop so the new interval is applied right away.

This feature is disabled by default. When disabled, the SDK uses the standard sleep-based approach where `stop()` and `setUpdateInterval()` wait for the current interval to expire before taking effect.

### Check Queue Sizes

SDK exposes some functions to observe queue sizes:

```cpp
checkEQSize() // returns event queue size
checkRQSize() // returns request queue size
```

### Example Integrations

[example_integration.cpp](https://github.com/Countly/countly-sdk-cpp/blob/master/examples/example_integration.cpp) covers basic functionalities.

[qt_demo](https://github.com/Countly/countly-sdk-cpp/tree/staging/examples/qt_demo) a Qt6 desktop application for manually testing all features of the Countly C++ SDK, including SDK Behavior Settings (SBS) and a standalone Feedback Widgets flow.

### Setting Event Queue Threshold

Before or after SDK starts, you can set a threshold for the number of events that the system can record internally (on memory or persistently) before they are all sent to the request queue.
Example:

```cpp
cly::Countly::getInstance().setEventsToRQThreshold(10);
```

When the threshold is reached, the SDK batches all the events in the event queue and sends them to the request queue to be sent to the server in a single request. The default value is set to 100, but you can change it to any whole number between 1 to 10000.

### Setting Request Queue Processing Batch Size

Before or after SDK starts, you can set a threshold for the number of requests the request queue can try sending to the server in one go. If this threshold is high and there are an increased number of requests in the queue, it can prevent the application from closing until it sends all requests to the server. To prevent this from happening, the SDK stops this process whenever the threshold is reached (100 by default) and starts again at the next iteration of the update loop.
Example:

```cpp
cly::Countly::getInstance().setMaxRQProcessingBatchSize(10);
```

### Setting Up SQLite Storage

In case you need persistent storage, you must build the SDK with the `COUNTLY_USE_SQLITE` option, as explained [here](../cpp.md#adding-the-sdk-to-the-project). The SDK bundles the official SQLite amalgamation (currently 3.53.4) and compiles it in automatically, on all supported platforms including Windows; set `COUNTLY_USE_SYSTEM_SQLITE` **ON** to link the platform's SQLite instead.

You would also need to provide a path before initialization where the database file could be stored.

```cpp
cly::Countly::getInstance().setDatabasePath("databaseFileName.db");
```

`SetPath` does the same and still works.

If no path is set before initialization, the SDK logs a warning and keeps events and requests in memory, where they are lost when the app closes. If the database file cannot be opened, for example because the folder does not exist or is not writable, the SDK logs an error and also keeps the data in memory.

`setDatabasePath` is also available when the SDK is built without SQLite. In that case, it logs a warning and the path is ignored, so the same application code works with both builds. Your application does not need to define `COUNTLY_USE_SQLITE` itself.

Building your SDK with SQLite would enable event and request queues to be stored persistently in your device. SDK would also try to rebuild the database file, repacking it into a minimal amount of disk space (SQLite Vacuum) every initialization.

> [!WARNING]
> When several SDK instances run in one process, each instance that stores data in SQLite must use its own database path.

### Custom Metrics

User metrics information is sent to the server with every 'begin session' request and when requesting remote config. It's possible to override this information and provide custom metrics. For such cases, the SetMetrics() method can be used before starting the SDK. User metrics that are provided by SetMetrics() method are, _os, _os_version, _device, _resolution, _carrier, and _app_version respectively. For further information about these parameters, please refer to [here](https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-concepts#h_01HABT18WWYQ2QYPZY3GHZBA9B).

The example usage of SetMetrics() would be like this:

```cpp
Countly &ct = Countly::getInstance();
// OS, OS version, device, resolution, carrier, app version
ct.SetMetrics("Windows 10", "10.22", "Lenovo", "800x600", "Carrier", "1.0");
ct.start(_appKey, _serverUrl, 443, true);
```

### Setting Custom SHA-256

C++ SDK allows users to set a custom SHA-256 method for calculating the checksum of request data.

To use the custom SHA-256 feature follow the following steps:

1. Build the Countly C++ SDK executable with the `COUNTLY_USE_CUSTOM_SHA256` option.

```bash
cmake -DCOUNTLY_USE_SQLITE=1 -DCOUNTLY_USE_CUSTOM_SHA256=1 -B build
```

2. Set custom SHA-256 method `setSha256`

For example:

```cpp
std::string customChecksumCalculator(const std::string& data) {
  ...
  return result;
} 

cly::Countly& countly = cly::Countly::getInstance();

countly.setSalt("salt");
countly.setSha256(customChecksumCalculator);
```

### Installing the SDK on the System

In some cases your project might need the Countly SDK installed on the system. Build the SDK and run the `install` target, which copies the library, its headers and its CMake package files to the install directory.

For example:

```bash
# configure the SDK build
cmake -DCMAKE_INSTALL_PREFIX:PATH=/usr/local -DBUILD_SHARED_LIBS=OFF -B build .

# build the SDK
cmake --build build

# install the SDK on the system
cmake --build build --target install
```

- `CMAKE_INSTALL_PREFIX`
  The directory the SDK is installed into. It defaults to `/usr/local` on Linux and macOS and `C:/Program Files` on Windows.
- `BUILD_SHARED_LIBS`
  Builds a shared library when **ON** (the default) and a static library when **OFF**.

A CMake project then finds the installed SDK and links it with:

```text
find_package(countly CONFIG REQUIRED)
target_link_libraries(your_app PRIVATE countly::countly)
```

This brings in the SDK's headers and the libraries it depends on. If the SDK is not installed in a standard location, pass the install directory to your project with `-DCMAKE_PREFIX_PATH=<install directory>`.

Projects that do not use CMake and link the static library on Linux or macOS must also link the libraries that the SDK uses:

```bash
-lcountly -lcurl -lssl -lcrypto -lpthread
```

Add `-lsqlite3` when the SDK was built with `COUNTLY_USE_SYSTEM_SQLITE`.
