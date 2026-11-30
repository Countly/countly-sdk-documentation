---
title: "Flutter (20.04.2) > Getting user feedback"
id: 900005264923
url: https://support.countly.com/hc/en-us/articles/900005264923-Flutter-20-04-2
section: "SDK Archive"
edited_at: 2026-05-19T16:04:48Z
page: ../flutter-20-04-2.md
---

## Getting user feedback

There are two ways of getting feedback from your users: Star rating dialog and Feedback widget.

Star rating dialog allows users to give feedback as a rating from 1 to 5. The feedback widget allows to get the same 1 to 5 rating and also a text comment.

### Feedback widget

Feedback widget shows a server configured widget to your user devices.

![](https://count.ly/images/guide/c928493-feedback_widget.png)

It's possible to configure any of the shown text fields and replace them with a custom string of your choice.

In addition to a 1 to 5 rating, it is possible for users to leave a text comment and also leave an email in case the user would want some contact from the app developer.

Trying to show the rating widget is a single call, but underneath is a two-step process. Before it is shown, the SDK tries to contact the server to get more information about the dialog. Therefore a network connection to it is needed.

You can try to show the widget after you have initialized the SDK. To do that, you first have to get the widget ID from your server:

![](https://count.ly/images/guide/dee9bfc-feedback2.png)

Using that you can call the function to show the widget popup:

```javascript
Countly.askForFeedback("5da0877c31ec7124c8bf398d", "Close");
```

### Star rating dialog

Star rating integration provides a dialog for getting user's feedback about the application. It contains a title, simple message explaining what it is for, a 1-to-5 star meter for getting users rating and a dismiss button in case the user does not want to give a rating.

This star-rating has nothing to do with Google Play Store ratings and reviews. It is just for getting brief feedback from users, to be displayed on the Countly dashboard. If the user dismisses star rating dialog without giving a rating, the event will not be recorded.

Star-rating dialog's title, message and dismiss button text can be customized either through the init function or the SetStarRatingDialogTexts function. If you don't want to override one of those values, set it to "null".

```javascript
Countly.askForStarRating();
```

Star rating dialog can be displayed in 2 ways:

- Manually, by developer
- Automatically, depending on session count

In order to display the Star rating dialog manually, you must call the ShowStarRating function. Optionally, you can provide callback functions. There is no limit on how many times star-rating dialog can be displayed manually.
