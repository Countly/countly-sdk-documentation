---
title: "Web analytics (JavaScript) (25.4.X) > Other Features and Notes > SDK Internal Limits"
id: 25401720887068
url: https://support.countly.com/hc/en-us/articles/25401720887068-Web-analytics-JavaScript-25-4-X
section: "Legacy SDK Docs"
edited_at: 2026-12-01T10:14:29Z
page: ../../web-analytics-javascript-25-4-x.md
---

### SDK Internal Limits

If values or keys provided by the user exceeds certain internal limits, they will be truncated. Please have a look [here](https://support.countly.com/hc/en-us/articles/9290669873305#sdk_internal_limits) for the list of properties effected by these limits.

You can override these internal limits during initialization.

#### Key Length

`max_key_length` - 128 chars by default. Keys that exceed this limit will be truncated.

**Asynchronous**

```javascript
Countly.app_key = "YOUR_APP_KEY";
Countly.url = "YOUR_SERVER_URL";
Countly.max_key_length = 50;
```

**Synchronous**

```javascript
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "YOUR_SERVER_URL",
  max_key_length: 50
});
```

#### Value Size

`max_value_size` - 256 chars by default. Values that exceed this limit will be truncated.

**Asynchronous**

```javascript
Countly.app_key = "YOUR_APP_KEY";
Countly.url = "YOUR_SERVER_URL";
Countly.max_value_size = 12;
```

**Synchronous**

```javascript
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "YOUR_SERVER_URL",
  max_value_size: 12
});
```

#### Segmentation Values

`max_segmentation_values` - 100 dev entries by default. Key/value pairs that exceed this limit in a single event will be removed.

**Asynchronous**

```javascript
Countly.app_key = "YOUR_APP_KEY";
Countly.url = "YOUR_SERVER_URL";
Countly.max_segmentation_values = 67;
```

**Synchronous**

```javascript
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "YOUR_SERVER_URL",
  max_segmentation_values: 67
});
```

#### Breadcrumb Count

`max_breadcrumb_count` - 100 entries by default. If the limit is exceeded, the oldest entry will be removed from stored breadcrumbs.

**Asynchronous**

```javascript
Countly.app_key = "YOUR_APP_KEY";
Countly.url = "YOUR_SERVER_URL";
Countly.max_breadcrumb_count = 45;
```

**Synchronous**

```javascript
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "YOUR_SERVER_URL",
  max_breadcrumb_count: 45
});
```

#### Stack Trace Lines Per Thread

`max_stack_trace_lines_per_thread` - 30 lines by default. Crash stack trace lines that exceed this limit (per thread) will be removed.

**Asynchronous**

```javascript
Countly.app_key = "YOUR_APP_KEY";
Countly.url = "YOUR_SERVER_URL";
Countly.max_stack_trace_lines_per_thread = 23;
```

**Synchronous**

```javascript
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "YOUR_SERVER_URL",
  max_stack_trace_lines_per_thread: 23
});
```

#### Stack Trace Line Length

`max_stack_trace_line_length` - 200 chars by default. Crash stack trace lines that exceed this limit will be truncated.

**Asynchronous**

```javascript
Countly.app_key = "YOUR_APP_KEY";
Countly.url = "YOUR_SERVER_URL";
Countly.max_stack_trace_line_length = 10;
```

**Synchronous**

```javascript
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "YOUR_SERVER_URL",
  max_stack_trace_line_length: 10
});
```
