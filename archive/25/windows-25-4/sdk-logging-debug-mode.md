---
title: "Windows (25.4) > SDK Logging / Debug Mode"
id: 29588415869340
url: https://support.countly.com/hc/en-us/articles/29588415869340-Windows-25-4
section: "SDK Archive"
edited_at: 2026-08-14T06:14:48Z
page: ../windows-25-4.md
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

![mceclip1.png](https://support.countly.com/hc/article_attachments/29588385381916)

Log messages written in the application will show up in 'Output' windows.

![mceclip4.png](https://support.countly.com/hc/article_attachments/29588415867292)
