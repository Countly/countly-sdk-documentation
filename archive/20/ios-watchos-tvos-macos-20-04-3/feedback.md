---
title: "iOS, watchOS, tvOS & macOS (20.04.3) > Feedback"
id: 900004398263
url: https://support.countly.com/hc/en-us/articles/900004398263-iOS-watchOS-tvOS-macOS-20-04-3
section: "SDK Archive"
edited_at: 2026-05-19T12:52:12Z
page: ../ios-watchos-tvos-macos-20-04-3.md
---

## Feedback

### Star Rating

Optionally, you may set the Countly iOS SDK to automatically ask users for a 1 to 5-star rating, depending on the app launch count for each version. To do so, you will need to set the `starRatingSessionCount` property on the `CountlyConfig` object. When the total number of sessions reaches the `starRatingSessionCount`, an alert view asking for a 1 to 5-star rating will be displayed automatically, once for each new version of the app.

![](https://count.ly/images/guide/0df53f4-rating-detail-white.png)

**Objective-C**

```objectivec
config.starRatingSessionCount = 10;
```

**Swift**

```swift
config.starRatingSessionCount = 10
```

If you would like the star-rating dialog to only be displayed once per app lifetime, instead of for each new version, you may set the `starRatingDisableAskingForEachAppVersion` flag on the `CountlyConfig` object.

**Objective-C**

```objectivec
config.starRatingDisableAskingForEachAppVersion = YES;
```

**Swift**

```swift
config.starRatingDisableAskingForEachAppVersion = true
```

Additionally, you may customize the star-rating dialog message using the `starRatingMessage` property on the `CountlyConfig`object. If you do not explicitly specify this property, the message will read, "*How would you rate the app?*" or a corresponding localized version depending on the device language. Currently supported localizations: English, Turkish, Japanese, Chinese, Russian, Czech, Latvian, and Bengali.

**Objective-C**

```objectivec
config.starRatingMessage = @"Please rate our app?";
```

**Swift**

```swift
config.starRatingMessage = "Please rate our app?"
config.starRatingDismissButtonTitle = "No, thanks."
```

Additionally, you may set the `starRatingCompletion`block property on the `CountlyConfig`object to be executed after the star-rating dialog has been automatically shown. The completion block has a single NSInteger parameter that indicates the 1 to 5-star rating given by the user. If the user dismissed the dialog without giving a rating, the value for this rating will be 0, and it will not be reported to the server.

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

Additionally, you may use the `askForStarRating:` method to ask for a star rating anytime you would like. It displays the 1 to 5-star rating dialog manually and executes the completion block after the user's action. The completion block takes a single NSInteger parameter that indicates the 1 to 5-star rating given by the user. If the user dismissed the dialog without giving a rating, the value for this rating will be 0, and it will not be reported to the server. Manually asking for a star rating does not affect the automatically requested nature of the star rating.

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

### Feedback Widgets

You may use the Countly iOS SDK to display feedback widgets configured on the Countly Server. For more information on feedback widgets, please visit the [Ratings & Feedback documentation](https://resources.count.ly/docs/ratings-and-feedback).

Here is how you may utilize feedback widgets in your iOS apps:

Once you call the `presentFeedbackWidgetWithID:completionHandler:` method, the feedback widget with the given ID will be displayed in a WKWebView, having been placed in the UIViewController.

First, the availability of the feedback widget will be checked asynchronously. If the feedback widget is available, it will be modally presented. Otherwise, the `completionHandler` will be called with an `NSError`. The `completionHandler` will also be called with `nil` when the feedback widget is dismissed by the user.

**Objective-C**

```objectivec
[Countly.sharedInstance presentFeedbackWidgetWithID:@"FEEDBACK_WIDGET_ID" completionHandler:^(NSError* error)
{
    if (error)
        NSLog(@"Feedback widget presentation failed: \n%@\n%@", error.localizedDescription, error.userInfo);
    else
        NSLog(@"Feedback widget presented successfully");
}];
```

**Swift**

```swift
Countly.sharedInstance().presentFeedbackWidget(withID: "FEEDBACK_WIDGET_ID", completionHandler:
{ (error : Error?) in
    if (error != nil)
    {
        print("Feedback widget presentation failed: \n \(error!.localizedDescription) \n \((error! as NSError).userInfo)")
    }
    else
    {
        print("Feedback widget presented successfully");
    }
})
```

![](https://count.ly/images/guide/62867b4-feedbackwidgetss.png)
