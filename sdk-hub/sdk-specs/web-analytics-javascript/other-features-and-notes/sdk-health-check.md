---
title: "Web analytics (JavaScript) > Other Features and Notes > SDK Health Check"
id: 360037441932
url: https://support.countly.com/hc/en-us/articles/360037441932-Web-analytics-JavaScript
section: "SDK Specs"
edited_at: 2026-11-30T13:08:56Z
page: ../../web-analytics-javascript.md
---

### SDK Health Check

When it starts, the SDK sends one health check request to the Countly server. It reports the SDK's error and warning counts, the status code and error message of the last failed request, and the backoff counts. In offline mode, the SDK sends it after offline mode ends.

From version 26.8.1, you can turn the health check off with the `disable_health_check` init option (default: false):

**Asynchronous**

```javascript
Countly.disable_health_check = true;
```

**Synchronous**

```javascript
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "https://try.count.ly",
  disable_health_check: true
});
```
