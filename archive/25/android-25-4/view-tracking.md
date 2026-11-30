---
title: "Android (25.4) > View Tracking"
id: 25399944852892
url: https://support.countly.com/hc/en-us/articles/25399944852892-Android-25-4
section: "SDK Archive"
edited_at: 2026-11-03T19:15:29Z
page: ../android-25-4.md
---

## View Tracking

In the SDK all view related functionality can be browsed from the returned interface on:

```java
Countly.sharedInstance().views()
```

While going to the background, all running views will be automatically stopped, and while coming to the foreground, all stopped views will be automatically started.

### Automatic Views

View tracking is a way to report every screen view to the Countly dashboard. In order to enable automatic view tracking, call:

```java
config.enableAutomaticViewTracking();
```

The tracked views will use the full activity names which include their package name. It would look similar to "com.my.company.activityname".

It is possible to use short view names that make use of the simple activity name. This would look like "activityname". To use this functionality, call this before calling init:

```java
config.enableAutomaticViewShortNames();
```

If you want to add segmentation to all your automatic views, please have a look [here](../android-25-4.md#global-view-segmentation).

If you want to exclude certain activities from automatic view tracking, you can let the SDK know during initialization by passing them in an array:

```java
config.setAutomaticViewTrackingExclusions(Class[] exclusions);
```

### Manual View Recording

The SDK provides various ways to track views. You can have a single view at a given time or track multiple views according to your needs. Each view would have its own unique view ID which could be used for manipulating the view further.

#### Auto Stopped Views

An easy way to track views is with using the auto stopped views. These views would stop if another view starts. You can start an auto stopped view with or without segmentation like this:

```java
// without segmentation
Countly.sharedInstance().views().startAutoStoppedView("View Name");
  
// Or with segmentation
Map<String, Object> segmentation = new ConcurrentHashMap<>();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));

Countly.sharedInstance().views().startAutoStoppedView("View Name", segmentation);
```

It would return a string view ID:

```java
String id = Countly.sharedInstance().views().startAutoStoppedView("View Name");
```

#### Regular Views

Opposed to "auto stopped views", with regular views you can have multiple of them started at the same time, and then you can control them independently.

You can start a view that would not close when another views starts like this:

```java
Countly.sharedInstance().views().startView("View Name");
```

While manually tracking views, you may add your custom segmentation to them like this:

```java
Map<String, Object> segmentation = new ConcurrentHashMap<>();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));
  
Countly.sharedInstance().views().startView("View Name", segmentation);
```

These views would also return a string view ID when they are called.

#### Stopping Views

You can stop a view with its name or its view ID. To stop it with its name:

```java
Countly.sharedInstance().views().stopViewWithName("View Name");
```

You can provide a segmentation while doing so:

```java
Map<String, Object> segmentation = new ConcurrentHashMap<>();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));

Countly.sharedInstance().views().stopViewWithName("View Name", segmentation);
```

If there are multiple views with the same name (they would have different identifiers) but if you try to stop one with that name the SDK would close one of those randomly.

To stop a view with its view ID:

```java
Countly.sharedInstance().views().stopViewWithID("View ID");
```

You can provide a segmentation while doing so:

```java
Map<String, Object> segmentation = new ConcurrentHashMap<>();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));

Countly.sharedInstance().views().stopViewWithID("View ID", segmentation);
```

You can also stop all running views at once with a segmentation:

```java
Map<String, Object> segmentation = new ConcurrentHashMap<>();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));
  
Countly.sharedInstance().views().stopAllViews(segmentation);
```

#### Pausing and Resuming Views

If you are starting multiple views at the same time it might be necessary for you to pause some views while others are still continuing. This can be achieved by using the unique identifier you get while starting a view.

Pausing and resuming views will only impact a single view, ensuring it receives the correct duration.

To pause a view with its ID:

```java
Countly.sharedInstance().views().pauseViewWithID("View ID");
```

To resume a view with its ID:

```java
Countly.sharedInstance().views().resumeViewWithID("View ID");
```

#### Adding Segmentation to Started Views

You can add segmentation values to a view before it ends. This can be done as many times as desired and the final segmentation that will be send to the server would be the cumulative sum of all segmentations. However if a certain segmentation value for a specific key has been updated, the latest value will be used.

To add segmentation to a view using its view ID:

```java
String viewID = Countly.sharedInstance().views().startView("View Name");

Map<String, Object> segmentation = new ConcurrentHashMap<>();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));
  
Countly.sharedInstance().views().addSegmentationToViewWithID(viewID, segmentation);
```

To add segmentation to a view using its name:

```java
String viewName = "View Name";
Countly.sharedInstance().views().startView(viewName);
  
Map<String, Object> segmentation = new ConcurrentHashMap<>();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));
  
Countly.sharedInstance().views().addSegmentationToViewWithName(viewName, segmentation);
```

### Global View Segmentation

You can set a global segmentation to be send with all views when it ends:

```java
Map<String, Object> segmentation = new ConcurrentHashMap<>();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));

Countly.sharedInstance().views().setGlobalViewSegmentation(segmentation);
```

You can update this segmentation any time you want:

```java
Map<String, Object> segmentation = new ConcurrentHashMap<>();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));
  
Countly.sharedInstance().views().updateGlobalViewSegmentation(segmentation);
```

To review the resulting data from view tracking, open the dashboard and go to `Analytics > Views`. For more information on how to use view tracking data to its fullest potential, click [here](https://support.countly.com/hc/en-us/articles/4431589003545#h_01HAWAJ8QP89XMBYDBPWBPQ14C) (Countly 26.01 and earlier) [here](https://support.countly.com/hc/en-us/articles/30020293856156) (Countly 27.0 and later).

![001.png](https://support.countly.com/hc/article_attachments/25399944845340)
