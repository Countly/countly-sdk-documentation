---
title: "Android (20.11) > View tracking"
id: 4409196247065
url: https://support.countly.com/hc/en-us/articles/4409196247065-Android-20-11
section: "SDK Archive"
edited_at: 2026-05-19T13:17:05Z
page: ../android-20-11.md
---

## View tracking

### Automatic view tracking

View tracking is a means to report every screen view to the Countly dashboard. In order to enable automatic view tracking, call:

```java
config.setViewTracking(true);
```

The tracked views will use the full activity names which include their package name. It would look similar to "com.my.company.activityname".

It is possible to use short view names that make use of the simple activity name. This would look like "activityname". To use this functionality, call this before calling init:

```java
config.setAutoTrackingUseShortName(true);
```

### Automatic view segmentation

It's possible to provide custom segmentation that will be set to all automatically recorded views:

```java
Map<String, Object> automaticViewSegmentation = new HashMap<>();
automaticViewSegmentation.put("One", 2);
automaticViewSegmentation.put("Three", 4.44d);
automaticViewSegmentation.put("Five", "Six");

config.setAutomaticViewSegmentation(automaticViewSegmentation);
```

### Tracking orientation changes

To record your applications orientation changes, you need to enable it on your init object like:

```
config.setTrackOrientationChanges(true);
```

You need to add this to all of your activities where you want to track orientation:

```
android:configChanges="orientation|screenSize"
```

Inside of your manifest, it would look something like this:

```
<activity
    android:name=".ActivityExample"
    android:label="@string/activity_name"
    android:configChanges="orientation|screenSize">
</activity>
```

To finish your setup for orientation tracking, you need to set up the android callback for "onConfigurationChanged". In those you would have to call "Countly.sharedInstance().onConfigurationChanged(newConfig)". You may set it up similarly to this:

```java
@Override
public void onConfigurationChanged (Configuration newConfig){
    super.onConfigurationChanged(newConfig);
    Countly.sharedInstance().onConfigurationChanged(newConfig);
}
```

### Accessing view related functionality

In the SDK all view related functionality can be browsed from the returned interface on:

```java
Countly.sharedInstance().views()
```

### Manual view recording

You may track custom views with the following code snippet as well:

```java
Countly.sharedInstance().views().recordView("View name");
```

While manually tracking views, you may add your custom segmentation to them like this:

```
Map<String, Object> viewSegmentation = new HashMap<>();

viewSegmentation.put("Cats", 123);
viewSegmentation.put("Moons", 9.98d);
viewSegmentation.put("Moose", "Deer");

Countly.sharedInstance().views().recordView("Better view", viewSegmentation);
```

To review the resulting data, open the dashboard and go to `Analytics > Views`. For more information on how to use view tracking data to its fullest potential, click [here](http://resources.count.ly/docs/view-analytics).

![](https://count.ly/images/guide/1059a04-3.PNG)
