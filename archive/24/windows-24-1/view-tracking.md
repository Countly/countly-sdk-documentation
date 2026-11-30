---
title: "Windows (24.1) > View Tracking"
id: 21224088645020
url: https://support.countly.com/hc/en-us/articles/21224088645020-Windows-24-1
section: "SDK Archive"
edited_at: 2025-07-18T10:53:35Z
page: ../windows-24-1.md
---

## View Tracking

### Manual View Recording

The SDK provides a call to record views in your application. More information about how to use them can be found [here](https://resources.count.ly/docs/view-analytics). You only need to provide the name for the view.

```csharp
Countly.Instance.RecordView("Some View");
```
