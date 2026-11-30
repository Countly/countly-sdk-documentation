---
title: "Web analytics (JavaScript) (26.1.X) > SDK Logging"
id: 31070611366172
url: https://support.countly.com/hc/en-us/articles/31070611366172-Web-analytics-JavaScript-26-1-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:24Z
page: ../web-analytics-javascript-26-1-x.md
---

## SDK Logging

If logging is enabled, then our SDK will print out debug messages about its internal state (events it's recording and sending) and encountered problems.

Set debug option to true at the Countly initialization to enable logging:

**Asynchronous**

```javascript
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

For more information on where to find the SDK logs you can check the documentation [here](https://support.countly.com/hc/en-us/articles/900000908046-Getting-Started-with-SDKs#h_01HABSX9KXC5S8Q1NQWDZ33HXC).
