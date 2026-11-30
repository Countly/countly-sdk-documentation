---
title: "Web analytics (23.12.X) > Other Features and Notes > SDK Internal Limits"
id: 31592459504537
url: https://support.countly.com/hc/en-us/articles/31592459504537-Web-analytics-23-12-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:39Z
page: ../../web-analytics-23-12-x.md
---

### SDK Internal Limits

Countly is highly customizable and let's you take a huge part at the control of the system in multiple ways. From customizing segmentation values to changing event keys great liberty comes with the cost of great responsibility. As a sanity check measure Countly relies on internal limits to get a hold of the free flow of values, keys, character and more. These internal limits are again customizable at initialization and current limits and their default values are as follows:

- **maxKeyLength** - 128 chars. Keys that exceed this limit will be truncated.

  - - event names
  - - view names
  - - custom trace key name (APM)
  - - custom metric key (apm)
  - - segmentation key (for all features)
  - - custom user property
  - - custom user property keys that are used for property modifiers (mul, push, pull, set, increment, etc)
- **maxValueSize** - 256 chars. Values that exceed this limit will be truncated.

  - - segmentation value in case of strings (for all features)
  - - custom user property string value
  - - user profile named key (username, email, etc) string values. Except "picture" field, that has a limit of 4096 chars
  - - custom user property modifier string values. For example, for modifiers like "push", "pull", "setOnce", etc.
  - - breadcrumb text
  - - manual feedback widget reporting fields (reported as event)
  - - rating widget response (reported as event)
- **maxSegmentationValues** - 100 dev entries. Entries that exceed this limit will be removed.
  To set the maximum amount of custom segmentation that can be recorded in one event.
- **maxBreadcrumbCount** - 100 entries. If the limit is exceeded, the oldest entry will be removed.
  To limit the amount of breadcrumbs that can be recorded before the oldest one is deleted from the logs.
- **maxStackTraceLinesPerThread** - 30 lines. Lines that exceed this entry will be removed.
  Sets the maximum number of stack trace lines that can be recorded per thread.
- **maxStackTraceLineLength** - 200 chars. Lines that exceed this limit will be truncated.
  This can set the maximum number of characters that is allowed per stack trace line. This also limits the crash message length.

To change these default values all you have to do is to set the properties during the initialization:

**Asynchronous**

```javascript
Countly.debug = false;
Countly.app_key = "YOUR_APP_KEY";
Countly.device_id = "1234-1234-1234-1234";
Countly.url = "https://try.count.ly";
Countly.max_key_length = 500;
Countly.max_value_size = 12;
Countly.max_segmentation_values = 23;
Countly.max_breadcrumb_count = 80;
Countly.max_stack_trace_lines_per_thread = 50;
Countly.max_stack_trace_line_length = 300;
```

**Synchronous**

```javascript
Countly.init({
    debug:false,
    app_key:"YOUR_APP_KEY",
    device_id:"1234-1234-1234-1234",
    url: "https://try.count.ly",
    max_key_length: 500,
    max_value_size: 12,
    max_segmentation_values: 23,
    max_breadcrumb_count: 80,
    max_stack_trace_lines_per_thread: 50,
    max_stack_trace_line_length: 300
});
```
