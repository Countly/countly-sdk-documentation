---
title: "NodeJS (24.10.X) > Session"
id: 31155373645468
url: https://support.countly.com/hc/en-us/articles/31155373645468-NodeJS-24-10-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:23Z
page: ../nodejs-24-10-x.md
---

## Session

### Manual Sessions

This method would allow you to control sessions manually. Use it only, if you don't call track_sessions method.

If **noHeartBeat** is true, then Countly SDK won't extend session automatically, and you will need to do that manually.

```javascript
Countly.begin_session(noHeartBeat);
```

### Extending a Session

By default (if **noHeartBeat** was not provided in **begin_session**) Countly SDK will extend session itself, but if you chose not to, then you can extend is using this method and provide seconds since last call **begin_session** or **session_duration** call, whatever was the last one.

```javascript
Countly.session_duration(sec)
```

### Ending a Session

When visitor is leaving your app or website, you should end his session with this method, optionally providing amount of seconds since last **begin session** or **session_duration** calls, whatever was the last one.

```javascript
Countly.end_session(sec)
```
