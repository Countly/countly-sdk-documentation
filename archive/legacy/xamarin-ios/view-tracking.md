---
title: "Xamarin.iOS > View Tracking"
id: 360037443392
url: https://support.countly.com/hc/en-us/articles/360037443392-Xamarin-iOS
section: "SDK Archive"
edited_at: 2023-09-30T18:48:21Z
page: ../xamarin-ios.md
---

## View Tracking

For using Countly **AutoViewTracking**, you'll need to specify **CLYAutoViewTracking** in features array on CountlyConfig object before starting Countly:

```csharp
config.Features = new NSObject[] { Constants.CLYAutoViewTracking };
```

You can temporarily enable or disable Auto View Tracking using 'IsAutoViewTrackingEnabled' property.

```csharp
Countly.SharedInstance().IsAutoViewTrackingEnabled = true;
```

If Auto View Tracking feature is not enabled on initial configuration, enabling or disabling this property later has no effect. It will always be disabled.

### Exception View Controllers

By default, following system view controllers will be excluded from auto tracking, as they are not visible views but structural controllers:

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

In addition to these default exceptions, you can manually add your own exception view controllers using `AddExceptionForAutoViewTracking:` method by passing view controller class name or title:

```csharp
 Countly.SharedInstance().AddExceptionForAutoViewTracking("MyViewControllerTitle");
```

If AutoViewTracking feature is not enabled on start configuration, enabling or disabling this property later has no effect.

### Manual View Tracking

In addition to AutoViewTracking, you can manually report appearance of a view using `ReportView()` method with views name:

```csharp
Countly.SharedInstance().ReportView("my View");
```

When you report another view, duration of previous view will be calculated and view tracking event will be recorded automatically.

**Consents**

For compatibility with data protection regulations such as GDPR, Countly iOS SDK allows developers to enable/disable any feature at any time, depending on user consent. Currently available features with consent control are:

`CLYConsentSessions` : `sessions` `CLYConsentEvents` : `events` `CLYConsentUserDetails` : `users` `CLYConsentCrashReporting` : `crashes` `CLYConsentPushNotifications` : `push` `CLYConsentLocation` : `location` `CLYConsentViewTracking` : `views` `CLYConsentAttribution` : `attribution` `CLYConsentStarRating` : `star-rating` `CLYConsentAppleWatch` : `accessory-devices`

To utilize consents, you should set `RequiresConsent` flag is set on initial configuration.

```csharp
config.RequiresConsent = true;
```

With this flag set, Countly iOS SDK will not collect or send any data automatically, as well as ignoring all manual calls. Until explicit consent is given for a feature, it will be inactive. After giving consent for a feature, it will be started immediately and kept active henceforth.

To give consent for a feature you can use `GiveConsentForFeature:` method, passing the feature name:

```csharp
Countly.SharedInstance().GiveConsentForFeature(Constants.CLYConsentEvents);
            Countly.SharedInstance().GiveConsentForFeature(Constants.CLYAutoViewTracking);
            Countly.SharedInstance().GiveConsentForFeature(Constants.CLYConsentCrashReporting);
            Countly.SharedInstance().GiveConsentForFeature(Constants.CLYConsentLocation);
            Countly.SharedInstance().GiveConsentForFeature(Constants.CLYPushNotifications);
Countly.SharedInstance().GiveConsentForAllFeatures();
```

Countly iOS SDK does not persistently store status of given consents. You are expected to handle getting consent from end-users using proper UIs depending on your app's context, and storing them either locally or remotely. Following this, you need to call giving consent methods on each app launch, just after starting Countly iOS SDK, depending on the permissions you managed to get from the end-users.

If the end-user changes his/her mind about consents later, you need to reflect this to Countly iOS SDK, using `CancelConsentForFeature:` method:

```csharp
Countly.SharedInstance().CancelConsentForFeature(Constants.CLYPushNotifications);
```

Or, if you want to cancel consent for all the features, you can use `CancelConsentForAllFeatures` convenience method:

```csharp
Countly.SharedInstance().CancelConsentForAllFeatures();
```

Once consent for a feature is cancelled, that feature is stopped immediately and kept inactive henceforth.

Countly iOS SDK reports consent changes to Countly Server, so Countly Server can do preparations or clean-up on server side as well.
