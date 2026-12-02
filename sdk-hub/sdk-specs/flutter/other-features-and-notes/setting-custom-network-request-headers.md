---
title: "Flutter > Other Features and Notes > Setting Custom Network Request Headers"
id: 360037944212
url: https://support.countly.com/hc/en-us/articles/360037944212-Flutter
section: "SDK Specs"
edited_at: 2026-12-02T01:37:51Z
page: ../../flutter.md
---

### Setting Custom Network Request Headers

If you need to include custom network request headers in the requests sent by the SDK, you can easily add them using the following method.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setCustomNetworkRequestHeaders({'customHeaderKey': 'customHeaderValue'});
```

To add headers after init, use:

```java
Countly.instance.addCustomNetworkRequestHeaders({'customHeaderKey': 'customHeaderValue'});
```

This allows you to specify any headers your application requires for enhanced functionality or security.
