---
title: "Windows > View Tracking"
id: 360037754691
url: https://support.countly.com/hc/en-us/articles/360037754691-Windows
section: "SDK Specs"
edited_at: 2026-12-01T10:09:44Z
page: ../windows.md
---

## View Tracking

### Manual View Recording

The SDK provides a call to record views in your application. More information about how to use them can be found [here](https://resources.count.ly/docs/view-analytics). You only need to provide the name for the view.

```csharp
Countly.Instance.RecordView("Some View");
```

From version 26.12.0, you can also provide custom segmentation, which is sent with the view's start event. The reserved keys "name", "visit", "start", and "segment" are ignored:

```csharp
Segmentation segmentation = new Segmentation();
segmentation.Add("source", "menu");

await Countly.Instance.RecordView("Some View", segmentation);
```
