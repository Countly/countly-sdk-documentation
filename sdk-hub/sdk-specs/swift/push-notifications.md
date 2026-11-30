---
title: "Swift > Push Notifications"
id: 31734326636572
url: https://support.countly.com/hc/en-us/articles/31734326636572-Swift
section: "SDK Specs"
edited_at: 2026-11-30T13:08:52Z
page: ../swift.md
---

## Push Notifications

Push notifications work on iOS, visionOS, and macOS, through the default instance. Before integrating, set up your credentials in Countly as described [here](https://support.countly.com/hc/en-us/articles/360037753511#h_01HNF5NAJ41Y4YT87PGV5HKE39).

### Integration

In Xcode, add the **Push Notifications** capability and the **Remote notifications** background mode to your app target. Then add `.pushNotifications` to `features` and set the test mode of the build:

```swift
config.features = [.pushNotifications]
config.pushTestMode = .development
```

Use `.development` for builds run from Xcode, `.testFlightOrAdHoc` for TestFlight and ad hoc builds, and leave it `nil` for App Store builds.

With push on, the SDK claims the two remote notification registration callbacks of your application delegate and the `UNUserNotificationCenter` delegate, and always calls your own implementations afterwards. The device token is reported, a tapped notification records its action event, and its link is opened.

### Enabling Push

Ask the user for permission when it suits your application:

```swift
Countly.shared.push.askForNotificationPermission()
```

To choose the notification types, pass `UNAuthorizationOptions` raw values, and receive the answer in a callback:

```swift
let options = UNAuthorizationOptions([.alert, .badge, .sound]).rawValue
Countly.shared.push.askForNotificationPermission(options: options) { granted, error in
    print("Push permission", granted, error as Any)
}
```

Add `.provisional` to the options to get provisional permission without a prompt; such notifications arrive quietly in the Notification Center.

### Manually Handling Notifications

Set `disableAutomaticPushHandling` to keep the SDK out of both delegates, and forward the callbacks yourself:

```swift
config.disableAutomaticPushHandling = true
```

```swift
final class AppDelegate: NSObject, UIApplicationDelegate, UNUserNotificationCenterDelegate {
    func application(_ application: UIApplication,
                     didRegisterForRemoteNotificationsWithDeviceToken deviceToken: Data) {
        Countly.didRegisterForRemoteNotifications(deviceToken: deviceToken)
    }

    func application(_ application: UIApplication,
                     didFailToRegisterForRemoteNotificationsWithError error: Error) {
        Countly.didFailToRegisterForRemoteNotifications(error: error)
    }

    func userNotificationCenter(_ center: UNUserNotificationCenter,
                                didReceive response: UNNotificationResponse,
                                withCompletionHandler completionHandler: @escaping () -> Void) {
        Countly.handleNotificationResponse(response)
        completionHandler()
    }
}
```

A tap handed over before the SDK started is kept and recorded at start. To record a button tap from a notification you show yourself, call `recordAction(for:clickedButtonIndex:)`.

### Rich Media

Action buttons and media attachments need a notification service extension. Add a **Notification Service Extension** target, link the `CountlyNotificationService` library to it, and forward the request:

```swift
import UserNotifications
import CountlyNotificationService

final class NotificationService: UNNotificationServiceExtension {
    override func didReceive(_ request: UNNotificationRequest,
                             withContentHandler contentHandler: @escaping (UNNotificationContent) -> Void) {
        CountlyNotificationService.didReceive(request, withContentHandler: contentHandler)
    }
}
```

The extension keeps your own notification categories and downloads the attachment before the notification is shown.

### Deep Links

A tapped notification opens its link. `pushActionHandler` sees the link first and can take it over by returning `true`. By default every scheme is allowed except the dangerous ones, which are never opened. To allow only some schemes, list them in `pushAllowedLinkSchemes`. The action is recorded either way:

```swift
config.pushAllowedLinkSchemes = ["https", "myapp"]
config.pushActionHandler = { link, userInfo in
    guard let link, link.scheme == "myapp" else { return false }
    print("Handle", link, userInfo.count)
    return true
}
```

### Advanced Setup

#### Disabling Alerts Shown by Notifications

By default a notification that arrives while the application is in the foreground is shown as a banner. `doNotShowAlertForNotifications` turns that off.

```swift
config.doNotShowAlertForNotifications = true
```

#### Always Sending Push Tokens

By default the token is sent once the user allowed notifications. `sendPushTokenAlways` sends it whatever the permission, so the server holds it if permission arrives later:

```swift
config.sendPushTokenAlways = true
```

#### Sending or Clearing the Token

```swift
Countly.shared.push.recordPushNotificationToken()
Countly.shared.push.clearPushNotificationToken()
```

Clearing sends an empty token, so the server stops sending notifications to the device.

#### macOS Launch Notification

On macOS, pass the user info of the launch notification to `launchNotification`, so a tap that launched the application is recorded:

```swift
func applicationDidFinishLaunching(_ notification: Notification) {
    let config = CountlyConfig(appKey: "YOUR_APP_KEY", host: "https://YOUR_COUNTLY_SERVER")
    config.features = [.pushNotifications]
    config.launchNotification = notification.userInfo
    Countly.shared.start(with: config)
}
```

The SDK reports the same token twice within a minute only once, and a failed registration sends nothing, so the token the server holds stays.
