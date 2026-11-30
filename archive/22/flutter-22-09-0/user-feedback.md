---
title: "Flutter (22.09.0) > User feedback"
id: 15911643081369
url: https://support.countly.com/hc/en-us/articles/15911643081369-Flutter-22-09-0
section: "SDK Archive"
edited_at: 2026-05-19T16:01:54Z
page: ../flutter-22-09-0.md
---

## User feedback

There are a couple ways of receiving feedback from your users: star-rating dialog, the rating widget and the feedback widgets (survey, nps).

Star-rating dialog allows users to give feedback as a rating from 1 to 5. The rating widget allows users to rate using the same 1 to 5 rating system as well as leave a text comment. Feedback widgets (survey, nps) allow for even more textual feedback from users.

### Ratings

#### Star Rating Dialog

Star rating integration provides a dialog for getting user's feedback about the application. It contains a title, simple message explaining what it is for, a 1-to-5 star meter for getting users rating and a dismiss button in case the user does not want to give a rating.

This star-rating has nothing to do with Google Play Store ratings and reviews. It is just for getting brief feedback from users, to be displayed on the Countly dashboard. If the user dismisses star rating dialog without giving a rating, the event will not be recorded.

```javascript
Countly.askForStarRating();
```

The star-rating dialog's title, message, and dismiss button text may be customized either through the following functions:

```javascript
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setStarRatingTextTitle("Custom title"); // Only available for Android
config.setStarRatingTextMessage("Custom message");
config.setStarRatingTextDismiss("Custom message"); // Only available for Android
```

#### Rating Widget

Feedback widget shows a server configured widget to your user devices.

![001.png](https://support.countly.com/hc/article_attachments/27569332675100)

It's possible to configure any of the shown text fields and replace them with a custom string of your choice.

In addition to a 1 to 5 rating, it is possible for users to leave a text comment and also leave an email in case the user would want some contact from the app developer.

Trying to show the rating widget is a single call, but underneath is a two-step process. Before it is shown, the SDK tries to contact the server to get more information about the dialog. Therefore a network connection to it is needed.

You can try to show the widget after you have initialized the SDK. To do that, you first have to get the widget ID from your server:

![002.png](https://support.countly.com/hc/article_attachments/27569354198812)

Using that you can call the function to show the widget popup:

```javascript
Countly.presentRatingWidgetWithID(RATING_WIDGET_ID, closeButtonText: "close", ratingWidgetCallback: (error) {
if(error != null) {
   print(error);
}
});
```

`closeButtonText` and `ratingWidgetCallback` are optional.

### Feedback Widget

It is possible to display 2 kinds of Surveys widgets: [NPS](https://support.count.ly/hc/en-us/articles/900003407386-NPS-Net-Promoter-Score-) and [Surveys](https://support.count.ly/hc/en-us/articles/900004337763-Surveys). Both widgets are shown as webviews and they both use the same code methods.

Before any Surveys widget can be shown, you need to create them in your Countly Dashboard.

When the widgets are created, you need to use 2 calls in your SDK: one to get all available widgets for a user and another to display a chosen widget.

To get your available widget list, use the call below.

```javascript
FeedbackWidgetsResponse feedbackWidgetsResponse = await Countly.getAvailableFeedbackWidgets() ;
```

From the callback you would get `FeedbackWidgetsResponse` object which contains the list of all available widgets that apply to the current device id.

The objects in the returned list look like this:

```javascript
class CountlyPresentableFeedback {
    public String widgetId;
    public String type;
    public String name;
}
```

To determine what kind of widget that is, check the "type" value. The potential values are `"survey"` and `"nps"`.

Then use the widget type and description (which is the same as provided in the Dashboard) to decide which widget to show.

After you have decided which widget you want to display, call the function below.

You would then use the widget type and description (which is the same as provided in the dashboard) to decide which widget to show.

After you have decided which widget you want to display, you would provide that object to the following function:

```javascript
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

Having the `CountlyPresentableFeedback` object of the widget you would want to display, you could use the '`getFeedbackWidgetData`' method to retrieve the widget information with an optional 'onFinished' callback.
In case you want to use with callback then you can call '`getFeedbackWidgetData`' in this way:

```javascript
Countly.getFeedbackWidgetData(chosenWidget, onFinished: (retrievedWidgetData, error) {
if (error == null) {
}
});
```

If you want to use it without a callback then you can call '`getFeedbackWidgetData`' in this way:

```javascript
List result = await Countly.getFeedbackWidgetData(chosenWidget) {
    error = result[1];
    if(error == null) {
       Map<String, dynamic> retrievedWidgetData = result[0];
    }
}
```

`retrievedWidgetData` would contain a Map with all of the required information to present the widget yourself.

After you have collected the required information from your users, you would package the responses into a `Map<String, Object>` and then use it, the widgetInformation and the widgetData to report the feedback result with the following call:

```javascript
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
