---
title: "Web analytics (JavaScript) (20.11) > Tracking Javascript error"
id: 4408793793689
url: https://support.countly.com/hc/en-us/articles/4408793793689-Web-analytics-JavaScript-20-11
section: "SDK Archive"
edited_at: 2026-10-01T21:08:16Z
page: ../web-analytics-javascript-20-11.md
---

## Tracking Javascript error

Countly also provides a way for tracking JavaScript errors on your websites.

Select the following function to automatically capture and report JavaScript errors on your website:

**Asynchronous**

```javascript
Countly.q.push(['track_errors'])
```

**Synchronous**

```javascript
Countly.track_errors()
```

Additionally, you may add more segments or properties/values to track with error reports by providing an object with a key/values to add to the error reports.

**Asynchronous**

```javascript
Countly.q.push(['track_errors', {
  "facebook_sdk": "2.3",
  "jquery": "1.8"
}])
```

**Synchronous**

```javascript
Countly.track_errors({
  "facebook_sdk": "2.3",
  "jquery": "1.8"
})
```

Apart from automatically reporting unhandled errors, you may also report handled exceptions to the server, so you may figure out how to handle them later on (or if you even need to figure out how to handle them later on). Optionally, you may once again provide the custom segments to be used in the report (or use the ones provided with the **track_error** method as default ones).

**Countly.log_error (error, segments):**

**Asynchronous**

```javascript
try{
  //do something here
}
catch(ex){
  //report error to Countly
  Countly.q.push(['log_error', ex]);
}
```

**Synchronous**

```javascript
try{
  //do something here
}
catch(ex){
  //report error to Countly
  Countly.log_error(ex);
}
```

To better understand what your users did prior to receiving an error, you may leave breadcrumbs throughout the code on different user actions. These breadcrumbs will then be combined in a single log and reported to the server as well.

**Asynchronous**

```javascript
Countly.q.push(['add_log', "user clicked button a"]);
```

**Synchronous**

```javascript
Countly.add_log("user clicked button a");
```
