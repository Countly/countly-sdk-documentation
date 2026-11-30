---
title: "Java (23.10) > User Feedback"
id: 28213661170073
url: https://support.countly.com/hc/en-us/articles/28213661170073-Java-23-10
section: "SDK Archive"
edited_at: 2026-11-03T19:15:41Z
page: ../java-23-10.md
---

## User Feedback

You can receive [feedback](https://support.count.ly/hc/en-us/articles/4652903481753) (Countly 26.01 and earlier) [feedback](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later) from your users with nps, survey and rating feedback widgets.

The rating feedback widget allows users to rate using the 1 to 5 rating system as well as leave a text comment. Survey and nps feedback widgets allow for even more textual feedback from users.

### Feedback Widget

It is possible to display 3 kinds of feedback widgets: [nps](https://support.count.ly/hc/en-us/articles/900003407386-NPS-Net-Promoter-Score-), [survey](https://support.count.ly/hc/en-us/articles/900004337763-Surveys) and [rating](https://support.count.ly/hc/en-us/articles/360037641291-Ratings). All widgets have their generated URL to be shown in a web viewer and should be approached using the same methods.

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

After you have decided which widget you want to show, you would provide that object to the following function as the first parameter. Second is a callback with constructed url to show and error message in case an error occurred:

```java
Countly.instance().feedback().constructFeedbackWidgetUrl(chosenWidget, (constructedUrl, error) -> {
  // handle error and the constructed url
});
```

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
