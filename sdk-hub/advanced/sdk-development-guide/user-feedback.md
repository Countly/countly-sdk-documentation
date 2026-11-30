---
title: "SDK Development Guide > User Feedback"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../sdk-development-guide.md
---

## User Feedback

The User Feedback feature provides three feedback widget types, NPS (Net Promoter Score), Survey, and Rating. Widgets are created on the Countly Dashboard and presented to users via WebView or custom UI.

"Rating" is used in two senses in this guide. The **Rating feedback widget** described in this section is one of the three widget types; it needs the "feedback" consent. The **legacy rating widget** APIs (recordRatingWidgetWithID, presentRatingWidgetWithID) and the native star rating dialog are older APIs, documented under the Star Rating section in Legacy Features; they need the "star-rating" consent. Both record `[CLY]_star_rating` events.

### Exposed Methods

**Instance Methods**

```text
CountlyInstance.getAvailableFeedbackWidgets(callback: RetrieveFeedbackWidgets)
CountlyInstance.presentFeedbackWidget(widgetInfo: CountlyFeedbackWidget, callback: FeedbackCallback)
CountlyInstance.getFeedbackWidgetData(widgetInfo: CountlyFeedbackWidget, callback: RetrieveFeedbackWidgetData)
CountlyInstance.reportFeedbackWidgetManually(widgetInfo: CountlyFeedbackWidget, widgetData: JSONObject, widgetResult: Map<String, Object>)
CountlyInstance.presentNPS()
CountlyInstance.presentNPS(nameIDorTag: String)
CountlyInstance.presentNPS(nameIDorTag: String, callback: FeedbackCallback)
CountlyInstance.presentSurvey()
CountlyInstance.presentSurvey(nameIDorTag: String)
CountlyInstance.presentSurvey(nameIDorTag: String, callback: FeedbackCallback)
CountlyInstance.presentRating()
CountlyInstance.presentRating(nameIDorTag: String)
CountlyInstance.presentRating(nameIDorTag: String, callback: FeedbackCallback)
```

### Implementation Details

For instance method **getAvailableFeedbackWidgets**

```text
CountlyInstance.getAvailableFeedbackWidgets(callback: RetrieveFeedbackWidgets)
```

**Logic:** Sends an immediate (non-queued) request to /o/sdk, with method=feedback and the base request parameters in the body. The server answers with the widgets this user may see now (see General Information). Parses the JSON response "result" array into a list of CountlyFeedbackWidget objects. Each object maps: _id → widgetId, type → type, name → name, tg → tags[], wv → widgetVersion. widgetVersion is null when "wv" is missing or null. Entries without an ID, or with a type other than nps, survey or rating, are dropped with a log. Returns the list and null error on success, or empty list and error string on failure. The callback is called in every case.

For instance method **presentFeedbackWidget**

```text
CountlyInstance.presentFeedbackWidget(widgetInfo: CountlyFeedbackWidget, callback: FeedbackCallback)
```

**Preconditions**

- The app has not turned off the SDK's web views (disableWebView, see Init Configuration); otherwise the widget is not shown, and onFinished gets an error.

**Logic:** Constructs a WebView URL using the widget type, ID, and SDK params (see Constructing WebView URL). For widgets WITHOUT wv (widget version):

- Display in a legacy dialog with a native close button provided by the SDK.

For widgets WITH wv:

- Display in a fullscreen/transparent overlay where the webview handles its own close button.
- Not shown while content from the content zone is on screen; onFinished gets an error instead.

The WebView starts invisible; once the page loads, it becomes visible and interactive (see Page Load Handling). The widget page records the user's answers itself. The SDK records only the "closed" event (see Report widget result), when the user closes the widget with the SDK's close button or the page's own close button, and only if the widget was shown: a widget that failed to load was not closed by the user, and a "closed" event can hide a widget from that user for good. Callback:

- onFinished(null) once the widget is shown; onFinished(error) if it could not be shown
- onClosed() when the widget is closed

For instance method **getFeedbackWidgetData**

```text
CountlyInstance.getFeedbackWidgetData(widgetInfo: CountlyFeedbackWidget, callback: RetrieveFeedbackWidgetData)
```

**Logic:** Sends an immediate (non-queued) POST request to /o/surveys/{type}/widget, with the base request parameters (see SDK Storage and Requests) and widget_id, shown=1, app_version and platform in the body, like every other request. The "shown=1" parameter causes the server to count this as a widget impression, so the app calls it only when it is about to show the widget in its own UI. Parses the response and returns it as a JSON object via the callback. Returns null data and error string on failure.

For instance method **reportFeedbackWidgetManually**

```text
CountlyInstance.reportFeedbackWidgetManually(widgetInfo: CountlyFeedbackWidget, widgetData: JSONObject, widgetResult: Map<String, Object>)
```

**Logic:** If widgetResult is null:

- Record a "closed" event: add "closed":"1" to the segmentation.

If widgetResult is not null:

- Merge the contents of widgetResult into the event segmentation. Entries with a null or empty key, or a null value, are dropped with a warning.

Event key is determined by widget type:

- NPS: "[CLY]_nps"
- Survey: "[CLY]_survey"
- Rating: "[CLY]_star_rating"

Base segmentation always includes: platform, app_version, widget_id.

**Validation**

- NPS: "rating" is required, and must be a whole number from 0 to 10.
- Rating: "rating" is required, and must be a whole number from 1 to 5.
- A result with a missing rating, a rating that is not a whole number, or a rating out of range is not recorded; the SDK logs a warning.
- String values are truncated to the maxValueSize limit.
- If widgetData is given and its ID or type does not match widgetInfo, a warning is logged.

**Post-record**

- After adding the event to the event queue, force-flush the queue immediately (combine into a request even if the event count is under the threshold).
- This ensures the widget result reaches the server promptly, so that the server stops offering the widget to this user.

For more information about manual feedback reporting, see the documentation below:

- [Manual Feedbacks](https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts#h_01HABT18WTFWFNKVPJJ6G6DEM4)

For instance method **presentNPS / presentSurvey / presentRating**

```text
CountlyInstance.presentNPS()
CountlyInstance.presentNPS(nameIDorTag: String)
CountlyInstance.presentNPS(nameIDorTag: String, callback: FeedbackCallback)
// presentSurvey and presentRating follow the same overload pattern.
```

**Logic**

1. Calls getAvailableFeedbackWidgets to fetch the current widget list.
2. Filters the list by the target type (nps, survey, or rating).
3. If nameIDorTag is provided and non-empty:

   - A widget whose ID matches wins, then a widget whose name matches, then the first widget that has it as a tag.
4. If nameIDorTag is empty or not provided:

   - Selects the first widget of the matching type.
5. Calls presentFeedbackWidget with the matched widget and the provided callback.
6. If the list can't be fetched, or no widget matches, nothing is shown and onFinished gets an error message. A given nameIDorTag that matches nothing never falls back to another widget.

### General Information

Three feedback widget types are supported:

- **NPS (Net Promoter Score):** A 0-to-10 scale question with optional follow-up.
- **Survey:** A multi-question form supporting various answer formats (multiple-choice, textbox, rating scales).
- **Rating:** A 1-to-5 star rating with optional comment and email fields.

The widget list is made for the current user. The server leaves out widgets whose targeting (cohort) does not include the user, and widgets the user has already answered, or closed if the widget is shown until closed. That is why the SDK sends the "closed" event and manual results right away.

Callback interfaces used throughout this feature:

- **RetrieveFeedbackWidgets** — returns a list of CountlyFeedbackWidget objects and an error string.
- **RetrieveFeedbackWidgetData** — returns a JSON object containing widget data and an error string.
- **FeedbackCallback** — provides onFinished(String error) and onClosed() (see presentFeedbackWidget).

Feedback widgets can be used through three methods:

- **Automatic (server-rendered WebView):** The SDK constructs a URL and displays the widget in a WebView. The server renders the widget UI, and the widget page sends the user's answers to the server itself.
- **Manual (custom UI + reportManually):** The developer builds a custom UI using widget data and reports results via reportFeedbackWidgetManually.
- **Custom WebView URL:** The SDK constructs the widget URL, and the developer displays it in their own WebView.

All feedback widget operations are blocked in offline mode: getting the widget list or the widget data gives the callback an error (with an empty list or no data), presenting a widget shows nothing and its callback gets an error, and a manual report is ignored with a warning.

**Browser SDKs:** the widget is shown in an iframe inside the page instead of a native web view:

- Where and when it appears follows the widget's settings from the list: its position, and for surveys the show policy (after page load, after a delay, when the visitor is about to leave, or after scrolling halfway down). A rating widget can also show a sticker on the page that opens it.
- The widget page and the SDK talk through `postMessage` instead of intercepted URLs. The page sends `close` and `resize_me` messages, as content does (see Content Zone). The SDK passes the page's origin in the widget URL (`origin`) so that the widget knows where to send them, and accepts messages only from the widget's own iframe.
- The SDK adds the visitor's window size to the `custom` parameter (`width`, `height`).

### WebView Communication Protocol

When displaying feedback widgets via a WebView, the SDK and the widget page communicate through a URL interception mechanism. The widget page triggers navigation to special URLs that the SDK intercepts via the WebView client’s URL loading callback.

The base communication URL is:

```text
https://countly_action_event
```

All communication URLs from the widget start with this base. The SDK should intercept any URL starting with this prefix, URL-decode it, parse the query parameters, and handle the appropriate action. There are two main command types:

##### 1. Widget Command (close)

Used when the widget’s own close button is pressed (for versioned widgets with `xb=1`).

```text
https://countly_action_event/?cly_widget_command=1&close=1
```

When this URL is intercepted, the SDK should:

- Close/dismiss the WebView
- Record a cancel event for the widget (event key `[CLY]_nps`, `[CLY]_survey`, or `[CLY]_star_rating` depending on widget type, with `"closed":"1"` in segmentation), and send it right away
- Notify the developer callback (`onClosed`)

##### 2. Action Event Commands

Used for link navigation.

```text
https://countly_action_event/?cly_x_action_event=1&action=[ACTION_TYPE]&...&close=1
```

The `action` parameter determines the action type. The `close=1` parameter, when present, indicates the WebView should be dismissed after handling the action.

**action=link** - Open external URL

```text
https://countly_action_event/?cly_x_action_event=1&action=link&link=[URL]
```

The SDK opens the provided URL with the same link rules as content (see Content Zone): the app's URL handler gets it first, links with dangerous schemes are never opened, and if the app set allowed schemes, only those are opened. Otherwise the URL opens in the system browser / default handler.

##### 3. External Link Interception

In addition to the action=link command above, there is a separate mechanism for external links. Any URL that the WebView tries to navigate to that ends with the query parameter `cly_x_int=1` should be intercepted and opened in the system browser application instead of loading within the WebView. This applies to any URL regardless of whether it starts with the communication base URL. For example:

```text
https://example.com/some-page?cly_x_int=1
```

When the SDK detects a URL ending with `cly_x_int=1` in the WebView’s URL loading callback, it opens the full URL outside the WebView, following the same link rules, and prevents the WebView from navigating to it.

##### 4. Page Load Handling

The WebView should start as invisible and non-interactive (not touchable, not focusable). After the page is fully loaded (check `document.readyState === ‘complete’` or listen for window load event), the SDK should:

- Make the WebView visible and interactive, in the dialog or the full-screen overlay that presentFeedbackWidget describes

If page loading takes 60 seconds or more, it should be treated as a failure and the WebView should be closed. Critical resource loading errors (js, css, png, jpg, jpeg, webp) or SSL errors should also trigger a failure close. A failure close calls onFinished with an error, and records no "closed" event.

Once the widget is shown, there is no time limit: the user may take as long as needed to answer.

### Constructing WebView URL

Constructing a WebView URL requires a CountlyFeedbackWidget object. Using the widget type and ID, the URL is constructed as follows:

```text
// for NPS
/feedback/nps?widget_id=[widgetID]&device_id=[deviceID]&app_key=[appKey]&sdk_version=[sdkVersion]&sdk_name=[sdkName]&app_version=[appVersion]&platform=[platform]&custom=[customJSON]

// for Survey
/feedback/survey?widget_id=[widgetID]&device_id=[deviceID]&app_key=[appKey]&sdk_version=[sdkVersion]&sdk_name=[sdkName]&app_version=[appVersion]&platform=[platform]&custom=[customJSON]

// for Rating
/feedback/rating?widget_id=[widgetID]&device_id=[deviceID]&app_key=[appKey]&sdk_version=[sdkVersion]&sdk_name=[sdkName]&app_version=[appVersion]&platform=[platform]&custom=[customJSON]
```

All of these parameters are required. The widget page sends the user's answers with them, so a missing `app_version` or `platform` files the answers under a wrong or unknown version or platform.

The SDK also adds `th` with the device's appearance (light or dark mode), so that the widget page can match it.

The custom parameter is a JSON object that controls widget behavior. It always contains `{"tc":1}` to indicate support for terms and conditions. For widgets that have a `wv` (widget version) value, the following additional flags are added:

- `xb` — set to 1. Indicates the webview handles its own close button, communicated back via the WebView Communication Protocol.
- `rw` — set to 1. Indicates the webview will utilize fullscreen mode.

If the app set global content segmentation (see Content Zone), the SDK adds it to the custom parameter as `sg`, so that the widget page includes it in the answers it records. The SDK also adds it to the "closed" event and manual results it records itself.

```text
For a widget without a version: {"tc":1}
For a widget with a version: {"tc":1, "xb":1, "rw": 1}
With global content segmentation: {"tc":1, "xb":1, "rw": 1, "sg": {"campaign": "spring"}}
```

Even if parameter tamper protection is enabled, this URL does not use the checksum param. The widget page sends the answers to endpoints that do not check it.

### Consent

Feedback widget operations, the Rating feedback widget included, require "feedback" consent.

When "feedback" consent is removed while a widget is on screen, the SDK closes the widget right away. It records no "closed" event, because the consent is gone, and calls `onClosed()`, so that the app is not left waiting. The same happens when a device ID change without merge removes the consent (see User Consent).

The legacy rating widget APIs and the native star rating dialog require "star-rating" consent (see the Star Rating section under Legacy Features).

### Networking and Params

**1. Fetch widget list**

Immediate request (not queued). Returns the list of available feedback widgets for the current device ID.

```text
curl --request POST \
  --url 'https://YOUR_SERVER/o/sdk' \
  --data 'method=feedback'
```

The response:

```text
{
  "result": [
    { "_id": "614871419f030e44be07d82f", "type": "nps", "name": "Checkout NPS", "tg": ["checkout"], "wv": "1" },
    { "_id": "600e9e0b563e89201631633e", "type": "survey", "name": "Onboarding", "tg": [], "wv": null }
  ]
}
```

**2. Fetch widget data**

Immediate POST request (not queued). The shown=1 parameter causes the server to count this as a widget impression.

```text
# type is one of: nps, survey, rating
curl --request POST \
  --url 'https://YOUR_SERVER/o/surveys/{type}/widget' \
  --data 'widget_id=WIDGET_ID' \
  --data 'shown=1' \
  --data 'app_version=APP_VERSION' \
  --data 'platform=PLATFORM'
```

**3. Widget WebView URL**

Not a network request per se — this URL is loaded in a WebView to display the widget.

```text
https://YOUR_SERVER/feedback/{nps|survey|rating}?widget_id=WIDGET_ID&device_id=DEVICE_ID&app_key=APP_KEY&sdk_version=SDK_VERSION&sdk_name=SDK_NAME&app_version=APP_VERSION&platform=PLATFORM&custom={"tc":1}&th=dark
```

**4. Report widget result**

Reported as an event via the standard /i endpoint. The event key depends on the widget type: [CLY]_nps, [CLY]_survey, or [CLY]_star_rating. The event is force-flushed from the queue immediately. `rating` is sent as a number, because the server adds NPS ratings into the score totals.

```text
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data-urlencode 'events=[{"key":"[CLY]_nps","count":1,"segmentation":{"widget_id":"WID","platform":"PLATFORM","app_version":"VERSION","rating":8,"comment":"Great"}}]'
```

### Storage

Feedback widget lists and data are NOT cached. They are fetched fresh from the server every time getAvailableFeedbackWidgets or getFeedbackWidgetData is called. There is no persistent storage for feedback widget state.

Legacy star rating preferences are persisted separately (see the Star Rating section under Legacy Features).
