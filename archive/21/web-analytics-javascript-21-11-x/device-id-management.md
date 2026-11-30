---
title: "Web analytics (JavaScript) (21.11.X) > Device ID management"
id: 6195638333593
url: https://support.countly.com/hc/en-us/articles/6195638333593-Web-analytics-JavaScript-21-11-X
section: "SDK Archive"
edited_at: 2026-10-30T20:43:07Z
page: ../web-analytics-javascript-21-11-x.md
---

## Device ID management

In some cases, you may want to change the ID of the user/device that you provided or Countly automatically generated, e.g. when a user was changed.

**Asynchronous**

```javascript
Countly.q.push(['change_id', "myNewId"]);
```

**Synchronous**

```javascript
Countly.change_id("myNewId");
```

> [!WARNING]
> If device ID is changed without merging and consent was enabled, all previously given consent will be removed. This means that all features will cease to function until new consent has been given again for that new device ID.

In some other cases, you may also need to change a user's device ID in a way so that that server will merge the data of both user IDs (both the new and existing ID you provided) on the server, e.g. when a user used the website without authenticating and recorded some data and then authenticated, and you would like to change the ID to your internal ID of this user to keep tracking it across multiple devices.

This call will merge any data recorded for the current ID and save it as a user with a newly provided ID.

**Asynchronous**

```javascript
Countly.q.push(['change_id', "myNewId", true]);
```

**Synchronous**

```javascript
Countly.change_id("myNewId", true);
```

NOTE: The call will reject invalid device ID values. A valid value is not null, not undefined, of type string and is not an empty string.

### Temporary Device ID (Offline mode)

Some cases do exist when you would like the SDK to collect data but not send it to the server until a certain point. Additionally, this mode allows you to delay providing the device_id property until a later time.

E.g. if you would like to track your users with a custom device_id, such as with your internal customer ID, and you may only receive that value as soon as the user logs in. Yet, you would also like to track what the user did before logging in.

Using offline mode within this context allows you to omit the user merging and server overhead that comes with it, including any possibly skewed aggregation data.

> [!WARNING]
> If offline mode is entered and consent was enabled, all previously given consent will be removed. This means that all features will cease to function until new consent has been given again. Therefore after entering the offline mode, you should reestablish consent again.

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
