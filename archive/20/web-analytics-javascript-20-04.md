---
title: "Web analytics (JavaScript) (20.04)"
id: 900003463646
url: https://support.countly.com/hc/en-us/articles/900003463646-Web-analytics-JavaScript-20-04
section: "SDK Archive"
edited_at: 2026-10-30T20:43:17Z
---

<p><span style="font-weight: 400;">This documentation shows how to install the Countly JS tracker and use Countly to track your web page in detail. It applies to the SDK version 20.04.</span></p><style>
    .tab-text-content { border: 1px solid #d8dcde; padding: 20px; border-radius: 6px; background: #fff; }
    .wysiwyg-table { overflow-x: auto !important; -webkit-overflow-scrolling: touch; display: block !important; }
    .browser-table { width: 100% !important; min-width: 500px; table-layout: fixed; border-collapse: separate; border-spacing: 0; border: none !important; outline: none !important; box-shadow: none !important; }
    .browser-table th { text-align: center; border: none !important; font-size: 14px !important; padding: 12px; background: #23ad6a; color: #ffffff; }
    .browser-table th:first-child { border-radius: 6px 0 0 0; }
    .browser-table th:last-child { border-radius: 0 6px 0 0; }
    .browser-table th + th { border-left: 1px solid rgba(255,255,255,0.3) !important; }
    .browser-table td { text-align: center; border-top: 1px solid #ddd !important; border-right: 1px solid #ddd !important; border-bottom: none !important; border-left: none !important; padding: 10px; font-size: 14px; color: #333; }
    .browser-table td:first-child { border-left: none !important; }
    .browser-table td:last-child { border-right: none !important; }
    @media (max-width: 640px) {
      .wysiwyg-table { overflow-x: auto; -webkit-overflow-scrolling: touch; }
      .browser-table { min-width: 600px; }
      .browser-table th, .browser-table td { padding: 10px 8px; font-size: 13px !important; }
    }
    .browser-table th code { color: #333; }
    /* Cards: keep the theme's look and the whole-card click target if the editor moves the link inside the card */
    .card-grid > .card { flex: 1 1 calc(50% - 16px); max-width: calc(50% - 16px); box-sizing: border-box; position: relative; }
    .card-grid.three-cols > .card { flex: 1 1 calc(33.333% - 16px); max-width: calc(33.333% - 16px); }
    .card-icon a, .card-icon a:hover, .card-icon a:focus { color: inherit; text-decoration: none; }
    .card-text a, .card-text a:hover, .card-text a:focus { color: var(--color-text-primary, #333); text-decoration: none; }
    .card-text a::after { content: ""; position: absolute; top: 0; right: 0; bottom: 0; left: 0; }
    @media (max-width: 768px) {
      .card-grid > .card { flex: 1 1 100%; max-width: 100%; }
    }
  </style><p><span style="font-weight: 400;">In order to track your web server pages, you will need the Countly JavaScript tracking library. This library comes ready &amp; automatically hosted on your Countly server (at </span><a href="http://yourdomain.com/sdk/web/countly.min.js)"><span style="font-weight: 400;">http://yourdomain.com/sdk/web/countly.min.js)</span></a><span style="font-weight: 400;"> and can be updated via command line. This library also works well with mobile applications that consist of HTML5 views.</span></p><p><span style="font-weight: 400;">Optionally, you may also use package managers to gain access to the library (however, you should not have to as it already comes ready):</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">npm</span> <span class="tabs-link">bower</span> <span class="tabs-link">yarn</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-shell">npm install countly-sdk-web</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-shell">bower install countly-sdk-web</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-shell">yarn add countly-sdk-web</code></pre></div>
</div><p><span style="font-weight: 400;">Before we begin, the following information is meant for those who have examined our mobile SDKs - we can tell that custom events or tags that are used in mobile SDKs are quite similar to those we use in JavaScript code. For example, it's possible to modify custom property values of user details with modification commands, such as inc, mul, max, or min. Likewise, any custom events can be easily sent with segmentation.</span></p><div class="callout callout--info">
<h3 class="callout__title" id="h_01HBKRRR1N0Q2FB4R34FF00PWX">What is an APP KEY?</h3>
<p>You'll see the APP_KEY definition above. This key is generated automatically when you create a website for tracking on the Countly dashboard. Note that an APP KEY is different than the API KEY, which is used to send data via API calls.</p>
<p>To retrieve your APP_KEY, go to Management -&gt; Applications and select your app. Then you will see the App Key field.</p>
</div><div class="img-container"><img src="https://count.ly/images/guide/XmwUJ7VZSF2GConV76xY_app_key.png"></div><h1 id="h_01HBKRRR1NKPACFK0HT629VHV9">Setting up (Recommended asynchronous usage)</h1><p><span style="font-weight: 400;">You may use the Countly Web SDK asynchronously without blocking content loading. It may also be used if the Countly script has not yet been loaded by pushing function calls into the </span><strong>Countly.q</strong><span style="font-weight: 400;"> queue or synchronously allowing the script to load before executing any functions.</span></p><p><span style="font-weight: 400;">Inserting asynchronous code before closing the tag is suggested, while Synchronous code should be added towards the bottom of the page before closing the tag.</span></p><p><span style="font-weight: 400;">An example setup would look like this:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-xml">&lt;script type='text/javascript'&gt;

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
&lt;/script&gt;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-xml">&lt;!--Countly script--&gt;
&lt;script type='text/javascript' src='https://cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.min.js'&gt;&lt;/script&gt;
&lt;script type='text/javascript'&gt;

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
&lt;/script&gt;</code></pre></div>
</div><p><span style="font-weight: 400;">In the above-mentioned example, we used JSDelivr to retrieve the Countly JS SDK. There are two options available here: using Cloudflare (CDNjs) or JSDelivr (both of which are highly available CDNs). If you would like to use CDNjs, here is the line you should be using instead of the one above.</span></p><pre class="wysiwyg-code-block"><code class="language-plaintext">// Note: You should change 19.2.1 below to the version
// of the latest JS SDK to make sure you use latest version.
// Latest version is here:
// https://github.com/Countly/countly-sdk-web/releases

https://cdnjs.cloudflare.com/ajax/libs/countly-sdk-web/19.2.1/countly.min.js</code></pre><p><span style="font-weight: 400;">As an alternative, you may also use</span><code><span style="font-weight: 400;">/sdk/web/countly.min.js</span></code><span style="font-weight: 400;"> to get this SDK directly from your Countly server.</span></p><p><span style="font-weight: 400;">As the third alternative option, you may download </span><a href="https://github.com/Countly/countly-sdk-web/tree/master/lib"><span style="font-weight: 400;">countly.min.js</span></a><span style="font-weight: 400;"> from our Github repository and upload it to any server from where you would like to host it. You would only need to point this minified JS tracker lib in your small code above. This should ideally be done if none of the above-mentioned methods work in your specific use-case.</span></p><p><span style="font-weight: 400;">Then you will be able to make custom event calls such as:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-xml">&lt;script type='text/javascript'&gt;
//send event on button click
function clickEvent(ob){
	Countly.q.push(['add_event',{
		key:"asyncButtonClick",
		segmentation: {
			"id": ob.id
		}
	}]);
}
&lt;/script&gt;
&lt;input type="button" id="asyncTestButton" onclick="clickEvent(this)" value="Test Button"&gt;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-xml">&lt;script type='text/javascript'&gt;
  //send event on button click
  function clickEvent(ob){
    Countly.add_event({
      key:"buttonClick",
      segmentation: {
        "id": ob.id
      }
    });
  }
&lt;/script&gt;
&lt;input type="button" id="testButton" onclick="clickEvent(this)" value="Test Button"&gt;</code></pre></div>
</div><div class="callout callout--info">
<h3 class="callout__title" id="h_01HBKRRR1NWSPAP01TQAAVPQ6F">Why aren’t I able to see AngularJS errors on the Countly dashboard?</h3>
<p>AngularJs swallows errors by default. You will need to extend Angular's <code>$exceptionHandler</code> to call <code>Countly.log_error()</code>. For more information, <a href="https://www.bennadel.com/blog/2542-logging-client-side-errors-with-angularjs-and-stacktrace-js.htm">see this blog post</a>.</p>
</div><div class="callout callout--info">
<h3 class="callout__title" id="h_01HBKRRR1N5ZPSW1BXHTE59AG1">Generate custom SDK code snippets</h3>
<p><a href="http://code.count.ly/">Countly Code Generator</a> may be used to generate custom SDK code snippets simply and quickly. You may provide values for your custom event, or user profile or just start with basic integration, and this service will generate the necessary code for you to use in your favorite IDE.</p>
</div><h1 id="h_01HBKRRR1NVNYHTXNN0XBZWGXG">Setup properties</h1><p>Here are the properties you may set up upon Countly initialization:</p><ul>
<li data-list-item-id="e3f58ac4e7678e9c7966295f47d6785e1">
<strong>app_key</strong> - mandatory, app key for your app created in Countly</li>
<li data-list-item-id="e30a3bf62faa7517016626e6a415f1c66">
<strong>device_id</strong> - to identify a visitor, will be autogenerated if not provided</li>
<li data-list-item-id="e42a09ca1d6a0ee59089caafb041aaa62">
<strong>url</strong> - your Countly server URL - you may also use your own server URL or IP here</li>
<li data-list-item-id="eff0cd120f0b4c35d83e755b0b6e24928">
<strong>app_version</strong> - (optional) the version of your app or website</li>
<li data-list-item-id="e79839161319df5cd9bd5870ff0f98cbd">
<strong>country_code</strong> - (optional) country code for your visitor</li>
<li data-list-item-id="e086bfc3eccf2a578030136f35dc528d0">
<strong>city</strong> - (optional) name of the city of your visitor</li>
<li data-list-item-id="e604e13f7f7048ac7741265a58a506f5f">
<strong>ip_address</strong> - (optional) IP address of your visitor</li>
<li data-list-item-id="e54fac2a37d0667952c898d334672217b">
<strong>debug</strong> - output debug info into console (default: false)</li>
<li data-list-item-id="ea248b21e1b213f7b230edb36e8a8cd88">
<strong>ignore_bots</strong> - option to ignore traffic from bots (default: true)</li>
<li data-list-item-id="eabba4fdc3b525ad417eaae776729a25d">
<strong>interval</strong> - <span style="font-weight: 400;">set an interval for how often inspections should be made to see if there is any data to report and then report it (default: 500 ms)</span>
</li>
<li data-list-item-id="e1790dd7064355d9e06ffddd0d1185c4b">
<strong>queue_size</strong> - maximum amount of queued requests to store (default: 1000)</li>
<li data-list-item-id="ede0b6f2a67a2fed5cb6a554cf6f0ad6d">
<strong>fail_timeout</strong> - <span style="font-weight: 400;">set the time to wait in seconds after a failed connection to the server (default: 60 seconds)</span>
</li>
<li data-list-item-id="ea410bb9a614d3aef096029e95c335cb0">
<strong>inactivity_time</strong> - <span style="font-weight: 400;">the time limit after which a user will be considered inactive if no actions have been made. No mouse movement, scrolling, or keys pressed. Expressed in minutes (default: 20 minutes)</span>
</li>
<li data-list-item-id="ef5916c5d545cf6b3826ada72920fb7fd">
<strong>session_update</strong> - <span style="font-weight: 400;">how often a session should be extended, expressed in seconds (default: 60 seconds) </span>
</li>
<li data-list-item-id="e1180f4a1001d23d9386d5d3add1f64ca">
<strong>max_events</strong> - maximum amount of events to send in one batch (default: 10)</li>
<li data-list-item-id="e5f228395da95bb6d0221fc35f9667cf5">
<strong>max_logs</strong> - <span style="font-weight: 400;">maximum amount of breadcrumbs to store for crash logs (default: 100)</span>
</li>
<li data-list-item-id="eb8cf1397e46b3988b2e68c990de29dac">
<strong>ignore_referrers</strong> - array with referrers to ignore (default: none)</li>
<li data-list-item-id="e26eb8c1020209e4cd2560540bdc342d3">
<strong>ignore_prefetch</strong> -<span style="font-weight: 400;"> ignore prefetching and pre-rendering from counting as real website visits (default: true)</span>
</li>
<li data-list-item-id="e9ee85ba3a890521af0b43765e9b3024a">
<strong>force_post</strong> - <span style="font-weight: 400;">force using post method for all requests (default: false)</span>
</li>
<li data-list-item-id="e429fdd99d99a1f957d560d4aeb37e661">
<strong>ignore_visitor</strong> - <span style="font-weight: 400;">ignore this current visitor (default: false)</span>
</li>
<li data-list-item-id="eaada5e19882f5ef84dbf23bf876d0f04">
<strong>require_consent</strong> - P<span style="font-weight: 400;">ass true if you are implementing GDPR compatible consent management. This would prevent running any functionality without proper consent (default: false)</span>
</li>
<li data-list-item-id="eb534efe9ea2bc526785a29db78662be7">
<strong>utm</strong> - o<span style="font-weight: 400;">bject instructing which UTM parameters to track (default: {"source":true, "medium":true, "campaign":true, "term":true, "content":true})</span>
</li>
<li data-list-item-id="e816397a052b4920abe345011ae81a4c2">
<strong>use_session_cookie</strong> - use cookies to track sessions (default: true)</li>
<li data-list-item-id="ea2a7a5af7f482995850832f54c0403c7">
<strong>session_cookie_timeout</strong> - <span style="font-weight: 400;">how long until a cookie session should expire, expressed in minutes (default: 30 minutes)</span>
</li>
<li data-list-item-id="e605cadbf85c77f18ddd500f5ed79601b">
<strong>remote_config</strong> - <span style="font-weight: 400;">enable automatic remote config fetching, provide the callback function to be notified when fetching is complete (default: false)</span>
</li>
<li data-list-item-id="e1301dc6f0313294a736eeadc0d84335d">
<strong>namespace</strong> - have a separate namespace for persistent data when using multiple trackers on the same domain</li>
<li data-list-item-id="ebf2a0ff258a2c4551a7ce5e8c1482f79">
<strong>headers</strong> - object to override or add headers to all SDK requests</li>
<li data-list-item-id="eb9f3746cb5a2acfd859e0c709ef23c5a">
<strong>metrics</strong> - provide metrics for this user, otherwise, it will try to collect everything which is possible<ul>
<li data-list-item-id="ead26699887bc785d59893bf59bbb696c">
<strong>_os</strong> - the name of platform/operating system</li>
<li data-list-item-id="ee131ad64cca6e3fd502495d0a79517fe">
<strong>_os_version</strong> - version of platform/operating system</li>
<li data-list-item-id="eb21273503533ab8f3c483c0cee0e968a">
<strong>_device</strong> - device model name</li>
<li data-list-item-id="ee1885b277a4f48dd1c10d9b8c8d3911f">
<strong>_resolution</strong> - screen resolution of the device</li>
<li data-list-item-id="ede11933dc57ac4fda0bd91db712af5f2">
<strong>_carrier</strong> - carrier or operator used for connection</li>
<li data-list-item-id="eba8f5a9b94f5d6a28974637c8baa0f2d">
<strong>_density</strong> - screen density of the device</li>
<li data-list-item-id="ed7535d3f71f1c863a099d94d0a30cdbf">
<strong>_locale</strong> - locale or language of the device in ISO format</li>
<li data-list-item-id="ec55a66e36268b465883ded2c2a228b90">
<strong>_store</strong> - a source where the user came from</li>
<li data-list-item-id="e277aec2ae4233e7ec1b20baa5856f8fc">
<strong>_browser</strong> - browser name</li>
<li data-list-item-id="e7e81700e77c71ce819acb32361abc817">
<strong>_browser_version</strong> - browser version</li>
<li data-list-item-id="ed697179774611fcb1ae7a46c4d8b305a">
<strong>_ua</strong> - user agent string</li>
</ul>
</li>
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
</div><p><span style="font-weight: 400;">Note that the Countly web SDK automatically captures UTM tags and stores them as user properties together with the corresponding user. This will make users segmentable in all the places around the dashboard, where granular data is used and segmentation capabilities are provided.</span></p><h1 id="h_01HBKRRR1N2GY850ZH77REFVJE">Helper methods</h1><p><span style="font-weight: 400;">Helper methods were created to allow you to easily track the most common actions on your web.</span></p><div class="callout callout--warning">
<h3 class="callout__title" id="h_01HBKRRR1N72H8J778ND0YQCKD">Choose your helper methods carefully.</h3>
<p>The helper methods we provide below are both for synchronous and asynchronous tracking code. Choose the right helper method depending on your implementation.</p>
</div><h2 id="h_01HBKRRR1PB6YT34YJTBV1A90X">Track Sessions</h2><p><span style="font-weight: 400;">This method will automatically track user sessions by calling begin, extend, and end session methods.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['track_sessions']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_sessions();</code></pre></div>
</div><h2 id="h_01HBKRRR1PKQRC0V3BGE4D6DQ8">Track Pageviews</h2><p><span style="font-weight: 400;">This method will track the current pageview by using location.path as the page name and then reporting it to the server.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['track_pageview']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_pageview();</code></pre></div>
</div><p><span style="font-weight: 400;">For Ajax updated contents and single page web applications, pass the page name as a parameter to record the new page view.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['track_pageview','pagename']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_pageview("pagename");</code></pre></div>
</div><p><span style="font-weight: 400;">Here is a good example if your single-page app uses URL hash.</span></p><div class="tabs">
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
</div><p><span style="font-weight: 400;">In some cases, you might like to ignore some URLs to exclude from tracking, such as dynamic URLs that include the user ID in the URL, internal URLs, or for any other reason. You may do so by providing another parameter with a list of strings of views to ignore or a list of regular expressions to ignore.</span></p><div class="tabs">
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
<li data-list-item-id="e35ec117dffa42d2d05b5244776acb217">start</li>
<li data-list-item-id="e5f583e7a77f9185bb796325e34a92298">visit</li>
<li data-list-item-id="e4217d1a3efd0ad109430d9a729b8c055">bounce</li>
<li data-list-item-id="edc463b977594201eb44715570f54275b">end</li>
<li data-list-item-id="ea72700618bf8ace3d5bc014a42af3e8c">name</li>
<li data-list-item-id="e4a926b5d58adbdb27402bd81033148b5">domain</li>
<li data-list-item-id="e0bef3c6213599cd9358f61976597e483">view</li>
<li data-list-item-id="e9277b66f3db509fdce7e930787f18b72">segment</li>
<li data-list-item-id="e54955c062bffc77d97b5c39a42c47bc8">platform</li>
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
</div><h2 id="h_01HBKRRR1PZFX2G91CEG2J32P0">Overriding view name and URL getters</h2><p><span style="font-weight: 400;">There are cases when determining the view name requires more complex logic, and in some cases, you will need to separate the URL and the View naming. This is done so you may still have some business logic view names, yet you have the valid URL underneath them to view action maps, such as clicks and scrolls.</span></p><p><span style="font-weight: 400;">To do so you may define the view name and URL getter functions. That way you won’t need to provide separate view names, rather the SDK will use this getter function to receive the proper view name and the URL you would like to use.</span></p><p><span style="font-weight: 400;">Here is an example of how to create a getter for View and URL.</span></p><div class="tabs">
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
</div><h2 id="h_01HBKRRR1P0R5XPGDAWXJGBH10">Track Clicks / Heatmaps (Countly Enterprise)</h2><p><span style="font-weight: 400;">This method will automatically track clicks on the last reported view and display them on the heatmap.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['track_clicks']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_clicks();</code></pre></div>
</div><p><span style="font-weight: 400;">In the event you are facing issues with viewing heatmaps, kindly go through this </span><a href="https://resources.count.ly/docs/view-analytics#section-troubleshooting"><span style="font-weight: 400;">Troubleshooting guide</span></a><span style="font-weight: 400;">.</span></p><div class="callout callout--info">
<h3 class="callout__title" id="h_01HBKRRR1PTHJ8HDHP2PXEV1XM">Important notification about viewing heatmaps with HTTP/HTTPS content:</h3>
<p>Note that browsers do not allow loading HTTP iframe content on HTTPS websites. For this reason, if you are using HTTPS on your Countly instance, you will only be able to view HTTPS content and no HTTP page content will be visible.</p>
</div><p><span style="font-weight: 400;">After you integrate the JS SDK and start sending click data, all generated heatmaps may be viewed under Analytics &gt; Page views, as shown below:</span></p><div class="img-container"><img src="https://count.ly/images/guide/b893929-11.png"></div><h2 id="h_01HBKRRR1PQPAJ3MQ5FQ5FZE39">Track Scrolls / Scroll heatmaps (Countly Enterprise)</h2><p><span style="font-weight: 400;">This method will automatically track scrolls on the last reported view and display them on the heatmap.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['track_scrolls']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_scrolls();</code></pre></div>
</div><p><span style="font-weight: 400;">As with Click Heatmaps, collected data is viewable under Analytics &gt; Page views. You may change the heatmap type on the top bar once a view is open.</span></p><div class="img-container"><img src="https://count.ly/images/guide/5bc44bc-topbar.png"></div><h2 id="h_01HBKRRR1PTJC22JECK77HMWXK">Track link clicks</h2><p><span style="font-weight: 400;">This method will track clicks to specific links and will report custom events with the </span><strong>linkClick</strong><span style="font-weight: 400;"> key as well as the link's text, ID, and URLs as segments.</span></p><p><span style="font-weight: 400;">All links will automatically be tracked by default for the entire page, but you may provide the parent node as a parameter for which to track link clicks.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['track_links']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_links();</code></pre></div>
</div><p><span style="font-weight: 400;">As soon as you include this one-liner coder, you will automatically be able to see the "linkClick" custom event in your dashboard as data flows in with the text, ID, and URLs as segments.</span></p><h2 id="h_01HBKRRR1PAV1M5N46WNPG96XC">Track form submissions</h2><p><span style="font-weight: 400;">This method will automatically track form submissions and collect form data. It will then input values in the form and report them as a Custom Event with the <strong>formSubmit</strong> key.</span></p><p><span style="font-weight: 400;">All forms will automatically be tracked by default for the entire page, but you may provide the parent node as a parameter for which to track forms.</span></p><p><span style="font-weight: 400;">The second parameter controls whether to collect hidden inputs or not. Hidden inputs are not collected by default.</span></p><div class="tabs">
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
</div><h2 id="h_01HBKRRR1PMMWA71B8BEE4DKWT">Report conversion</h2><p><span style="font-weight: 400;">When using Countly attribution analytics, you may also report conversions to the Countly server, e.g. when a visitor purchases an item or registers on your site.</span></p><p><span style="font-weight: 400;">If a user visits your website through the Countly campaign link, the campaign information will be automatically stored by default for this user and used when reporting conversion. </span><span style="font-weight: 400;">If conversion has not yet been reported, the campaign information will be overwritten when that user visits through another campaign link. When you report the conversion, it would report the latest campaign user used to access your website.</span></p><p><span style="font-weight: 400;">However, you may also overwrite that data and provide any specific campaign ID for which you would like to report conversion.</span></p><p><span style="font-weight: 400;">Conversion will not be reported if there is no stored campaign data and you have yet to provide a campaign ID.</span></p><p><span style="font-weight: 400;">Note: Conversion for each user may only be reported once, all other conversions will be ignored for that same user.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">//user stored conversion data
Countly.q.push(['report_conversion']);

//or provide campaign id yourself
Countly.q.push(['report_conversion', "MyCampaignID"]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">//user stored conversion data
Countly.report_conversion();

//or provide campaign id yourself
Countly.report_conversion("MyCampaignID");</code></pre></div>
</div><h2 id="h_01HBKRRR1PS7D4X9Z8DBN7FBCH">Report feedback</h2><p>In case you don't want to use Countly provided feedback and rating UI, you may use your own UI and simply report collected data to Countly.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">//user feedback
Countly.q.push(['report_feedback', {
    widget_id:"1234567890",
    contactMe: true,
    rating: 5,
    email: "user@domain.com",
    comment: "Very good"
}]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">//user feedback
Countly.report_feedback({
    widget_id:"1234567890",
    contactMe: true,
    rating: 5,
    email: "user@domain.com",
    comment: "Very good"
});</code></pre></div>
</div><h2 id="h_01HBKRRR1PED4329YHX0KN0Z6S">Report device orientation</h2><p>By default, Countly reports the device orientation once a session starts, and at any time the orientation changes. In case you need to force reporting orientation, you may call the following method.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">//user stored conversion data
Countly.q.push(['report_orientation', "portrait"]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">//user stored conversion data
Countly.report_orientatio("portrait");</code></pre></div>
</div><h2 id="h_01HBKRRR1PWGJ11CKVX6H5W9ZJ">Opt in / Opt out</h2><p><span style="font-weight: 400;">The Countly SDK will always be opt in by default, but you may easily disable all tracking by selecting the <strong>opt_out</strong> method. It will also persistently save settings and prevent tracking after page reloads. Select <strong>opt_in</strong> to resume tracking.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">//to stop tracking user data call
Countly.q.push(['opt_out']);

//to resume tracking user data call
Countly.q.push(['opt_in']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">//to stop tracking user data call
Countly.opt_out();

//to resume tracking user data call
Countly.opt_in();</code></pre></div>
</div><p><span style="font-weight: 400;">Disabling tracking for specific users is more than sufficient for most cases. However, should you desire more granular feature controls, checkout the </span><a href="https://support.count.ly/hc/en-us/articles/360037441932-Web-analytics-JavaScript-#section-gdpr-consent-management"><span style="font-weight: 400;">GDPR section</span></a><span style="font-weight: 400;">.</span></p><div class="callout callout--info">
<h3 class="callout__title" id="h_01HBKRRR1PQP1SY1B7PW8K9JNX">Opt out by default</h3>
<p>If you would like to have opt out selected by default, combine these methods with the initial setting <strong>ignore_visitor</strong> on the Countly init object.</p>
</div><h1 id="h_01HBKRRR1PEY1YAXMBT202TZPP">Automatically fill user data</h1><p><span style="font-weight: 400;">In most cases, you won’t know anything about your users, yet you will still want to try to collect any data possible. We provide 2 helper methods for this exact reason.</span></p><h2 id="h_01HBKRRR1P2NA965CR63GDZ99Z">Collect user data from filled forms</h2><p><span style="font-weight: 400;">This method will look into the forms filled out by your users and will try to gather data, such as names, email addresses, usernames, etc.</span><br><span style="font-weight: 400;">All forms will automatically be checked, but you have the option to provide a form element if you would like to collect data only from a specific form, or select a method multiple times for different forms. Also, if you are already providing data for users, then you would not want to overwrite it. You may set the third parameter as true to indicate that data found should be stored in custom properties.</span></p><div class="tabs">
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
</div><p><span style="font-weight: 400;">Passwords and other sensitive data will be omitted, however, if you would explicitly like to exclude some form input from being processed, just add the css class <strong>cly_user_ignore</strong> to that element. Oppositely, you may need to specify data from this input to be collected as the provided key by adding the prefixed css class <strong>cly_user_key</strong>. Therefore, if you would like to store data as a name, you should specify the <strong>cly_user_name</strong> css class.</span></p><pre class="wysiwyg-code-block"><code class="language-xml">&lt;form method='post' name='test_form'&gt;
  &lt;!-- data will be checked in this input --&gt;
&lt;p&gt;&lt;input type="text" name="e" value="myemail@mydomain.com"&gt;&lt;/p&gt;

&lt;!-- ignore this input --&gt;
&lt;p&gt;&lt;input type="text" name="e" value="notmyemail@notmydomain.com" class="cly_user_ignore"&gt;&lt;/p&gt;

&lt;!-- get customfield by class --&gt;
&lt;p&gt;&lt;input type="text" name="custom" id="custom" value="value" class="cly_user_key1"&gt;&lt;/p&gt;

&lt;p&gt;&lt;input id="submit-form" type="submit" value="Submit"&gt;&lt;/p&gt;

&lt;/form&gt;</code></pre><h2 id="h_01HBKRRR1PKZY8YQEKW4RK4DDP">Collect user data from Facebook</h2><p> </p><p><span style="font-weight: 400;">If your website uses the Facebook JavaScript SDK, you may use this helper method to automatically collect user data from their Facebook accounts. Select the method right after Facebook SDK initialization and optionally set the object with custom properties and graph paths for values on where to receive them.</span></p><p><span style="font-weight: 400;">Here is an example how to receive data from Facebook, including locations and time zones as custom properties.</span></p><pre class="wysiwyg-code-block"><code class="language-xml">&lt;script src="https://connect.facebook.net/en_US/all.js"&gt;&lt;/script&gt;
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
&lt;/script&gt;</code></pre><h1 id="h_01HBKRRR1PQD5R67MK0K596YSB">Custom Events</h1><h2 id="h_01HBKRRR1PZ13KNQWF74VFD7TH">Adding an event</h2><p><span style="font-weight: 400;">Custom events are a way to track any custom actions or other data you would like to track from your website. You may also set segments to be able to view a breakdown of the action by providing the segment values.</span></p><div class="callout callout--warning">
<h3 class="callout__title" id="h_01HBKRRR1P31ZQW36MYGQZNG75">Data passed should be in UTF-8</h3>
<p>All data passed to the Countly instance via the SDK or API should be in UTF-8.</p>
</div><p>A custom event consists of a JavaScript object with keys:</p><ul>
<li data-list-item-id="ef9d4575d2f793c055605af2206893cbd">key - the name of the event (mandatory)</li>
<li data-list-item-id="e46be67da261cb2fbcf705c824ead913e">count - number of events (default: 1)</li>
<li data-list-item-id="efd718167f0f63b387a40752df8792e6a">sum - sum to report with the event (optional)</li>
<li data-list-item-id="ec641f2df9c87c965baf429e3c534ed10">dur - duration expressed in seconds, meant for reporting with the event (optional)</li>
<li data-list-item-id="e99770ca8f22fde4ad78326fd4a90e185">segmentation - an object with key/value pairs to report with the event as segments</li>
</ul><p><span style="font-weight: 400;">Here is an example of adding a custom event with all possible properties:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['add_event',{
	"key": "click",
  "count": 1,
  "sum": 1.5,
  "dur": 30,
	"segmentation": {
    "key1": "value1",
    "key2": "value2"
	}
}]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.add_event({
	"key": "click",
  "count": 1,
  "sum": 1.5,
  "dur": 30,
	"segmentation": {
    "key1": "value1",
    "key2": "value2"
	}
});</code></pre></div>
</div><h2 id="h_01HBKRRR1P0ER2B10ZPQM80THE">Timed Events</h2><p><span style="font-weight: 400;">You may report time or duration with every event by providing the <strong>dur</strong> property of the event’s object. However, if you would like, you may also let the Web SDK track the duration of some specific events for you. You may use the <strong>start_event</strong> and <strong>end_event</strong> methods.</span></p><p><span style="font-weight: 400;">Firstly, you may start tracking an event time by providing the name of the event (which later on will be used as the key for the event object).</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['start_event', 'timedEvent']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.start_event("timedEvent")</code></pre></div>
</div><p><span style="font-weight: 400;">Countly will internally mark the start of the event and will wait until you end the event using the <strong>end_event</strong> method, setting up the <strong>dur</strong> property based on how much time has passed since the <strong>start_event</strong> for the same event name was selected.</span></p><div class="tabs">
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
</div><h1 id="h_01HBKRRR1P5BMW857ADVVSRKMV">User Profiles and Custom data</h1><h2 id="h_01HBKRRR1P0VY2FWAY6FNFVXQR">User details</h2><p><span style="font-weight: 400;">If you have any details about the user/visitor, you may provide Countly with that information. This will allow you to track every specific user on the "User Profiles" tab, which is available with </span><a href="http://count.ly/enterprise-edition"><span style="font-weight: 400;">Countly Enterprise</span></a><span style="font-weight: 400;">.</span></p><p><span style="font-weight: 400;">The list of possible parameters you may pass:</span></p><div class="tabs">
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
</div><h2 id="h_01HBKRRR1P1GTDQZBVF379N4FW">Modifying custom data</h2><p><span style="font-weight: 400;">Additionally, you may perform different manipulations on custom data values, such as incrementing the current value on the server or storing an array of values under the same property.</span></p><p><span style="font-weight: 400;">After using modifiers, don't forget to call </span><code><span style="font-weight: 400;">userData.save</span></code><span style="font-weight: 400;"> to send data to server.</span></p><p><span style="font-weight: 400;">The list of available methods may be found below:</span></p><div class="tabs">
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
</div><h1 id="h_01HBKRRR1P05WVTH4B1QX6ZJRP">Tracking Javascript error</h1><p><span style="font-weight: 400;">Countly also provides a way for tracking JavaScript errors on your websites.</span></p><p><span style="font-weight: 400;">Select the following function to automatically capture and report JavaScript errors on your website:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['track_errors'])</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_errors()</code></pre></div>
</div><p><span style="font-weight: 400;">Additionally, you may add more segments or properties/values to track with error reports by providing an object with a key/values to add to the error reports.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['track_errors', {
	"facebook_sdk": "2.3",
	"jquery": "1.8"
}])</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_errors({
	"facebook_sdk": "2.3",
	"jquery": "1.8"
})</code></pre></div>
</div><p><span style="font-weight: 400;">Apart from automatically reporting unhandled errors, you may also report handled exceptions to the server, so you may figure out how to handle them later on (or if you even need to figure out how to handle them later on). Optionally, you may once again provide the custom segments to be used in the report (or use the ones provided with the <strong>track_error</strong> method as default ones).</span></p><p><strong>Countly.log_error (error, segments):</strong></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">try{
	//do something here
}
catch(ex){
	//report error to Countly
  Countly.q.push(['log_error', ex]);
}</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">try{
	//do something here
}
catch(ex){
	//report error to Countly
  Countly.log_error(ex);
}</code></pre></div>
</div><p><span style="font-weight: 400;">To better understand what your users did prior to receiving an error, you may leave breadcrumbs throughout the code on different user actions. These breadcrumbs will then be combined in a single log and reported to the server as well.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['add_log', "user clicked button a"]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.add_log("user clicked button a");</code></pre></div>
</div><h1 id="h_01HBKRRR1PNEX97S7NZ5JMQ77C">Changing Device ID</h1><p><span style="font-weight: 400;">In some cases, you may want to change the ID of the user/device that you provided or Countly automatically generated, e.g. when a user was changed.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['change_id', "myNewId"]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.change_id("myNewId");</code></pre></div>
</div><p><span style="font-weight: 400;">In some cases, you may also need to change a user's device ID in a way so that that server will merge the data of both user IDs (both the new and existing ID you provided) on the server, e.g. when a user used the website without authenticating and recorded some data and then authenticated, and you would like to change the ID to your internal ID of this user to keep tracking it across multiple devices.</span></p><p><span style="font-weight: 400;">This call will merge any data recorded for the current ID and save it as a user with a newly provided ID.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['change_id', "myNewId", true]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.change_id("myNewId", true);</code></pre></div>
</div><h1 id="h_01HBKRRR1PV287HT4DDS6016JP">GDPR Consent management</h1><p><span style="font-weight: 400;">In most cases, the </span><strong>opt_out</strong><span style="font-weight: 400;"> and </span><strong>opt_in</strong><span style="font-weight: 400;"> methods are enough to disable the tracking of specific users, such as testers. However, in some cases, you may require a more granular approach.</span></p><p><span style="font-weight: 400;">This section will tell you how to set up GDPR compliant consent management with the Countly Web SDK.</span></p><h2 id="h_01HBKRRR1P1WX7JJR1PXPA0RYJ">Disable tracking until given consent</h2><p><span style="font-weight: 400;">To disable tracking until consent is given for a specific feature, all you need to do is pass true as the </span><strong>require_consent</strong><span style="font-weight: 400;"> config before or during your selection of the Countly </span><strong>init</strong><span style="font-weight: 400;"> method.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">//before loading Countly script
Countly.require_consent = true;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
    debug:false,
    app_key:"YOUR_APP_KEY",
    device_id:"1234-1234-1234-1234",
    url: "https://try.count.ly",
    app_version: "1.2",
    country_code: "LV",
    city: "Riga",
    ip_address: "83.140.15.1",
    require_consent: true //this will make require consent before tracking
});</code></pre></div>
</div><p><span style="font-weight: 400;">Next, you may select all the </span><a href="https://support.count.ly/hc/en-us/articles/360037441932-Web-analytics-JavaScript-#helper-methods" target="_self"><span style="font-weight: 400;">helper methods</span></a><span style="font-weight: 400;"> you will be using. They won't be tracking or sending anything to the server until consent is given.</span></p><h2 id="h_01HBKRRR1QQ97SK307BK59V7JV">Features for consent</h2><p><span style="font-weight: 400;">The SDK provides different features for consent. You may check all the supported features for the current SDK by checking the </span><strong>Countly.features</strong><span style="font-weight: 400;"> property. Here is a list containing all the properties with ex</span>planations:</p><ul>
<li data-list-item-id="e3030d280c6198025b3553cd86ac16f21"><span style="font-weight: 400;">sessions - tracks when, how often, and how long users use your website</span></li>
<li data-list-item-id="e51ccab4cebf57cb1661aee1f3e8c798c"><span style="font-weight: 400;">events - allows your custom events to be sent to the server</span></li>
<li data-list-item-id="e96ea934899705131e3ad3d372ef6182a"><span style="font-weight: 400;">views - allows for the views/pages accessed by a user to be tracked</span></li>
<li data-list-item-id="ebb008c0e158d57f43df83192b025efcf"><span style="font-weight: 400;">scrolls - allows a user’s scrolls to be tracked on the heatmap</span></li>
<li data-list-item-id="e394143d0bba05efec00d642fd48b076e"><span style="font-weight: 400;">clicks - allows a user’s clicks and link clicks to be tracked on the heatmap</span></li>
<li data-list-item-id="ea5dcae16633cf1fd3b8f4b6c378be219"><span style="font-weight: 400;">forms - allows a user’s form submissions to be tracked</span></li>
<li data-list-item-id="ee75d16b50d0d1e6f8bf383080a928359"><span style="font-weight: 400;">crashes - allows JavaScript errors to be tracked</span></li>
<li data-list-item-id="e5721510f750e807bc044673d8731c2d0"><span style="font-weight: 400;">attribution - allows the campaign from which a user came to be tracked</span></li>
<li data-list-item-id="e35ba01951480d05755cb039a0e0702f1"><span style="font-weight: 400;">users - allows user information, including custom properties, to be collected/provided</span></li>
<li data-list-item-id="e8297fd483924f037f7d6d45a0900d122"><span style="font-weight: 400;">star rating - allows users to rate the site and leave feedback</span></li>
<li data-list-item-id="e7d074aebbc5378f56ad5632b7dcf8b54"><span style="font-weight: 400;">location - allows a user’s location (country, city area) to be recorded</span></li>
</ul><p><span style="font-weight: 400;">This is the most granular level with control features for which consent may be given. However, depending on your website and use case, you may also want to combine some of the features into one using the <strong>group_features</strong> method.</span></p><div class="tabs">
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
  all:["sessions","events","views","scrolls","clicks","forms","crashes","attribution","users"]
});
//After this call Countly.add_consent("all") to allow all features</code></pre></div>
</div><h2 id="h_01HBKRRR1QTYQNDXRAFGVNRKXA">Managing consent</h2><p><span style="font-weight: 400;">Upon a visitor’s arrival to your website, you should check if you already have consent from this visitor. If not, you should present them with a popup explaining what will be tracked and allow them to consent to tracking. When a user selects the consent preferences, you should persistently store it, and on each Countly load, let Countly know for which features the user gave consent by calling the <strong>Countly.add_consent</strong> method and passing one or multiple features (as an array). For example, you should also allow the user to change their mind regarding separate settings screens and when changes are going to be made there.</span> <span style="font-weight: 400;">Respectively call the <strong>Countly.add_consent</strong> or <strong>Countly.remove_consent</strong> methods to allow Countly to track specific features or disable tracking for them.</span></p><p><span style="font-weight: 400;">Here is a high-level example of how it could look:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">&lt;script type='text/javascript'&gt;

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

//require consent before tracking anything
Countly.require_consent = true; //this true means consent is required

//(optionally) provide custom feature tree if needed
Countly.q.push(['group_features', {
    activity:["sessions","events","views"],
    interaction:["scrolls","clicks","forms"]
}]);

//we can call all the helper methods we want, they won't record until consent is provided for specific features
Countly.q.push(['track_sessions']);
Countly.q.push(['track_pageview']);
Countly.q.push(['track_clicks']);
Countly.q.push(['track_links']);
Countly.q.push(['track_forms']);
Countly.q.push(['track_errors', {jquery:"1.10", jqueryui:"1.10"}]);

//Consent Management logic should be implemented and controlled by developer
//this is just a simply example of what logic it could have
if (typeof(localStorage) !== "undefined") {
    var consents = localStorage.getItem("consents");
    //checking if user already provided consent
    if(consents){
        //we already have array with consents from previous visit, let's just pass them to Countly
        Countly.q.push(['add_consent', JSON.parse(consents)]);
    }
    else{
        //user have not yet provided us a consent
        //we need to display popup and ask user to give consent for specific features we want to track
        //once we get response, we should store them like this
        //example response
        var response = ["activity", "interaction", "crashes"];
        Countly.q.push(['add_consent', response]);
        localStorage.setItem("consents", JSON.stringify(response));
    }
} else {
    // Sorry! No Web Storage support..
    // we can fallback to cookie
}

// Load countly script asynchronously
(function() {
	var cly = document.createElement('script'); cly.type = 'text/javascript';
	cly.async = true;
	// Enter url of script here (see below for other option)
	cly.src = 'https://cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.min.js';
	cly.onload = function(){Countly.init()};
	var s = document.getElementsByTagName('script')[0]; s.parentNode.insertBefore(cly, s);
})();
&lt;/script&gt;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-xml">&lt;!--Countly script--&gt;
&lt;script type='text/javascript' src='../lib/countly.js'&gt;&lt;/script&gt;
&lt;script type='text/javascript'&gt;

//initializing countly with params and passing require_consent config as true
Countly.init({
	app_key: "YOUR_APP_KEY",
	url: "https://try.count.ly", //your server goes here
	debug:true,
  require_consent: true //this true means consent is required
});

//(optionally) provide custom feature tree if needed
Countly.group_features({
    activity:["sessions","events","views"],
    interaction:["scrolls","clicks","forms"]
});

//we can call all the helper methods we want, they won't record until consent is provided for specific features
Countly.track_sessions();
Countly.track_pageview();
Countly.track_clicks();
Countly.track_links();
Countly.track_forms();
Countly.track_errors({jquery:"1.10", jqueryui:"1.10"});

//Consent Management logic should be implemented and controled by developer
//this is just a simply example of what logic it could have
if (typeof(localStorage) !== "undefined") {
    var consents = localStorage.getItem("consents");
    //checking if user already provided consent
    if(consents){
        //we already have array with consents from previous visit, let's just pass them to Countly
        Countly.add_consent(JSON.parse(consents));
    }
    else{
        //user have not yet provided us a consent
        //we need to display popup and ask user to give consent for specific features we want to track
        //once we get response, we should store them like this
        //example response
        var response = ["activity", "interaction", "crashes"];
        Countly.add_consent(response);
        localStorage.setItem("consents", JSON.stringify(response));
    }
} else {
    // Sorry! No Web Storage support..
    // we can fallback to cookie
}</code></pre></div>
</div><h1 id="h_01HBKRRR1QXE50XF5DK83SM0VE">Remote configuration</h1><p><span style="font-weight: 400;">Remote configuration functionality is disabled by default and needs to be explicitly enabled.</span></p><p><span style="font-weight: 400;">When remote configuration is enabled, the SDK will only try to fetch it once upon SDK initialization and will receive the initially remote configuration and persistently store it.</span></p><p><span style="font-weight: 400;">In the event of one of the following sessions, assuming it would not be possible to load the remote configuration from storage, you will receive an error object in the callback, but you will still have the stored values of the cached remote configuration object.</span></p><h2 id="h_01HBKRRR1Q1EFJA0C700JGDAG7">Enabling Remote configuration</h2><p><span style="font-weight: 400;">You may enable remote configuration by providing the </span><em><span style="font-weight: 400;">remote_config</span></em><span style="font-weight: 400;"> setting when initializing the SDK.</span></p><p><span style="font-weight: 400;">If you provide a callback, it will be called when remote configuration is initially loaded and reloaded if you change the device_id.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">//to enable remote configuration

//before loading Countly script
Countly.remote_config = true;

//or provide a callback to be notified when configs are loaded
Countly.remote_config = function(err, remoteConfigs){
    if (!err) {
        //we have our remoteConfigs here
        console.log(remoteConfigs);
    }
};</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">//to enable remote configuration
Countly.init({
    debug:false,
    app_key:"YOUR_APP_KEY",
    device_id:"1234-1234-1234-1234",
    url: "https://try.count.ly",
    remote_config: true //this will enable loading remote configuration
});


//or provide a callback to be notified when configs are loaded
Countly.init({
    debug:false,
    app_key:"YOUR_APP_KEY",
    device_id:"1234-1234-1234-1234",
    url: "https://try.count.ly",
    remote_config: function(err, remoteConfigs){
        if (!err) {
            //we have our remoteConfigs here
            console.log(remoteConfigs);
        }
    }
});</code></pre></div>
</div><h2 id="h_01HBKRRR1QBZ2QT5B8H0WGN1AX">Receiving configuration values<span style="font-weight: 400;">                                                </span>
</h2><p><span style="font-weight: 400;">You receive the initially loaded remote configuration values in the provided callback, but if you need to get an updated version afterward, you can manually reload it.                                                      </span></p><p><span style="font-weight: 400;">You may call </span><em><span style="font-weight: 400;">get_remote_config</span></em><span style="font-weight: 400;"> each time you would like to receive the remote config object of a value for a specific key.</span></p><p><span style="font-weight: 400;">This method should be called once the remote configurations have been successfully loaded, or it will simply return an empty object or undefined values.</span></p><pre class="wysiwyg-code-block"><code class="language-javascript">//get whole remote config object
var remoteConfig = Countly.get_remote_config();

//or get value for specific key like 'test'
var test = Countly.get_remote_config("test");</code></pre><h2 id="h_01HBKRRR1QXTA66DH47RZKKJ3S">Reloading configuration values</h2><p><span style="font-weight: 400;">Should you need to reload the remote config in order to receive the latest value, call the </span><em><span style="font-weight: 400;">fetch_remote_config</span></em><span style="font-weight: 400;"> method.</span></p><p><span style="font-weight: 400;">By using this method, you may reload the entire object or simply reload some specific keys or omit some specific keys in order to decrease the amount of data transfer needed, assuming the values for some of the keys are large.</span></p><pre class="wysiwyg-code-block"><code class="language-javascript">//reload whole configuration object
Countly.fetch_remote_config(function(err, remoteConfigs){
    if (!err) {
        console.log(remoteConfigs);
    }
});


//reload specific keys only, as `key1` and `key2`
Countly.fetch_remote_config(["key1","key2"], function(err, remoteConfigs){
    if (!err) {
        console.log(remoteConfigs);
    }
});

//reload all key values except specific keys, as `key1` and `key2
Countly.fetch_remote_config(null, ["key1","key2"], function(err, remoteConfigs){
    if (!err) {
        console.log(remoteConfigs);
    }
});</code></pre><h1 id="h_01HBKRRR1Q47SGCC57QFECXB9Y">Performance monitoring</h1><p>There are 2 ways to report performance traces. One way is to construct and report them manually. The other is using a plugin that will use boomerang.js to collect data and report it as a performance trace.</p><p>To manually report trace you need to construct the trace and call a method like this:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">//report custom trace
Countly.q.push(["report_trace",{
    type: "device", //device or network
    name: "test call", //use name to identify trace and group them by
    stz: 1234567890123, //start timestamp in miliseconds
    etz: 1234567890123, //end timestamp in miliseconds
    app_metrics: {
        duration: 1000 //duration of trace
    }
}]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">//report custom trace
Countly.report_trace({
    type: "device", //device or network
    name: "test call", //use name to identify trace and group them by
    stz: 1234567890123, //start timestamp in miliseconds
    etz: 1234567890123, //end timestamp in miliseconds
    app_metrics: {
        duration: 1000 //duration of trace
    }
});</code></pre></div>
</div><p>To automatically report traces you will need to include 2 additional files in your project:</p><pre class="wysiwyg-code-block"><code class="language-xml">&lt;script type='text/javascript' src='../plugin/boomerang/countly_boomerang.js'&gt;&lt;/script&gt;
&lt;script type='text/javascript' src="../plugin/boomerang/boomerang.min.js"&gt;&lt;/script&gt;</code></pre><p>After that, you may call a method to start reporting loading and network traces automatically. This method accepts boomerang initialization config (<a href="http://akamai.github.io/boomerang/BOOMR.html" target="_blank" rel="noopener noreferrer">more information on boomerang.js</a>) as a parameter, so if you are familiar with it, you can modify it on your own. In case you are not, you may follow this pattern:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">//automatically report traces
Countly.q.push(["track_performance", {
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
}]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">//automatically report traces
Countly.track_performance({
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
});</code></pre></div>
</div><h1 id="h_01HBKRRR1Q0NX12ZNE1BPJ9CPA">Tracking a session manually</h1><h2 id="h_01HBKRRR1QBX37CTXRF5MHWDNQ">Beginning a session</h2><p><span style="font-weight: 400;">This method would allow you to control sessions manually. Only use this method if you aren’t planning on calling the track_sessions method and set the </span><em><span style="font-weight: 400;">use_session_cookie</span></em><span style="font-weight: 400;"> setting to false for more granular control of the session.</span></p><p><span style="font-weight: 400;">If <strong>noHeartBeat</strong> is true, then the Countly Web SDK will not automatically extend the session, meaning you would be the one to do it automatically.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['begin_session']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.begin_session(noHeartBeat);</code></pre></div>
</div><h2 id="h_01HBKRRR1Q2WSXX12546A25W7C">Extending a session</h2><p><span style="font-weight: 400;">The Countly SDK will extend the session itself by default (if <strong>noHeartBeat</strong> was provided in the <strong>begin_session</strong>), but if you have not selected this option, you may then extend it using this method and provide the seconds since the last <strong>begin_session</strong> or <strong>session_duration</strong> call.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['session_duration', sec]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.session_duration(sec)</code></pre></div>
</div><h2 id="h_01HBKRRR1QKJT6NFJWAZF1CNKV">Ending a session</h2><p><span style="font-weight: 400;">When a visitor is leaving your app or website, you should end their session with this method or by optionally providing the amount of seconds since the last <strong>begin session</strong> or <strong>session_duration</strong> calls, which ever came last.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['end_session']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.end_session(sec)</code></pre></div>
</div><h1 id="h_01HBKRRR1Q66HJG2RBEEZ1RQBT">Offline mode</h1><p><span style="font-weight: 400;">Some cases do exist when you would like the SDK to collect data but not send it to the server until a certain point. Additionally, this mode allows you to delay providing the device_id property until a later time.</span></p><p><span style="font-weight: 400;">E.g. if you would like to track your users with a custom device_id, such as with your internal customer ID, and you may only receive that value as soon as the user logs in. Yet, you would also like to track what the user did before logging in.</span></p><p><span style="font-weight: 400;">Using offline mode within this context allows you to omit the user merging and server overhead that comes with it, including any possibly skewed aggregation data.</span></p><p><span style="font-weight: 400;">To launch the SDK in offline mode, simply provide the offline_mode config value as true. At this point you may omit providing the device_id value if you would like.</span></p><div class="tabs">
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
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-java">Countly.disable_offline_mode(device_id);</code></pre></div>
</div><h1 id="h_01HBKRRR1QDESBGW7FEG39ZSFD">Multiple trackers on the same domain</h1><p><span style="font-weight: 400;">Sometimes you would like to track different parts of the same domain/website as separate applications.</span></p><p><span style="font-weight: 400;">If you just instantiate the Countly SDK in both places, but with different app IDs, then both of their continuous storages will clash storing information for both apps. There are times when this is exactly what you would like to have happen. Generally, it’s function will share a device_id, and although they might be storing requests together, each will be sent to a different app on the same server.</span></p><p><span style="font-weight: 400;">However, there are situations where you would like to keep them completely separate. To do so you will need to provide a namespace for the different trackers to keep their local storages from clashing.</span></p><p><span style="font-weight: 400;">Simply providing a <strong>namespace </strong>as the init option will suffice.</span></p><div class="tabs">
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
</div><h1 id="h_01HBKRRR1Q1ZVJY0KQ92Z38ES9">Cross website/domain tracking</h1><p><span style="font-weight: 400;">You will need to use the same device_id value on the same user in both places to track the same user across different websites or domains.</span></p><p><span style="font-weight: 400;">This may be achieved by passing the device ID as a URL parameter when transferring a user from one website/domain to the other.</span></p><p><span style="font-weight: 400;"><strong>Simply take the device ID value from Countly.device_id and pass it as a URL parameter named cly_device_id as follows: </strong></span><a href="http://newdomain.com/?cly_device_id=your-user-device-id"><span style="font-weight: 400;"><strong>http://newdomain.com/?cly_device_id=your-user-device-id.</strong></span></a></p><h1 id="h_01HBKRRR1QESDT8CN9WK091A2W">Using the Web SDK in Webview</h1><p><span style="font-weight: 400;">If you are going to use the Web SDK in the Webview of your app, there are prerequisites that must be checked to ensure it is fully functioning. There are no known iOS issues at this moment, but some specific settings need to be enabled for Android.</span></p><p><span style="font-weight: 400;">Ensure JavaScript has been enabled for your Webview</span></p><pre class="wysiwyg-code-block"><code class="language-java">myWebView.getSettings().setJavaScriptEnabled(true);
</code></pre><p><span style="font-weight: 400;">Ensure local storage has been enabled</span></p><pre class="wysiwyg-code-block"><code class="language-java">//change the path to where you want to store local storage data
myWebView.getSettings().setDomStorageEnabled(true);
myWebView.getSettings().setDatabaseEnabled(true);
if (Build.VERSION.SDK_INT &lt; Build.VERSION_CODES.KITKAT) {
    myWebView.getSettings().setDatabasePath("/data/data/" + myWebView.getContext().getPackageName() + "/databases/");
}</code></pre><p><span style="font-weight: 400;">If you would like to use Countly both in the native app and Webview, then you would maybe also like to match the device_id between them, so the transitions may be seamless and you may continue to track events and data from both for the same user.</span></p><p><span style="font-weight: 400;">In this case, there are a couple things you should do:</span></p><ol>
<li data-list-item-id="e2dbf92ea4a5bfaa77d02dfc3b9713d01"><span style="font-weight: 400;">Defer initializing Countly by putting the initialization code in some function.</span></li>
<li data-list-item-id="e4159e1536adaa72b2448a2cf41a41729"><span style="font-weight: 400;">Do not track sessions in Webview as they are already tracked by the native app.</span></li>
<li data-list-item-id="e1fba0973f4583d1ef0ba036d04d82d7f"><span style="font-weight: 400;">Pass the device_id to Webview and run the initialization function once Webview has loaded.</span></li>
</ol><pre class="wysiwyg-code-block"><code class="language-xml">&lt;!--Countly script in webview--&gt;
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
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-java">myWebView.loadUrl("javascript:InitializeCountly('"+device_id+"');");</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-objectivec">#import "CountlyDeviceInfo.h"

NSString *js = [NSString stringWithFormat: @"InitializeCountly('%@');", CountlyDeviceInfo.sharedInstance.deviceID];
[myWebView stringByEvaluatingJavaScriptFromString:js];</code></pre></div>
</div><h1 id="h_01HBKRRR1QSDCDKW4DSEDXB61Y">Tracking users with Javascript disabled</h1><p><span style="font-weight: 400;">In some cases, a user might have JavaScript disabled, meaning normal ways of tracking those users will prove ineffective. In such a case, you may use the transparent 1px x 1px image hosted on your Countly server as reporting the URL and report all the same </span><a href="https://api.count.ly/api/core/bulk/ingestion"><span style="font-weight: 400;">parameters as all the SDKs have been described here</span></a><span style="font-weight: 400;">.</span></p><p><span style="font-weight: 400;">Assuming your Countly is hosted at domain.com and the app_key is "12345", the default setup should look like this:</span></p><pre class="wysiwyg-code-block"><code class="language-xml">&lt;noscript&gt;&lt;img src='http://domain.com/pixel.png?app_key=12345&amp;begin_session=1'/&gt;&lt;/noscript&gt;</code></pre><p><span style="font-weight: 400;">Simply place it anywhere in your HTML code and it should only work if JavaScript is disabled, which means SDK tracking won't work.</span></p><p><span style="font-weight: 400;">This would then track how many total sessions there are in where users have JavaScript disabled. The server will attach the device_id as a no_js by default and add the user profile name as ‘No JS’, so you may easier identify how many users without JavaScript you have.</span></p><p><span style="font-weight: 400;">However, as mentioned before, this accepts any parameters as a normal SDK endpoint does. Thus, if you dynamically generate data via the server, you may also dynamically generate this URL to provide information that you have about the user. That might be the device_id parameter (for identification), OS, OS version, and any other metrics or information you have, as for example</span></p><pre class="wysiwyg-code-block"><code class="language-xml">&lt;noscript&gt;&lt;img src='http://domain.com/pixel.png?app_key=12345&amp;device_id=test@test.com&amp;begin_session=1&amp;metrics={"_os":"Android", "_os_version":"4.1"}'/&gt;&lt;/noscript&gt;</code></pre><h1 id="h_01HBKRRR1Q25G5E3HAZSZ1XX6D">Tracked cookie list and explanations</h1><p>By default, Countly Web SDK uses local storage to keep information between page views, but if local storage is not available, Web SDK will try to fallback to cookies.</p><ul>
<li data-list-item-id="e228f3f1f3478b77c55295f2e38c3c6e1">
<strong>cly_queue</strong> - a queue of requests that will be made to the server and acknowledged</li>
<li data-list-item-id="e7ef25558cd2054513fa16f94ac1e0a17">
<strong>cly_event</strong> - a queue of events reported by SDK</li>
<li data-list-item-id="e6c60cca3489c40ef93574a9d99acdccd">
<strong>cly_remote_configs</strong> - cached remote config from server</li>
<li data-list-item-id="e054ac805fe8bade8565f565f4db849fa">
<strong>cly_ignore</strong> - ignore the user and do not track anything if this is set to true</li>
<li data-list-item-id="eb5885d5ed0a48ce5497b44066b871f58">
<strong>cly_id</strong> - current user's device id</li>
<li data-list-item-id="e9955e6bf9e4f66d36a3cc2c248353437">
<strong>cly_cmp_id</strong> - last campaign id user came from</li>
<li data-list-item-id="ee6051321a7e4e71d8993a06a76b8b438">
<strong>cly_cmp_uid</strong> - user identifier for last campaign</li>
<li data-list-item-id="e99861045440bb6c115b8fc928f53bfd7">
<strong>cly_session</strong> - timestamp when the last session started so we would not call begin_session on each page load</li>
<li data-list-item-id="ebd0c5f8956f7a308801d6e14a02f14f7">
<strong>cly_token</strong> - token passed for retrieving heat map data from the server</li>
<li data-list-item-id="ee3b6735c9192e39c13fb5567d9b3ffbc">
<strong>cly_old_token</strong> - to detect token expiration and reset for action map data</li>
</ul>