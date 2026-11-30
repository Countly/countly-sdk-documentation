---
title: "iOS, watchOS, tvOS & macOS (25.1) > User Feedback"
id: 19627972441500
url: https://support.countly.com/hc/en-us/articles/19627972441500-iOS-watchOS-tvOS-macOS-25-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:32Z
page: ../ios-watchos-tvos-macos-25-1.md
---

## User Feedback

There are two ways to receive user feedback: the Star Rating Dialog and the Feedback Widgets (Survey, NPS, Rating).

The Star Rating Dialog allows users to give feedback as a rating from 1 to 5. Feedback Widgets allow for even more textual feedback from users.

### Star Rating Dialog

Optionally, you can set the Countly iOS SDK to automatically ask users for a 1 to 5-star rating, depending on the app launch count for each version. To do so, you will need to set the `starRatingSessionCount` property on the `CountlyConfig` object. When the total number of sessions reaches the `starRatingSessionCount`, an alert view asking for a 1 to 5-star rating will be displayed automatically, once for each new version of the app.

![](https://count.ly/images/guide/0df53f4-rating-detail-white.png)

**Objective-C**

```objectivec
config.starRatingSessionCount = 10;
```

**Swift**

```swift
config.starRatingSessionCount = 10
```

If you would like the star-rating dialog to only be displayed once per app lifetime, instead of for each new version, you can set the `starRatingDisableAskingForEachAppVersion` flag on the `CountlyConfig` object.

**Objective-C**

```objectivec
config.starRatingDisableAskingForEachAppVersion = YES;
```

**Swift**

```swift
config.starRatingDisableAskingForEachAppVersion = true
```

Additionally, you can customize the star-rating dialog message using the `starRatingMessage` property on the `CountlyConfig`object. If you do not explicitly specify this property, the message will read, "*How would you rate the app?*" or a corresponding localized version depending on the device language. Currently supported localizations: English, Turkish, Japanese, Chinese, Russian, Czech, Latvian, and Bengali.

**Objective-C**

```objectivec
config.starRatingMessage = @"Please rate our app?";
```

**Swift**

```swift
config.starRatingMessage = "Please rate our app?"
config.starRatingDismissButtonTitle = "No, thanks."
```

Additionally, you can set the `starRatingCompletion`block property on the `CountlyConfig`object to be executed after the star-rating dialog has been automatically shown. The completion block has a single NSInteger parameter that indicates the 1 to 5-star rating given by the user. If the user dismissed the dialog without giving a rating, the value for this rating will be 0, and it will not be reported to the server.

**Objective-C**

```objectivec
config.starRatingCompletion = ^(NSInteger rating)
{
  NSLog(@"rating %d",(int)rating);
};
```

**Swift**

```swift
config.starRatingCompletion = { (rating : Int) in print("rating \(rating)") }
```

Additionally, you can use the `askForStarRating:` method to ask for a star rating anytime you would like. It displays the 1 to 5-star rating dialog manually and executes the completion block after the user's action. The completion block takes a single NSInteger parameter that indicates the 1 to 5-star rating given by the user. If the user dismissed the dialog without giving a rating, the value for this rating will be 0, and it will not be reported to the server. Manually asking for a star rating does not affect the automatically requested nature of the star rating.

**Objective-C**

```objectivec
[Countly.sharedInstance askForStarRating:^(NSInteger rating)
{
  NSLog(@"rating %li",(long)rating);
}];
```

**Swift**

```swift
Countly.sharedInstance().ask(forStarRating:{ (rating : Int) in print("rating \(rating)") })
```

### Feedback Widget

> [!NOTE]
> Feedback Widgets is a [Countly Enterprise](https://countly.com/enterprise) plugin.

It is possible to display 3 kinds of feedback widgets: [NPS](https://support.count.ly/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-#h_01HAY62C2QB9K7CRDJ90DSDM0D) (Countly 26.01 and earlier) [NPS](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later), [Survey](https://support.count.ly/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-#h_01HAY62C2Q965ZDAK31TJ6QDRY) (Countly 26.01 and earlier) [Survey](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later) and [Rating](https://support.count.ly/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-#h_01HAY62C2R4S05V7WJC5DEVM0N) (Countly 26.01 and earlier) [Rating](https://support.countly.com/hc/en-us/articles/30535855337756) (Countly 27.0 and later). All widgets are shown as webviews and should be approached using the same methods.

For more detailed information about Feedback Widgets, you can refer to [here](https://support.countly.com/hc/en-us/articles/4652903481753-Feedback-Overview) (Countly 26.01 and earlier) [here](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later).

> [!WARNING]
> Before any feedback widget can be shown, you need to create them in your Countly dashboard.

When the widgets are created, you need to use 2 calls in your SDK: one to get all available widgets for a user and another to display a chosen widget.

To get your available widget list, use the call below.

**Objective-C**

```objectivec
[Countly.sharedInstance getFeedbackWidgets:^(NSArray * feedbackWidgets, NSError * error)
{
  if (error)
  {
    NSLog(@"Getting widgets list failed. Error: %@", error);
  }
  else
  {
    NSLog(@"Getting widgets list successfully completed. %@", [feedbackWidgets description]);
  }
}];
```

**Swift**

```swift
Countly.sharedInstance().getFeedbackWidgets
{ (feedbackWidgets: [CountlyFeedbackWidget], error) in
  if (error != nil)
  {
    print("Getting widgets list failed. \n \(error!.localizedDescription) \n \((error! as NSError).userInfo)")
  }
  else
  {
    print("Getting widgets list successfully completed. \(String(describing: feedbackWidgets))")
  }
}
```

When feedback widgets are fetched successfully, `completionHandler` will be executed with an array of `CountlyFeedbackWidget` objects. Otherwise, `completionHandler` will be executed with an `NSError`.

Calls to this method will be ignored and `completionHandler` will not be executed if:
- Consent for `CLYConsentFeedback` is not given, while `requiresConsent` flag is set on initial configuration.
- Current device ID is `CLYTemporaryDeviceID`.

Once you get the list, you can inspect `CountlyFeedbackWidget` objects in it, by checking their `type`, `ID`, and `name` properties to decide which one to display. And when you decide, you can use `present` method on `CountlyFeedbackWidget` object to display it.

**Objective-C**

```objectivec
CountlyFeedbackWidget * aFeedbackWidget = feedbackWidgets.firstObject; //assuming we want to display the first one in the list
[aFeedbackWidget present];
```

**Swift**

```swift
let aFeedbackWidget : CountlyFeedbackWidget? = feedbackWidgets?.first //assuming we want to display the first one in the list
aFeedbackWidget?.present()
```

Optionally you can pass appear and dismiss callback blocks:

**Objective-C**

```objectivec
CountlyFeedbackWidget * aFeedbackWidget = feedbackWidgets.firstObject; //assuming we want to display the first one in the list
[aFeedbackWidget presentWithAppearBlock:^
{
  NSLog(@"Appeared!");
}
andDismissBlock:^
{
  NSLog(@"Dismissed!");
}];
```

**Swift**

```swift
let aFeedbackWidget : CountlyFeedbackWidget? = feedbackWidgets?.first //assuming we want to display the first one in the list
aFeedbackWidget?.present(appear:
{
  print("Appeared.")
},
andDismiss:
{
  print("Dismissed.")
})
```

#### Manual Reporting

Optionally you can fetch feedback widget data and create your own UI using:

**Objective-C**

```objectivec
CountlyFeedbackWidget * aFeedbackWidget = feedbackWidgets.firstObject; //assuming we want to display the first one in the list
[aFeedbackWidget getWidgetData:^(NSDictionary * widgetData, NSError * error)
{
  if (error)
  {
    NSLog(@"Getting widget data failed. Error: %@", error);
  }
  else
  {
    NSLog(@"Getting widget data successfully completed. %@", [widgetData description]);
  }
}];
```

**Swift**

```swift
let aFeedbackWidget : CountlyFeedbackWidget? = feedbackWidgets?.first //assuming we want to display the first one in the list
aFeedbackWidget?.getData
{ (widgetData: [AnyHashable: Any]?, error: Error?) in
  if (error != nil)
  {
    print("Getting widget data failed. Error \(error.debugDescription)")
  }
  else
  {
    print("Getting widget data successfully completed. \(String(describing: widgetData))")
  }
}
```

And once you are done with your custom feedback widget UI you can record the result:

**Objective-C**

```objectivec
[aFeedbackWidget recordResult:resultDictionary];
// or
[aFeedbackWidget recordResult:nil]; // if user dismissed the feedback widget without completing it
```

**Swift**

```swift
aFeedbackWidget.recordResult(resultDictionary)
// or
aFeedbackWidget.recordResult(nil) // if user dismissed the feedback widget without completing it
```

For more information regarding how to structure the result dictionary, you would look [here](https://support.count.ly/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts).
