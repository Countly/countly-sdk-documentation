---
title: "Windows > Content"
id: 360037754691
url: https://support.countly.com/hc/en-us/articles/360037754691-Windows
section: "SDK Specs"
edited_at: 2026-12-01T10:09:44Z
page: ../windows.md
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

### Content Triggers

From version 26.12.0, the SDK shows the content of a journey or a campaign right after the action that starts it. The server sends the list of these actions, the content triggers, with the [SDK behavior settings](../windows.md#sdk-behavior-settings). When your application records one of them while the content zone is entered, the SDK sends its queued requests and asks for the content at once, instead of waiting for the next content check.

A content trigger can be:

- an event, by its key,
- a view, when it starts or when it ends,
- the start of a session,
- a change of user properties,
- a handled exception,
- a change of consent.

For the same content trigger, the SDK asks for content at most once in 10 seconds. When a journey starts on any view, any user property change, or any error, this limit is 60 seconds. If the queued requests cannot be sent, the SDK does not ask for the content, and the next regular content check gets it. If the server has no content yet, the SDK asks again after 1 second, up to 3 requests in total.

Content triggers arrive with the SDK behavior settings, so they need the settings updates to be on. When the server sends no content triggers, or when you turn them off, only the event keys and view names in the Journey Trigger Events and Journey Trigger Views settings of SDK Manager make the SDK ask for content in this way.

To turn content triggers off:

```csharp
cc.DisableAutoContentTriggers();
```
