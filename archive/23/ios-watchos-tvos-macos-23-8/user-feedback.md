---
title: "iOS, watchOS, tvOS & macOS (23.8) > User Feedback"
id: 26447578557465
url: https://support.countly.com/hc/en-us/articles/26447578557465-iOS-watchOS-tvOS-macOS-23-8
section: "SDK Archive"
edited_at: 2026-05-19T12:49:23Z
page: ../ios-watchos-tvos-macos-23-8.md
---

## User Feedback

### Ratings

#### Star Rating dialog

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

#### Rating Widget

You can use the Countly iOS SDK to display ratings feedback widgets configured on the Countly Server. For more information on ratings feedback widgets, please visit the [Ratings widget documentation](https://support.count.ly/hc/en-us/articles/360037641291-Ratings-Feedbacks).

Here is how you can utilize ratings feedback widgets in your iOS apps:

Once you call the `presentRatingWidgetWithID:completionHandler:` method, the ratings feedback widget with the given ID will be displayed in a WKWebView, having been placed in the UIViewController.

First, the availability of the ratings feedback widget will be checked asynchronously. If the ratings feedback widget is available, it will be modally presented. Otherwise, the `completionHandler` will be called with an `NSError`. The `completionHandler` will also be called with `nil` when the ratings feedback widget is dismissed by the user.

**Objective-C**

```objectivec
[Countly.sharedInstance presentRatingWidgetWithID:@"RATINGS_FEEDBACK_WIDGET_ID" completionHandler:^(NSError* error)
{
    if (error)
        NSLog(@"Ratings feedback widget presentation failed: \n%@\n%@", error.localizedDescription, error.userInfo);
    else
        NSLog(@"Ratings feedback widget presented successfully");
}];
```

**Swift**

```swift
Countly.sharedInstance().presentRatingWidget(withID: "RATINGS_FEEDBACK_WIDGET_ID", completionHandler:
{ (error : Error?) in
    if (error != nil)
    {
        print("Ratings feedback widget presentation failed: \n \(error!.localizedDescription) \n \((error! as NSError).userInfo)")
    }
    else
    {
        print("Ratings feedback widget presented successfully");
    }
})
```

![002.png](https://support.countly.com/hc/article_attachments/26447525737241)

#### Manual Rating Reporting

If you wish to construct your own custom UI for displaying ratings widgets, you can manually record the result with the widget ID and other parameters as follows:
`widgetID`: ID of the rating widget created on Countly Server
`rating`: User's rating
`email`: User's e-mail address (optional)
`comment`: User's comment (optional)
`userCanBeContacted`: User's consent for whether they can be contacted via e-mail or not

**Objective-C**

```objectivec
[Countly.sharedInstance recordRatingWidgetWithID:@"RATINGS_FEEDBACK_WIDGET_ID" rating:4 email:@"email@example.com" comment:@"Some comment" userCanBeContacted:YES];
```

**Swift**

```swift
Countly.sharedInstance().recordRatingWidget(withID: "RATINGS_FEEDBACK_WIDGET_ID", rating: 4, email: "email@example.com", comment: "Some comment", userCanBeContacted: true)
```

Calls to this method will be ignored if:
- Consent for @c CLYConsentFeedback is not given, while @c requiresConsent flag is set on initial configuration.
- `widgetID` is not a non-zero length valid string.

### Feedback Widget

Here is how you can utilize [NPS (Net Promoter Score)](https://support.count.ly/hc/en-us/articles/900003407386-NPS-Net-Promoter-Score) and [survey](https://support.count.ly/hc/en-us/articles/900004337763-Surveys) feedback widgets in your iOS apps: First you need to get the list of all available NPS and survey widgets:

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
