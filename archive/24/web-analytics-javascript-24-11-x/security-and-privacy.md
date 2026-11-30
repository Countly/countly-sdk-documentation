---
title: "Web analytics (JavaScript) (24.11.X) > Security and Privacy"
id: 18319247815196
url: https://support.countly.com/hc/en-us/articles/18319247815196-Web-analytics-JavaScript-24-11-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:34Z
page: ../web-analytics-javascript-24-11-x.md
---

## Security and Privacy

### Parameter Tamper Protection

You can set an optional `salt` for the checksum calculation of request data which will be sent alongside each request, using the `&checksum` field. You will need to set the exact same `salt` on the Countly server (Management > Applications> Salt for checksum). When the `salt` on the Countly server is set, all requests would be checked for the validity of the `&checksum` field before being processed.

**Asynchronous**

```javascript
Countly.app_key = "YOUR_APP_KEY";
Countly.url = "https://yourdomain.com";
Countly.salt = "your_salt";
// init after
```

**Synchronous**

```javascript
Countly.init({
  app_key: "YOUR_APP_KEY",
  url: "http://yourdomain.com",
  salt: "your_salt"
});
```
