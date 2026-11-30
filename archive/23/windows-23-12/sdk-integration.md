---
title: "Windows (23.12) > SDK Integration"
id: 27983325097241
url: https://support.countly.com/hc/en-us/articles/27983325097241-Windows-23-12
section: "SDK Archive"
edited_at: 2024-01-24T08:12:45Z
page: ../windows-23-12.md
---

## SDK Integration

Before you can use any Countly functionality, you need to call `Countly.Instance.Init` to initiate the SDK.

### Minimal Setup

The shortest way to initiate the SDK is with this call:

```csharp
//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "http://YOUR_SERVER";
cc.appKey = "YOUR_APP_KEY";
cc.appVersion = "1.2.3";

//initiate the SDK with your preferences
Countly.Instance.Init(cc);
```

In the `CountlyConfig` object, you provide appKey and your Countly server URL. Please check [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#h_01HABSX9KX44C9SF48WRPQNCP3) for more information on how to acquire your application key (APP_KEY) and server URL.

**Note:** The SDK targets multiple profiles. Therefore for some of them, there are feature differences. Either with additional function calls or with additional fields in the CountlyConfig object.

> [!NOTE]
> If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#h_01HABSX9KXE6YKVETHDWPP8J3K).

### SDK Logging / Debug Mode

The first thing you should do while integrating our SDK is to enable logging. If logging is enabled, then our SDK will print out debug messages about its internal state and encounter problems. To enable logging you need to do the following two steps:

**Step 1**: Enable SDK logging using the following call:

```csharp
    Countly.IsLoggingEnabled = true;
```

You can turn it on and off in any place of your code.

**Step 2**: Go to project properties, select the 'Build' tab and make sure the following things are correct.

- Configuration: Debug
- "Define DEBUG constant" is checked

![mceclip1.png](https://support.countly.com/hc/article_attachments/27983325088921)

Log messages written in the application will show up in 'Output' windows.

![mceclip4.png](https://support.countly.com/hc/article_attachments/27983325090841)

### SDK Data Storage

Cached requests and other SDK relevant information is stored in files in a named folder. All platform targets except .net40 call that folder "countly", .net40 calls that folder "countly_data".

All platform targets except .net35 will use [IsolatedStorage](https://docs.microsoft.com/en-us/dotnet/standard/io/isolated-storage) for that. .net35 will store that named folder in the same folder as the executable by default.

If there are permission limitations for your app targeting .net35, then there is a call where you can change the path for the named storage folder. You can change that by using this:

```csharp
Countly.SetCustomDataPath("C:\path\to\new\folder\");
```

### SDK Notes

#### Additional Info for UWP Project Setup

It's possible to register an unhandled crash handler during SDK initialization. To do that, you need to provide a link to your application.

```csharp
var cc = new CountlyConfig
{
  serverUrl = "SERVER_URL",
  appKey = "APP_KEY",
  appKey = "XXXXXXXXXXXXXXXXXXXXXXXXXXXX
  appVersion = "1.2.3",
  application = referenceToApplication //provide link to your application
};

await Countly.Instance.Init(cc);
```
