---
title: "iOS, watchOS, tvOS & macOS (22.09.0) > View Tracking"
id: 15917842316313
url: https://support.countly.com/hc/en-us/articles/15917842316313-iOS-watchOS-tvOS-macOS-22-09-0
section: "SDK Archive"
edited_at: 2023-09-30T15:48:53Z
page: ../ios-watchos-tvos-macos-22-09-0.md
---

## View Tracking

### Automatic Views

For Countly Auto View Tracking, you will need to specify `CLYAutoViewTracking` in `features` array on the `CountlyConfig` object before starting Countly.

**Objective-C**

```objectivec
config.features = @[CLYAutoViewTracking];
```

**Swift**

```swift
config.features = [CLYAutoViewTracking]
```

After this step, the Countly iOS SDK will automatically track appeared and disappeared views. It simply intercepts the `viewDidAppear:` method of the `UIViewController`class and reports which view is displayed with the view's name and duration. If the view controller's `title` property is set, the reported view's name will be the value of the `title` property. Otherwise, it will be the view controller's class name.

You can temporarily enable or disable Auto View Tracking using the `isAutoViewTrackingActive` property.

**Objective-C**

```objectivec
Countly.sharedInstance.isAutoViewTrackingActive = NO;
```

**Swift**

```swift
Countly.sharedInstance.isAutoViewTrackingActive = false
```

If the Auto View Tracking feature is not enabled upon initial configuration, enabling or disabling this property at a later time will have no effect. It will always be disabled.

#### Automatic View Exceptions

##### Default Exceptions for Automatic View Tracking

Following system view controllers will be excluded by default from auto tracking, as they are not visible views but rather structural controllers:

```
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

In addition to these default exceptions, you can manually add your own exception view controllers using the `addExceptionForAutoViewTracking:`method by passing the view controller class name or title:

**Objective-C**

```objectivec
[Countly.sharedInstance addExceptionForAutoViewTracking:NSStringFromClass(MyViewController.class)];
//or
[Countly.sharedInstance addExceptionForAutoViewTracking:@"MyViewControllerTitle"];
```

**Swift**

```swift
Countly.sharedInstance().addException(forAutoViewTracking:String.init(utf8String: object_getClassName(MyViewController.self))!)

//or

Countly.sharedInstance().addException(forAutoViewTracking:"MyViewControllerTitle")
```

Added view controller class name or titles will be ignored by Auto View Tracking and their appearances and disappearances will not be reported. Adding an already added view controller class name or title a second time will have no effect.

Furthermore, you can manually remove added exception view controllers using the `removeExceptionForAutoViewTracking` method by passing the view controller class name or title:

**Objective-C**

```objectivec
[Countly.sharedInstance removeExceptionForAutoViewTracking:NSStringFromClass(MyViewController.class)];
//or
[Countly.sharedInstance removeExceptionForAutoViewTracking:@"MyViewControllerTitle"];
```

**Swift**

```swift
Countly.sharedInstance().removeException(forAutoViewTracking:String.init(utf8String: object_getClassName(MyViewController.self))!)

//or

Countly.sharedInstance().removeException(forAutoViewTracking:"MyViewControllerTitle")
```

Removing an already removed (or not yet added) view controller class name or title again will have no effect.

##### Customizing Auto View Tracking View Names

You can utilize `CountlyAutoViewTrackingName` protocol to customize view names used by Auto View Tracking.

**Objective-C**

```objectivec
//Make your view controller to conform CountlyAutoViewTrackingName protocol. @interface MyViewController : UIViewController @end //and implement countlyAutoViewTrackingName method to return custom view name to be used by Auto View Tracking. - (NSString *)countlyAutoViewTrackingName { return @"This is overridden custom view name"; }
```

**Swift**

```swift
//Make your view controller to conform CountlyAutoViewTrackingName protocol. class MyViewController: UIViewController, CountlyAutoViewTrackingName //and implement countlyAutoViewTrackingName function to return custom view name to be used by Auto View Tracking. func countlyAutoViewTrackingName() -> String { return "This is overridden custom view name" }
```

### Manual View Recording

In addition to Auto View Tracking, you can manually record the appearance of a view using the `recordView:`method with the view's name:

**Objective-C**

```objectivec
[Countly.sharedInstance recordView:@"MyView"];
```

**Swift**

```swift
Countly.sharedInstance().recordView("MyView")
```

When you record another view at a later time, the duration of the previous view will be calculated, and the view tracking event will be recorded automatically.

You can also specify the custom segmentation key-value pairs while recording views:

**Objective-C**

```objectivec
[Countly.sharedInstance recordView:@"MyView" segmentation:@{@"key": @"value"}];
```

**Swift**

```swift
Countly.sharedInstance().recordView("MyView", segmentation: ["key": "value"])
```
