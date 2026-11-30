---
title: "Xamarin.iOS > Integration"
id: 360037443392
url: https://support.countly.com/hc/en-us/articles/360037443392-Xamarin-iOS
section: "SDK Archive"
edited_at: 2023-09-30T18:48:21Z
page: ../xamarin-ios.md
---

## Integration

To integrate CountlySdk into your application, please follow these steps:

- Start Xamarin Studio.
- From the File menu, select New > Solution
- Add a new Xamarin.iOS project called CountlyTestNative to the solution,
- Install **Countly Analytics for Xamarin (iOS)** package from Nuget using command **Install-Package CountlySDK.Xamarin.iOS** into your project.
- In your Appdelegate, add `using CountlySdk` and inside FinishedLaunching add following lines at the beginning

```csharp
using CountlySdk;

namespace CountlyTestNative.iOS
{
    [Register("AppDelegate")]
    public class AppDelegate : UIApplicationDelegate
    {
             public override bool FinishedLaunching(UIApplication application,                NSDictionary launchOptions)
         {
             Countly.SharedInstance().Init();
            CountlyConfig config = new CountlyConfig();
            config.AppKey = "your_App_Key";
            config.Host = "https://YOUR_COUNTLY_SERVER";
            Countly.SharedInstance().StartWithConfig(config);
            return true;
        }
    }
}
```

- You need to set your app key and host on CountlyConfig object. Make sure you use App Key (found under Management > Applications) .

If you are using Countly Enterprise trial servers `host` should be `https://try.count.ly`

In iOS 13 a new SceneSession Lifecycle is added, which causes some issues in Countly Sessions logging, here are some steps required to fix this issue:
1. Delete the "Application Scene Manifest" entry from the app's Info.plist
2. Comment or delete these methods in **AppDelegate.cs:**

```
[Export("application:configurationForConnectingSceneSession:options:")]
 public UISceneConfiguration GetConfiguration(UIApplication application, UISceneSession connectingSceneSession, UISceneConnectionOptions options)
```

```
[Export("application:didDiscardSceneSessions:")]
 public void DidDiscardSceneSessions(UIApplication application, NSSet<UISceneSession> sceneSessions)
```

- You can run your project and see first session data immediately on your Dashboard.
