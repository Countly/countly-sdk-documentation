---
title: "Windows (26.1) > Content"
id: 32244401711516
url: https://support.countly.com/hc/en-us/articles/32244401711516-Windows-26-1
section: "SDK Archive"
edited_at: 2026-12-01T10:09:41Z
page: ../windows-26-1.md
---

## Content

> [!WARNING]
> This feature is experimental, and its behavior may change in future releases.

The Content feature lets the SDK periodically check your Countly server for content (e.g., messages built with the Content Builder) targeted at the current user, and display it on top of your application. Checking for content is called being in the "content zone".

This feature uses `Content` consent. Displaying content requires the `Countly.UI.WebView2` package and is currently supported for WPF applications.

### Entering and Exiting the Content Zone

On WPF, the UI package registers the display and starts the periodic checks with a single call. Make the call on the UI thread after the SDK has been initialized:

```csharp
using CountlySDK.UI;

//register the WebView2 content display and enter the content zone
CountlyWebView.EnableContentZone();

//stop checking for and showing content
CountlyWebView.DisableContentZone();
```

The first check happens roughly four seconds after entering the zone. Subsequent checks happen every `ContentZoneTimerInterval` seconds.

### Refreshing and Previewing Content

You can force an immediate content check, or fetch and show one specific content item by its ID:

```csharp
//force an immediate content check
Countly.Instance.Content().RefreshContentZone();

//fetch and show one specific content item
Countly.Instance.Content().PreviewContent("CONTENT_ID");
```

### Configuring Content

Two related options are available on the configuration object: the poll interval, and a global callback that is invoked every time a shown content item is closed.

```csharp
//content zone poll interval in seconds, default 30
//values of 15 seconds or fewer are ignored
cc.ContentZoneTimerInterval = 60;

//called every time a content item is closed
cc.GlobalContentCallback = () => {
    //e.g., resume paused animations
};
```
