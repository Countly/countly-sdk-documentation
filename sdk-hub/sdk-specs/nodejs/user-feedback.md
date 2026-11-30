---
title: "NodeJS > User Feedback"
id: 360037442892
url: https://support.countly.com/hc/en-us/articles/360037442892-NodeJS
section: "SDK Specs"
edited_at: 2026-11-30T13:08:58Z
page: ../nodejs.md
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
