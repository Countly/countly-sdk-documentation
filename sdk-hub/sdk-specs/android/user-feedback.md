---
title: "Android > User Feedback"
id: 360037754031
url: https://support.countly.com/hc/en-us/articles/360037754031-Android
section: "SDK Specs"
edited_at: 2026-12-04T09:19:53Z
page: ../android.md
---

## User Feedback

There are several ways to receive user feedback: the Star Rating Dialog and the Feedback Widgets (Survey, NPS, Rating).

Star Rating Dialog allows users to give feedback by rating it from 1 to 5. Feedback Widgets (Survey, NPS, Rating) allow for even more textual feedback from users.

### Star Rating Dialog

Star-rating integration provides a dialog for receiving users’ feedback about the application. It contains a title, a simple message explaining its uses, a 1-to-5-star meter for receiving users’ ratings, and a dismiss button in case the user does not want to give a rating.

This star rating has nothing to do with the Google Play Store ratings and reviews. It is just for getting brief feedback from users to be displayed on the Countly dashboard. If the user dismisses the star-rating dialog without providing a rating, the event will not be recorded.

The star-rating dialog's title, message, and dismiss button text may be customized through the countly configuration.

```java
CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.setStarRatingSessionLimit(LIMIT);
config.setStarRatingCallback(new StarRatingCallback() {
    @Override public void onRate(int rating) {
        Log.i(Countly.TAG, "Rating: " + rating);
    }

    @Override public void onDismiss() {
        Log.i(Countly.TAG, "Rating dialog was dismissed");
    }
});
config.setStarRatingTextTitle("Custom title");
config.setStarRatingTextMessage("Custom message");
config.setStarRatingTextDismiss("Custom dismiss button text");

Countly.sharedInstance().init(config);
```

The star-rating dialog can be displayed in 2 ways:

- Manually by the developer
- Automatically, depending on the session count

In order to display the star-rating dialog manually, you must call the `ShowStarRating` function. Optionally, you may provide the callback functions. There is no limit on how many times the star-rating dialog may be displayed manually.

```java
//show the star rating without a callback
Countly.sharedInstance().ratings().showStarRating(activity, null);

//show the star rating with a callback
Countly.sharedInstance().ratings().showStarRating(activity, callback)
```

The star-rating dialog will be displayed automatically when an application's session count reaches the specified limit, i.e. once for each new version of the application. This session count limit may be specified upon initial configuration or through the `SetAutomaticStarRatingSessionLimit` function. The default limit is 5. Once the star-rating dialog has been displayed automatically, it will not be displayed again, unless a new app version comes along.

You will need to pass the activity context during init to show the automatic star-rating dialog.

```java
//set the rating limit through the configuration
int starRatingLimit = 5;
config.setStarRatingSessionLimit(starRatingLimit);
```

If you would like to enable the automatic star-rating function, use the `SetIfStarRatingShownAutomatically` function, it is disabled by default.

```java
//enable automatic star rating
config.setIfStarRatingShownAutomatically(true);

//disable automatic star rating
config.setIfStarRatingShownAutomatically(false);
```

If you would like to have the star rating shown only once per app's lifetime and not for each new version, use the `SetStarRatingDisableAskingForEachAppVersion` function.

```java
//disable star rating for each new version
config.setStarRatingDisableAskingForEachAppVersion(true);

//enable star rating for each new version
config.setStarRatingDisableAskingForEachAppVersion(false);
```

The star-rating callback provides functions for two events. `OnRate` is called when the user chooses a rating. `OnDismiss` is called when the user clicks the back button, clicks outside the dialog, or clicks the "Dismiss" button. The callback provided in the init function is only used when displaying the automatic star rating. Only the provided callback will be used for the manual star rating.

```java
StarRatingCallback callback = new StarRatingCallback() {
  @Override
  public void onRate(int rating) {
    //the user rated the app
  }

  @Override
  public void onDismiss() {
    //the star rating dialog was dismissed
  }
};
```

To read the session count that the automatic star rating has counted for the current app version, or the session limit, or to reset the count to 0:

```java
int sessionCount = Countly.sharedInstance().ratings().getCurrentVersionsSessionCount();
int sessionLimit = Countly.sharedInstance().ratings().getAutomaticStarRatingSessionLimit();

Countly.sharedInstance().ratings().clearAutomaticStarRatingSessionCount();
```

### Rating Widget

To show a rating widget that you created in Countly, pass its widget ID:

```java
Countly.sharedInstance().ratings().presentRatingWidgetWithID(widgetId, "Close", activity, new FeedbackRatingCallback() {
  @Override
  public void callback(String error) {
    if (error != null) {
      // the widget could not be shown
    }
  }
});
```

If you show your own rating UI instead, record the result for the widget manually:

```java
Countly.sharedInstance().ratings().recordRatingWidgetWithID(widgetId, 4, "user@example.com", "Great app", true);
```

The rating is a value from 1 to 5, and a value outside that range is recorded as 1 or 5. The e-mail and the comment can be `null`, and the last parameter tells whether the user agreed to be contacted. A `null` or empty widget ID throws an `IllegalStateException`.

### Feedback Widget

> [!NOTE]
> Feedback Widgets is a [Countly Enterprise](https://countly.com/enterprise) plugin.

> [!WARNING]
> If you want the SDK to never use a WebView, use the `ly.count.android:sdk-nw` artifact. That build keeps every WebView based interface disabled, so it does not display Feedback Widgets, and the configuration can not turn the behavior back on. Retrieving the list of available widgets and reporting results manually are still supported there, so you may present your own interface and report the results with the manual reporting methods described below.

It is possible to display 3 kinds of feedback widgets: [NPS](https://support.countly.com/hc/en-us/articles/4652903481753#h_01HAY62C2QB9K7CRDJ90DSDM0D) (Countly 26.01 and earlier) [NPS](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later), [Survey,](https://support.countly.com/hc/en-us/articles/4652903481753#h_01HAY62C2Q965ZDAK31TJ6QDRY) (Countly 26.01 and earlier) [Survey,](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later) and [Rating](https://support.countly.com/hc/en-us/articles/4652903481753#h_01HAY62C2R4S05V7WJC5DEVM0N) (Countly 26.01 and earlier) [Rating](https://support.countly.com/hc/en-us/articles/30535855337756) (Countly 27.0 and later).

For more detailed information about Feedback Widgets, you can refer to [here](https://support.countly.com/hc/en-us/articles/4652903481753) (Countly 26.01 and earlier) [here](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later).

> [!WARNING]
> Before any feedback widget can be shown, you need to create them in your Countly dashboard.

After you have created widgets on your dashboard, you can reach the methods to show them from the feedback interface of your Countly instance:

```java
Countly.sharedInstance().feedback()
```

You can display a random active widget for the widget type you want with one of these methods:

```java
.presentNPS(Context context)
.presentRating(Context context)
.presentSurvey(Context context)

// Example:
Countly.sharedInstance().feedback().presentNPS(this);
```

If you want to show a specific widget according to its name, ID or one of its tags then you can use these methods:

```java
.presentNPS(Context context, String nameIDorTag)
.presentRating(Context context, String nameIDorTag)
.presentSurvey(Context context, String nameIDorTag)

// Example:
Countly.sharedInstance().feedback().presentNPS(this, "/home-page");
```

If an empty nameIDorTag is provided it will show the first feedback widget by its type.

If you need to know when the widget you are showing is closed you can use these methods to provide a callback which will be called when the widget closes:

```java
.presentNPS(Context context, String nameIDorTag, FeedbackCallback devCallback)
.presentRating(Context context, String nameIDorTag, FeedbackCallback devCallback)
.presentSurvey(Context context, String nameIDorTag, FeedbackCallback devCallback)

// Example:
Countly.sharedInstance().feedback().presentNPS(this, "MyNetPromoterScore", new ModuleFeedback.FeedbackCallback() {
  @Override public void onClosed() {
    Toast.makeText(ActivityExampleFeedback.this, "The feedback widget was closed", Toast.LENGTH_LONG).show();
  }

  @Override public void onFinished(String error) {
    if (error != null) {
      Toast.makeText(ActivityExampleFeedback.this, "Encountered error while presenting the feedback widget: [" + error + "]", Toast.LENGTH_LONG).show();
    }
  }
});
```

The "devCallback" parameter has two callbacks: - "onClosed" which will be called when the feedback widget is closed - "onFinished" which will be called on some internal errors and it will direct the error via "error" parameter.

For more in-depth information on retrieving feedback widgets, understanding object structures, or presenting them yourself, please refer to the following [resource](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HABT18WTFWFNKVPJJ6G6DEM4).

To choose the widget yourself, retrieve the list of available widgets with `getAvailableFeedbackWidgets` and pass the one you want to `presentFeedbackWidget`:

```java
Countly.sharedInstance().feedback().getAvailableFeedbackWidgets(new ModuleFeedback.RetrieveFeedbackWidgets() {
  @Override
  public void onFinished(List<ModuleFeedback.CountlyFeedbackWidget> retrievedWidgets, String error) {
    if (error != null || retrievedWidgets.isEmpty()) {
      return;
    }

    ModuleFeedback.CountlyFeedbackWidget chosenWidget = retrievedWidgets.get(0);
    Countly.sharedInstance().feedback().presentFeedbackWidget(chosenWidget, context, new ModuleFeedback.FeedbackCallback() {
      @Override
      public void onClosed() {
        // the widget was closed
      }

      @Override
      public void onFinished(String error) {
        // "error" is null when there was no error
      }
    });
  }
});
```

#### Manual Reporting

There might be some cases where you might want to use the native UI or a custom UI you have created instead of our webview solution. At those times you would want to request all the information related to that widget and then report the result manually.

> [!NOTE]
> For a sample integration, have a look at our [sample app](https://github.com/Countly/countly-sdk-android/blob/master/app/src/main/java/ly/count/android/demo/ActivityExampleFeedback.java#L232) at our github repo.

Initial steps for manually reporing your widget results are same with the steps you take to display a rating widget. First you would need to retrieve the available widget list with the previously mentioned `getAvailableFeedbackWidgets` method. After that you would have a list of possible `CountlyFeedbackWidget` objects. You would pick the widget you want to display and pass that widget object to the function below as the first parameter. Secong paramater is a callback that would return the widget data as first parameter and the error as second:

```java
Countly.sharedInstance().feedback().getFeedbackWidgetData(chosenWidget, new RetrieveFeedbackWidgetData() {
  @Override 
  public void onFinished(JSONObject retrievedWidgetData, String error) {

  }
}
```

Here the retrievedWidgetData would yield to a JSON Object with all of the information you would need to present the widget by yourself.

> [!NOTE]
> For how this retrievedWidgetData would look like and in depth information on this topic please check our detailed article [here](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HABT18WT0D08H8DR2BAD77T2).

After you have collected the required information from your users with the help of the `retrievedWidgetData` you have recieved, you would then package the responses into a Map\<String, Object>, and then pass it (reportedResult) together with the widget object you picked from the retrieved widget list (widgetToReport) and the `retrievedWidgetData` to report the feedback result with the following call:

```java
//this contains the reported results
Map<String, Object> reportedResult = new HashMap<>();

//
// You would fill out the results here. That step is not displayed in this sample check the detailed documentation linked above
//

//report the results to the SDK
Countly.sharedInstance().feedback().reportFeedbackWidgetManually(widgetToReport, retrievedWidgetData, reportedResult);
```

If the user has closed the widget, you would report that by passing a "null" as the reported result.

### Consent

If consents are enabled, to use Feedback Widgets, you have to provide the 'feedback' and to use Star Rating Dialog you have to provide the 'starRating' consent for these features to work.
