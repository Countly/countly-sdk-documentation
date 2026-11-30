---
title: "Web analytics (JavaScript) (20.11) > Changing Device ID"
id: 4408793793689
url: https://support.countly.com/hc/en-us/articles/4408793793689-Web-analytics-JavaScript-20-11
section: "SDK Archive"
edited_at: 2026-10-01T21:08:16Z
page: ../web-analytics-javascript-20-11.md
---

## Changing Device ID

In some cases, you may want to change the ID of the user/device that you provided or Countly automatically generated, e.g. when a user was changed.

**Asynchronous**

```javascript
Countly.q.push(['change_id', "myNewId"]);
```

**Synchronous**

```javascript
Countly.change_id("myNewId");
```

In some cases, you may also need to change a user's device ID in a way so that that server will merge the data of both user IDs (both the new and existing ID you provided) on the server, e.g. when a user used the website without authenticating and recorded some data and then authenticated, and you would like to change the ID to your internal ID of this user to keep tracking it across multiple devices.

This call will merge any data recorded for the current ID and save it as a user with a newly provided ID.

**Asynchronous**

```javascript
Countly.q.push(['change_id', "myNewId", true]);
```

**Synchronous**

```javascript
Countly.change_id("myNewId", true);
```
