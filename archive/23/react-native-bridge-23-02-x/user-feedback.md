---
title: "React Native (Bridge) (23.02.X) > User Feedback"
id: 23707508848025
url: https://support.countly.com/hc/en-us/articles/23707508848025-React-Native-Bridge-23-02-X
section: "SDK Archive"
edited_at: 2023-10-05T16:46:11Z
page: ../react-native-bridge-23-02-x.md
---

## User Feedback

There are a different ways of receiving feedback from your users: the Star-rating dialog, the Ratings widget, and the Surveys widgets (Surveys and NPS®).

The Star-rating dialog allows users to give feedback as a rating from 1 to 5. The Ratings widget allows users to rate using the same 1 to 5 emoji-based rating system as well as leave a text comment. The Surveys widgets (Surveys and NPS®) allow for even more targeted feedback from users.

### Ratings

#### Star Rating Dialog

The Star-rating integration provides a dialog for getting user feedback about an application. It contains a title, a simple message explaining its purpose, a 1 through 5-star meter for getting users rating, and a dismiss button in case the user does not want to give a rating.

This star rating has nothing to do with Google Play Store ratings and reviews. It is simply for getting brief feedback from your users to be displayed on the Countly dashboard. If the user dismisses the star-rating dialog without giving a rating, the event will not be recorded.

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

#### Rating Widget

The rating widget displays a server-configured widget to your user devices.

![002.png](https://support.countly.com/hc/article_attachments/23707534220569)

All the text fields in the example above can be configured and replaced with a custom string of your choice.

In addition to a 1 through 5 rating, it is possible for users to leave a text comment and an email, should the user like to be contacted by the app developer.

Showing the rating widget in a single call involves a two-set process: before it is shown, the SDK tries to contact the server to get more information about the dialog. Therefore, a network connection to it is needed.

To display the widget after initializing the SDK, you will first need to get the widget ID from your server, as shown below.

![003.png](https://support.countly.com/hc/article_attachments/23707472464921)

Then, call the function to show the widget popup using the widget ID below.

```javascript
Countly.presentRatingWidgetWithID("WidgetId", "Button Text", function(error){
if (error != null) {
  console.log(error);
}
});
```

### Feedback Widget

It is possible to display 2 kinds of Surveys widgets: [NPS](https://support.count.ly/hc/en-us/articles/900003407386-NPS-Net-Promoter-Score-) and [Surveys](https://support.count.ly/hc/en-us/articles/900004337763-Surveys). Both widgets are shown as webviews and they both use the same code methods.

Before any Surveys widget can be shown, you need to create them in your Countly Dashboard.

When the widgets are created, you need to use 2 calls in your SDK: one to get all available widgets for a user and another to display, a chosen widget.

To get your available widget list, use the call below.

```javascript
Countly.getFeedbackWidgets(function(retrivedWidgets, error){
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

```javascript
{ 
  "id"   : "WIDGET_ID",
  "type" : "WIDGET_TYPE",
  "name" : "WIDGET_NAME",
}
```

To determine what kind of widget that is, check the "type" value. The potential values are `survey` and `nps`.

Then use the widget type and description (which is the same as provided in the Dashboard) to decide which widget to show.

After you have decided which widget you want to display, call the function below.

```javascript
Countly.presentFeedbackWidgetObject(RETRIEVED_WIDGET_OBJECT, "CLOSE_BUTTON_TEXT", function() {
  console.log("WidgetshownCallback");
},
function() {
  console.log("WidgetclosedCallabck");
})
```
