---
title: "Windows (26.1) > SDK Logging / Debug Mode"
id: 32244401711516
url: https://support.countly.com/hc/en-us/articles/32244401711516-Windows-26-1
section: "SDK Archive"
edited_at: 2026-12-01T10:09:41Z
page: ../windows-26-1.md
---

## SDK Logging / Debug Mode

The first thing you should do while integrating our SDK is to enable logging. If logging is enabled, then our SDK will print out debug messages about its internal state and encounter problems. To enable logging you need to do the following two steps:

**Step 1**: Enable SDK logging using the following call:

```csharp
Countly.IsLoggingEnabled = true;
```

You can turn it on and off in any place of your code.

**Step 2**: Go to project properties, select the 'Build' tab and make sure the following things are correct.

- Configuration: Debug
- "Define DEBUG constant" is checked

![mceclip1.png](https://support.countly.com/hc/article_attachments/32244365062044)

Log messages written in the application will show up in 'Output' windows.

![mceclip4.png](https://support.countly.com/hc/article_attachments/32244365062684)

### Log Listener

You may want to capture the SDK logs with your own logging infrastructure, e.g., in release builds where printing to the console is not desirable. For that, you can register a log listener during initialization. The listener receives every SDK log message together with its level, and it fires independently of the console logging flag.

```csharp
//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "COUNTLY_SERVER_URL";
cc.appKey = "COUNTLY_APP_KEY";
cc.appVersion = "1.2.3";

//register a log listener
cc.SetLogListener((message, level) => {
    MyLogger.Write(level + ": " + message);
});

//initiate the SDK with your preferences
Countly.Instance.Init(cc);
```

The provided log levels are: `VERBOSE`, `DEBUG`, `INFO`, `WARNING`, and `ERROR`. An exception thrown inside your listener cannot break the SDK.
