---
title: "Flutter (24.7) > User Feedback"
id: 17099868201628
url: https://support.countly.com/hc/en-us/articles/17099868201628-Flutter-24-7
section: "SDK Archive"
edited_at: 2026-11-03T19:15:37Z
page: ../flutter-24-7.md
---

## User Feedback

There are two ways to receive user feedback: the Star Rating Dialog and the Feedback Widgets (Survey, NPS, Rating).

The Star Rating Dialog allows users to give feedback as a rating from 1 to 5. Feedback Widgets allow for even more textual feedback from users.

### Star Rating Dialog

Star Rating Dialog provides a dialog for getting user's feedback about the application. It contains a title, a simple message explaining what it is for, a 1-to-5 star meter for getting users' ratings, and a dismiss button in case the user does not want to give a rating.

This star-rating has nothing to do with Google Play Store ratings and reviews. It is just for getting brief feedback from users, to be displayed on the Countly dashboard. If the user dismisses star rating dialog without giving a rating, the event will not be recorded.

```dart
Countly.askForStarRating();
```

The star-rating dialog's title, message, and dismiss button text may be customized through the following functions:

```dart
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setStarRatingTextTitle("Custom title"); // Only available for Android
config.setStarRatingTextMessage("Custom message");
config.setStarRatingTextDismiss("Custom message"); // Only available for Android
```

### Feedback Widget

> [!NOTE]
> Feedback Widgets is a [Countly Enterprise](https://countly.com/enterprise) plugin.

It is possible to display 3 kinds of feedback widgets: [NPS](https://support.count.ly/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-#h_01HAY62C2QB9K7CRDJ90DSDM0D) (Countly 26.01 and earlier) [NPS](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later), [Survey](https://support.count.ly/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-#h_01HAY62C2Q965ZDAK31TJ6QDRY) (Countly 26.01 and earlier) [Survey](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later) and [Rating](https://support.count.ly/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-#h_01HAY62C2R4S05V7WJC5DEVM0N) (Countly 26.01 and earlier) [Rating](https://support.countly.com/hc/en-us/articles/30535855337756) (Countly 27.0 and later). All widgets are shown as webviews and should be approached using the same methods.

For more detailed information about Feedback Widgets, you can refer to [here](https://support.countly.com/hc/en-us/articles/4652903481753-Feedback-Overview) (Countly 26.01 and earlier) [here](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later).

> [!WARNING]
> Before any feedback widget can be shown, you need to create them in your Countly dashboard.

When the widgets are created, you need to use 2 calls in your SDK: one to get all available widgets for a user and another to display a chosen widget.

To get your available widget list, use the call below.

```dart
FeedbackWidgetsResponse feedbackWidgetsResponse = await Countly.getAvailableFeedbackWidgets() ;
```

From the callback you would get `FeedbackWidgetsResponse` object which contains the list of all available widgets that apply to the current device id.

The objects in the returned list look like this:

```dart
class CountlyPresentableFeedback {
  public String widgetId;
  public String type;
  public String name;
}
```

To determine what kind of widget that is, check the "type" value.

Potential 'type' values are:

```
FeedbackWidgetType {survey, nps, rating}
```

Then use the widget type and description (which is the same as provided in the Dashboard) to decide which widget to show.

After you have decided which widget you want to display, call the function below.

You would then use the widget type and description (which is the same as provided in the dashboard) to decide which widget to show.

After you have decided which widget you want to display, you would provide that object to the following function:

```dart
await Countly.presentFeedbackWidget(widgets.first, 'Close', widgetShown: () {
  print('Widget Appeared');
}, widgetClosed: () {
  print('Widget Dismissed');
});
```

`widgetShown` and `widgetClosed` are optional callbacks, you can pass these callbacks if you want to perform some actions when widget appear or dismiss.

#### Manual Reporting

There might be some use-cases where you might to use the native UI or a custom UI you have created instead of our webview solution. In those cases you would have to request all the widget related information and then report the result manually.

For a sample integration, have a look at our sample app in the repo.

First you would need to retrieve the available widget list with the previously mentioned `getAvailableFeedbackWidgets` call. After that you would have a list of possible `CountlyPresentableFeedback` objects. You would pick the one widget you would want to display.

Having the `CountlyPresentableFeedback` object of the widget you would want to display, you could use the '`getFeedbackWidgetData`' method to retrieve the widget information with an optional 'onFinished' callback. In case you want to use with callback then you can call '`getFeedbackWidgetData`' in this way:

```dart
Countly.getFeedbackWidgetData(chosenWidget, onFinished: (retrievedWidgetData, error) {
  if (error == null) {
  }
});
```

If you want to use it without a callback then you can call '`getFeedbackWidgetData`' in this way:

```dart
List result = await Countly.getFeedbackWidgetData(chosenWidget);
String? error = result[1];
if (error == null) {
  Map<String, dynamic> retrievedWidgetData = result[0];
}
```

`retrievedWidgetData` would contain a Map with all of the required information to present the widget yourself.

After you have collected the required information from your users, you would package the responses into a `Map<String, Object>` and then use it, the widgetInformation and the widgetData to report the feedback result with the following call:

```dart
//this contains the reported results
Map<String, Object> reportedResult = {};

//
// You would fill out the results here. That step is not displayed in this sample
//

//report the results to the SDK
Countly.reportFeedbackWidgetManually(chosenWidget, retrievedWidgetData , reportedResult);
```

If the user would have closed the widget, you would report that by passing a "null" reportedResult.

For more information regarding how to structure the reported result, you would look [here](https://support.count.ly/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts).

### Consent

If consents are enabled, to use Feedback Widgets, you have to provide the 'feedback' consent and to use Star Rating Dialog you have to provide the 'starRating' consent for these features to work.
