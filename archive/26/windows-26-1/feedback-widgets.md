---
title: "Windows (26.1) > Feedback Widgets"
id: 32244401711516
url: https://support.countly.com/hc/en-us/articles/32244401711516-Windows-26-1
section: "SDK Archive"
edited_at: 2026-12-01T10:09:41Z
page: ../windows-26-1.md
---

## Feedback Widgets

The SDK can retrieve and display the feedback widgets you create in Countly: [Surveys, Net Promoter Score® (NPS), and Ratings](https://support.countly.com/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-) (Countly 26.01 and earlier) [Surveys, Net Promoter Score® (NPS), and Ratings](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later).

This feature uses `Feedback` consent. Recording the result of a rating widget additionally uses `StarRating` consent. If consent is required and not given, the returned interface performs no actions.

### Retrieving Available Widgets

To get the list of feedback widgets available for the current device and user, call `GetAvailableFeedbackWidgets`:

```csharp
CountlyFeedbackWidget[] widgets = await Countly.Instance.Feedback().GetAvailableFeedbackWidgets();
```

Each `CountlyFeedbackWidget` object contains the widget's `widgetId`, its `type` (survey, nps, or rating), its `name`, and its `tags`.

### Presenting a Widget

Presenting widgets on screen requires the `Countly.UI.WebView2` package. It shows the widget as a borderless, always-on-top card that sizes and positions itself according to the widget's configuration (e.g., in a corner of the screen). The call must be made on the UI thread:

```csharp
using CountlySDK.UI;

CountlyFeedbackWidget[] widgets = await Countly.Instance.Feedback().GetAvailableFeedbackWidgets();
if (widgets.Length > 0) {
    //"this" is your WPF Window or your WinForms Form
    CountlyWebView.PresentFeedbackWidget(this, widgets[0], () => {
        //called after the widget is closed
    });
}
```

Overloads exist for WPF (the owner is a `Window`) and for WinForms (the owner is an `IWin32Window`). The widget submits its answers to the server by itself, so no additional reporting call is needed.

By default the widget anchors to the work area of the screen. If you want it to anchor within your application window instead, set the following flag before presenting:

```csharp
CountlyWebView.ShowWidgetsWithinApp = true;
```

> [!NOTE]
> For correct sizing and placement, the host application should be per-monitor DPI aware. If the WebView2 runtime is not installed, the call logs the problem and invokes the closed callback without showing anything.

### Manual Reporting

If you want to build your own UI for a widget, first fetch its definition with `GetFeedbackWidgetData`, and then report the result with `ReportFeedbackWidgetManually`. Fetching the widget data also marks the widget as shown on the server:

```csharp
CountlyFeedbackWidget[] widgets = await Countly.Instance.Feedback().GetAvailableFeedbackWidgets();
CountlyFeedbackWidget widget = widgets[0];

//fetch the widget definition to build your own UI
JObject widgetData = await Countly.Instance.Feedback().GetFeedbackWidgetData(widget);

//report a result
Dictionary<string, object> widgetResult = new Dictionary<string, object>();
widgetResult.Add("rating", 5);
widgetResult.Add("comment", "Filled out on desktop");
await Countly.Instance.Feedback().ReportFeedbackWidgetManually(widget, widgetData, widgetResult);

//or mark the widget as closed without an answer
await Countly.Instance.Feedback().ReportFeedbackWidgetManually(widget, widgetData, null);
```

### Constructing a Widget URL

If you prefer to display a widget in your own web view, you can build its display URL and load it yourself:

```csharp
string url = await Countly.Instance.Feedback().ConstructFeedbackWidgetUrl(widget);
```
