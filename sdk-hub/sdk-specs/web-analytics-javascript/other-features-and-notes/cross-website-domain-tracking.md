---
title: "Web analytics (JavaScript) > Other Features and Notes > Cross Website/Domain Tracking"
id: 360037441932
url: https://support.countly.com/hc/en-us/articles/360037441932-Web-analytics-JavaScript
section: "SDK Specs"
edited_at: 2026-11-30T13:08:56Z
page: ../../web-analytics-javascript.md
---

### Cross Website/Domain Tracking

You will need to use the same device_id value on the same user in both places to track the same user across different websites or domains.

This may be achieved by passing the device ID as a URL parameter when transferring a user from one website/domain to the other.

**Simply take the device ID value from Countly.device_id and pass it as a URL parameter named cly_device_id as follows:** [**http://newdomain.com/?cly_device_id=your-user-device-id.**](http://newdomain.com/?cly_device_id=your-user-device-id)

Percent-encode the value, for example with `encodeURIComponent(Countly.get_device_id())`, so that characters such as `@`, `+` or `&` arrive unchanged. The other site uses the ID from the URL only when it has no device ID stored for the visitor yet.
