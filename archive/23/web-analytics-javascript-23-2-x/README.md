---
title: "Web analytics (JavaScript) (23.2.X)"
id: 21184260797721
url: https://support.countly.com/hc/en-us/articles/21184260797721-Web-analytics-JavaScript-23-2-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:44Z
page: ../web-analytics-javascript-23-2-x.md
---

# Web analytics (JavaScript) (23.2.X)

This documentation shows how to install the Countly JS tracker and use Countly to track your web page in detail. It applies to the SDK version 23.02.X.

> [!NOTE]
> Click [here,](https://support.count.ly/hc/en-us/articles/360037236571-Downloading-and-Installing-SDKs#web-sdk)to access the documentation for older SDK versions.

Countly can run with all browsers that supports ECMAScript 5. Minimum versions of major internet browsers that fully support ES5 are:

| IE | Edge | Firefox | Firefox (Android) | Opera | Opera (Mobile) | Safari | Safari (iOS) | Chrome | Chrome (Android) |
|---|---|---|---|---|---|---|---|---|---|
| 10 | 12 | 21 | 96 | 15 | 64 | 6 | 6 | 23 | 98 |

If you want to get the Countly Web SDK codebase locally you can go to the github repo [here](https://github.com/Countly/countly-sdk-web) and download it inside your project folder by executing the lines:

```javascript
git clone https://github.com/Countly/countly-sdk-web.git
```

Additionally to see example integrations of Countly Web SDK within some popular front-end frameworks, you can reach our AngularJS and ReactJS examples from [here](https://github.com/Countly/countly-sdk-web/tree/master/examples/Angular) and [here](https://github.com/Countly/countly-sdk-web/tree/master/examples/react) respectively.

The full page is [web-analytics-javascript-23-2-x.md](../web-analytics-javascript-23-2-x.md) (100 KB). Its 15 parts:

1. [Adding the SDK to the Project](adding-the-sdk-to-the-project.md) (1 KB)
2. [SDK Integration](sdk-integration.md) (8 KB): Minimal Setup, SDK Logging, Device ID, SDK Data Storage, SDK Notes
3. [Crash Reporting](crash-reporting.md) (5 KB): Symbolication
4. [Events](events.md) (4 KB): Adding an Event, Timed Events
5. [Sessions](sessions.md) (2 KB): Automatic Session Tracking, Manual Sessions
6. [View Tracking](view-tracking.md) (4 KB): Overriding View Name and URL Getters
7. [Device ID Management](device-id-management.md) (7 KB): Device ID Generation, Changing Device ID, Temporary Device ID (Offline mode), Retrieving Current Device ID
8. [Heatmaps](heatmaps.md) (3 KB): Tracking Clicks, Tracking Scrolls
9. [Remote Config](remote-config.md) (7 KB): Automatic Remote Config, Manual Remote Config, Accessing Remote Config Values, A/B Testing, Consent
10. [User Feedback](user-feedback.md) (12 KB): Ratings, Feedback Widget
11. [User Profiles](user-profiles.md) (5 KB): User Details, Modifying Custom Data, Orientation Tracking
12. [Application Performance Monitoring](application-performance-monitoring.md) (6 KB): Custom Traces, Automatic Performance Monitoring
13. [User Consent](user-consent.md) (9 KB): Opt In / Opt Out, Disable Tracking Until Given Consent, Features for Consent, Managing Consent
14. [Other Features and Notes](other-features-and-notes.md) (28 KB): SDK Config Parameters Explained, Automatically Fill User Data, Attribution, Track Link Clicks, Track Form Submissions, Using the Web SDK in Webview, Tracking Users with Javascript Disabled, Multiple Trackers on the Same Domain, and 7 more
15. [FAQ](faq.md) (2 KB): Can I integrate Countly Web SDK to my TypeScript Project, Ignoring your own bots, Why aren’t I able to see AngularJS errors on the Countly dashboard?
