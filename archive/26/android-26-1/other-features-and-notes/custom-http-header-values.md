---
title: "Android (26.1) > Other Features and Notes > Custom HTTP Header Values"
id: 31949019678108
url: https://support.countly.com/hc/en-us/articles/31949019678108-Android-26-1
section: "SDK Archive"
edited_at: 2026-11-19T10:08:37Z
page: ../../android-26-1.md
---

### Custom HTTP Header Values

In case you would like to add custom header key/value pairs to each request sent to the Countly server, you may make the following call:

```java
HashMap<String, String> customHeaderValues = new HashMap<>();
customHeaderValues.put("foo", "bar");

config.addCustomNetworkRequestHeaders(customHeaderValues);
// or after init
Countly.sharedInstance().requestQueue().addCustomNetworkRequestHeaders(customHeaderValues)
```

The provided values will override any previously stored value pairs. In case you would like to erase any previously stored pairs, provide `null`.
