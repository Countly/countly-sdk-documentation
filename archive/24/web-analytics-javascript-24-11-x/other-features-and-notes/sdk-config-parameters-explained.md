---
title: "Web analytics (JavaScript) (24.11.X) > Other Features and Notes > SDK Config Parameters Explained"
id: 18319247815196
url: https://support.countly.com/hc/en-us/articles/18319247815196-Web-analytics-JavaScript-24-11-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:34Z
page: ../../web-analytics-javascript-24-11-x.md
---

### SDK Config Parameters Explained

Here are the properties you may set up upon Countly initialization:

- **app_key** - mandatory, app key for your app created in Countly
- **device_id** - to identify a visitor, will be generated if not provided
- **url** - your Countly server URL - you may also use your own server URL or IP here
- **app_version** - (optional) the version of your app or website
- **country_code** - (optional) country code for your visitor
- **city** - (optional) name of the city of your visitor
- **ip_address** - (optional) IP address of your visitor
- **debug** - output debug info into the console (default: false)
- **ignore_bots** - option to ignore traffic from bots (default: true)
- **interval** - set an interval for how often inspections should be made to see if there is any data to report and then report it (default: 500 ms)
- **queue_size** - the maximum amount of queued requests to store (default: 1000)
- **fail_timeout** - set the time to wait in seconds after a failed connection to the server (default: 60 seconds)
- **inactivity_time** - the time limit after which a user will be considered inactive if no actions have been made. No mouse movement, scrolling, or keys pressed. Expressed in minutes (default: 20 minutes)
- **session_update** - how often a session should be extended, expressed in seconds (default: 60 seconds)
- **max_events** - maximum amount of events to send in one batch (default: 100)
- **max_breadcrumb_count** - the maximum amount of breadcrumbs to store for crash logs (default: 100)
- **ignore_referrers** - array with referrers to ignore (default: none)
- **salt** - string salt for checksums (default: none)
- **ignore_prefetch** - ignore prefetching and pre-rendering from counting as real website visits (default: true)
- **heatmap_whitelist** - Array of trusted domains (as string) that can trigger heatmap script loading. By default the SDK whitelists your server url.
- **force_post** - force using post method for all requests (default: false)
- **ignore_visitor** - ignore this current visitor (default: false)
- **require_consent** - Pass true if you are implementing GDPR compatible consent management. This would prevent running any functionality without proper consent (default: false)
- **utm** - object instructing which UTM parameters to track (default: {"source":true, "medium":true, "campaign":true, "term":true, "content":true})
- **use_session_cookie** - use cookies to track sessions (default: true)
- **session_cookie_timeout** - how long until a cookie session should expire, expressed in minutes (default: 30 minutes)
- **remote_config** - enable matic remote config fetching, provide the callback function to be notified when fetching is complete (default: false)
- **rc_matic_optin_for_ab** - opts in the user for A/B testing while fetching the remote config (default: true)
- **use_explicit_rc_api** - set it to true to use the explicit remote config API (default: false)
- **namespace** - have a separate namespace for persistent data when using multiple trackers on the same domain
- **track_domains** - Set to false to disable domain tracking, so no domain data would be reported (default: true)
- **headers** - object to override or add headers to all SDK requests
- **storage** - What type of storage to use, by default uses local storage and would fallback to cookies, but you can set values "localstorage" or "cookies" to force only specific storage, or use "none" to not use any storage and keep everything in memory
- **metrics** - provide metrics override or custom metrics for this user. For more information on the specific metric keys used by Countly, check [here](https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts#h_01HABT18WWYQ2QYPZY3GHZBA9B).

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
