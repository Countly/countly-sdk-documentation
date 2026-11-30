---
title: "Web analytics (JavaScript) > SDK Logging"
id: 360037441932
url: https://support.countly.com/hc/en-us/articles/360037441932-Web-analytics-JavaScript
section: "SDK Specs"
edited_at: 2026-11-30T13:08:56Z
page: ../web-analytics-javascript.md
---

## SDK Logging

If logging is enabled, then our SDK will print out debug messages about its internal state (events it's recording and sending) and encountered problems.

Set debug option to true at the Countly initialization to enable logging:

**Asynchronous**

```javascript
Countly.debug = true;
```

**Synchronous**

```javascript
Countly.init({
    debug:true,
    app_key:"YOUR_APP_KEY",
    url: "https://try.count.ly",
});
```

For more information on where to find the SDK logs you can check the documentation [here](https://support.countly.com/hc/en-us/articles/21273428876700#h_01HABSX9KXC5S8Q1NQWDZ33HXC).

### SDK Log Gathering

If a user reports a problem you cannot reproduce, you can ask the SDK on that user's device to send its own log lines to your Countly server. Start log gathering for the user from their profile on your dashboard (Open SDK Debugger in the profile's menu). The request reaches the SDK with the SDK behavior settings, so gathering starts the next time the SDK starts on that device (when the user loads a page of your site), and stopping works the same way. While gathering is on, the SDK uploads the lines in batches, at least once a minute.

Log gathering works whether `debug` is enabled or not. When consent is required, a line is sent only once the consent of the feature it comes from is given, for example `events` for the lines of `add_event`. Lines that belong to no feature, such as those of the SDK's start-up, need both the `events` and the `users` consent. Lines without their consent wait in memory until it is given.

> [!NOTE]
> Log lines can contain what the SDK processes, such as event segmentation, user details and the device ID. Nothing is gathered unless someone starts log gathering for that user on your dashboard. Log gathering needs Countly server 26.01.8 or later.

### Connection Test

When data from a user does not reach your server, a connection test shows which Countly endpoints that user's browser can reach. Request it from the user's profile on your dashboard (Open SDK Debugger, then Connection test). The request expires after 60 minutes, and the SDK picks it up the next time it starts on that device.

The SDK then makes a short series of requests to your Countly server, one after another, and reports for each endpoint whether it answered, with the HTTP status and the response time. These requests carry no app key, device ID or user data, so most of them get an HTTP 400 answer, which counts as reachable, and they need no consent. A path that a proxy, firewall or ad blocker blocks shows as failed in the result. Connection tests need Countly server 26.01.8 or later.

To turn off log gathering and connection tests, together with all other SDK behavior settings, set `disable_sdk_behavior_settings_updates` to true at init.
