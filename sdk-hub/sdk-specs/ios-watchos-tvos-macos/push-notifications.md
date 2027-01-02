---
title: "iOS, watchOS, tvOS & macOS > Push Notifications"
id: 360037753511
url: https://support.countly.com/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS
section: "SDK Specs"
edited_at: 2026-12-28T10:32:37Z
page: ../ios-watchos-tvos-macos.md
---

## Push Notifications

Countly gives you the ability to send Push Notifications to your users using your app with the iOS SDK integration. For more information on how to best use this feature you can check [this](https://support.countly.com/hc/en-us/articles/26328315198620) article.

To make this feature work you will need to make some configurations both in your app and at your Countly server.

**First, you will need to acquire Push Notification credentials from Apple. (If you don't have them you can check** [**this**](../ios-watchos-tvos-macos.md#acquiring-credentials) **article to learn how you can do it.)**

Then you would need to upload these credentials to your Countly server. You can refer to [this](../ios-watchos-tvos-macos.md#setting-up-the-dashboard) article for learning how you can do that.

Lastly you will need to integrate and enable the feature in your SDK as explained below.

### Integration

Using Countly Push Notifications on iOS apps is pretty straightforward. First, integrate the Countly iOS SDK as usual, if you still have yet to do so.

Then, open the **Signing & Capabilities** tab of your target in Xcode. Add **Push Notifications** and **Background Modes**, and check **Remote notifications** under **Background Modes**:

![The Signing and Capabilities tab with Push Notifications added, and Remote notifications checked under Background Modes](https://support.countly.com/hc/article_attachments/32878669798172)

### Enabling Push

Now, start Countly in the `application:didFinishLaunchingWithOptions:` method of your app with the following configuration. Do not forget to specify `CLYPushNotifications` in the `features` array on the `CountlyConfig` object. Then you'll need to ask for user's permission for push notifications using the Countly `askForNotificationPermission` method at any point in the app. The Countly iOS SDK will automatically handle the rest. No need to call any other method for registering when a device token is generated, or a push notification is received.

**Objective-C**

```objectivec
#import "Countly.h"

- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary *)launchOptions
{
  //Start Countly with CLYPushNotifications feature as follows
  CountlyConfig* config = CountlyConfig.new;
  config.appKey = @"YOUR_APP_KEY";
  config.host = @"https://YOUR_COUNTLY_SERVER";
  config.features = @[CLYPushNotifications];
  //config.pushTestMode = CLYPushTestModeDevelopment;
  [Countly.sharedInstance startWithConfig:config];

  //Ask for user's permission for Push Notifications (not necessarily here)
  //You can do this later at any point in the app after starting Countly
  [Countly.sharedInstance askForNotificationPermission];

  // your code

  return YES;
}
```

**Swift**

```swift
func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplicationLaunchOptionsKey: Any]?) -> Bool
{
  //Start Countly with CLYPushNotifications feature as follows
  let config: CountlyConfig = CountlyConfig()
  config.appKey = "YOUR_APP_KEY"
  config.host = "https://YOUR_COUNTLY_SERVER"
  config.features = [CLYPushNotifications]
  //config.pushTestMode = CLYPushTestModeDevelopment
  Countly.sharedInstance().start(with: config)

  //Ask for user's permission for Push Notifications (not necessarily here)
  //You can do this later at any point in the app after starting Countly
  Countly.sharedInstance().askForNotificationPermission()

  // your code

  return true
}
```

**Note:** Ensure you code-sign your application using the **explicit Provisioning Profile** specific to your **app's bundleID** with an aps-environment key in it. You can get it from the [**iOS Provisioning Profiles**](https://developer.apple.com/account/ios/profile/landing) section of the Apple Developer website. Be advised, wildcard (*) profiles or profiles `aps-environment` key do not work with APNs, and the device can not receive a push token.

**Note:** Please make sure you **do not set** `UNUserNotificationCenter.currentNotificationCenter`'s delegate manually, as Countly iOS SDK will be acting as the delegate.

**Note:** To see how to send push notifications using the Countly Server, please check our [Push Notifications documentation](https://support.countly.com/hc/en-us/articles/26412512035484).

### Removing Push

To disable push notifications in your app and avoid App Store Connect warnings, you can define the macro "COUNTLY_EXCLUDE_PUSHNOTIFICATIONS" in your project's preprocessor macros setting. The location of this setting will vary depending on the development environment you are using.

For example, in Xcode, you can define this macro by navigating to the project settings, selecting the build target, and then selecting the "Build Settings" tab. Under the "Apple LLVM - Preprocessing" section, you will find the "Preprocessor Macros" where you can add the macro "COUNTLY_EXCLUDE_PUSHNOTIFICATIONS" to the Debug and/or Release fields. This will exclude push notifications from the build and avoid the App Store Connect warnings.

### Deep links

When you send a push notification with custom actions buttons, you can redirect users to any custom page or view in your app by specifying deep links as custom actions button URLs. To do so, you will first need to create a URL scheme (e.g. : `myapp://`) in your project.

To do so, select your app target in Xcode and open the `Info` tab. Then, open the `URL Types` section by clicking the horizontal arrow, and click the plus `+` sign there.

Enter an identifier (preferably in reverse domain format) into the `Identifier` field and enter your app's URL scheme (without `://`part) into the `URL Schemes` field. Optionally, you can set an `Icon`. You can leave the `Role` field as whatever its default value is. When you are done, you can confirm that your new URL scheme has been added to your app's `Info.plist` file.

![The URL Types section on the Info tab with com.example.myapp as the identifier and myapp as the URL scheme](https://support.countly.com/hc/article_attachments/32878707191452)

After setting up the URL scheme, you should add the `application:openURL:options:` method to your app delegate:

**Objective-C**

```objectivec
- (BOOL)application:(UIApplication *)app openURL:(NSURL *)url options:(NSDictionary<UIApplicationOpenURLOptionsKey, id> *)options
{
  //handle URL here to navigate to custom views

  return YES;
}
```

**Swift**

```swift
func application(_ app: UIApplication, open url: URL, options: [UIApplicationOpenURLOptionsKey : Any] = [:]) -> Bool
{
  //handle URL here to navigate to custom views

  return true
}
```

If your app's deployment target is lower than iOS9, you should add the `application:openURL:sourceApplication:annotation:` method instead:

**Objective-C**

```objectivec
- (BOOL)application:(UIApplication *)application openURL:(NSURL *)url sourceApplication:(nullable NSString *)sourceApplication annotation:(id)annotation
{
  //handle URL here to navigate to custom views

  return YES;
}
```

**Swift**

```swift
func application(_ application: UIApplication, open url: URL, sourceApplication: String?, annotation: Any) -> Bool
{
  //handle URL here to navigate to custom views

  return true
}
```

Then in this method, you can check the passed `url` for custom view navigation using the`scheme` and `host` properties. For example, if you set the custom action button URLs as `countly://productA` and `countly://productB`, you can use something similar to this snippet:

**Objective-C**

```objectivec
if ([url.scheme isEqualToString: @"countly"])
{
  if ([url.host isEqualToString: @"productA"])
  {
    // present view controller for Product A;
  }
  else if ([url.host isEqualToString: @"productB"])
  {
    // present view controller for Product B;
  }

 // or you can use host property directly
}
```

**Swift**

```swift
if (url.scheme == "countly")
{
  if (url.host == "productA")
  {
    // present view controller for Product A;
  }
  else if (url.host == "productB")
  {
    // present view controller for Product B;
  }

  // or you can use host property directly
}
```

When users tap on the custom action buttons, the Countly iOS SDK will open the specified URLs with your app's scheme. Following this, the related method you added to your app's delegate will be called.

### Rich Media

Rich push notifications allow you to send image, video, or audio attachments as well as customized action buttons on iOS10+. You will need to set up the Notification Service Extension to use it.

In Xcode, go to **File > New > Target** and add a **Notification Service Extension** target.

Use the `Product Name` field of the Notification Service Extension target as you wish (for example: CountlyNSE) and ensure the `Team` is also selected.

**Note:** If Xcode asks a question about activating the scheme for a newly added Notification Service Extension target, you can select `Cancel`.

![The Notification Service Extension template selected for a new target, then the options with CountlyNSE as the product name and a team selected](https://support.countly.com/hc/article_attachments/32878700480156)

Under the `Build Phases` > `Compile Sources` section of a newly added extension target, click the`+` sign.

Select `CountlyNotificationService.m` from the list.

**Note:** If you cannot see the `CountlyNotificationService.m` file because you are using CocoaPods or Carthage for integration, please locate it yourself (probably under the `Pods` folder) and add it to your project manually.

With Swift Package Manager, the file is not in the list either. Download `CountlyNotificationService.h` and `CountlyNotificationService.m` from the [Countly iOS SDK repository](https://github.com/Countly/countly-sdk-ios), from the tag of the version you use, and add both files to the extension target.

![Compile Sources of the CountlyNSE target with CountlyNotificationService.m added with the plus button](https://support.countly.com/hc/article_attachments/32878706761372)

Then find the `NotificationService.m` file (`NotificationService.swift` in Swift projects) in the extension target. It is a default template file added automatically by Xcode. Import `CountlyNotificationService.h` inside this file.

**Objective-C**

```objectivec
#import "CountlyNotificationService.h"
```

**Swift**

```swift
// No need to import files for Swift projects
```

Then add the following line at the end of the `didReceiveNotificationRequest:withContentHandler:` method as shown below:

**Objective-C**

```objectivec
- (void)didReceiveNotificationRequest:(UNNotificationRequest *)request withContentHandler:(void (^)(UNNotificationContent * _Nonnull))contentHandler
{
  self.contentHandler = contentHandler;
  self.bestAttemptContent = [request.content mutableCopy];

  //delete existing template code, and add this line
  [CountlyNotificationService didReceiveNotificationRequest:request withContentHandler:contentHandler];
}
```

**Swift**

```swift
override func didReceive(_ request: UNNotificationRequest, withContentHandler contentHandler: @escaping (UNNotificationContent) -> Void)
{
  self.contentHandler = contentHandler
  bestAttemptContent = (request.content.mutableCopy() as? UNMutableNotificationContent)

  //delete existing template code, and add this line
  CountlyNotificationService.didReceive(request, withContentHandler: contentHandler);
}
```

**Note:** Please ensure you also configure the `App Transport Security` setting in the extension's `Info.plist` file just as with the main application. Otherwise, media attachments from non-https sources cannot be loaded.

**Note:** Please ensure you check that the `Deployment Target` version of the extension target is `10`, not 10.3 (or whatever minor version Xcode set automatically). Otherwise, users running iOS versions lower than the `Deployment Target` value will not be able to get rich push notifications.

### Provisional Permission for Push Notifications (iOS 12+ only)

iOS12 has a new feature called Provisional Permission for push notifications, and it is granted by default for all users. Without showing the notification permission dialog and without requiring users to accept anything, it allows you to send notifications to the users.

However, these notifications vary slightly, they do not actually notify the users. There are no alerts, no banners, no sounds, no badges. Nothing informing the users at the moment of notification delivery. Instead, these notifications go directly to the Notification Center and they silently pile up in the list. Only when the user goes to the Notification Center and checks the list, the user becomes aware of them.

To utilize Provisional Permission for push notifications (while requesting for notification permission types), you pass a new type, called `UNAuthorizationOptionProvisional`.

**Objective-C**

```objectivec
UNAuthorizationOptions authorizationOptions = UNAuthorizationOptionProvisional;

[Countly.sharedInstance askForNotificationPermissionWithOptions:authorizationOptions completionHandler:^(BOOL granted, NSError *error)
{
  NSLog(@"granted: %d", granted);
  NSLog(@"error: %@", error);
}];
```

**Swift**

```swift
let authorizationOptions : UNAuthorizationOptions = [.provisional]

Countly.sharedInstance().askForNotificationPermission(options: authorizationOptions, completionHandler:
{ (granted : Bool, error : Error?) in
  print("granted: \(granted)")
  print("error: \(error)")
})
```

If this is the only notification permission type for which you ask, there will be no permission dialog and it will be granted by default. Then, later on, the Notification Center users can swipe on these provisional notifications and cancel the provisional permission anytime they please. The notification permission level then changes to the `UNAuthorizationStatusDenied` from the `UNAuthorizationStatusProvisional` state. This functions is a kind of opt-out.

### How Push Notifications Work in Countly

When a push notification is received, the Countly iOS SDK handles everything automatically.

First, it checks if the notification payload has the Countly specific dictionary (`c` key) and the notification ID inside it (`i`key). If the Countly specific dictionary is present, it processes the notification. Otherwise, it does nothing. In both cases, the Countly iOS SDK forwards the notification to the default application delegate implementation for manual handling.

The processing of the notification payload depends on the application’s status (background or foreground) at the time of notification reception, and the notification payload's content.

If there is a media attachment or custom action buttons, the Notification Service Extension handles everything automatically. Users can view these notifications via their device’s 3D Touch or by swiping up on older devices.

When the app is not in the foreground, it waits for the user's interaction (e.g. tapping the actual notification or one of the custom action buttons). After the user's interaction, it automatically records the action, with the index of the button if the user tapped a custom action button, and opens the URL specified for that action.

When the app is in the foreground, the SDK shows the notification as a banner. To turn this off, set `doNotShowAlertForNotifications` on the `CountlyConfig` object.

This chart shows the flow:

![A notification sent by Countly gets its media and buttons from the service extension, is shown by iOS or as a banner by the SDK, and the SDK records the tap and opens the link. Other notifications go to your app](https://support.countly.com/hc/article_attachments/32878669915676)

### Advanced Setup

#### Test Mode

For Development builds (where the project is code signed with an iOS Development Provisioning Profile), you should set `pushTestMode`as `CLYPushTestModeDevelopment`on `CountlyConfig` object.

**Objective-C**

```objectivec
config.pushTestMode = CLYPushTestModeDevelopment;
```

**Swift**

```swift
config.pushTestMode = CLYPushTestModeDevelopment
```

For TestFlight or AdHoc Distribution builds (where the project is code signed with an iOS Distribution Provisioning Profile), you should set `pushTestMode`as `CLYPushTestModeTestFlightOrAdHoc`on `CountlyConfig` object.

**Objective-C**

```objectivec
config.pushTestMode = CLYPushTestModeTestFlightOrAdHoc;
```

**Swift**

```swift
config.pushTestMode = CLYPushTestModeTestFlightOrAdHoc
```

So, you can send test push notifications to test devices on Countly Server Create Message screen.

**Note:** For App Store production builds, no need to set `pushTestMode`on `CountlyConfig` object at all.

#### Disabling Alerts Shown by Notifications

To disable messages from automatically being shown by the `CLYPushNotifications` feature while the app is in the foreground, you can set the `doNotShowAlertForNotifications` flag on the `CountlyConfig` object. If set, no message will be displayed by using the default system UI in the app, but push-open events will be recorded automatically.

**Objective-C**

```objectivec
config.doNotShowAlertForNotifications = YES;
```

**Swift**

```swift
config.doNotShowAlertForNotifications = true
```

#### Manually Handling Notifications

If you would like to do additional custom work when a push notification is received, all you need to do is implement the default push-related methods in your application delegate (e.g. `AppDelegate.m`). After finishing its internal work, the Countly iOS SDK will push forward the related method calls to the default implementations on the application delegate.

Please ensure you **do not set** the`UNUserNotificationCenter.currentNotificationCenter`'s delegate manually, as the Countly iOS SDK will be acting as the delegate. All you need to do is directly add the`UNUserNotificationCenterDelegate` methods to your application delegate class.

Inside the push notification `userInfo`dictionary you can find all the necessary information under the Countly Payload dictionary specified by the `c` (`kCountlyPNKeyCountlyPayload`) key. The array of the custom action buttons is specified by the`b` (`kCountlyPNKeyButtons`) key here, and each custom action button's title and action URL is specified by the`t` (`kCountlyPNKeyActionButtonTitle`) and `l` (`kCountlyPNKeyActionButtonURL`) keys, respectively. Here is an example of the Countly Push Notification Payload:

```json
{
  "aps":
  {
    "alert": "this is notification text",
    //or     {"title": "title string", "body": "message string"}, //if title is set separately
        "sound": "sound_name", //if sound is set
        "badge": 123, //if badge is set
        "content-available": 1, //if data only flag is set
        "mutable-content": 1, //if buttons or media attachment is set
  },

  "c":
  {
    "i": "100001", //notification ID
    "l": "https://example.com/defaultlink", //if default link is set
        "a": "https://rich.media.url.jpg", //if media attachment is  set
    "b": //if buttons is set
    [
      {
        "t": "Custom Action Button Title 1", //button title
        "l": "https://example.com/test1", //button link
      },
      {
        "t": "Custom Action Button Title 2",
        "l": "https://example.com/test2",
      },
    ],
  },

  //any other custom data if set
}
```

You can create your own custom UI to display notification messages and custom action buttons according to your needs, along with URLs to redirect users when action is taken. Once users take action by clicking your custom buttons, you will need to manually report this event using this method:

**Objective-C**

```objectivec
NSDictionary* userInfo;     // notification dictionary
NSInteger buttonIndex = 1;  // clicked button index
                            // 1 for first action button
                            // 2 for second action button
                            // 0 for default action
[Countly.sharedInstance recordActionForNotification:userInfo clickedButtonIndex:buttonIndex];
```

**Swift**

```swift
let userInfo : Dictionary<String, AnyObject> = Dictionary() // notification dictionary
let buttonIndex : Int = 1  // clicked button index
                           // 1 for first action button
                           // 2 for second action button
                           // 0 for default action

Countly.sharedInstance().recordAction(forNotification:userInfo, clickedButtonIndex:buttonIndex)
```

#### Always Sending Push Tokens

Thanks to iOS’ Remote Notification Background Mode, silent push notifications can be sent to users who have not given notification permission. However, the Countly iOS SDK does not send push tokens to the server by default from users who have not given permission for notifications. You can change this by setting the `sendPushTokenAlways` flag on the `CountlyConfig` object. If set, push tokens from all users, regardless of their notification permission status, will be sent to the Countly Server and these users will be listed as possible recipients on the **Create Message** screen of the Countly Dashboard. Be advised; these users can not be notified by an alert, sound, or badge. This is useful only for sending data via silent notifications.

**Objective-C**

```objectivec
config.sendPushTokenAlways = YES;
```

**Swift**

```swift
config.sendPushTokenAlways = true
```

#### Notification Permission with Preferred Types and Callback

As asking for users’ permission for push notifications differ by iOS versions, the Countly iOS SDK has a one-liner convenience method, `askForNotificationPermission`, which does this for both iOS10 and older versions. It simply asks for a user's permission for all available notification types. However, if you need to specify which notification types your app will use (alert, badge, sound) or if you need a callback to see a user's response to the permission dialog, you can use the`askForNotificationPermissionWithOptions:completionHandler:` method.

**Objective-C**

```objectivec
UNAuthorizationOptions authorizationOptions = UNAuthorizationOptionBadge | UNAuthorizationOptionSound | UNAuthorizationOptionAlert;

[Countly.sharedInstance askForNotificationPermissionWithOptions:authorizationOptions completionHandler:^(BOOL granted, NSError *error)
{
  NSLog(@"granted: %d", granted);
  NSLog(@"error: %@", error);
}];
```

**Swift**

```swift
let authorizationOptions : UNAuthorizationOptions = [.badge, .alert, .sound]

Countly.sharedInstance().askForNotificationPermission(options: authorizationOptions, completionHandler:
{ (granted : Bool, error : Error?) in
  print("granted: \(granted)")
  print("error: \(error)")
})
```

#### Custom Alert Sounds

The playing of notification sounds is handled by iOS, so all limitations would also be dictated by it. At the time of writing, audio data formats supported by iOS are: Linear PCM, MA4 (IMA/ADPCM), µLaw, aLaw. And that data needs to be packaged in aiff, wav, or caf file formats.

More information can be found [here](https://developer.apple.com/library/archive/documentation/NetworkingInternet/Conceptual/RemoteNotificationsPG/SupportingNotificationsinYourApp.html#//apple_ref/doc/uid/TP40008194-CH4-SW1) under "Preparing Custom Alert Sounds" section.

You have to add that audio file to your application target. If you have added an audio file called "exampleSound.wav" to your project, when sending a push notification, you should enter "exampleSound.wav" inside the "Send sound" field on Countly Server push notifications dashboard.

#### macOS launchNotification

`launchNotification` property on initial configuration needs to be set in `applicationDidFinishLaunching:` method of macOS apps that use `CLYPushNotifications` feature, in order to handle app launches by push notification click.

**Objective-C**

```objectivec
config.launchNotification = notification;
```

**Swift**

```swift
config.launchNotification = notification
```

### Setting up Credentials

#### **Acquiring Credentials**

**There are two ways you can acquire Push Notification credentials from Apple:**

- APNs Auth Key (preferred method)
- Universal (Sandbox + Production) Certificate

##### Getting an APNs Auth Key

APNs Auth Key is the preferred authentication method on APNs for a number of reasons, including less issues faced during configuration and the fact that it can reuse the same connection with multiple apps.

To create the key on the Apple Developer website:

1. Go to [Keys](https://developer.apple.com/account/resources/authkeys/list) in **Certificates, Identifiers & Profiles**, and click the add button (+).
2. Enter a name for the key, and select the checkbox next to **Apple Push Notifications service (APNs)**.
3. Click **Configure** next to it, and choose the environment and the type of the key. A **Team Scoped** key is not limited to certain apps.
4. Click **Continue**, review the key, then click **Confirm**.

Then download your key and store it in a safe place, you won't be able to download it again.
You'll also need some identifiers to upload a key file to Countly:

- `Key ID` (filled automatically if you kept the original Auth Key filename, otherwise visible on the key details panel)
- `Team ID` (see [Membership](https://developer.apple.com/account/#/membership/) section)
- `Bundle ID` (see [App IDs](https://developer.apple.com/account/ios/identifier/bundle) section)

##### Getting APNs Universal (Sandbox + Production) Certificate

Please go to the **Certificates** section on the [**Certificates, Identifiers & Profiles**](https://developer.apple.com/account/ios/certificate/) page on the Apple Developer website. Click the plus sign and select the **Apple Push Notification service SSL (Sandbox & Production)** type. Follow the instructions. Once you are done, download it and double click to add it to your Keychain.

Next, you'll need to export your push certificate into **p12** format. Please open the **Keychain Access** app, select the **login** keychain, and the **My Certificates** category. Search for your app ID and find the certificate starting with the **Apple Push Services**. Select both the certificate and its private key as shown in the screenshot below. Right click and choose **Export 2 items...** and save it. You're free to name the p12 file as you wish and to set up a passphrase or leave it empty.

![Keychain Access with the login keychain and My Certificates open, the Apple Push Services certificate and its private key selected, and Export 2 items in the menu](https://support.countly.com/hc/article_attachments/32878700326556)

#### Setting up the Dashboard

Once you’ve downloaded **your Auth Key** or exported **your certificate**, you will need to upload it to your Countly Server:

Go to **Management > Applications** and select your app. Under **App settings**, open **Push Notifications**, fill in the fields under **iOS settings**, then select **Save changes**.

Go to **Manage > General > Projects**, select your project, and open **Push Settings**. Select **Configure** next to **iOS**, fill in the fields, then select **Save credentials**.

![The fields for an Auth key are the key file, Key ID, Team ID and Bundle ID. The fields for a certificate are the certificate file and its password](https://support.countly.com/hc/article_attachments/32878669858460)

Countly will check the validity of the credentials by initiating a test connection to the APNs.
