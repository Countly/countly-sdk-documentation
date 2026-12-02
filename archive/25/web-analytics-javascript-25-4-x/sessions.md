---
title: "Web analytics (JavaScript) (25.4.X) > Sessions"
id: 25401720887068
url: https://support.countly.com/hc/en-us/articles/25401720887068-Web-analytics-JavaScript-25-4-X
section: "Legacy SDK Docs"
edited_at: 2026-12-01T10:14:29Z
page: ../web-analytics-javascript-25-4-x.md
---

## Sessions

Sessions are the continuous time blocks that indicates the user interacts with your website. Each recorded interaction after a session starts will be recorded under that session until a new session starts.

### Automatic Session Tracking

To leave session tracking logic to the SDK you can just call:

**Asynchronous**

```javascript
Countly.q.push(['track_sessions']);
```

**Synchronous**

```javascript
Countly.track_sessions();
```

### Manual Sessions

If you need a custom session logic then you can use manual session methods to:

- Starting a session at the beginning
- Marking the end of a session

Only use the methods below if you aren’t planning on using the automatic session tracking and set the `use_session_cookie` setting to false during init for more granular control of the session.

SDK will automatically report elapsed session duration with 60 seconds intervals (this can be modified during init with `session_update` config option).

**Beginning a Session**

To begin a session:

**Asynchronous**

```javascript
Countly.q.push(['begin_session']);
```

**Synchronous**

```javascript
Countly.begin_session();
```

**Ending a session**

To end a session:

**Asynchronous**

```javascript
Countly.q.push(['end_session']);
```

**Synchronous**

```javascript
Countly.end_session(sec)
```
