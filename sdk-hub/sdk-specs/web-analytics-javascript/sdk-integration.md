---
title: "Web analytics (JavaScript) > SDK Integration"
id: 360037441932
url: https://support.countly.com/hc/en-us/articles/360037441932-Web-analytics-JavaScript
section: "SDK Specs"
edited_at: 2026-11-30T13:08:56Z
page: ../web-analytics-javascript.md
---

## SDK Integration

### Minimal Setup

The SDK is a single UMD file which can be loaded directly to your HTML file or can be imported with a package manager to your project and bundled with your bundler to your build.

You may use the Countly Web SDK synchronously or asynchronously. Asynchronous usage would work without blocking content loading. This would also allow you to use Countly while the Countly script has not yet been loaded. This can be done by pushing function calls into the **Countly.q** queue, which SDK will execute after it is initialized.

Here you would also need to provide your Countly server app's application key and server URL. Please check [here](https://support.countly.com/hc/en-us/articles/900000908046#h_01HABSX9KX44C9SF48WRPQNCP3) for more information on how to acquire your application key (APP_KEY) and server URL.

> [!NOTE]
> You can check all the config options you can use to manipulate the SDK behaviour from [here](../web-analytics-javascript.md#sdk-config-parameters-explained).

An example setup would look like this:

**npm/yarn**

```javascript
import Countly from "countly-sdk-web";

Countly.init({
  // server credentials
  app_key: "YOUR_APP_KEY",
  url: "http://yourdomain.com"
});

// Track sessions and page views automatically (recommended)
Countly.track_sessions();
Countly.track_pageview();
```

**HTML (Async)**

```javascript
<!--inside <head></head>-->
<script type='text/javascript'>
var Countly = Countly || {};
Countly.q = Countly.q || [];

// server credentials 
Countly.app_key = "YOUR_APP_KEY"; 
Countly.url = "https://yourdomain.com";

// Track sessions and page views automatically (recommended)
Countly.q.push(['track_sessions']);
Countly.q.push(['track_pageview']);

// Load Countly script asynchronously
(function() {
  var cly = document.createElement('script'); cly.type = 'text/javascript';
  cly.async = true;
  cly.src = 'https://cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.min.js';
  cly.onload = function(){Countly.init()};
  var s = document.getElementsByTagName('script')[0]; s.parentNode.insertBefore(cly, s);
})();
</script>
```

**HTML (Sync)**

```javascript
<!--inside <head></head>-->
<script type='text/javascript' src='https://cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.min.js'></script>
<script type='text/javascript'>

Countly.init({
  // server credentials
  app_key: "YOUR_APP_KEY",
  url: "http://yourdomain.com"
});
// Track sessions and page views automatically (recommended)
Countly.track_sessions();
Countly.track_pageview();
</script>
```

**HTML (Quick Loader)**

```javascript
<!--inside <head></head>-->
<script type='text/javascript'>
  (function(l,t){function y(c){return function(){p.push([c].concat(Array.prototype.slice.call(arguments,0)));return d}}function u(c,a,e){e=y(e||a);e.__isCountlyStub=!0;c[a]=e}function z(c){if(!v&&!m){m=!0;var a=t.createElement("script");a.type="text/javascript";a.async=!0;a.src=c;a.crossOrigin="anonymous";a.onload=function(){v=!0;m=!1;var h=l.Countly;h&&"function"===typeof h.init&&h.init(w||{});h=l.Countly;var x=p.slice();p=[];for(var q=0;q<x.length;q++){var b=x[q],f=h,A=b.slice(1);b=b[0].split(".");
  for(var r=0;r<b.length-1;r++)f=f&&f[b[r]];b=b[b.length-1];b=f&&f[b];"function"!==typeof b||b.__isCountlyStub||b.apply(f,A||[])}};a.onerror=function(){m=!1;console.error("Countly loader failed to load SDK from:",c)};var e=t.getElementsByTagName("script")[0];e.parentNode.insertBefore(a,e)}}var d=l.Countly||(l.Countly={}),p=[],m=!1,v=!1,w=null;d.__clyBootstrap={version:"1.0.0",name:"countly-unified-loader"};for(var n="track_sessions track_pageview track_performance add_event user_details track_errors track_forms track_clicks track_scrolls track_links recordError change_id set_id uploadUserProfilePicture add_consent remove_consent group_features opt_in opt_out begin_session end_session session_duration start_event end_event track_view add_log log_error report_trace enable_offline_mode disable_offline_mode attempt_to_send_stored_requests fetch_remote_config enrollUserToAb recordDirectAttribution collect_from_forms collect_from_facebook get_available_feedback_widgets getFeedbackWidgetData present_feedback_widget reportFeedbackWidgetManually recordRatingWidgetWithID content.enterContentZone content.refreshContentZone content.exitContentZone content.setGlobalContentSegmentation content.setTheme feedback.showNPS feedback.showSurvey feedback.showRating userData.set userData.set_once userData.increment userData.increment_by userData.multiply userData.max userData.min userData.push userData.push_unique userData.pull userData.unset userData.save enable_push_notifications disable_push_notifications record_push_action set_push_notification_listener".split(" "),
  k=0;k<n.length;k++){var g=n[k].split(".");2===g.length?(d[g[0]]=d[g[0]]||{},u(d[g[0]],g[1],n[k])):u(d,g[0],n[k])}d.init=function(c,a){"object"===typeof c&&(a=c||{},c=a.app_key);a=a||{};c&&(a.app_key=c);for(var e in a)Object.prototype.hasOwnProperty.call(a,e)&&(d[e]=a[e]);"YOUR_APP_KEY"!==d.app_key&&"https://your.server.ly"!==d.url||console.warn("Please do not use default set of app key and server url");w=a;z(d.sdk_url||"https://cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.min.js");return d}})(window,
  document);

  Countly.init("YOUR_APP_KEY", {
    url: "https://yourdomain.com"
  });

  // Track sessions and page views automatically (recommended)
  Countly.track_sessions();
  Countly.track_pageview();
</script>
```

With the quick loader you can call Countly methods, such as `Countly.add_event`, right away: the loader keeps the calls and runs them in order once the SDK has loaded. It loads the latest SDK version from jsDelivr. To pin a version or to load the SDK from your own server, add `sdk_url` with the script's address to the init config.

> [!WARNING]
> If your pages use the quick loader snippet of an earlier SDK version, replace it with the one above. With the earlier snippet, calling methods such as `add_consent`, `opt_out` or `track_view` before the SDK loaded throws an error.

If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from [here](https://support.countly.com/hc/en-us/articles/21273428876700).
