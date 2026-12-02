---
title: "Flutter > Other Features and Notes > Setting an event queue threshold"
id: 360037944212
url: https://support.countly.com/hc/en-us/articles/360037944212-Flutter
section: "SDK Specs"
edited_at: 2026-12-02T01:37:51Z
page: ../../flutter.md
---

### Setting an event queue threshold

In Android and iOS, events get grouped together and are sent either every minute or after the unsent event count reaches a threshold. By default it is 100. If you would like to change this, call:

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setEventQueueSizeToSend(6);
```

On the web, the SDK sends the recorded events with its heartbeat, every half second, and this value sets how many events one request can carry (default 100).
