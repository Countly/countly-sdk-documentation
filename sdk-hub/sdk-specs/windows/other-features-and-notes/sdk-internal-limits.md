---
title: "Windows > Other Features and Notes > SDK Internal Limits"
id: 360037754691
url: https://support.countly.com/hc/en-us/articles/360037754691-Windows
section: "SDK Specs"
edited_at: 2026-12-28T09:27:00Z
page: ../../windows.md
---

### SDK Internal Limits

SDK does have configurable fields to manipulate the internal SDK value and key limits. If values or keys provided by the user, would exceed the limits, they would be truncated. [Here](https://support.countly.com/hc/en-us/articles/9290669873305#sdk_internal_limits) are the details of these configurable fields.

#### Key Length

**MaxKeyLength -** (int) Maximum size of all string keys. The default value is **128**.

```csharp
//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "YOUR_SERVER_URL";
cc.appKey = "YOUR_APP_KEY";
cc.MaxKeyLength = 128;

//initialize the SDK with your preferences
Countly.Instance.Init(cc);
```

#### Value Size

**MaxValueSize -** (int) Maximum size of all values in our key-value pairs. The default value is **256**.

```csharp
//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "YOUR_SERVER_URL";
cc.appKey = "YOUR_APP_KEY";
cc.MaxValueSize = 128;

//initialize the SDK with your preferences
Countly.Instance.Init(cc);
```

#### Segmentation Values

**MaxSegmentationValues -** (int) Max amount of custom (dev provided) segmentation in one event. The default value is **100**.

```csharp
//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "YOUR_SERVER_URL";
cc.appKey = "YOUR_APP_KEY";
cc.MaxSegmentationValues = 23;

//initialize the SDK with your preferences
Countly.Instance.Init(cc);
```

#### Breadcrumb Count

**MaxBreadcrumbCount -** (int) maximum amount of breadcrumbs. The default value is **100**.

```csharp
//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "YOUR_SERVER_URL";
cc.appKey = "YOUR_APP_KEY";
cc.MaxBreadcrumbCount = 50;

//initialize the SDK with your preferences
Countly.Instance.Init(cc);
```

#### Stack Trace Lines Per Thread

**MaxStackTraceLinesPerThread -** (int) Limits how many stack trace lines would be recorded per thread. The default value is **30**.

```csharp
//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "YOUR_SERVER_URL";
cc.appKey = "YOUR_APP_KEY";
cc.MaxStackTraceLinesPerThread = 10;

//initialize the SDK with your preferences
Countly.Instance.Init(cc);
```

#### Stack Trace Line Length

**MaxStackTraceLineLength -** (int) Limits how many characters are allowed per stack trace line. The default value is **200**.

```csharp
//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "YOUR_SERVER_URL";
cc.appKey = "YOUR_APP_KEY";
cc.MaxStackTraceLineLength = 128;

//initialize the SDK with your preferences
Countly.Instance.Init(cc);
```
