---
title: "React Native (Bridge) > View Tracking"
id: 360037813231
url: https://support.countly.com/hc/en-us/articles/360037813231-React-Native-Bridge
section: "SDK Specs"
edited_at: 2026-12-02T05:24:20Z
page: ../react-native-bridge.md
---

## View Tracking

SDK exposes view tracking under `Countly.views`. You can enable automatic native view tracking or record views manually.

### Automatic View Tracking

To track native screen transitions automatically, enable it during initialization:

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
countlyConfig.enableAutomaticViewTracking();
await Countly.initWithConfig(countlyConfig);
```

If you want to exclude specific native screens, provide their class names during initialization. On Android these should be fully qualified activity names.

```javascript
countlyConfig.setAutomaticViewTrackingExclusionList([
  "com.example.DebugActivity",
  "com.example.InternalActivity",
]);
```

### Manual View Recording

For custom flows, you can start views manually. Auto-stopped views end automatically when another auto-stopped view begins.

```javascript
const viewID = await Countly.views.startAutoStoppedView("Home Screen");
const segmentedViewID = await Countly.views.startAutoStoppedView("Checkout", {
  step: "shipping",
  plan: "pro",
});
```

`startAutoStoppedView` and `startView` resolve with the view ID, or with `null` when the SDK does not start the view, for example without the `views` consent. Check the ID before you pass it to the calls below.

#### Multi View Tracking

If you need multiple views to stay active at the same time, start them explicitly and stop them by name or by the returned view ID:

```javascript
const feedViewID = await Countly.views.startView("Feed");
const modalViewID = await Countly.views.startView("Promo Modal", { campaign: "spring" });

// later
Countly.views.stopViewWithID(modalViewID, { result: "dismissed" });
Countly.views.stopViewWithName("Feed");
Countly.views.stopAllViews();
```

#### Pausing and Resuming Views

You can pause and resume individual views by their IDs:

```javascript
const viewID = await Countly.views.startView("Checkout");
Countly.views.pauseViewWithID(viewID);
// ...
Countly.views.resumeViewWithID(viewID);
```

#### Adding Segmentation to Started Views

You can enrich an active view before it ends by adding or overriding segmentation values:

```javascript
const viewID = await Countly.views.startView("Checkout");
Countly.views.addSegmentationToViewWithID(viewID, { step: "payment" });
Countly.views.addSegmentationToViewWithName("Checkout", { coupon: "SPRING" });
```

### Global View Segmentation

You can attach default segmentation to all views during initialization or update it at runtime:

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
countlyConfig.setGlobalViewSegmentation({ app_version: "1.0.0" });

await Countly.initWithConfig(countlyConfig);

Countly.views.setGlobalViewSegmentation({ region: "eu" });
Countly.views.updateGlobalViewSegmentation({ plan: "pro" });
```

By default, manually recorded views are restarted automatically when the app returns to the foreground. If you manage that lifecycle yourself, disable the restart behavior during initialization:

```javascript
countlyConfig.disableViewRestartForManualRecording();
```

To review the resulting data, open the dashboard and go to `Analytics > Views`

![001.png](https://support.countly.com/hc/article_attachments/9545215851033)
