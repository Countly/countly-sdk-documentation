---
title: "Web analytics (JavaScript) > User Feedback"
id: 360037441932
url: https://support.countly.com/hc/en-us/articles/360037441932-Web-analytics-JavaScript
section: "SDK Specs"
edited_at: 2026-12-03T06:39:45Z
page: ../web-analytics-javascript.md
---

## User Feedback

If you want to receive feedback from your users, there are a couple of ways you can do that in Countly. Users can leave feedback through Feedback Widgets (Surveys, NPS, Ratings). With the help of these widgets, you can ask your customers multiple questions and learn about their opinions and preferences in detail.

### Feedback Widgets

> [!NOTE]
> Feedback Widgets is a [Countly Enterprise](https://countly.com/enterprise) plugin.

It is possible to display 3 kinds of feedback widgets: [NPS](https://support.countly.com/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-#h_01HAY62C2QB9K7CRDJ90DSDM0D) (Countly 26.01 and earlier) [NPS](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later), [Survey](https://support.countly.com/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-#h_01HAY62C2Q965ZDAK31TJ6QDRY) (Countly 26.01 and earlier) [Survey](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later) and [Rating](https://support.countly.com/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-#h_01HAY62C2R4S05V7WJC5DEVM0N) (Countly 26.01 and earlier) [Rating](https://support.countly.com/hc/en-us/articles/30535855337756) (Countly 27.0 and later).

For more detailed information about Feedback Widgets, you can refer to [here](https://support.countly.com/hc/en-us/articles/4652903481753-Feedback-Overview) (Countly 26.01 and earlier) [here](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later).

> [!WARNING]
> Before any feedback widget can be shown, you need to create them in your Countly dashboard.

To simply show available widgets to your users you can use the methods available through the `feedback` interface. These methods will take a single parameter:

- nameTagOrID - String value to select a widget according to its name, tag or ID (optional)

If this value is not provided or no widget with the provided parameter can be found it will display the first widget available instead:

**Asynchronous**

```javascript
Countly.q.push(() => { Countly.feedback.showNPS("nameTagOrID"); });
Countly.q.push(() => { Countly.feedback.showSurvey("nameTagOrID"); });
Countly.q.push(() => { Countly.feedback.showRating("nameTagOrID"); });

// or
Countly.q.push(["feedback.showNPS", "nameTagOrID"]);
Countly.q.push(["feedback.showSurvey", "nameTagOrID"]);
Countly.q.push(["feedback.showRating", "nameTagOrID"]);
```

**Synchronous**

```javascript
Countly.feedback.showNPS("nameTagOrID");
Countly.feedback.showSurvey("nameTagOrID");
Countly.feedback.showRating("nameTagOrID");
```

> [!NOTE]
> If you need a more complex logic to display your widgets you can check extended documentation from [here](../web-analytics-javascript.md#extended-feedback-widget-options).

The segmentation you set as [global content segmentation](../web-analytics-javascript.md#global-content-segmentation) is added to the events of feedback widgets too, and the SDK passes your site's light or dark theme to them (see [Content Theme](../web-analytics-javascript.md#content-theme)).

#### Manual Reporting

Reporting Feedback Widgets manually consists of 3 main steps:

1. Fetching widget list from the server with 'get_available_feedback_widgets'
2. Fetching one widget's data from that list with 'getFeedbackWidgetData'
3. Reporting that single widget's results with 'reportFeedbackWidgetManually'

At first step, by using the 'get_available_feedback_widgets' function, you can fetch the list of available widgets from your server as an Array of widget Objects. This function takes a callback as a parameter and this callback should have two parameters, first one for the returned list and the second one for the error. Inside your callback you should process this array of widget objects and pick one object that you want to report the results for. This array and the objects that you can pick would look like this:

```javascript
{
  "result":[
      {
        "_id":"614811419f030e44be07d82f",
        "type":"rating",
        "appearance":{
          "position":"mleft",
          "bg_color":"#fff",
          "text_color":"#ddd",
          "text":"Feedback"
          },
        "tg":["/"],
        "name":"Leave us a feedback"
      },
      {
        "_id":"614811419f030e44be07d839",
        "type":"nps",
        "name":"One response for all",
        "tg":[]
      },
      {
        "_id":"614811429f030e44be07d83d",
        "type":"survey",
        "appearance":{
          "position":"bLeft",
          "show":"uSubmit",
          "color":"#0166D6",
          "logo":null,
          "submit":"Submit",
          "previous":"Previous",
          "next":"Next"
          },
        "name":"Product Feedback example",
        "tg":[]
      }
    ]
  }
```

Here you would want to pick a widget according to its type and name or any other information you are looking for. For more information on this data please check [here](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HABT18WTEHRZTAQ49GRGNBP1).

At second step, by using the 'getFeedbackWidgetData' function, you can fetch the data of the widget of your choice. This functions has two parameters, first one is the widget object obtained from the first step and the second one is a callback with two parameters, one for the retrieved data and second one is for the error. Inside your callback you can process the returned object and gather information necessary for you to provide at the next step.

The third and last step is the part where you would report the results for the widget of your choice by using the 'reportFeedbackWidgetManually' function. This function takes three parameters, first the widget object obtained from the first step, second the widget data from the second step and third the result object that you want to report for your widget. This result object would have different key/value pairs depending on the type of widget you are reporting about so you can reach to an in-depth explanation on how to form this object from [here](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HABT18WT0D08H8DR2BAD77T2).

And example implementation of the mentioned concepts can be seen here:

```javascript
// an example of getting the widget list, using it to get widget data and then recording data for it manually. widgetType can be 'nps', 'survey' or 'rating'
function getFeedbackWidgetListAndDoThings(widgetType) {
  // get the widget list
  Countly.get_available_feedback_widgets(
    // callback function, 1st param is the feedback widget list
    function (feedbackList, err) {
      if (err) { // error handling
        console.log(err);
        return;
      }

      // find the widget object with the given widget type. This or a similar implementation can be used while using fetchAndDisplayWidget() as well
      const countlyFeedbackWidget = feedbackList.find(widget => widget.type === widgetType);
      if (!countlyFeedbackWidget) {
        console.error(`[Countly] No ${widgetType} widget found`);
        return;
      }

      // Get data with the widget object
      Countly.getFeedbackWidgetData(CountlyFeedbackWidget,
        // callback function, 1st param is the feedback widget data
        function (feedbackData, err) {
          if (err) { // error handling
            console.error(err);
            return;
          }

          const CountlyWidgetData = feedbackData;
          // record data according to the widget type
          if (CountlyWidgetData.type === 'nps') {
            Countly.reportFeedbackWidgetManually(CountlyFeedbackWidget, CountlyWidgetData, { rating: 3, comment: "comment" });
          } else if (CountlyWidgetData.type === 'survey') {
            var widgetResponse = {};
            // form the key/value pairs according to data
            widgetResponse["answ-" + CountlyWidgetData.questions[0].id] = CountlyWidgetData.questions[0].type === "rating" ? 3 : "answer";
            Countly.reportFeedbackWidgetManually(CountlyFeedbackWidget, CountlyWidgetData, widgetResponse);
          } else if (CountlyWidgetData.type === 'rating') {
            Countly.reportFeedbackWidgetManually(CountlyFeedbackWidget, CountlyWidgetData, { rating: 3, comment: "comment", email: "email", contactMe: true });
          }
        }

      );
    })
}
```

### Consent

If consents are enabled, to use Feedback Widgets you have to provide the 'feedback' and the 'star-rating' consents for it to work.
