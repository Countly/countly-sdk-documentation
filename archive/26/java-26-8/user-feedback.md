---
title: "Java (26.8) > User Feedback"
id: 32219264374812
url: https://support.countly.com/hc/en-us/articles/32219264374812-Java-26-8
section: "SDK Archive"
edited_at: 2026-11-30T13:34:18Z
page: ../java-26-8.md
---

## User Feedback

You can receive feedback from your users with NPS, Survey and Rating, Feedback Widgets.

The Rating Feedback Widget, allows users to rate using the 1 to 5 rating system as well as leave a text comment. Survey and NPS Feedback Widgets allow for even more textual feedback from users.

### Feedback Widgets

> [!NOTE]
> Feedback Widgets is a [Countly Enterprise](https://countly.com/enterprise) plugin.

It is possible to display 3 kinds of feedback widgets: [NPS](https://support.count.ly/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-#h_01HAY62C2QB9K7CRDJ90DSDM0D) (Countly 26.01 and earlier) [NPS](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later), [Survey](https://support.count.ly/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-#h_01HAY62C2Q965ZDAK31TJ6QDRY) (Countly 26.01 and earlier) [Survey](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later) and [Rating](https://support.count.ly/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-#h_01HAY62C2R4S05V7WJC5DEVM0N) (Countly 26.01 and earlier) [Rating](https://support.countly.com/hc/en-us/articles/30535855337756) (Countly 27.0 and later). All widgets have their generated URL to be shown in a webview and should be approached using the same methods.

For more detailed information about Feedback Widgets, you can refer to [here](https://support.countly.com/hc/en-us/articles/4652903481753-Feedback-Overview) (Countly 26.01 and earlier) [here](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later).

> [!WARNING]
> Before any feedback widget can be shown, you need to create them in your Countly dashboard.

#### Getting Available Widgets

After you have created widgets at your dashboard you can reach their related information as a list, corresponding to the current user's device ID, by providing a callback to the getAvailableFeedbackWidgets method, which returns the list as the first parameter and error as the second:

```java
Countly.instance().feedback().getAvailableFeedbackWidgets((retrievedWidgets, error) -> {
  // handle error
  // do something with the returned list here like pick a widget and then show that widget etc...
});
```

The objects in the returned list would look like this:

```java
class CountlyFeedbackWidget {
  public String widgetId;
  public FeedbackWidgetType type;
  public String name;
  public String[] tags;
}
```

Here all the values are same with the values that can be seen at your Countly server like the widget ID, widget type, widget name and the tags you have passed while creating the widget. Tags can contain information that you would like to have in order to keep track of the widget you have created. Its usage is totally left to the developer.

Potential 'type' values are:

```java
FeedbackWidgetType {survey, nps, rating}
```

#### Presenting A Widget

If your application is a JavaFX application and you have added the `ly.count.sdk:java-ui` artifact, the SDK can fetch the widget list, pick a widget and show it as a card in one call:

```java
CountlyWebView.presentNPS(stage);
CountlyWebView.presentSurvey(stage, "onboarding");
CountlyWebView.presentRating(stage, "", () -> System.out.println("dismissed"));
```

The first parameter is the window the card belongs to. The second is a widget ID, a widget name or one of the widget's tags; leave it out, or pass an empty string, to show the first available widget of that type. The optional callback runs once when the card is gone, and also when no widget matched or the list could not be retrieved. These calls are safe from any thread.

To show a widget you picked from the list yourself:

```java
Countly.instance().feedback().getAvailableFeedbackWidgets((retrievedWidgets, error) -> {
  if (error != null || retrievedWidgets.isEmpty()) {
    return;
  }
  CountlyWebView.presentFeedbackWidget(stage, retrievedWidgets.get(0), () -> System.out.println("closed"));
});
```

The card takes the size the widget asks for and is anchored the way that widget type is anchored on the web: an NPS at the bottom centre, a survey at the side its appearance settings say, and a rating as a centred card. By default cards are laid out inside the application window and move with it; see [Display Options](../java-26-8.md#display-options) for the alternatives.

To show the widget in a web view of your own instead, construct its URL. Pass the size of the area you will show it in, so the widget can lay itself out against it:

```java
String widgetUrl = Countly.instance().feedback().constructFeedbackWidgetUrl(chosenWidget, width, height);
```

Your web view then has to react to the page's own signals: a navigation to `https://countly_action_event/` with `cly_widget_command=1` and `close=1` means the widget was closed, a link carrying `cly_x_int=1` should be opened in the system browser, and the page posts `resize_me` messages with the card size it needs. The `java-ui` artifact handles all of these for you.

#### Manual Reporting

There might be some cases where you might want to use the native UI or a custom UI you have created. At those times you would want to request all the information related to that widget and then report the result manually. You can see more information about manual reporting from [here](https://support.count.ly/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HABT18WT0D08H8DR2BAD77T2).

> [!NOTE]
> For a sample integration, have a look at our [sample code](https://github.com/Countly/countly-sdk-java/blob/master/app-java/src/main/java/ly/count/java/demo/Example.java) at our github repo.

##### Getting Feedback Widget Data

Initial steps for manually reporting your widget results, first you would need to retrieve the available widget list with the `getAvailableFeedbackWidgets` method. After that you would have a list of possible `CountlyFeedbackWidget` objects. You would pick the widget you want to display and pass that widget object to the function below as the first parameter. Second parameter is a callback that would return the widget data as first parameter and the error as second:

```java
Countly.instance().feedback().getFeedbackWidgetData(chosenWidget, (retrievedWidgetData, error) -> {
  // handle data and error here
});
```

Here the retrievedWidgetData would yield to a JSON Object with all of the information you would need to present the widget by yourself.

> [!NOTE]
> For how this retrievedWidgetData would look like and in depth information on this topic please check our detailed article [here](https://support.count.ly/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HABT18WT0D08H8DR2BAD77T2).

##### Reporting Widget Result Manually

After you have collected the required information from your users with the help of the `retrievedWidgetData` you have received, you would then package the responses into a Map\<String, Object>, and then pass it (reportedResult) together with the widget object you picked from the retrieved widget list (widgetToReport) and the `retrievedWidgetData` to report the feedback result with the following call:

```java
//this contains the reported results
Map<String, Object> reportedResult = new HashMap<>();

//
// You would fill out the results here. That step is not displayed in this sample check the detailed documentation linked above
//

//report the results to the SDK
Countly.instance().feedback().reportFeedbackWidgetManually(widgetToReport, retrievedWidgetData, reportedResult);
```

If the user would have closed the widget, you would report that by passing a "null" as the reportedResult.
