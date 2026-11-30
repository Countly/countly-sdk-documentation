---
title: "Java > Other Features and Notes > Custom HTTP Header Values"
id: 360037813891
url: https://support.countly.com/hc/en-us/articles/360037813891-Java
section: "SDK Specs"
edited_at: 2026-11-30T13:35:26Z
page: ../../java.md
---

### Custom HTTP Header Values

If you want to include custom header key/value pairs in each network request sent to the Countly server, you can use the addCustomNetworkRequestHeaders method during configuration:

```java
HashMap<String, String> customHeaderValues = new HashMap<>();
customHeaderValues.put("foo", "bar");

config.addCustomNetworkRequestHeaders(customHeaderValues);
```
