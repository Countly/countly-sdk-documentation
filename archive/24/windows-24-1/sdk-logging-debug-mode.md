---
title: "Windows (24.1) > SDK Logging / Debug Mode"
id: 21224088645020
url: https://support.countly.com/hc/en-us/articles/21224088645020-Windows-24-1
section: "SDK Archive"
edited_at: 2025-07-18T10:53:35Z
page: ../windows-24-1.md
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

![mceclip1.png](https://support.countly.com/hc/article_attachments/21224074419356)

Log messages written in the application will show up in 'Output' windows.

![mceclip4.png](https://support.countly.com/hc/article_attachments/21224074421020)
