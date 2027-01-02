---
title: "Web analytics (JavaScript) > Adding the SDK to the Project"
id: 360037441932
url: https://support.countly.com/hc/en-us/articles/360037441932-Web-analytics-JavaScript
section: "SDK Specs"
edited_at: 2026-12-29T12:01:02Z
page: ../web-analytics-javascript.md
---

## Adding the SDK to the Project

To track your web pages (SPA, MPA or mobile applications that consist of HTML5 views) and browser extensions, you can use Countly Web SDK.

To get the latest version, load the SDK from a CDN:

**Latest**

```javascript
// latest non minified
cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.js

// latest minified
cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.min.js
```

**Specific Version**

```javascript
// 26.8.1 non minified
cdn.jsdelivr.net/npm/countly-sdk-web@26.8.1/lib/countly.js

// 26.8.1 minified (JSDelivr or Cloudflare)
cdn.jsdelivr.net/npm/countly-sdk-web@26.8.1/lib/countly.min.js 
or
cdnjs.cloudflare.com/ajax/libs/countly-sdk-web/26.8.1/countly.min.js
```

You may also use a package manager, which installs the latest version when you add the SDK:

**npm**

```javascript
npm install countly-sdk-web
```

**yarn**

```javascript
yarn add countly-sdk-web
```

Your Countly Server also hosts a copy of the SDK as a UMD file:

**minified**

```javascript
https://yourdomain.com/sdk/web/countly.min.js
```

**non-minified**

```javascript
https://yourdomain.com/sdk/web/countly.js
```

> [!WARNING]
> The copy on your Countly Server may not be the latest version. It comes with your server release and changes only when you upgrade the server. To use the latest version, load the SDK from the CDN or install it with a package manager.

Lastly as an alternative option, you may download [countly.min.js](https://github.com/Countly/countly-sdk-web/tree/master/lib) from our GitHub repository and upload it to any server from where you would like to host it.
