---
title: "Web analytics (JavaScript) (24.4.X) > SDK Logging"
id: 16876291962012
url: https://support.countly.com/hc/en-us/articles/16876291962012-Web-analytics-JavaScript-24-4-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:37Z
page: ../web-analytics-javascript-24-4-x.md
---

## SDK Logging

The first thing you should do while integrating our SDK is enabling logging. If logging is enabled, then our SDK will print out debug messages about its internal state and encountered problems.

Set debug option to true at the Countly initialization to enable logging:

**Asynchronous**

```xml
//during initialization
Countly.debug = true;
```

**Synchronous**

```javascript
Countly.init({
    debug:true,
    app_key:"YOUR_APP_KEY",
    url: "https://try.count.ly",
});
```

For more information on where to find the SDK logs you can check the documentation [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#finding-sdk-logs).
