---
title: "iOS, watchOS, tvOS & macOS (26.1) > Other Features and Notes > SDK Internal Limits"
id: 31218713837468
url: https://support.countly.com/hc/en-us/articles/31218713837468-iOS-watchOS-tvOS-macOS-26-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:23Z
page: ../../ios-watchos-tvos-macos-26-1.md
---

### SDK Internal Limits

Countly SDKs have internal limits to prevent users from unintentionally sending large amounts of data to the server. If these limits are exceeded, the data will be truncated to keep it within the limit. You can check the exact parameters these limits effect from [here](https://support.countly.com/hc/en-us/articles/9290669873305#sdk_internal_limits).

#### Key Length

Limits the maximum size of all user set keys (default: 128 chars):

**Objective-C**

```objectivec
[config.sdkInternalLimits setMaxKeyLength:150];
```

**Swift**

```swift
config.sdkInternalLimits().setMaxKeyLength(150);
```

#### Value Size

Limits the size of all user set string segmentation (or their equivalent) values (default: 256 chars):

**Objective-C**

```objectivec
[config.sdkInternalLimits setMaxValueSize:200];
```

**Swift**

```swift
config.sdkInternalLimits().setMaxValueSize(200);
```

#### Picture Value Size

As of version 26.1.2, this limits the size of user profile picture URLs and picture paths independently of the general value size limit (default: 4096 chars):

**Objective-C**

```objectivec
[config.sdkInternalLimits setMaxValueSizePicture:2048];
```

**Swift**

```swift
config.sdkInternalLimits().setMaxValueSizePicture(2048);
```

#### Segmentation Values

Limits the amount of user set segmentation key-value pairs (default: 100 entries):

**Objective-C**

```objectivec
[config.sdkInternalLimits setMaxSegmentationValues:120];
```

**Swift**

```swift
config.sdkInternalLimits().setMaxSegmentationValues(120);
```

#### Breadcrumb Count

Limits the amount of user set breadcrumbs that can be recorded (default: 100 entries, exceeding this deletes the oldest one):

**Objective-C**

```objectivec
[config.sdkInternalLimits setMaxBreadcrumbCount:120];
```

**Swift**

```swift
config.sdkInternalLimits().setMaxBreadcrumbCount(120);
```

#### Stack Trace Lines Per Thread

Limits the stack trace lines that would be recorded per thread (default: 30 lines):

**Objective-C**

```objectivec
[config.sdkInternalLimits setMaxStackTraceLinesPerThread:50];
```

**Swift**

```swift
config.sdkInternalLimits().setMaxStackTraceLinesPerThread(50);
```

#### Stack Trace Line Length

Limits the characters that are allowed per stack trace line (default: 200 chars):

**Objective-C**

```objectivec
[config.sdkInternalLimits setMaxStackTraceLineLength:300];
```

**Swift**

```swift
config.sdkInternalLimits().setMaxStackTraceLineLength(300);
```
