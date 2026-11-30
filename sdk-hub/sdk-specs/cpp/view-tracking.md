---
title: "C++ > View Tracking"
id: 4416163384857
url: https://support.countly.com/hc/en-us/articles/4416163384857-C
section: "SDK Specs"
edited_at: 2026-11-30T13:15:46Z
page: ../cpp.md
---

## View Tracking

### Manual View Recording

The Countly C++ SDK supports manual view (screen) tracking, with which, you can report which views a user has visited with the duration of that visit. To report a screen from your app to the Countly server, you can use the following method:

```cpp
std::string viewID = cly::Countly::getInstance().views().openView("Home Scene");
```

While tracking views manually, you may add your custom segmentation to those views like this:

```cpp
std::map<std::string, std::string> segmentation = {
  {"cats", "123"},
  {"moons", "9.98"},
  {"Moose", "deer"},
};

std::string viewID = cly::Countly::getInstance().views().openView("Home Scene", segmentation);
```

When the screen closes you can report it to the server by using one of the following methods:

**1. Ending a view with a view ID:**

When you start recording a view by calling the `openView` method, it returns a view ID of type `std::string`. You can use this ID to close a view.

For example:

```cpp
std::string viewID = cly::Countly::getInstance().views().openView("Home Scene");
...
cly::Countly::getInstance().views().closeViewWithID(viewID);
```

**2. Ending a view with a view name:**
You may close a view by its name using the following method:

```cpp
cly::Countly::getInstance().views().closeViewWithName("Home Scene");
```

To review the resulting view data, go to the `Analytics > Views` section in your Countly server. For more information on how to utilize view tracking data to its fullest potential, click [here](http://resources.count.ly/docs/view-analytics).
