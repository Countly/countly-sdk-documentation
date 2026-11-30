---
title: "React Native (Bridge) (24.4.X) > User Feedback"
id: 18117888262044
url: https://support.countly.com/hc/en-us/articles/18117888262044-React-Native-Bridge-24-4-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:36Z
page: ../react-native-bridge-24-4-x.md
---

## User Feedback

There are several ways to receive user feedback: the Star Rating Dialog and the Feedback Widgets (Survey, NPS, Rating).

Star Rating Dialog allows users to give feedback by rating it from 1 to 5. Feedback Widgets (Survey, NPS, Rating) allow for even more textual feedback from users.

### Star Rating Dialog

The Star-rating integration provides a dialog for getting user feedback about an application. It contains a title, a simple message explaining its purpose, a 1 through 5-star meter for getting users' ratings, and a dismiss button in case the user does not want to give a rating.

This star rating has nothing to do with Google Play Store ratings and reviews. It is simply for getting brief user feedback to be displayed on the Countly dashboard. If the user dismisses the star-rating dialog without giving a rating, the event will not be recorded.

```javascript
Countly.showStarRating();
```

The star-rating dialog's title, message, and dismiss button text may be customized through the `setStarRatingDialogTexts` method.

```javascript
const countlyConfig = new CountlyConfig("https://try.count.ly", "YOUR_APP_KEY");
// ...
countlyConfig.setStarRatingDialogTexts("Custom title", "Custom message", "Custom dismiss button text");
// Set dialog texts
await Countly.initWithConfig(countlyConfig); // Initialize the countly SDK with config.
```

### Feedback Widget

> [!NOTE]
> Feedback Widgets is a [Countly Enterprise](https://countly.com/enterprise) plugin.

It is possible to display 3 kinds of Feedback widgets: [NPS](https://support.count.ly/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-#h_01HAY62C2QB9K7CRDJ90DSDM0D) (Countly 26.01 and earlier) [NPS](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later), [Surveys](https://support.count.ly/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-#h_01HAY62C2Q965ZDAK31TJ6QDRY) (Countly 26.01 and earlier) [Surveys](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later) and [Rating](https://support.count.ly/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-#h_01HAY62C2R4S05V7WJC5DEVM0N) (Countly 26.01 and earlier) [Rating](https://support.countly.com/hc/en-us/articles/30535855337756) (Countly 27.0 and later). All widgets are shown as webviews, and the same methods are used to present them.

For more detailed information about Feedback Widgets, you can refer to [here](https://support.countly.com/hc/en-us/articles/4652903481753-Feedback-Overview) (Countly 26.01 and earlier) [here](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later).

> [!WARNING]
> Before any feedback widget can be shown, you need to create them in your Countly dashboard.

When the widgets are created, you need to use 2 calls in your SDK to show them: one to get all available widgets for a user and another to display a chosen widget.

To get your available widget list, use the call below.

```javascript
Countly.feedback.getAvailableFeedbackWidgets(function(retrivedWidgets, error){
 if (error != null) {
  console.log("Error : " + error);
 }
 else {
  console.log(retrivedWidgets.length)
 }
});
```

From the callback, get the list of all available widgets that apply to the current device ID.

The objects in the returned list look like this:

```json
{ 
  "id"   : "WIDGET_ID",
  "type" : "WIDGET_TYPE",
  "name" : "WIDGET_NAME",
  "tag"  : "WIDGET_TAG"
}
```

To determine what kind of widget that is, check the "type" value. The potential values are `survey`, `nps` and `rating`.

Then use the widget type and description (which is the same as provided in the Dashboard) to decide which widget to show.

After you have decided which widget you want to display, call the function below.

```javascript
Countly.feedback.presentFeedbackWidget(RETRIEVED_WIDGET_OBJECT, "CLOSE_BUTTON_TEXT", function() {
  console.log("Widgetshown");
},
function() {
  console.log("Widgetclosed");
})
```

#### Manual Reporting

If you have a custom UI where you collect user feedback or you already have some feedback data in your system you can report that information to specific feedback widgets that you have created in your dashboard through the SDK manually.

This process consists of three steps:

- Retrieving the list of available widgets and picking one. This is the same initial step while using the feedback widgets and reuses the same call to retrieve them.
- Download widget data from the server (here you would use a widget you pick at step one).
- Report the feedback result (for that single widget according to the data from the previous step).

To get your available widget list, use the call below.

```javascript
// with callback
Countly.feedback.getAvailableFeedbackWidgets(function(retrivedWidgets, error){
  if (error != null) {
    console.log("Error : " + error);
  }
  else {
    console.log(retrivedWidgets)
  }
});

//OR async
Object response = await Countly.feedback.getAvailableFeedbackWidgets();
if (!response.error) {
  // pick a widget from response.data array
  const widgetInfo = response.data[0];
}
```

To download the widget data use:

```javascript
// with callback
Countly.feedback.getFeedbackWidgetData(widget,function(retrivedWidgetData, error){
  if (error != null) {
    console.log("Error : " + error);
  }
  else {
    console.log(retrivedWidgetData)
  }
});

//OR async
Object response = await Countly.feedback.getFeedbackWidgetData(widget);
if (!response.error) {
// check the response.data Object to learn what is needed to be reported
  const widgetData = response.data;
}
```

Then after these two steps you would need to create a widgetResult Object and pass it to the function below with the other information you have gathered so far. You can check [this](https://support.count.ly/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HABT18WT0D08H8DR2BAD77T2) in-depth guide to learn how to form this object:

```javascript
Countly.feedback.reportFeedbackWidgetManually(widgetInfo, widgetData, widgetResult);
```
