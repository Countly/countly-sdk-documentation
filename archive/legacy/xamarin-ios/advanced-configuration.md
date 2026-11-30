---
title: "Xamarin.iOS > Advanced Configuration"
id: 360037443392
url: https://support.countly.com/hc/en-us/articles/360037443392-Xamarin-iOS
section: "SDK Archive"
edited_at: 2023-09-30T18:48:21Z
page: ../xamarin-ios.md
---

## Advanced Configuration

### **Debug Mode**

If you want to enable debug mode of Countly iOS SDK which output internal infos, errors and warnings into console, you can set enableDebug flag on CountlyConfig object before starting Countly.

```csharp
config.EnableDebug = true;
```

### **Additional Features**

If you want to use additional features like **PushNotifications**, **CrashReporting** and **AutoViewTracking** you can specify them in `features` array on `CountlyConfig` object before you start:

```csharp
[Register("AppDelegate")
    public class AppDelegate : UIApplicationDelegate
    {
             public override bool FinishedLaunching(UIApplication application,                NSDictionary launchOptions)      
        {
            CountlyConfig config = new CountlyConfig();
            config.AppKey = "your_App_Key";
            config.Host = "https://YOUR_COUNTLY_SERVER";
            config.Features = new NSObject[] {        Constants.CLYPushNotifications,                         Constants.CLYCrashReporting, Constants.CLYAutoViewTracking };
            Countly.SharedInstance().StartWithConfig(config);
            return true;
        }
    }
}
```

### **Device ID**

- **Custom Device ID**

If you want to use custom device ID, you can set deviceID property on CountlyConfig object.

```csharp
config.DeviceID = "customDeviceID";
```

**Note:** Once set, device ID will be stored persistently in device on the first launch, and will not change even after app delete and re-install, unless you change it explicitly.

- **Changing Device ID**

You can use **SetNewDeviceID** method to change device id on runtime after you start Countly. If onServer bool is set to true, old device ID on server will be replaced with the new one, and data associated with old device ID will be merged automatically.

```csharp
  Countly.SharedInstance().SetNewDeviceID("new_device_id",true);
```

Otherwise, if `onServer` bool is **not** set, device will be counted as a new device on server.

```csharp
  Countly.SharedInstance().SetNewDeviceID("new_device_id",false);
```

- **Handling User Login and Logout**

If your app allows users to login, then logged in users can be tracked with custom user ID. For this , you can use UserLoggedIn() and UserLoggedOut() methods for changing device ID.

UserLoggedIn() method handles switching from device ID to custom user ID for logged in users.

```csharp
   Countly.SharedInstance().UserLoggedIn("UserID");
```

UserLoggedOut() method handles switching from custom user ID to device ID for logged out users. It is a method that handles resetting device ID to default one and starting a new session.

```csharp
Countly.SharedInstance().UserLoggedOut();
```

### **Forcing Device ID Initialization**

On the first app launch, Countly iOS SDK initializes device ID as specified in CountlyConfig object deviceID property, and stores it persistently. After this point, even if you delete and re-install the app Countly iOS SDK will continue to use initially stored device ID, to track app re-installs. So, while developing if you set deviceID property to something else on consecutive app launches, it will have no effect. In this case, you can set **ForceDeviceIDInitialization** flag on CountlyConfig object, to force device ID initialization again. This will reset the initially stored device ID and Countly iOS SDK will work as if it is the first app launch.

```csharp
			config.ForceDeviceIDInitialization = true;
```

After you start Countly with **ForceDeviceIDInitialization** flag only once while developing, you can remove that line. **ForceDeviceIDInitialization** flag is not meant for production, it is only for debugging purposes while developing.

### **Other Settings**

On `CountlyConfig` object you can specify further optional settings such as:

- **Update Session Period**

You can specify UpdateSessionPeriod on CountlyConfig object before starting Countly. It is used for session updating and sending events to server periodically. It’s default falue is 60 seconds for iOS.

```csharp
config.UpdateSessionPeriod = 80;
```

- **Manual Session Handling**

you can set ManualSessionHandling flag on CountlyConfig object to handle sessions manually.

```csharp
config.ManualSessionHandling = true;
```

Countly SDK for Xamarin tracks sessions automatically and sends begin_session request on initialization, periodical update session request on specified interval (60 sec by default), end_session request when app goes to background, and begin_session request again when app comes back to foreground.

If **ManualSessionHandling** flag is set, Countly iOS SDK does not send these requests automatically. So, you need to call beginSession, updateSession and endSession methods manually after you start Countly, depending on your own definition of a session.

```csharp
Countly.SharedInstance().BeginSession();
Countly.SharedInstance().UpdateSession();
Countly.SharedInstance().EndSession();
```

- **Event Send Threshold**

**EventSendThreshold** is used to send events requests to server when number of recorded events reach it without waiting for next update session request.

```csharp
 config.EventSendThreshold = 5;
```

- **Stored Requests Limit**

**StoredRequestsLimit** is used to limit number of request to be queued. In case your Countly server is down, queued request may reach excessive numbers, and it may cause problems with being delivered to server and stored on the device. To prevent this, Countly SDK will only store requests up to limit value. By default this is **1000**.

```csharp
 config.StoredRequestsLimit = 5000;
```

- **Always use POST method**

You can set `AlwaysUsePOST` flag on `CountlyConfig` object before starting Countly. It is used for sending all requests using HTTP POST method regardless of the data size. If set, all requests will be sent using HTTP POST method. Otherwise; only the requests with a file upload or data size more than 2048 bytes will be sent using HTTP POST method.

```csharp
config.AlwaysUsePOST = true;
```

- **Additional Info**
- **Custom Header Field**

You can set optional `customHeaderFieldName` to be sent with every request. It is useful if your server requires special headers to be sent for security reasons. Every request sent to Countly server will have this custom HTTP header and its value will be what is specified in `customHeaderFieldValue` property.

```csharp
config.CustomHeaderFieldName = "X-My-Custom-Field";
config.CustomHeaderFieldValue = "my_custom_value";
```

#### Attribution

You can set `EnableAttribution` flag on `CountlyConfig` object to enable campaign attribution. If set, IDFA (Identifier For Advertising) will be sent with every `begin_session` request, unless user has limited ad tracking in iOS Settings.

```csharp
config.EnableAttribution = true;
```

### Zero-IDFA Fix

With the release of iOS10, IDFA (Identifier for Advertising) value is `00000000–0000–0000–0000–000000000000` for all users who switched `Limit Ad Tracking` setting on. If you are currently using a Countly iOS SDK version older than v16.06.4 and upgrading; you may need to apply Zero-IDFA fix for persistently stored device ID and queued requests. To apply fix, you need to set `ApplyZeroIDFAFix` flag on `CountlyConfig` object:

```csharp
config.ApplyZeroIDFAFix = true;
```

- **Star Rating**

You can set Countly iOS SDK to automatically ask users for a 1-to-5 star-rating for each version depending on App launch.For this, you need to set **StarRatingSessionCount** property on CountlyConfig object. When total number of sessions reaches starRatingSessionCount, an alert view asking for 1-to-5 star-rating will be displayed automatically, once for each new version of the app.

![](https://count.ly/images/guide/0df53f4-rating-detail-white.png)

```csharp
config.StarRatingSessionCount = 5;
```

If you want star-rating dialog to be displayed only once for app lifetime, you can set **starRatingDisableAskingForEachAppVersion** flag on CountlyConfig object.

```csharp
 config.StarRatingDisableAskingForEachAppVersion = true;
```

Additionally, you can customize star-rating dialog message using `StarRatingMessage` property on `CountlyConfig` object.

```csharp
 config.StarRatingMessage = "Would you rate the app?";
```

Additionally, you can use **AskForStarRating** method to ask for a star-rating anytime you want.

```csharp
 Countly.SharedInstance().AskForStarRating((obj) => Console.Write("Rating"));
```
