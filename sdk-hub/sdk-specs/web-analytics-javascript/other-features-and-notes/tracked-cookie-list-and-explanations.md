---
title: "Web analytics (JavaScript) > Other Features and Notes > Tracked Cookie List and Explanations"
id: 360037441932
url: https://support.countly.com/hc/en-us/articles/360037441932-Web-analytics-JavaScript
section: "SDK Specs"
edited_at: 2026-12-03T06:39:45Z
page: ../../web-analytics-javascript.md
---

### Tracked Cookie List and Explanations

By default, Countly Web SDK uses local storage to keep information between page views, but if local storage is not available, Web SDK will try to fallback to cookies. While a page is open, the events and requests it has not sent yet are kept in its tab's session storage. The keys start with your app key, and with your namespace if you set one, for example `YOUR_APP_KEY/cly_id`.

- **cly_queue** - in session storage, the requests of the tab that are not sent yet; in local storage, the requests that wait for a tab of your site to send them
- **cly_event** - a queue of events reported by SDK
- **cly_handover** - tells the other open tabs of your site that the device ID or the user's profile changed
- **cly_remote_configs** - cached remote config from server
- **cly_ignore** - ignore the user and do not track anything if this is set to true
- **cly_id** - current user's device id
- **cly_id_type** - current user's device id type
- **cly_cmp_id** - last campaign id user came from
- **cly_cmp_uid** - user identifier for last campaign
- **cly_session** - when the current session expires, so that the next page continues the session instead of starting a new one
- **cly_token** - token passed for retrieving heat map data from the server
- **cly_old_token** - to detect token expiration and reset for action map data
- **cly_config** - the SDK behavior settings last received from the server
- **cly_fb_widgets** - the rating widgets enabled with `enableRatingWidgets`
- **cly_hc_error_count**, **cly_hc_warning_count**, **cly_hc_status_code**, **cly_hc_error_message**, **cly_hc_backoff_count**, **cly_hc_consecutive_backoff_count** - counters for the SDK's health check
- **cly_push_endpoint**, **cly_push_vapid_key**, **cly_push_scope** - the push subscription registered for this browser
- **cly_push_session_token** - the push token sent in the current session, so that it is not sent again
- **cly_push_opt_out** - set when push notifications were turned off with `disable_push_notifications` or `opt_out`
- **cly_push_merged_ids** - up to 20 device IDs merged into other ones, so that notification clicks recorded for a merged device ID count for the new one

Countly's push service worker keeps the notification clicks it has not reported yet, and the server details it needs to report them, in an IndexedDB database named `countly_push`.
