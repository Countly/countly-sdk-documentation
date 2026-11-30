---
title: "Web analytics (JavaScript) (22.02.X) > SDK Integration"
id: 8911877681945
url: https://support.countly.com/hc/en-us/articles/8911877681945-Web-analytics-JavaScript-22-02-X
section: "SDK Archive"
edited_at: 2026-10-30T20:43:21Z
page: ../web-analytics-javascript-22-02-x.md
---

## SDK Integration

### Minimal Setup

You may use the Countly Web SDK asynchronously without blocking content loading. It may also be used if the Countly script has not yet been loaded by pushing function calls into the **Countly.q** queue or synchronously allowing the script to load before executing any functions.

Inserting asynchronous code before closing the head tag is suggested, while Synchronous code should be added towards the bottom of the page before closing the head tag.

Here you would also need to provide your application key and server URL. For more information on how to acquire your application key (APP_KEY) and server URL, please check [here](https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#acquiring-your-application-key-and-server-url%E2%80%9D.). Also if you are planning to use Application Performance Monitoring (APM) there would be additional steps necessary for you to follow. For more information on APM and its integration please check [here](https://support.count.ly/hc/en-us/articles/360037441932-Web-analytics-JavaScript-#application-performance-monitoring).

An example setup would look like this:

**Asynchronous**

```xml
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

```xml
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

```text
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

```xml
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

```xml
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

### SDK Logging

The first thing you should do while integrating our SDK is enabling logging. If logging is enabled, then our SDK will print out debug messages about its internal state and encountered problems.

Set debug option to true at the Countly initialization to enable logging:

**Asynchronous**

```xml
//during initialization
    Countly.debug = true;
```

**Synchronous**

```xml
Countly.init({
    debug:true,
    app_key:"YOUR_APP_KEY",
    url: "https://try.count.ly",
});
```

### Device ID

All tracked information is tied to a "device ID". A device ID is a unique identifier for your users. One of the first things you'll need to decide is which device ID generation strategy to use. The easiest method is letting the Countly SDK seamlessly handle the device ID on its own.

Or you may specify the device ID by yourself if you have one (it has to be unique for each device). It may be an email or some other internal ID used by your other systems:

**Asynchronous**

```xml
//during initialization
    Countly.device_id = "1234-1234-1234-1234";
```

**Synchronous**

```xml
Countly.init({
    device_id: "1234-1234-1234-1234",
    app_key:"YOUR_APP_KEY",
    url: "https://try.count.ly"
});
```

### SDK Data Storage

Countly Web SDK stores various information like device ID, request queue, session information and more in your device. This helps Countly to provide data consistency and enable convenience methods like offline mode.

The default storage location of user specific data, except the session information, is the local storage of your browser. Information stored here is persistent and as long as it was not erased or overwritten it would stay on your device indefinitely. However Countly gives you the option to change this behavior by selecting persistent cookies as the main storage option or choosing not store any data at all, depending on your needs. These storage options are mutually exclusive, meaning, only one option can be selected at a given time.

If cookies were selected as the main storage medium it must be known that persistent cookies have an expiration date and the information stored in them would be rendered obsolete after a while. Incase of the session information, it is stored in session cookies and would expire when the tab or browser is closed. Lastly if you decide to not store any information, all information would stay in memory and would be gone when the memory is cleared.

These options can be selected during the initialization:

**Asynchronous**

```xml
//possible options are "localstorage", "cookies" and "none"
Countly.storage = "localstorage";
```

**Synchronous**

```xml
//possible options are "localstorage", "cookies" and "none"
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "https://try.count.ly",
  storage: "localstorage"
});
```

### SDK Notes

> [!NOTE]
> **Why aren’t I able to see AngularJS errors on the Countly dashboard?**
>
> AngularJs swallows errors by default. You will need to extend Angular's `$exceptionHandler` to call `Countly.log_error()`. For more information, [see this blog post](https://www.bennadel.com/blog/2542-logging-client-side-errors-with-angularjs-and-stacktrace-js.htm).

> [!NOTE]
> **Generate custom SDK code snippets**
>
> [Countly Code Generator](http://code.count.ly/) may be used to generate custom SDK code snippets simply and quickly. You may provide values for your event, or user profile or just start with basic integration, and this service will generate the necessary code for you to use in your favorite IDE.

#### Setup Properties

Here are the properties you may set up upon Countly initialization:

- **app_key** - mandatory, app key for your app created in Countly
- **device_id** - to identify a visitor, will be autogenerated if not provided
- **url** - your Countly server URL - you may also use your own server URL or IP here
- **app_version** - (optional) the version of your app or website
- **country_code** - (optional) country code for your visitor
- **city** - (optional) name of the city of your visitor
- **ip_address** - (optional) IP address of your visitor
- **debug** - output debug info into console (default: false)
- **ignore_bots** - option to ignore traffic from bots (default: true)
- **interval** - set an interval for how often inspections should be made to see if there is any data to report and then report it (default: 500 ms)
- **queue_size** - maximum amount of queued requests to store (default: 1000)
- **fail_timeout** - set the time to wait in seconds after a failed connection to the server (default: 60 seconds)
- **inactivity_time** - the time limit after which a user will be considered inactive if no actions have been made. No mouse movement, scrolling, or keys pressed. Expressed in minutes (default: 20 minutes)
- **session_update** - how often a session should be extended, expressed in seconds (default: 60 seconds)
- **max_events** - maximum amount of events to send in one batch (default: 100)
- **max_logs** - maximum amount of breadcrumbs to store for crash logs (default: 100)
- **ignore_referrers** - array with referrers to ignore (default: none)
- **ignore_prefetch** - ignore prefetching and pre-rendering from counting as real website visits (default: true)
- **force_post** - force using post method for all requests (default: false)
- **ignore_visitor** - ignore this current visitor (default: false)
- **require_consent** - Pass true if you are implementing GDPR compatible consent management. This would prevent running any functionality without proper consent (default: false)
- **utm** - object instructing which UTM parameters to track (default: {"source":true, "medium":true, "campaign":true, "term":true, "content":true})
- **use_session_cookie** - use cookies to track sessions (default: true)
- **session_cookie_timeout** - how long until a cookie session should expire, expressed in minutes (default: 30 minutes)
- **remote_config** - enable automatic remote config fetching, provide the callback function to be notified when fetching is complete (default: false)
- **namespace** - have a separate namespace for persistent data when using multiple trackers on the same domain
- **track_domains** - Set to false to disable domain tracking, so no domain data would be reported (default: true)
- **headers** - object to override or add headers to all SDK requests
- **storage** - What type of storage to use, by default uses local storage and would fallback to cookies, but you can set values "localstorage" or "cookies" to force only specific storage, or use "none" to not use any storage and keep everything in memory
- **metrics** - provide metrics for this user, otherwise, it will try to collect everything which is possible

  - **_os** - the name of platform/operating system
  - **_os_version** - version of platform/operating system
  - **_device** - device model name
  - **_resolution** - screen resolution of the device
  - **_carrier** - carrier or operator used for connection
  - **_density** - screen density of the device
  - **_locale** - locale or language of the device in ISO format
  - **_store** - a source where the user came from
  - **_browser** - browser name
  - **_browser_version** - browser version
  - **_ua** - user agent string

Setting up properties on the Countly Web SDK is as follows (use your own server name if not using try.count.ly below):

**Asynchronous**

```javascript
Countly.debug = false;
Countly.app_key = "YOUR_APP_KEY";
Countly.device_id = "1234-1234-1234-1234";
Countly.url = "https://try.count.ly";
Countly.app_version = "1.2";
Countly.country_code = "LV";
Countly.city = "Riga";
Countly.ip_address = "83.140.15.1";
```

**Synchronous**

```javascript
Countly.init({
    debug:false,
    app_key:"YOUR_APP_KEY",
    device_id:"1234-1234-1234-1234",
    url: "https://try.count.ly",
    app_version: "1.2",
    country_code: "LV",
    city: "Riga",
    ip_address: "83.140.15.1"
});
```

Note that the Countly web SDK automatically captures UTM tags and stores them as user properties together with the corresponding user. This will make users segmentable in all the places around the dashboard, where granular data is used and segmentation capabilities are provided.
