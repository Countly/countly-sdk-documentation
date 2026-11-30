---
title: "NodeJS > View Tracking"
id: 360037442892
url: https://support.countly.com/hc/en-us/articles/360037442892-NodeJS
section: "SDK Specs"
edited_at: 2026-11-30T13:08:58Z
page: ../nodejs.md
---

## View Tracking

This method allows you to track different parts of your application, called views. You can track how much time is spent on each part of the application.

```javascript
Countly.track_view("viewname");
```

And optionally, as the second parameter, you can provide view segments (key/value pairs) to track together with the view. There is a list of reserved segment keys that should not be used:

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
