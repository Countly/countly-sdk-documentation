---
title: "Unity (22.06) > SDK Integration"
id: 23969854903961
url: https://support.countly.com/hc/en-us/articles/23969854903961-Unity-22-06
section: "SDK Archive"
edited_at: 2026-05-19T16:09:54Z
page: ../unity-22-06.md
---

## SDK Integration

### Minimal Setup

Before you can use any functionality, you have to initiate the SDK.

The shortest way to initiate the SDK is with this code snippet:

```
CountlyConfiguration config = new CountlyConfiguration
{
AppKey = COUNTLY_APP_KEY,
ServerUrl = COUNTLY_SERVER_URL,
};

Countly.Instance.Init(config);
```

In the `CountlyConfiguration` object, you provide appKey and your Countly server URL. Please check [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#acquiring-your-application-key-and-server-url) for more information on how to acquire your application key (APP_KEY) and server URL.

> [!NOTE]
> If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#how-to-validate-your-countly-integration).

### SDK logging / debug mode

The first thing you should do while integrating our SDK is enabling logging. If logging is enabled, then our SDK will print out debug messages about its internal state and encountered problems.

Set `EnableConsoleLogging` on the config object to enable logging:

```
CountlyConfiguration config = new CountlyConfiguration
{
AppKey = COUNTLY_APP_KEY,
ServerUrl = COUNTLY_SERVER_URL,
EnableConsoleLogging = true
};
```

For more information on where to find the SDK logs you can check the documentation [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#finding-sdk-logs).

### Device ID

All tracked information is tied to a "device ID". A device ID is a unique identifier for your users.

You may specify the device ID by yourself if you have one (it has to be unique for each of your users). It may be an email or some other internal ID used by your other systems.

```
CountlyConfiguration config = new CountlyConfiguration
{
AppKey = COUNTLY_APP_KEY,
ServerUrl = COUNTLY_SERVER_URL,
EnableConsoleLogging = true,
DeviceId = UNIQUE_DEVICE_ID
};

Countly.Instance.Init(config);
```

You may let Countly SDK handle the initial device ID on its own. If needed in the future you can change this ID with an appropriate call. Then you would use the following config:

```
CountlyConfiguration config = new CountlyConfiguration
{
AppKey = COUNTLY_APP_KEY,
ServerUrl = COUNTLY_SERVER_URL,
EnableConsoleLogging = true
};

Countly.Instance.Init(config);
```

### SDK data storage

Countly SDK store data that are meant for your app's use only, within an internal storage volume. If your game saves in external storage, SDK will store data within external storage. You may need to add permission to store data on an SD card. Please read the [Required app permissions](../unity-22-06.md#required-app-permissions) section for more information.

SDK uses Preferences to keep track of application and user preferences and store private, primitive data in key-value pairs. Operational data is stored in[iBoxDB](https://www.iboxdb.com/) database file, named 'db3.box'.

The specific path where the database file would be stored is different for different platforms. To determine the specific path where the database is stored, you would look at the value returned by `Application.persistentDataPath`.

Following are the locations of the database file were used in our sample app:

- **Android:** '/storage/emulated/0/Android/data/ly.count.demo/files/db3.box'
- **Linux:** 'home/\<username>/.config/unity3d/Countly/CountlyDotNetSDK/db3.box'
- **Windows:** 'C:/Users/\<username>/AppData/LocalLow/Countly/CountlyDotNetSDK/db3.box'
- **Mac OSX:** '~/Library/Application Support/Countly/CountlyDotNetSDK/db3.box'
- **iOS:** '/var/mobile/Containers/Data/Application/\<random-folder-name>/Documents/db3.box'

### Required app permissions

If you expect the game to be saved on an SD card or any other type of external storage, set **Write Permission** to 'External (SDCard). This can be found in your Android platform settings under 'Other Settings'.

When configuring your app, make sure that it has permission to access the internet.

### SDK notes

To access the Countly Global Instance use the following code snippet:

```
Countly.Instance.
```
