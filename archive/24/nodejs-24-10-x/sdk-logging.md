---
title: "NodeJS (24.10.X) > SDK Logging"
id: 31155373645468
url: https://support.countly.com/hc/en-us/articles/31155373645468-NodeJS-24-10-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:23Z
page: ../nodejs-24-10-x.md
---

## SDK Logging

If you encounter a problem or want to see if everything is working smoothly just turning on the logs during the initialization is all you really need. You can do so by setting the debug flag as true, during the init. This way you can see the inner workings of the Countly from your console.

```javascript
var Countly = require('countly-sdk-nodejs');

Countly.init({
  app_key: "YOUR-APP-KEY",
  url: "https://your_server_url/",
  debug: true
});
```

But sometimes you might want to see the logs only for a small time frame or some particular operation. In those situations, you can simply use setLoggingEnabled function to turn the logs on or off as you wish, just like this:

```javascript
//to turn on the logs
Countly.setLoggingEnabled(true);

//some code in between
//<...>

//to turn off the logs
Countly.setLoggingEnabled(false);
```
