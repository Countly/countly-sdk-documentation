---
title: "Windows > SDK Logging / Debug Mode"
id: 360037754691
url: https://support.countly.com/hc/en-us/articles/360037754691-Windows
section: "SDK Specs"
edited_at: 2026-12-28T09:27:00Z
page: ../windows.md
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

Log messages of the SDK will show up in the **Output** window. To open it, go to **View > Output**, and set **Show output from** to **Debug**. The messages look like this:

```
[DEBUG] [CountlyBase] Calling 'InitBase' on SDK flavor: csharp-netstd
```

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

//initialize the SDK with your preferences
Countly.Instance.Init(cc);
```

The provided log levels are: `VERBOSE`, `DEBUG`, `INFO`, `WARNING`, and `ERROR`. An exception thrown inside your listener cannot break the SDK.
