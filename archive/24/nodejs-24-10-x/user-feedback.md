---
title: "NodeJS (24.10.X) > User Feedback"
id: 31155373645468
url: https://support.countly.com/hc/en-us/articles/31155373645468-NodeJS-24-10-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:23Z
page: ../nodejs-24-10-x.md
---

## User Feedback

If there is any way you can get some user feedback, there is not a simple method to report collected data to Countly.

```javascript
//user feedback
Countly.report_feedback({
  widget_id:"1234567890",
  contactMe: true,
  rating: 5,
  email: "user@domain.com",
  comment: "Very good"
});
```
