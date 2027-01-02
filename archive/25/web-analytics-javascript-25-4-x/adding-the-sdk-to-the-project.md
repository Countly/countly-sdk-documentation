---
title: "Web analytics (JavaScript) (25.4.X) > Adding the SDK to the Project"
id: 25401720887068
url: https://support.countly.com/hc/en-us/articles/25401720887068-Web-analytics-JavaScript-25-4-X
section: "Legacy SDK Docs"
edited_at: 2026-12-29T12:01:07Z
page: ../web-analytics-javascript-25-4-x.md
---

## Adding the SDK to the Project

To track your web pages (SPA, MPA or mobile applications that consist of HTML5 views) and browser extensions, you can use Countly Web SDK.

It is automatically hosted on your Countly server as a UMD file:

**minified**

```javascript
https://yourdomain.com/sdk/web/countly.min.js
```

**non-minified**

```javascript
https://yourdomain.com/sdk/web/countly.js
```

> [!WARNING]
> The copy on your Countly Server comes with your server release, so it may not be version 25.4.X or the latest version. To choose the version yourself, use the CDN or a package manager.

Optionally, you may also use package managers to gain access to the SDK:

**npm**

```javascript
npm install countly-sdk-web
```

**yarn**

```javascript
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
// 25.4.1 non minified
cdn.jsdelivr.net/npm/countly-sdk-web@25.4.1/lib/countly.js

// 25.4.1 minified (JSDelivr or Cloudflare)
cdn.jsdelivr.net/npm/countly-sdk-web@25.4.1/lib/countly.min.js 
or
cdnjs.cloudflare.com/ajax/libs/countly-sdk-web/25.4.1/countly.min.js
```

Lastly as an alternative option, you may download [countly.min.js](https://github.com/Countly/countly-sdk-web/tree/master/lib) from our GitHub repository and upload it to any server from where you would like to host it.
