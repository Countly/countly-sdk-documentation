---
title: "Swift > View Tracking"
id: 31734326636572
url: https://support.countly.com/hc/en-us/articles/31734326636572-Swift
section: "SDK Specs"
edited_at: 2026-11-30T13:08:52Z
page: ../swift.md
---

## View Tracking

### Automatic Views

On iOS, tvOS, and visionOS, `enableAutomaticViewTracking` reports every view controller that appears, by its title or class name. A SwiftUI hosting controller is reported under the name of the view it hosts:

```swift
config.enableAutomaticViewTracking = true
```

#### Automatic View Exceptions

Exclude screens by their reported name, their class name, or a superclass, at start or later:

```swift
config.automaticViewTrackingExclusionList = ["SplashViewController", "Onboarding"]
```

```swift
Countly.shared.views.addAutoViewTrackingExclusionList(["DebugMenu"])
```

A view controller can name itself by adopting `CountlyAutoViewTrackingName`. `disableSwizzling` turns automatic view tracking off for its instance.

#### SwiftUI Views

A SwiftUI screen names itself with the `countlyView` modifier, which reports the view when it appears and stops it when it disappears. It works with automatic view tracking on or off:

```swift
import SwiftUI
import Countly

struct CheckoutView: View {
    var body: some View {
        Text("Checkout")
            .countlyView("Checkout", segmentation: ["step": 2])
    }
}
```

For a named instance, pass it: `countlyView("Checkout", instance: analytics)`.

### Manual View Recording

#### Auto Stopped Views

An auto stopped view ends when the next one starts:

```swift
Countly.shared.views.startAutoStoppedView("Home", segmentation: ["tab": "featured"])
```

#### Regular Views

A regular view runs until you stop it, so several can run at once. Starting one returns its ID:

```swift
let viewID = Countly.shared.views.startView("Product", segmentation: ["sku": "A-12"])
```

#### Stopping Views

```swift
let views = Countly.shared.views
if let viewID = views.startView("Product") {
    views.stopView(id: viewID, segmentation: ["scrolled": true])
}
views.stopView(name: "Home")
views.stopAllViews(segmentation: nil)
```

Of several open views with one name, stopping by name stops the last one started.

#### Pausing and Resuming Views

```swift
let views = Countly.shared.views
if let viewID = views.startView("Video") {
    views.pauseView(id: viewID)
    views.resumeView(id: viewID)
}
```

A paused view stops counting time until it resumes. Every running view stops when the application goes to the background and starts again as a new visit when it returns.

#### Adding Segmentation to Started Views

```swift
let views = Countly.shared.views
if let viewID = views.startView("Search") {
    views.addSegmentation(toViewWithID: viewID, segmentation: ["results": 12])
}
views.addSegmentation(toViewWithName: "Search", segmentation: ["filter": "price"])
```

### Global View Segmentation

Global view segmentation is added to every view. Set it at start, replace it, or merge new values into it:

```swift
config.globalViewSegmentation = ["app_flavor": "pro"]
```

```swift
Countly.shared.views.setGlobalViewSegmentation(["app_flavor": "pro"])
Countly.shared.views.updateGlobalViewSegmentation(["theme": "dark"])
```

Segmentation given to a single view wins over the global values.
