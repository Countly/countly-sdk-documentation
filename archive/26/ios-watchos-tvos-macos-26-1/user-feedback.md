---
title: "iOS, watchOS, tvOS & macOS (26.1) > User Feedback"
id: 31218713837468
url: https://support.countly.com/hc/en-us/articles/31218713837468-iOS-watchOS-tvOS-macOS-26-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:23Z
page: ../ios-watchos-tvos-macos-26-1.md
---

## User Feedback

There are two ways to receive user feedback: the Star Rating Dialog and the Feedback Widgets (Survey, NPS, Rating).

The Star Rating Dialog allows users to give feedback as a rating from 1 to 5. Feedback Widgets allow for even more textual feedback from users.

### Star Rating Dialog

Optionally, you can set the Countly iOS SDK to automatically ask users for a 1 to 5-star rating, depending on the app launch count for each version. To do so, you will need to set the `starRatingSessionCount` property on the `CountlyConfig` object. When the total number of sessions reaches the `starRatingSessionCount`, an alert view asking for a 1 to 5-star rating will be displayed automatically, once for each new version of the app.

![](https://archive.count.ly/images/guide/0df53f4-rating-detail-white.png)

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

It is possible to display 3 kinds of feedback widgets: [NPS](https://support.countly.com/hc/en-us/articles/4652903481753#h_01HAY62C2QB9K7CRDJ90DSDM0D) (Countly 26.01 and earlier) [NPS](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later), [Survey](https://support.countly.com/hc/en-us/articles/4652903481753#h_01HAY62C2Q965ZDAK31TJ6QDRY) (Countly 26.01 and earlier) [Survey](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later) and [Rating](https://support.countly.com/hc/en-us/articles/4652903481753#h_01HAY62C2R4S05V7WJC5DEVM0N) (Countly 26.01 and earlier) [Rating](https://support.countly.com/hc/en-us/articles/30535855337756) (Countly 27.0 and later). All widgets are shown as webviews and should be approached using the same methods.

For more detailed information about Feedback Widgets, you can refer to [here](https://support.countly.com/hc/en-us/articles/4652903481753) (Countly 26.01 and earlier) [here](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later).

> [!WARNING]
> Before any feedback widget can be shown, you need to create them in your Countly dashboard.

After you have created widgets on your dashboard, you can reach the methods to show them from the feedback interface of your Countly instance:

**Objective-C**

```objectivec
[Countly.sharedInstance feedback];
```

**Swift**

```swift
Countly.sharedInstance().feedback()
```

You can display a random active widget for the widget type you want with one of these methods:

**Objective-C**

```objectivec
[presentNPS]
[presentSurvey]
[presentRating]
// Example:
[Countly.sharedInstance.feedback presentNPS];
```

**Swift**

```swift
.presentNPS()
.presentSurvey()
.presentRating()
// Example:
Countly.sharedInstance().feedback().presentNPS()
```

If you want to show a specific widget according to its name, ID or one of its tags then you can use these methods:

If an empty nameIDorTag is provided it will show the first feedback widget by its type.

If you need to know when the widget is appeared or closed you can use these methods to provide a callback which will be called when the widget appeared/closes:

`widgetState` enum has two values `WIDGET_APPEARED` and `WIDGET_CLOSED`, on the basis of widget state you know about whether widget is appeared or closed.

For more in-depth information on retrieving feedback widgets, understanding object structures, or presenting them yourself, please refer to the following [resource](https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-concepts#h_01HABT18WTFWFNKVPJJ6G6DEM4).

#### Manual Reporting

Optionally you can fetch feedback widget data and create your own UI using:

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

For more information regarding how to structure the result dictionary, you would look [here](https://support.countly.com/hc/en-us/articles/9290669873305).
