---
title: "NodeJS > Sessions"
id: 360037442892
url: https://support.countly.com/hc/en-us/articles/360037442892-NodeJS
section: "SDK Specs"
edited_at: 2026-11-30T13:08:58Z
page: ../nodejs.md
---

## Sessions

### Manual Sessions

The SDK does not track sessions automatically. Use the methods below to begin, extend, and end sessions yourself.

If **noHeartBeat** is true, the SDK does not extend the session automatically, and you need to extend it yourself.

```javascript
Countly.begin_session(noHeartBeat);
```

### Extending a Session

By default (if **noHeartBeat** was not provided in **begin_session**) the SDK extends the session itself. If you chose not to, you can extend it with this method and provide the seconds since the last **begin_session** or **session_duration** call, whichever was the last one.

```javascript
Countly.session_duration(sec)
```

### Ending a Session

When a visitor leaves your app, end their session with this method, optionally providing the number of seconds since the last **begin_session** or **session_duration** call, whichever was the last one.

```javascript
Countly.end_session(sec)
```
