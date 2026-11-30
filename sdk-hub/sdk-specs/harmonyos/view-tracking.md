---
title: "HarmonyOS > View Tracking"
id: 27089854037276
url: https://support.countly.com/hc/en-us/articles/27089854037276-HarmonyOS
section: "SDK Specs"
edited_at: 2026-05-20T08:48:07Z
page: ../harmonyos.md
---

## View Tracking

Views are tracked as internal events with the key `[CLY]_view`. Two flavors are supported: **auto-stopped views** (only one at a time, replaced by the next) and **manual views** (any number, explicitly stopped).

### Auto-Stopped Views

```typescript
const views = Countly.sharedInstance().views;
await views.startAutoStoppedView('HomeScreen');
// ... user navigates away ...
await views.startAutoStoppedView('SettingsScreen'); // HomeScreen is auto-stopped
```

### Manual Views

```typescript
const id = await views.startView('Checkout');
// ... later ...
await views.stopViewWithID(id!, { completed: true });

// or by name:
await views.stopViewWithName('Checkout');

// stop every open view in one call
await views.stopAllViews({ reason: 'logout' });

// attach segmentation to an in-flight view
views.addSegmentationToViewWithID(id!, { variant: 'A' });
views.addSegmentationToViewWithName('Checkout', { variant: 'A' });
```

### Pausing and Resuming

```typescript
views.pauseViewWithID(id);
// ... while paused, duration is not accumulated ...
views.resumeViewWithID(id);
```

### Global View Segmentation

Attach segmentation that is automatically added to every view event:

```typescript
views.setGlobalViewSegmentation({ environment: 'production' });
views.updateGlobalViewSegmentation({ buildNumber: 3401 });
```

You can also seed the global segmentation at init time so it is in place before the first view fires:

```typescript
config.views.setGlobalViewSegmentation({ environment: 'production' });
```

### Automatic View Tracking

When automatic tracking is on, every `UIAbility` entering the foreground starts an auto-stopped view named after the ability. The other toggles let you trim the name, exclude abilities, opt out of orientation events, and keep a paused manual view paused across fg/bg cycles.

```typescript
config.views
  .enableAutomaticViewTracking()
  .enableAutomaticViewShortNames()                   // strip module prefix from the view name
  .setAutomaticViewTrackingExclusions(['DebugAbility'])
  .setTrackOrientationChanges(false)                 // suppress [CLY]_orientation events
  .disableViewRestartForManualRecording();           // do not auto-resume paused views on foreground
```
