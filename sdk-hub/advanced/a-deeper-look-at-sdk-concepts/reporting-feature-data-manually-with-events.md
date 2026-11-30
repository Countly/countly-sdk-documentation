---
title: "A Deeper Look at SDK Concepts > Reporting \"Feature Data\" Manually with Events"
id: 9290669873305
url: https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts
section: "Advanced"
edited_at: 2026-11-30T13:15:48Z
page: ../a-deeper-look-at-sdk-concepts.md
---

## Reporting "Feature Data" Manually with Events

### Views

Currently, SDK doesn't have any direct mechanism to record views. You may record views by using `RecordEvent` method.

There are a couple of other values that can be set when recording a view.

- **key-** `[CLY]_view` is predefined by SDK, do not change it while recording a view.
- **segmentation-** A map where you can provide the view's name and other information related to views. You may also provide custom data for your view to track additional information. It is a mandatory field, you may not set it to **null**.
- **count-** It defines how many times this event occurred. Set it to 1.

Example:

```java
std::map<std::string, std::string> segmentation;
segmentation["name"] = "view-name";
segmentation["visit"] = "1";
segmentation["segment"] = "Windows";
segmentation["start"] = "1";

Countly::getInstance().RecordEvent("[CLY]_view", segmentation, 1);
```

**Note:** 'name,' 'visit,' 'start', and 'segment' are internal keys to record a view.
