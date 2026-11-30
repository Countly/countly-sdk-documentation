---
title: "Android (25.1) > Other Features and Notes > Checking If the SDK Has Been Initialized"
id: 19627885653276
url: https://support.countly.com/hc/en-us/articles/19627885653276-Android-25-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:33Z
page: ../../android-25-1.md
---

### Checking If the SDK Has Been Initialized

In case you would like to check if init has been called, you may use the following function:

```java
Countly.sharedInstance().isInitialized();
```
