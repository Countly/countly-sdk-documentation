---
title: "Web analytics (JavaScript)"
id: 360037441932
url: https://support.countly.com/hc/en-us/articles/360037441932-Web-analytics-JavaScript
section: "SDK Specs"
edited_at: 2026-11-03T19:15:49Z
---

<p>This documentation is for the Countly Web SDK version 26.8.X. The SDK source code repository can be found <a href="https://github.com/Countly/countly-sdk-web">here</a>.</p><p>Countly can run with all browsers that supports ECMAScript 5. Minimum versions of major internet browsers that fully support ES5 are:</p><style>
    .browser-table { width: 100%; table-layout: fixed; border-collapse: collapse; border: none !important; }
    .browser-table th { text-align: center; border: none !important; font-size: small; }
    .browser-table th + th { border-left: 1px solid #ddd !important; }
    .browser-table td { text-align: center; border: 1px solid #ddd !important; }
    .browser-table thead tr { border: none !important; }
  </style><figure class="wysiwyg-table" style="max-width: 780px; width: 100%;"><table class="browser-table table--color-header">
<thead><tr>
<th style="width: 10%;">IE*</th>
<th style="width: 9%;">Edge</th>
<th style="width: 9%;">Firefox</th>
<th style="width: 11%;">Firefox (Android)</th>
<th style="width: 9%;">Opera</th>
<th style="width: 11%;">Opera (Mobile)</th>
<th style="width: 9%;">Safari</th>
<th style="width: 10%;">Safari (iOS)</th>
<th style="width: 10%;">Chrome</th>
<th style="width: 12%;">Chrome (Android)</th>
</tr></thead>
<tbody><tr>
<td>11</td>
<td>12</td>
<td>21</td>
<td>96</td>
<td>15</td>
<td>64</td>
<td>6</td>
<td>6</td>
<td>23</td>
<td>98</td>
</tr></tbody>
</table></figure><p><span style="font-size: 12px; font-weight: 200;">* With polyfills.</span></p><p>To examine the example integrations please have a look <a href="#h_01HPE4EQ9TKCMJ0R2XN3BAYVND">here</a>.</p><h1 id="h_01HABTQ436ACJV96Q5P2MMNGWZ">Adding the SDK to the Project</h1><p><span style="font-weight: 400;">To track your web pages (SPA, MPA or mobile applications that consist of HTML5 views) and browser extensions, you can use Countly Web SDK.</span></p><p><span style="font-weight: 400;">It is automatically hosted on your Countly server as a UMD file:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">minified</span> <span class="tabs-link">non-minified</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">https://yourdomain.com/sdk/web/countly.min.js</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">https://yourdomain.com/sdk/web/countly.js</code></pre></div>
</div><p><span style="font-weight: 400;">Optionally, you may also use package managers to gain access to the SDK:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">npm</span> <span class="tabs-link">yarn</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">npm install countly-sdk-web</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">yarn add countly-sdk-web</code></pre></div>
</div><p>You can also reach the SDK through CDN:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Latest</span> <span class="tabs-link">Specific Version</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">// latest non minified
<a href="https://cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.js" target="_blank" rel="noopener noreferrer">cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.js</a>

// latest minified
<a href="https://cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.min.js" target="_blank" rel="noopener noreferrer">cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.min.js</a></code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">// 26.8.0 non minified
<a href="https://cdn.jsdelivr.net/npm/countly-sdk-web@26.8.0/lib/countly.js" target="_blank" rel="noopener noreferrer">cdn.jsdelivr.net/npm/countly-sdk-web@26.8.0/lib/countly.js</a>

// 26.8.0 minified (JSDelivr or Cloudflare)
<a href="https://cdn.jsdelivr.net/npm/countly-sdk-web@26.8.0/lib/countly.min.js" target="_blank" rel="noopener noreferrer">cdn.jsdelivr.net/npm/countly-sdk-web@26.8.0/lib/countly.min.js</a> 
or
<a href="https://cdnjs.cloudflare.com/ajax/libs/countly-sdk-web/26.8.0/countly.min.js" target="_blank" rel="noopener noreferrer">cdnjs.cloudflare.com/ajax/libs/countly-sdk-web/26.8.0/countly.min.js</a></code></pre></div>
</div><p><span style="font-weight: 400;">Lastly as an alternative option, you may download </span><a href="https://github.com/Countly/countly-sdk-web/tree/master/lib"><span style="font-weight: 400;">countly.min.js</span></a><span style="font-weight: 400;"> from our GitHub repository and upload it to any server from where you would like to host it.</span></p><h1 id="h_01HABTQ436KQ0HD0G5NXFBZQR7">SDK Integration</h1><h2 id="h_01HABTQ4360WX3SY413Z3ZSAWZ">Minimal Setup</h2><p><span style="font-weight: 400;">The SDK is a single UMD file which can be loaded directly to your HTML file or can be imported with a package manager to your project and bundled with your bundler to your build.</span></p><p><span style="font-weight: 400;">You may use the Countly Web SDK synchronously or asynchronously. Asynchronous usage would work without blocking content loading. This would also allow you to use Countly while the Countly script has not yet been loaded. This can be done by pushing function calls into the </span><strong>Countly.q</strong><span style="font-weight: 400;"> queue, which SDK will execute after it is initialized.</span></p><p>Here you would also need to provide your Countly server app's application key and server URL. Please check <a href="https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#acquiring-your-application-key-and-server-url">here</a> for more information on how to acquire your application key (APP_KEY) and server URL.</p><div class="callout callout--info"><p>You can check all the config options you can use to manipulate the SDK behaviour from <a href="#h_01HABTQ439HZN7Y6A6F07Y6G0K" target="_blank" rel="noopener noreferrer">here</a>.</p></div><p><span style="font-weight: 400;">An example setup would look like this:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">npm/yarn</span> <span class="tabs-link">HTML (Async)</span> <span class="tabs-link">HTML (Sync)</span> <span class="tabs-link">HTML (Quick Loader)</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">import Countly from "countly-sdk-web";

Countly.init({
  // server credentials
  app_key: "YOUR_APP_KEY",
  url: "http://yourdomain.com"
});

// Track sessions and page views automatically (recommended)
Countly.track_sessions();
Countly.track_pageview();</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">&lt;!--inside &lt;head&gt;&lt;/head&gt;--&gt;
&lt;script type='text/javascript'&gt;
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
&lt;/script&gt;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">&lt;!--inside &lt;head&gt;&lt;/head&gt;--&gt;
&lt;script type='text/javascript' src='https://cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.min.js'&gt;&lt;/script&gt;
&lt;script type='text/javascript'&gt;

Countly.init({
  // server credentials
  app_key: "YOUR_APP_KEY",
  url: "http://yourdomain.com"
});
// Track sessions and page views automatically (recommended)
Countly.track_sessions();
Countly.track_pageview();
&lt;/script&gt;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">&lt;!--inside &lt;head&gt;&lt;/head&gt;--&gt;
&lt;script type='text/javascript'&gt;
  (function(l,t){function y(c){return function(){p.push([c].concat(Array.prototype.slice.call(arguments,0)));return d}}function u(c,a,e){e=y(e||a);e.__isCountlyStub=!0;c[a]=e}function z(c){if(!v&amp;&amp;!m){m=!0;var a=t.createElement("script");a.type="text/javascript";a.async=!0;a.src=c;a.crossOrigin="anonymous";a.onload=function(){v=!0;m=!1;var h=l.Countly;h&amp;&amp;"function"===typeof h.init&amp;&amp;h.init(w||{});h=l.Countly;var x=p.slice();p=[];for(var q=0;q&lt;x.length;q++){var b=x[q],f=h,A=b.slice(1);b=b[0].split(".");
  for(var r=0;r&lt;b.length-1;r++)f=f&amp;&amp;f[b[r]];b=b[b.length-1];b=f&amp;&amp;f[b];"function"!==typeof b||b.__isCountlyStub||b.apply(f,A||[])}};a.onerror=function(){m=!1;console.error("Countly loader failed to load SDK from:",c)};var e=t.getElementsByTagName("script")[0];e.parentNode.insertBefore(a,e)}}var d=l.Countly||(l.Countly={}),p=[],m=!1,v=!1,w=null;d.__clyBootstrap={version:"1.0.0",name:"countly-unified-loader"};for(var n="track_sessions track_pageview track_performance add_event user_details track_errors track_forms track_clicks track_scrolls track_links recordError change_id set_id uploadUserProfilePicture add_consent remove_consent group_features opt_in opt_out begin_session end_session session_duration start_event end_event track_view add_log log_error report_trace enable_offline_mode disable_offline_mode attempt_to_send_stored_requests fetch_remote_config enrollUserToAb recordDirectAttribution collect_from_forms collect_from_facebook get_available_feedback_widgets getFeedbackWidgetData present_feedback_widget reportFeedbackWidgetManually recordRatingWidgetWithID content.enterContentZone content.refreshContentZone content.exitContentZone content.setGlobalContentSegmentation content.setTheme feedback.showNPS feedback.showSurvey feedback.showRating userData.set userData.set_once userData.increment userData.increment_by userData.multiply userData.max userData.min userData.push userData.push_unique userData.pull userData.unset userData.save enable_push_notifications disable_push_notifications record_push_action set_push_notification_listener".split(" "),
  k=0;k&lt;n.length;k++){var g=n[k].split(".");2===g.length?(d[g[0]]=d[g[0]]||{},u(d[g[0]],g[1],n[k])):u(d,g[0],n[k])}d.init=function(c,a){"object"===typeof c&amp;&amp;(a=c||{},c=a.app_key);a=a||{};c&amp;&amp;(a.app_key=c);for(var e in a)Object.prototype.hasOwnProperty.call(a,e)&amp;&amp;(d[e]=a[e]);"YOUR_APP_KEY"!==d.app_key&amp;&amp;"https://your.server.ly"!==d.url||console.warn("Please do not use default set of app key and server url");w=a;z(d.sdk_url||"https://cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.min.js");return d}})(window,
  document);

  Countly.init("YOUR_APP_KEY", {
    url: "https://yourdomain.com"
  });

  // Track sessions and page views automatically (recommended)
  Countly.track_sessions();
  Countly.track_pageview();
&lt;/script&gt;</code></pre></div>
</div><p>With the quick loader you can call Countly methods, such as <code>Countly.add_event</code>, right away: the loader keeps the calls and runs them in order once the SDK has loaded. It loads the latest SDK version from jsDelivr. To pin a version or to load the SDK from your own server, add <code>sdk_url</code> with the script's address to the init config.</p><div class="callout callout--warning"><p>If your pages use the quick loader snippet of an earlier SDK version, replace it with the one above. With the earlier snippet, calling methods such as <code>add_consent</code>, <code>opt_out</code> or <code>track_view</code> before the SDK loaded throws an error.</p></div><p><span style="font-weight: 400;">If </span>you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from <a style="background-color: #ffffff;" href="https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#how-to-validate-your-countly-integration" target="blank">here</a>.</p><h1 id="h_01HABTQ437271440T3QZN3DCSN">SDK Logging</h1><p>If logging is enabled, then our SDK will print out debug messages about its internal state (events it's recording and sending) and encountered problems.</p><p>Set debug option to true at the Countly initialization to enable logging:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.debug = true;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
    debug:true,
    app_key:"YOUR_APP_KEY",
    url: "https://try.count.ly",
});</code></pre></div>
</div><p>For more information on where to find the SDK logs you can check the documentation <a href="https://support.countly.com/hc/en-us/articles/900000908046-Getting-Started-with-SDKs#h_01HABSX9KXC5S8Q1NQWDZ33HXC" target="_blank" rel="noopener noreferrer">here</a>.</p><h2 id="h_01M4ZQ05C3VXFJQRBJK0ZBWYKQ">SDK Log Gathering</h2><p>If a user reports a problem you cannot reproduce, you can ask the SDK on that user's device to send its own log lines to your Countly server. Start log gathering for the user from their profile on your dashboard (Open SDK Debugger in the profile's menu). The request reaches the SDK with the SDK behavior settings, so gathering starts the next time the SDK starts on that device (when the user loads a page of your site), and stopping works the same way. While gathering is on, the SDK uploads the lines in batches, at least once a minute.</p><p>Log gathering works whether <code>debug</code> is enabled or not. When consent is required, a line is sent only once the consent of the feature it comes from is given, for example <code>events</code> for the lines of <code>add_event</code>. Lines that belong to no feature, such as those of the SDK's start-up, need both the <code>events</code> and the <code>users</code> consent. Lines without their consent wait in memory until it is given.</p><div class="callout callout--info"><p>Log lines can contain what the SDK processes, such as event segmentation, user details and the device ID. Nothing is gathered unless someone starts log gathering for that user on your dashboard. Log gathering needs Countly server 26.01.8 or later.</p></div><h2 id="h_01M4ZQ05C48HG03HFF8Z5K4KHX">Connection Test</h2><p>When data from a user does not reach your server, a connection test shows which Countly endpoints that user's browser can reach. Request it from the user's profile on your dashboard (Open SDK Debugger, then Connection test). The request expires after 60 minutes, and the SDK picks it up the next time it starts on that device.</p><p>The SDK then makes a short series of requests to your Countly server, one after another, and reports for each endpoint whether it answered, with the HTTP status and the response time. These requests carry no app key, device ID or user data, so most of them get an HTTP 400 answer, which counts as reachable, and they need no consent. A path that a proxy, firewall or ad blocker blocks shows as failed in the result. Connection tests need Countly server 26.01.8 or later.</p><p>To turn off log gathering and connection tests, together with all other SDK behavior settings, set <code>disable_sdk_behavior_settings_updates</code> to true at init.</p><h1 id="h_01HABTQ4378NGJPGEYQX8X1CWZ">Crash Reporting</h1><p><span style="font-weight: 400;">To automatically capture and report <strong>unhandled</strong> JavaScript errors on your website (</span><span style="font-weight: 400;">You can add more information to error reports by providing an object with key/value pairs):</span></p><div class="tabs"></div><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['track_errors', {
  "your_extra_info_key": your_info
}])</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_errors({
  "your_extra_info_key": your_info
})</code></pre></div>
</div><p><span style="font-weight: 400;">You can also report <strong>handled</strong> exceptions to the server. Optionally you can provide extra information (an object) with the report (or use the ones provided with the <strong>track_errors</strong> method as default ones).</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">try{
  //do something here
}
catch(ex){
  //report error to Countly
  Countly.q.push(['log_error', ex, extra_info]);
}</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">try{
  //do something here
}
catch(ex){
  //report error to Countly
  Countly.log_error(ex, extra_info);
}</code></pre></div>
</div><p><span style="font-weight: 400;">You can leave breadcrumbs throughout the code on different user actions. These breadcrumbs will then be combined in a single log and reported to the server as well.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['add_log', "user clicked button a"]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.add_log("user clicked button a");</code></pre></div>
</div><h2 id="h_01JK8PC8KHKZ1DF3KMKTEKFCN3">Crash Filtering</h2><p>You can omit or modify crash reports that SDK generates by crash filtering feature. You can provide a callback function which SDK can call when a crash report it prepared. Then you can modify or omit the crash according to the information present.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">// before init
Countly.crash_filter_callback = function (crashObject) {
      console.log("Crash object:", crashObject);
      // modify, omit or return directly
      return crashObject;
};</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
      app_key: "YOUR_APP_KEY",
      url: "https://yourdomain.com",
      crash_filter_callback: function (crashObject) {
        console.log("Crash object:", crashObject);
        // modify, omit or return directly
        return crashObject;
      }
});</code></pre></div>
</div><p>The <code>crashObject</code> will include some of these <a href="https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts#h_01HJ5V4WX0XFP7FC8ETDC3B96M" target="_blank" rel="noopener noreferrer">metric</a> and <a href="https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts#h_01HJ5WD48B7TVTNP7TFY0646MK" target="_blank" rel="noopener noreferrer">data</a> info. Most important parameter is <code>_error</code>, which you can check for string values you are looking for. If you want to prevent sending a crash just return <code>null</code> from the callback. If you want to send the report as is then you can just directly return it. And finally you can remove/obfuscate sensitive information and return the modified crash object in the callback. SDK will send the returned object to the server.</p><h2 id="h_01HABTQ437TVKP94G5W0AEPC3S">Symbolication</h2><div class="callout callout--warning"><p>Crash symbolication is available for <a href="https://count.ly/enterprise-edition">Enterprise Edition</a> users.</p></div><p>If the js files you serve are minified, transpiled or otherwise processed from your source files, you can use symbolication. With symbolication, your stacktraces will correctly point to the lines on the source files, which will help your developers debug crashes and errors. Here's an example:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Obfuscated</span> <span class="tabs-link">De-obfuscated</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Error: Error at depth 3
  at cause_error (http://127.0.0.1:5501/examples/symbolication/dist/main.js:5657:13)
  at multiply (http://127.0.0.1:5501/examples/symbolication/dist/main.js:5651:3)
  at saveRecords (http://127.0.0.1:5501/examples/symbolication/dist/main.js:5648:3)
  at initializeCoreFunctions (http://127.0.0.1:5501/examples/symbolication/dist/main.js:5645:3)
  at save (http://127.0.0.1:5501/examples/symbolication/dist/main.js:5642:3)
  at removeHashes (http://127.0.0.1:5501/examples/symbolication/dist/main.js:5639:3)
  at calculateParams (http://127.0.0.1:5501/examples/symbolication/dist/main.js:5636:3)
  at addRecords (http://127.0.0.1:5501/examples/symbolication/dist/main.js:5633:3)
  at HTMLButtonElement.unhandled_error (http://127.0.0.1:5501/examples/symbolication/dist/main.js:5675:5)</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Error: Error at depth 3
  at src/index.js:66:12
  at cause_error (src/index.js:59:2)
  at multiply (src/index.js:56:2)
  at saveRecords (src/index.js:53:2)
  at initializeCoreFunctions (src/index.js:50:2)
  at save (src/index.js:47:2)
  at removeHashes (src/index.js:44:2)
  at calculateParams (src/index.js:41:2)
  at addRecords (src/index.js:87:6)</code></pre></div>
</div><p>When using any build tool you will need to choose an option that generates the source map as a separate file and not inline with the final js file (<a href="https://webpack.js.org/configuration/devtool/" target="_blank" rel="noopener noreferrer">devtool</a> option for webpack for example). If you set it up correctly your builds will produce a source map file ending in <code>.map</code>, which is the source map file you will upload to your Countly server.</p><p>To start Symbolicating your errors you just need to upload your source map file to your Countly instance via the side menu Crashes &gt; Manage Symbols. In this view, the source map files you have uploaded are listed. To upload one, you click the "Add Debug Symbol File", fill the symbol type and app version fields accordingly and upload your <code>.map</code> file. With your source map file uploaded, you can Symbolicate the crash reports for that app version on Countly. For more information, see <a href="https://support.count.ly/hc/en-us/articles/360037261472-Crash-symbolication" target="_self">Crash Symbolication</a> documentation.</p><h1 id="h_01HABTQ4372X2H7D62SXF5ZW8R">Events</h1><h2 id="h_01HABTQ4372MVVDDTW1FWVFJXF">Adding an Event</h2><p><span style="font-weight: 400;">Events are a way to track any custom actions or other data you would like to track from your website. You may also set segments to be able to view a breakdown of the action by providing the segment values.</span></p><div class="callout callout--warning"><p>All data passed to the Countly instance via the SDK or API should be in UTF-8.</p></div><p>An event consists of a JavaScript object with keys:</p><ul>
<li data-list-item-id="e6d0f7f703028c91f049cad3fc9d4a247">key - the name of the event (mandatory)</li>
<li data-list-item-id="ede8b7d5e7df9b02a964513a8ccdb65ea">count - number of events (optional) (defaults to 1)</li>
<li data-list-item-id="ef5165711c223c944077f51b77cfa7c64">sum - sum to report with the event (optional)</li>
<li data-list-item-id="e80819202dd8340e14933b2ec193f9bcf">dur - duration expressed in seconds (optional)</li>
<li data-list-item-id="ec0e5542d9a5f81a3173023c03f578000">segmentation - an object with key/value pairs (optional)</li>
</ul><p><span style="font-weight: 400;">Here is an example of adding an event with all possible properties:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['add_event',{
  "key": "Survey_success",
  "count": 1,
  "sum": 0,
  "dur": 25,
  "segmentation": {
    "Answer_1": "I would love to",
    "Answer_2": 12
  }
}]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.add_event({
  "key": "Survey_success",
  "count": 1,
  "sum": 0,
  "dur": 25,
  "segmentation": {
    "Answer_1": "I would love to",
    "Answer_2": 12
  }
});</code></pre></div>
</div><h2 id="h_01HABTQ437SAGSADF72AW4XEM6">Timed Events</h2><p>Timed events are SDK's convenience methods to calculate the duration of an activity easily. There are three methods available to use to calculate the duration property of an event: start_event, cancel_event, and end_event.</p><div class="callout callout--warning"><p>However, it's important to note that these methods operate on the memory layer and shouldn't be used to calculate durations in situations where a browser restart/refresh occurs.</p></div><p>The start_event method starts an internal timer within the SDK for a given event name. This timer works by taking the current timestamp and storing it in memory.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['start_event', 'timedEvent']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.start_event("timedEvent")</code></pre></div>
</div><p>The cancel_event method erases the timestamp associated with a given event name if a start_event was previously called for that event.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['cancel_event', 'timedEvent']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.cancel_event("timedEvent")</code></pre></div>
</div><p>The end_event method stops the timer and creates an event for the given name with the calculated duration and adds it to the event queue. You can also pass an event object to this method, and in that case, it will use the key value as the event name.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">//end event
Countly.q.push(['end_event', 'timedEvent']);

//or end event with additional data
Countly.q.push(['end_event',{
  "key": "timedEvent",
  "count": 1,
  "sum": 1.5,
  "segmentation": {
  "key1": "value1",
  "key2": "value2"
  }
}]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">//end event
Countly.end_event("timedEvent")

//or end event with additional data
Countly.end_event({
  "key": "timedEvent",
  "count": 1,
  "sum": 1.5,
  "segmentation": {
  "key1": "value1",
  "key2": "value2"
  }
});</code></pre></div>
</div><div class="callout callout--warning"><p>If end_event is not called, no event will be sent to the server.</p></div><h1 id="h_01HABTQ437NA2XTXAMAXSQ9MD5">Sessions</h1><p>Sessions are the continuous time blocks that indicates the user interacts with your website. Each recorded interaction after a session starts will be recorded under that session until a new session starts. </p><h2 id="h_01HABTQ437C35DZRN4C13RNA7K">Automatic Session Tracking</h2><p><span style="font-weight: 400;">To leave session tracking logic to the SDK you can just call:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['track_sessions']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_sessions();</code></pre></div>
</div><h2 id="h_01HABTQ437J7MQ9P10ES33VHHR">Manual Sessions</h2><p>If you need a custom session logic then you can use manual session methods to:</p><ul>
<li data-list-item-id="effb8239e51ff0de845b2cc1576dbb8b4">Starting a session at the beginning</li>
<li data-list-item-id="ea1f48ac1d63b3ba519f42cc34c25c277">Marking the end of a session</li>
</ul><p>Only use the methods below if you aren’t planning on using the automatic session tracking and set the <code>use_session_cookie</code> setting to false during init for more granular control of the session.</p><p><span style="font-weight: 400;">SDK will automatically report elapsed session duration with 60 seconds intervals (this can be modified during init with </span><code><span style="font-weight: 400;">session_update</span></code><span style="font-weight: 400;"> config option).</span></p><p><strong>Beginning a Session</strong></p><p>To begin a session:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['begin_session']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.begin_session();</code></pre></div>
</div><p><strong>Ending a session</strong></p><p>To end a session:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['end_session']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.end_session(sec)</code></pre></div>
</div><div class="callout callout--info"><p>When you change the device ID without merge (<code>change_id</code>, or <code>set_id</code> while the current ID is not one the SDK generated), the SDK ends the previous user's session. It starts a session for the new user only when you use automatic session tracking (<code>track_sessions</code>). With manual sessions, call <code>begin_session</code> for the new user yourself.</p></div><h1 id="h_01JF7TA0TASABV8RSAX2PWYAZ8">Content Zone</h1><p>The Content Zone feature enhances user engagement by delivering various types of content blocks, such as in-app messaging, ads, or user engagement prompts by utilizing Journeys. These content blocks are dynamically served from the content builder on the server, ensuring that users receive relevant and up-to-date information.</p><div class="callout callout--info"><p>For learning how you can use Journeys &amp; Content Builder to create In-App messages you can check <a href="https://support.countly.com/hc/en-us/articles/18995770340380" target="_blank" rel="noopener noreferrer">this</a> article.</p></div><p>Only thing you need to do to enable the this feature and start fetching content from the server according to your Journeys, use the following method:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(() =&gt; { Countly.content.enterContentZone(); });

// or
Countly.q.push(['content.enterContentZone']);

// or with filtering you can pick and choose which content to show
function filter(params) {
    var shouldContentBeShown = true;
    console.log("Content filter called with params:", params);
    // Add your content filtering logic here and determine whether to show content
    return shouldContentBeShown;
}

Countly.q.push(['content.enterContentZone', filter]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.content.enterContentZone();

// or with filtering you can pick and choose which content to show
function filter(params) {
    var shouldContentBeShown = true;
    console.log("Content filter called with params:", params);
    // Add your content filtering logic here and determine whether to show content
    return shouldContentBeShown;
}

Countly.content.enterContentZone(filter);</code></pre></div>
</div><p>This call will retrieve and display any available content for the user. It will also regularly check if a new content is available, and if it is, will fetch and show it to the user.</p><p>Links in content open in a new tab, and the page they open cannot control your site's tab. Content can open web (<code>http</code> and <code>https</code>) links, links relative to your site, contact links such as <code>mailto:</code> or <code>tel:</code>, and app links written as <code>scheme://</code>. It does not open any other link, such as a <code>javascript:</code> link.</p><div class="callout callout--info"><p>If consent is required, the content zone needs the <code>content</code> consent. Until it is given, <code>enterContentZone</code> waits, and the zone is entered as soon as the consent is given. Removing the consent closes the content on screen.</p></div><p>When the device ID changes without merge, the SDK exits the content zone and closes the previous user's content. Call <code>enterContentZone</code> again to show content to the new user.</p><h2 id="h_01KDQNWZHXSTWF997BNT8T7NP5">Fine Tuning Content</h2><p>If you need to trigger a Journey and display its content after a specific user action you can use the method below to fasten the process:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(() =&gt; { Countly.content.refreshContentZone(); });

// or
Countly.q.push(['content.refreshContentZone']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.content.refreshContentZone();</code></pre></div>
</div><p>If your Journeys start with an event, you can also list that event's key under Journey Trigger Events in the SDK behavior settings on your dashboard. When the SDK records such an event, it sends it right away and then asks for the journey's content, also when the content zone is not entered.</p><p>When you want to exit the content zone and stop the SDK from checking for available content, you can use this method. It also closes the content on screen, and content that arrives afterwards, journey content included, is not shown until you call <code>enterContentZone</code> again:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(() =&gt; { Countly.content.exitContentZone(); });

// or 
Countly.q.push(['content.exitContentZone']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.content.exitContentZone();</code></pre></div>
</div><p>If you need to change the frequency of content zone requests from default 30 seconds, you can give a custom value for intervals, in seconds, during init (min. 15 seconds):</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.content_zone_timer_interval = 45; // seconds
     
// Initialize the SDK</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key: "YOUR_APP_KEY",
  url: "https://your.server.ly",
  content_zone_timer_interval: 45, //seconds
});</code></pre></div>
</div><h2 id="h_01M4ZQ05C5SQGDGGQV26CF74AD">Global Content Segmentation</h2><p>You can add a segmentation to every event that content and feedback widgets record, for example to tell which part of your site they were shown on. Set it during init with <code>global_content_segmentation</code>, or at any time with <code>content.setGlobalContentSegmentation</code>:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.global_content_segmentation = { site_section: "store", plan: "pro" };

// Initialize the SDK

// or set it later
Countly.q.push(['content.setGlobalContentSegmentation', { site_section: "checkout" }]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key: "YOUR_APP_KEY",
  url: "https://your.server.ly",
  global_content_segmentation: { site_section: "store", plan: "pro" }
});

// or set it later
Countly.content.setGlobalContentSegmentation({ site_section: "checkout" });</code></pre></div>
</div><p>Each call replaces the previous segmentation, and <code>null</code> removes it. Values can be strings, numbers, booleans or arrays of these, and the SDK's internal limits for keys and values apply. The segmentation is kept in memory only, so set it on every page. It stays when the device ID changes.</p><p>It is added to the events of content (content zone and journey content) and of feedback widgets shown with <code>present_feedback_widget</code>, <code>feedback.showNPS</code>, <code>feedback.showSurvey</code> or <code>feedback.showRating</code>, or reported with <code>reportFeedbackWidgetManually</code> or <code>recordRatingWidgetWithID</code>. The rating popups of <code>presentRatingWidgetWithID</code>, <code>initializeRatingWidgets</code> and <code>enableRatingWidgets</code> do not get it. When an event already has a key of the same name, the event's own value is kept. Keys the server reads on these events, such as <code>rating</code>, <code>comment</code>, <code>closed</code>, <code>campaign_id</code>, <code>content_id</code>, <code>journey_id</code> and keys starting with <code>answ</code>, are left out.</p><h2 id="h_01M4ZQ05C6W7EHRHNPJ01JF5CM">Content Theme</h2><p>The SDK tells content and feedback widgets whether your site is shown in a light or a dark theme. Content is shown in dark mode when dark mode is enabled for it in the content builder.</p><p>By default the SDK follows your site. It uses the <code>color-scheme</code> that your page's CSS sets on the root element, or the <code>color-scheme</code> meta tag, when it names only light or only dark. Otherwise it uses the visitor's browser setting for light or dark mode. To set the theme yourself, use the <code>content_theme</code> init option or <code>content.setTheme</code> with one of these values:</p><ul>
<li data-list-item-id="e8283435be7923e8e8ea44f019e9bb5de">
<code>"dark"</code> or <code>"light"</code> - always use that theme</li>
<li data-list-item-id="eb94b1ba39e7173112d820c1cd50fb790">
<code>false</code> - do not pass a theme</li>
<li data-list-item-id="e20a999411af572d8a9a3bb5f29abb137">
<code>null</code> - follow the site (default)</li>
</ul><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.content_theme = "dark";

// Initialize the SDK

// or set it later, for example when the visitor switches your site's theme
Countly.q.push(['content.setTheme', "light"]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key: "YOUR_APP_KEY",
  url: "https://your.server.ly",
  content_theme: "dark"
});

// or set it later, for example when the visitor switches your site's theme
Countly.content.setTheme("light");</code></pre></div>
</div><p>The SDK reads the theme each time content or a feedback widget opens. Content already on screen keeps the theme it opened with.</p><h1 id="h_01HABTQ437CAD08ESRK6RMJ2FG">View Tracking</h1><p><span style="font-weight: 400;">SDK only provides manual views (you will need to determine when a view starts). Depending on your site's structure (MPA or SPA) you might need to modify how you track page views with the SDK.</span></p><h2 id="h_01JF056M0Y04NSX2GPN4132W9K"><span style="font-weight: 400;">Manual View Recording</span></h2><p><span style="font-weight: 400;">All views are auto-stopped meaning there can only be one view tracked at a time and it will end at the end of a session or when another one starts.</span></p><p><span style="font-weight: 400;">You can track the current page that the SDK initialized in by using the method below for MPAs. This uses </span><code><span style="font-weight: 400;">location.path</span></code><span style="font-weight: 400;"> as the page name and then reports it to the server:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['track_pageview']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_pageview();</code></pre></div>
</div><p><span style="font-weight: 400;">If </span><code><span style="font-weight: 400;">location.path</span></code><span style="font-weight: 400;"> as the page name is not useful for you (for Ajax updated contents and single page web applications), pass the page name as a parameter to record the new page view, for example</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['track_pageview', "pagename"]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_pageview("pagename");</code></pre></div>
</div><p><span style="font-weight: 400;">Here is a good example if your single-page app uses URL hash:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['track_pageview',location.pathname+location.hash]);

$(window).on('hashchange', function() {
  Countly.q.push(['track_pageview',location.pathname+location.hash]);
});</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_pageview(location.pathname+location.hash);

$(window).on('hashchange', function() {
  Countly.track_pageview(location.pathname+location.hash);
});</code></pre></div>
</div><p><span style="font-weight: 400;">If you are relying on the default page name assigned by the SDK you might like to ignore some URLs to exclude from tracking, such as dynamic URLs that include the user ID in the URL, internal URLs, or for any other reason. You may do so by providing another parameter with a list of strings of views to ignore or a list of regular expressions to ignore.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">//Ignoring specific page
Countly.q.push(['track_pageview',["/test-page"]]);

//Ignoring multiple specific pages
Countly.q.push(['track_pageview',["/test1", "/test2", "/test3"]]);

//Ignoring all /download/{download_id} pages but not /download page
Countly.q.push(['track_pageview',["/download/*"]]);

//Ignoring specific page while providing custom values (like hash value) for page view
Countly.q.push(['track_pageview', location.pathname+location.hash,["/test-page"]]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">//Ignoring specific page
Countly.track_pageview(["/test-page"]);

//Ignoring multiple specific pages
Countly.track_pageview(["/test1", "/test2", "/test3"]);

//Ignoring all /download/{download_id} pages but not /download page
Countly.track_pageview(["/download/*"]);

//Ignoring specific page while providing custom values (like hash value) for page view
Countly.track_pageview(location.pathname+location.hash, ["/test-page"]);</code></pre></div>
</div><p>Optionally, you may provide view segments (key/value pairs) to track them with the view (as the third parameter). There is a list of reserved segment keys that should not be used:</p><ul>
<li data-list-item-id="e8edbd2a14ee1ea25954100530ec39ddc">start</li>
<li data-list-item-id="ea83ebad816bfac31f5e3124c2e4d89b2">visit</li>
<li data-list-item-id="efc123208e925b9f352b395962505c4d5">bounce</li>
<li data-list-item-id="e1d50184f8d3222e68f89066d14d84951">end</li>
<li data-list-item-id="e57079b1dfae9ceb469087357044d023e">name</li>
<li data-list-item-id="ebac8f04746093e10883625cc1362e725">domain</li>
<li data-list-item-id="ef2291a4e4cc5cba790d1cbed20c7fc5a">view</li>
<li data-list-item-id="e8273d236dcf2101f1ae43a896c33e2b7">segment</li>
<li data-list-item-id="eff562e68671076b7da44e4de101bc3e1">platform</li>
</ul><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">//Provide view segments
Countly.q.push(['track_pageview', null, null, {theme:"red", mode:"fullscreen"}]);
</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">//Provide view segments
Countly.track_pageview(null, null, {theme:"red", mode:"fullscreen"});
</code></pre></div>
</div><h2 id="h_01HABTQ43780HVFRZME2BK1PZJ">Overriding View Name and URL Getters</h2><p><span style="font-weight: 400;">There are cases when determining the view name requires more complex logic, and in some cases, you will need to separate the URL and the View naming. This way you give a human readable page name, yet you have the valid URL underneath them to view action maps, such as clicks and scrolls.</span></p><p><span style="font-weight: 400;">To do so you may define the view name and URL getter functions. That way you won’t need to provide separate view names, rather the SDK will use this getter function to receive the proper view name and the URL you would like to use.</span></p><p><span style="font-weight: 400;">Here is an example of how to create a getter for View and URL.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">View getter</span> <span class="tabs-link">URL getter</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.getViewName = function(){
  //get base for our view
  var view = location.pathname;
  
  //if this is a page with dynamic id, we don't need id itself
  if (view.startsWith("/id/")) {
      view = "/id";
  }
  
  //now let's beautify the name
  //remove first character which always is slash (/)
  view = view.substring(1);
  
  //split by sub paths and use spaces instead
  view = view.split("/").join(" ");
  
  //upper case first letter
  view[0].toUpperCase() + view.substring(1)
  
  //return beautified view name
  return view;
}</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.getViewUrl = function(){
  //we want to have path and query string and hash as url
  return location.pathname + location.search + location.hash;
};</code></pre></div>
</div><h1 id="h_01HABTQ438A1RWJXN4K84XP16R">Device ID Management</h1><h2 id="h_01HABTQ438Y2NCA9PE3PZWSXTY">Retrieving Current Device ID</h2><p>Countly offers a convenience method (<code>get_device_id</code>) for you to get the current user's device ID:</p><pre class="wysiwyg-code-block"><code class="language-javascript">var id = Countly.get_device_id();</code></pre><p>SDK records the type of an ID. These types are:</p><ul>
<li data-list-item-id="ee981232b83a2d8d1fa00ec0aa5a06ab1"><code>DEVELOPER_SUPPLIED</code></li>
<li data-list-item-id="e88573e70e74f441326d1ea94bae10881"><code>SDK_GENERATED</code></li>
<li data-list-item-id="e40dd3da0659b71d00f64bfef92767b0e"><code>TEMPORARY_ID</code></li>
</ul><p><code>DEVELOPER_SUPPLIED</code> device ID means this ID was assigned by your internal logic. <code>SDK_GENERATED</code> device ID means the ID was generated randomly by the SDK, and <code>TEMPORARY_ID</code> device ID means the SDK is in offline mode.</p><p>You can get the device ID type of a user by calling the <code>get_device_id_type</code> function:</p><pre class="wysiwyg-code-block"><code class="language-javascript">var idType = Countly.get_device_id_type();</code></pre><p>You can use the <code>DeviceIdType</code> enums to evaluate the device ID type you retrieved:</p><pre class="wysiwyg-code-block"><code class="language-javascript">var idType = Countly.get_device_id_type();
if (idType === Countly.DeviceIdType.SDK_GENERATED) {
  // ...do something
}
</code></pre><h2 id="h_01HABTQ438H09ECC7YDDKNN68R">Changing Device ID</h2><p><span style="font-weight: 400;">You can change the device ID of a user with set_id method:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['set_id', "newId"]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.set_id("newId");</code></pre></div>
</div><p><span style="font-weight: 400;">This method's effect on the server will be different according to the type of the current ID stored in the SDK at the time you call it:</span></p><ul>
<li data-list-item-id="eb0fc55ee37e6e62a5f5e928fda75449c">
<span style="font-weight: 400;">If current stored ID is </span><code><span style="font-weight: 400;">SDK_GENERATED</span></code><span style="font-weight: 400;"> then in the server all the information recorded for that device ID will be merged to the new ID you provide and old user with the </span><code><span style="font-weight: 400;">SDK_GENERATED</span></code><span style="font-weight: 400;"> ID will be erased.</span>
</li>
<li data-list-item-id="e0712a039d6f356074891faed4994bbee">
<span style="font-weight: 400;">If the current stored ID is </span><code><span style="font-weight: 400;">DEVELOPER_SUPPLIED</span></code><span style="font-weight: 400;"> or </span><code><span style="font-weight: 400;">TEMPORARY_ID</span></code><span style="font-weight: 400;"> then in the server it will also create a new user with this new ID if it does not exist. An ID given in the page URL with </span><code><span style="font-weight: 400;">cly_device_id</span></code><span style="font-weight: 400;"> counts as </span><code><span style="font-weight: 400;">DEVELOPER_SUPPLIED</span></code><span style="font-weight: 400;"> here.</span>
</li>
</ul><div class="callout callout--info"><p><span style="font-weight: 400;">If you need a more complicated logic then you will need to use this method mentioned </span><a href="#h_01JCGK0D278963WZKBW7ZWPTDN" target="_self"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;"> instead.</span></p></div><p><span style="font-weight: 400;">NOTE: The call will reject invalid device ID values. A valid value is not null, not undefined, of type string and is not an empty string.</span></p><h2 id="h_01HABTQ438Q143GXWNZ096BH17">Temporary Device ID (Offline mode)</h2><p><span style="font-weight: 400;">Some cases do exist when you would like the SDK to collect data but not send it to the server until a certain point. Additionally, this mode allows you to delay providing the device_id property until a later time.</span></p><p><span style="font-weight: 400;">E.g. if you would like to track your users with a custom device_id, such as with your internal customer ID, and you may only receive that value as soon as the user logs in. Yet, you would also like to track what the user did before logging in.</span></p><p><span style="font-weight: 400;">Using offline mode within this context allows you to omit the user merging and server overhead that comes with it, including any possibly skewed aggregation data.</span></p><div class="callout callout--warning"><p><span style="font-weight: 400;">If offline mode is entered and consent was enabled, all previously given consent will be removed. This means that all features will cease to function until new consent has been given again. Therefore after entering the offline mode, you should reestablish consent again.</span></p></div><p><span style="font-weight: 400;">To launch the SDK in offline mode, simply provide the offline_mode config value as true. At this point you may omit providing the device_id value if you would like.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.debug = false;
Countly.app_key = "YOUR_APP_KEY";
Countly.url = "https://try.count.ly";
Countly.offline_mode = true;

Countly.init();</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  debug:false,
  app_key:"YOUR_APP_KEY",
  url: "https://try.count.ly",
  offline_mode: true
});</code></pre></div>
</div><p><span style="font-weight: 400;">Or you can enable offline mode at any point later in the SDK.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['enable_offline_mode']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.enable_offline_mode();</code></pre></div>
</div><p><span style="font-weight: 400;">If you would like to disable offline mode and optionally provide the device_id at a later time, you may do so by adhering to the following:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['disable_offline_mode', device_id]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.disable_offline_mode(device_id);</code></pre></div>
</div><p>The requests recorded in offline mode wait in the browser's local storage. Once offline mode ends, they are sent with the real device ID. This also happens when a later page, in the same tab or in another one, starts with a real device ID.</p><h2 id="01JBBJ304CMXVQNECECHTHAAG0">Device ID Generation</h2><p>By default Countly generates and assigns a random device ID (UUID) to each device that visits your website. This ID is saved at the localstorage of the browser. Assuming the localstorage is not cleared, this device will be recognized with this stored ID from now on.</p><p>Limitations to this method:</p><ul>
<li data-list-item-id="eb24adfb0f1075b00e6c3adb70c897058">Multiple users using the same device would be seen as a single user</li>
<li data-list-item-id="ec46cd8333e45afd86636b42ac9084d04">When a user reaches to your website from multiple devices or browsers in incognito mode then all devices would be seen as separate users</li>
</ul><p>If these scenarios are an issue of concern to you, you can mitigate them with various device management strategies like:</p><ul>
<li data-list-item-id="ea95211920dc9ff1a4afccaa6d5c7e96e">Adding a login/authentication page and assigning device ID there</li>
<li data-list-item-id="e0aa8a1d89cf519c5ad379125aa2c6377">Entering the offline mode (mentioned above) until you identify the user and assigning the ID then</li>
</ul><p>You can also provide an ID during init to prevent the SDK from generating a random ID:</p><pre class="wysiwyg-code-block"><code class="language-javascript">// adding device ID here will prevent the generation of a random ID
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "https://your.server",
  device_id:"yourDeviceID",
});</code></pre><p>A <code>device_id</code> given as <code>null</code> or as an empty string counts as not given, so the SDK generates an ID.</p><p>You can also provide an ID in the search query of the link that opens your site. If you use the param <code>cly_device_id</code> its value will be set as the device ID instead of generating a random one. Percent-encode the value in the link, for example with <code>encodeURIComponent</code>: the SDK decodes it, so <code>john%40mail.com</code> becomes <code>john@mail.com</code>.</p><pre class="wysiwyg-code-block"><code class="language-javascript">// you can assign a device ID to a user through a link that you have provided to them by adding cly_device_id to your url query
yoursite.com + ?cly_device_id=yourDeviceID
</code></pre><p>If you want to erase the previously stored device ID from the storage you can set clear_stored_id flag to true at the init config:</p><pre class="wysiwyg-code-block"><code class="language-javascript">// this will erase the stored device ID from the local storage every time the Countly is initialized
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "https://try.count.ly",
  clear_stored_id: true,
});
</code></pre><div class="callout callout--info">
<p class="callout__title"><strong>Device ID Priority</strong></p>
<p>If you have used multiple methods to set a device ID for your users during your first init, Countly would fall back to the device ID priority hierarchy to assign the the correct ID for your user. This hierarchy is as follows:</p>
<p>URL set ID &gt; Developer set ID &gt; Temp ID (offline mode) &gt; SDK generated ID</p>
</div><h1 id="h_01M4ZQ05C7VEDVPND6JAGJF671">Push Notifications</h1><p>Countly gives you the ability to send push notifications to the visitors of your website with the Web SDK integration. Visitors who allowed notifications receive them from their browser, also while your site is not open. For more information on how to best use this feature you can check <a href="https://support.countly.com/hc/en-us/articles/26412512035484" target="_blank" rel="noopener noreferrer">this</a> article.</p><div class="callout callout--info"><p>Web push needs a Countly server with web push support (Countly 26.10 or later, set up in the new dashboard), and your site must be served over HTTPS (or from <code>localhost</code> while testing).</p></div><h2 id="h_01M4ZQ05C809PYFR85MGEMETK9">Integration</h2><p>Web push works through a service worker, a script the browser runs in the background to receive notifications and handle clicks on them. The SDK comes with Countly's service worker, <code>countly_sw.js</code>, which you serve from your own site:</p><ol>
<li data-list-item-id="e1b8e63f952bddb3dca456a174f390ca6">Take <code>lib/countly_sw.js</code> of the SDK version your pages use, from the <code>countly-sdk-web</code> npm package or from the SDK's <a href="https://github.com/Countly/countly-sdk-web/tree/master/lib" target="_blank" rel="noopener noreferrer">GitHub repository</a>, and serve it from your site's root, for example as <code>https://yourdomain.com/countly_sw.js</code>. Browsers accept a service worker only from the same origin as your pages.</li>
<li data-list-item-id="e73014c7fe89359a24b879668b4f3ff07">Replace the file with the new version's copy whenever you upgrade the SDK. With <code>debug</code> enabled, the SDK warns in the console when the service worker's version is not its own.</li>
<li data-list-item-id="e04243ebf2cfa22fd32e3da6560d1382b">Copy your application's VAPID public key from your dashboard (see <a href="#h_01M4ZQ05CEJ26NTK6TC80Q8MXH" target="_self">Setting up Credentials</a>) and give it to the SDK during init with <code>push_vapid_public_key</code>.</li>
</ol><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.app_key = "YOUR_APP_KEY";
Countly.url = "https://yourdomain.com";
Countly.push_vapid_public_key = "YOUR_VAPID_PUBLIC_KEY";
// where you serve the service worker, "/countly_sw.js" by default
Countly.push_service_worker_path = "/countly_sw.js";

// Initialize the SDK</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key: "YOUR_APP_KEY",
  url: "https://yourdomain.com",
  push_vapid_public_key: "YOUR_VAPID_PUBLIC_KEY",
  // where you serve the service worker, "/countly_sw.js" by default
  push_service_worker_path: "/countly_sw.js"
});</code></pre></div>
</div><p>The SDK registers the service worker under a scope of its own, the <code>countly-push/</code> folder next to the file (<code>/countly-push/</code> for <code>/countly_sw.js</code>), so it never replaces your site's own service worker. Do not put pages of your site in that folder. If you serve the file from another path or under another name, give its path with <code>push_service_worker_path</code>. A file name without "countly" or "push" in it stays clear of ad blocker rules, which already block the service worker files of other push providers by name.</p><h2 id="h_01M4ZQ05C9GR0ZG98V6G39HKF2">Enabling Push</h2><p>Ask the visitor for permission and subscribe them by calling <code>enable_push_notifications</code>, for example when they click a button. Browsers show the permission prompt only in response to a user action, so call it directly in the click handler, not through <code>Countly.q</code>, after a timer or after another asynchronous step. With asynchronous loading, the method exists only once the SDK has loaded, so enable your button then.</p><pre class="wysiwyg-code-block"><code class="language-javascript">document.getElementById("enable-push").addEventListener("click", function () {
  Countly.enable_push_notifications().then(function (result) {
    if (result.subscribed) {
      console.log("Subscribed to push notifications");
    } else {
      console.log("Push notifications are not enabled:", result.reason, result.error);
    }
  });
});</code></pre><p>The returned promise resolves with an object. <code>subscribed</code> is true when the visitor is subscribed, and <code>endpoint</code> then holds the browser's push address. Otherwise <code>reason</code> tells why:</p><ul>
<li data-list-item-id="e62a2d04342b19a5fdd6172105e896c08">
<code>"unsupported"</code> - the browser does not support web push here</li>
<li data-list-item-id="e2ced8bb1d176e40673e457b86e22cc9b">
<code>"no_consent"</code> - the <code>push</code> consent is not given</li>
<li data-list-item-id="e0991c3a846f8854bdc931582b3968fa5">
<code>"missing_vapid_key"</code> or <code>"invalid_vapid_key"</code> - no VAPID public key was given, or it is not a valid key</li>
<li data-list-item-id="ee075e42a5f002df3511667b85bd17e91">
<code>"denied"</code> or <code>"default"</code> - the visitor refused or dismissed the permission prompt</li>
<li data-list-item-id="e326db332546d9c953e6aef95effccbc2">
<code>"service_worker_conflict"</code> - another service worker file is registered for the scope</li>
<li data-list-item-id="eb0b6a68205390f3a209f16b465889944">
<code>"service_worker_redundant"</code> or <code>"service_worker_missing"</code> - the service worker failed to install, or the registration you gave has no service worker</li>
<li data-list-item-id="e4038baa088dfc29a15ad49b20c970927">
<code>"timeout"</code> - the browser did not finish subscribing within <code>push_subscribe_timeout</code> (30000 milliseconds by default), so you can try again later</li>
<li data-list-item-id="e5829400edaa57a55ef4fa7eac67a759b">
<code>"subscription_conflict"</code> - another push provider's subscription uses the scope</li>
<li data-list-item-id="e1cdb598aaa3409e74f59cf6ac7a657cd">
<code>"disabled"</code> - <code>disable_push_notifications</code> was called while subscribing</li>
<li data-list-item-id="e1452bec6ac7eb8721b39f51ed5056d62">
<code>"error"</code> - anything else, and <code>error</code> then names the error, for example <code>"AbortError: Registration failed - push service error"</code>
</li>
</ul><p>If the visitor refused, browsers do not let the page ask again. The visitor then has to allow notifications for your site in the browser's settings.</p><p>You need to call <code>enable_push_notifications</code> only once for each visitor. On later page loads the SDK keeps the subscription up to date by itself while the visitor allows notifications: it registers the visitor without a prompt and sends the push token again when needed, once per session with <code>track_sessions</code> and otherwise once per page load. For this, the browser also checks for a newer <code>countly_sw.js</code> on each page load of a subscribed visitor, which is one small request to your site. To turn the automatic registration off, set <code>push_auto_register</code> to false during init and call <code>enable_push_notifications</code> yourself.</p><h2 id="h_01M4ZQ05CAJKMTJHC1BEKTFQTJ">Disabling Push</h2><p>To unsubscribe the visitor, call <code>disable_push_notifications</code>. It works without consent, and its promise resolves with <code>unsubscribed</code> and, when that failed, a <code>reason</code> and an <code>error</code>. The SDK remembers this choice across page loads, so the automatic registration does not subscribe the visitor again; only a new <code>enable_push_notifications</code> call does. With <code>storage: "none"</code>, the choice holds only for the current page.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['disable_push_notifications']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.disable_push_notifications().then(function (result) {
  console.log("Unsubscribed:", result.unsubscribed);
});</code></pre></div>
</div><p><code>opt_out</code> also takes Countly's push subscription off the browser. After <code>opt_in</code>, call <code>enable_push_notifications</code> to subscribe the visitor again.</p><h2 id="h_01M4ZQ05CB8KXN00GRD7N87SD1">Deep Links</h2><p>When a visitor clicks a notification or one of its buttons, the browser opens the URL you gave to that notification or button on the dashboard. Only <code>http</code> and <code>https</code> URLs are opened, and the click is recorded in any case. If a tab of your site already shows that URL, Countly's service worker brings it to the front instead of opening another one. A notification without a URL opens nothing.</p><h2 id="h_01M4ZQ05CC6SYF4RYPBBMX57X5">Handling Push Callbacks</h2><p>The SDK records notification clicks by itself, as <code>[CLY]_push_action</code> events. To act on notifications in your own code, set a listener with the <code>push_notification_listener</code> init option or with <code>set_push_notification_listener</code>:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.push_notification_listener = function (event) {
  if (event.type === "clicked") {
    console.log("Notification clicked:", event.title, event.url, event.payload);
  }
};

// Initialize the SDK</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key: "YOUR_APP_KEY",
  url: "https://yourdomain.com",
  push_vapid_public_key: "YOUR_VAPID_PUBLIC_KEY",
  push_notification_listener: function (event) {
    if (event.type === "clicked") {
      console.log("Notification clicked:", event.title, event.url, event.payload);
    }
  }
});

// or set it later
Countly.set_push_notification_listener(function (event) {
  console.log(event.type, event.messageId);
});</code></pre></div>
</div><p>The listener gets an object with these properties:</p><ul>
<li data-list-item-id="e09d2569536edc511724cb7efd032be90">
<code>type</code> - <code>"received"</code> when the notification was shown, <code>"clicked"</code> when the visitor clicked it, <code>"closed"</code> when it was dismissed</li>
<li data-list-item-id="ee869064391131273636c31c89e48d0c6">
<code>messageId</code>, <code>title</code>, <code>message</code> - the message's ID, title and text</li>
<li data-list-item-id="e746ab1cc3209a2624b97084de8bb66d7">
<code>url</code> - for a click, the URL of what was clicked, otherwise the notification's URL</li>
<li data-list-item-id="ed54c0e5fad395dffec33258e1ffb067d">
<code>buttons</code> - the notification's buttons, each with a <code>title</code> and a <code>url</code>
</li>
<li data-list-item-id="e6f167338787c9a9c03d995dd6067eb88">
<code>buttonIndex</code>, <code>buttonTitle</code> - for a click, 0 and an empty title when the notification itself was clicked, 1 or 2 and the button's title for a button</li>
<li data-list-item-id="e062bf0070fe71f28e16375f58f76647b">
<code>payload</code> - the whole message as your server sent it, including the custom data you added to it</li>
</ul><p>"received" and "closed" reach every open page of your site, and "clicked" reaches one page. A click made while no page of your site was open is recorded by the service worker and reported to the listener of the next page that opens. Whether "closed" is reported depends on the browser and the operating system: some do not report it, and some report it together with a click.</p><p>Call <code>record_push_action(messageId, buttonIndex)</code> only if you show Countly's notifications with your own service worker code instead of <code>countly_sw.js</code>. With <code>countly_sw.js</code> the clicks are already recorded, and calling it as well counts them twice.</p><h2 id="h_01M4ZQ05CDZRPTAAEE1KV0DJHY">Using Your Own Service Worker</h2><p>If your site already runs a service worker, or another push provider manages your site's service worker registrations, you can import <code>countly_sw.js</code> into your own service worker instead of serving it on its own. Serve a copy of <code>countly_sw.js</code> of the SDK version your pages use, import it in your service worker, and pass your service worker's registration to the SDK with <code>push_service_worker_registration</code>:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Service worker</span> <span class="tabs-link">Page</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">// your service worker, for example /sw.js

// optional, before the import: keep full control of install and activate
// (otherwise the import calls skipWaiting() on install and clients.claim() on activate)
self.COUNTLY_PUSH_LIFECYCLE = false;

// a copy of countly_sw.js that your site serves, of the SDK version your pages use
importScripts("/js/sw-addon-26.8.0.js");

// your own handlers follow; leave Countly's pushes to the imported code
self.addEventListener("push", function (event) {
  var payload = event.data ? event.data.json() : {};
  if (payload.c &amp;&amp; payload.c.i) {
    return;
  }
  // show your own notification here
});</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">navigator.serviceWorker.register("/sw.js").then(function (registration) {
  Countly.init({
    app_key: "YOUR_APP_KEY",
    url: "https://yourdomain.com",
    push_vapid_public_key: "YOUR_VAPID_PUBLIC_KEY",
    push_service_worker_registration: registration
  });
});</code></pre></div>
</div><p>The imported code handles only Countly's notifications. Before the import you can also set <code>self.COUNTLY_PUSH_DEBUG = true</code> to log every push, click and close while debugging, and <code>self.COUNTLY_PUSH_PERSIST = false</code> if your pages use <code>storage: "none"</code>. You can find a complete example in <a href="https://github.com/Countly/countly-sdk-web/blob/master/examples/example_custom_sw.js" target="_blank" rel="noopener noreferrer">example_custom_sw.js</a>.</p><h2 id="h_01M4ZQ05CEJ26NTK6TC80Q8MXH">Setting up Credentials</h2><p>Web push uses VAPID keys instead of the credentials of mobile push services. Generate a VAPID key pair for your application under Web Push (VAPID) in the push settings on your Countly dashboard, download the keys and keep them safe, then copy the public key into <code>push_vapid_public_key</code>. The private key stays on your Countly server.</p><div class="callout callout--warning"><p>If you generate new VAPID keys, put the new public key in <code>push_vapid_public_key</code> at the same time. Visitors who allowed notifications are moved to the new key when they next visit your site, and those who do not come back stop receiving notifications.</p></div><h2 id="h_01M4ZQ05CFRQV88M3TGYQ591V0">Consent</h2><p>If consent is required, web push needs the <code>push</code> consent. Without it, <code>enable_push_notifications</code> resolves with reason <code>"no_consent"</code> and clicks are not recorded; clicks made in the meantime are recorded once the consent is given. Removing the consent takes Countly's push subscription off the browser. <code>disable_push_notifications</code> works without consent.</p><h2 id="h_01M4ZQ05CG92TYHH9DAFP0DRR9">Browser Support and Limitations</h2><ul>
<li data-list-item-id="ec77dbe195deafc8660730f7a66397387">On iPhone and iPad (iOS and iPadOS 16.4 and later), web push works only in a web app that the visitor added to their Home Screen. In Safari itself, <code>enable_push_notifications</code> resolves with reason <code>"unsupported"</code>.</li>
<li data-list-item-id="e30607d074dfa6870a2c006fc2a73f4bd">Safari shows no notification buttons, and desktop Firefox shows them from version 152 on.</li>
<li data-list-item-id="ed8029ef5001153fb8dd6a4ac05d88926">Web push is not available in sandboxed iframes without <code>allow-same-origin</code>, in some private windows, or in webviews without service worker support. There the push methods resolve with reason <code>"unsupported"</code>, and the rest of the SDK keeps working.</li>
<li data-list-item-id="e3e3b9169d2cfc6d0f353bef23b3610d7">A device ID change without merge moves the browser's push subscription from the previous user to the new one, so on a shared computer the previous user's notifications stop arriving. A change with merge keeps the subscription with the user.</li>
<li data-list-item-id="e343a912862b9c29c9c63e0e56be76ae1">Use one Countly app with push per service worker scope. If two apps on your site use push, give each its own <code>push_service_worker_scope</code>, for example <code>/countly-push-other/</code>. Do the same for an app that does not use push but gets the <code>push</code> consent and loses it later, for example through a cookie banner that removes all consents: removing the consent there takes away the subscription of the app that uses push.</li>
</ul><h1 id="h_01J0AYW920ZVG0T82DM4ABHXDJ">User Location</h1><p>With the SDK integrated into your website, you might want to track your user location. By default, the Countly Server uses the GeoIP database to deduce a user's location from the coming requests (you can check details of it from <a href="https://support.count.ly/hc/en-us/articles/4403281285913-User-Visitor-Profiles#h_01HBPA9VW7HRTFJSMHZBA0X9X4" target="_blank" rel="noopener noreferrer">here</a>). However the SDK provides the ability to set custom locations for your users.</p><h2 id="h_01J0AYWGFJN5H3E36F8HT59RT5">Setting Location</h2><p>There are 3 location parameters that can be provided with the SDK:</p><ul>
<li data-list-item-id="ee9ef437efe6dc5374e09079841727127">Country code in the two-letter, ISO standard ("jp", "gr" etc.)</li>
<li data-list-item-id="ecd50ca53881d7ddc07380d1e8021a3ae">City name ("Kyoto", "Athens" etc.)</li>
<li data-list-item-id="e0c1a938a58352e0c9a20633b03fda960">Your user’s IP address</li>
</ul><p>You can provide any of these information while initializing the SDK:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">// you can directly provide the city and the country code
Countly.city = "Tokyo";
Countly.country_code = "jp";
// or you can provide the ip address
Countly.ip_address = "198.168.1.1";
     
// Initialize the SDK</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key: "YOUR_APP_KEY",
  url: "https://your.server.ly",
  //  you can directly provide the city and the country code
  city: "Tokyo",
  country_code: "jp",
  // or you can provide the ip address    
  ip_address: "198.168.1.1",
});</code></pre></div>
</div><h1 id="h_01HABTQ438V4VMNJPJF0MQECSZ">Heatmaps</h1><p>Heatmaps feature is a web exclusive plugin that helps you to visualize user interactions on your website. Web SDK supports this functionality by providing user click and scroll information to your server. Then from your server, you can trigger Heatmaps overlay to visualize these click clusters and scroll zones on your website.</p><p>To display this overlay the SDK loads certain scripts from your server. To enable these scripts to be loaded from somewhere else other than the Countly server SDK sends information to (for example your internal server), the SDK offers a whitelisting option during the initialization. To whitelist domains other than your Countly server you should provide an array of these domains, as String values, under the <code>heatmap_whitelist</code> flag during the initialization:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.app_key = "YOUR_APP_KEY";
Countly.url = "https://try.count.ly";
Countly.heatmap_whitelist = ["https://you.domain1.com", "https://you.domain2.com"];
</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "https://try.count.ly",
  heatmap_whitelist: ["https://you.domain1.com", "https://you.domain2.com"]
});</code></pre></div>
</div><h2 id="h_01HABTQ438Q028VRE7KA0Y1BMA">Tracking Clicks</h2><p><span style="font-weight: 400;">This method will automatically track clicks on the last reported view and display them on the heatmap.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['track_clicks']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_clicks();</code></pre></div>
</div><p><span style="font-weight: 400;">In the event you are facing issues with viewing heatmaps, kindly go through this </span><a href="https://support.count.ly/hc/en-us/articles/360037639651-Views-and-heatmaps#heatmaps-troubleshooting"><span style="font-weight: 400;">Troubleshooting guide</span></a><span style="font-weight: 400;">.</span></p><div class="callout callout--info">
<p class="callout__title"><strong>Viewing heatmaps with HTTP/HTTPS content:</strong></p>
<p>Note that browsers do not allow loading HTTP iframe content on HTTPS websites. For this reason, if you are using HTTPS on your Countly instance, you will only be able to view HTTPS content and no HTTP page content will be visible.</p>
</div><p><span style="font-weight: 400;">After you integrate the SDK and start sending click data, all generated heatmaps may be viewed under Analytics &gt; Heatmaps, as shown below:</span></p><div class="img-container"><img src="https://support.countly.com/hc/article_attachments/9545658580121" alt="001.png"></div><h2 id="h_01HABTQ438184HFAE37E78K9VP">Tracking Scrolls</h2><p><span style="font-weight: 400;">This method will automatically track scrolls on the last reported view and display them on the heatmap.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['track_scrolls']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_scrolls();</code></pre></div>
</div><p><span style="font-weight: 400;">As with Click Heatmaps, collected data is viewable under Analytics &gt; Heatmaps. You may change the heatmap type on the top bar once a view is open.</span></p><div class="img-container"><img src="https://support.countly.com/hc/article_attachments/9545659738009" alt="002.png"></div><h1 id="h_01HABTQ438YJDHDMKPS8X3YK99">Remote Config</h1><p><span style="font-weight: 400;">Remote Config feature enables you to fetch data that you have created in your server. Depending on the conditions you have set, you can fetch data from your server for the specific users that fits those conditions and process the Remote Config data in anyway you want. Whether to change the background color of your site to showing a certain message, the possibilities are virtually endless. For more information on Remote Config please check </span><a href="https://support.count.ly/hc/en-us/articles/9895605514009-Remote-Config" target="_blank" rel="noopener noreferrer"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;">.</span></p><p><span style="font-weight: 400;">While fetching Remote Config, the SDK will automatically enroll the user to A/B testing. But you are able to explicitly enroll (or not) your users to the A/B testing while fetching the remote config values or afterwards. For more information on A/B testing please check </span><a class="cv-until-26.01" href="https://support.count.ly/hc/en-us/articles/4416496362393-A-B-Testing-" target="_blank" rel="noopener noreferrer"><span style="font-weight: 400;">here</span></a> <a class="cv-since-27.0" href="https://support.countly.com/hc/en-us/articles/30510236105756" target="_blank" rel="noopener noreferrer"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;">.</span></p><h2 id="h_01HABTQ438MKGNJ0DCP8J8YFTG">Automatic Remote Config</h2><p><span style="font-weight: 400;">Automatic Remote Config functionality is disabled by default and needs to be explicitly enabled. When automatic Remote Config is enabled, the SDK will try to fetch it upon some specific triggers. For example, after SDK initialization or changing device ID.</span></p><p><span style="font-weight: 400;">You may enable this feature by providing to the </span><em><span style="font-weight: 400;">remote_config</span></em><span style="font-weight: 400;"> flag a callback function or by setting it to true while initializing the SDK.</span></p><p><span style="font-weight: 400;">If you provide a callback, the callback will be called when the Remote Config is initially loaded and when it is reloaded if you change the device_id. This callback should have two parameters, first is for error, and second is for the Remote Config object.</span></p><p>The callback is also called when fetching fails. The first parameter is then an error, and the second holds the values stored from the last successful fetch, or an empty object if there are none. This applies to the callbacks of <code>fetch_remote_config</code> as well.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">// in your Countly init script
Countly.app_key = "YOUR_APP_KEY";
Countly.url = "https://try.count.ly";
Countly.debug = true;
Countly.remote_config = true;

// OR

// provide a callback to be notified when configs are loaded
Countly.app_key = "YOUR_APP_KEY";
Countly.url = "https://try.count.ly";
Countly.debug = true;
Countly.remote_config = function(err, remoteConfigs){
  if (!err) {
    //we have our remoteConfigs here
    console.log(remoteConfigs);
  }
};</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">// in your Countly init script
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "https://try.count.ly",
  debug: true,
  remote_config: true 
});

// OR

// provide a callback to be notified when configs are loaded
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "https://try.count.ly",
  debug: true,
  remote_config: function(err, remoteConfigs){
    if (!err) {
      //we have our remoteConfigs here
      console.log(remoteConfigs);
    }
  }
});</code></pre></div>
</div><h2 id="h_01HABTQ438B1KZJH5N80BB1RPW">Manual Remote Config</h2><p><span style="font-weight: 400;">If you want, you can manually fetch the Remote Config in order to receive the latest value anytime after the initialization. To do so you have to use the </span><em><span style="font-weight: 400;">fetch_remote_config</span></em><span style="font-weight: 400;"> call. This method is also used for reloading the values for updating them according to the latest changes you made on your server.</span></p><p><span style="font-weight: 400;">By using this method, you can simply load the entire object or load some specific keys or omit some specific keys in order to decrease the amount of data transfer needed, assuming the values for some of the keys are large. This call will automatically save the fetched keys internally.</span></p><h3 id="h_01HABTQ438JQZ96YKJ89P3C8P4">Fetch All Keys</h3><p>Here you so not need to provide any parameters to the call but providing a callback is the recommended practice. <span style="font-weight: 400;">This callback should have two parameters, first is for error, and second is for the Remote Config object.</span></p><pre class="wysiwyg-code-block"><code class="language-javascript">// load the whole configuration object with a callback
Countly.fetch_remote_config(function(err, remoteConfigs){
  if (!err) {
    console.log(remoteConfigs);
  // or do something else here if you want with remoteConfigs object
  }
});

// or whole configuration object with no params
Countly.fetch_remote_config();</code></pre><h3 id="h_01HABTQ438DFHHZ77E03C3H0QF">Fetch Specific Keys</h3><p>Here the keys should be provided as string values in an array, as the first parameter in <em>fetch_remote_config</em> call. You can provide a callback function as a second parameter. <span style="font-weight: 400;">This callback should have two parameters, first is for error, and second is for the Remote Config object.</span></p><pre class="wysiwyg-code-block"><code class="language-javascript">// load specific keys only, as `key1` and `key2`
Countly.fetch_remote_config(["key1","key2"], function(err, remoteConfigs){
  if (!err) {
    console.log(remoteConfigs);
    // or do something else here if you want with remoteConfigs object
  }
});

</code></pre><h3 id="h_01HABTQ4384QKB945JFQVPMJT9">Fetch All Except Specific Keys</h3><p>Here the first parameter should be set to 'null' or 'undefined' and the keys that you want to omit must be provided as the second parameter as an array of keys as string. As a third parameter you can provide a callback function. <span style="font-weight: 400;">This callback should have two parameters, first is for error, and second is for the Remote Config object.</span></p><pre class="wysiwyg-code-block"><code class="language-javascript">// load all key values except specific keys, as `key1` and `key2'
Countly.fetch_remote_config(null, ["key1","key2"], function(err, remoteConfigs){
  if (!err) {
    console.log(remoteConfigs);
    // or do something else here if you want with remoteConfigs object
  }
});</code></pre><h2 id="h_01HABTQ438FY9D5GRKKBVJTV7S">Accessing Remote Config Values</h2><p><span style="font-weight: 400;">You may call </span><em><span style="font-weight: 400;">get_remote_config</span></em><span style="font-weight: 400;"> each time you would like to receive the Remote Config object of a value for a specific key or all keys from your local storage.</span></p><p><span style="font-weight: 400;">This method should be called once the Remote Config have been successfully loaded, or it will simply return an empty object or undefined values.</span></p><pre class="wysiwyg-code-block"><code class="language-javascript">//get whole Remote Config object
var remoteConfig = Countly.get_remote_config();

//or get value for specific key like 'test'
var test = Countly.get_remote_config("test");</code></pre><h2 id="h_01HABTQ438D3D1TEAHTRB8TG1M">A/B Testing</h2><p><span style="font-weight: 400;">To do so you have to set the use_explicit_rc_api flag to true during init (by default it is </span><em><span style="font-weight: 400;">false</span></em><span style="font-weight: 400;">). This will use the new Remote Config API and enroll your users to the A/B testing if they are eligible. However if you want to use the new API without enrolling your users automatically </span><em><span style="font-weight: 400;">rc_automatic_optin_for_ab </span></em><span style="font-weight: 400;">flag should be set to false during init (by default it is </span><em><span style="font-weight: 400;">true</span></em><span style="font-weight: 400;">).</span></p><p><span style="font-weight: 400;">If you would like to enroll user to A/B testing without going through the Remote Config API, instead you can use the call </span><em><span style="font-weight: 400;">enrollUserToAb </span></em><span style="font-weight: 400;">with keys (an array of string values) that you want to enroll the user to.</span></p><pre class="wysiwyg-code-block"><code class="language-javascript">// enrolling user for 'key1' and 'key2'
Countly.enrollUserToAb(["key1","key2"]);</code></pre><h2 id="h_01HABTQ438QWJV6X4MDDBDBKBW">Consent</h2><p>If consents are enabled, to fetch the Remote Config data you have to provide the 'remote-config' consent for this feature to work.</p><h1 id="h_01HABTQ438JABXJNTKRC4T9QXV">User Feedback</h1><p>If you want to receive feedback from your users, there are a couple of ways you can do that in Countly. Users can leave feedback through Feedback Widgets (Surveys, NPS, Ratings). With the help of these widgets, you can ask your customers multiple questions and learn about their opinions and preferences in detail.</p><div class="tabs"></div><h2 id="h_01HABTQ438NWHSRCMAV4RJJVWX">Feedback Widgets</h2><div class="callout callout--info"><p>Feedback Widgets is a <a href="https://countly.com/enterprise" target="_blank" rel="noopener noreferrer">Countly Enterprise</a> plugin.</p></div><p>It is possible to display 3 kinds of feedback widgets: <a class="cv-until-26.01" href="https://support.count.ly/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-#h_01HAY62C2QB9K7CRDJ90DSDM0D" target="_blank" rel="noopener noreferrer">NPS</a> <a class="cv-since-27.0" href="https://support.countly.com/hc/en-us/articles/30537166942620" target="_blank" rel="noopener noreferrer">NPS</a>, <a class="cv-until-26.01" href="https://support.count.ly/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-#h_01HAY62C2Q965ZDAK31TJ6QDRY" target="_blank" rel="noopener noreferrer">Survey</a> <a class="cv-since-27.0" href="https://support.countly.com/hc/en-us/articles/30537166942620" target="_blank" rel="noopener noreferrer">Survey</a> and <a class="cv-until-26.01" href="https://support.count.ly/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-#h_01HAY62C2R4S05V7WJC5DEVM0N" target="_blank" rel="noopener noreferrer">Rating</a> <a class="cv-since-27.0" href="https://support.countly.com/hc/en-us/articles/30535855337756" target="_blank" rel="noopener noreferrer">Rating</a>.</p><p>For more detailed information about Feedback Widgets, you can refer to <a class="cv-until-26.01" href="https://support.countly.com/hc/en-us/articles/4652903481753-Feedback-Overview" target="_blank" rel="noopener noreferrer">here</a> <a class="cv-since-27.0" href="https://support.countly.com/hc/en-us/articles/30537166942620" target="_blank" rel="noopener noreferrer">here</a>.</p><div class="callout callout--warning"><p>Before any feedback widget can be shown, you need to create them in your Countly dashboard.</p></div><p>To simply show available widgets to your users you can use the methods available through the <code>feedback</code> interface. These methods will take a single parameter:</p><ul><li data-list-item-id="ef67ba1deddb9bd3e7cc5ee937f98042c">nameTagOrID - String value to select a widget according to its name, tag or ID (optional)</li></ul><p>If this value is not provided or no widget with the provided parameter can be found it will display the first widget available instead:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(() =&gt; { Countly.feedback.showNPS("nameTagOrID"); });
Countly.q.push(() =&gt; { Countly.feedback.showSurvey("nameTagOrID"); });
Countly.q.push(() =&gt; { Countly.feedback.showRating("nameTagOrID"); });

// or
Countly.q.push(["feedback.showNPS", "nameTagOrID"]);
Countly.q.push(["feedback.showSurvey", "nameTagOrID"]);
Countly.q.push(["feedback.showRating", "nameTagOrID"]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.feedback.showNPS("nameTagOrID");
Countly.feedback.showSurvey("nameTagOrID");
Countly.feedback.showRating("nameTagOrID");</code></pre></div>
</div><div class="callout callout--info"><p>If you need a more complex logic to display your widgets you can check extended documentation from <a href="#h_01JF06CEVMYPPTDFTTTJ2DG7F6" target="_blank" rel="noopener noreferrer">here</a>.</p></div><p>The segmentation you set as <a href="#h_01M4ZQ05C5SQGDGGQV26CF74AD" target="_self">global content segmentation</a> is added to the events of feedback widgets too, and the SDK passes your site's light or dark theme to them (see <a href="#h_01M4ZQ05C6W7EHRHNPJ01JF5CM" target="_self">Content Theme</a>).</p><h3 id="h_01HABTQ438KSCZWEFA8GEFE07R">Manual Reporting</h3><p>Reporting Feedback Widgets manually consists of 3 main steps:</p><ol>
<li data-list-item-id="e5abfed8cf084994ddb331def8f880db8">Fetching widget list from the server with 'get_available_feedback_widgets'</li>
<li data-list-item-id="eec630b6dc107c8cea4d2f348e2a6744d">Fetching one widget's data from that list with 'getFeedbackWidgetData'</li>
<li data-list-item-id="e474e50fcc277a38f359d4fcefb345886">Reporting that single widget's results with 'reportFeedbackWidgetManually'</li>
</ol><p>At first step, by using the 'get_available_feedback_widgets' function, you can fetch the list of available widgets from your server as an Array of widget Objects. This function takes a callback as a parameter and this callback should have two parameters, first one for the returned list and the second one for the error. Inside your callback you should process this array of widget objects and pick one object that you want to report the results for. This array and the objects that you can pick would look like this:</p><pre class="wysiwyg-code-block"><code class="language-javascript">{
  "result":[
      {
        "_id":"614811419f030e44be07d82f",
        "type":"rating",
        "appearance":{
          "position":"mleft",
          "bg_color":"#fff",
          "text_color":"#ddd",
          "text":"Feedback"
          },
        "tg":["/"],
        "name":"Leave us a feedback"
      },
      {
        "_id":"614811419f030e44be07d839",
        "type":"nps",
        "name":"One response for all",
        "tg":[]
      },
      {
        "_id":"614811429f030e44be07d83d",
        "type":"survey",
        "appearance":{
          "position":"bLeft",
          "show":"uSubmit",
          "color":"#0166D6",
          "logo":null,
          "submit":"Submit",
          "previous":"Previous",
          "next":"Next"
          },
        "name":"Product Feedback example",
        "tg":[]
      }
    ]
  }</code></pre><p>Here you would want to pick a widget according to its type and name or any other information you are looking for. For more information on this data please check <a href="https://support.count.ly/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#interpreting-retrieved-feedback-widget-lists" target="_blank" rel="noopener noreferrer">here</a>.</p><p>At second step, by using the 'getFeedbackWidgetData' function, you can fetch the data of the widget of your choice. This functions has two parameters, first one is the widget object obtained from the first step and the second one is a callback with two parameters, one for the retrieved data and second one is for the error. Inside your callback you can process the returned object and gather information necessary for you to provide at the next step.</p><p>The third and last step is the part where you would report the results for the widget of your choice by using the 'reportFeedbackWidgetManually' function. This function takes three parameters, first the widget object obtained from the first step, second the widget data from the second step and third the result object that you want to report for your widget. This result object would have different key/value pairs depending on the type of widget you are reporting about so you can reach to an in-depth explanation on how to form this object from <a href="https://support.count.ly/hc/en-us/articles/9290669873305#reporting-a-feedback-widget-manually" target="_blank" rel="noopener noreferrer">here</a>.</p><p>And example implementation of the mentioned concepts can be seen here:</p><pre class="wysiwyg-code-block"><code class="language-javascript">
// an example of getting the widget list, using it to get widget data and then recording data for it manually. widgetType can be 'nps', 'survey' or 'rating'
function getFeedbackWidgetListAndDoThings(widgetType) {
  // get the widget list
  Countly.get_available_feedback_widgets(
    // callback function, 1st param is the feedback widget list
    function (feedbackList, err) {
      if (err) { // error handling
        console.log(err);
        return;
      }

      // find the widget object with the given widget type. This or a similar implementation can be used while using fetchAndDisplayWidget() as well
      const countlyFeedbackWidget = feedbackList.find(widget = widget.type === widgetType);
      if (!countlyFeedbackWidget) {
        console.error(`[Countly] No ${widgetType} widget found`);
        return;
      }

      // Get data with the widget object
      Countly.getFeedbackWidgetData(CountlyFeedbackWidget,
        // callback function, 1st param is the feedback widget data
        function (feedbackData, err) {
          if (err) { // error handling
            console.error(err);
            return;
          }

          const CountlyWidgetData = feedbackData;
          // record data according to the widget type
          if (CountlyWidgetData.type === 'nps') {
            Countly.reportFeedbackWidgetManually(CountlyFeedbackWidget, CountlyWidgetData, { rating: 3, comment: "comment" });
          } else if (CountlyWidgetData.type === 'survey') {
            var widgetResponse = {};
            // form the key/value pairs according to data
            widgetResponse["answ-" + CountlyWidgetData.questions[0].id] = CountlyWidgetData.questions[0].type === "rating" ? 3 : "answer";
            Countly.reportFeedbackWidgetManually(CountlyFeedbackWidget, CountlyWidgetData, widgetResponse);
          } else if (CountlyWidgetData.type === 'rating') {
            Countly.reportFeedbackWidgetManually(CountlyFeedbackWidget, CountlyWidgetData, { rating: 3, comment: "comment", email: "email", contactMe: true });
          }
        }

      );
    })
}</code></pre><h2 id="h_01J1YSATYHKAJ8SZMM4KW6BBRT">Consent</h2><p>If consents are enabled, to use Feedback Widgets you have to provide the 'feedback' and the 'star-rating' consents for it to work.</p><h1 id="h_01HABTQ439MH1SD5Q76905BRWP">User Profiles</h1><h2 id="h_01HABTQ439KMGT58PHY4MRA1GT">User Details</h2><p><span style="font-weight: 400;">You can provide Countly with user information like a username or email address. This will allow you to distinguish user on the "User Profiles" tab, which is available with </span><a href="http://count.ly/enterprise-edition"><span style="font-weight: 400;">Countly Enterprise Edition</span></a><span style="font-weight: 400;">.</span></p><div class="callout callout--warning"><p>If a parameter is set as an empty string, it will be deleted on the server side.</p></div><p><span style="font-weight: 400;">The list of possible parameters you may pass:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['user_details',{
  "name": "Arturs Sosins",
  "username": "ar2rsawseen",
  "email": "test@test.com",
  "organization": "Countly",
  "phone": "+37112345678",
  //Web URL to picture
  "picture": "https://pbs.twimg.com/profile_images/1442562237/012_n_400x400.jpg", 
  "gender": "M",
  "byear": 1987, //birth year
  "custom":{
    "key1":"value1",
    "key2":"value2",
    ...
  }
}]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.user_details({
  "name": "Arturs Sosins",
  "username": "ar2rsawseen",
  "email": "test@test.com",
  "organization": "Countly",
  "phone": "+37112345678",
  //Web URL pointing to user picture
  "picture": "https://pbs.twimg.com/profile_images/1442562237/012_n_400x400.jpg", 
  "gender": "M",
  "byear": 1987, //birth year
  "custom":{
    "key1":"value1",
    "key2":"value2",
    ...
  }
 });</code></pre></div>
</div><p>For uploading a user profile picture file directly (if consent is required, this needs the <code>users</code> consent):</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">// assuming you have an input element that accepts images
var fileInput = document.getElementById("profilePicInput");
var file = fileInput.files[0];
if (!file) {
    alert("Please select an image file.");
    return;
}
Countly.q.push(["uploadUserProfilePicture", file]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">// assuming you have an input element that accepts images
var fileInput = document.getElementById("profilePicInput");
var file = fileInput.files[0];
if (!file) {
    alert("Please select an image file.");
    return;
}
Countly.uploadUserProfilePicture(file);</code></pre></div>
</div><h2 id="h_01HABTQ439HW6249PJ1F6BFA0B">Modifying Custom Data</h2><p><span style="font-weight: 400;">Additionally, you may perform different manipulations on custom data values, such as incrementing the current value on the server or storing an array of values under the same property.</span></p><p><span style="font-weight: 400;">After using modifiers, don't forget to call </span><code class="javascript"><span style="font-weight: 400;">userData.save</span></code><span style="font-weight: 400;"> to send data to server.</span></p><p><span style="font-weight: 400;">The list of available methods may be found below:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['userData.set', key, value]) //set custom property
Countly.q.push(['userData.unset', key]) //remove custom property
Countly.q.push(['userData.set_once', key, value]) //set custom property only if property does not exist
Countly.q.push(['userData.increment', key]) //increment value in key by one
Countly.q.push(['userData.increment_by', key, value]) //increment value in key by provided value
Countly.q.push(['userData.multiply', key, value]) //multiply value in key by provided value
Countly.q.push(['userData.max', key, value]) //save max value between current and provided
Countly.q.push(['userData.min', key, value]) //save min value between current and provided
Countly.q.push(['userData.push', key, value]) //add value to key as array element
Countly.q.push(['userData.push_unique', key, value]) //add value to key as array element, but only store unique values in array
Countly.q.push(['userData.pull', key, value]) //remove value from array under property with key as name
Countly.q.push(['userData.save']) //send userData to server</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.userData.set(key, value) //set custom property
Countly.userData.set_once(key, value) //set custom property only if property does not exist
Countly.userData.increment(key) //increment value in key by one
Countly.userData.increment_by(key, value) //increment value in key by provided value
Countly.userData.multiply(key, value) //multiply value in key by provided value
Countly.userData.max(key, value) //save max value between current and provided
Countly.userData.min(key, value) //save min value between current and provided
Countly.userData.push(key, value) //add value to key as array element
Countly.userData.push_unique(key, value) //add value to key as array element, but only store unique values in array
Countly.userData.pull(key, value) //remove value from array under property with key as name
Countly.userData.save() //send userData to server</code></pre></div>
</div><h2 id="h_01HABTQ439F2RDC9ZHWC4KZPRH">Orientation Tracking</h2><p>Orientation tracking is enabled by default and will be sent if the required "user" consent is given (if enabled). Countly will report the device orientation once a session starts, and at any time the orientation changes.</p><p>You may disable orientation tracking by providing the enable_orientation_tracking setting when initializing the SDK as follows.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">// in your Countly init script
Countly.enable_orientation_tracking = false;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">//to disable orientation tracking
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "https://try.count.ly",
  enable_orientation_tracking: false //this will disable orientation tracking
});</code></pre></div>
</div><h1 id="h_01HABTQ4399MRCTWV2VT19QGGE">Application Performance Monitoring</h1><p>If you want to record some performance metrics regarding your website there are 2 ways to report these performance traces with Countly. One way is to construct and report them manually. The other is using a plugin that will utilize BoomerangJS to collect website's performance data and report it as a performance trace.</p><p>You can reach our example implementations of APM with BoomerangJS from the following links:<br><a href="https://github.com/Countly/countly-sdk-web/blob/master/examples/example_apm_async.html" target="_blank" rel="noopener noreferrer">Async Apm Example</a><br><a href="https://github.com/Countly/countly-sdk-web/blob/master/examples/example_apm.html" target="_blank" rel="noopener noreferrer">Sync Apm Example</a></p><h2 id="h_01HABTQ439JA7TFSMPS38DM324">Custom Traces</h2><p>To manually report trace you need to construct the trace object and call a method like this:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">//report custom trace
Countly.q.push(["report_trace",{
  type: "device", //device or network
  name: "test call", //use name to identify trace and group them by
  stz: 1234567890123, //start timestamp in milliseconds
  etz: 1234567890123, //end timestamp in milliseconds
  apm_metrics: {
      duration: 1000 //duration of trace
  }
}]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">//report custom trace
Countly.report_trace({
  type: "device", //device or network
  name: "test call", //use name to identify trace and group them by
  stz: 1234567890123, //start timestamp in milliseconds
  etz: 1234567890123, //end timestamp in milliseconds
  apm_metrics: {
      duration: 1000 //duration of trace
  }
});</code></pre></div>
</div><p>Whether you are using Countly synchronously or asynchronously, <strong>you should always provide the 'duration' key and its value in apm_metrics</strong>, otherwise custom traces won't be recorded.</p><h2 id="h_01HABTQ439VYQ8V9TJ2GX1J450">Automatic Device Traces</h2><p>Automatic trace reporting has two different implementation depending on if you are using Countly synchronously or asynchronously. Normally we would like Countly script to load first and BoomerangJS related scripts right after. </p><h3 id="h_01HABTQ4391JS1EG69GBPTCQJT">Asynchronous Implementation</h3><p>To use automatic device traces in your async Countly implementation you will need to set <code>loadAPMScriptsAsync</code> flag to <code>true</code> in Countly object. This would ensure that the correct script load order is established. You can provide two additional flags to the Countly object. First one is the BoomerangJS script source path as <code>customSourceBoomerang</code> and the second is the countly_boomerang script source path as <code>customSourceCountlyBoomerang</code>. If not provided the SDK would use the latest CDN scripts as the source:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.app_key = "YOUR_APP_KEY";
Countly.url = "YOUR_SERVER_URL";
Countly.loadAPMScriptsAsync = true;
// Countly.customSourceBoomerang = "../somewhere/boomerang.min.js";
// Countly.customSourceCountlyBoomerang = "../somewhere/countly_boomerang.js";
// ...</code></pre><p>Also, in your Countly init script you need to call a method to start reporting 'loading' and 'network' traces automatically:</p><pre class="wysiwyg-code-block"><code class="language-javascript">// enables APM
Countly.q.push(["track_performance"]);</code></pre><p>This method accepts a BoomerangJS config object (<a href="http://akamai.github.io/boomerang/BOOMR.html" target="_blank" rel="noopener noreferrer">more information on BoomerangJS</a>) as an optional second parameter. If you are familiar with it, you can modify it on your own depending on your needs (you can find the used files <a href="https://github.com/Countly/countly-sdk-web/tree/master/plugin/boomerang" target="_blank" rel="noopener noreferrer">here</a>). By default the SDK would use this configuration:</p><pre class="wysiwyg-code-block"><code class="language-javascript">{
    //page load timing
  RT:{},
  //required for automated networking traces
  instrument_xhr: true,
  captureXhrRequestResponse: true,
  AutoXHR: {
    alwaysSendXhr: true,
    monitorFetch: true,
    captureXhrRequestResponse: true
  },
  //required for screen freeze traces
  Continuity: {
    enabled: true,
    monitorLongTasks: true,
    monitorPageBusy: true,
    monitorFrameRate: true,
    monitorInteractions: true,
    afterOnload: true
  }
}</code></pre><h3 id="h_01HABTQ439DYQ8H3VVJE9DV7YC">Synchronous Implementation</h3><p>To automatically report traces you will need to include 2 additional files in your project directly after declaring the Countly script like this with the correct paths according to your project structure:</p><pre class="wysiwyg-code-block"><code class="language-javascript">// Option 1: You can provide local paths
&lt;script type='text/javascript' src="../plugin/boomerang/boomerang.min.js"&gt;&lt;/script&gt;
&lt;script type='text/javascript' src='../plugin/boomerang/countly_boomerang.js'&gt;&lt;/script&gt;

// Option 2: Or you can use CDN for path
&lt;script type='text/javascript' src="https://cdn.jsdelivr.net/npm/countly-sdk-web@latest/plugin/boomerang/boomerang.min.js"&gt;&lt;/script&gt; 
&lt;script type='text/javascript' src="https://cdn.jsdelivr.net/npm/countly-sdk-web@latest/plugin/boomerang/countly_boomerang.js"&gt;&lt;/script&gt;</code></pre><p>After that, you would call a method to start reporting 'loading' and 'network' traces automatically. You can optionally provide here a BoomerangJS config object if you are familiar with it as mentioned above at Async implementation. Default usage inside your Countly init script would be like this:</p><pre class="wysiwyg-code-block"><code class="language-javascript">//automatically report traces
Countly.track_performance();</code></pre><h1 id="h_01HABTQ439V9NNDDCW31XG086F">User Consent</h1><p>This section talks about how to set up GDPR compliant consent management with the Countly Web SDK.</p><p>If consent management is enabled then features of the SDK would require consent to be provided before start working. This way you would have full control over your user tracking in every part of your website.</p><p>It should be noted that there is no persistency for consent state in the SDK and the developer is fully responsible for saving/keeping the state of the user's consent before providing it to the SDK.</p><h2 id="h_01HABTQ439DN2P2CKVF8YMBCKD">Feature Names</h2><p><span style="font-weight: 400;">The SDK provides different features for consent. You may check all the supported features for the current SDK by checking the </span><strong>Countly.features</strong><span style="font-weight: 400;"> property. Here is a list containing all the properties with ex</span>planations:</p><ul>
<li data-list-item-id="ef5205fcf6e5e0b5a6d1a28bdf1d2ede3"><span style="font-weight: 400;">sessions - tracks when, how often, and how long users use your website</span></li>
<li data-list-item-id="e60439b496174d2cbfd5cb149e018eb6d"><span style="font-weight: 400;">events - allows your events to be sent to the server</span></li>
<li data-list-item-id="e3b2bd4c1509e278c192210370954b927"><span style="font-weight: 400;">views - allows for the views/pages accessed by a user to be tracked</span></li>
<li data-list-item-id="e0858fbd98c98b325ee1f69a3b1ff3ab4"><span style="font-weight: 400;">scrolls - allows a user’s scrolls to be tracked on the heatmap</span></li>
<li data-list-item-id="e8e1854c51e4927bbcbc05a7d2f524bcc"><span style="font-weight: 400;">clicks - allows a user’s clicks and link clicks to be tracked on the heatmap</span></li>
<li data-list-item-id="ea1993c8c4ffac647cef70241a170b698"><span style="font-weight: 400;">forms - allows a user’s form submissions to be tracked</span></li>
<li data-list-item-id="e328825094b5bdf092cda34ceb8b2131f"><span style="font-weight: 400;">crashes - allows JavaScript errors to be tracked</span></li>
<li data-list-item-id="ef003c1bee5b7f66383ac9373ffdcf2d9"><span style="font-weight: 400;">attribution - allows direct attribution tracking</span></li>
<li data-list-item-id="e181908cd07ae9f17fbe51df8f9d7290d"><span style="font-weight: 400;">users - allows user information, including custom properties, to be collected/provided</span></li>
<li data-list-item-id="e3184799ec05a23b2cee8f04823fb6525"><span style="font-weight: 400;">star-rating - allows user rating and feedback tracking through rating widgets</span></li>
<li data-list-item-id="e278846a383364cf7fc7c06d3d94f6330"><span style="font-weight: 400;">feedback - allows survey, nps and rating widgets usage and reporting</span></li>
<li data-list-item-id="ee509eb06d2c266ef722bb4d4e0a6d0d2"><span style="font-weight: 400;">apm - allows performance tracking of application by recording traces</span></li>
<li data-list-item-id="ea57c78d04572bc75f2e38697923042cd"><span style="font-weight: 400;">location - allows a user’s location (country, city area) to be recorded</span></li>
<li data-list-item-id="e9a44157b49c960c4d063d2ba4e9d2cba"><span style="font-weight: 400;">remote-config - allows users to download remote config from the server</span></li>
<li data-list-item-id="e4b4402ec515897e686b93c97642f158f"><span style="font-weight: 400;">content - allows content (content zone and journey content) to be fetched and shown</span></li>
<li data-list-item-id="eb9a18799e13eaa88663c29468fd8f3e7"><span style="font-weight: 400;">push - allows the visitor to be subscribed to push notifications and their notification clicks to be recorded</span></li>
</ul><h2 id="h_01HRECPHGKYPEZQ0HATVXJ2BPC">Setup During Init</h2><p><span style="font-weight: 400;">To enable consent management mode ( and to disable tracking until consent is given for a specific feature), all you need to do is pass true to the </span><strong>require_consent</strong><span style="font-weight: 400;"> config flag during SDK initialization</span><span style="font-weight: 400;">.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">// in your Countly init script
Countly.require_consent = true;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key: "YOUR_APP_KEY",
  url: "https://your.server.ly",
  require_consent: true // this will enable consent management
});</code></pre></div>
</div><h2 id="h_01HABTQ4391J4A916V53AVFVP5">Changing Consent</h2><p><span style="font-weight: 400;">Upon a visitor’s arrival to your website, you could check if you already have consent from this visitor. If not, you could present them with a popup explaining what will be tracked and allow them to consent to tracking. When a user selects the consent preferences, you should persistently store it, and on each Countly load, let Countly know for which features the user gave consent by calling the <strong>Countly.add_consent</strong> method and passing one or multiple features (as an array).</span></p><p><span style="font-weight: 400;">Also you can also allow the user to change their mind regarding separate settings and when changes are going to be made you can </span><span style="font-weight: 400;">call the <strong>Countly.add_consent</strong> or <strong>Countly.remove_consent</strong> methods to allow Countly to track specific features or disable tracking for them.</span></p><p>Here is a high-level example of how it could look:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">// to add consent {string|array}
Countly.q.push(['add_consent', feature]);

// to remove consent {string|array}
Countly.q.push(['remove_consent', feature]);
</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">// to add consent {string|array}
Countly.add_consent(feature)

// to remove consent {string|array}
Countly.remove_consent(feature)</code></pre></div>
</div><h2 id="h_01HRECNEJ906HAY7SD4CHN17QR">Feature Groups</h2><p>Depending on your website and use case, you may also want to combine some of the features into one using the <strong>group_features</strong> method.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Grouping features</span> <span class="tabs-link">One group for everything</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.group_features({
  activity:["sessions","events","views"],
  interaction:["scrolls","clicks","forms"]
});
//After this call Countly.add_consent("activity") to allow "sessions","events","views"
//or call Countly.add_consent("interaction") to allow "scrolls","clicks","forms"
//or call Countly.add_consent("crashes") to allow some separate feature</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.group_features({
  all:["apm","attribution","clicks","content","crashes","events","feedback","forms","location","push","remote-config","scrolls","sessions","star-rating","users","views"]
});
//After this call Countly.add_consent("all") to allow all features</code></pre></div>
</div><p>Feature lists and groups written for an SDK version before 26.8.0 do not include the <code>content</code> and <code>push</code> features. Add them if you use the content zone or web push.</p><h1 id="h_01HW5T3ZW11W74T71BGP3N4DD2">Security and Privacy</h1><h2 id="h_01HW5T4GA5VER9KA2KX5V9BJ9G">Parameter Tamper Protection</h2><p>You can set an optional <code>salt</code> for the checksum calculation of request data which will be sent alongside each request, using the <code>&amp;checksum</code> field. You will need to set the exact same <code>salt</code> on the Countly server (Management &gt; Applications&gt; Salt for checksum). When the <code>salt</code> on the Countly server is set, all requests would be checked for the validity of the <code>&amp;checksum</code> field before being processed.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.app_key = "YOUR_APP_KEY";
Countly.url = "https://yourdomain.com";
Countly.salt = "your_salt";
// init after      
</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key: "YOUR_APP_KEY",
  url: "http://yourdomain.com",
  salt: "your_salt"
});</code></pre></div>
</div><h1 id="h_01HABTQ439GYX75SVN2YEPHH82">Other Features and Notes</h1><h2 id="h_01HABTQ439HZN7Y6A6F07Y6G0K">SDK Config Parameters Explained</h2><p>Here are the properties you may set up upon Countly initialization:</p><ul>
<li data-list-item-id="e9c75e9946809c6ef4c483e905bcaa0e3">
<strong>app_key</strong> - mandatory, app key for your app created in Countly</li>
<li data-list-item-id="e98f461dc9fc48b0e39083ee8449c2786">
<strong>device_id</strong> - to identify a visitor, will be autogenerated if not provided</li>
<li data-list-item-id="eff2fd98158bdff903f2b6633fa9eddf6">
<strong>url</strong> - your Countly server URL - you may also use your own server URL or IP here</li>
<li data-list-item-id="ef2fa0d54f32408c11a3959a08b094a82">
<strong>app_version</strong> - (optional) the version of your app or website</li>
<li data-list-item-id="e07de07ddd5d734b11fc08d33a913108d">
<strong>country_code</strong> - (optional) country code for your visitor</li>
<li data-list-item-id="e70ad25021c609fd21450205f393b21b5">
<strong>city</strong> - (optional) name of the city of your visitor</li>
<li data-list-item-id="eff60d6645c926d9392b69fbd58366136">
<strong>ip_address</strong> - (optional) IP address of your visitor</li>
<li data-list-item-id="e1a04c502ae793bb1e0517c030e41e712">
<strong>debug</strong> - output debug info into the console (default: false)</li>
<li data-list-item-id="e2a954a9b0e0820aef004ea263a46df0d">
<strong>ignore_bots</strong> - option to ignore traffic from bots (default: true)</li>
<li data-list-item-id="e0e4ecd30d44bcc5faf6236faca3a7eb0">
<strong>interval</strong> - <span style="font-weight: 400;">set an interval for how often inspections should be made to see if there is any data to report and then report it (default: 500 ms)</span>
</li>
<li data-list-item-id="e0b2480be71057e3e45106a69a1b06a85">
<strong>queue_size</strong> - the maximum amount of queued requests to store (default: 1000)</li>
<li data-list-item-id="ea88affd1939c32914b68064be1a26e30">
<strong>fail_timeout</strong> - <span style="font-weight: 400;">set the time to wait in seconds after a failed connection to the server (default: 60 seconds)</span>
</li>
<li data-list-item-id="e50b9033928cfde9fd35686dd0cc1ffe4">
<strong>disable_sdk_behavior_settings_updates</strong> - <span style="font-weight: 400;">set it to true to disable SDK behavior setting updates (default: false)</span>
</li>
<li data-list-item-id="ebb7bb44db3d502238352d814719b2bd6">
<strong>disable_backoff_mechanism</strong> - <span style="font-weight: 400;">set it to true to disable request backoff when server is busy logic (default: false)</span>
</li>
<li data-list-item-id="ec55d25df6dda5513262d963a8cc81be5">
<strong>inactivity_time</strong> - <span style="font-weight: 400;">the time limit after which a user will be considered inactive if no actions have been made. No mouse movement, scrolling, or keys pressed. Expressed in minutes (default: 20 minutes)</span>
</li>
<li data-list-item-id="ea15c91a5c2682e9c065312d864afd97e">
<strong>session_update</strong> - <span style="font-weight: 400;">how often a session should be extended, expressed in seconds (default: 60 seconds)</span>
</li>
<li data-list-item-id="ec3a36797fe272ca7a2f7018127a492d1">
<strong>max_events</strong> - maximum amount of events to send in one batch (default: 100)</li>
<li data-list-item-id="ebbfdb4d5c1a28b8012880ed9b1d037e0">
<strong>behavior_settings</strong> - an object that includes server config options taken from your server (experimental!)</li>
<li data-list-item-id="e99a589e918f3b691391a3f38cc31dad1">
<strong>content_whitelist</strong> - an array that includes urls to your other domains which can serve the Content</li>
<li data-list-item-id="ec0c2217087043902a6bc36394eab1b91">
<strong>max_breadcrumb_count</strong> - <span style="font-weight: 400;">the maximum amount of breadcrumbs to store for crash logs (default: 100)</span>
</li>
<li data-list-item-id="ed0a27bda5d52ee11a67f78572e0a58f5">
<strong>ignore_referrers</strong> - array with referrers to ignore (default: none)</li>
<li data-list-item-id="e5900e2aec418b5c0a0529d7b20bdbbca">
<strong>salt</strong> - string salt for checksums (default: none)</li>
<li data-list-item-id="e5426b5e440cb9445966e4f28883e10db">
<strong>ignore_prefetch</strong> - <span style="font-weight: 400;">ignore prefetching and pre-rendering from counting as real website visits (default: true)</span>
</li>
<li data-list-item-id="e0eb53a0eecbe95cda8bca1761dc642fb">
<strong>heatmap_whitelist</strong> - <span style="font-weight: 400;">Array of trusted domains (as string) that can trigger heatmap script loading. By default the SDK whitelists your server url.</span>
</li>
<li data-list-item-id="eff3b9cf4f974a2f7afc1b88736fa72d9">
<strong>force_post</strong> - <span style="font-weight: 400;">force using post method for all requests (default: true)</span>
</li>
<li data-list-item-id="e98a9614222b92eea1e89c01f9aa41890">
<strong>ignore_visitor</strong> - <span style="font-weight: 400;">ignore this current visitor (default: false)</span>
</li>
<li data-list-item-id="e7b8f1aab5ee61c066c54596a1ed34cdb">
<strong>require_consent</strong> - P<span style="font-weight: 400;">ass true if you are implementing GDPR compatible consent management. This would prevent running any functionality without proper consent (default: false)</span>
</li>
<li data-list-item-id="ee7cc2822ab5904c46591e70da300c418">
<strong>utm</strong> - o<span style="font-weight: 400;">bject instructing which UTM parameters to track (default: {"source":true, "medium":true, "campaign":true, "term":true, "content":true})</span>
</li>
<li data-list-item-id="e7229de0f410b8017cdd45d772abca89b">
<strong>use_session_cookie</strong> - use cookies to track sessions (default: true)</li>
<li data-list-item-id="ef097dec103c64c10d0a0a4bdeb86fa05">
<strong>session_cookie_timeout</strong> - <span style="font-weight: 400;">how long until a cookie session should expire, expressed in minutes (default: 30 minutes)</span>
</li>
<li data-list-item-id="e4dbdceb11fba706d654b1a7c5fa89e35">
<strong>remote_config</strong> - <span style="font-weight: 400;">enable automatic remote config fetching, provide the callback function to be notified when fetching is complete (default: false)</span>
</li>
<li data-list-item-id="e3d95bb3da791d0321ab9db21b9685488">
<strong>rc_automatic_optin_for_ab</strong> - <span style="font-weight: 400;">opts in the user for A/B testing while fetching the remote config (default: true)</span>
</li>
<li data-list-item-id="e6b2eebb9f6372ed257fa0a63adf6c335">
<strong>use_explicit_rc_api</strong> - <span style="font-weight: 400;">set it to true to use the explicit remote config API (default: false)</span>
</li>
<li data-list-item-id="e0f78b8df00436a31e19da2a02a18870c">
<strong>namespace</strong> - have a separate namespace for persistent data when using multiple trackers on the same domain</li>
<li data-list-item-id="e56e83e6a214ea6688bd49d6fadf04287">
<strong>track_domains</strong> - Set to false to disable domain tracking, so no domain data would be reported (default: true)</li>
<li data-list-item-id="e5b57a50acee99e99c4e6fa37cdc9b8f6">
<strong>headers</strong> - object to override or add headers to all SDK requests</li>
<li data-list-item-id="eed5b0ff622b75a740decea0f8335e54d">
<strong>storage</strong> - What type of storage to use, by default uses local storage and would fallback to cookies, but you can set values "localstorage" or "cookie" to force only specific storage, use "none" to not use any storage and keep everything in memory, or provide an object with <code>getItem</code>, <code>setItem</code> and <code>removeItem</code> methods to use your own storage. Except with "none" or your own storage, a page keeps the events and requests it has not sent yet in its tab's session storage (see <a href="#h_01HABTQ437DGBA97G3DTYD27AV" target="_self">SDK Storage and Requests</a>)</li>
<li data-list-item-id="e886430966569dd6719387055d6bf0a23">
<strong>metrics</strong> - provide metrics override or custom metrics for this user. For more information on the specific metric keys used by Countly, check <a href="https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts#h_01HABT18WWYQ2QYPZY3GHZBA9B" target="_blank" rel="noopener noreferrer">here</a>.</li>
<li data-list-item-id="efe1a995db1afa9ed9cdfa1c0237e68c1">
<strong>track_form_values</strong> - set to false to record the form submissions of <code>track_forms</code> without the values of the fields (default: true)</li>
<li data-list-item-id="ee11093a80ab5ea5eeaada93a70165edd">
<strong>content_zone_timer_interval</strong> - how often the content zone checks for new content, in seconds (default: 30, min. 15)</li>
<li data-list-item-id="e02dbd6232f4f973ae400dfb18c28f688">
<strong>global_content_segmentation</strong> - an object with segmentation to add to the events of content and feedback widgets (default: none)</li>
<li data-list-item-id="ea60d2dea92ff76af53ac17dbaf32508a">
<strong>content_theme</strong> - the theme to pass to content and feedback widgets: "dark", "light", false for none, or null to follow your site (default: null)</li>
<li data-list-item-id="e1743ae6e8913bc28b906d35874954b47">
<strong>push_vapid_public_key</strong> - your application's VAPID public key, needed for web push (default: none)</li>
<li data-list-item-id="e13d4eb1264cd98d2950d48ffe2708d70">
<strong>push_service_worker_path</strong> - the path of the push service worker file on your site (default: "/countly_sw.js")</li>
<li data-list-item-id="e9845ec74b23fe48f105a1d89eb1819b8">
<strong>push_service_worker_scope</strong> - the scope to register the push service worker under (default: the countly-push/ folder next to the service worker file)</li>
<li data-list-item-id="e17bbd1cfbe8bd59204fa14ceb654010d">
<strong>push_service_worker_registration</strong> - the registration of your own service worker that imports countly_sw.js, or the promise <code>register()</code> returns for it (default: none)</li>
<li data-list-item-id="ef8cdd8a56585253690d0f6e44c627a3e">
<strong>push_auto_register</strong> - set to false to turn off the automatic registration of visitors who already allowed notifications (default: true)</li>
<li data-list-item-id="e50f8e576b233867a62e54a00fe74a742">
<strong>push_subscribe_timeout</strong> - how long <code>enable_push_notifications</code> waits for the browser to subscribe, in milliseconds (default: 30000)</li>
<li data-list-item-id="e8ea02dbc97d28998ff6b1a71b3a93d56">
<strong>push_notification_listener</strong> - a function called when a notification is received, clicked or closed (default: none)</li>
</ul><p><span style="font-weight: 400;">Setting up properties on the Countly Web SDK is as follows (use your own server name if not using try.count.ly below):</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.debug = false;
Countly.app_key = "YOUR_APP_KEY";
Countly.device_id = "1234-1234-1234-1234";
Countly.url = "https://try.count.ly";
Countly.app_version = "1.2";
Countly.country_code = "LV";
Countly.city = "Riga";
Countly.ip_address = "83.140.15.1";</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  debug:false,
  app_key:"YOUR_APP_KEY",
  device_id:"1234-1234-1234-1234",
  url: "https://try.count.ly",
  app_version: "1.2",
  country_code: "LV",
  city: "Riga",
  ip_address: "83.140.15.1"
});</code></pre></div>
</div><h2 id="h_01HPE4EQ9TKCMJ0R2XN3BAYVND">Example Integrations</h2><p>Examples are located in <a href="https://github.com/Countly/countly-sdk-web/tree/master/examples">examples</a> folder.</p><p><a href="https://github.com/Countly/countly-sdk-web/tree/master/examples/Angular">Angular</a> folder contains a basic Angular integration.</p><p><a href="https://github.com/Countly/countly-sdk-web/tree/master/examples/react">react</a> folder contains a basic React integration.</p><p><a href="https://github.com/Countly/countly-sdk-web/tree/master/examples/Symbolication">Symbolication</a> folder covers crash integrations and reporting.</p><p><a href="https://github.com/Countly/countly-sdk-web/tree/master/examples/mpa">mpa</a> folder contains basic MPA integration.</p><p><a href="https://github.com/Countly/countly-sdk-web/blob/master/examples/example_apm.html">example_apm</a> is a simple APM integration.<br><a href="https://github.com/Countly/countly-sdk-web/blob/master/examples/example_apm_async.html">example_apm_async</a> is a simple async APM integration.<br><a href="https://github.com/Countly/countly-sdk-web/blob/master/examples/example_formdata.html">example_formdata</a> is a simple integration to collect data from form data.<br><a href="https://github.com/Countly/countly-sdk-web/blob/master/examples/example_gdpr.html">example_gdpr</a> is a simple integration to show how giving consent works.<br><a href="https://github.com/Countly/countly-sdk-web/blob/master/examples/example_multiple_instances.html">example_multi_instances</a> is a simple demonstration for multi instancing the Countly SDK.<br><a href="https://github.com/Countly/countly-sdk-web/blob/master/examples/examples_feedback_widgets.html">examples_feedback_widgets</a> is a simple integration for feedback widgets.<br><a href="https://github.com/Countly/countly-sdk-web/blob/master/examples/example_remote_config.html">example_remote_config</a> is a simple integration for remote config.<br><a href="https://github.com/Countly/countly-sdk-web/blob/master/examples/example_sync.html">example_sync</a> is a sample integration for sync operations.<br><a href="https://github.com/Countly/countly-sdk-web/blob/master/examples/example_web_worker.html">example_web_worker</a> is a sample for web worker.<br><a href="https://github.com/Countly/countly-sdk-web/blob/master/examples/example_async.html">example_async</a> is a sample integration for async usage of the SDK.<br><a href="https://github.com/Countly/countly-sdk-web/blob/master/examples/example_quick_async.html">example_quick_async</a> is a sample integration with the quick loader.<br><a href="https://github.com/Countly/countly-sdk-web/blob/master/examples/example_web_push.html">example_web_push</a> is a sample integration for web push notifications.<br><a href="https://github.com/Countly/countly-sdk-web/blob/master/examples/example_custom_sw.js">example_custom_sw.js</a> is a sample of a site's own service worker that imports Countly's push service worker.</p><h2 id="h_01HABTQ437DGBA97G3DTYD27AV">SDK Storage and Requests</h2><p>Countly Web SDK stores various information like device ID, request queue, session information and more in your device. This helps Countly to provide data consistency and enable convenience methods like offline mode.</p><p>The default storage location of user-specific data is your browser’s local storage. Information stored here is persistent, and as long as it was not erased or overwritten, it will stay on your device indefinitely. However, Countly allows you to change this behavior by selecting persistent cookies as the main storage option, by providing your own storage, or by choosing not to store any data at all, depending on your needs. These storage options are mutually exclusive, meaning only one option can be selected at a given time.</p><p>If cookies were selected as the main storage medium, persistent cookies have an expiration date (30 days after the value was last written) and the information stored in them would be rendered obsolete after a while. Lastly, if you decide not to store any information, all information will stay in memory and would be gone when the page is closed.</p><p>While a page is open and sending works, the events and requests it has not sent yet are kept in its tab's session storage, also when cookies are the main storage. Requests that cannot be sent for now, for example in offline mode or after a failed request, and the requests of a page that is being left wait in local storage. A tab of your site that is in front sends them before its own requests, oldest first, so each request is sent once even when several tabs of your site are open. With "none" or your own storage, the SDK keeps its queues in memory or in that storage instead.</p><p>These options can be selected during the initialization:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">//possible options are "localstorage", "cookie", "none" or your own storage object
Countly.storage = "localstorage";</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">//possible options are "localstorage", "cookie", "none" or your own storage object
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "https://try.count.ly",
  storage: "localstorage"
});</code></pre></div>
</div><h2 id="h_01HABTQ439T5M3FN6CV6HHG2TX">Automatically Fill User Data</h2><p><span style="font-weight: 400;">In most cases, you won’t know anything about your users, yet you will still want to try to collect any data possible. We provide 2 helper methods for this exact reason.</span></p><h3 id="h_01HABTQ4397KTBE8EHNMVFRQ7V">Collect User Data From Filled Forms</h3><p><span style="font-weight: 400;">This method will look into the forms filled out by your users and will try to gather data, such as names, email addresses, usernames, etc.</span><br><span style="font-weight: 400;">All forms will automatically be checked, but you have the option to provide a form element if you would like to collect data only from a specific form, or select a method multiple times for different forms. Also, if you are already providing data for users, then you would not want to overwrite it. You may set the second parameter as true to indicate that data found should be stored in custom properties.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">//collect data from forms
Countly.q.push(['collect_from_forms']);

//collect data from specific form
Countly.q.push(['collect_from_forms', formElement]);

//collect from forms and report as custom user properties
Countly.q.push(['collect_from_forms', document, true]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">//collect data from forms
Countly.collect_from_forms();

//collect data from specific form
Countly.collect_from_forms(formElement);

//collect from forms and report as custom user properties
Countly.collect_from_forms(document, true);</code></pre></div>
</div><p><span style="font-weight: 400;">The SDK leaves sensitive data out:</span></p><ul>
<li data-list-item-id="e1dae87977d73139af9f4639b84ee759f">It never reads password fields, also ones the visitor revealed as text, fields whose <code>autocomplete</code> attribute marks a password, a one-time code or payment card data (<code>cc-</code> values), and values that contain a payment card number.</li>
<li data-list-item-id="e445eb860e129fad6392cc1a33148607f">Fields named or labelled like secrets, payment card, bank or identity data (for example password, pin, cvv, iban, ssn, passport or token) and hidden fields are read only when you mark them with a <strong>cly_user_{key}</strong> class.</li>
<li data-list-item-id="e966083cebae8df3754dacf3a020c1415">An email address is taken only from a field that holds one address, and a phone number only from a phone field (<code>type="tel"</code>, or named or labelled like phone, mobile, tel or cell) that holds a phone number. A field named like "number" is not taken as the phone; mark such a field with the <strong>cly_user_phone</strong> class.</li>
</ul><p><span style="font-weight: 400;">If you would explicitly like to exclude some form input from being processed, just add the css class <strong>cly_user_ignore</strong> to that element, or to an element that contains several inputs. Oppositely, you may need to specify data from this input to be collected as the provided key by adding the prefixed css class <strong>cly_user_{key}</strong>. Therefore, if you would like to store data as a name, you should specify the <strong>cly_user_name</strong> css class. Unless you set the second parameter as true, only the keys name, username, email, organization, phone, picture, gender and byear are kept.</span></p><pre class="wysiwyg-code-block"><code class="language-javascript">&lt;form method='post' name='test_form'&gt;
  &lt;!-- data will be checked in this input --&gt;
  &lt;p&gt;&lt;input type="text" name="e" value="myemail@mydomain.com"&gt;&lt;/p&gt;

  &lt;!-- ignore this input --&gt;
  &lt;p&gt;&lt;input type="text" name="e" value="notmyemail@notmydomain.com" class="cly_user_ignore"&gt;&lt;/p&gt;

  &lt;!-- ignore every input in this element --&gt;
  &lt;div class="cly_user_ignore"&gt;
    &lt;p&gt;&lt;input type="text" name="note" value="not for analytics"&gt;&lt;/p&gt;
  &lt;/div&gt;

  &lt;!-- read this input as the phone number --&gt;
  &lt;p&gt;&lt;input type="text" name="contact_number" value="+1 555 123 4567" class="cly_user_phone"&gt;&lt;/p&gt;

  &lt;!-- get customfield by class (kept when the second parameter is true) --&gt;
  &lt;p&gt;&lt;input type="text" name="custom" id="custom" value="value" class="cly_user_key1"&gt;&lt;/p&gt;

  &lt;p&gt;&lt;input id="submit-form" type="submit" value="Submit"&gt;&lt;/p&gt;
&lt;/form&gt;</code></pre><h3 id="h_01HBMZRWK6244VCE4TEHVCWP2V">Collect User Data From Facebook</h3><p><span style="font-weight: 400;">If your website uses the Facebook JavaScript SDK, you may use this helper method to automatically collect user data from their Facebook accounts. Select the method right after Facebook SDK initialization and optionally set the object with custom properties and graph paths for values on where to receive them.</span></p><p><span style="font-weight: 400;">Here is an example how to receive data from Facebook, including locations and time zones as custom properties.</span></p><pre class="wysiwyg-code-block"><code class="language-javascript">&lt;script src="https://connect.facebook.net/en_US/all.js"&gt;&lt;/script&gt;
&lt;script type="text/javascript"&gt;
FB.init({
  appId: '251676171676751',
  status: true,
  cookie: true,
  oauth: true
});

function CountlyGatherFBData(){
  Countly.collect_from_facebook({"location":"location.name", "tz":"timezone"});
};

FB.getLoginStatus(function(stsResp) {
  if(stsResp.authResponse) {
    CountlyGatherFBData();
  } else {
    FB.login(function(loginResp) {
      if(loginResp.authResponse) {
        CountlyGatherFBData();
      } else {
        alert('Please authorize this application to use it!');
      }
    });
  }
});
&lt;/script&gt;</code></pre><h2 id="h_01HABTQ439NRYGR6KNESQ324C1">Attribution</h2><p><span style="font-weight: 400;">When using Countly attribution analytics, you may also report conversions to the Countly server, e.g. when a visitor purchases an item or registers on your site.</span></p><p><span style="font-weight: 400;">If a user visits your website through the Countly campaign link, the campaign information will be automatically stored by default for this user and used when reporting conversion. </span><span style="font-weight: 400;">If conversion has not yet been reported, the campaign information will be overwritten when that user visits through another campaign link. When you report the conversion, it would report the latest campaign user used to access your website.</span></p><p><span style="font-weight: 400;">However, you may also overwrite that data and provide any specific campaign ID for which you would like to report conversion.</span></p><p><span style="font-weight: 400;">Conversion will not be reported if there is no stored campaign data and you have yet to provide a campaign ID.</span></p><p><span style="font-weight: 400;">Note: Conversion for each user may only be reported once, all other conversions will be ignored for that same user.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">//user stored conversion data
Countly.q.push(['recordDirectAttribution']);

//or provide campaign id yourself
Countly.q.push(['recordDirectAttribution', "MyCampaignID"]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">//user stored conversion data
Countly.recordDirectAttribution();

//or provide campaign id yourself
Countly.recordDirectAttribution("MyCampaignID");</code></pre></div>
</div><h2 id="h_01HABTQ43AR08YAAFCYHP7BGEB">Track Link Clicks</h2><p><span style="font-weight: 400;">This method will track clicks to specific links and will report events with the </span><strong>linkClick</strong><span style="font-weight: 400;"> key as well as the link's text, ID, and URLs as segments.</span></p><p><span style="font-weight: 400;">All links will automatically be tracked by default for the entire page, but you may provide the parent node as a parameter for which to track link clicks.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['track_links']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_links();</code></pre></div>
</div><p><span style="font-weight: 400;">As soon as you include this one-liner coder, you will automatically be able to see the "linkClick" event in your dashboard as data flows in with the text, ID, and URLs as segments.</span></p><h2 id="h_01HABTQ43AQV3TMMG716ENREFR">Track Form Submissions</h2><p><span style="font-weight: 400;">This method will automatically track form submissions and collect form data. It will then report the values of the form's fields as an event with the <strong>formSubmit</strong> key, together with the form's id, name, action and method and the current view.</span></p><p>The SDK leaves sensitive data out of this event. It never records password fields, also ones the visitor revealed as text, fields whose <code>autocomplete</code> attribute marks a password, a one-time code or payment card data (<code>cc-</code> values), and values that contain a payment card number. Fields named or labelled like secrets, payment card, bank or identity data (for example password, pin, cvv, iban, ssn, passport or token), and values shaped like a social security number (such as 123-45-6789, or any nine digits), are left out unless the field has the <strong>cly_form_allow</strong> class. To leave out a field, or all fields inside an element, add the <strong>cly_user_ignore</strong> class to it.</p><p><span style="font-weight: 400;">All forms will automatically be tracked by default for the entire page, but you may provide the parent node as a parameter for which to track forms.</span></p><p><span style="font-weight: 400;">The second parameter controls whether to collect hidden inputs or not. Hidden inputs are not collected by default.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">//will not collect hidden inputs
Countly.q.push(['track_forms']);

//will collect hidden inputs
Countly.q.push(['track_forms', null, true]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">//will not collect hidden inputs
Countly.track_forms();

//will collect hidden inputs
Countly.track_forms(null, true);</code></pre></div>
</div><p>To record form submissions without the values of the fields, set <code>track_form_values</code> to false during init. The event then carries only the form's id, name, action and method and the view.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_form_values = false;

// Initialize the SDK</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key: "YOUR_APP_KEY",
  url: "https://your.server.ly",
  track_form_values: false
});</code></pre></div>
</div><h2 id="h_01HABTQ43AM1Q4PMAZJT39H8XZ">Using the Web SDK in Webview</h2><p><span style="font-weight: 400;">If you are going to use the Web SDK in the Webview of your app, there are prerequisites that must be checked to ensure it is fully functioning. There are no known iOS issues at this moment, but some specific settings need to be enabled for Android.</span></p><p><span style="font-weight: 400;">Ensure JavaScript has been enabled for your Webview</span></p><pre class="wysiwyg-code-block"><code class="language-javascript">myWebView.getSettings().setJavaScriptEnabled(true);
</code></pre><p><span style="font-weight: 400;">Ensure local storage has been enabled</span></p><pre class="wysiwyg-code-block"><code class="language-javascript">//change the path to where you want to store local storage data
myWebView.getSettings().setDomStorageEnabled(true);
myWebView.getSettings().setDatabaseEnabled(true);
if (Build.VERSION.SDK_INT &lt; Build.VERSION_CODES.KITKAT) {
  myWebView.getSettings().setDatabasePath("/data/data/" + myWebView.getContext().getPackageName() + "/databases/");
}</code></pre><p><span style="font-weight: 400;">If you would like to use Countly both in the native app and Webview, then you would maybe also like to match the device_id between them, so the transitions may be seamless and you may continue to track events and data from both for the same user.</span></p><p><span style="font-weight: 400;">In this case, there are a couple things you should do:</span></p><ol>
<li data-list-item-id="ee1934708e21a780c9e69625905c9562b"><span style="font-weight: 400;">Defer initializing Countly by putting the initialization code in some function.</span></li>
<li data-list-item-id="e8aaa366823d5552740740e11298954a7"><span style="font-weight: 400;">Do not track sessions in Webview as they are already tracked by the native app.</span></li>
<li data-list-item-id="e9085b8dade545d4e42422d7c390e33c3"><span style="font-weight: 400;">Pass the device_id to Webview and run the initialization function once Webview has loaded.</span></li>
</ol><pre class="wysiwyg-code-block"><code class="language-javascript">&lt;!--Countly script in webview--&gt;
&lt;script type='text/javascript'&gt;
  var Countly = Countly || {};
  Countly.q = Countly.q || [];
  
  //provide countly initialization parameters
  Countly.app_key = "YOUR_APP_KEY";
  Countly.url = "http://yourdomain.com"; 
  
  //track views or anything else you want to track
  Countly.q.push(['track_pageview']);
  
  //function to initialize Countly
  function InitializeCountly(device_id) {
    
    //assign passed device_id
    Countly.device_id = device_id;
    
    //load countly script
    var cly = document.createElement('script'); cly.type = 'text/javascript'; 
    cly.async = true;
    //enter url of script here
    cly.src = 'https://cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.min.js';
    cly.onload = function(){Countly.init()};
    var s = document.getElementsByTagName('script')[0];
    s.parentNode.insertBefore(cly, s);
  };
&lt;/script&gt;</code></pre><p><span style="font-weight: 400;">Then, on the native app side, all you have to do is call the JavaScript functions in the Webview and pass on the device_id to complete this function.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Android</span> <span class="tabs-link">iOS</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">myWebView.loadUrl("javascript:InitializeCountly('"+device_id+"');");</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">#import "CountlyDeviceInfo.h"

NSString \*js = [NSString stringWithFormat: @"InitializeCountly('%@');", CountlyDeviceInfo.sharedInstance.deviceID];
[myWebView stringByEvaluatingJavaScriptFromString:js];</code></pre></div>
</div><h2 id="h_01HABTQ43AGMDVXDS3GVJS4JKT">Tracking Users with Javascript Disabled</h2><p><span style="font-weight: 400;">In some cases, a user might have JavaScript disabled, meaning normal ways of tracking those users will prove ineffective. In such a case, you may use the transparent 1px x 1px image hosted on your Countly server as reporting the URL and report all the same </span><a href="https://api.count.ly/api/core/bulk/ingestion"><span style="font-weight: 400;">parameters as all the SDKs have been described here</span></a><span style="font-weight: 400;">.</span></p><p><span style="font-weight: 400;">Assuming your Countly is hosted at domain.com and the app_key is "12345", the default setup should look like this:</span></p><pre class="wysiwyg-code-block"><code class="language-javascript">&lt;noscript&gt;&lt;img src='http://domain.com/pixel.png?app_key=12345&amp;begin_session=1'/&gt;&lt;/noscript&gt;</code></pre><p><span style="font-weight: 400;">Simply place it anywhere in your HTML code and it should only work if JavaScript is disabled, which means SDK tracking won't work.</span></p><p><span style="font-weight: 400;">This would then track how many total sessions there are in where users have JavaScript disabled. The server will attach the device_id as a no_js by default and add the user profile name as ‘No JS’, so you may easier identify how many users without JavaScript you have.</span></p><p><span style="font-weight: 400;">However, as mentioned before, this accepts any parameters as a normal SDK endpoint does. Thus, if you dynamically generate data via the server, you may also dynamically generate this URL to provide information that you have about the user. That might be the device_id parameter (for identification), OS, OS version, and any other metrics or information you have, as for example</span></p><pre class="wysiwyg-code-block"><code class="language-javascript">&lt;noscript&gt;&lt;img src='http://domain.com/pixel.png?app_key=12345&amp;device_id=test@test.com&amp;begin_session=1&amp;metrics={"_os":"Android", "_os_version":"4.1"}'/&gt;&lt;/noscript&gt;</code></pre><h2 id="h_01HABTQ43AANJH2V30NHD2NE2Y">Multiple Trackers on the Same Domain</h2><p><span style="font-weight: 400;">Sometimes you would like to track different parts of the same domain/website as separate applications.</span></p><p><span style="font-weight: 400;">If you just instantiate the Countly SDK in both places, but with different app IDs, then both of their continuous storages will clash storing information for both apps. There are times when this is exactly what you would like to have happen. Generally, it’s function will share a device_id, and although they might be storing requests together, each will be sent to a different app on the same server.</span></p><p><span style="font-weight: 400;">However, there are situations where you would like to keep them completely separate. To do so you will need to provide a namespace for the different trackers to keep their local storages from clashing.</span></p><p><span style="font-weight: 400;">Simply providing a <strong>namespace </strong>as the init option will suffice.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.debug = false;
Countly.app_key = "YOUR_APP_KEY";
Countly.device_id = "1234-1234-1234-1234";
Countly.url = "https://try.count.ly";
Countly.namespace = "forum";

Countly.init();</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  debug:false,
  app_key:"YOUR_APP_KEY",
  device_id:"1234-1234-1234-1234",
  url: "https://try.count.ly",
  namespace: "forum"
});</code></pre></div>
</div><h2 id="h_01HABTQ43AKKXMYMADY4MDVSK3">Cross Website/Domain Tracking</h2><p><span style="font-weight: 400;">You will need to use the same device_id value on the same user in both places to track the same user across different websites or domains.</span></p><p><span style="font-weight: 400;">This may be achieved by passing the device ID as a URL parameter when transferring a user from one website/domain to the other.</span></p><p><span style="font-weight: 400;"><strong>Simply take the device ID value from Countly.device_id and pass it as a URL parameter named cly_device_id as follows: </strong></span><a href="http://newdomain.com/?cly_device_id=your-user-device-id"><span style="font-weight: 400;"><strong>http://newdomain.com/?cly_device_id=your-user-device-id.</strong></span></a></p><p>Percent-encode the value, for example with <code>encodeURIComponent(Countly.get_device_id())</code>, so that characters such as <code>@</code>, <code>+</code> or <code>&amp;</code> arrive unchanged. The other site uses the ID from the URL only when it has no device ID stored for the visitor yet.</p><h2 id="h_01HABTQ43AA30412AKD86MA7RN">Tracked Cookie List and Explanations</h2><p>By default, Countly Web SDK uses local storage to keep information between page views, but if local storage is not available, Web SDK will try to fallback to cookies. While a page is open, the events and requests it has not sent yet are kept in its tab's session storage. The keys start with your app key, and with your namespace if you set one, for example <code>YOUR_APP_KEY/cly_id</code>.</p><ul>
<li data-list-item-id="e7b94e43deaea35e543c7ec3306444bf5">
<strong>cly_queue</strong> - in session storage, the requests of the tab that are not sent yet; in local storage, the requests that wait for a tab of your site to send them</li>
<li data-list-item-id="ef39cb937d4fd8ce63ef401dedf97ac9a">
<strong>cly_event</strong> - a queue of events reported by SDK</li>
<li data-list-item-id="e0cd35fe4fd6e09b7c2aa9dd87bfd1524">
<strong>cly_handover</strong> - tells the other open tabs of your site that the device ID or the user's profile changed</li>
<li data-list-item-id="ec7fa8b41477fc76f76b0bfaa68174433">
<strong>cly_remote_configs</strong> - cached remote config from server</li>
<li data-list-item-id="ed9e9a9573d0fc7ed3138103a359bdeae">
<strong>cly_ignore</strong> - ignore the user and do not track anything if this is set to true</li>
<li data-list-item-id="e988100a068f75111524408486b0602ae">
<strong>cly_id</strong> - current user's device id</li>
<li data-list-item-id="e754eecc88ebc11cabf2b693560ed4ce9">
<strong>cly_id_type</strong> - current user's device id type</li>
<li data-list-item-id="e567b27ccb5babf138476c30165dec30b">
<strong>cly_cmp_id</strong> - last campaign id user came from</li>
<li data-list-item-id="efc00bbef4eb14b106286e90cd5135cc0">
<strong>cly_cmp_uid</strong> - user identifier for last campaign</li>
<li data-list-item-id="ec5e20d9a0bcb92cebc6ee229bea665fb">
<strong>cly_session</strong> - when the current session expires, so that the next page continues the session instead of starting a new one</li>
<li data-list-item-id="e4041a52110dd2595ca3f0e42c939861b">
<strong>cly_token</strong> - token passed for retrieving heat map data from the server</li>
<li data-list-item-id="e62e1c8fd38ae94c82307982fd20adb15">
<strong>cly_old_token</strong> - to detect token expiration and reset for action map data</li>
<li data-list-item-id="ec39c51965525c1bfd5a5a97fc1dd568b">
<strong>cly_config</strong> - the SDK behavior settings last received from the server</li>
<li data-list-item-id="e08b73408c88be3b4c95aac3909ad5034">
<strong>cly_fb_widgets</strong> - the rating widgets enabled with <code>enableRatingWidgets</code>
</li>
<li data-list-item-id="ee161c1182fcc603c34246a46037e5d5c">
<strong>cly_hc_error_count</strong>, <strong>cly_hc_warning_count</strong>, <strong>cly_hc_status_code</strong>, <strong>cly_hc_error_message</strong>, <strong>cly_hc_backoff_count</strong>, <strong>cly_hc_consecutive_backoff_count</strong> - counters for the SDK's health check</li>
<li data-list-item-id="e3880828ce798c24dfe59394064374290">
<strong>cly_push_endpoint</strong>, <strong>cly_push_vapid_key</strong>, <strong>cly_push_scope</strong> - the push subscription registered for this browser</li>
<li data-list-item-id="e3ff404c834142f44b137fdd8054df59f">
<strong>cly_push_session_token</strong> - the push token sent in the current session, so that it is not sent again</li>
<li data-list-item-id="ebd71dc9c0565ad33331da8620f7241a0">
<strong>cly_push_opt_out</strong> - set when push notifications were turned off with <code>disable_push_notifications</code> or <code>opt_out</code>
</li>
<li data-list-item-id="e671ca22f49dc4a77ba8b36195c6f4eeb">
<strong>cly_push_merged_ids</strong> - up to 20 device IDs merged into other ones, so that notification clicks recorded for a merged device ID count for the new one</li>
</ul><p>Countly's push service worker keeps the notification clicks it has not reported yet, and the server details it needs to report them, in an IndexedDB database named <code>countly_push</code>.</p><h2 id="h_01HABTQ43AX124FHNAA6RMGXPT">Multi Instancing</h2><p>You can initialize Countly multiple times at the same page with different app keys to send information to different apps you own and gather data with higher flexibility and precision. These new instances have all functionality of Countly but depending on your init configuration they would behave differently. You can attach different events to different Countly instances to send events to specific applications even from the same button trigger or much more. A simple integration example would be:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">
Countly = Countly || {};
Countly.q = Countly.q || [];

// initializing first instance, which will be global Countly
Countly.init({
  app_key: "YOUR_APP_KEY_1",
  url: "https://try.count.ly" //your server goes here
})
// report event to first app
Countly.add_event({
  key:"first_app"
});

// initialize second instance for another app 
Countly.q.push(["init", {
  app_key: "YOUR_APP_KEY_2", //must have different APP key
  url: "https://try.count.ly" //your server goes here
}])
// report event to second app asynchronously by passing app key as first argument
Countly.q.push(["YOUR_APP_KEY_2", "add_event", {
  key:"second_app"
}]);
    </code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">
// initializing first instance, which will be global Countly
Countly.init({
  app_key: "YOUR_APP_KEY_1",
  url: "https://try.count.ly" //your server goes here
})
// report event to first app
Countly.add_event({
  key:"first_app"
});

// initialize second instance for another app
var Countly2 = Countly.init({
  app_key: "YOUR_APP_KEY_2", //must have different APP key
  url: "https://try.count.ly" //your server goes here
});
// report event to second app
Countly2.add_event({
  key:"second_app"
});</code></pre></div>
</div><h2 id="h_01HABTQ43ACRHQSY8263SJR14V">SDK Internal Limits</h2><p>If values or keys provided by the user exceeds certain internal limits, they will be truncated. Please have a look <a href="https://support.countly.com/hc/en-us/articles/9290669873305#sdk_internal_limits">here</a> for the list of properties effected by these limits.</p><p>You can override these internal limits during initialization.</p><h3 id="h_01HRY51Q9K26ZGFWJS9R87N0WQ">Key Length</h3><p><code class="javascript">max_key_length</code> - 128 chars by default. Keys that exceed this limit will be truncated.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.app_key = "YOUR_APP_KEY";
Countly.url = "YOUR_SERVER_URL";
Countly.max_key_length = 50;
</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "YOUR_SERVER_URL",
  max_key_length: 50
});</code></pre></div>
</div><h3 id="h_01HRY51XC20ZVT47JN7GYTAZ7D">Value Size</h3><p><code class="javascript">max_value_size</code> - 256 chars by default. Values that exceed this limit will be truncated.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.app_key = "YOUR_APP_KEY";
Countly.url = "YOUR_SERVER_URL";
Countly.max_value_size = 12;
</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "YOUR_SERVER_URL",
  max_value_size: 12
});</code></pre></div>
</div><h3 id="h_01HRY521MHG6HD8P7JQ0BE7S8K">Segmentation Values</h3><p><code class="javascript">max_segmentation_values</code> - 100 dev entries by default. Key/value pairs that exceed this limit in a single event will be removed.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.app_key = "YOUR_APP_KEY";
Countly.url = "YOUR_SERVER_URL";
Countly.max_segmentation_values = 67;
</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "YOUR_SERVER_URL",
  max_segmentation_values: 67
});</code></pre></div>
</div><h3 id="h_01HRY526FQC2R9BQRTYB1B2VF0">Breadcrumb Count</h3><p><code class="javascript">max_breadcrumb_count</code> - 100 entries by default. If the limit is exceeded, the oldest entry will be removed from stored breadcrumbs.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.app_key = "YOUR_APP_KEY";
Countly.url = "YOUR_SERVER_URL";
Countly.max_breadcrumb_count = 45;
</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "YOUR_SERVER_URL",
  max_breadcrumb_count: 45
});</code></pre></div>
</div><h3 id="h_01HRY52BYPANSEJ27WFFMWNR1F">Stack Trace Lines Per Thread</h3><p><code class="javascript">max_stack_trace_lines_per_thread</code> - 30 lines by default. Crash stack trace lines that exceed this limit (per thread) will be removed.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.app_key = "YOUR_APP_KEY";
Countly.url = "YOUR_SERVER_URL";
Countly.max_stack_trace_lines_per_thread = 23;
</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "YOUR_SERVER_URL",
  max_stack_trace_lines_per_thread: 23
});</code></pre></div>
</div><h3 id="h_01HRY52J9BCCYQ00XJ9PWY9PFZ">Stack Trace Line Length</h3><p><code class="javascript">max_stack_trace_line_length</code> - 200 chars by default. Crash stack trace lines that exceed this limit will be truncated.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.app_key = "YOUR_APP_KEY";
Countly.url = "YOUR_SERVER_URL";
Countly.max_stack_trace_line_length = 10;
</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "YOUR_SERVER_URL",
  max_stack_trace_line_length: 10
});</code></pre></div>
</div><h2 id="h_01HABTQ43ANW678JF8N6G72CJ3">Setting Maximum Request Queue Size</h2><p>When you initialize Countly, you can specify a value for the queue_size flag. This flag limits the number of requests that can be stored in the request queue when the Countly server is unavailable or experiencing connection problems.</p><p>If the server is down, requests sent to it will be queued on the device. If the number of queued requests becomes excessive, it can cause problems with delivering the requests to the server, and can also take up valuable storage space on the device. To prevent this from happening, the queue_size flag limits the number of requests that can be stored in the queue.</p><p>If the number of requests in the queue reaches the queue_size limit, the oldest requests in the queue will be dropped, and the newest requests will take their place. This ensures that the queue doesn't become too large, and that the most recent requests are prioritized for delivery.</p><p>If you do not specify a value for the queue_size flag, the default setting of 1,000 will be used.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.queue_size = 5000;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "https://try.count.ly",
  queue_size: 5000
});</code></pre></div>
</div><h2 id="h_01HABTQ43A2MJG968002T4DJVD">UTM Tags</h2><p>If you are providing possible users links to your website, and if you would like to track those users who have clicked those links, you can do so by using some utm tags within your links and Countly web SDK would recognize and record these users for you.</p><p>The web SDK offers you two options to set these tags in your links. First you can use the default tags that has been set to be recognized by the SDK by default. These tags are 'source', 'medium', 'campaign', 'term' and 'content'. If you add any or all of these tags into your links as query Countly would recognize and record them accordingly. An example usage of the default tags is as follows:</p><pre class="wysiwyg-code-block"><code class="language-javascript">
// basic structure of a link that contains all available default tags
yourUrl + ?utm_source=someValue&amp;utm_medium=someValue&amp;utm_campaign=someValue&amp;utm_term=someValue&amp;utm_content=someValue

//or you can omit tags
yourUrl + ?utm_source=someValue&amp;utm_campaign=someValue

// yourUrl is the url of your site and someValue is any string value you want to pass
</code></pre><p>Second option is to define your custom utm tags during the initialization of Countly and use those tags in your links. You have to provide a map of key value pairs where the key is the tag and the value is 'true' if you want the Countly to check for that key in your links:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">
Countly.app_key = "YOUR_APP_KEY";
Countly.device_id = "1234-1234-1234-1234";
// add your custom tags and set their value to true
Countly.utm = {tag1: true, tag2: true};

// then your links should look like this:
yourUrl + ?utm_tag1=someValue&amp;utm_tag2=someValue
</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key:"YOUR_APP_KEY",
  device_id:"1234-1234-1234-1234",
  // add your custom tags and set their value to true
  utm: {tag1: true, tag2: true}
});

// then your links should look like this:
yourUrl + ?utm_tag1=someValue&amp;utm_tag2=someValue
</code></pre></div>
</div><p>The values you have provided will be captured and stored as user properties, under the keys 'utm_source', 'utm_medium', 'utm_campaign', 'utm_term' and 'utm_content' if you have used the default tags or as 'utm_yourCustomTag1', 'utm_yourCustomTag1'... if you have used custom tags, together with the corresponding user when a user clicks that link. This will enable you to segment users in all places around the dashboard, where granular data is used and segmentation capabilities are provided.</p><h2 id="h_01HABTQ43AZ2SGCM5M5MJ7YJRS">GA Adapter</h2><p>If you are using Google Universal Analytics in your website and you would also like to integrate Countly to your project, GA Adapter plugin can help you send your Google Analytics data also to your Countly server without any extra integration. This plugin will recognize your Google Analytics data and convert them into Countly events and send it to your server, so you can observe your analytics data from your Countly dashboard with ease.</p><p>There are 3 steps you have to follow to enable the GA Adapter plugin:</p><ol>
<li data-list-item-id="eb5a12a97f88cbc25b4cb6a06f84d5ee6">First integrate Countly into your project (You can reach details from <a href="https://support.count.ly/hc/en-us/articles/360037441932-Web-analytics-JavaScript-#minimal-setup">here</a>)</li>
<li data-list-item-id="e97c659660df11d312e63a026715802a2">Then declare the plugin script before your Google Analytics implementation block</li>
<li data-list-item-id="e89ca331c6e140e75c2af2fbe2fb241cc">Finally, add 'CountlyGAAdapter();' into your Google Analytics snippet</li>
</ol><p>A simple implementation would look something like this:</p><div><pre class="wysiwyg-code-block"><code class="language-javascript">// ...
// ...    
// ... Countly implementation was here
// &lt;/script&gt;

// write the correct path to the GA plugin depending on your project structure
&lt;script src="../plugin/ga_adapter/ga_adapter.js"&gt;&lt;/script&gt;

// Google Analytics implementation
&lt;script&gt;
(function(i,s,o,g,r,a,m){i['GoogleAnalyticsObject']=r;i[r]=i[r]||function(){
(i[r].q=i[r].q||[]).push(arguments)},i[r].l=1*new Date();a=s.createElement(o),
m=s.getElementsByTagName(o)[0];a.async=1;a.src=g;m.parentNode.insertBefore(a,m)
})(window,document,'script','https://www.google-analytics.com/analytics.js','ga');

// add this line into your google analytics snippet to use the GA plugin
CountlyGAAdapter();

// now Countly will recognize the GA commands like below and send them to your Countly server too
ga('create', 'UA-56295140-3', 'auto');
ga('send','event','category','action','label');
ga('send','pageview','page.html');
&lt;/script&gt;</code></pre></div><div class="callout callout--info">
<p>You can reach to an example implementation of this plugin from the following link:</p>
<p><a href="https://github.com/Countly/countly-sdk-web/blob/master/examples/example_ga_adapter.html">GA Adapter Example</a></p>
</div><h2 id="h_01HH1BABFQ48FKWGJCX9HFMKW8">Running the SDK in Web Worker Context</h2><p>SDK can be used in a dedicated Worker if needed. Currently Module Workers are not supported so instead the SDK should be imported by <code>importScripts</code> method. It would look something like this:</p><pre class="wysiwyg-code-block"><code class="language-javascript">// Path or URL
importScripts("../path/to/countly.js");</code></pre><p>After importing the Countly script in your worker, you can call the Countly methods as usual. However, Countly in Web Workers has limited availability. Currently only the manual tracking methods are supported. Moreover the SDK would not use persistent storage by default. But now it extends its storage methods with which you can provide your own storage logic to make things persistent.</p><p>A sample worker (let's say 'worker.js') could look like this:</p><pre class="wysiwyg-code-block"><code class="language-javascript">importScripts("../path/to/countly.js"); // CDN is possible

const STORE={}; // in-memory storage for worker

Countly.init({
  app_key: "YOUR_APP_KEY",
  url: "https://your.domain.countly",
  debug: true,
  storage: {
    // getItem will recieve a string key param with which it should return the item under it
    getItem: function (key) {
      return STORE[key];
    },
    // setItem will recieve two params, a string key and a value of any type, then it should store the value under the key
    setItem: function (key, value) {
      STORE[key] = value;
    },
    // removeItem will recieve a string key with which it should erase the key and any data under that key
    removeItem: function (key) {
      delete STORE[key];
    }
  }
});

onmessage = function (e) {
  console.log(`Worker: Message received from main script:[${JSON.stringify(e.data)}]`);
  
  // Get an process messages to worker
  const data = e.data.data; const type = e.data.type;

  if (type === "event") { // you can send an event
    Countly.add_event(data);
  } else if (type === "view") { // you can record a view
    Countly.track_pageview(data);
  } else if (type === "session") { // you can manually control sessions
    if (data === "begin_session") {
      Countly.begin_session();
      return;
    }
    Countly.end_session(null, true);   
  }
}</code></pre><p>In your website, an example communication can happen like this with the worker:</p><pre class="wysiwyg-code-block"><code class="language-javascript">// create a worker
const myWorker = new Worker("worker.js");

// send messages to the Worker
function clickEvent() { // send event
  myWorker.postMessage({ type: "event", data: myEvent });
}
function recordView() { // track views
  myWorker.postMessage({ type: "view", data: "home_page" });
}
function beginSession() { // start a session
  myWorker.postMessage({ type: "session", data: "begin_session" });
}
function endSession() { // end a session
  myWorker.postMessage({ type: "session", data: "end_session" });
}
</code></pre><h2 id="h_01HABTQ4394D6BR7PJ36RYQK4R">Opt In / Opt Out</h2><p><span style="font-weight: 400;">The Countly SDK will always be opt in by default, meaning all tracking is enabled, but you may easily disable all tracking by selecting the <strong>opt_out</strong> method. It will persistently save settings to prevent tracking after page reloads. Then if you want to opt in again you can use <strong>opt_in</strong> method to resume tracking at next page load.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">// to stop tracking user data at next page load
Countly.q.push(['opt_out']);

// to resume tracking user data at next page load
Countly.q.push(['opt_in']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">// to stop tracking user data at next page load
Countly.opt_out();

// to resume tracking user data at next page load
Countly.opt_in();</code></pre></div>
</div><p><span style="font-weight: 400;">Disabling tracking for specific users with these methods can be sufficient for testing or situations where you decide to not track a specific user's information from now on. However, should you desire more granular feature control, checkout the </span><a href="#h_01HABTQ439V9NNDDCW31XG086F"><span style="font-weight: 400;">User Consent</span></a><span style="font-weight: 400;"> section.</span></p><div class="callout callout--info"><p>If you would like to have opt out selected by default, combine these methods with the initial setting <strong>ignore_visitor</strong> on the Countly init object.</p></div><p><code>opt_out</code> also takes Countly's push subscription off the browser. After <code>opt_in</code>, call <code>enable_push_notifications</code> to subscribe the visitor to push notifications again.</p><h2 id="h_01JF06CEVMYPPTDFTTTJ2DG7F6">Extended Feedback Widget Options</h2><p>If you have many widgets and the way you want to show them is intricate you can use the methods shown below.</p><p>All three widgets use the same API to fetch feedbacks from the server as well as to display them to the end user. By default, the created widget will be appended to the end of the html document. In some scenarios you might prefer to have the widget injected in a specific element. For those scenarios we have added optional selectors. The first one is used for selecting an element by it's id and the second one is used to select the element by it's class selector. If you want to inject the feedback widget in a specific element, you can do so by specifying the element ID or the class name. You can also add custom segmentation while presenting a widget.</p><p>To use feedback widgets, you need to give "feedback" consent (in case consent is required).</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">//Fetch user's feedback widgets from the server
Countly.q.push(['get_available_feedback_widgets', feedbackWidgetsCallback]);

// Feedback widget callback function, err is for error and countlyPresentableFeedback contains an array of widhet objects
function feedbackWidgetsCallback(countlyPresentableFeedback, err) {
  if (err) {
    console.log(err);
    return;
  }

  // Decide which widget to show. Here, the first rating widget is selected. 
  const widgetType = "rating";
  const countlyFeedbackWidget = countlyPresentableFeedback.find(widget = widget.type === widgetType);
  if (!countlyFeedbackWidget) {
    console.error(`[Countly] No ${widgetType} widget found`);
    return;
  }

  //Define the element ID and the class name (optional, pass undefined if you don't use)
  const selectorId = "targetIdSelector";
  const selectorClass = "targetClassSelector";

  // Define the segmentation (optional)
  const segmentation = { page: "home_page" };

  //Display the feedback widget to the end user
  Countly.present_feedback_widget(countlyFeedbackWidget, selectorId, selectorClass, segmentation);
}
</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">//Fetch user's feedback widgets from the server
Countly.get_available_feedback_widgets(feedbackWidgetsCallback);

// Feedback widget callback function, err is for error and countlyPresentableFeedback contains an array of widget objects
function feedbackWidgetsCallback(countlyPresentableFeedback, err) {
  if (err) {
    console.log(err);
    return;
  }

  // Decide which widget to show. Here, the first rating widget is selected. 
  const widgetType = "rating";
  const countlyFeedbackWidget = countlyPresentableFeedback.find(widget =&gt; widget.type === widgetType);
  if (!countlyFeedbackWidget) {
    console.error(`[Countly] No ${widgetType} widget found`);
    return;
  }
  
  //Define the element ID and the class name (optional, pass undefined if you don't use)
  const selectorId = "targetIdSelector";
  const selectorClass = "targetClassSelector";

  // Define the segmentation (optional)
  const segmentation = { page: "home_page" };
  
  //Display the feedback widget to the end user 
  Countly.present_feedback_widget(countlyFeedbackWidget, selectorId, selectorClass, segmentation);
}
</code></pre></div>
</div><p>Note: Feedback Widgets' show policies are handled internally by the Web SDK.</p><h2 id="h_01JCGK0D278963WZKBW7ZWPTDN">Extended Device ID Management</h2><p><span style="font-weight: 400;">In some cases, you may want to change the ID of the user/device that you provided or Countly automatically generated, e.g. when a user was changed.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['change_id', "myNewId"]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.change_id("myNewId");</code></pre></div>
</div><div class="callout callout--warning"><p><span style="font-weight: 400;">If device ID is changed without merging and consent was enabled, all previously given consent will be removed. This means that all features will cease to function until new consent has been given again for that new device ID.</span></p></div><p>A change without merge also:</p><ul>
<li data-list-item-id="e1b6b4ed026345a2df04ec7ade39df2de">sends the events recorded so far, the duration of the current view and unsaved <code>userData</code> changes for the previous device ID,</li>
<li data-list-item-id="e5215f4ee6489964829dd76a420090ac7">ends the previous user's session, and starts a session for the new user only with automatic session tracking (<code>track_sessions</code>); with manual sessions, call <code>begin_session</code> for the new user,</li>
<li data-list-item-id="e808da367e2bff73b52a5efda59dc207a">exits the content zone and closes the previous user's content; call <code>content.enterContentZone</code> again for the new user,</li>
<li data-list-item-id="e57b48351305158c1e5265ba4f1c509aa">moves this browser's push subscription from the previous user to the new one.</li>
</ul><p>The other open tabs of your site first send what they recorded under the previous device ID, then continue with the new one.</p><p><span style="font-weight: 400;">In some other cases, you may also need to change a user's device ID in a way so that that server will merge the data of both user IDs (both the new and existing ID you provided) on the server, e.g. when a user used the website without authenticating and recorded some data and then authenticated, and you would like to change the ID to your internal ID of this user to keep tracking it across multiple devices.</span></p><p><span style="font-weight: 400;">This call will merge any data recorded for the current ID and save it as a user with a newly provided ID.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['change_id', "myNewId", true]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.change_id("myNewId", true);</code></pre></div>
</div><p>After a change with merge, the SDK holds back requests such as the remote config, A/B testing, feedback widget and content requests until the merge request has reached the server. This way the server moves the data of the previous device ID to the new one instead of combining two users.</p><h1 id="h_01HABTQ43BRSHEYT75ZF6AN6F5">FAQ</h1><h2 id="h_01HABTQ43BDS23GY6NZ32SFCZD">Can I integrate Countly Web SDK to my TypeScript Project</h2><p>TypeScript is a strict syntactical superset of JavaScript. It helps you catch errors early by adding static typing to the language. It compiles down to basic JavaScript so it can be used anywhere JavaScript can run, whether Node.js or browser.</p><p>Countly Web SDK is written in basic JavaScript and comes with TypeScript type definitions (<code>lib/countly.d.ts</code> in the countly-sdk-web package), so you can import it into your TypeScript project with <code>import Countly from "countly-sdk-web"</code> and get type checking for its methods. However as we use javascript features that can run in the browser, your project must also be runnable on the browser.</p><h2 id="h_01HABTQ43BR11WKJMFP8FAQDC4">Ignoring your own bots</h2><p>The default behavior of Countly Web SDK is to ignore bots crawling your site to provide you a more accurate user analytics data. However, Countly can't detect and block all bots crawling the internet as we use the userAgent string to detect bots and spammy bots can hide by providing conventional UserAgent. However, this is not the case for a bot that you have created your own.</p><p>To include your bots to be also ignored by the Countly Web SDK you have to include 'CountlySiteBot' in your userAgent string. This enables your SDK to recognize your bot as one of the bots to be ignored and the SDK would stop recording data for your bot.</p><h2 id="h_01HABTQ43BBV94B0EJQMBQX95Q">Why aren’t I able to see AngularJS errors on the Countly dashboard?</h2><p>AngularJs swallows errors by default. You will need to extend Angular's <code>$exceptionHandler</code> to call <code>Countly.log_error()</code>. For more information, <a href="https://www.bennadel.com/blog/2542-logging-client-side-errors-with-angularjs-and-stacktrace-js.htm">see this blog post</a>.</p><h2 id="h_01HABTQ43BBK9TZJ0JQMCWTRTY">Incognito mode and ad blockers</h2><p>Incognito mode prevents the browser from storing cookies and other site data. Cookies are small files that websites use to track user activity, remember preferences, and provide personalized experiences. In incognito mode, cookies are not saved. This means that any information our SDK saves in the browser's local storage would be gone the next time the user opens their incognito browser. These things include things like device ID and event/request queues. Each time a person visits a Countly integrated website in incognito mode, they would be perceived as a new user. This can be mitigated by having an authentication page on your website.</p><p>Ad blockers employ various techniques to identify and block unwanted requests, such as analyzing URL patterns, known tracking domains, or specific JavaScript code snippets. They can also detect and block requests made to known analytics or tracking services, making it possible for them to block requests made to the Countly server from our SDKs. This can result in incomplete or missing data, as the blocked requests may not reach the Countly server for processing. This is a possibility, but not all ad blockers would be blocking our requests, depending on their filter settings.</p><p>To mitigate this issue to a certain extent, the SDK sends its requests with the POST method by default (the <code>force_post</code> option). A POST request can make it slightly harder for ad blockers to detect and block the request, as the parameters are sent in the request body instead of the URL. However, it doesn't make the request invisible or immune to blocking. Ad blockers can still analyze network traffic and inspect the request headers and payload, so if your server is Countly hosted and the domain name is in the filter of the ad blocker, it would still be blocked.</p><h2 id="h_01HNANK3XPZ7429V5Z2FJ9MMZ5">What Information is Collected by the SDK?</h2><p>The data that SDKs gather to carry out their tasks and implement the necessary functionalities is mentioned in <a href="https://support.count.ly/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HJ5MD0WB97PA9Z04NG2G0AKC">here</a></p>