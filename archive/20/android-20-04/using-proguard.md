---
title: "Android (20.04) > Using Proguard"
id: 900004313263
url: https://support.countly.com/hc/en-us/articles/900004313263-Android-20-04
section: "SDK Archive"
edited_at: 2026-12-01T10:10:32Z
page: ../android-20-04.md
---

## Using Proguard

Proguard obfuscates the OpenUDID & Countly Messaging classes. If you use OpenUDID or Countly Messaging in your application, you will need to add the following lines to your Proguard rules file:

```java
-keep class org.openudid.** { *; }
-keep class ly.count.android.sdk.** { *; }
```

More info can be found [here](https://developer.android.com/studio/build/shrink-code#keep-code).
