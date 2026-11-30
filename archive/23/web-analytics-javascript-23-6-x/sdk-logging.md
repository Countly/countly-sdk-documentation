---
title: "Web analytics (JavaScript) (23.6.X) > SDK Logging"
id: 26125729715737
url: https://support.countly.com/hc/en-us/articles/26125729715737-Web-analytics-JavaScript-23-6-X
section: "SDK Archive"
edited_at: 2026-11-24T14:45:36Z
page: ../web-analytics-javascript-23-6-x.md
---

## SDK Logging

The first thing you should do while integrating our SDK is enabling logging. If logging is enabled, then our SDK will print out debug messages about its internal state and encountered problems.

Set debug option to true at the Countly initialization to enable logging:

**Asynchronous**

```html
//during initialization
Countly.debug = true;
```

**Synchronous**

```html
Countly.init({
    debug:true,
    app_key:"YOUR_APP_KEY",
    url: "https://try.count.ly",
});
```

For more information on where to find the SDK logs you can check the documentation [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#finding-sdk-logs).
