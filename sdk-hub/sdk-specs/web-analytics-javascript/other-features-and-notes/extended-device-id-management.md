---
title: "Web analytics (JavaScript) > Other Features and Notes > Extended Device ID Management"
id: 360037441932
url: https://support.countly.com/hc/en-us/articles/360037441932-Web-analytics-JavaScript
section: "SDK Specs"
edited_at: 2026-11-30T13:08:56Z
page: ../../web-analytics-javascript.md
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

A change without merge also:

- sends the events recorded so far, the duration of the current view and unsaved `userData` changes for the previous device ID,
- ends the previous user's session, and starts a session for the new user only with automatic session tracking (`track_sessions`); with manual sessions, call `begin_session` for the new user,
- exits the content zone and closes the previous user's content; call `content.enterContentZone` again for the new user,
- moves this browser's push subscription from the previous user to the new one.

The other open tabs of your site first send what they recorded under the previous device ID, then continue with the new one.

In some other cases, you may also need to change a user's device ID in a way so that the server will merge the data of both user IDs (both the new and existing ID you provided) on the server, e.g. when a user used the website without authenticating and recorded some data and then authenticated, and you would like to change the ID to your internal ID of this user to keep tracking it across multiple devices.

This call will merge any data recorded for the current ID and save it as a user with a newly provided ID.

**Asynchronous**

```javascript
Countly.q.push(['change_id', "myNewId", true]);
```

**Synchronous**

```javascript
Countly.change_id("myNewId", true);
```

After a change with merge, the SDK holds back requests such as the remote config, A/B testing, feedback widget and content requests until the merge request has reached the server. This way the server moves the data of the previous device ID to the new one instead of combining two users.
