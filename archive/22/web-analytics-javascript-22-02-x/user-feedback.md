---
title: "Web analytics (JavaScript) (22.02.X) > User Feedback"
id: 8911877681945
url: https://support.countly.com/hc/en-us/articles/8911877681945-Web-analytics-JavaScript-22-02-X
section: "SDK Archive"
edited_at: 2026-10-30T20:43:21Z
page: ../web-analytics-javascript-22-02-x.md
---

## User Feedback

If you want to receive feedback from your users there are a couple of ways you can do that in Countly. To get a rating or suggestion from users you can use rating widgets, which gives users flexibility to give a rating, leave a comment or reach you with an e-mail. Another way the users can leave feedback is through the feedback widgets (survey, nps). With the help of these widgets you can ask your customers multiple questions and learn about their opinions and preferences in detail.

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

In case you don't want to use Countly provided feedback and rating UI where you may use your own UI and simply report collected data to Countly.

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

There are two types of surveys available - NPS and Basic survey.

Both NPS and Survey use the same API to fetch feedbacks from the server as well as to display them to the end user. By default, the created widget will be appended to the end of the html document. In some scenarios you might prefer to have the widget injected in a specific element. For those scenarios we have added optional selectors. The first one is used for selecting an element by it's id and the second one is used to select the element by it's class selector. If you want to inject the feedback widget in a specific element, you can do so by specifying the element ID or the class name.

To use feedback widgets, you need to give "feedback" consent (in case consent is required).

**Asynchronous**

```javascript
//Fetch user's NPS and Survey feedbacks from the server
Countly.q.push(['get_available_feedback_widgets', feedbackWidgetsCallback]);

//Surveys feedback callback function
function feedbackWidgetsCallback(countlyPresentableFeedback, err) {
    if (err) {
        console.log(err);
        return;
    }

    //The available feedback types are nps and survey, decide which one to show
    var countlyFeedbackWidget = countlyPresentableFeedback[0];

    //Define the element ID and the class name
    var selectorId = "targetIdSelector";
    var selectorClass = "targetClassSelector";

    //Display the feedback widget to the end user
    Countly.present_feedback_widget(countlyFeedbackWidget, selectorId, selectorClass);

}
```

**Synchronous**

```javascript
//Fetch user's NPS and Survey feedbacks from the server
Countly.get_available_feedback_widgets(feedbackWidgetsCallback);

//Surveys feedback callback function
function feedbackWidgetsCallback(countlyPresentableFeedback, err) {
    if (err) {
      console.log(err);
        return;
    }

    //The available feedback types are nps and survey, decide which one to show
    var countlyFeedbackWidget = countlyPresentableFeedback[0];

    //Define the element ID and the class name
    var selectorId = "targetIdSelector";
    var selectorClass = "targetClassSelector";

    //Display the feedback widget to the end user
    Countly.present_feedback_widget(countlyFeedbackWidget, selectorId, selectorClass);
}
```

Note: Feedback widget's show policies are handled internally by the web sdk.
