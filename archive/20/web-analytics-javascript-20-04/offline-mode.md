---
title: "Web analytics (JavaScript) (20.04) > Offline mode"
id: 900003463646
url: https://support.countly.com/hc/en-us/articles/900003463646-Web-analytics-JavaScript-20-04
section: "SDK Archive"
edited_at: 2026-10-30T20:43:17Z
page: ../web-analytics-javascript-20-04.md
---

## Offline mode

Some cases do exist when you would like the SDK to collect data but not send it to the server until a certain point. Additionally, this mode allows you to delay providing the device_id property until a later time.

E.g. if you would like to track your users with a custom device_id, such as with your internal customer ID, and you may only receive that value as soon as the user logs in. Yet, you would also like to track what the user did before logging in.

Using offline mode within this context allows you to omit the user merging and server overhead that comes with it, including any possibly skewed aggregation data.

To launch the SDK in offline mode, simply provide the offline_mode config value as true. At this point you may omit providing the device_id value if you would like.

**Asynchronous**

```javascript
Countly.debug = false;
Countly.app_key = "YOUR_APP_KEY";
Countly.url = "https://try.count.ly";
Countly.offline_mode = true;

Countly.init();
```

**Synchronous**

```javascript
Countly.init({
    debug:false,
    app_key:"YOUR_APP_KEY",
    url: "https://try.count.ly",
    offline_mode: true
});
```

Or you can enable offline mode at any point later in the SDK.

**Asynchronous**

```javascript
Countly.q.push(['enable_offline_mode']);
```

**Synchronous**

```javascript
Countly.enable_offline_mode();
```

If you would like to disable offline mode and optionally provide the device_id at a later time, you may do so by adhering to the following:

**Asynchronous**

```javascript
Countly.q.push(['disable_offline_mode', device_id]);
```

**Synchronous**

```java
Countly.disable_offline_mode(device_id);
```
