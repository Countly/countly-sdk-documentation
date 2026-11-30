---
title: "Web analytics (JavaScript) (20.11)"
id: 4408793793689
url: https://support.countly.com/hc/en-us/articles/4408793793689-Web-analytics-JavaScript-20-11
section: "SDK Archive"
edited_at: 2026-10-01T21:08:16Z
page: ../web-analytics-javascript-20-11.md
---

# Web analytics (JavaScript) (20.11)

This documentation shows how to install the Countly JS tracker and use Countly to track your web page in detail. It applies to the SDK version 20.11.

> [!NOTE]
> **Older documentation**
>
> To access the documentation for version 20.04 and older, click [here](https://support.count.ly/hc/en-us/articles/900003463646).

In order to track your web server pages, you will need the Countly JavaScript tracking library. This library comes ready & automatically hosted on your Countly server (at [http://yourdomain.com/sdk/web/countly.min.js)](http://yourdomain.com/sdk/web/countly.min.js)) and can be updated via command line. This library also works well with mobile applications that consist of HTML5 views.

Optionally, you may also use package managers to gain access to the library (however, you should not have to as it already comes ready):

**npm**

```bash
npm install countly-sdk-web
```

**bower**

```bash
bower install countly-sdk-web
```

**yarn**

```bash
yarn add countly-sdk-web
```

Before we begin, the following information is meant for those who have examined our mobile SDKs - we can tell that events or tags that are used in mobile SDKs are quite similar to those we use in JavaScript code. For example, it's possible to modify custom property values of user details with modification commands, such as inc, mul, max, or min. Likewise, any event can be easily sent with segmentation.

> [!NOTE]
> **What is an APP KEY?**
>
> You'll see the APP_KEY definition above. This key is generated automatically when you create a website for tracking on the Countly dashboard. Note that an APP KEY is different than the API KEY, which is used to send data via API calls.
>
> To retrieve your APP_KEY, go to Management -> Applications and select your app. Then you will see the App Key field.

![](https://count.ly/images/guide/XmwUJ7VZSF2GConV76xY_app_key.png)

The full page is [web-analytics-javascript-20-11.md](../web-analytics-javascript-20-11.md) (63 KB). Its 19 parts:

1. [Setting up (Recommended asynchronous usage)](setting-up-recommended-asynchronous-usage.md) (5 KB)
2. [Setup properties](setup-properties.md) (4 KB)
3. [Helper methods](helper-methods.md) (13 KB): Track Sessions, Track Pageviews, Overriding view name and URL getters, Track Clicks / Heatmaps (Countly Enterprise), Track Scrolls / Scroll heatmaps (Countly Enterprise), Track link clicks, Track form submissions, Report conversion, and 4 more
4. [Automatically fill user data](automatically-fill-user-data.md) (4 KB): Collect user data from filled forms, Collect user data from Facebook
5. [Events](events.md) (3 KB): Adding an event, Timed Events
6. [User Profiles and Custom data](user-profiles-and-custom-data.md) (4 KB): User details, Modifying custom data
7. [Tracking Javascript error](tracking-javascript-error.md) (2 KB)
8. [Changing Device ID](changing-device-id.md) (1 KB)
9. [GDPR Consent management](gdpr-consent-management.md) (9 KB): Disable tracking until given consent, Features for consent, Managing consent
10. [Remote configuration](remote-configuration.md) (4 KB): Enabling Remote configuration, Receiving configuration values, Reloading configuration values
11. [Performance monitoring](performance-monitoring.md) (3 KB)
12. [Tracking a session manually](tracking-a-session-manually.md) (2 KB): Beginning a session, Extending a session, Ending a session
13. [Offline mode](offline-mode.md) (2 KB)
14. [Multiple trackers on the same domain](multiple-trackers-on-the-same-domain.md) (2 KB)
15. [Cross website/domain tracking](cross-website-domain-tracking.md) (1 KB)
16. [Using the Web SDK in Webview](using-the-web-sdk-in-webview.md) (3 KB)
17. [Tracking users with Javascript disabled](tracking-users-with-javascript-disabled.md) (2 KB)
18. [Tracked cookie list and explanations](tracked-cookie-list-and-explanations.md) (1 KB)
19. [Symbolication](symbolication.md) (2 KB)
