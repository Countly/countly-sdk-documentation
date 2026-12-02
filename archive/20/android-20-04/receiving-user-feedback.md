---
title: "Android (20.04) > Receiving user feedback"
id: 900004313263
url: https://support.countly.com/hc/en-us/articles/900004313263-Android-20-04
section: "SDK Archive"
edited_at: 2026-12-01T10:10:32Z
page: ../android-20-04.md
---

## Receiving user feedback

There are two ways of receiving feedback from your users: star-rating dialog and the feedback widget.

Star-rating dialog allows users to give feedback as a rating from 1 to 5. The feedback widget allows users to rate using the same 1 to 5 rating system as well as leave a text comment.

### Feedback widget

The feedback widget shows a server configured widget to your user devices.

![](https://count.ly/images/guide/072bb00-t1.png)

It's possible to configure any of the shown text fields and replace them with a custom string of your choice.

In addition to a 1 to 5 rating, users may also leave a text comment along with an email, should the user desire to be contacted by the app developer.

Trying to show the rating widget is a single call, but, in reality, it’s a two-step process. Before it is displayed, the SDK attempts to contact the server to receive more information regarding the dialog. Therefore, a network connection is needed.

You may try to show the widget after you have initialized the SDK. To do so, you will first need to receive the widget ID from your server:

![](https://count.ly/images/guide/2dd58c6-t2.png)

Using the widget ID, you may call the function to show the widget popup:

```java
String widgetId = "xxxxx";
String closeButtonText = "Close";
Countly.sharedInstance().showFeedbackPopup(widgetId, closeButtonText, activity, new CountlyStarRating.FeedbackRatingCallback() {
  @Override
  public void callback(String error) {
    if(error != null){
      Toast.makeText(activity, "Encountered error while showing feedback dialog: [" + error + "]", Toast.LENGTH_LONG).show();
    }
  }
});
```

### Star-rating dialog

Star-rating integration provides a dialog for receiving users’ feedback about the application. It contains a title, a simple message explaining its uses, a 1-to-5-star meter for receiving users’ ratings, and a dismiss button in case the user does not want to give a rating.

This star rating has nothing to do with the Google Play Store ratings and reviews. It is just for getting brief feedback from users to be displayed on the Countly dashboard. If the user dismisses the star-rating dialog without providing a rating, the event will not be recorded.

The star-rating dialog's title, message, and dismiss button text may be customized either through the init function or the `SetStarRatingDialogTexts` function. If you don't want to override one of those values, set it to "null".

```java
//set it through the init function
Countly.sharedInstance().init(context, serverURL, appKey, deviceID, idMode, starRatingLimit, starRatingCallback, "Custom title", "Custom message", "Custom dismiss button text");

//Use the designated function:
Countly.sharedInstance().setStarRatingDialogTexts(context, "Custom title", "Custom message", "Custom dismiss button text");
```

The star-rating dialog can be displayed in 2 ways:

- Manually by the developer
- Automatically, depending on the session count

In order to display the star-rating dialog manually, you must call the `ShowStarRating` function. Optionally, you may provide the callback functions. There is no limit on how many times the star-rating dialog may be displayed manually.

```java
//show the star rating without a callback
Countly.sharedInstance().showStarRating(context, null);

//show the star rating with a callback
Countly.sharedInstance().showStarRating(context, callback)
```

The star-rating dialog will be displayed automatically when an application's session count reaches the specified limit, i.e. once for each new version of the application. This session count limit may be specified upon initial configuration or through the `SetAutomaticStarRatingSessionLimit` function. The default limit is 3. Once the star-rating dialog has been displayed automatically, it will not be displayed again, unless a new app version comes along.

You will need to pass the activity context during init in order to show the automatic star-rating dialog.

```java
//set the rating limit through the init function
int starRatingLimit = 5;
Countly.sharedInstance().init(context, serverURL, appKey, deviceID, idMode, starRatingLimit, starRatingCallback, starRatingTextTitle, starRatingTextMessage, starRatingTextDismiss);

//set it through the designated function
Countly.sharedInstance().starRatingLimit(context, 5);
```

If you would like to enable the automatic star-rating function, use the `SetIfStarRatingShownAutomatically` function, it is disabled by default.

```java
//enable automatic star rating
Countly.sharedInstance().setIfStarRatingShownAutomatically(true);

//disable automatic star rating
Countly.sharedInstance().setIfStarRatingShownAutomatically(false);
```

If you would like to have the star rating shown only once per app's lifetime and not for each new version, use the `SetStarRatingDisableAskingForEachAppVersion` function.

```java
//disable star rating for each new version
Countly.sharedInstance().setStarRatingDisableAskingForEachAppVersion(true);

//enable star rating for each new version
Countly.sharedInstance().setStarRatingDisableAskingForEachAppVersion(false);
```

The star-rating callback provides functions for two events. `OnRate` is called when the user chooses a rating. `OnDismiss` is called when the user clicks the back button, clicks outside the dialog, or clicks the "Dismiss" button. The callback provided in the init function is only used when displaying the automatic star rating. Only the provided callback will be used for the manual star rating.

```java
CountlyStarRating.RatingCallback callback = new CountlyStarRating.RatingCallback() {
    @Override
    public void OnRate(int rating) {
    	//the user rated the app
    }

    @Override
    public void OnDismiss() {
    	//the star rating dialog was dismissed
    }
};
```
