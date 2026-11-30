---
title: "Web analytics (JavaScript) (23.6.X) > User Feedback"
id: 26125729715737
url: https://support.countly.com/hc/en-us/articles/26125729715737-Web-analytics-JavaScript-23-6-X
section: "SDK Archive"
edited_at: 2026-11-24T14:45:36Z
page: ../web-analytics-javascript-23-6-x.md
---

## User Feedback

If you want to receive feedback from your users there are a couple of ways you can do that in Countly. To get a rating or suggestion from users you can use rating widgets, which gives users flexibility to give a rating, leave a comment or reach you with an e-mail. Another way the users can leave feedback is through the feedback widgets (survey, nps, ratings). With the help of these widgets you can ask your customers multiple questions and learn about their opinions and preferences in detail.

### Ratings

While it can be cumbersome for a customer to fill a survey, a quick alternative to get user feedback is to get a numerical user rating. That can be done with the Countly rating widget.

#### Rating Widget

Rating widgets create a channel for users to interact, through a pop up widget.

While it is possible to customize the text fields of rating widgets according to your needs, the fundamental use case of a rating widget is to enable the user to leave a rating feedback on scale of 1 to 5, let the user contact the developer through e-mail and also to let the user be able to leave some comments or suggestions along the way.

With Countly, if you want, you can create a single rating widget to get feedback on a specific topic or you can create multiple rating widgets that can tackle different topics depending on your needs. Another feature that can prove useful is the ability to show rating widgets on command, as a popup. This can be a very useful tool when interlinked with a form submit button to ask your customers about their experience directly after submitting their form or survey.

For rating widgets to show with proper styling and to be present on the screen first you have to enable them using 'enableRatingWidgets' after you have initialized the Countly Web SDK and gave "star-rating" consent for widgets. Then you can integrate the ratings widget as follows:

**Asynchronous**

```javascript
//after initializing and giving consent
//for a single rating widget with widget ID '5b86772f7965c435319c79ee'
Countly.q.push([
    'enableRatingWidgets',
    {'popups':['5b86772f7965c435319c79ee']}
]);

//to manually show a rating widget as a popup
Countly.q.push([
    'presentRatingWidgetWithID',
    '6gdd84asc435319c78s4'
]);
```

**Synchronous**

```javascript
//after initializing and giving consent
//for a rating widget with widget ID '5b86772f7965c435319c79ee'
Countly.enableRatingWidgets({
    'popups':['5b86772f7965c435319c79ee'],
});

//to manually show a rating widget as a popup'
Countly.presentRatingWidgetWithID("6181639909e272efa5f64a44");
```

To see multiple rating widgets on the screen, after enabling your widgets with 'enableRatingWidgets' you have to use 'initializeRatingWidgets' by passing multiple widget IDs as an argument as follows:

**Asynchronous**

```javascript
//after enabling rating widgets
//to show multiple rating widgets with an array of different widget IDs
Countly.q.push([
    'initializeRatingWidgets',
    ['4678wetfgb8g79gfdg9221', 'd45a5d8we4f6fs5a546ass']
]);
```

**Synchronous**

```javascript
//after enabling rating widgets
//to show multiple rating widgets with an array of different widget IDs
Countly.initializeRatingWidgets(["6181435609e272efa5f64307", "619bb3737730596209194fcc"])
```

#### Manual Rating Reporting

In case you do not want to use Countly provided feedback and rating UI where you may use your own UI and simply report collected data to Countly.

To report the rating widget result manually, you need to give "star-rating" consent (in case consent is required).

**Asynchronous**

```javascript
//user feedback
Countly.q.push(['recordRatingWidgetWithID', {
    widget_id:"1234567890",
    contactMe: true,
    rating: 5,
    email: "user@domain.com",
    comment: "Very good"
}]);
```

**Synchronous**

```javascript
//user feedback
Countly.recordRatingWidgetWithID({
    widget_id:"1234567890",
    contactMe: true,
    rating: 5,
    email: "user@domain.com",
    comment: "Very good"
});
```

### Feedback Widget

There are three kinds of feedback widgets available. Namely NPS, survey and ratings widgets. Before any feedback widget can be shown, you need to create them in your countly dashboard first.

All three widgets use the same API to fetch feedbacks from the server as well as to display them to the end user. By default, the created widget will be appended to the end of the html document. In some scenarios you might prefer to have the widget injected in a specific element. For those scenarios we have added optional selectors. The first one is used for selecting an element by its id and the second one is used to select the element by its class selector. If you want to inject the feedback widget in a specific element, you can do so by specifying the element ID or the class name.

> [!WARNING]
> Available starting from version 23.6.3
>
> You can also add custom segmentation while presenting a widget.

To use feedback widgets, you need to give "feedback" consent (in case consent is required).

**Asynchronous**

```javascript
//Fetch user's feedback widgets from the server
Countly.q.push(['get_available_feedback_widgets', feedbackWidgetsCallback]);

// Feedback widget callback function, err is for error and countlyPresentableFeedback contains an array of widhet objects
function feedbackWidgetsCallback(countlyPresentableFeedback, err) {
    if (err) {
        console.log(err);
        return;
    }
  
    // Decide which which widget to show. Here the first rating widget is selected. 
    const widgetType = "rating";
    const countlyFeedbackWidget = countlyPresentableFeedback.find(widget = widget.type === widgetType);
    if (!countlyFeedbackWidget) {
      console.error(`[Countly] No ${widgetType} widget found`);
      return;
    }

    //Define the element ID and the class name (optional, pass undefined if you don't use)
    const selectorId = "targetIdSelector";
    const selectorClass = "targetClassSelector";

    // Define the segmentation (optional)
    const segmentation = { page: "home_page" };

    //Display the feedback widget to the end user
    Countly.present_feedback_widget(countlyFeedbackWidget, selectorId, selectorClass, segmentation);
}
```

**Synchronous**

```javascript
//Fetch user's feedback widgets from the server
Countly.get_available_feedback_widgets(feedbackWidgetsCallback);

// Feedback widget callback function, err is for error and countlyPresentableFeedback contains an array of widhet objects
function feedbackWidgetsCallback(countlyPresentableFeedback, err) {
    if (err) {
        console.log(err);
        return;
    }

    // Decide which which widget to show. Here the first rating widget is selected. 
    const widgetType = "rating";
    const countlyFeedbackWidget = countlyPresentableFeedback.find(widget = widget.type === widgetType);
    if (!countlyFeedbackWidget) {
      console.error(`[Countly] No ${widgetType} widget found`);
      return;
    }
    
    //Define the element ID and the class name (optional, pass undefined if you don't use)
    const selectorId = "targetIdSelector";
    const selectorClass = "targetClassSelector";

    // Define the segmentation (optional)
    const segmentation = { page: "home_page" };
    
    //Display the feedback widget to the end user 
    Countly.present_feedback_widget(countlyFeedbackWidget, selectorId, selectorClass, segmentation);
}
```

Note: Feedback widget's show policies are handled internally by the web sdk.

#### Manual Reporting

Reporting feedback widgets manually consists of 3 main steps:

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

Here you would want to pick a widget according to its type and name or any other information you are looking for. For more information on this data please check [here](https://support.count.ly/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#interpreting-retrieved-feedback-widget-lists).

At second step, by using the 'getFeedbackWidgetData' function, you can fetch the data of the widget of your choice. This functions has two parameters, first one is the widget object obtained from the first step and the second one is a callback with two parameters, one for the retrieved data and second one is for the error. Inside your callback you can process the returned object and gather information necessary for you to provide at the next step.

The third and last step is the part where you would report the results for the widget of your choice by using the 'reportFeedbackWidgetManually' function. This function takes three parameters, first the widget object obtained from the first step, second the widget data from the second step and third the result object that you want to report for your widget. This result object would have different key/value pairs depending on the type of widget you are reporting about so you can reach to an in-depth explanation on how to form this object from [here](https://support.count.ly/hc/en-us/articles/9290669873305#reporting-a-feedback-widget-manually).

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
          const countlyFeedbackWidget = feedbackList.find(widget = widget.type === widgetType);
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
