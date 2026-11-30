---
title: "Android (22.06) > User Feedback"
id: 15806696414745
url: https://support.countly.com/hc/en-us/articles/15806696414745-Android-22-06
section: "SDK Archive"
edited_at: 2026-07-01T20:27:54Z
page: ../android-22-06.md
---

## User Feedback

There are a couple ways of receiving feedback from your users: star-rating dialog, the rating widget and the feedback widgets (survey, nps).

Star-rating dialog allows users to give feedback as a rating from 1 to 5. The rating widget allows users to rate using the same 1 to 5 rating system as well as leave a text comment. Feedback widgets (survey, nps) allow for even more textual feedback from users.

### Ratings

#### Star Rating Dialog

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
Countly.sharedInstance().ratings().setIfStarRatingShownAutomatically(true);

//disable automatic star rating
Countly.sharedInstance().ratings().setIfStarRatingShownAutomatically(false);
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
StarRatingCallback callback = new StarRatingCallback() {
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

#### Rating Widget

The rating widget shows a server configured widget to your user devices.

![003.png](https://support.countly.com/hc/article_attachments/27563985046428)

It's possible to configure any of the shown text fields and replace them with a custom string of your choice.

In addition to a 1 to 5 rating, users may also leave a text comment along with an email, should the user desire to be contacted by the app developer.

Trying to show the rating widget is a single call, but, in reality, it’s a two-step process. Before it is displayed, the SDK attempts to contact the server to receive more information regarding the dialog. Therefore, a network connection is needed.

You may try to show the widget after you have initialized the SDK. To do so, you will first need to receive the widget ID from your server:

![004.png](https://support.countly.com/hc/article_attachments/27563968254108)

Using the widget ID, you may call the function to show the widget popup:

```java
String widgetId = "xxxxx";
String closeButtonText = "Close";
Countly.sharedInstance().ratings().showFeedbackPopup(widgetId, closeButtonText, activity, new FeedbackRatingCallback() {
  @Override
  public void callback(String error) {
    if(error != null){
      Toast.makeText(activity, "Encountered error while showing raging widget dialog: [" + error + "]", Toast.LENGTH_LONG).show();
    }
  }
});
```

#### Manual Rating Reporting

You may want to display your own custom UI to query users about the information in the rating widget. In case you do that, you would then report that rating result manually. To do that you would use the following call:

```java
String widgetId = "5f15c01425f83c169c33cb65";
int rating = 3;
String email = "foo@bar.garr";
String comment = "Ragnaros should watch out";
Boolean userCanBeContacted = true;
Countly.sharedInstance().ratings().recordManualRating(widgetId, rating, email, comment, userCanBeContacted);
```

### Feedback Widget

It is possible to display 2 kinds of feedback widgets: [nps](https://support.count.ly/hc/en-us/articles/900003407386-NPS-Net-Promoter-Score-) and [survey.](https://support.count.ly/hc/en-us/articles/900004337763-Surveys) Both widgets are shown as webviews.

They both use the same code mechanisms.

Before any feedback widgets can be shown, you need to create them in your countly dashboard.

When the widgets are created, you need to use 2 calls in your SDK: one to get all currently available widgets for this user and the second to display a chosen widget.

To get your available widget list, you would use:

```java
Countly.sharedInstance().feedback().getAvailableFeedbackWidgets(new RetrieveFeedbackWidgets() {
    @Override public void onFinished(List<CountlyFeedbackWidget> retrievedWidgets, String error) {

    }
});
```

From the callback you would get the list of all available widgets that apply to the current device id.

The objects in the returned list look like this:

```java
class CountlyFeedbackWidget {
    public String widgetId;
    public FeedbackWidgetType type;
    public String name;
}
```

To determine what kind of widget that is, you would check the "type" value. The potential values are:

```java
FeedbackWidgetType {survey, nps}
```

You would then use the widget type and description (which is the same as provided in the dashboard) to decide which widget to show.

After you have decided which widget you want to display, you would provide that object to the following function:

```java
Countly.sharedInstance().feedback().presentFeedbackWidget(chosenWidget, context, "Close", new FeedbackCallback() {
    @Override public void onFinished(String error) {

    }
});
```

#### Manual Reporting

There might be some usecases where you might to use the native UI or a custom UI you have created instead of our webview solution. In those cases you would have to request all the widget related information and then report the result manually.

For a sample integration, have a look at our sample app in the repo.

First you would need to retrieve the available widget list with the previously mentioned `getAvailableFeedbackWidgets` call. After that you would have a list of possible `CountlyFeedbackWidget` objects. You would pick the one widget you would want to display.

Having the `CountlyFeedbackWidget` object of the widget you would want to display, you would use the following call to retrieve the widget information:

```java
Countly.sharedInstance().feedback().getFeedbackWidgetData(chosenWidget, new RetrieveFeedbackWidgetData() {
    @Override public void onFinished(JSONObject retrievedWidgetData, String error) {

    }
}
```

`retrievedWidgetData` would contain a JSON with all of the required information to present the widget yourself.

After you have collected the required information from your users, you would package the responses into a `Map\<String, Object>` and then use it, the widgetInformation and the widgetData to report the feedback result with the following call:

```java
//this contains the reported results
Map<String, Object> reportedResult = new HashMap<>();

//
// You would fill out the results here. That step is not displayed in this sample
//

//report the results to the SDK
Countly.sharedInstance().feedback().reportFeedbackWidgetManually(widgetToReport, retrievedWidgetData, reportedResult);
```

If the user would have closed the widget, you would report that by passaing a "null" reportedResult.

For more information regarding the returned data structure and how to structure the response, you would look [here](https://support.count.ly/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts).
