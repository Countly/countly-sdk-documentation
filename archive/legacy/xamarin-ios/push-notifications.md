---
title: "Xamarin.iOS > Push Notifications"
id: 360037443392
url: https://support.countly.com/hc/en-us/articles/360037443392-Xamarin-iOS
section: "SDK Archive"
edited_at: 2023-09-30T18:48:21Z
page: ../xamarin-ios.md
---

## Push Notifications

### Setting up Push Certificate

Please follow [iOS, watchOS, tvOS & macOS documentation](https://resources.count.ly/docs/countly-sdk-for-ios-and-os-x#section-setting-up-push-certificate) in order to set up APN credentials in Countly.

### Configuring iOS app

Please enable Push Notifications and Remote notifications Background Mode in your app in Entitlement.plist and please make sure that you sign your application using an explicit Provisioning Profile specific to your app's bundleID.

Specify **CLYPushNotifications** in features array of **CountlyConfig** object. After that, you'll need to ask for user's permission for push notifications using AskForNotificationPermission() method of Countly, at any point in the app. You need to declare a class and inherit with UIResponder and IUIApplicationDelegate.

After that you need to add code given below in FinishedLaunching method. Countly iOS SDK will handle the rest automatically.

```csharp
[Register("AppDelegate")]
public class AppDelegate : UIApplicationDelegate
{
	public override bool FinishedLaunching(UIApplication application,                 NSDictionary launchOptions)
  	{
            application.WeakDelegate = this;
            Countly.SharedInstance().Init();
            //Basic Setting for countly server
            CountlyConfig config = new CountlyConfig();
            config.AppKey = @"your_App_Key";
            config.Host = @"https://YOUR_COUNTLY_SERVER";
            config.Features = new NSObject[] { Constants.CLYPushNotifications };  
            Countly.SharedInstance().AskForNotificationPermission();
 
            return true;
    }
}
```

### Rich Push Notifications (iOS10+ only)

Rich push notifications lets you send image, video or audio attachments, as well as customized action buttons on iOS10+. You need to set up Notification Service Extension to use it. Add **NotificationServiceExtension** in your project and then navigate to NotificationService.cs file.

You also need to add **Countly Analytics for Xamarin (iOS)** Nuget package into your project.

And add the following line at the end of DidReceiveNotificationRequest() method as shown below:

```csharp
using CountlySdk;
```

Please enable Push Notifications in your notificationExtension Entitlement.plist. You need to create an app id and provisioning profile on Apple’s website for your Extension. You also need to configure App Transport Security setting in extension's Info.plist file. Otherwise, media attachments from non-https sources can not be loaded.

Please make sure that you have changed the Deployment Target version of extension target to 10, not 10.3. Otherwise users running iOS versions lower than Deployment Target value can not get rich push notifications.

```csharp
public override void DidReceiveNotificationRequest(UNNotificationRequest request, 
     Action contentHandler)
        {
            ContentHandler = contentHandler;
            BestAttemptContent =  
      (UNMutableNotificationContent)request.Content.MutableCopy();

            CountlyNotificationService.DidReceiveNotificationRequest(request,               contentHandler);

        }
```

### Deeplinking

Deeplinking consists of using a hyperlink that links to a specific piece of content within an app. You can redirect users to any custom page or view in your app, by specifying deeplinks as custom actions button URLs. For this, first, you need to create URL scheme in your project.

To do this, select **info.plist -> Advanced -> Url Types.**. Enter an identifier (ly.count.countly) into Identifier field. And enter your app's URL (countly) scheme into URL Schemes field.

![](https://count.ly/images/guide/cbf1169-ss_url_types.png)

Then, add the method to your **Appdelegate**.

In this method you can check the passed `url` for custom view navigation, using `scheme` and `host` properties. For example, if you set custom action button URLs as `countly://productA` and `countly://productB`, you can use something similar to this snippet:

```csharp
public override bool OpenUrl(UIApplication app, NSUrl url, string sourceApp, NSObject annotation)
        {
            
            if (url.Scheme.Equals("countly"))
            {
                if (url.Host.Equals("productA"))
                {
                  // present view controller for Product A;
                }
                else if (url.Host.Equals("productB"))
                {
                  // present view controller for Product B;
                }
             }
            return true;
        }
```

When users tap on custom action buttons, Countly iOS SDK will open the specified URLs with your app's scheme. Following this, related method you added to your app's delegate will be called.

### Advanced Setup

- **Test Mode**

For Development builds, your device will be marked as test device automatically. So, you can send push notifications to test devices by choosing **Test Users** radio button on **Create Message** screen of Countly Dashboard.

If you want to manually mark your device as a test device for Distribution builds like TestFlight or AdHoc, you can use `IsTestDevice` flag on `CountlyConfig` object.

```csharp
config.IsTestDevice = true;
```

- **Disable Alerts Shown by Notification**

For disabling automatically showing of messages by `CLYPushNotifications` feature, you can set `doNotShowAlertForNotifications` flag on `CountlyConfig` object. If set, no message will be displayed by using default system UI in the app, but push open event will be recorded automatically.

```csharp
config.DoNotShowAlertForNotifications = true;
```

- **Send Push Token Always**

Thanks to Remote Notification Background Mode of iOS, it is possible to send silent push notifications to users who have not given notification permission. But Countly iOS SDK does not send push tokens to server by default, from users who have not given permission for notifications. You can change this by setting `sendPushTokenAlways` flag of `CountlyConfig` object. If set, push tokens from all users regardless of their notification permission status will be sent to Countly server and these users will be listed as possible recipients on **Create Message** screen of Countly Dashboard. As these users are not able to be notified by alert, sound or badge, be advised this is useful only for sending data via silent notifications.

```csharp
config.SendPushTokenAlways = true;
```

- **Notification Permission with Preferred Types and Callback**

As asking for user's permission for push notifications differ by iOS versions, Countly iOS SDK has a one-liner convenience method `askForNotificationPermission` for both iOS10 and older versions. It simply asks for user's permission for all available notification types. But if you need to specify which notification types your app will use (alert, badge, sound) or if you need a callback to see user's response to permission dialog you can use `AskForNotificationPermissionWithOptions()` method.

```csharp
UNAuthorizationOptions authorizationOptions = UNAuthorizationOptions.Alert | UNAuthorizationOptions.Badge | UNAuthorizationOptions.Sound;
            Countly.SharedInstance().AskForNotificationPermissionWithOptions(authorizationOptions, (arg1, arg2) => Console.WriteLine(arg1));
```

- **Provide Geolocation [Enterprise Edition only]**

Countly lets you send GeoLocation based push notifications to your users. By default, Countly Server uses geoip database to deduce user's location. But, if your app has better means of detecting location, you can send this information to Countly Server by using initial configuration properties or relevant methods.

Initial configuration properties can be set on `CountlyConfig` object, to be sent on SDK initialization. These are:

`Location` a CLLocationCoordinate2D struct specifying latitude and longitude. `ISOCountryCode` an NSString in ISO 3166-1 alpha-2 format country code. `City` an NSString specifying city name. `IP` an NSString specifying IP address in IPv4 or IPv6 format.

```csharp
config.ISOCountryCode = @"IN";
config.City = @"Noida";
config.Location = new CLLocationCoordinate2D(28.5986, 77.3339);
config.IP = @"255.255.255.255";
```

GeoLocation info recording methods also can be called anytime after Countly iOS SDK started. Values recorded using these methods will override the values specified on initial configuration.

```csharp
Countly.SharedInstance().RecordLocation(new CLLocationCoordinate2D(28.5986, 77.3339));
Countly.SharedInstance().RecordCity(@"India", "IN");
Countly.SharedInstance().RecordIP(@"255.255.255.255");
```

GeoLocation info can also be disabled:

```csharp
Countly.SharedInstance().DisableLocationInfo();
```

Once disabled, you can re-enable GeoLocation info by calling `RecordLocation:` or `RecordCity:` and `ISOCountryCode:` or `RecordIP:` method.
