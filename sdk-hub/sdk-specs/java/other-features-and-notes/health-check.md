---
title: "Java > Other Features and Notes > Health Check"
id: 360037813891
url: https://support.countly.com/hc/en-us/articles/360037813891-Java
section: "SDK Specs"
edited_at: 2026-11-30T13:35:26Z
page: ../../java.md
---

### Health Check

Once per initialization, the SDK sends a health check request to the Countly Server, which shows it in SDK Manager. It reports how many warnings and errors the SDK logged, the last request the server refused, how often the SDK paused for a slow server, how often its session, event, view, and crash methods were called, and which known problems occurred. It carries no data that your application recorded. With the `Config.Feature.Sessions` consent, it also sends the application version. While consent is required, the calls of a feature are counted only with that feature's consent. The health check is not sent in backend mode. To disable it:

```java
config.disableHealthCheck();
```
