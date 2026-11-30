---
title: "Android (26.1) > Other Features and Notes > Setting Event Queue Threshold"
id: 31949019678108
url: https://support.countly.com/hc/en-us/articles/31949019678108-Android-26-1
section: "SDK Archive"
edited_at: 2026-11-19T10:08:37Z
page: ../../android-26-1.md
---

### Setting Event Queue Threshold

Events get grouped together and are sent either every minute or after the unsent event count reaches a threshold. By default it is 10. If you would like to change this, call:

```java
config.setEventQueueSizeToSend(6);
```
