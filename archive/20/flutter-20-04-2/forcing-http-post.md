---
title: "Flutter (20.04.2) > Forcing HTTP POST"
id: 900005264923
url: https://support.countly.com/hc/en-us/articles/900005264923-Flutter-20-04-2
section: "SDK Archive"
edited_at: 2026-05-19T16:04:48Z
page: ../flutter-20-04-2.md
---

## Forcing HTTP POST

If the data sent to the server is short enough, the SDK will use HTTP GET requests. In case you want an override so that HTTP POST is used in all cases, call the `setHttpPostForced` function after you called `init`. You can use the same function later in the app's life cycle to disable the override. This function has to be called every time the app starts.

```javascript
 Countly.setHttpPostForced(true); // default is false
```
