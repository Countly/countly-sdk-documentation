---
title: "iOS, watchOS, tvOS & macOS > View Tracking"
id: 360037753511
url: https://support.countly.com/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS
section: "SDK Specs"
edited_at: 2026-12-02T01:37:49Z
page: ../ios-watchos-tvos-macos.md
---

## View Tracking

### Automatic Views

To enable automatic view tracking, you will need to set the `enableAutomaticViewTracking` flag on the `CountlyConfig` object before starting Countly.

**Objective-C**

```objectivec
config.enableAutomaticViewTracking = YES;
```

**Swift**

```swift
config.enableAutomaticViewTracking = true
```

After this step, the Countly iOS SDK will automatically track views by simply intercepting the `viewDidAppear:` method of the `UIViewController`class and reporting which view is displayed with the view name and duration. If the view controller's `title` property is set, it would be reported as the view name. Otherwise, the view name will be the view controller's class name.

Each automatic view ends when the next screen appears, so every screen reports its own duration. This includes the screen already on top when automatic view tracking starts. The SDK's own content and feedback widget screens are not tracked.

SDK behavior settings can turn automatic view tracking on or off, also for an app that does not set `enableAutomaticViewTracking`.

#### Automatic View Exceptions

##### Default Exceptions for Automatic View Tracking

Following system view controllers will be excluded by default from automatic view tracking, as they are not visible to the user but rather structural controllers:

```bash
UINavigationController
UIAlertController
UIPageViewController
UITabBarController
UIReferenceLibraryViewController
UISplitViewController
UIInputViewController
UISearchController
UISearchContainerViewController
UIApplicationRotationFollowingController
MFMailComposeInternalViewController
MFMailComposeInternalViewController
MFMailComposePlaceholderViewController
UIInputWindowController
_UIFallbackPresentationViewController
UIActivityViewController
UIActivityGroupViewController
_UIActivityGroupListViewController
_UIActivityViewControllerContentController
UIKeyboardCandidateRowViewController
UIKeyboardCandidateGridCollectionViewController
UIPrintMoreOptionsTableViewController
UIPrintPanelTableViewController
UIPrintPanelViewController
UIPrintPaperViewController
UIPrintPreviewViewController
UIPrintRangeViewController
UIDocumentMenuViewController
UIDocumentPickerViewController
UIDocumentPickerExtensionViewController
UIInterfaceActionGroupViewController
UISystemInputViewController
UIRecentsInputViewController
UICompatibilityInputViewController
UIInputViewAnimationControllerViewController
UISnapshotModalViewController
UIMultiColumnViewController
UIKeyCommandDiscoverabilityHUDViewController
```

##### Custom Exceptions for Automatic View Tracking

In addition to these default exceptions, you can manually set an exclusion list of the view controllers you don't want to track by using the `automaticViewTrackingExclusionList` array on the `CountlyConfig` object before starting Countly

**Objective-C**

```objectivec
config.automaticViewTrackingExclusionList = @[NSStringFromClass(MyViewController.class), @"MyViewControllerName"];
```

**Swift**

```swift
config.automaticViewTrackingExclusionList = [NSStringFromClass(MyViewController.class), "MyViewControllerName"];
```

View controller class names or titles from this list will be ignored by automatic view tracking and their appearances will not be reported. Adding an already excluded view controller class name or title a second time will have no effect.

##### Customizing Auto View Tracking View Names

You can utilize `CountlyAutoViewTrackingName` protocol to customize view names used by Auto View Tracking.

**Objective-C**

```objectivec
//Make your view controller to conform CountlyAutoViewTrackingName protocol.
@interface MyViewController : UIViewController @end 
//and implement countlyAutoViewTrackingName method to return custom view name to be used by Auto View Tracking.
- (NSString *)countlyAutoViewTrackingName { return @"This is overridden custom view name"; }
```

**Swift**

```swift
//Make your view controller to conform CountlyAutoViewTrackingName protocol. 
class MyViewController: UIViewController, CountlyAutoViewTrackingName 
//and implement countlyAutoViewTrackingName function to return custom view name to be used by Auto View Tracking.
func countlyAutoViewTrackingName() -> String { return "This is overridden custom view name" }
```

### Manual View Recording

> [!WARNING]
> Please be aware that if auto view tracking is enabled, manual view tracking will not be taken into account.

If you want to have full control over your view tracking you can use manual view recording methods.

#### Auto Stopped Views

A view initiated with auto stopped view method is designed to be automatically stopped when this method is called again. You should use `startAutoStoppedView:`method with a view name. This method begins tracking a view and returns a unique identifier.

**Objective-C**

```objectivec
[Countly.sharedInstance.views startAutoStoppedView:@"MyView"];
```

**Swift**

```swift
Countly.sharedInstance().views().startAutoStoppedView("MyView")
```

You can also specify the custom segmentation key-value pairs while starting views:

**Objective-C**

```objectivec
[Countly.sharedInstance.views startAutoStoppedView:@"MyView" segmentation:@{@"key": @"value", @"arrayKey": @[@"one", @2, @3.14], @"int": @5, @"bool": @YES, @"double": @3.14, @"intArr": @[@4, @5, @6]}];
```

**Swift**

```swift
Countly.sharedInstance().views().startAutoStoppedView("MyView", segmentation: ["key": "value", "arrayKey": ["one", 2, 3.14], "int": 5, "bool": true, "double": 3.14, "intArr": [4, 5, 6]])
```

#### Regular Views

Opposed to "auto stopped views", with regular views you can have multiple of them started at the same time, and then you can control them independently. You can manually start a view using the `startView:`method with a view name. This will start tracking a view and return a unique identifier, and the view will remain active until explicitly stopped using `stopViewWithName:` or `stopViewWithID:`

**Objective-C**

```objectivec
[Countly.sharedInstance.views startView:@"MyView"];
```

**Swift**

```swift
Countly.sharedInstance().views().startView("MyView")
```

You can also specify the custom segmentation key-value pairs while starting views:

**Objective-C**

```objectivec
[Countly.sharedInstance.views startView:@"MyView" segmentation:@{@"key": @"value", @"arrayKey": @[@"one", @2, @3.14], @"int": @5, @"bool": @YES, @"double": @3.14, @"intArr": @[@4, @5, @6]}];
```

**Swift**

```swift
Countly.sharedInstance().views().startView("MyView", segmentation: ["key": "value", "arrayKey": ["one", 2, 3.14], "int": 5, "bool": true, "double": 3.14, "intArr": [4, 5, 6]])
```

#### Stopping Views

If there are multiple views with the same name (they would have different identifiers) but if you try to stop one with that name the SDK would close one of those randomly.

You can stop view tracking by its name using `stopViewWithName:`

**Objective-C**

```objectivec
[Countly.sharedInstance.views stopViewWithName:@"MyView"];
```

**Swift**

```swift
Countly.sharedInstance().views().stopView(withName: "MyView")
```

This function allows you to manually stop the tracking of a view identified by its name.
You can also specify the custom segmentation key-value pairs while stopping views:

**Objective-C**

```objectivec
[Countly.sharedInstance.views stopViewWithName:@"MyView" segmentation:@{@"key": @"value", @"arrayKey": @[@"one", @2, @3.14], @"int": @5, @"bool": @YES, @"double": @3.14, @"intArr": @[@4, @5, @6]}];
```

**Swift**

```swift
Countly.sharedInstance().views().stopView(withName: "MyView", segmentation: ["key": "value", "arrayKey": ["one", 2, 3.14], "int": 5, "bool": true, "double": 3.14, "intArr": [4, 5, 6]])
```

You can also stop view tracking by its unique idetifier using `stopViewWithID:`

**Objective-C**

```objectivec
[Countly.sharedInstance.views stopViewWithID:@"VIEW_ID"];
```

**Swift**

```swift
Countly.sharedInstance().views().stopView(withID: "VIEW_ID")
```

This function allows you to manually stop the tracking of a view identified by its unique identifier.
You can also specify the custom segmentation key-value pairs while stopping views:

**Objective-C**

```objectivec
[Countly.sharedInstance.views stopViewWithID:@"VIEW_ID" segmentation:@{@"key": @"value", @"arrayKey": @[@"one", @2, @3.14], @"int": @5, @"bool": @YES, @"double": @3.14, @"intArr": @[@4, @5, @6]}];
```

**Swift**

```swift
Countly.sharedInstance().views().stopView(withID: "VIEW_ID", segmentation: ["key": "value", "arrayKey": ["one", 2, 3.14], "int": 5, "bool": true, "double": 3.14, "intArr": [4, 5, 6]])
```

You can stop all views tracking using `stopAllViews:`

**Objective-C**

```objectivec
[Countly.sharedInstance.views stopAllViews:@{@"key": @"value"}];
```

**Swift**

```swift
Countly.sharedInstance().views().stopAllViews(["key": "value"])
```

This function stops the tracking of all views.

#### Pausing and Resuming Views

The iOS SDK allows you to start multiple views at the same time. If you are starting multiple views at the same time it might be necessary for you to pause some views while others are still continuing. This can be achieved by using the unique identifier you get while starting a view.

You can pause view tracking by its unique identifier using `pauseViewWithID:`

**Objective-C**

```objectivec
[Countly.sharedInstance.views pauseViewWithID:@"VIEW_ID"];
```

**Swift**

```swift
Countly.sharedInstance().views().pauseView(withID: "VIEW_ID")
```

This function temporarily pauses the tracking of a view identified by its unique identifier.

You can resume view tracking by its unique identifier using `resumeViewWithID:`

**Objective-C**

```objectivec
[Countly.sharedInstance.views resumeViewWithID:@"VIEW_ID"];
```

**Swift**

```swift
Countly.sharedInstance().views().resumeView(withID: "VIEW_ID")
```

This function resumes the tracking of a previously paused view identified by its unique identifier.

#### Adding Segmentation to Started Views

You can also add segmentation to already started views using view name or view ID:

**Objective-C**

```objectivec
NSString * viewID = [Countly.sharedInstance.views startView:@"VIEW_NAME"];
[Countly.sharedInstance.views addSegmentationToViewWithID:viewID segmentation:@{@"key": @"value", @"arrayKey": @[@"one", @2, @3.14], @"int": @5, @"bool": @YES, @"double": @3.14, @"intArr": @[@4, @5, @6]}];
      
[Countly.sharedInstance.views addSegmentationToViewWithName:@"VIEW_NAME" segmentation:@{@"key": @"value", @"arrayKey": @[@"one", @2, @3.14], @"int": @5, @"bool": @YES, @"double": @3.14, @"intArr": @[@4, @5, @6]}];
```

**Swift**

```swift
let viewID = Countly.sharedInstance().views().startView("MyView");
Countly.sharedInstance().views().addSegmentationToView(withID: viewID, segmentation: ["key": "value", "arrayKey": ["one", 2, 3.14], "int": 5, "bool": true, "double": 3.14, "intArr": [4, 5, 6]])
      
Countly.sharedInstance().views().addSegmentationToView(withName: "MyView", segmentation: ["key": "value", "arrayKey": ["one", 2, 3.14], "int": 5, "bool": true, "double": 3.14, "intArr": [4, 5, 6]])
```

### Global View Segmentation

You can set global segmentation for views by using `setGlobalViewSegmentation:`

**Objective-C**

```objectivec
[Countly.sharedInstance.views setGlobalViewSegmentation:@{@"key": @"value"}];
```

**Swift**

```swift
Countly.sharedInstance().views().setGlobalViewSegmentation(["key": "value"])
```

You can also update global segmentation values for views by using `updateGlobalViewSegmentation:`

**Objective-C**

```objectivec
[Countly.sharedInstance.views updateGlobalViewSegmentation:@{@"key": @"value", @"arrayKey": @[@"one", @2, @3.14], @"int": @5, @"bool": @YES, @"double": @3.14, @"intArr": @[@4, @5, @6]}];
```

**Swift**

```swift
Countly.sharedInstance().views().updateGlobalViewSegmentation(["key": "value", "arrayKey": ["one", 2, 3.14], "int": 5, "bool": true, "double": 3.14, "intArr": [4, 5, 6]])
```
