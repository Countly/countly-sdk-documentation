---
title: "Android > Other Features and Notes > Setting Event Queue Threshold"
id: 360037754031
url: https://support.countly.com/hc/en-us/articles/360037754031-Android
section: "SDK Specs"
edited_at: 2026-12-02T01:37:46Z
page: ../../android.md
---

### Setting Event Queue Threshold

Events get grouped together and are sent either every minute or after the unsent event count reaches a threshold. By default it is 100. If you would like to change this, call:

```java
config.setEventQueueSizeToSend(6);
```
