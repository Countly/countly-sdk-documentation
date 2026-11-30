---
title: "NodeJS (24.10.X) > View Tracking"
id: 31155373645468
url: https://support.countly.com/hc/en-us/articles/31155373645468-NodeJS-24-10-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:23Z
page: ../nodejs-24-10-x.md
---

## View Tracking

This method allows you to track different parts of your application, called views. You can track how much time is spent on each part of the application.

```javascript
Countly.track_view("viewname");
```

And optionally, as the third parameter, you can provide view segments (key/value pairs) to track together with the view. There is a list of reserved segment keys that should not be used:

- start
- visit
- bounce
- end
- name
- domain
- view
- segment
- platform

```javascript
//Provide view segments
Countly.track_view("viewname", {theme:"red", mode:"fullscreen"});
```
