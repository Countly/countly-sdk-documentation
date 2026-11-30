---
title: "Android (26.1) > Other Features and Notes > SDK Internal Limits"
id: 31949019678108
url: https://support.countly.com/hc/en-us/articles/31949019678108-Android-26-1
section: "SDK Archive"
edited_at: 2026-11-19T10:08:37Z
page: ../../android-26-1.md
---

### SDK Internal Limits

Countly SDKs have internal limits to prevent users from unintentionally sending large amounts of data to the server. If these limits are exceeded, the data will be truncated to keep it within the limit. You can check the exact parameters these limits affect from [here](https://support.countly.com/hc/en-us/articles/9290669873305#sdk_internal_limits).

#### Key Length

Limits the maximum size of all user set keys (default: 128 chars):

```java
CountlyConfig config = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.sdkInternalLimits.setMaxKeyLength(32);
```

#### Value Size

Limits the size of all user-set string segmentation (or their equivalent) values (default: 256 chars):

```java
CountlyConfig config = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.sdkInternalLimits.setMaxValueSize(128);
```

#### Segmentation Values

Limits the amount of user-set segmentation key-value pairs (default: 100 entries):

```java
CountlyConfig config = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.sdkInternalLimits.setMaxSegmentationValues(50);
```

#### Breadcrumb Count

Limits the amount of user-set breadcrumbs that can be recorded (default: 100 entries, exceeding this deletes the oldest one):

```java
CountlyConfig config = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.sdkInternalLimits.setMaxBreadcrumbCount(50);
```

#### Stack Trace Lines Per Thread

Limits the stack trace lines that would be recorded per thread (default: 30 lines):

```java
CountlyConfig config = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.sdkInternalLimits.setMaxStackTraceLinesPerThread(10);
```

#### Stack Trace Line Length

Limits the characters that are allowed per stack trace line (default: 200 chars):

```java
CountlyConfig config = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.sdkInternalLimits.setMaxStackTraceLineLength(100);
```
