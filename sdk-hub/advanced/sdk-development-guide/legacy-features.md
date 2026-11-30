---
title: "SDK Development Guide > Legacy Features"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../sdk-development-guide.md
---

## Legacy Features

This section keeps earlier APIs for the SDKs that still offer them. New SDKs implement the current APIs instead: User Feedback for ratings, and Remote Config.

### Star Rating (Legacy)

The legacy star rating and rating widget APIs predate the unified feedback widget system. They are retained for backward compatibility but new integrations should prefer the feedback widget API in the User Feedback section.

#### Exposed Methods

**Config Methods**

```text
CountlyConfig.setStarRatingSessionLimit(limit: int)
CountlyConfig.setStarRatingCallback(callback: StarRatingCallback)
CountlyConfig.setStarRatingTextTitle(title: String)
CountlyConfig.setStarRatingTextMessage(message: String)
CountlyConfig.setStarRatingTextDismiss(text: String)
CountlyConfig.setIfStarRatingDialogIsCancellable(isCancellable: boolean)
CountlyConfig.setIfStarRatingShownAutomatically(isShown: boolean)
CountlyConfig.setStarRatingDisableAskingForEachAppVersion(isDisabled: boolean)
```

**Instance Methods**

```text
CountlyInstance.recordRatingWidgetWithID(widgetId: String, rating: int, email: String, comment: String, userCanBeContacted: boolean)
CountlyInstance.presentRatingWidgetWithID(widgetId: String, closeButtonText: String, callback: FeedbackRatingCallback)
CountlyInstance.showStarRating(callback: StarRatingCallback)
```

#### General Information

The legacy star rating is a native 1-to-5 dialog that can be shown manually via `showStarRating` or automatically when the session count reaches a configured threshold (`setStarRatingSessionLimit`, 5 sessions by default). The threshold is tracked per app version by default (configurable to once per app lifetime via `setStarRatingDisableAskingForEachAppVersion`).

The legacy rating widget methods (`recordRatingWidgetWithID`, `presentRatingWidgetWithID`) interact with server-created rating widgets using the older `/o/feedback/widget` API. The `presentRatingWidgetWithID` method checks device type targeting (phone/tablet/desktop) before display.

#### Implementation Details

For instance method **recordRatingWidgetWithID**

```text
CountlyInstance.recordRatingWidgetWithID(widgetId: String, rating: int, email: String, comment: String, userCanBeContacted: boolean)
```

**Validation**

- widgetId must be a non-empty string (reject otherwise).
- rating must be a whole number from 1 to 5; otherwise the call is ignored with a warning. The SDK never moves a rating into the range.

**Logic:** Records an event with key "[CLY]_star_rating" and the following segmentation:

- widget_id: provided widget ID
- rating: the given rating
- contactMe: userCanBeContacted value
- email: provided email
- comment: provided comment
- platform: current SDK platform
- app_version: current app version

For instance method **presentRatingWidgetWithID**

```text
CountlyInstance.presentRatingWidgetWithID(widgetId: String, closeButtonText: String, callback: FeedbackRatingCallback)
```

**Logic**

1. Fetches the widget configuration from /o/feedback/widget, with widget_id and the base request parameters in the body.
2. Checks the widget's device type targeting (phone, tablet, desktop) against the current device. If the current device type is not in the target list, the widget is not shown.
3. If targeting passes, displays the widget in a WebView with the provided closeButtonText for the native close button.
4. Calls the callback on completion or error.

For instance method **showStarRating**

```text
CountlyInstance.showStarRating(callback: StarRatingCallback)
```

**Logic:** Displays a native 1-to-5 star rating dialog. The dialog title, message, and dismiss button text are configurable via CountlyConfig (each platform has its own default texts, for example the message "How would you rate the app?"). If the user selects a rating:

- Records an event with key "[CLY]_star_rating" and segmentation: platform, app_version, rating (1-5).
- Calls the callback with the selected rating.

If the user dismisses without rating, no event is recorded.

#### Consent

All legacy star rating and rating widget operations require **"star-rating" consent**:

- `recordRatingWidgetWithID`
- `presentRatingWidgetWithID`
- `showStarRating`
- Automatic star rating display on session count threshold

#### Networking and Params

**Legacy rating widget config**

Fetches the rating widget configuration to check device type targeting before display.

```text
curl --request POST \
  --url 'https://YOUR_SERVER/o/feedback/widget' \
  --data 'widget_id=WIDGET_ID'
```

#### Storage

Star rating preferences are persisted locally using platform-specific storage (e.g., SharedPreferences on Android, localStorage on Web). The following values are stored:

- Session count for automatic display threshold tracking
- Whether the star rating has been shown for the current app version
- The app version for which the star rating was last shown
- Custom dialog text (title, message, dismiss button text)

### Remote Config (Legacy)

First off, interaction with the Countly Server for the Remote Config feature should be done after you have checked the available API information. The [Remote Config API documentation](https://api.count.ly/api/remote-config/o-sdk-fetch) for legacy remote config API includes information about an earlier implementation. This legacy API uses 'method=fetch_remote_config' in the request while fetching the remote config object *and* enrolling the user to A/B testing automatically.

The latest API, on the other hand, fetches the remote config object while giving us the ability to enroll the user in the A/B testing or not. This can be done by utilizing 'method=rc' and 'oi=1'(opting in/enrolling the user) or 'oi=0'(opting out/not enrolling the user) in the request.

There is also another API that is used for enrolling the user to A/B testing for the selected remote config keys without fetching the remote config object. This can be done by using the 'method=ab' in your request.

Their usage can be seen below. Like every request, they are sent as POST to `/o/sdk`, with these parameters in the body (see Using GET or POST):

```text
// legacy API
method=fetch_remote_config, metrics, app_key, device_id, ... (optional: keys, omit_keys)

// latest API for remote config
method=rc, metrics, app_key, device_id, ... (optional: keys, omit_keys, oi)

// enrolling users
method=ab, keys, app_key, device_id, ...
```

There are 2 init time config flags associated with these APIs: *rcAutoOptinAb* (true by default) and *useExplicitRcApi* (false by default). These flags enable users to change between APIs and control the A/B testing enrolling process. *useExplicitRcApi* lets the user use the latest API if it is set to true. *rcAutoOptinAb* decides if auto enrolling (oi=1) must be on (oi=1) or not (oi=0) when using the latest API. Setting it to false should automatically trigger the usage of the latest API and should log a warning to the user.

#### Automatic Fetch

The Remote Config feature allows app developers to change the behavior and appearance of their applications at any time by creating or updating custom key-value pairs on the Countly Server.

There should be a flag upon initial config to enable the automatic fetching of the remote config upon SDK start. If this flag is set, the SDK will automatically fetch the remote config from the server and store it locally. A locally stored remote config should reflect the server response as is, overwriting any existing remote config. No merging or partial updating. Automatic fetching is performed at SDK start and after a device ID change (see Device ID Change below), not with every begin session. There should also be a callback on the initial config to inform the developer about the results of automatic fetching the remote config.

e.g. `config.enableRemoteConfig = true;`

#### Manual Fetch

There should be a method/function to fetch the remote config manually anytime the developer would like. Just like with automatic fetch, this method will fetch the remote config from the server and store it locally. A locally stored remote config should reflect the server response as is, overwriting any existing remote config. No merging or partial updating. This method should take a callback argument to inform the developer about the results of manually fetching the remote config. Callback on initial config should not be affected by manual fetchings, as it is for automatic fetchings only.

e.g. `updateRemoteConfig(callback(){ })`

#### Getting Values

There should be a method to get remote config values for a given key. It will return the value for a given key. If the key does not exist, or the remote config has yet to be fetched, this method should return nil or null or however the platform handles the absence of values. If the server is not reachable, this method should return the last fetched and locally stored value if available.

e.g. `remoteConfigValueForKey(key)`

#### Keys and Omit Keys

There should be 2 additional methods for manual fetching: one for specifying which keys will be updated and one for specifying which keys will be ignored.

These methods should take an array of keys as an argument, in addition to callbacks, and send requests with `keys` or `omit_keys` parameter. For the result of these requests, only the keys in the response should be updated in local storage, not a complete overwrite as with an automatic or standard manual fetch.

e.g. `updateRemoteConfigForKeysOnly(keys, callback(){ })` e.g. `updateRemoteConfigExceptKeys(keys, callback(){ })`

Example case: Local storage reflecting server as is (after an automatic or manual fetch):

```text
{
  "a": "x",
  "b": "y",
  "c": "z",
}
```

Calling update for specified keys only:

```text
updateRemoteConfigForKeysOnly(["a"], callback(){ });
```

Response:

```text
{
  "a": "xx",
}
```

Local storage:

```text
{
  "a": "xx",
  "b": "y",
  "c": "z",
}
```

#### A/B Testing

There should be a call to enroll users in the A/B testing without triggering any other action. This call should be named something similar to *enrollUserToAb* and should have one parameter named *keys*. This parameter should be an array of string key values. If an empty array or no value at all is provided the function should be terminated and should log a warning. Else the *keys* should be stringified and added to the request as 'keys=stringified_values_here'. The response can be parsed and put out as a log. If all is good the response's result field should return something like "Successfully enrolled the user to given keys".

#### Consents

In case where the `consentRequired` flag is set upon initial config, remote config actions should only be executed if the "remote-config" consent is given. Additionally, if `metrics` consent is given, the remote config requests will have `metrics` info, as described in Remote Config and Device Metrics.

#### Device ID Change

After a device ID change, the locally stored remote config should be cleaned, and an automatic fetch should be performed if enabled upon initial config. The legacy calls share the stored values with the current API, so value caching and the wait after a change with merge apply as described in Remote Config.

#### Salt

Remote config requests need to include the checksum if enabled upon initial config. The checksum is calculated as for all other requests (see Security and Privacy).
