---
title: "Unity 23.12 > SDK Integration"
id: 15318025956508
url: https://support.countly.com/hc/en-us/articles/15318025956508-Unity-23-12
section: "SDK Archive"
edited_at: 2024-08-08T12:31:07Z
page: ../unity-23-12.md
---

## SDK Integration

### Minimal Setup

Before you can use any functionality, you have to initiate the SDK.

The shortest way to initiate the SDK is with this code snippet:

```csharp
string appKey = "COUNTLY_APP_KEY";
string serverUrl = "COUNTLY_SERVER_URL";

CountlyConfiguration config = new CountlyConfiguration(appKey, serverUrl);
Countly.Instance.Init(config);
```

In the `CountlyConfiguration` object, you provide appKey and your Countly server URL. Please check [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#h_01HABSX9KX44C9SF48WRPQNCP3) for more information on how to acquire your application key (APP_KEY) and server URL.

> [!NOTE]
> If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#how-to-validate-your-countly-integration).

### SDK Data Storage

Countly SDK store data that are meant for your app's use only, within an internal storage volume. If your game saves in external storage, SDK will store data within external storage. You may need to add permission to store data on an SD card. Please read the [Required app permissions](../unity-23-12.md#required-app-permissions) section for more information.

SDK uses Preferences to keep track of application and user preferences and store private, primitive data in key-value pairs. Operational data is stored in[iBoxDB](https://www.iboxdb.com/) database file, named 'db3.box'.

The specific path where the database file would be stored is different for different platforms. To determine the specific path where the database is stored, you would look at the value returned by `Application.persistentDataPath`.

Following are the locations of the database file were used in our sample app:

- **Android:** '/storage/emulated/0/Android/data/ly.count.demo/files/db3.box'
- **Linux:** 'home/\<username>/.config/unity3d/Countly/CountlyDotNetSDK/db3.box'
- **Windows:** 'C:/Users/\<username>/AppData/LocalLow/Countly/CountlyDotNetSDK/db3.box'
- **Mac OSX:** '~/Library/Application Support/Countly/CountlyDotNetSDK/db3.box'
- **iOS:** '/var/mobile/Containers/Data/Application/\<random-folder-name>/Documents/db3.box'

### Required App Permissions

If you expect the game to be saved on an SD card or any other type of external storage, set **Write Permission** to 'External (SDCard). This can be found in your Android platform settings under 'Other Settings'.

When configuring your app, make sure that it has permission to access the internet.

### SDK Notes

To access the Countly Global Instance use the following code snippet:

```
Countly.Instance.
```
