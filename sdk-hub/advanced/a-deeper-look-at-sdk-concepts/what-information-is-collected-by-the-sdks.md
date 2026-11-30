---
title: "A Deeper Look at SDK Concepts > What Information Is Collected by the SDKs"
id: 9290669873305
url: https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts
section: "Advanced"
edited_at: 2026-11-30T13:15:48Z
page: ../a-deeper-look-at-sdk-concepts.md
---

## What Information Is Collected by the SDKs

The following description mentions data that is collected by SDK's to perform their functions and implement the required features. Before any of it is sent to the server, it is stored locally.

> [!NOTE]
> Where the data is stored depends on the SDK. The Swift SDK, for example, keeps the requests waiting to be sent in an SQLite database, `CountlyRequests.sqlite`, written one transaction at a time, and its other values in `UserDefaults`. See its [SDK Data Storage](https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNDDZ747S7CGT39Z9YGJ) section.

### Parameters Sent With Every Request

When sending any network requests to the server, the following informations are sent in addition of the main data.

| Parameter Name | Description |
|---|---|
| timestamp | timestamp that request is created at |
| hour | hour that request is created at |
| tz | timezone of the request that is created on |
| dow | day of the week that request is created at (For Countly, the week commences on Sunday, designated as index 0) |
| sdk_version | version of the SDK that request is created from |
| sdk_name | name of the SDK that request is created from |
| app_key | key for the app that is sending the request |
| device_id | unique device identifier that request is created for |
| av | application version if it is provided |

Here is an example of a base request. To visualize things better it is URL decoded. When sending, data has to be URL encoded

```text
https://xxx.server.ly/i?timestamp=1703164988058&hour=14&tz=180&dow=4&sdk_version=23.12.0&sdk_name=CountlySDK&app_key=APP_KEY&device_id=DEVICE_ID&av=1.0.0&rr=0
```

### Parameters Specific to Certain Requests

Depending on the request prepared, some additional information might be added to make a deeper analysis. Those additional informations are specific informations related to device/sdk/platform that are reachable.

#### Common Metrics

Those additional informations are needed for Session, Crash Reporting and Remote Config requests. These are the common collected device metrics if they are available for the specific device/sdk/platform.

| Parameter Name | Description |
|---|---|
| _device | name of the device |
| _os | device OS |
| _os_version | device OS version |
| _resolution | resolution of the device/application |
| _app_version | application version |
| _manufacturer | device manufacturer |
| _carrier | device carrier if extractable by the SDK |
| _orientation | device orientation if exists |
| _has_hinge | device has hinge sensor, foldable (Only used by the Android SDK) |

#### Session Specific Metrics

The following metrics are additional to the common metrics that sent with every begin session request. They are collected if they are available for the specific device/sdk/platform.

| Parameter Name | Description |
|---|---|
| _locale | locale of the device |
| _density | density of the screen |
| _device_type | device type |
| _store | package name or store name if collected by the SDK |
| _ua | User agent (Only used by the Web SDK) |
| _browser | Browser name (Only used by the Web SDK) |
| _browser_version | Browser version (Only used by the Web SDK) |

Here is an example of session begin request. This is URL decoded, when sending, data has to be URL encoded

```text
https://xxx.server.ly/i?timestamp=1703164988058&hour=14&tz=180&dow=4&sdk_version=23.12.0&sdk_name=CountlySDK&app_key=APP_KEY&device_id=DEVICE_ID&av=1.0.0&rr=0&end_session=1&session_duration=35&metrics={
"_device": "CountlyDevice",
"_os": "MacOS",
"_os_version": "1.0.0",
"_resolution": "1080x1080",
"_app_version": "1.0.0",
"_manufacturer": "Countly",
"_carrier": "Countly-Mobile",
"_density": "XXHDPI",
"_locale": "en_US",
"_device_type": "web",
"_store": "ly.count.sdk",
"_orientation": "Horizontal",
"_ua": "Mozilla/5.0 (Macintosh; Intel Mac OS X x.y; rv:42.0) Gecko/20100101 Firefox/42.0",
"_browser": "Firefox",
"_browser_version": "42.0",
"_has_hinge": "true"
}
```

#### Crash Specific Metrics

These metrics are automatically collected when a crash is reported manually or automatically if they are available for the specific device/sdk/platform.

| Parameter Name | Description |
|---|---|
| _cpu | CPU information of the device |
| _opengl | OpenGL information if exists |
| _root | Device root information if exists |
| _ram_total | Total RAM of the device |
| _ram_current | Current RAM of the device |
| _disk_current | Current disk of the device |
| _bat | Battery level of the device if exists |
| _run | Running time of the SDK |
| _architecture | CPU architecture if collected by the SDK |
| _online | Device online status if collected by the SDK |
| _muted | Device muted status if collected by the SDK |
| _background | Application in background status if collected by the SDK |
| _executable_name | Executable name (Only used by the iOS SDK) |
| _build_uuid | Build UUID (Only used by the iOS SDK) |
| _app_build | App build version (Only used by the iOS SDK) |

#### Crash Data

These parameters are automatically collected when a crash is reported manually or automatically if they are available for the specific device/sdk/platform.

| Parameter Name | Description |
|---|---|
| _error | error description |
| _nonfatal | whether crash is fatal or not |
| _logs | breadcrumbs if given |
| _type | type of the crash if given |
| _name | name of the crash if given |
| _native_cpp | true if it is a native crash (Only used by the Android SDK) |
| _plcrash | true if PL Crash Reporter enabled (Only used by the iOS SDK) |
| _binary_images | binary stack trace (iOS SDK) |

Here is an Example Crash Request:

```text
https://xxx.server.ly/i?timestamp=1703164988058&hour=14&tz=180&dow=4&sdk_version=23.12.0&sdk_name=CountlySDK&app_key=APP_KEY&device_id=DEVICE_ID&av=1.0.0&rr=0&crash={
"_device":"Android SDK built for x86",
"_os":"Android",
"_os_version":"10",
"_resolution":"1080x2088",
"_app_version":"1.0.0",
"_manufacturer":"Google",
"_orientation":"Portrait",
"_carrier": "C-Mobile",
"_cpu":"x86",
"_opengl":"2",
"_root":"false",
"_ram_total":"1994",
"_ram_current":"213",
"_disk_total":"2162",
"_disk_current":"32",
"_bat":"100.0",
"_run":"6",
"_architecture":"arch",
"_online":"true",
"_muted":"false",
"_background":"false",
"_executable_name":"name",
"_build_uuid":"uuid",
"_app_build":"1.0",
"_error":"java.lang.Exception: RangeError (index): Invalid value: Not in inclusive range 0..2: 10\n\tat ly.count.dart.countly_flutter.CountlyFlutterPlugin.onMethodCall(CountlyFlutterPlugin.java:340)\n\tat io.flutter.plugin.common.MethodChannel$IncomingMethodCallHandler.onMessage(MethodChannel.java:8)\n\tat io.flutter.embedding.engine.dart.DartMessenger.invokeHandler(DartMessenger.java:295)\n\tat io.flutter.embedding.engine.dart.DartMessenger.lambda$dispatchMessageToQueue$0$io-flutter-embedding-engine-dart-DartMessenger(DartMessenger.java:322)\n\tat io.flutter.embedding.engine.dart.DartMessenger$$ExternalSyntheticLambda0.run(Unknown Source:12)\n\tat android.os.Handler.handleCallback(Handler.java:883)\n\tat android.os.Handler.dispatchMessage(Handler.java:100)\n\tat android.os.Looper.loop(Looper.java:214)\n\tat android.app.ActivityThread.main(ActivityThread.java:7356)\n\tat java.lang.reflect.Method.invoke(Native Method)\n\tat com.android.internal.os.RuntimeInit$MethodAndArgsCaller.run(RuntimeInit.java:492)\n\tat com.android.internal.os.ZygoteInit.main(ZygoteInit.java:930)\n",
"_nonfatal":"false"
"_logs":"logs",
"_type":"crash",
"_name":"error",
"_native_cpp":"true",
"_plcrash":"plcrash",
"_binary_images":"110001101"
}
```

#### Push Notifications

If push notifications are used:

- The device's push notification token

- If the user clicks on the notification, then the time of the click and on which button the user has clicked.

- On websites, the browser's push subscription (the address of that browser's push service and its encryption keys) and the browser language.

#### View Tracking

If automatic view tracking is enabled, it will collect:

- activity class name. (Only for the Android SDK)

#### User Feedback

If feedback or rating widgets are used, it will collect the users' input and the time of the widget's completion.

#### Events

* When events are recorded, the following information is collected:
- Time of event
- Current hour
- Current day of the week

#### User Consent

If the consent feature is used, the SDK will collect and send what consent has been given to the SDK or removed from the SDK.

#### SDK Diagnostics

Only when an operator requests it for a specific user from the SDK Debugger in the dashboard (Web SDK 26.8.0 and later; see [SDK Log Gathering](https://support.countly.com/hc/en-us/articles/360037441932#h_01M4ZQ05C3VXFJQRBJK0ZBWYKQ) and [Connection Test](https://support.countly.com/hc/en-us/articles/360037441932#h_01M4ZQ05C48HG03HFF8Z5K4KHX)):

- The SDK's own log lines, at the chosen log levels. When consent is required, a line is sent only with the consent of the feature it is about; other lines need the events and users consents.

- A connection test report: which Countly endpoints the device could reach, with the HTTP status and response time of each.

Any other information like data in custom events, location, user profile information or other manual requests depends on what the developer decides to provide and is not collected by the SDK itself.

### Device ID Sources

By default all of the Countly SDKs uses their implementation of device id generation method if no developer supplied custom id is given during initialization. Here are the device id generation methods for each SDK:

- The Android SDK uses a random UUID as the generated ID

- The iOS SDK use a persistently stored random NSUUID string

- The Windows SDK uses:

- **cpuId** - [net35, net45] (we recommend against using this) uses the OS-provided CPU id info to generate a hash that is used as an id. It should be possible to generate the same id on a reinstall if the CPU stays the same. On virtual machines and Windows 10 devices are not guaranteed to be unique and generate the same id and therefore device id conflicts.
- **multipleWindowsFields** - [net35, net45] uses multiple OS-provided fields (CPU id, disk serial number, windows serial number, windows username, mac address) to generate a hash that would be used as the device Id. This method should regenerate the same id on a reinstall, provided those source fields do not change.
- **windowsGUID** - [all platforms] generates a random GUID that will be used as a device id. Very high chance of being unique. Will generate a new id on a reinstall.

- The Web SDK generates a random device id

- The Unity SDK uses SystemInfo.deviceUniqueIdentifier

- The Java SDK uses a random UUID
