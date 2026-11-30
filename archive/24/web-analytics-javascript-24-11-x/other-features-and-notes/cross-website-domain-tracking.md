---
title: "Web analytics (JavaScript) (24.11.X) > Other Features and Notes > Cross Website/Domain Tracking"
id: 18319247815196
url: https://support.countly.com/hc/en-us/articles/18319247815196-Web-analytics-JavaScript-24-11-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:34Z
page: ../../web-analytics-javascript-24-11-x.md
---

### Cross Website/Domain Tracking

You will need to use the same device_id value on the same user in both places to track the same user across different websites or domains.

This may be achieved by passing the device ID as a URL parameter when transferring a user from one website/domain to the other.

**Simply take the device ID value from Countly.device_id and pass it as a URL parameter named cly_device_id as follows:** [**http://newdomain.com/?cly_device_id=your-user-device-id.**](http://newdomain.com/?cly_device_id=your-user-device-id)
