---
title: "Web analytics (JavaScript) (24.4.X) > Adding the SDK to the Project"
id: 16876291962012
url: https://support.countly.com/hc/en-us/articles/16876291962012-Web-analytics-JavaScript-24-4-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:37Z
page: ../web-analytics-javascript-24-4-x.md
---

## Adding the SDK to the Project

To track your web pages, you will need the Countly Web SDK (also known as the Countly JavaScript tracking library). It is automatically hosted on your Countly server as a minified UMD file (at [http://yourdomain.com/sdk/web/countly.min.js)](http://yourdomain.com/sdk/web/countly.min.js)) and can be updated via the command line. This library also works well with mobile applications that consist of HTML5 views.

Optionally, you may also use package managers to gain access to the SDK:

**npm**

```bash
npm install countly-sdk-web
```

**yarn**

```bash
yarn add countly-sdk-web
```

You can also reach the SDK through CDN:

**Latest**

```javascript
// latest non minified
countly.js

// latest minified
countly.min.js
```

**Specific Version**

```javascript
// 24.4.0 non minified
countly.js

// 24.4.0 minified (JSDelivr or Cloudflare)
countly.min.js or countly.min.js
```

Lastly as an alternative option, you may download [countly.min.js](https://github.com/Countly/countly-sdk-web/tree/master/lib) from our GitHub repository and upload it to any server from where you would like to host it.
