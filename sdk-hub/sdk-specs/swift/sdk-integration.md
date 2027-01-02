---
title: "Swift > SDK Integration"
id: 31734326636572
url: https://support.countly.com/hc/en-us/articles/31734326636572-Swift
section: "SDK Specs"
edited_at: 2026-12-28T10:31:46Z
page: ../swift.md
---

## SDK Integration

### Minimal Setup

Import `Countly`, create a `CountlyConfig` with your app key and server URL, and start the SDK as early as possible, on the main thread:

```swift
import Countly

let config = CountlyConfig()
config.appKey = "YOUR_APP_KEY"
config.host = "https://YOUR_COUNTLY_SERVER"
Countly.shared.start(with: config)
```

In a UIKit application, start the SDK in `application(_:didFinishLaunchingWithOptions:)`. In a SwiftUI application, start it in the initializer of your `App`:

```swift
import SwiftUI
import Countly

@main
struct MyApp: App {
    init() {
        let config = CountlyConfig(appKey: "YOUR_APP_KEY", host: "https://YOUR_COUNTLY_SERVER")
        Countly.shared.start(with: config)
    }

    var body: some Scene {
        WindowGroup { Text("Hello") }
    }
}
```

That is the whole integration. Sessions, device metrics, and the device ID are handled from there. The app key is on **Management > ApplicationsManage > General > Projects** in Countly, and the server URL is the address you open Countly at.

> [!NOTE]
> Starting the SDK copies the config, so changing the `CountlyConfig` object afterwards has no effect on the running SDK.

Every feature is reached through its own property on the instance:

```swift
Countly.shared.events.recordEvent("purchase", segmentation: ["item": "hat"], count: 1, sum: 9.99)

if let viewID = Countly.shared.views.startView("Checkout") {
    Countly.shared.views.stopView(id: viewID)
}

Countly.shared.userProfile.setProperties(["name": "Ada", "email": "ada@example.com"])
Countly.shared.userProfile.save()
```

### Additional Features

Automatic crash reporting and push notifications are switched on with `features` before start:

```swift
config.features = [.crashReporting, .pushNotifications]
```

### Moving from the iOS SDK

`Countly.shared`, the default instance, reads and writes the same storage the Countly iOS SDK used. An application that replaces the iOS SDK with the Swift SDK keeps its device ID, its cached remote config values, and the requests still waiting to be sent, which move into the Swift SDK's own database on the first start.

An application that goes back to the iOS SDK after a release with the Swift SDK takes the queued requests along when it adds `Migration/CountlySwiftSDKMigration.m` from the repository to its app target. There is nothing to call: on the first launch it moves the queue to where the iOS SDK reads it. Without the file nothing is lost either: the requests wait until the application comes back to the Swift SDK.

### SDK Data Storage

The SDK keeps everything on the device until the server accepts it, so nothing recorded is lost when the application is closed, killed, or offline. It uses two places:

- **An SQLite database for the request queue**: `CountlyRequests.sqlite`, with the `-wal` and `-shm` files SQLite keeps next to it. It holds every request waiting to be sent, crash reports included, up to `storedRequestsLimit` requests (1000 by default). Each change is written as one transaction.
- `UserDefaults` **for everything else**: the device ID, the events recorded but not yet moved into a request (at most 1000), the remote config values, the SDK behavior settings, the push token state, and the health check counters.

The database is in the Application Support directory. On macOS it is in a folder named after the bundle identifier, and on tvOS it is in the Caches directory, the only directory tvOS guarantees to be writable. A named instance has its own database file, with the instance's name in the file name, and its own `UserDefaults` keys.

The database survives problems on its own:

- A database that cannot be opened, such as a protected file on a locked device, is left alone and opened later.
- A corrupt database is set aside with a `.corrupt` extension and a new one is started.
- If the application crashes while a change is being written, the queue goes to `CountlyRequests.pending` instead, and the next launch adds it back.

The Countly iOS SDK keeps its queue in a file named `Countly.dat`. On the first launch after you move to the Swift SDK, its requests are added to the database and the file is removed. See [Moving from the iOS SDK](../swift.md#moving-from-the-ios-sdk).

### Multiple Instances

Several instances can run side by side. Each one owns its storage, device ID, request queue, timers, and log level, so one application can report to two app keys or two servers at once without them seeing each other's data:

```swift
let analyticsConfig = CountlyConfig(appKey: "SECOND_APP_KEY", host: "https://YOUR_COUNTLY_SERVER")
let analytics = Countly.instance(named: "analytics")
analytics.start(with: analyticsConfig)
analytics.events.recordEvent("opened_from_widget")
```

- `Countly.instance(named:)` creates the instance if needed but never starts it, so holding a reference cannot begin collecting data by accident. An empty name is refused.
- `Countly.getInstance(named:)` returns an existing instance or `nil`, and `Countly.listInstances()` returns the names in use.
- `halt(clearStorage:)` stops an instance and keeps it registered, so it can be started again. With `clearStorage: true` it erases everything the instance stored.
- `Countly.removeInstance(named:)` stops a named instance, drops it from the registry, and keeps its stored data.
- Push notifications belong to the default instance only, because the device token and the notification taps belong to the whole process.

### Using the SDK from Objective-C

The interface is available to Objective-C under the same names, apart from the SwiftUI `countlyView` modifier:

```objectivec
@import Countly;

CountlyConfig *config = [[CountlyConfig alloc] initWithAppKey:@"YOUR_APP_KEY" host:@"https://YOUR_COUNTLY_SERVER"];
config.consents = @[@(ConsentFeatureSessions), @(ConsentFeatureEvents)];
[Countly.shared startWithConfig:config];

[Countly.shared.events recordEvent:@"purchase" segmentation:@{@"item": @"hat"}];
[Countly.shared.views startView:@"Checkout" segmentation:nil];
```

Swift default arguments do not exist in Objective-C, so pass `nil` for an argument you would leave out in Swift. A value Swift keeps as an optional enum or an array of enums, such as `config.pushTestMode` or `config.consents`, is an `NSNumber` holding the enum value.
