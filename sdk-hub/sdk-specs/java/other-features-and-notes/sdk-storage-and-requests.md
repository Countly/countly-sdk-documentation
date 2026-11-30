---
title: "Java > Other Features and Notes > SDK storage and Requests"
id: 360037813891
url: https://support.countly.com/hc/en-us/articles/360037813891-Java
section: "SDK Specs"
edited_at: 2026-11-30T13:35:26Z
page: ../../java.md
---

### SDK storage and Requests

#### Setting Event Queue Threshold

Events get grouped together and are sent either every minute or after the unsent event count reaches a threshold. By default it is 10. If you would like to change this, call:

```java
config.setEventQueueSizeToSend(6);
```

#### Setting Maximum Request Queue Size

In backend mode, the SDK keeps up to 1000 requests in memory by default, and drops the oldest request when this limit is exceeded. You can change this limit by:

```java
config.setRequestQueueMaxSize(56);
```

Outside backend mode, the stored request queue has no size limit unless the [SDK behavior settings](../../java.md#sdk-behavior-settings) set one. When they do, the SDK drops the oldest requests over that size.
