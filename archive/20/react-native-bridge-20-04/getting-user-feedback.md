---
title: "React Native (Bridge) (20.04) > Getting user feedback"
id: 900003765726
url: https://support.countly.com/hc/en-us/articles/900003765726-React-Native-Bridge-20-04
section: "SDK Archive"
edited_at: 2026-05-19T16:00:54Z
page: ../react-native-bridge-20-04.md
---

## Getting user feedback

There are two ways of getting feedback from your users: Star-rating dialog and the feedback widget.

Star-rating dialog allows users to give feedback as a rating from 1 through 5. The feedback widget allows you to receive the same 1 through 5 rating and also a text comment.

### **Feedback widget**

The feedback widget displays a server configured widget to your user devices.

![](https://count.ly/images/guide/ea55d24-072bb00-t1.png)

It's possible to configure any of the shown text fields and replace them with a custom string of your choice.

In addition to a 1 through 5 rating, it is possible for users to leave a text comment and an email, should the user like to be contacted by the app developer.

Trying to show the rating widget is a single call, however, there is a two-set process underneath. Before it is shown, the SDK tries to contact the server to get more information about the dialog. Therefore, a network connection to it is needed.

You may try to display the widget after you have initialized the SDK. To do so, you will first need to get the widget ID from your server:

![](https://count.ly/images/guide/f773cf4-2dd58c6-t2.png)

You may call the function to show the widget popup using the widget ID:

```javascript
Countly.showFeedbackPopup("WidgetId", "Button Text");
```
