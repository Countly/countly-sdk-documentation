---
title: "Android > Other Features and Notes > Checking If the SDK Has Been Initialized"
id: 360037754031
url: https://support.countly.com/hc/en-us/articles/360037754031-Android
section: "SDK Specs"
edited_at: 2026-11-30T13:15:31Z
page: ../../android.md
---

### Checking If the SDK Has Been Initialized

In case you would like to check if init has been called, you may use the following function:

```java
Countly.sharedInstance().isInitialized();
```
