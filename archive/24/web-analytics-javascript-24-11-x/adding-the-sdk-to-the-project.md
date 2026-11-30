---
title: "Web analytics (JavaScript) (24.11.X) > Adding the SDK to the Project"
id: 18319247815196
url: https://support.countly.com/hc/en-us/articles/18319247815196-Web-analytics-JavaScript-24-11-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:34Z
page: ../web-analytics-javascript-24-11-x.md
---

## Adding the SDK to the Project

To track your web pages (SPA, MPA or mobile applications that consist of HTML5 views) and browser extensions, you can use Countly Web SDK.

It is matically hosted on your Countly server as a UMD file:

**minified**

```bash
https://yourdomain.com/sdk/web/countly.min.js
```

**non-minified**

```bash
https://yourdomain.com/sdk/web/countly.js
```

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
cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.js

// latest minified
cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.min.js
```

**Specific Version**

```javascript
// 24.11.0 non minified
cdn.jsdelivr.net/npm/countly-sdk-web@24.11.0/lib/countly.js

// 24.11.0 minified (JSDelivr or Cloudflare)
cdn.jsdelivr.net/npm/countly-sdk-web@24.11.0/lib/countly.min.js 
or
cdnjs.cloudflare.com/ajax/libs/countly-sdk-web/24.11.0/countly.min.js
```

Lastly as an alternative option, you may download [countly.min.js](https://github.com/Countly/countly-sdk-web/tree/master/lib) from our GitHub repository and upload it to any server from where you would like to host it.
