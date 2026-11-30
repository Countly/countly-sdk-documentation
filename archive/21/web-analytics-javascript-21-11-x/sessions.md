---
title: "Web analytics (JavaScript) (21.11.X) > Sessions"
id: 6195638333593
url: https://support.countly.com/hc/en-us/articles/6195638333593-Web-analytics-JavaScript-21-11-X
section: "SDK Archive"
edited_at: 2026-10-30T20:43:07Z
page: ../web-analytics-javascript-21-11-x.md
---

## Sessions

### Automatic session tracking

This method will automatically track user sessions by calling begin, extend, and end session methods.

**Asynchronous**

```javascript
Countly.q.push(['track_sessions']);
```

**Synchronous**

```javascript
Countly.track_sessions();
```

### Manual sessions

**Beginning a session**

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

**Extending a session**

The Countly SDK will extend the session itself by default (if **noHeartBeat** was provided in the **begin_session**), but if you have not selected this option, you may then extend it using this method and provide the seconds since the last **begin_session** or **session_duration** call.

**Asynchronous**

```javascript
Countly.q.push(['session_duration', sec]);
```

**Synchronous**

```javascript
Countly.session_duration(sec)
```

**Ending a session**

When a visitor is leaving your app or website, you should end their session with this method or by optionally providing the amount of seconds since the last **begin session** or **session_duration** calls, which ever came last.

**Asynchronous**

```javascript
Countly.q.push(['end_session']);
```

**Synchronous**

```javascript
Countly.end_session(sec)
```
