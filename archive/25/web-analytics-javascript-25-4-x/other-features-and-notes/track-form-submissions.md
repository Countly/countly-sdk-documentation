---
title: "Web analytics (JavaScript) (25.4.X) > Other Features and Notes > Track Form Submissions"
id: 25401720887068
url: https://support.countly.com/hc/en-us/articles/25401720887068-Web-analytics-JavaScript-25-4-X
section: "Legacy SDK Docs"
edited_at: 2026-11-03T19:15:28Z
page: ../../web-analytics-javascript-25-4-x.md
---

### Track Form Submissions

This method will automatically track form submissions and collect form data. It will then input values in the form and report them as a Event with the **formSubmit** key.

All forms will automatically be tracked by default for the entire page, but you may provide the parent node as a parameter for which to track forms.

The second parameter controls whether to collect hidden inputs or not. Hidden inputs are not collected by default.

**Asynchronous**

```javascript
//will not collect hidden inputs
Countly.q.push(['track_forms']);

//will collect hidden inputs
Countly.q.push(['track_forms', null, true]);
```

**Synchronous**

```javascript
//will not collect hidden inputs
Countly.track_forms();

//will collect hidden inputs
Countly.track_forms(null, true);
```
