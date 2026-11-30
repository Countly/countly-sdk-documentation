---
title: "Web analytics (JavaScript) (20.04) > Tracked cookie list and explanations"
id: 900003463646
url: https://support.countly.com/hc/en-us/articles/900003463646-Web-analytics-JavaScript-20-04
section: "SDK Archive"
edited_at: 2026-10-30T20:43:17Z
page: ../web-analytics-javascript-20-04.md
---

## Tracked cookie list and explanations

By default, Countly Web SDK uses local storage to keep information between page views, but if local storage is not available, Web SDK will try to fallback to cookies.

- **cly_queue** - a queue of requests that will be made to the server and acknowledged
- **cly_event** - a queue of events reported by SDK
- **cly_remote_configs** - cached remote config from server
- **cly_ignore** - ignore the user and do not track anything if this is set to true
- **cly_id** - current user's device id
- **cly_cmp_id** - last campaign id user came from
- **cly_cmp_uid** - user identifier for last campaign
- **cly_session** - timestamp when the last session started so we would not call begin_session on each page load
- **cly_token** - token passed for retrieving heat map data from the server
- **cly_old_token** - to detect token expiration and reset for action map data
