---
title: "Flutter (24.1.X) > View tracking"
id: 30854942150937
url: https://support.countly.com/hc/en-us/articles/30854942150937-Flutter-24-1-X
section: "SDK Archive"
edited_at: 2024-04-05T13:51:37Z
page: ../flutter-24-1-x.md
---

## View tracking

### Manual view recording

You can manually track views in your application.

When starting a view it would return an ID. This ID can be used to further interract with the view to pause, resume and stop it. You can start multiple views with the same name. The ID is used to uniquely identify the view.

Views will be automatically paused when going to the background, and resumed when coming back.

#### Auto Stopped Views

If you want to start a view that will be automatically stopped when starting another view, use the following method:

```javascript
// record a view on your application
final String? viewID = await Countly.instance.views.startAutoStoppedView("Dashboard");
```

You can also specify the custom segmentation key-value pairs while starting views:

```javascript
Map<String, Object> segmentation = {
  "Cats": 123,
  "Moons": 9.98,
  "Moose": "Deer"
};

final String? anotherViewID = Countly.instance.views.startAutoStoppedView("HomePage", segmentation);
```

#### Regular Views

Opposed to "auto stopped views", with regular views you can have multiple of them started at the same time, and then you can control them independently. You can manually start a view using the `startView`method with a view name. This will start tracking a view and return a unique identifier, and the view will remain active until explicitly stopped using `stopViewWithName` or `stopViewWithID`

```javascript
// record a view on your application
Countly.instance.views.startView("HomePage");
final String? viewID = await Countly.instance.views.startView("Dashboard");
```

You can also specify the custom segmentation key-value pairs while starting views:

```javascript
Map<String, Object> segmentation = {
  "Cats": 123,
  "Moons": 9.98,
  "Moose": "Deer"
};

final String? anotherViewID = Countly.instance.views.startView("HomePage", segmentation);
```

#### Stopping Views

Stopping a view can either be done using the view id or the name. If there are multiple views with the same name (they would have different identifiers) and you try to stop one with that name, the SDK would close one of those randomly.

Below you can see example ways of stopping views.

```javascript
Countly.instance.views.stopViewWithName("HomePage");
```

This function allows you to manually stop the tracking of a view identified by its name. You can also specify the custom segmentation key-value pairs while stopping views:

```javascript
Countly.instance.views.stopViewWithName("HomePage", segmentation);
```

You can also stop view tracking by its unique idetifier using `stopViewWithID`

```javascript
Countly.instance.views.stopViewWithID(viewID);
```

You can also specify the custom segmentation key-value pairs while stopping views:

```javascript
Countly.instance.views.stopViewWithID(anotherViewID, segmentation);
```

You can stop all views tracking using `stopAllViews`

```javascript
Countly.instance.views.stopAllViews();
```

You can also specify the custom segmentation key-value pairs while stopping all views:

```javascript
Countly.instance.views.stopAllViews(segmentation);
```

#### Pausing and Resuming Views

This SDK allows you to start multiple views at the same time. If you are starting multiple views at the same time it might be necessary for you to pause some views while others are still continuing. This can be achieved by using the unique identifier you get while starting a view.

You can pause view tracking by its unique identifier using `pauseViewWithID`

```javascript
Countly.instance.views.pauseViewWithID(viewID);
```

This function temporarily pauses the tracking of a view identified by its unique identifier.

You can resume view tracking by its unique identifier using `resumeViewWithID:`

```javascript
Countly.instance.views.resumeViewWithID(viewID);
```

This function resumes the tracking of a view identified by its unique identifier.

#### Adding Segmentation to Started Views

Once a view has been started (but before it has been ended), you can add segmentation to a view either with its name or its ID.

Here is an example on how to achieve that using the view name:

```javascript
Map<String, Object> segmentation = {
  "Cats": 123,
  "Moons": 9.98,
  "Moose": "Deer"
};
Countly.instance.views.addSegmentationToViewWithName(viewName, segmentation);
```

Here is an example for how to add segmentation to a view using its ID:

```javascript
Map<String, Object> segmentation = {
  "Cats": 123,
  "Moons": 9.98,
  "Moose": "Deer"
};
Countly.instance.views.addSegmentationToViewWithID(viewID, segmentation);
```

### Global View Segmentation

It is possible to set global segmentation for all recorded views. This can be done either during initialization or subsequently. Segmentation provided with the start or stop calls will take precedence, and neither of them can override segmentation keys used by the SDK internally for views.

For setting global segmentation values during SDK initialization, use the following method:

```javascript
// set global segmentation at initialization
final CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setGlobalViewSegmentation(segmentation);
```

If you want to change the segmentation after initialization, you can use one of the following methods.

The`setGlobalViewSegmentation` method will replace the previously set values..

```javascript
Countly.instance.views.setGlobalViewSegmentation(segmentation);
```

The `updateGlobalViewSegmentation` method will modify the previously set values and overwrite any previously set keys.

```javascript
Countly.instance.views.updateGlobalViewSegmentation(segmentation);
```
