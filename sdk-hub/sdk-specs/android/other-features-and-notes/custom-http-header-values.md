---
title: "Android > Other Features and Notes > Custom HTTP Header Values"
id: 360037754031
url: https://support.countly.com/hc/en-us/articles/360037754031-Android
section: "SDK Specs"
edited_at: 2026-11-30T13:15:31Z
page: ../../android.md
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

The SDK copies the headers given in the config during initialization, so later changes to that map are not picked up. To add or override headers after initialization, use `requestQueue().addCustomNetworkRequestHeaders`. It ignores a `null` or empty map, and it cannot remove a header.
