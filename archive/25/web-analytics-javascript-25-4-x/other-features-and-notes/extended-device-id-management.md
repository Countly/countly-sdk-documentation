---
title: "Web analytics (JavaScript) (25.4.X) > Other Features and Notes > Extended Device ID Management"
id: 25401720887068
url: https://support.countly.com/hc/en-us/articles/25401720887068-Web-analytics-JavaScript-25-4-X
section: "Legacy SDK Docs"
edited_at: 2026-12-01T10:14:29Z
page: ../../web-analytics-javascript-25-4-x.md
---

### Extended Device ID Management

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
