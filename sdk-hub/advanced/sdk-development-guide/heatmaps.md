---
title: "SDK Development Guide > Heatmaps"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../sdk-development-guide.md
---

## Heatmaps

> [!NOTE]
> Heatmaps is a browser-only feature: browser SDKs implement it, app and server SDKs don't.

### Exposed Methods

**Config Methods**

```text
CountlyConfig.heatmaps.enableClickTracking()
CountlyConfig.heatmaps.enableScrollTracking()
CountlyConfig.heatmaps.setHeatmapWhitelist(domains: List<String>)
```

**Instance Methods**

```text
CountlyInstance.trackClicks(parent?: Element)
CountlyInstance.trackScrolls(parent?: Element)
```

### Implementation Details

For config method **enableClickTracking** and instance method **trackClicks**

```text
CountlyConfig.heatmaps.enableClickTracking()
CountlyInstance.trackClicks(parent?: Element)
```

**Valid values:** parent: the element whose clicks are tracked. Optional; the whole document when not given.

**Logic:** Starts recording clicks for heatmaps, from init (config) or from the call on (instance).

- Listens to clicks on the parent element, or on the whole document
- Records each click as a "[CLY]_action" internal event with type "click" (see Tracking Clicks)
- After a recorded click, further clicks are ignored for 1 second, to limit traffic
- A click is recorded only if "clicks" consent is given at that moment
- Calling it again for the same element does not add a second listener

For config method **enableScrollTracking** and instance method **trackScrolls**

```text
CountlyConfig.heatmaps.enableScrollTracking()
CountlyInstance.trackScrolls(parent?: Element)
```

**Valid values:** parent: the element whose scrolling is tracked. Optional; the window when not given.

**Logic:** Starts recording how far down users scroll each page.

- Keeps in memory the lowest point of the page the user has seen during the current view, updated on every scroll
- Records it once per view, as a "[CLY]_action" internal event with type "scroll" (see Tracking Scrolls), when the next view starts and when the page is left
- Starts again from the top of the page for every new view
- The event is recorded only if "scrolls" consent is given at that moment

For config method **setHeatmapWhitelist**

```text
CountlyConfig.heatmaps.setHeatmapWhitelist(domains: List<String>)
```

**Valid values:** List of dashboard addresses: scheme and host, with the port if there is one, for example "https://countly.example.com".

**Logic:** Lists the Countly dashboard addresses that may load the heatmap overlay into the site (see Heatmap Overlay).

- The server URL given to the SDK is always allowed
- A trailing slash on an entry is ignored. Otherwise an address must match exactly
- Needed when the dashboard runs on a different address than the server URL the SDK sends its data to
- Prevents a crafted link from loading a script from another address into the site (XSS)

### General Information

Heatmaps is a plugin for browser SDKs that can display the amalgamation of click and the scroll behavior of the users by attaching an overlay on the website that the Countly has integrated. Click and scroll behavior information is provided by the SDK and recorded as an event, internally, then sent into the event queue, **if click or scroll tracking is enabled**.

Automatic click and scroll tracking can be enabled during init or after init:

**Asynchronous**

```text
Countly.q.push(['track_scrolls']);
Countly.q.push(['track_clicks']);
```

**Synchronous**

```text
Countly.track_scrolls();
Countly.track_clicks();
```

**Heatmap Overlay:** A user goes to the Heatmaps section of the dashboard and clicks a view from the list. The dashboard then opens the website in a new window and passes it a message in the window's name: `cly:` followed by a JSON object. The SDK reads it at init. It also accepts the same JSON after `#cly:` in the URL's hash. The JSON contains:

- `app_key` - the app the heatmap belongs to. It must be the SDK's own app key.
- `token` - a short-lived read token that the overlay uses to load the heatmap data.
- `purpose` - `"heatmap"`.
- `url` - the address of the dashboard that opened the window. The overlay script is loaded from there.
- `period`, `currentMap` and `showHeatMap` - the dashboard's choices (the date range, and click or scroll map), read by the overlay itself.

When the app key matches, the token and purpose are present, and `url` is allowed (see XSS Prevention), the SDK:

1. stores the token, for the overlay's data requests;
2. stops tracking for this visit, because a dashboard user looking at a heatmap is not real usage of the site;
3. shows a loading indicator and loads the overlay script from `url` + `/views/heatmap.js`.

**XSS Prevention:** To prevent XSS attempts, the SDK should provide an option to the developer to give a list of trustable domains (a whitelist) for which the SDK would load the provided scripts from and would reject to load scripts from domains outside this list. By default the Countly server URL is included in this list. The list should be provided by the user during init, under the 'heatmap_whitelist' flag as an array of strings.

**Asynchronous**

```text
Countly.app_key = "YOUR_APP_KEY";
Countly.url = "https://try.count.ly";
Countly.heatmap_whitelist = ["https://you.domain1.com", "https://you.domain2.com"];
```

**Synchronous**

```text
Countly.init({
    app_key:"YOUR_APP_KEY",
    url: "https://try.count.ly",
    heatmap_whitelist: ["https://you.domain1.com", "https://you.domain2.com"]
});
```

**What the Server Needs:**

- The server reads heatmap data from Drill, so "Record view actions in Drill" must be on (it is by default).
- Scroll points are matched to a page by the event's `view`. Clicks are matched by the user's last recorded view, which is the name of the last view event. So click heatmaps also need view tracking, with the page path as the view name (the default in browsers), and the event's `view` must be that same path.
- The event's `width` decides which screen size (resolution) a point is shown for.
- The server adds the platform to each event itself; the SDK does not send it.

### Tracking Clicks

A sample click event:

```text
{
  "key":"[CLY]_action",
  "count":1,
  "segmentation":{
    "type":"click",
    "x":120,
    "y":2200,
    "width":1920,
    "height":5400,
    "view":"/pricing",
    "domain":"www.example.com"
  }
}
```

- `x`, `y` - where the click happened, measured from the top-left corner of the whole page, including the part scrolled out of sight, in CSS pixels.
- `width`, `height` - the size of the whole page, not of the window.
- `view` - the page path, for example `/pricing`. The app may change how it is built (for single-page sites, for example), but it must be the same value the overlay asks for.
- `domain` - the site's host name, sent while domain tracking is on (the default), so that sites on several domains can be told apart.

### Tracking Scrolls

A sample scroll event:

```text
{
  "key":"[CLY]_action",
  "count":1,
  "segmentation":{
    "type":"scroll",
    "y":3100,
    "width":1920,
    "height":5400,
    "view":"/pricing",
    "domain":"www.example.com"
  }
}
```

`y` is the lowest point of the page the user has seen during the view: the largest scroll offset so far plus the height of the visible area. There is no `x` value. `width`, `height`, `view` and `domain` mean the same as for clicks.

To catch the moment the page is left, the SDK listens to the event that browsers fire reliably when a page is hidden or closed (`pagehide`). `beforeunload` alone is often not fired on phones.

### Networking and Params

Heatmap data is sent as events through the standard event pipeline. Both click and scroll events use the internal event key `[CLY]_action` and are included in regular event requests to the **"/i"** endpoint. No separate heatmap-specific requests are made.

Their fields are shown under Tracking Clicks and Tracking Scrolls.

### Storage

Heatmap data is not stored persistently. Click events are recorded and added to the event queue immediately. The lowest point seen is held in memory per view, and added to the event queue on view change or when the page is left. The overlay's token is stored, so that the overlay's requests can use it.

### Consent

Click tracking requires "clicks" consent. Scroll tracking requires "scrolls" consent. If consents are enabled, user actions should only be collected if the respective consent is provided, otherwise they should be ignored.
