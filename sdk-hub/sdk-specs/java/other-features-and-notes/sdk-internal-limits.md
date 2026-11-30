---
title: "Java > Other Features and Notes > SDK Internal Limits"
id: 360037813891
url: https://support.countly.com/hc/en-us/articles/360037813891-Java
section: "SDK Specs"
edited_at: 2026-11-30T13:35:26Z
page: ../../java.md
---

### SDK Internal Limits

The SDK can limit the length of the keys you record, so that your application does not send unintentionally large data to the server. Longer keys are truncated. You can check the exact data each limit affects [here](https://support.countly.com/hc/en-us/articles/9290669873305#sdk_internal_limits).

#### Key Length

Limits the length of event keys, view names, segmentation keys, custom user property keys, and the keys of custom user property modifiers. There is no limit by default, and the value must be at least 1:

```java
config.setMaxKeyLength(128);
```

The key length limit of the SDK behavior settings overrides this value. The other internal limits, for value size, segmentation value count, stack trace lines per thread, and stack trace line length, apply only when the SDK behavior settings set them. The breadcrumb count can also be set with `setMaxBreadcrumbCount`. Backend mode does not apply these limits.
