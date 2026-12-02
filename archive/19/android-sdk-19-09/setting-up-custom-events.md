---
title: "Android SDK (19.09) > Setting up custom events"
id: 360038978452
url: https://support.countly.com/hc/en-us/articles/360038978452-Android-SDK-19-09
section: "SDK Archive"
edited_at: 2026-12-01T10:10:34Z
page: ../android-sdk-19-09.md
---

## Setting up custom events

A [custom event](http://resources.count.ly/docs/custom-events) is any type of action that you can send to a Countly instance, e.g purchase, settings changed, view enabled and so. This way it's possible to get much more information from your application compared to what is sent from Android SDK to Countly instance by default.

> [!WARNING]
> **Data passed should be in UTF-8**
>
> All data passed to Countly server via SDK or API should be in UTF-8.

As an example, we will be recording a **purchase** event. Here is a quick summary what information each usage will provide us:

- Usage 1: how many times **purchase** event occured.
- Usage 2: how many times **purchase** event occured + the total amount of those purchases.
- Usage 3: how many times **purchase** event occured + which countries and application versions those purchases were made from.
- Usage 4: how many times **purchase** event occured + the total amount both of which are also available segmented into countries and application versions.
- Usage 5: how many times **purchase** event occured + the total amount both of which are also available segmented into countries and application versions + the total duration of those events.

### 1. Event key and count

```java
Countly.sharedInstance().recordEvent("purchase", 1);
```

### 2. Event key, count and sum

```java
Countly.sharedInstance().recordEvent("purchase", 1, 0.99);
```

### 3. Event key and count with segmentation(s)

```java
HashMap<String, String> segmentation = new HashMap<String, String>();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");

Countly.sharedInstance().recordEvent("purchase", segmentation, 1);
```

### 4. Event key, count and sum with segmentation(s)

```java
HashMap<String, String> segmentation = new HashMap<String, String>();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");

Countly.sharedInstance().recordEvent("purchase", segmentation, 1, 0.99);
```

### 5. Event key, count, sum and duration with segmentation(s)

```java
HashMap<String, String> segmentation = new HashMap<String, String>();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");

Countly.sharedInstance().recordEvent("purchase", segmentation, 1, 0.99, 60);
```

Those are only a few examples with what you can do with custom events. You can extend those examples and use country, app_version, game_level, time_of_day and any other segmentation that will provide you valuable insights.
