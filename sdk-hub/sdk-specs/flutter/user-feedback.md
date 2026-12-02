---
title: "Flutter > User Feedback"
id: 360037944212
url: https://support.countly.com/hc/en-us/articles/360037944212-Flutter
section: "SDK Specs"
edited_at: 2026-12-02T01:37:51Z
page: ../flutter.md
---

## User Feedback

There are two ways to receive user feedback: the Star Rating Dialog and the Feedback Widgets (Survey, NPS, Rating).

The Star Rating Dialog allows users to give feedback as a rating from 1 to 5. Feedback Widgets allow for even more textual feedback from users.

### Star Rating Dialog

> [!NOTE]
> **Platform Info**
> This feature is not supported in the Web platform.

Star Rating Dialog provides a dialog for getting user's feedback about the application. It contains a title, a simple message explaining what it is for, a 1-to-5 star meter for getting users' ratings, and a dismiss button in case the user does not want to give a rating.

This star-rating has nothing to do with Google Play Store ratings and reviews. It is just for getting brief feedback from users, to be displayed on the Countly dashboard. If the user dismisses star rating dialog without giving a rating, the event will not be recorded.

```java
Countly.askForStarRating();
```

The star-rating dialog's title, message, and dismiss button text may be customized through the following functions:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setStarRatingTextTitle("Custom title"); // Only available for Android
config.setStarRatingTextMessage("Custom message");
config.setStarRatingTextDismiss("Custom message"); // Only available for Android
```

### Feedback Widget

> [!NOTE]
> Feedback Widgets is a [Countly Enterprise](https://countly.com/enterprise) plugin.

It is possible to display 3 kinds of feedback widgets: [NPS](https://support.countly.com/hc/en-us/articles/4652903481753#h_01HAY62C2QB9K7CRDJ90DSDM0D) (Countly 26.01 and earlier) [NPS](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later), [Survey,](https://support.countly.com/hc/en-us/articles/4652903481753#h_01HAY62C2Q965ZDAK31TJ6QDRY) (Countly 26.01 and earlier) [Survey,](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later) and [Rating](https://support.countly.com/hc/en-us/articles/4652903481753#h_01HAY62C2R4S05V7WJC5DEVM0N) (Countly 26.01 and earlier) [Rating](https://support.countly.com/hc/en-us/articles/30535855337756) (Countly 27.0 and later).

For more detailed information about Feedback Widgets, you can refer to [here](https://support.countly.com/hc/en-us/articles/4652903481753) (Countly 26.01 and earlier) [here](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later).

> [!WARNING]
> Before any feedback widget can be shown, you need to create them in your Countly dashboard.

After you have created widgets on your dashboard, you can reach the methods to show them from the feedback interface of your Countly instance:

```java
Countly.instance.feedback
```

You can display a random active widget for the widget type you want with one of these methods:

```java
.presentNPS([String? nameIDorTag, FeedbackCallback? feedbackCallback])
.presentRating([String? nameIDorTag, FeedbackCallback? feedbackCallback])
.presentSurvey([String? nameIDorTag, FeedbackCallback? feedbackCallback])

// Example:
Countly.instance.feedback.presentSurvey();

// Example with show a specific widget according to its name, ID or one of its tags
Countly.instance.feedback.presentRating("/home-page");

// Example about need to know when the widget you are showing is closed
Countly.instance.feedback.presentNPS("MyNetPromoterScore", FeedbackCallback(
  onClosed: () {
    print('NPS closed');
  },
  onFinished: (String error) {
    if (error.isNotEmpty) {
      print('NPS could not be shown: $error');
    }
  },
));
```

The "feedbackCallback" parameter has two callbacks: "onClosed", which is called when the feedback widget is closed, and "onFinished", which is called with an error message when the widget cannot be shown. In iOS, and for some widgets in Android, "onFinished" is also called with an empty string when the widget is shown, so treat only a non-empty string as an error.

For more in-depth information on retrieving feedback widgets, understanding object structures, or presenting them yourself, please refer to the following [resource](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HABT18WTFWFNKVPJJ6G6DEM4).

#### Manual Reporting

There might be some use-cases where you might to use the native UI or a custom UI you have created instead of our webview solution. In those cases you would have to request all the widget related information and then report the result manually.

For a sample integration, have a look at our sample app in the repo.

First you would need to retrieve the available widget list with the `getAvailableFeedbackWidgets` call. After that you would have a list of possible `CountlyPresentableFeedback` objects. You would pick the one widget you would want to display.

```java
FeedbackWidgetsResponse response = await Countly.getAvailableFeedbackWidgets();
if (response.error == null && response.presentableFeedback.isNotEmpty) {
  CountlyPresentableFeedback chosenWidget = response.presentableFeedback.first;
}
```

Having the `CountlyPresentableFeedback` object of the widget you would want to display, you could use the '`getFeedbackWidgetData`' method to retrieve the widget information with an optional 'onFinished' callback. In case you want to use with callback then you can call '`getFeedbackWidgetData`' in this way:

```java
Countly.getFeedbackWidgetData(chosenWidget, onFinished: (retrievedWidgetData, error) {
  if (error == null) {
  }
});
```

If you want to use it without a callback then you can call '`getFeedbackWidgetData`' in this way:

```java
List result = await Countly.getFeedbackWidgetData(chosenWidget);
String? error = result[1];
if (error == null) {
  Map<String, dynamic> retrievedWidgetData = result[0];
}
```

`retrievedWidgetData` would contain a Map with all of the required information to present the widget yourself.

After you have collected the required information from your users, you would package the responses into a `Map<String, Object>` and then use it, the widgetInformation and the widgetData to report the feedback result with the following call:

```java
//this contains the reported results
Map<String, Object> reportedResult = {};

//
// You would fill out the results here. That step is not displayed in this sample
//

//report the results to the SDK
Countly.reportFeedbackWidgetManually(chosenWidget, retrievedWidgetData , reportedResult);
```

If the user would have closed the widget, you would report that by passing a "null" reportedResult.

For more information regarding how to structure the reported result, you would look [here](https://support.countly.com/hc/en-us/articles/9290669873305).

### Consent

If consents are enabled, to use Feedback Widgets, you have to provide the 'feedback' consent and to use Star Rating Dialog you have to provide the 'starRating' consent for these features to work. In iOS, giving or removing the 'starRating' consent also gives or removes the 'feedback' consent.
