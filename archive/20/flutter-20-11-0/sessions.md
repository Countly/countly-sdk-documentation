---
title: "Flutter (20.11.0) > Sessions"
id: 4409295642137
url: https://support.countly.com/hc/en-us/articles/4409295642137-Flutter-20-11-0
section: "SDK Archive"
edited_at: 2026-05-19T16:04:16Z
page: ../flutter-20-11-0.md
---

## Sessions

### Automatic session tracking

To start recording an automatic session tracking you would call:

```javascript
Countly.start();
```

`Countly.start();` will handle the start session, update session and end session automatically.
This is how it works:

- **Start/Begin session Request:** It is sent on `Countly.start();` call and when the app comes back to the foreground from the background, and it includes basic metrics.
- **Update Session Request:** It automatically sends a periodical (60 sec by default) update session request while the app is in the foreground.
- **End Session Request:** It is sent at the end of a session when the app goes to the background or terminates.

If you want to end automatic session tracking you would call:

```javascript
Countly.stop();
```
