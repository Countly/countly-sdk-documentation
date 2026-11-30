---
title: "Web analytics (JavaScript) (21.11.X) > Adding the SDK to the project"
id: 6195638333593
url: https://support.countly.com/hc/en-us/articles/6195638333593-Web-analytics-JavaScript-21-11-X
section: "SDK Archive"
edited_at: 2026-10-30T20:43:07Z
page: ../web-analytics-javascript-21-11-x.md
---

## Adding the SDK to the project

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
