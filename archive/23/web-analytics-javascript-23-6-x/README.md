---
title: "Web analytics (JavaScript) (23.6.X)"
id: 26125729715737
url: https://support.countly.com/hc/en-us/articles/26125729715737-Web-analytics-JavaScript-23-6-X
section: "SDK Archive"
edited_at: 2026-11-24T14:45:36Z
page: ../web-analytics-javascript-23-6-x.md
---

# Web analytics (JavaScript) (23.6.X)

This documentation shows how to install the Countly Web SDK and use it to track your web page in detail. It applies to the SDK version 23.6.X.

> [!NOTE]
> Click [here,](https://support.count.ly/hc/en-us/articles/360037236571-Downloading-and-Installing-SDKs#web-sdk)to access the documentation for older SDK versions.

Countly can run with all browsers that supports ECMAScript 5. Minimum versions of major internet browsers that fully support ES5 are:

| IE | Edge | Firefox | Firefox (Android) | Opera | Opera (Mobile) | Safari | Safari (iOS) | Chrome | Chrome (Android) |
|---|---|---|---|---|---|---|---|---|---|
| 10 | 12 | 21 | 96 | 15 | 64 | 6 | 6 | 23 | 98 |

If you want to get the Countly Web SDK codebase locally you can go to the GitHub repo [here](https://github.com/Countly/countly-sdk-web) and download it inside your project folder by executing the lines:

```bash
git clone https://github.com/Countly/countly-sdk-web.git
```

Additionally to see example integrations of Countly Web SDK within some popular front-end frameworks, you can reach our AngularJS and ReactJS examples from [here](https://github.com/Countly/countly-sdk-web/tree/master/examples/Angular) and [here](https://github.com/Countly/countly-sdk-web/tree/master/examples/react) respectively.

The full page is [web-analytics-javascript-23-6-x.md](../web-analytics-javascript-23-6-x.md) (100 KB). Its 16 parts:

1. [Adding the SDK to the Project](adding-the-sdk-to-the-project.md) (1 KB)
2. [SDK Integration](sdk-integration.md) (3 KB): Minimal Setup
3. [SDK Logging](sdk-logging.md) (1 KB)
4. [Crash Reporting](crash-reporting.md) (5 KB): Symbolication
5. [Events](events.md) (4 KB): Adding an Event, Timed Events
6. [Sessions](sessions.md) (2 KB): Automatic Session Tracking, Manual Sessions
7. [View Tracking](view-tracking.md) (4 KB): Overriding View Name and URL Getters
8. [Device ID Management](device-id-management.md) (7 KB): Device ID Generation, Changing Device ID, Temporary Device ID (Offline Mode), Retrieving Current Device ID
9. [Heatmaps](heatmaps.md) (3 KB): Tracking Clicks, Tracking Scrolls
10. [Remote Config](remote-config.md) (7 KB): Automatic Remote Config, Manual Remote Config, Accessing Remote Config Values, A/B Testing, Consent
11. [User Feedback](user-feedback.md) (13 KB): Ratings, Feedback Widget
12. [User Profiles](user-profiles.md) (5 KB): User Details, Modifying Custom Data, Orientation Tracking
13. [Application Performance Monitoring](application-performance-monitoring.md) (5 KB): Custom Traces, Automatic Device Traces
14. [User Consent](user-consent.md) (9 KB): Opt In / Opt Out, Disable Tracking Until Given Consent, Features for Consent, Managing Consent
15. [Other Features and Notes](other-features-and-notes.md) (29 KB): SDK Config Parameters Explained, SDK Storage and Requests, Automatically Fill User Data, Attribution, Tracking Link Clicks, Tracking Form Submissions, Using the Web SDK in Webview, Tracking Users with JavaScript Disabled, and 8 more
16. [FAQ](faq.md) (4 KB): Can I Integrate the Countly Web SDK into My TypeScript Project?, Ignoring Your Own Bots, Why Are AngularJS Errors Not Showing in Countly?, Incognito Mode and Ad Blockers
