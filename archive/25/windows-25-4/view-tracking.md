---
title: "Windows (25.4) > View Tracking"
id: 29588415869340
url: https://support.countly.com/hc/en-us/articles/29588415869340-Windows-25-4
section: "SDK Archive"
edited_at: 2026-08-14T06:14:48Z
page: ../windows-25-4.md
---

## View Tracking

### Manual View Recording

The SDK provides a call to record views in your application. More information about how to use them can be found [here](https://resources.count.ly/docs/view-analytics). You only need to provide the name for the view.

```csharp
Countly.Instance.RecordView("Some View");
```
