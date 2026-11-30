---
title: "Web analytics (JavaScript) (20.11) > Tracking a session manually"
id: 4408793793689
url: https://support.countly.com/hc/en-us/articles/4408793793689-Web-analytics-JavaScript-20-11
section: "SDK Archive"
edited_at: 2026-10-01T21:08:16Z
page: ../web-analytics-javascript-20-11.md
---

## Tracking a session manually

### Beginning a session

This method would allow you to control sessions manually. Only use this method if you aren’t planning on calling the track_sessions method and set the *use_session_cookie* setting to false for more granular control of the session.

If **noHeartBeat** is true, then the Countly Web SDK will not automatically extend the session, meaning you would be the one to do it automatically.

**Asynchronous**

```javascript
Countly.q.push(['begin_session']);
```

**Synchronous**

```javascript
Countly.begin_session(noHeartBeat);
```

### Extending a session

The Countly SDK will extend the session itself by default (if **noHeartBeat** was provided in the **begin_session**), but if you have not selected this option, you may then extend it using this method and provide the seconds since the last **begin_session** or **session_duration** call.

**Asynchronous**

```javascript
Countly.q.push(['session_duration', sec]);
```

**Synchronous**

```javascript
Countly.session_duration(sec)
```

### Ending a session

When a visitor is leaving your app or website, you should end their session with this method or by optionally providing the amount of seconds since the last **begin session** or **session_duration** calls, which ever came last.

**Asynchronous**

```javascript
Countly.q.push(['end_session']);
```

**Synchronous**

```javascript
Countly.end_session(sec)
```
