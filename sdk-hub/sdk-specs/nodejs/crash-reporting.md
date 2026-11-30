---
title: "NodeJS > Crash Reporting"
id: 360037442892
url: https://support.countly.com/hc/en-us/articles/360037442892-NodeJS
section: "SDK Specs"
edited_at: 2026-11-30T13:08:58Z
page: ../nodejs.md
---

## Crash Reporting

Countly also provides a way to track NodeJS errors on your server.

To automatically capture and report JavaScript errors on your server, call the following function:

```javascript
Countly.track_errors()
```

An uncaught exception is then recorded as a fatal crash. The SDK stores the crash right away and ends the process with exit code 1, as Node.js does without the SDK. The crash is sent at the next start.

An unhandled promise rejection is recorded as a non-fatal error, and the process keeps running. Without the SDK, Node.js 15 and newer end the process on an unhandled rejection.

You can additionally, add more segments or properties/values to track with error reports, by providing an object with key/values to add to error reports.

```javascript
Countly.track_errors({
  "facebook_sdk": "2.3",
  "jquery": "1.8"
})
```

Apart from reporting unhandled errors automatically, you can also report handled exceptions to server too, so you can figure out how and even if you need to handle them later on. And optionally you can again provide custom segments to be used in the report (or use the ones provided with **track_error** method as default ones).

**Countly.log_error(error, segments);**

```javascript
try{
  //do something here
}
catch(ex){
  //report error to Countly
  Countly.log_error(ex);
}
```

To better understand what happened prior to getting an error, you can leave out breadcrumbs through out the code, on different actions. This breadcrumb will be then combined in single log and reported to server too.

```javascript
Countly.add_log("user clicked button a");
```
