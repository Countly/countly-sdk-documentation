---
title: "Web analytics (JavaScript) (25.4.X) > Other Features and Notes > Setting Maximum Request Queue Size"
id: 25401720887068
url: https://support.countly.com/hc/en-us/articles/25401720887068-Web-analytics-JavaScript-25-4-X
section: "Legacy SDK Docs"
edited_at: 2026-11-03T19:15:28Z
page: ../../web-analytics-javascript-25-4-x.md
---

### Setting Maximum Request Queue Size

When you initialize Countly, you can specify a value for the queue_size flag. This flag limits the number of requests that can be stored in the request queue when the Countly server is unavailable or experiencing connection problems.

If the server is down, requests sent to it will be queued on the device. If the number of queued requests becomes excessive, it can cause problems with delivering the requests to the server, and can also take up valuable storage space on the device. To prevent this from happening, the queue_size flag limits the number of requests that can be stored in the queue.

If the number of requests in the queue reaches the queue_size limit, the oldest requests in the queue will be dropped, and the newest requests will take their place. This ensures that the queue doesn't become too large, and that the most recent requests are prioritized for delivery.

If you do not specify a value for the queue_size flag, the default setting of 1,000 will be used.

**Asynchronous**

```javascript
Countly.queue_size = 5000;
```

**Synchronous**

```javascript
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "https://try.count.ly",
  queue_size: 5000
});
```
