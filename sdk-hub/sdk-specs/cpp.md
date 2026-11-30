---
title: "C++"
id: 4416163384857
url: https://support.countly.com/hc/en-us/articles/4416163384857-C
section: "SDK Specs"
edited_at: 2026-10-30T20:43:26Z
---

# C++

This documentation is for the Countly CPP SDK version 26.8.X. The SDK source code repository can be found [here](https://github.com/Countly/countly-sdk-cpp).

Supported Platforms are Windows, GNU/Linux, and Mac OS X.

To examine the example integrations please have a look [here](#example-integrations).

## Adding the SDK to the Project

Countly C++ SDK has been designed to work with very few dependencies in order to run on most platforms. To build this SDK, you need:

- C++ compiler with C++14 support
- CMake 3.13 or newer
- OpenSSL and its headers (not needed when building with `COUNTLY_USE_CUSTOM_SHA256`)
- libcurl and its headers on Linux and macOS (not needed when building with `COUNTLY_USE_CUSTOM_HTTP`). On Windows, the SDK uses the system's WinHTTP.

First, clone the repository with its submodules:

```bash
git clone --recursive https://github.com/Countly/countly-sdk-cpp
```

If submodules in your project are empty you can run this command at root of your project:

```bash
git submodule update --init --recursive
```

If you want to use SQLite to store session data persistently, no separate build step is needed anymore: the SDK bundles the official SQLite amalgamation (currently 3.53.4) and compiles it into the library automatically when the `COUNTLY_USE_SQLITE` option is enabled. This also works on Windows.

> [!NOTE]
> Upgrading from an SDK version before 26.8.0? The old `vendor/sqlite` submodule was removed. After pulling, run `git submodule deinit -f vendor/sqlite` once in existing clones. Existing database files remain fully compatible.

The cmake build flow is pretty straightforward:

```bash
# assuming we are on project root again
ccmake -B build . # this will launch a TUI, configure the build as you see fit
cd build
make
```

In case you would also need to install the built library, check for more information [here](#installing-the-sdk-on-the-system).

Build with the options `COUNTLY_BUILD_TESTS` and `COUNTLY_BUILD_SAMPLE` **ON** to build executables to run the tests and the sample app. Also set `COUNTLY_USE_SQLITE` **ON** to use SQLite in your project.

When `COUNTLY_USE_SQLITE` is **ON**, the bundled SQLite amalgamation is compiled into the library by default. If you prefer linking the platform's SQLite instead (for example, to keep binaries smaller when a system SQLite is already present), additionally set `COUNTLY_USE_SYSTEM_SQLITE` **ON**. This requires the SQLite development files (e.g. `libsqlite3-dev`) and CMake 3.14 or newer.

```bash
cmake -DCOUNTLY_BUILD_SAMPLE=ON -DCOUNTLY_BUILD_TESTS=ON -DCOUNTLY_USE_SQLITE=ON -B build . # or do it interactively with ccmake
cd build
make
./countly-tests   # run unit tests
./countly-sample  # run sample app
```

The SDK also bundles nlohmann/json, which is part of its public API. If your application already uses nlohmann/json, set `COUNTLY_USE_SYSTEM_JSON` **ON** so that the SDK is built against your copy (version 3.11 or newer, found with CMake's `find_package`) and both use the same version. If the SDK headers find a nlohmann/json older than 3.11 first on the include path, the build stops with an error that explains this.

To use the SDK from your own CMake project, add the SDK folder as a subdirectory and link the `countly::countly` target:

```text
add_subdirectory(countly-sdk-cpp)
target_link_libraries(your_app PRIVATE countly::countly)
```

The SDK can be built as a shared library (the default) or as a static library, by setting `BUILD_SHARED_LIBS` **OFF**.

## SDK Integration

### Minimal Setup

Before you can use any functionality, you have to initiate the SDK.

The shortest way to initiate the SDK is with this code snippet:

```cpp
cly::Countly& countly = cly::Countly::getInstance();
countly.setDeviceID("test-device-id");
countly.start("YOUR_APP_KEY", "https://try.count.ly", 443, true);
```

Here, you have to provide your appKey, and your Countly server URL. Please check [here](https://support.countly.com/hc/en-us/articles/900000908046-Getting-started-with-SDKs#h_01HABSX9KX44C9SF48WRPQNCP3) for more information on how to acquire your application key (APP_KEY) and server URL. The server URL may end with a slash; the SDK removes it.

The third parameter with type`int` is a virtual port number and it is an optional parameter with a default value of **0** (expected range is 0 to 65535).
The last `bool` parameter is also optional with the default value of `false`. When you set this value to `true` SDK automatically extends the session every 60 seconds.

> [!NOTE]
> If you are in doubt about the correctness of your Countly SDK integration, you can learn more about methods to verify it from [here](https://support.countly.com/hc/en-us/articles/21273428876700).

### SDK Data Storage

In its unconfigured state, the SDK stores everything in memory.

There is an alternative SDK configuration option where the SDK saves data persistently with SQLite. In that case you would provide a path and filename where the database would be located. If no path is set, or the database cannot be opened, the SDK logs this and keeps the data in memory. More information on that can be found [here](#setting-up-sqlite-storage).

### SDK Notes

To access the Countly Global Instance use the following code snippet:

```cpp
cly::Countly::getInstance()
```

## Multiple SDK Instances

Several `Countly` instances can run in the same process, each with its own app key, server URL, queues, storage, and update thread. `getInstance()` without a name returns the default instance, and `getInstance("")` is the same as `getInstance()`.

```cpp
cly::Countly& main = cly::Countly::getInstance();
cly::Countly& second = cly::Countly::createInstance("second");
second.setDeviceID("device-id-2");
second.setDatabasePath("second_instance.db"); // each instance that stores data in SQLite needs its own path
second.start("SECOND_APP_KEY", "https://try.count.ly", 443, true);
```

The following static methods manage named instances:

- **getInstance(name)** - returns the instance with the given name, creating it if it does not exist.
- **createInstance(name)** - creates a named instance and returns it.
- **findInstance(name)** - returns a pointer to the named instance or `nullptr`; never creates one.
- **hasInstance(name)** - returns whether an instance with that name exists.
- **destroyInstance(name)** / **destroyAllInstances()** - destroy instances and release their resources.
- **shutdownNetworking()** - for hosts that load and unload the SDK without exiting the process: shuts down process-wide networking after all instances have been destroyed.

> [!WARNING]
> When the SDK is built with SQLite, every instance that stores its data in SQLite must use its own database path. A second instance claiming a path that is already in use logs an error and does not initialize. An instance without a path keeps its data in memory.

## SDK Logging

The first thing you should do while integrating our SDK is to enable logging. If logging is enabled, then our SDK will print out debug messages about its internal state and about encountered problems.

Set `setLogger(logger_function)` on the `Countly` object to enable logging:

```cpp
void printLog(cly::LogLevel level, const string& msg) {...}
...

void (*logger_function)(cly::LogLevel level, const std::string& message);
logger_function = printLog;
cly::Countly::getInstance().setLogger(logger_function);
```

The `LogLevel` enum has the following values:

- `cly::LogLevel::DEBUG` - Detailed information for debugging.
- `cly::LogLevel::INFO` - General information about SDK operations.
- `cly::LogLevel::WARNING` - Warnings about potential issues.
- `cly::LogLevel::ERROR` - Error conditions.
- `cly::LogLevel::FATAL` - Critical errors that prevent SDK operation.

## Crash Reporting

The Countly SDK for C++ can collect [Crash Reports](http://resources.count.ly/docs/introduction-to-crash-reporting-and-analytics), which you may examine and resolve later on the server.

In the SDK all crash-related functionalities can be browsed from the returned interface on:

```cpp
countly.crash()
```

### Handled Exceptions

You might catch an exception or similar error during your app’s runtime. You may also log these handled exceptions to monitor how and when they are happening. To log handled exceptions use the following code snippet:

```cpp
/*any additional info can be provided as a segmentation*/
std::map<std::string, std::string> segmentation = {
  {"platform", "ubuntu"},
  {"time", "60"},
};

/*should create the crashMetrics map*/
std::map<std::string, std::string> crashMetrics;

/*mandatory values*/
crashMetrics["_os"] = "Android"; /*your OS info*/
crashMetrics["_app_version"] = "1.22";

/*any optional info*/
crashMetrics["_cpu"] = "armv7"; 

countly.crash().recordException("title", "stackTrace", true, crashMetrics, segmentation);
```

`recordException` expects the parameters below:

- `title` - a string that describes the exception.
- `stackTrace` - a string that describes the contents of the call stack.
- `fatal` - set true if the error is fatal.
- `crashMetrics` - key/values contain device information e.g., app version, OS.
- `segments` - custom key/values to be reported.

`crashMetrics` is a map that contains the core information about the crash you want to capture and report. If it is not properly formed, your Countly server would not be able to recognize and interpret your crash report and you would not be able to observe the error from your server. There are two mandatory key-value pairs that you need to fill when forming the `crashMetrics` object. These are _os and_app_version keys. Any other keys are optional, so you can add more key-value pairs to form a detailed crash report from the available options shown below:

```cpp
std::map<std::string, std::string> crashMetrics;

/*mandatory values*/
crashMetrics["_os"] = "Android"; /*your OS info*/
crashMetrics["_app_version"] = "22.06.1"; /*your app version*/

/*optional values*/
crashMetrics["_os_version"] = "4.1";
crashMetrics["_manufacture"] = "Samsung"; /*may not be provided for ios or be constant, like Apple*/
crashMetrics["_device"] = "Galaxy S4"; /*model for Android, iPhone1,1 etc for iOS*/
crashMetrics["_resolution"] = "1900x1080"; /*screen resolution*/
crashMetrics["_cpu"] = "armv7"; /*type of cpu used on device (for ios will be based on device)*/
crashMetrics["_opengl"] = "2.1"; /*version of open gl supported*/
crashMetrics["_ram_current"] = "1024"; /*in megabytes*/
crashMetrics["_ram_total"] = "4096"; /*in megabytes*/
crashMetrics["_disk_current"] = "3000"; /*in megabytes*/
crashMetrics["_disk_total"] = "10240"; /*in megabytes*/
crashMetrics["_bat"] = "99"; /*battery level from 0 to 100*/
crashMetrics["_orientation"] = "portrait"; /*in which device was held, landscape, portrait, etc*/
crashMetrics["_root"] = "false"; /*true if device is rooted/jailbroken, false or not provided if not*/
crashMetrics["_online"] = "false"; /*true if device is connected to the internet (WiFi or 3G), false or not provided if not connected*/
crashMetrics["_muted"] = "false"; /*true if volume is off, device is in muted state*/
crashMetrics["_background"] = "false"; /*true if app was in background when it crashed*/
crashMetrics["_run"] = "2000"; /*running time since app start in seconds*/
```

### Crash Breadcrumbs

Throughout your app, you can leave crash breadcrumbs. They are short string logs that would ideally describe the previous steps that were taken in your app before the crash. After a crash happens, they will be sent together with the crash report.

The following command adds a crash breadcrumb:

```cpp
countly.crash().addBreadcrumb("breadcrumb");
```

The SDK stores a maximum of **100** breadcrumbs by default. When this limit is reached, the oldest breadcrumb is removed before adding a new one.

## Events

An [event](http://resources.count.ly/docs/custom-events) is any type of action that you can send to a Countly instance, e.g. purchases, changed settings, view enabled, and so on, letting you get valuable information about your application.

There are a couple of values that can be set when recording an event. The main one is the **key** property which would be the identifier/name for that event. For example, in case a user buys an item in your game, you can create an event with the key 'purchase' to inform this action on your Countly server.

Optionally there are also other properties that you might want to set:

- **count -** a whole numerical value that marks how many times this event has happened. The default value for this is **1**.
- **sum -** This value would be summed across all events in the dashboard. For example, for in-app purchase events, it can be the sum of purchased items. Its default value is **0**.
- **duration -** For recording and tracking the duration of events. The default value is **0**.
- **segments -** A value where you can provide custom segmentation for your events to track additional information. It is a key and value map. The accepted data type for the value is `std::string`.

### Recording Events

Here are some examples below, showing how to record an event for a **purchase** with varying levels of complexity:

- Usage 1: Times the **purchase** event occurred.
- Usage 2: Times the **purchase** event occurred + the total amount of those purchases.
- Usage 3: Times the **purchase** event occurred + origin of the purchase.
- Usage 4: Times the **purchase** event occurred + the total amount + origin of the purchase.
- Usage 5: Times the **purchase** event occurred + the total amount + origin of the purchase + the total duration of those events.

**1. Event key and count**

```cpp
cly::Countly::getInstance().RecordEvent("purchase", 1);
```

**2. Event key, count, and sum**

```cpp
cly::Countly::getInstance().RecordEvent("purchase", 1, 0.99);
```

**3. Event key and count with segmentation(s)**

```cpp
std::map<std::string, std::string> segmentation;
segmentation["country"] = "Germany";

cly::Countly::getInstance().RecordEvent("purchase", segmentation, 1);
```

**4. Event key, count, and sum with segmentation(s)**

```cpp
std::map<std::string, std::string> segmentation;
segmentation["country"] = "Germany";

cly::Countly::getInstance().RecordEvent("purchase", segmentation, 1, 0.99);
```

**5. Event key, count, sum, and duration with segmentation(s)**

```cpp
std::map<std::string, std::string> segmentation;
segmentation["country"] = "Germany";

cly::Countly::getInstance().RecordEvent("purchase", segmentation, 1, 0.99, 60.0);
```

These are only a few examples of what you can do with Events. You may go beyond those examples and use country, app_version, game_level, time_of_day, or any other segmentation of your choice that will provide you with valuable insights.

### Timed Events

It's possible to create timed events by defining a start and a stop moment.

```cpp
cly::Event event("Some event", 1);

//start some event
event.startTimer();
//wait some time

//end the timer and record event
event.stopTimer();

cly::Countly::getInstance().addEvent(event);
```

You may also provide additional information e.g segmentation, count, and sum.

```cpp
//event with count and sum
cly::Event event("Some event", 1, 0.99);

//add segmentation to event
event.addSegmentation("country", "Germany");

...

cly::Countly::getInstance().addEvent(event);
```

### Flushing Events

If you would like to force send all queued events to the server immediately, you can use the `flushEvents` method. This will block until all events are sent or the timeout is reached.

```cpp
// Flush with default 30 second timeout
cly::Countly::getInstance().flushEvents();

// Flush with custom timeout
cly::Countly::getInstance().flushEvents(std::chrono::seconds(10));
```

## Sessions

### Automatic Sessions

By default, the SDK handles the sessions automatically. After calling the `start(...)` method, the SDK starts the session tracking automatically and extends sessions after every 60 seconds. This value is configurable during and after initialization.
Example:

```cpp
cly::Countly::getInstance().setAutomaticSessionUpdateInterval(10);
```

The SDK ends the current session whenever the user exits from the app.

### Manual Sessions

If you need a custom session logic then you can use manual session methods. First you need to enable manual session control:

```cpp
cly::Countly::getInstance().enableManualSessionControl();
```

It needs to be called before SDK is initialized.

Afterwards it is up to implementer to set up session logic:

- Begin session (Starts a session)
- Update session duration (By default, you would call this every 60 seconds after beginning a session so that it is not closed server side. If you would want to increase that duration, you would have to increase the "Maximal Session Duration" in your server API configuration)
- End session (Ends and updates duration)

You can use below functions to set up your session logic

```cpp
cly::Countly::getInstance().beginSession();
cly::Countly::getInstance().updateSession();
cly::Countly::getInstance().endSession();
```

## View Tracking

### Manual View Recording

The Countly C++ SDK supports manual view (screen) tracking, with which, you can report which views a user has visited with the duration of that visit. To report a screen from your app to the Countly server, you can use the following method:

```cpp
std::string viewID = cly::Countly::getInstance().views().openView("Home Scene");
```

While tracking views manually, you may add your custom segmentation to those views like this:

```cpp
std::map<std::string, std::string> segmentation = {
  {"cats", "123"},
  {"moons", "9.98"},
  {"Moose", "deer"},
};

std::string viewID = cly::Countly::getInstance().views().openView("Home Scene", segmentation);
```

When the screen closes you can report it to the server by using one of the following methods:

**1. Ending a view with a view ID:**

When you start recording a view by calling the `openView` method, it returns a view ID of type `std::string`. You can use this ID to close a view.

For example:

```cpp
std::string viewID = cly::Countly::getInstance().views().openView("Home Scene");
...
cly::Countly::getInstance().views().closeViewWithID(viewID);
```

**2. Ending a view with a view name:**
You may close a view by its name using the following method:

```cpp
cly::Countly::getInstance().views().closeViewWithName("Home Scene");
```

To review the resulting view data, go to the `Analytics > Views` section in your Countly server. For more information on how to utilize view tracking data to its fullest potential, click [here](http://resources.count.ly/docs/view-analytics).

## Device ID management

A device ID is a unique identifier of your users. You have to specify the device ID yourself. When providing one you should keep in mind that it has to be unique for all users. Some potential sources for such an ID may be the user's username, email, or some other internal ID used within your other systems.

In the C++ SDK the device ID is not persistent and has to be provided every time you start the SDK:

```cpp
cly::Countly::getInstance().setDeviceID("UNIQUE_DEVICE_ID");
```

### Changing Device ID

In case your application authenticates users, you might want to change the initial device ID of the user to another one in your backend after the user logs in. This helps you identify a specific user with a specific ID on a device the user logs in, and the same scenario can also be used in cases where same user logs in using a different device (e.g another tablet, another mobile phone, or web). If you employ this logic, any data stored in your Countly server database associated with the current device ID will be transferred (merged) into the user profile with the device ID you specified in the following method call:

```cpp
cly::Countly::getInstance().setDeviceID("new-device-id", true);
```

If you integrate this method, there might be times where you might want to track information about another user that starts using your app from the same device (an account change), or your app enters a state where you no longer can verify the identity of the current user (user logs out). In those cases, you can change the current device ID to a new one without merging their data. You would call:

```cpp
cly::Countly::getInstance().setDeviceID("new-device-id", false);
```

Doing it this , will prevent the previous user's data to merge with the new id.

If the second parameter `same_user` is set to `true`, the old device ID on the server will be replaced with the new one, and data associated with the old device ID will be merged automatically.

Otherwise, if `same_user` is set to `false`, the device will be counted as a new device on the server. Before switching, the SDK sends the events and user details that are still waiting for the previous device ID and, unless you use manual sessions, ends its session, so the previous user's data is not sent with the new user's session.

## User Location

While integrating this SDK into your application, you might want to track your user's location. You could use this information to learn more about your app’s user base. There are 4 fields that can be provided:

- Country code (two-letter ISO standard).
- City name (must be set together with the country code).
- Latitude and longitude values, separated by a comma e.g. "56.42345,123.45325".
- Your user’s IP address.

### Setting Location

During init, you may set location, and after the SDK initialization, this location info will be sent to the server at the start of the user session.

Example:

```cpp
string countryCode = "us";
string city = "Houston";
string latitude = "29.634933"; 
string longitude = "-95.220255"; 
string ipAddress = "192.168.0.1"; 

cly::Countly::getInstance().setLocation(countryCode, city, latitude + "," + longitude, ipAddress);
```

Note that the IP address would only be updated if it's set during the init process.

When these values are set after the SDK initialization, a separate request will be created to send them to the server. Except for the IP address, because Countly server can process an IP address only when starting a new session.

If you don't want to set specific fields, you should set them to empty.

## Remote Config

Available in the Enterprise Edition, Remote Config allows you to modify how your app functions or looks by requesting key-value pairs from your Countly server. The returned values may be modified based on the user profile. For more details, please see the [Remote Config documentation](https://resources.count.ly/docs/remote-config).

### Enabling Remote Config

Before using Remote Config, you need to enable it. Call `enableRemoteConfig()` before starting the SDK:

```cpp
cly::Countly::getInstance().enableRemoteConfig();
cly::Countly::getInstance().start("YOUR_APP_KEY", "https://try.count.ly", 443, true);
```

### Manual Remote Config

To download Remote Config, call `updateRemoteConfig()`.

```cpp
cly::Countly::getInstance().updateRemoteConfig();
```

If you only want to update specific keys, you can use:

```cpp
std::string keys[] = {"key1", "key2"};
cly::Countly::getInstance().updateRemoteConfigFor(keys, 2);
```

Or if you want to update all keys except specific ones:

```cpp
std::string excludeKeys[] = {"key1", "key2"};
cly::Countly::getInstance().updateRemoteConfigExcept(excludeKeys, 2);
```

### Accessing Remote Config Values

To access the stored config, call `cly::Countly::getInstance().getRemoteConfigValue(const std::string& key)`. It will return `null` if there isn't any config stored.

```cpp
cly::Countly::getInstance().getRemoteConfigValue("Key");
```

It returns a value of the type `json`.

## User profiles

For information about User Profiles, review [this documentation](http://resources.count.ly/docs/user-profiles).

If a property is set as an empty string, it will be deleted from the user on the server side.

Call these methods after the SDK has started. Each call sends the given values to the server once.

### Setting Predefined Values

The Countly C++ SDK allows you to upload user specific data to your Countly server. You may set the data against predefined keys for a particular user.

The keys for predefined user data fields are as follows:

| Key | Type | Description |
|---|---|---|
| name | string | User's full name |
| username | string | User's nickname |
| email | string | User's email address |
| organization | string | User's organization name |
| phone | string | User's phone number |
| picture | string | URL to avatar or profile picture of the user |
| gender | string | User's gender as M for male and F for female |
| byear | string | User's year of birth as integer |

The SDK allows you to upload user details using the methods listed below.

Example:

```cpp
std::map<std::string, std::string> userdetail = { 
  {"name", "Full name"}, 
  {"username", "username123"},
  {"email", "useremail@email.com"},
  {"phone", "222-222-222"},
  {"picture", "http://webresizer.com/images2/bird1_after.jpg"},
  {"gender", "M"},
  {"byear", "1991"},
  {"organization", "Organization"},
};
cly::Countly::getInstance().setUserDetails(userdetail);
```

### Setting Custom Values

The SDK gives you the flexibility to send only the custom data to Countly servers, even when you don’t want to send other user-related data.

Example:

```cpp
std::map<std::string, std::string> userdetail = { 
  {"Height", "5.8"}, 
  {"Mole", "Lower Left Cheek"}
};

cly::Countly::getInstance().setCustomUserDetails(userdetail);
```

### Setting User Picture

The SDK allows you to set the user's picture URL along with other details using the methods listed below.

Example:

```cpp
std::map<std::string, std::string> userdetail = { 
  {"name", "Full name"}, 
  {"picture", "http://webresizer.com/images2/bird1_after.jpg"},
};

cly::Countly::getInstance().setUserDetails(userdetail);
```

## Security and Privacy

### Parameter Tamper Protection

You may set an optional `salt` to be used for calculating the checksum of requested data which will be sent with each request, using the `&checksum` field. You will need to set the exact same `salt` on the Countly server. If the `salt` on the Countly server is set, all requests would be checked for the validity of the `&checksum` the field before being processed.

```cpp
cly::Countly::getInstance().setSalt("salt");
```

You can also manually calculate the checksum for request data using:

```cpp
std::string checksum = cly::Countly::getInstance().calculateChecksum("salt", "request_data");
```

### Software Bill of Materials (SBOM)

Starting with version 26.8.0, every SDK release on GitHub includes a CycloneDX SBOM (`countly-sdk-cpp-<version>.cdx.json`) with a signed attestation. Because the SDK is distributed as source and its dependency set varies with CMake options, the SBOM lists every component the SDK can pull in, and each component states which CMake option includes it. See the SECURITY.md file in the repository for details, or generate an SBOM for your own checkout with `python3 scripts/generate_sbom.py`.

## Other Features and Notes

### SDK Config Parameters Explained

These are the methods that lets you configure the Countly SDK. They need to be called before SDK is initialized.

- **disableAutoEventsOnUserProperties()** - Disables sending events on user property calls.
- **setUpdateInterval(size_t milliseconds)** - By default SDK processes request queue and event queue in every 3 seconds. It can be configurable via this method.
- **alwaysUsePost(bool value)** - Set to send all requests made to the Countly server using HTTP POST. By default it is HTTP GET.
- **setMaxRequestQueueSize(unsigned int requestQueueSize)** - Sets the new maximum size for the request queue.
- **setHTTPClient(HTTPClientFunction fun)** - It is possible to provide custom HTTP client for the SDK.
- **enableImmediateRequestOnStop()** - Enables the use of a condition variable in the update loop, allowing `stop()` and `setUpdateInterval()` to take effect immediately instead of waiting for the current sleep interval to expire. Disabled by default.
- **setMaxKeyLength / setMaxValueSize / setMaxSegmentationValues / setMaxBreadcrumbCount / setMaxStackTraceLinesPerThread / setMaxStackTraceLineLength** - configure the SDK internal limits, see [Internal Limits](#internal-limits).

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

In case you need persistent storage, you must build the SDK with the `COUNTLY_USE_SQLITE` option, as explained [here](#adding-the-sdk-to-the-project). The SDK bundles the official SQLite amalgamation (currently 3.53.4) and compiles it in automatically, on all supported platforms including Windows; set `COUNTLY_USE_SYSTEM_SQLITE` **ON** to link the platform's SQLite instead.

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

## FAQ

### What Information is Collected by the SDK

There are some data that is collected by SDK to perform their functions and implement the required features. Before any of it is sent to the server, it is stored locally. [Here](https://support.countly.com/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HJ5MD0WB97PA9Z04NG2G0AKC) is the collected data for the SDK.
