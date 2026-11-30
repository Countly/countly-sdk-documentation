---
title: "Xamarin (Android) > Getting user feedback"
id: 360037813691
url: https://support.countly.com/hc/en-us/articles/360037813691-Xamarin-Android
section: "SDK Archive"
edited_at: 2026-05-19T10:46:19Z
page: ../xamarin-android.md
---

## Getting user feedback

Star rating integration provides a dialog for getting user's feedback about the application. It contains a title, simple message explaining what it is for, a 1-to-5 star meter for getting users rating and a dismiss button in case the user does not want to give a rating.

This star-rating has nothing to do with Google Play Store ratings and reviews. It is just for getting a brief feedback from users, to be displayed on the Countly dashboard. If the user dismisses star rating dialog without giving a rating, the event will not be recorded.

Star-rating dialog's title, message and dismiss button text can be customized either through the init function or the `SetStarRatingDialogTexts` function. If you don't want to override one of those values, set it to "null".

```csharp
//set it through the init function
Countly.Init(Context, serverURL, appKey, deviceID, idMode, starRatingLimit, StarRatingCallback, "Custom title", "Custom message", "Custom dismiss button text");

//Use the designated function:
Countly.SharedInstance().SetStarRatingDialogTexts(Context, "Custom title", "Custom message", "Custom dismiss button text");
```

Star rating dialog can be displayed in 2 ways:

- Manually, by developer
- Automatically, depending on session count

In order to display the Star rating dialog manually, you must call the `ShowStarRating` function. Optionally, you can provide the callback functions. There is no limit on how many times star-rating dialog can be displayed manually.

```csharp
//show the star rating without a callback
Countly.SharedInstance().ShowStarRating(Context, null);

//show the star rating with a callback
Countly.SharedInstance().ShowStarRating(Context, Callback)
```

Star rating dialog will be displayed automatically when application's session count reaches the specified limit, once for each new version of the application. This session count limit can be specified on initial configuration or through the `SetAutomaticStarRatingSessionLimit` function. The default limit is 3. Once star rating dialog is displayed automatically, it will not be displayed again unless there is a new app version.

To show the automatic star rating dialog you need to pass the activity context during init.

```csharp
//set the rating limit through the init function
int starRatingLimit = 5;
Countly.Init(Context, serverURL, appKey, deviceID, IdMode, StarRatingLimit, StarRatingCallback, StarRatingTextTitle, StarRatingTextMessage, StarRatingTextDismiss);

//set it through the designated function
Countly.SharedInstance().StarRatingLimit(Context, 5);
```

If you want to enable the automatic star rating functionality, use `SetIfStarRatingShownAutomatically` function. It is disabled by default.

```csharp
//enable automatic star rating
Countly.SharedInstance().SetIfStarRatingShownAutomatically(true);

//disable automatic star rating
Countly.SharedInstance().SetIfStarRatingShownAutomatically(false);
```

If you want to have the star rating shown only once per app's lifetime and not for each new version, use the "SetStarRatingDisableAskingForEachAppVersion" function.

```csharp
//disable star rating for each new version
Countly.SharedInstance().SetStarRatingDisableAskingForEachAppVersion(true);

//enable star rating for each new version
Countly.SharedInstance().SetStarRatingDisableAskingForEachAppVersion(false);
```

The star rating callback provides functions for two events. `OnRate` is called when the user chooses a rating. OnDismiss is called when the user clicks the back button, clicks outside the dialogue or clicks the "Dismiss" button. The callback provided in the init function is used only when showing the automatic star rating. For the manual star rating, only the provided callback will be used.

Create a class which implements `CountlyStarRating.IRatingCallback`, implement the methods OnRating and OnDismiss as per need.

```csharp
public void OnRate(int rating) {
    	//the user rated the app
    }

        public void OnDismiss() {
    	//the star rating dialog was dismissed
    }
```

Take an instance of it in your Activity file.

```csharp
CountlyStarRating.RatingCallback callback = new CountlyStarRating.RatingCallback();
```
