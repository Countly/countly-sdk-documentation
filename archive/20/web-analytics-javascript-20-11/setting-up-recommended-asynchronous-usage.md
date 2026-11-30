---
title: "Web analytics (JavaScript) (20.11) > Setting up (Recommended asynchronous usage)"
id: 4408793793689
url: https://support.countly.com/hc/en-us/articles/4408793793689-Web-analytics-JavaScript-20-11
section: "SDK Archive"
edited_at: 2026-10-01T21:08:16Z
page: ../web-analytics-javascript-20-11.md
---

## Setting up (Recommended asynchronous usage)

You may use the Countly Web SDK asynchronously without blocking content loading. It may also be used if the Countly script has not yet been loaded by pushing function calls into the **Countly.q** queue or synchronously allowing the script to load before executing any functions.

Inserting asynchronous code before closing the tag is suggested, while Synchronous code should be added towards the bottom of the page before closing the tag.

An example setup would look like this:

**Asynchronous**

```javascript
<script type='text/javascript'>
  
// Some default pre init
var Countly = Countly || {};
Countly.q = Countly.q || [];

// Provide your app key that you retrieved from Countly dashboard
Countly.app_key = "YOUR_APP_KEY";

// Provide your server IP or name. Use try.count.ly or us-try.count.ly 
// or asia-try.count.ly for EE trial server.
// If you use your own server, make sure you have https enabled if you use
// https below.
Countly.url = "https://yourdomain.com"; 

// Start pushing function calls to queue
// Track sessions automatically (recommended)
Countly.q.push(['track_sessions']);
  
//track web page views automatically (recommended)
Countly.q.push(['track_pageview']);
  
// Uncomment the following line to track web heatmaps (Countly Enterprise)
// Countly.q.push(['track_clicks']);

// Uncomment the following line to track web scrollmaps (Countly Enterprise)
// Countly.q.push(['track_scrolls']);
  
// Load Countly script asynchronously
(function() {
  var cly = document.createElement('script'); cly.type = 'text/javascript'; 
  cly.async = true;
  // Enter url of script here (see below for other option)
  cly.src = 'https://cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.min.js';
  cly.onload = function(){Countly.init()};
  var s = document.getElementsByTagName('script')[0]; s.parentNode.insertBefore(cly, s);
})();
</script>
```

**Synchronous**

```javascript
<!--Countly script-->
<script type='text/javascript' src='https://cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.min.js'></script>
<script type='text/javascript'>

Countly.init({
// provide your app key that you retrieved from Countly dashboard
    app_key: "YOUR_APP_KEY",

// Provide your server IP or name. Use try.count.ly or us-try.count.ly 
// or asia-try.count.ly for EE trial server.
// If you use your own server, make sure you have https enabled if you use
// https below.  
    url: "http://yourdomain.com" 
    
  });
  // track sessions automatically
  Countly.track_sessions();
  // track pageviews automatically
  Countly.track_pageview();
</script>
```

In the above-mentioned example, we used JSDelivr to retrieve the Countly JS SDK. There are two options available here: using Cloudflare (CDNjs) or JSDelivr (both of which are highly available CDNs). If you would like to use CDNjs, here is the line you should be using instead of the one above.

```xml
// Note: You should change 19.2.1 below to the version 
// of the latest JS SDK to make sure you use latest version.
// Latest version is here: 
// https://github.com/Countly/countly-sdk-web/releases

https://cdnjs.cloudflare.com/ajax/libs/countly-sdk-web/19.2.1/countly.min.js
```

As an alternative, you may also use`/sdk/web/countly.min.js` to get this SDK directly from your Countly server.

As the third alternative option, you may download [countly.min.js](https://github.com/Countly/countly-sdk-web/tree/master/lib) from our Github repository and upload it to any server from where you would like to host it. You would only need to point this minified JS tracker lib in your small code above. This should ideally be done if none of the above-mentioned methods work in your specific use-case.

Then you will be able to make event calls such as:

**Asynchronous**

```javascript
<script type='text/javascript'>
//send event on button click
function clickEvent(ob){
  Countly.q.push(['add_event',{
    key:"asyncButtonClick", 
    segmentation: {
      "id": ob.id
    }
  }]);
}
</script>
<input type="button" id="asyncTestButton" onclick="clickEvent(this)" value="Test Button">
```

**Synchronous**

```javascript
<script type='text/javascript'>
  //send event on button click
  function clickEvent(ob){
    Countly.add_event({
      key:"buttonClick", 
      segmentation: {
        "id": ob.id
      }
    });
  }
</script>
<input type="button" id="testButton" onclick="clickEvent(this)" value="Test Button">
```

> [!NOTE]
> **Why aren’t I able to see AngularJS errors on the Countly dashboard?**
>
> AngularJs swallows errors by default. You will need to extend Angular's `$exceptionHandler` to call `Countly.log_error()`. For more information, [see this blog post](https://www.bennadel.com/blog/2542-logging-client-side-errors-with-angularjs-and-stacktrace-js.htm).

> [!NOTE]
> **Generate custom SDK code snippets**
>
> [Countly Code Generator](http://code.count.ly/) may be used to generate custom SDK code snippets simply and quickly. You may provide values for your event, or user profile or just start with basic integration, and this service will generate the necessary code for you to use in your favorite IDE.
