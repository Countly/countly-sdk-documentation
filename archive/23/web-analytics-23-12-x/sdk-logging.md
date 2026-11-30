---
title: "Web analytics (23.12.X) > SDK Logging"
id: 31592459504537
url: https://support.countly.com/hc/en-us/articles/31592459504537-Web-analytics-23-12-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:39Z
page: ../web-analytics-23-12-x.md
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

```xml
Countly.init({
    debug:true,
    app_key:"YOUR_APP_KEY",
    url: "https://try.count.ly",
});
```

For more information on where to find the SDK logs you can check the documentation [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#finding-sdk-logs).
