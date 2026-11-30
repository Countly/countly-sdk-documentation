---
title: "Web analytics (JavaScript) (23.2.X)"
id: 21184260797721
url: https://support.countly.com/hc/en-us/articles/21184260797721-Web-analytics-JavaScript-23-2-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:44Z
---

<p><span style="font-weight: 400;">This documentation shows how to install the Countly JS tracker and use Countly to track your web page in detail. It applies to the SDK version 23.02.X.</span></p><style>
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
  </style><div class="callout callout--info"><p>Click <a href="https://support.count.ly/hc/en-us/articles/360037236571-Downloading-and-Installing-SDKs#web-sdk" target="_self" rel="undefined">here, </a>to access the documentation for older SDK versions.</p></div><p>Countly can run with all browsers that supports ECMAScript 5. Minimum versions of major internet browsers that fully support ES5 are:</p><figure class="wysiwyg-table" style="width: 100%;"><table class="browser-table table--color-header table--bordered wysiwyg-table-resized">
<colgroup>
<col style="width: 4.05%;">
<col style="width: 7.06%;">
<col style="width: 9.05%;">
<col style="width: 12.78%;">
<col style="width: 8.19%;">
<col style="width: 13.34%;">
<col style="width: 8.18%;">
<col style="width: 10.47%;">
<col style="width: 9.75%;">
<col style="width: 17.13%;">
</colgroup>
<thead><tr>
<th>IE</th>
<th>Edge</th>
<th>Firefox</th>
<th>Firefox (Android)</th>
<th>Opera</th>
<th>Opera (Mobile)</th>
<th>Safari</th>
<th>Safari (iOS)</th>
<th>Chrome</th>
<th>Chrome (Android)</th>
</tr></thead>
<tbody><tr>
<td>10</td>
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
</table></figure><p>If you want to get the Countly Web SDK codebase locally you can go to the github repo <a href="https://github.com/Countly/countly-sdk-web">here</a> and download it inside your project folder by executing the lines:</p><pre class="wysiwyg-code-block"><code class="language-javascript">git clone https://github.com/Countly/countly-sdk-web.git</code></pre><p>Additionally to see example integrations of Countly Web SDK within some popular front-end frameworks, you can reach our AngularJS and ReactJS examples from <a href="https://github.com/Countly/countly-sdk-web/tree/master/examples/Angular">here</a> and <a href="https://github.com/Countly/countly-sdk-web/tree/master/examples/react">here</a> respectively.</p><h1 id="h_01HBKQE8YJ1N1XPR4V2ZHMMJHW">Adding the SDK to the Project</h1><p><span style="font-weight: 400;">To track your web server pages, you will need the Countly JavaScript tracking library. This library comes ready &amp; automatically hosted on your Countly server (at </span><a href="http://yourdomain.com/sdk/web/countly.min.js)"><span style="font-weight: 400;">http://yourdomain.com/sdk/web/countly.min.js)</span></a><span style="font-weight: 400;"> and can be updated via the command line. This library also works well with mobile applications that consist of HTML5 views.</span></p><p><span style="font-weight: 400;">Optionally, you may also use package managers to gain access to the library (however, you should not have to as it already comes ready):</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">npm</span> <span class="tabs-link">yarn</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-shell">npm install countly-sdk-web</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-shell">yarn add countly-sdk-web</code></pre></div>
</div><p><span style="font-weight: 400;">Before we begin, the following information is meant for those who have examined our mobile SDKs - we can tell that events or tags that are used in mobile SDKs are quite similar to those we use in JavaScript code. For example, it's possible to modify custom property values of user details with modification commands, such as inc, mul, max, or min. Likewise, any event can be easily sent with segmentation.</span></p><h1 id="h_01HBKQE8YJBPKKGJ5TEKYPY26C">SDK Integration</h1><h2 id="h_01HBKQE8YJB5E572XY85WKYAY5">Minimal Setup</h2><p><span style="font-weight: 400;">You may use the Countly Web SDK asynchronously without blocking content loading. This would also allow to use Countly while the Countly script has not yet been loaded. This can be done by pushing function calls into the </span><strong>Countly.q</strong><span style="font-weight: 400;"> queue.</span></p><p><span style="font-weight: 400;">Inserting asynchronous code before closing the head tag is suggested, while Synchronous code should be added towards the bottom of the page before closing the head tag.</span></p><p>Here you would also need to provide your application key and server URL. Please check <a href="https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#acquiring-your-application-key-and-server-url">here</a> for more information on how to acquire your application key (APP_KEY) and server URL.</p><p>If you are planning to use Application Performance Monitoring (APM), you would need to follow additional steps. For more information on APM and its integration, please check <a href="https://support.count.ly/hc/en-us/articles/360037441932-Web-analytics-JavaScript-#application-performance-monitoring">here</a>.</p><p><span style="font-weight: 400;">An example setup would look like this:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-xml">&lt;script type='text/javascript'&gt;

// Some default pre init
var Countly = Countly || {};
Countly.q = Countly.q || [];

// Provide your app key that you retrieved from Countly dashboard
Countly.app_key = "YOUR_APP_KEY";

// Provide your server IP or name.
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

// Uncomment the following line to track web scroll maps (Countly Enterprise)
// Countly.q.push(['track_scrolls']);

// Load Countly script asynchronously
(function() {
var cly = document.createElement('script'); cly.type = 'text/javascript';
cly.async = true;
// Enter URL of script here (see below for other option)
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

// Provide your server IP or name.
// If you use your own server, make sure you have https enabled if you use
// https below.
 url: "http://yourdomain.com"

});
// track sessions automatically
Countly.track_sessions();
// track pageviews automatically
Countly.track_pageview();
&lt;/script&gt;</code></pre></div>
</div><p><span style="font-weight: 400;">In the above-mentioned example, we used JSDelivr to retrieve the Countly JS SDK. Two options available here: using Cloudflare (CDNjs) or JSDelivr (both of which are highly available CDNs). If you would like to use CDNjs, here is the line you should use instead of the one above.</span></p><pre class="wysiwyg-code-block"><code class="language-plaintext">// Note: You should change 19.2.1 below to the version
// of the latest JS SDK to make sure you use the latest version.
// Latest version is here:
// https://github.com/Countly/countly-sdk-web/releases

https://cdnjs.cloudflare.com/ajax/libs/countly-sdk-web/19.2.1/countly.min.js</code></pre><p><span style="font-weight: 400;">As an alternative, you may also use</span><code><span style="font-weight: 400;">/sdk/web/countly.min.js</span></code><span style="font-weight: 400;"> to get this SDK directly from your Countly server.</span></p><p><span style="font-weight: 400;">As the third alternative option, you may download </span><a href="https://github.com/Countly/countly-sdk-web/tree/master/lib"><span style="font-weight: 400;">countly.min.js</span></a><span style="font-weight: 400;"> from our Github repository and upload it to any server from where you would like to host it. You only need to point to this minified JS tracker lib in your small code above. This should ideally be done if none of the above-mentioned methods work in your specific use case.</span></p><p><span style="font-weight: 400;">Then you will be able to make event calls such as:</span></p><div class="tabs">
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
</div><div class="callout callout--info"><p>If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from <a href="https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#how-to-validate-your-countly-integration" target="blank">here</a>.</p></div><h2 id="h_01HBKQE8YJXP5BXT82J19D89JN">SDK Logging</h2><p>The first thing you should do while integrating our SDK is enabling logging. If logging is enabled, then our SDK will print out debug messages about its internal state and encountered problems.</p><p>Set debug option to true at the Countly initialization to enable logging:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-xml">
//during initialization
Countly.debug = true;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-xml">Countly.init({
    debug:true,
    app_key:"YOUR_APP_KEY",
    url: "https://try.count.ly",
});</code></pre></div>
</div><h2 id="h_01HBKQE8YJY11YS9VCWD6FDG7F">Device ID</h2><p>All tracked information is tied to a "device ID". A device ID is a unique identifier for your users. One of the first things you'll need to decide is which device ID generation strategy to use. The easiest method is letting the Countly SDK seamlessly handle the device ID on its own.</p><p>Or you may specify the device ID by yourself if you have one (it has to be unique for each device). It may be an email or some other internal ID used by your other systems:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-xml">//during initialization
    Countly.device_id = "1234-1234-1234-1234";</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-xml">Countly.init({
    device_id: "1234-1234-1234-1234",
    app_key:"YOUR_APP_KEY",
    url: "https://try.count.ly"
});</code></pre></div>
</div><h2 id="h_01HBKQE8YKX8MA8CW5KJMSEQNK">SDK Data Storage</h2><p>Countly Web SDK stores various information like device ID, request queue, session information and more in your device. This helps Countly to provide data consistency and enable convenience methods like offline mode.</p><p>The default storage location of user-specific data, except the session information, is your browser’s local storage. Information stored here is persistent, and as long as it was not erased or overwritten, it will stay on your device indefinitely. However, Countly allows you to change this behavior by selecting persistent cookies as the main storage option or choosing not to store any data at all, depending on your needs. These storage options are mutually exclusive, meaning only one option can be selected at a given time.</p><p>If cookies were selected as the main storage medium, persistent cookies have an expiration date and the information stored in them would be rendered obsolete after a while. In case of the session information, it is stored in session cookies and would expire when the tab or browser is closed. Lastly, if you decide not to store any information, all information will stay in memory and would be gone when the memory is cleared.</p><p>These options can be selected during the initialization:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-xml">//possible options are "localstorage", "cookies" and "none"
Countly.storage = "localstorage";</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-xml">//possible options are "localstorage", "cookies" and "none"
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "https://try.count.ly",
  storage: "localstorage"
});</code></pre></div>
</div><h2 id="h_01HBKQE8YKENXZ2PCXFJBMSWNV">SDK Notes</h2><p><span style="font-weight: 400;">Note that the Countly web SDK automatically captures UTM tags and stores them as user properties together with the corresponding user. This will make users segmentable in all the places around the dashboard, where granular data is used and segmentation capabilities are provided.</span></p><h1 id="h_01HBKQE8YKWS41SJ3TDF0XSFGC">Crash Reporting</h1><p><span style="font-weight: 400;">Countly also provides a way for tracking JavaScript errors on your websites.</span></p><p><span style="font-weight: 400;">Select the following function to automatically capture and report JavaScript errors on your website:</span></p><div class="tabs">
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
</div><p>For fatal errors you can use recordError function which takes three parameters; first, an error object with a stack key that has the error message value, second, a boolean which is false to indicate the fatality of the error and lastly segments object (optional) for custom crash segments for any extra information that you want to deliver with custom key value pairs. You can use this same function for nonfatal errors too by just setting the boolean value to true.</p><p><strong>Countly.recordError(error, nonFatal, segments):</strong></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">
  const error = {stack: 'Your error message here'};
  //report fatal error to Countly
  Countly.q.push(['recordError', error, nonFatal, segments]);
</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">
  const error = {stack: 'Your error message here'};
  //report fatal error to Countly
  Countly.recordError(error, nonFatal, segments);
</code></pre></div>
</div><p><span style="font-weight: 400;">To better understand what your users did prior to receiving an error, you may leave breadcrumbs throughout the code on different user actions. These breadcrumbs will then be combined in a single log and reported to the server as well.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['add_log', "user clicked button a"]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.add_log("user clicked button a");</code></pre></div>
</div><h2 id="h_01HBKQE8YKCF1PCFXAZ9XJD3KN">Symbolication</h2><div class="callout callout--warning"><p>Crash symbolication is available for <a href="https://count.ly/enterprise-edition">Countly Enterprise</a> users.</p></div><p>If the js files you serve are minified, transpiled or otherwise processed from your source files, you can use symbolication. With symbolication, your stacktraces will correctly point to the lines on the source files, which will help your developers debug crashes and errors. Here's an example:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">JS Symbolication input sample</span> <span class="tabs-link">JS Symbolication output sample</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-plaintext">ReferenceError: undefined_function is not defined
    at r (file:///home/atak/Work/Countly/sample-app/dist/main.js:2:140)
    at HTMLButtonElement.document.getElementById.onclick (file:///home/atak/Work/Countly/sample-app/dist/main.js:2:521)</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-plaintext">ReferenceError: undefined_function is not defined
    at undefined_function (src/index.js:30:4)
    at cause_error (src/index.js:37:10)</code></pre></div>
</div><p>There are a number of JavaScript build tools and countless way to configure them so laying out the steps for producing a source map file for each one would take quite a while. We will focus on webpack for brevity and simplicity.</p><p>When using webpack configuration, the <a href="https://webpack.js.org/configuration/devtool/" target="_blank" rel="noopener noreferrer">devtool</a> option to generate project source maps, keep in mind that options used to attain more verbose information might take longer to build. You must choose an option that generates the source map as a separate file and not inline with the final js file. After setting this, your builds will produce a source map file ending in <code>.map</code>, which is the source map file you will upload to your Countly server.</p><p>To start symbolicating your errors you just need to upload your source map file to your Countly instance via the side menu &gt; Improve &gt; Errors &gt; Manage Symbols. In this view, the source map files you have uploaded are listed. To upload one, you click the "Add Debug Symbol File", fill the symbol type and app version fields accordingly and upload your <code>.map</code> file. With your source map file uploaded, you can symbolicate the crash reports for that app version on Countly. For more information, see <a href="https://support.count.ly/hc/en-us/articles/360037261472-Crash-symbolication" target="_self">Crash Symbolication</a> documentation.</p><h1 id="h_01HBKQE8YKP9CG6H95R7ZM7WJD">Events</h1><h2 id="h_01HBKQE8YK71B89WA02WNBS9SB">Adding an Event</h2><p><span style="font-weight: 400;">Events are a way to track any custom actions or other data you would like to track from your website. You may also set segments to be able to view a breakdown of the action by providing the segment values.</span></p><div class="callout callout--warning"><p>All data passed to the Countly instance via the SDK or API should be in UTF-8.</p></div><p>An event consists of a JavaScript object with keys:</p><ul>
<li data-list-item-id="e1c1383fa3bbe7c990d81c3016501a6d8">key - the name of the event (mandatory)</li>
<li data-list-item-id="e1bafd37db1ffafcfc1e6ab55161f2048">count - number of events (default: 1)</li>
<li data-list-item-id="e5673dfc6bb9579e770d470d360576d46">sum - sum to report with the event (optional)</li>
<li data-list-item-id="ebea39ab49bc665006d175ce5076bbbcf">dur - duration expressed in seconds, meant for reporting with the event (optional)</li>
<li data-list-item-id="e9c383448f25f960dd5a4f4a67cffe708">segmentation - an object with key/value pairs to report with the event as segments</li>
</ul><p><span style="font-weight: 400;">Here is an example of adding an event with all possible properties:</span></p><div class="tabs">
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
</div><h2 id="h_01HBKQE8YKQ6APAEGEDA2DYNF2">Timed Events</h2><p>All events contain an optional duration property that can be set manually or with the help of the Countly web SDK's convenience functions. There are three methods available to use to calculate the duration property: start_event, cancel_event, and end_event.</p><p>The expected usage of these methods involves calling start_event for a specific event when it begins and then calling end_event to calculate the duration and create the event. In case you need to cancel a previously-called start_event, you can call cancel_event. However, it's important to note that these methods operate on the memory layer and shouldn't be used to calculate durations in situations where a browser restart occurs.</p><p>The start_event method is used to initiate an internal timer within the SDK for a given event name. This timer works by taking the current timestamp and storing it in memory.</p><div class="tabs">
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
</div><p>The end_event method calculates the duration value for the given event name by finding the time difference between when the start_event was called and the current time. It then creates an event for the given name with the calculated duration and adds it to the event queue. You can also pass an event object to this method, and in that case, it will use the key value as the event name.</p><div class="tabs">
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
</div><h1 id="h_01HBKQE8YKZSW8HFAGFT7749WD">Sessions</h1><h2 id="h_01HBKQE8YKQTTZW8B57DHE0FDV">Automatic Session Tracking</h2><p><span style="font-weight: 400;">This method will automatically track user sessions by calling begin, extend, and end session methods.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['track_sessions']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_sessions();</code></pre></div>
</div><h2 id="h_01HBKQE8YKWQ28FST1VFVPPJSQ">Manual Sessions</h2><p><strong>Beginning a Session</strong></p><p><span style="font-weight: 400;">This method would allow you to control sessions manually. Only use this method if you aren’t planning on calling the track_sessions method and set the </span><em><span style="font-weight: 400;">use_session_cookie</span></em><span style="font-weight: 400;"> setting to false for more granular control of the session.</span></p><p><span style="font-weight: 400;">If <strong>noHeartBeat</strong> is true, then the Countly Web SDK will not automatically extend the session, meaning you would be the one to do it automatically.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['begin_session']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.begin_session(noHeartBeat);</code></pre></div>
</div><p><strong>Extending a session</strong></p><p><span style="font-weight: 400;">The Countly SDK will extend the session itself by default (if <strong>noHeartBeat</strong> was provided in the <strong>begin_session</strong>), but if you have not selected this option, you may then extend it using this method and provide the seconds since the last <strong>begin_session</strong> or <strong>session_duration</strong> call.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['session_duration', sec]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.session_duration(sec)</code></pre></div>
</div><p><strong>Ending a session</strong></p><p><span style="font-weight: 400;">When a visitor is leaving your app or website, you should end their session with this method or by optionally providing the amount of seconds since the last <strong>begin session</strong> or <strong>session_duration</strong> calls, which ever came last.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['end_session']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.end_session(sec)</code></pre></div>
</div><h1 id="h_01HBKQE8YKW1BPHFXMYBJMY58E">View Tracking</h1><p><span style="font-weight: 400;">This method will track the current pageview by using location.path as the page name and then reporting it to the server.</span></p><div class="tabs">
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
<li data-list-item-id="e2dd78acf64b749d2925b9974a5737627">start</li>
<li data-list-item-id="e311ad5408b806771b2938f52cd97285d">visit</li>
<li data-list-item-id="ef79a6225312bb82ee667376036d823a7">bounce</li>
<li data-list-item-id="e8f54f6950d513e67c7d3e7835bed7ad4">end</li>
<li data-list-item-id="ef4e9e1d694a22bc811361ca677c8daa9">name</li>
<li data-list-item-id="e13048d7ad48e75d4e5497f8a1f033812">domain</li>
<li data-list-item-id="e8b2ba470cd508da2cc1059d739642a52">view</li>
<li data-list-item-id="e5649eace4dab6b2c9f3b2cb34f4d3675">segment</li>
<li data-list-item-id="ec38c32ac83f2666907099d4e9272155d">platform</li>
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
</div><h2 id="h_01HBKQE8YKCPCZQXFT2J59KAZ8">Overriding View Name and URL Getters</h2><p><span style="font-weight: 400;">There are cases when determining the view name requires more complex logic, and in some cases, you will need to separate the URL and the View naming. This is done so you may still have some business logic view names, yet you have the valid URL underneath them to view action maps, such as clicks and scrolls.</span></p><p><span style="font-weight: 400;">To do so you may define the view name and URL getter functions. That way you won’t need to provide separate view names, rather the SDK will use this getter function to receive the proper view name and the URL you would like to use.</span></p><p><span style="font-weight: 400;">Here is an example of how to create a getter for View and URL.</span></p><div class="tabs">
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
</div><h1 id="h_01HBKQE8YK2EZST8ZHBTK6DNXT">Device ID Management</h1><h2 id="h_01HBKQE8YKB5BX1W90DSZF2YWN">Device ID Generation</h2><p>By default Countly generates and assigns a random device ID to each device that reaches your website. This can be seen as the default way to recognize and capture the user behavior by keeping this ID at the local storage and referring to it when necessary. All activity done from the same device would be recorded under the same device ID and for practical reasons it can be seen as a user identifier.</p><p>Limitations to this method comes when there multiple users using the same device where all users using the same device would be seen as a single user, or when a user reaches to your website from multiple devices or browsers in incognito mode where all devices would be seen as separate users. If these scenarios are an issue of concern to you, you can mitigate them with various device management strategies.</p><p>While it is possible to change an assigned ID (typically during the user login) and implement your own logic, as explained at the next section, there are some other methods that you can assign an ID to your users. Assigning an ID inside your initialization config or adding a query to a link that you have provided to your user can be named as two of these methods:</p><pre class="wysiwyg-code-block"><code class="language-javascript">
// adding device ID here will prevent the generation of a random ID
Countly.init({
    app_key:"YOUR_APP_KEY",
    url: "https://try.count.ly",
    device_id:"yourDeviceID",
});

// you can assign a device ID to a user through a link that you have provided to them by adding cly_device_id to your url query
yourUrl + ?cly_device_id=yourDeviceID
</code></pre><p>If you want to erase the previously stored device ID from the storage you can set clear_stored_id flag to true at the init config to do so:</p><pre class="wysiwyg-code-block"><code class="language-javascript">
// this will erase the stored device ID from the local storage every time the Countly is initialized
Countly.init({
    app_key:"YOUR_APP_KEY",
    url: "https://try.count.ly",
    clear_stored_id: true,
});
</code></pre><div class="callout callout--info">
<p class="callout__title"><strong>Device ID Priority</strong></p>
<p>If you have used multiple methods to set a device ID for your users during your first init, Countly would fall back to the device ID priority hierarchy to assign the the correct ID for your user. This hierarchy is as follows:</p>
<p>URL set ID &gt; Developer set ID &gt; Temp ID (offline mode) &gt; SDK generated ID</p>
</div><h2 id="h_01HBKQE8YMZ2A0EM0G7CA3JB3Z">Changing Device ID</h2><p><span style="font-weight: 400;">In some cases, you may want to change the ID of the user/device that you provided or Countly automatically generated, e.g. when a user was changed.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['change_id', "myNewId"]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.change_id("myNewId");</code></pre></div>
</div><div class="callout callout--warning"><p><span style="font-weight: 400;">If device ID is changed without merging and consent was enabled, all previously given consent will be removed. This means that all features will cease to function until new consent has been given again for that new device ID.</span></p></div><p><span style="font-weight: 400;">In some other cases, you may also need to change a user's device ID in a way so that that server will merge the data of both user IDs (both the new and existing ID you provided) on the server, e.g. when a user used the website without authenticating and recorded some data and then authenticated, and you would like to change the ID to your internal ID of this user to keep tracking it across multiple devices.</span></p><p><span style="font-weight: 400;">This call will merge any data recorded for the current ID and save it as a user with a newly provided ID.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['change_id', "myNewId", true]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.change_id("myNewId", true);</code></pre></div>
</div><p><span style="font-weight: 400;">NOTE: The call will reject invalid device ID values. A valid value is not null, not undefined, of type string and is not an empty string.</span></p><h2 id="h_01HBKQE8YMEJYKYFB0HABJEDYX">Temporary Device ID (Offline mode)</h2><p><span style="font-weight: 400;">Some cases do exist when you would like the SDK to collect data but not send it to the server until a certain point. Additionally, this mode allows you to delay providing the device_id property until a later time.</span></p><p><span style="font-weight: 400;">E.g. if you would like to track your users with a custom device_id, such as with your internal customer ID, and you may only receive that value as soon as the user logs in. Yet, you would also like to track what the user did before logging in.</span></p><p><span style="font-weight: 400;">Using offline mode within this context allows you to omit the user merging and server overhead that comes with it, including any possibly skewed aggregation data.</span></p><div class="callout callout--warning"><p><span style="font-weight: 400;">If offline mode is entered and consent was enabled, all previously given consent will be removed. This means that all features will cease to function until new consent has been given again. Therefore after entering the offline mode, you should reestablish consent again.</span></p></div><p><span style="font-weight: 400;">To launch the SDK in offline mode, simply provide the offline_mode config value as true. At this point you may omit providing the device_id value if you would like.</span></p><div class="tabs">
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
</div><h2 id="h_01HBKQE8YMETEFPS3DEZHSAA0H">Retrieving Current Device ID</h2><p>If you want to execute your functions or to implement your logic depending on the type of device ID that the user has Countly offers a convenience method for you to do so.</p><p>You can reach the current device ID of the user with get_device_id:</p><pre class="wysiwyg-code-block"><code class="language-javascript">
// you can just check if the device ID of the user is exactly what it should be
var userId = Countly.get_device_id();
if ( userId === "expectedId" ) {
  //... do something
}
</code></pre><p>Depending on whether a user is vising your site for the first time or might have just logged in to their account or for many other reasons a user can have a certain device ID that has a different type than another user. These types are:</p><ul>
<li data-list-item-id="ebbcf6efc4c6aed3e5c41a7deadbbfd85">DEVELOPER_SUPPLIED device ID</li>
<li data-list-item-id="eeb77dd2500a486d93a265aa027f955b6">SDK_GENERATED device ID</li>
<li data-list-item-id="e12d485f72dc3dd794245fd2e9ec72ab3">TEMPORARY_ID device ID</li>
</ul><p>For DEVELOPER_SUPPLIED device ID, the assignment of the ID is handled by your internal logic, for SDK_GENERATED device ID, the ID of the user was generated randomly by Countly, and for TEMPORARY_ID device ID, the user is currently offline and no request is being sent to the servers.</p><p>You can reach the device ID type of a user any time you want simply by calling the get_device_id_type function:</p><pre class="wysiwyg-code-block"><code class="language-javascript">
// You can get and compare if the device ID type is correct, and do something after
var idType = Countly.get_device_id_type();
// here lets check if it is SDK_GENERATED. Other options are DEVELOPER_SUPPLIED and TEMPORARY_ID
if ( idType === Countly.DeviceIdType.SDK_GENERATED ) {
  //... do something
}
</code></pre><h1 id="h_01HBKQE8YM4M68B2SEW7K8ZKV7">Heatmaps</h1><p>Heatmaps feature is a web exclusive plugin that helps you to visualize user interactions on your website. Web SDK supports this functionality by providing user click and scroll information to your server. Then from your server, you can trigger Heatmaps overlay to visualize these click clusters and scroll zones on your website.</p><p>To display this overlay the SDK loads certain scripts from your server. To ensure the source of these scripts and to enable these scripts to be loaded from somewhere else other than your Countly server, the SDK offers a whitelisting option during the initialization. To whitelist domains other than your Countly server you should provide an array of these domains, as String values, under the 'heatmap_whitelist' flag during the initialization:</p><div class="tabs">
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
</div><h2 id="h_01HBKQE8YM2H3JW3EAPT5GS5HH">Tracking Clicks</h2><p><span style="font-weight: 400;">This method will automatically track clicks on the last reported view and display them on the heatmap.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['track_clicks']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_clicks();</code></pre></div>
</div><p><span style="font-weight: 400;">In the event you are facing issues with viewing heatmaps, kindly go through this </span><a href="https://support.count.ly/hc/en-us/articles/360037639651-Views-and-heatmaps#heatmaps-troubleshooting"><span style="font-weight: 400;">Troubleshooting guide</span></a><span style="font-weight: 400;">.</span></p><div class="callout callout--info">
<p class="callout__title"><strong>Viewing heatmaps with HTTP/HTTPS content:</strong></p>
<p>Note that browsers do not allow loading HTTP iframe content on HTTPS websites. For this reason, if you are using HTTPS on your Countly instance, you will only be able to view HTTPS content and no HTTP page content will be visible.</p>
</div><p><span style="font-weight: 400;">After you integrate the JS SDK and start sending click data, all generated heatmaps may be viewed under Analytics &gt; Page views, as shown below:</span></p><div class="img-container"><img src="https://support.countly.com/hc/article_attachments/21184238260249" alt="001.png"></div><h2 id="h_01HBKQE8YMV93QMJ6MEE44TY8K">Tracking Scrolls</h2><p><span style="font-weight: 400;">This method will automatically track scrolls on the last reported view and display them on the heatmap.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['track_scrolls']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_scrolls();</code></pre></div>
</div><p><span style="font-weight: 400;">As with Click Heatmaps, collected data is viewable under Analytics &gt; Page views. You may change the heatmap type on the top bar once a view is open.</span></p><div class="img-container"><img src="https://support.countly.com/hc/article_attachments/21184265072025" alt="002.png"></div><h1 id="h_01HBKQE8YMEK1VF4ZYV0DZH7JR">Remote Config</h1><p><span style="font-weight: 400;">Remote Config feature enables you to fetch data that you have created in your server. Depending on the conditions you have set, you can fetch data from your server for the specific users that fits those conditions and process the Remote Config data in anyway you want. Whether to change the background color of your site to showing a certain message, the possibilities are virtually endless. For more information on Remote Config please check </span><a href="https://support.count.ly/hc/en-us/articles/9895605514009-Remote-Config" target="_blank" rel="noopener noreferrer"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;">.</span></p><p><span style="font-weight: 400;">While fetching Remote Config, the SDK will automatically enroll the user to A/B testing. But you are able to explicitly enroll (or not) your users to the A/B testing while fetching the remote config values or afterwards. For more information on A/B testing please check </span><a class="cv-until-26.01" href="https://support.count.ly/hc/en-us/articles/4416496362393-A-B-Testing-" target="_blank" rel="noopener noreferrer"><span style="font-weight: 400;">here</span></a> <a class="cv-since-27.0" href="https://support.countly.com/hc/en-us/articles/30510236105756" target="_blank" rel="noopener noreferrer"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;">.</span></p><h2 id="h_01HBKQE8YM2BB75E3EMGBF3P44">Automatic Remote Config</h2><p><span style="font-weight: 400;">Automatic Remote Config functionality is disabled by default and needs to be explicitly enabled. When automatic Remote Config is enabled, the SDK will try to fetch it upon some specific trigers. For example, after SDK initialization, changing device ID.</span></p><p><span style="font-weight: 400;">You may enable this feature by providing to the </span><em><span style="font-weight: 400;">remote_config</span></em><span style="font-weight: 400;"> flag a callback function or by setting it to true while initializing the SDK.</span></p><p><span style="font-weight: 400;">If you provide a callback, the callback will be called when the Remote Config is initially loaded and when it is reloaded if you change the device_id. This callback should have two parameters, first is for error, and second is for the Remote Config object.</span></p><div class="tabs">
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
</div><h2 id="h_01HBKQE8YMTDHWEDN1NQ35C7PN">Manual Remote Config</h2><p><span style="font-weight: 400;">If you want, you can manually fetch the Remote Config in order to receive the latest value anytime after the initialization. To do so you have to use the </span><em><span style="font-weight: 400;">fetch_remote_config</span></em><span style="font-weight: 400;"> call. This method is also used for reloading the values for updating them according to the latest changes you made on your server.</span></p><p><span style="font-weight: 400;">By using this method, you can simply load the entire object or load some specific keys or omit some specific keys in order to decrease the amount of data transfer needed, assuming the values for some of the keys are large. This call will automatically save the fetched keys internally.</span></p><h3 id="h_01HBKQE8YMVQEV1XDW3KSN2D27">Fetch All Keys</h3><p>Here you so not need to provide any parameters to the call but providing a callback is the recommended practice. <span style="font-weight: 400;">This callback should have two parameters, first is for error, and second is for the Remote Config object.</span></p><pre class="wysiwyg-code-block"><code class="language-javascript">// load the whole configuration object with a callback
Countly.fetch_remote_config(function(err, remoteConfigs){
  if (!err) {
    console.log(remoteConfigs);
  // or do something else here if you want with remoteConfigs object
  }
});

// or whole configuration object with no params
Countly.fetch_remote_config();</code></pre><h3 id="h_01HBKQE8YM9NAWAD4NQPD4BDG6">Fetch Specific Keys</h3><p>Here the keys should be provided as string values in an array, as the first parameter in <em>fetch_remote_config</em> call. You can provide a callback function as a second parameter. <span style="font-weight: 400;">This callback should have two parameters, first is for error, and second is for the Remote Config object.</span></p><pre class="wysiwyg-code-block"><code class="language-javascript">// load specific keys only, as `key1` and `key2`
Countly.fetch_remote_config(["key1","key2"], function(err, remoteConfigs){
  if (!err) {
    console.log(remoteConfigs);
    // or do something else here if you want with remoteConfigs object
  }
});

</code></pre><h3 id="h_01HBKQE8YMT0X03MGD1GGT4V2B">Fetch All Except Specific Keys</h3><p>Here the first parameter should be set to 'null' or 'undefined' and the keys that you want to omit must be provided as the second parameter as an array of keys as string. As a third parameter you can provide a callback function. <span style="font-weight: 400;">This callback should have two parameters, first is for error, and second is for the Remote Config object.</span></p><pre class="wysiwyg-code-block"><code class="language-javascript">// load all key values except specific keys, as `key1` and `key2'
Countly.fetch_remote_config(null, ["key1","key2"], function(err, remoteConfigs){
  if (!err) {
    console.log(remoteConfigs);
    // or do something else here if you want with remoteConfigs object
  }
});</code></pre><h2 id="h_01HBKQE8YMPX5H8ZA40R5P38NP">Accessing Remote Config Values</h2><p><span style="font-weight: 400;">You may call </span><em><span style="font-weight: 400;">get_remote_config</span></em><span style="font-weight: 400;"> each time you would like to receive the Remote Config object of a value for a specific key or all keys from your local storage.</span></p><p><span style="font-weight: 400;">This method should be called once the Remote Config have been successfully loaded, or it will simply return an empty object or undefined values.</span></p><pre class="wysiwyg-code-block"><code class="language-javascript">//get whole Remote Config object
var remoteConfig = Countly.get_remote_config();

//or get value for specific key like 'test'
var test = Countly.get_remote_config("test");</code></pre><pre class="wysiwyg-code-block"><code class="language-javascript"> </code></pre><h2 id="h_01HBKQE8YMVPAWBXFM30PATPRN">A/B Testing</h2><p><span style="font-weight: 400;">To do so you have to set the use_explicit_rc_api flag to true during init (by default it is </span><em><span style="font-weight: 400;">false</span></em><span style="font-weight: 400;">). This will use the new Remote Config API and enroll your users to the A/B testing if they are eligible. However if you want to use the new API without enrolling your users automatically </span><em><span style="font-weight: 400;">rc_automatic_optin_for_ab </span></em><span style="font-weight: 400;">flag should be set to false during init (by default it is </span><em><span style="font-weight: 400;">true</span></em><span style="font-weight: 400;">).</span></p><p><span style="font-weight: 400;">If you would like to enroll user to A/B testing without going through the Remote Config API, instead you can use the call </span><em><span style="font-weight: 400;">enrollUserToAb </span></em><span style="font-weight: 400;">with keys (an array of string values) that you want to enroll the user to.</span></p><pre class="wysiwyg-code-block"><code class="language-javascript">// enrolling user for 'key1' and 'key2'
Countly.enrollUserToAb(["key1","key2"]);</code></pre><h2 id="h_01HBKQE8YM7F2HRG4VF0718F8P">Consent</h2><p>If consents are enabled, to fetch the Remote Config data you have to provide the 'remote-config' consent for this feature to work.</p><h1 id="h_01HBKQE8YMAP9N2A0E1NRB15JZ">User Feedback</h1><p>If you want to receive feedback from your users there are a couple of ways you can do that in Countly. To get a rating or suggestion from users you can use rating widgets, which gives users flexibility to give a rating, leave a comment or reach you with an e-mail. Another way the users can leave feedback is through the feedback widgets (survey, nps). With the help of these widgets you can ask your customers multiple questions and learn about their opinions and preferences in detail.</p><h2 id="h_01HBKQE8YN95R2K1D46Q5DTK2B">Ratings</h2><p>While it can be cumbersome for a customer to fill a survey, a quick alternative to get user feedback is to get a numerical user rating. That can be done with the Countly rating widget.</p><h3 id="h_01HBKQE8YNP77613CNHN08N41F">Rating Widget</h3><p>Rating widgets create a channel for users to interact, through a pop up widget.</p><p>While it is possible to customize the text fields of rating widgets according to your needs, the fundamental use case of a rating widget is to enable the user to leave a rating feedback on scale of 1 to 5, let the user contact the developer through e-mail and also to let the user be able to leave some comments or suggestions along the way.</p><p>With Countly, if you want, you can create a single rating widget to get feedback on a specific topic or you can create multiple rating widgets that can tackle different topics depending on your needs. Another feature that can prove useful is the ability to show rating widgets on command, as a popup. This can be a very useful tool when interlinked with a form submit button to ask your customers about their experience directly after submitting their form or survey.</p><p>For rating widgets to show with proper styling and to be present on the screen first you have to enable them using 'enableRatingWidgets' after you have initialized the Countly Web SDK and gave "star-rating" consent for widgets. Then you can integrate the ratings widget as follows:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">//after initializing and giving consent
//for a single rating widget with widget ID '5b86772f7965c435319c79ee'
Countly.q.push([
    'enableRatingWidgets',
    {'popups':['5b86772f7965c435319c79ee']}
]);

//to manually show a rating widget as a popup
Countly.q.push([
    'presentRatingWidgetWithID',
    '6gdd84asc435319c78s4'
]);
</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">//after initializing and giving consent
//for a rating widget with widget ID '5b86772f7965c435319c79ee'
Countly.enableRatingWidgets({
    'popups':['5b86772f7965c435319c79ee'],
});

//to manually show a rating widget as a popup'
Countly.presentRatingWidgetWithID("6181639909e272efa5f64a44");
</code></pre></div>
</div><p>To see multiple rating widgets on the screen, after enabling your widgets with 'enableRatingWidgets' you have to use 'initializeRatingWidgets' by passing multiple widget IDs as an argument as follows:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">//after enabling rating widgets
//to show multiple rating widgets with an array of different widget IDs
Countly.q.push([
    'initializeRatingWidgets',
    ['4678wetfgb8g79gfdg9221', 'd45a5d8we4f6fs5a546ass']
]);

</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">//after enabling rating widgets
//to show multiple rating widgets with an array of different widget IDs
Countly.initializeRatingWidgets(["6181435609e272efa5f64307", "619bb3737730596209194fcc"])
</code></pre></div>
</div><h3 id="h_01HBKQE8YN7DN9PZQEVDKWRD74">Manual Rating Reporting</h3><p>In case you don't want to use Countly provided feedback and rating UI where you may use your own UI and simply report collected data to Countly.</p><p>To report the rating widget result manually, you need to give "star-rating" consent (in case consent is required).</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">//user feedback
Countly.q.push(['recordRatingWidgetWithID', {
    widget_id:"1234567890",
    contactMe: true,
    rating: 5,
    email: "user@domain.com",
    comment: "Very good"
}]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">//user feedback
Countly.recordRatingWidgetWithID({
    widget_id:"1234567890",
    contactMe: true,
    rating: 5,
    email: "user@domain.com",
    comment: "Very good"
});</code></pre></div>
</div><h2 id="h_01HBKQE8YNXBSH3TBF872W277D">Feedback Widget</h2><p>There are two types of surveys available - NPS and Basic survey.</p><p>Both NPS and Survey use the same API to fetch feedbacks from the server as well as to display them to the end user. By default, the created widget will be appended to the end of the html document. In some scenarios you might prefer to have the widget injected in a specific element. For those scenarios we have added optional selectors. The first one is used for selecting an element by it's id and the second one is used to select the element by it's class selector. If you want to inject the feedback widget in a specific element, you can do so by specifying the element ID or the class name.</p><p>To use feedback widgets, you need to give "feedback" consent (in case consent is required).</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">//Fetch user's NPS and Survey feedbacks from the server
Countly.q.push(['get_available_feedback_widgets', feedbackWidgetsCallback]);

//Surveys feedback callback function
function feedbackWidgetsCallback(countlyPresentableFeedback, err) {
    if (err) {
        console.log(err);
        return;
    }

    //The available feedback types are nps and survey, decide which one to show
    var countlyFeedbackWidget = countlyPresentableFeedback[0];

    //Define the element ID and the class name
    var selectorId = "targetIdSelector";
    var selectorClass = "targetClassSelector";

    //Display the feedback widget to the end user
    Countly.present_feedback_widget(countlyFeedbackWidget, selectorId, selectorClass);

}
</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">//Fetch user's NPS and Survey feedbacks from the server
Countly.get_available_feedback_widgets(feedbackWidgetsCallback);

//Surveys feedback callback function
function feedbackWidgetsCallback(countlyPresentableFeedback, err) {
    if (err) {
      console.log(err);
        return;
    }

    //The available feedback types are nps and survey, decide which one to show
    var countlyFeedbackWidget = countlyPresentableFeedback[0];

    //Define the element ID and the class name
    var selectorId = "targetIdSelector";
    var selectorClass = "targetClassSelector";

    //Display the feedback widget to the end user
    Countly.present_feedback_widget(countlyFeedbackWidget, selectorId, selectorClass);
}
</code></pre></div>
</div><p>Note: Feedback widget's show policies are handled internally by the web sdk.</p><h3 id="h_01HBKQE8YN8R3X4E337Z43ZVSZ">Manual Reporting</h3><p>Reporting feedback widgets manually consists of 3 main steps:</p><ol>
<li data-list-item-id="e41fc25e144272670cbc35d2467404fa4">Fetching widget list from the server with 'get_available_feedback_widgets'</li>
<li data-list-item-id="ec1e14db3b980941996c0a3860e9dd04c">Fetching one widget's data from that list with 'getFeedbackWidgetData'</li>
<li data-list-item-id="ea31ce0a54a84db8f01aef8791dc0713e">Reporting that single widget's results with 'reportFeedbackWidgetManually'</li>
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
  }</code></pre><p>Here you would want to pick a widget according to its type and name or any other information you are looking for.</p><p>At second step, by using the 'getFeedbackWidgetData' function, you can fetch the data of the widget of your choice. This functions has two parameters, first one is the widget object obtained from the first step and the second one is a callback with two parameters, one for the retrieved data and second one is for the error. Inside your callback you can process the returned object and gather information necessary for you to provide at the next step.</p><p>The third and last step is the part where you would report the results for the widget of your choice by using the 'reportFeedbackWidgetManually' function. This function takes three parameters, first the widget object obtained from the first step, second the widget data from the second step and third the result object that you want to report for your widget. This result object would have different key/value pairs depending on the type of widget you are reporting about so you can reach to an in-depth explanation on how to form this object from <a href="https://support.count.ly/hc/en-us/articles/9290669873305#reporting-a-feedback-widget-manually" target="_blank" rel="noopener noreferrer">here</a>.</p><p>And example implementation of the mentioned concepts can be seen here:</p><div><pre class="wysiwyg-code-block"><code class="language-javascript">    var CountlyFeedbackWidget;
    var CountlyWidgetData;

    // an example of getting the widget list, using it to get widget data and then recording data for it manually. widgetType can be 'nps', 'survey' or 'rating'    
    function getFeedbackWidgetListAndReportResults(widgetType) {
      // get the widget list
      Countly.get_available_feedback_widgets(
        // callback function, 1st param is the feedback widget list
        function(feedbackList,err){
          if(err){
            console.log(err);
            return;
          }

          // Go through the widget list and pick one with the same type you are looking for
          var i= feedbackList.length-1;
          while(i--){
            if(feedbackList[i].type===widgetType){
              CountlyFeedbackWidget=feedbackList[i];
              break;
            }
          }

          // if the widget exists continue
          if(CountlyFeedbackWidget){
            // Get data with the widget object
            Countly.getFeedbackWidgetData(CountlyFeedbackWidget,
              // callback function, 1st param is the feedback widget data
              function(feedbackData,err){
                if(err){
                  console.log(err);
                  return;
                }

                CountlyWidgetData=feedbackData;
                // report results according to the widget type. Results to report are different for each widget type
                if(CountlyWidgetData.type==='nps'){
                  Countly.reportFeedbackWidgetManually(CountlyFeedbackWidget,CountlyWidgetData,{rating:3,comment:"comment"});
                }
                else if(CountlyWidgetData.type==='survey'){
                  var widgetResponse={};
                  // form the key/value pairs according to data
                  widgetResponse["answ-"+CountlyWidgetData.questions[0].id]=CountlyWidgetData.questions[0].type==="rating"?3:"answer";
                  Countly.reportFeedbackWidgetManually(CountlyFeedbackWidget,CountlyWidgetData,widgetResponse);
                }
                else if(CountlyWidgetData.type==='rating'){
                  Countly.reportFeedbackWidgetManually(CountlyFeedbackWidget,CountlyWidgetData,{rating:3,comment:"comment",email:"email",contactMe:true});
                }
              }
            );
          }
          else{
            console.error("The widget type you are looking for does not exist")
          }
        })
    }</code></pre></div><p> </p><h1 id="h_01HBKQE8YN8E1EHV28FS6DP4DT">User Profiles</h1><h2 id="h_01HBKQE8YNDWH5FBAY7VCPB3GF">User Details</h2><p><span style="font-weight: 400;">If you have any details about the user/visitor, you may provide Countly with that information. This will allow you to track every specific user on the "User Profiles" tab, which is available with </span><a href="http://count.ly/enterprise-edition"><span style="font-weight: 400;">Countly Enterprise</span></a><span style="font-weight: 400;">.</span></p><p><span style="font-weight: 400;">The list of possible parameters you may pass:</span></p><div class="tabs">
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
</div><h2 id="h_01HBKQE8YPT0TQKF81Q3GX390B">Modifying Custom Data</h2><p><span style="font-weight: 400;">Additionally, you may perform different manipulations on custom data values, such as incrementing the current value on the server or storing an array of values under the same property.</span></p><p><span style="font-weight: 400;">After using modifiers, don't forget to call </span><code><span style="font-weight: 400;">userData.save</span></code><span style="font-weight: 400;"> to send data to server.</span></p><p><span style="font-weight: 400;">The list of available methods may be found below:</span></p><div class="tabs">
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
</div><h2 id="h_01HBKQE8YP3H3TBFPHC887FF8Y">Orientation Tracking</h2><p>Orientation tracking is enabled by default and will be sent if the required "user" consent is given (if enabled). Countly will report the device orientation once a session starts, and at any time the orientation changes.</p><p>You may disable orientation tracking by providing the enable_orientation_tracking setting when initializing the SDK as follows.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">// in your Countly init script
Countly.enable_orientation_tracking = false;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">//to disable orientation tracking
Countly.init({
    debug:false,
    app_key:"YOUR_APP_KEY",
    device_id:"1234-1234-1234-1234",
    url: "https://try.count.ly",
    enable_orientation_tracking: false //this will disable orientation tracking
});</code></pre></div>
</div><p>In case you need to force reporting orientation, you may call the following method.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">//user stored conversion data
Countly.q.push(['report_orientation', "portrait"]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">//user stored conversion data
Countly.report_orientatio("portrait");</code></pre></div>
</div><h1 id="h_01HBKQE8YP1GR3YFYCPFESNWGZ">Application Performance Monitoring</h1><p>If you want to record some performance metrics regarding your website there are 2 ways to report these performance traces. One way is to construct and report them manually. The other is using a plugin that will utilize BoomerangJS to collect website's performance data and report it as a performance trace.</p><p>You can reach to example implementations of APM from the following links:<br><a href="https://github.com/Countly/countly-sdk-web/blob/master/examples/mpa/index.html">Async Apm Example</a><br><a href="https://github.com/Countly/countly-sdk-web/blob/master/examples/example_apm.html">Sync Apm Example</a></p><h2 id="h_01HBKQE8YPRAYSD98EK4DE9HK2">Custom Traces</h2><p>To manually report trace you need to construct the trace object and call a method like this:</p><div class="tabs">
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
</div><p>Whether you are using Countly synchronously or asynchronously, you should always provide the 'duration' key and its value in apm_metrics, otherwise custom traces won't be recorded.</p><h2 id="h_01HBKQE8YPHZTBGSS6TAMXXT6C">Automatic Performance Monitoring</h2><p>Automatic trace reporting has two different implementation depending on if you are using Countly synchronously or asynchronously.</p><h3 id="h_01HBKQE8YP38DG4YD47P2G5NM8">Asynchronous Implementation</h3><p>To automatically report traces you will need to control the loading sequence of Countly script and the boomerang.js related scripts as boomerang.js depends on Countly to be initialized first. So instead of defining the scripts at the head tag seperately you should use the code snippet provided below, first thing inside your Countly init script:</p><pre class="wysiwyg-code-block"><code class="language-javascript">syncScripts();
function syncScripts() {
    // please provide the correct path to these files according to your project structure
    var scripts = ['../plugin/boomerang/boomerang.min.js', '../plugin/boomerang/countly_boomerang.js'];
    var i = 0;
    function loopScriptList(scripts) {
        recursiveScriptMaker(scripts[i], function() {
            i++;
            if(i &lt; scripts.length) {
                loopScriptList(scripts);
            }
        });
    }
    loopScriptList(scripts);
}
function recursiveScriptMaker(source, callback ) {
    var script = document.createElement('script');
    script.onload = function() {
        console.log('Successfully loaded the source: ' + source)
        callback();
    }
    script.src = source;
    document.getElementsByTagName('head')[0].appendChild(script);
}</code></pre><p>After that, you need to call a method to start reporting 'loading' and 'network' traces automatically. This method accepts boomerang initialization config (<a href="http://akamai.github.io/boomerang/BOOMR.html" target="_blank" rel="noopener noreferrer">more information on BoomerangJS</a>) as a parameter, so if you are familiar with it, you can modify it on your own depending on your needs (you can find the used files <a href="https://github.com/Countly/countly-sdk-web/tree/master/plugin/boomerang" target="_blank" rel="noopener noreferrer">here</a>). In case you are not, you may follow this pattern:</p><pre class="wysiwyg-code-block"><code class="language-javascript">//automatically report traces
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
}]);</code></pre><h3 id="h_01HBKQE8YPWT7CS2MXAE54ZG9P">Synchronous Implementation</h3><p>To automatically report traces you will need to include 2 additional files in your project similar to async implementation but here you add them directly after declaring the Countly script like this:</p><pre class="wysiwyg-code-block"><code class="language-xml">&lt;script type='text/javascript' src='../plugin/boomerang/countly_boomerang.js'&gt;&lt;/script&gt;
&lt;script type='text/javascript' src="../plugin/boomerang/boomerang.min.js"&gt;&lt;/script&gt;</code></pre><p>After that, you would call a method to start reporting 'loading' and 'network' traces automatically. An example pattern inside your Countly init script would be like this:</p><pre class="wysiwyg-code-block"><code class="language-javascript">//automatically report traces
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
});</code></pre><h1 id="h_01HBKQE8YPM2EXSGR56RVAJJAG">User Consent</h1><h2 id="h_01HBKQE8YP3XMY2QG59XY68Y1J">Opt In / Opt Out</h2><p><span style="font-weight: 400;">The Countly SDK will always be opt in by default, but you may easily disable all tracking by selecting the <strong>opt_out</strong> method. It will also persistently save settings and prevent tracking after page reloads. Select <strong>opt_in</strong> to resume tracking.</span></p><div class="tabs">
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
</div><p><span style="font-weight: 400;">Disabling tracking for specific users is more than sufficient for most cases. However, should you desire more granular feature controls, checkout the </span><a href="https://support.count.ly/hc/en-us/articles/360037441932-Web-analytics-JavaScript-#disable-tracking-until-given-consent"><span style="font-weight: 400;">following section</span></a><span style="font-weight: 400;">.</span></p><div class="callout callout--info"><p>If you would like to have opt out selected by default, combine these methods with the initial setting <strong>ignore_visitor</strong> on the Countly init object.</p></div><p><span style="font-weight: 400;">In most cases, the </span><strong>opt_out</strong><span style="font-weight: 400;"> and </span><strong>opt_in</strong><span style="font-weight: 400;"> methods are enough to disable the tracking of specific users, such as testers. However, in some cases, you may require a more granular approach.</span></p><p><span style="font-weight: 400;">This section will tell you how to set up GDPR compliant consent management with the Countly Web SDK.</span></p><h2 id="h_01HBKQE8YPZM13TC72J73M24DF">Disable Tracking Until Given Consent</h2><p><span style="font-weight: 400;">To disable tracking until consent is given for a specific feature, all you need to do is pass true as the </span><strong>require_consent</strong><span style="font-weight: 400;"> config before or during your selection of the Countly </span><strong>init</strong><span style="font-weight: 400;"> method.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">// in your Countly init script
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
</div><h2 id="h_01HBKQE8YP746N12J277ZXHKG9">Features for Consent</h2><p><span style="font-weight: 400;">The SDK provides different features for consent. You may check all the supported features for the current SDK by checking the </span><strong>Countly.features</strong><span style="font-weight: 400;"> property. Here is a list containing all the properties with ex</span>planations:</p><ul>
<li data-list-item-id="e8f3bf5a7998e93a0a01d039935c2b336"><span style="font-weight: 400;">sessions - tracks when, how often, and how long users use your website</span></li>
<li data-list-item-id="e406f844112a58a3d154c0bef15f430af"><span style="font-weight: 400;">events - allows your events to be sent to the server</span></li>
<li data-list-item-id="e66fc41ce545b588f64c68c296e72a3dc"><span style="font-weight: 400;">views - allows for the views/pages accessed by a user to be tracked</span></li>
<li data-list-item-id="e18a9870f7c40ce543f2a0fffc9807b90"><span style="font-weight: 400;">scrolls - allows a user’s scrolls to be tracked on the heatmap</span></li>
<li data-list-item-id="e33b161a1fcaa478884d79a92eec0d549"><span style="font-weight: 400;">clicks - allows a user’s clicks and link clicks to be tracked on the heatmap</span></li>
<li data-list-item-id="e57b8ec79ac007fa43d828a5a2e4abc6a"><span style="font-weight: 400;">forms - allows a user’s form submissions to be tracked</span></li>
<li data-list-item-id="e81e1ea4b13936ddab5cf62aa982d8c88"><span style="font-weight: 400;">crashes - allows JavaScript errors to be tracked</span></li>
<li data-list-item-id="e3a29c6ca015d02df4c88b060123b0a96"><span style="font-weight: 400;">attribution - allows the campaign from which a user came to be tracked</span></li>
<li data-list-item-id="e8936c631a38726d73fdd3a4be46c7640"><span style="font-weight: 400;">users - allows user information, including custom properties, to be collected/provided</span></li>
<li data-list-item-id="ea3a36d6e0ba817e10a91c9f5ed1e1a4e"><span style="font-weight: 400;">star-rating - allows user rating and feedback tracking through rating widgets</span></li>
<li data-list-item-id="e64d99a96606f6b44366867f75e3e1f7d"><span style="font-weight: 400;">feedback - allows survey, nps rating and feedback tracking through feedback widgets</span></li>
<li data-list-item-id="e88b9b7e05735b6ac61d90e4530cf705b"><span style="font-weight: 400;">apm - allows performance tracking of application by recording traces</span></li>
<li data-list-item-id="ef20c0e9b81e0435ab461766c23ded6a3"><span style="font-weight: 400;">location - allows a user’s location (country, city area) to be recorded</span></li>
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
</div><h2 id="h_01HBKQE8YP4HVFQV6WW2EPDF24">Managing Consent</h2><p><span style="font-weight: 400;">Upon a visitor’s arrival to your website, you should check if you already have consent from this visitor. If not, you should present them with a popup explaining what will be tracked and allow them to consent to tracking. When a user selects the consent preferences, you should persistently store it, and on each Countly load, let Countly know for which features the user gave consent by calling the <strong>Countly.add_consent</strong> method and passing one or multiple features (as an array). For example, you should also allow the user to change their mind regarding separate settings screens and when changes are going to be made there.</span> <span style="font-weight: 400;">Respectively call the <strong>Countly.add_consent</strong> or <strong>Countly.remove_consent</strong> methods to allow Countly to track specific features or disable tracking for them.</span></p><p><span style="font-weight: 400;">Here is a high-level example of how it could look:</span></p><div class="tabs">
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
</div><h1 id="h_01HBKQE8YPTF1EXNEDBTQ2MR8Q">Other Features and Notes</h1><h2 id="h_01HBKQE8YPERHNX8H9NMB5X5C9">SDK Config Parameters Explained</h2><p>Here are the properties you may set up upon Countly initialization:</p><ul>
<li data-list-item-id="e1e13935834a2ef106945385c1e2040f0">
<strong>app_key</strong> - mandatory, app key for your app created in Countly</li>
<li data-list-item-id="eb76c1281b1b32e5ba45cf188d181031c">
<strong>device_id</strong> - to identify a visitor, will be autogenerated if not provided</li>
<li data-list-item-id="e7da3481c8c72ea5ef6f1943511459537">
<strong>url</strong> - your Countly server URL - you may also use your own server URL or IP here</li>
<li data-list-item-id="e2f366c4304112d6ca97f9d65c166b042">
<strong>app_version</strong> - (optional) the version of your app or website</li>
<li data-list-item-id="ef786c0938a31f123a46208a5048d6af8">
<strong>country_code</strong> - (optional) country code for your visitor</li>
<li data-list-item-id="e00c734e0c2a61d4d37093d7891248623">
<strong>city</strong> - (optional) name of the city of your visitor</li>
<li data-list-item-id="e644e19be57917625ab5e2a26d0d7fce0">
<strong>ip_address</strong> - (optional) IP address of your visitor</li>
<li data-list-item-id="e6c11d90318e676d7b7fe18edf6ae4789">
<strong>debug</strong> - output debug info into the console (default: false)</li>
<li data-list-item-id="ec205d7a4f7f3a30c2b2c232c15c00378">
<strong>ignore_bots</strong> - option to ignore traffic from bots (default: true)</li>
<li data-list-item-id="e242dde68125305396ef36fac0688404f">
<strong>interval</strong> - <span style="font-weight: 400;">set an interval for how often inspections should be made to see if there is any data to report and then report it (default: 500 ms)</span>
</li>
<li data-list-item-id="e1b4cbe2b40528ba0ab47d0cc94144d4a">
<strong>queue_size</strong> - the maximum amount of queued requests to store (default: 1000)</li>
<li data-list-item-id="e0f5af5b9ea5898f67fac34431959b444">
<strong>fail_timeout</strong> - <span style="font-weight: 400;">set the time to wait in seconds after a failed connection to the server (default: 60 seconds)</span>
</li>
<li data-list-item-id="e7796139b9c77fc5a548ef48360affdb1">
<strong>inactivity_time</strong> - <span style="font-weight: 400;">the time limit after which a user will be considered inactive if no actions have been made. No mouse movement, scrolling, or keys pressed. Expressed in minutes (default: 20 minutes)</span>
</li>
<li data-list-item-id="ec4949645326e41615093dfe289073c7b">
<strong>session_update</strong> - <span style="font-weight: 400;">how often a session should be extended, expressed in seconds (default: 60 seconds)</span>
</li>
<li data-list-item-id="e6073b287247dc6144b38747d32bbd812">
<strong>max_events</strong> - maximum amount of events to send in one batch (default: 100)</li>
<li data-list-item-id="ec74ea02851b68bd074a31d0aad19732c">
<strong>max_logs</strong> - <span style="font-weight: 400;">the maximum amount of breadcrumbs to store for crash logs (default: 100)</span>
</li>
<li data-list-item-id="e3fe4d0f231085380f2e94e5783de3416">
<strong>ignore_referrers</strong> - array with referrers to ignore (default: none)</li>
<li data-list-item-id="ef55e945c4b1a3f070783e96e5d1f30d3">
<strong>ignore_prefetch</strong> - <span style="font-weight: 400;">ignore prefetching and pre-rendering from counting as real website visits (default: true)</span>
</li>
<li data-list-item-id="e26364822e7b0fec69b79f66a9b98630c">
<strong>heatmap_whitelist</strong> - <span style="font-weight: 400;">Array of trusted domains (as string) that can trigger heatmap script loading. By default the SDK whitelists your server url.</span>
</li>
<li data-list-item-id="e5bd4e6145bd51370278db3c57f7ca1dc">
<strong>force_post</strong> - <span style="font-weight: 400;">force using post method for all requests (default: false)</span>
</li>
<li data-list-item-id="eca7819bb097fdebf9762c0e1102e8770">
<strong>ignore_visitor</strong> - <span style="font-weight: 400;">ignore this current visitor (default: false)</span>
</li>
<li data-list-item-id="e3202f00bd22bad8bf9b1deda385b1e25">
<strong>require_consent</strong> - P<span style="font-weight: 400;">ass true if you are implementing GDPR compatible consent management. This would prevent running any functionality without proper consent (default: false)</span>
</li>
<li data-list-item-id="ee0d7fd2e2740ad1ccc0e8bd0ebd49560">
<strong>utm</strong> - o<span style="font-weight: 400;">bject instructing which UTM parameters to track (default: {"source":true, "medium":true, "campaign":true, "term":true, "content":true})</span>
</li>
<li data-list-item-id="e9720de555b17534b6d3d56dd27b19a23">
<strong>use_session_cookie</strong> - use cookies to track sessions (default: true)</li>
<li data-list-item-id="ed4038e732f52aa7a66275ec4483fea07">
<strong>session_cookie_timeout</strong> - <span style="font-weight: 400;">how long until a cookie session should expire, expressed in minutes (default: 30 minutes)</span>
</li>
<li data-list-item-id="efb862503ecfb98e82afb147cd072a6af">
<strong>remote_config</strong> - <span style="font-weight: 400;">enable automatic remote config fetching, provide the callback function to be notified when fetching is complete (default: false)</span>
</li>
<li data-list-item-id="e8fdf4210d2ee91d088cbb9f0052c0f5c">
<strong>rc_automatic_optin_for_ab</strong> - <span style="font-weight: 400;">opts in the user for A/B testing while fetching the remote config (default: true)</span>
</li>
<li data-list-item-id="e51067dc2fa75269538fb81f08e992a16">
<strong>use_explicit_rc_api</strong> - <span style="font-weight: 400;">set it to true to use the explicit remote config API (default: false)</span>
</li>
<li data-list-item-id="e8e2ac703b5e5bdb640daa9747a247de3">
<strong>namespace</strong> - have a separate namespace for persistent data when using multiple trackers on the same domain</li>
<li data-list-item-id="ea2425e58c16aa85ca4b5b0e66fa24cf6">
<strong>track_domains</strong> - Set to false to disable domain tracking, so no domain data would be reported (default: true)</li>
<li data-list-item-id="e79c98cc6f02be69b0cccf4e4643385e8">
<strong>headers</strong> - object to override or add headers to all SDK requests</li>
<li data-list-item-id="e6716930db4345ec47f43f9824aa2d93d">
<strong>storage</strong> - What type of storage to use, by default uses local storage and would fallback to cookies, but you can set values "localstorage" or "cookies" to force only specific storage, or use "none" to not use any storage and keep everything in memory</li>
<li data-list-item-id="e02de3b78403c9fed0217b02b20909a36">
<strong>metrics</strong> - provide metrics override or custom metrics for this user. For more information on the specific metric keys used by Countly, check <a href="https://support.count.ly/hc/en-us/articles/9290669873305#setting-custom-user-metrics" target="_self">here</a>.</li>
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
</div><h2 id="h_01HBKQE8YQKXXEB80A3245PQ2G">Automatically Fill User Data</h2><p><span style="font-weight: 400;">In most cases, you won’t know anything about your users, yet you will still want to try to collect any data possible. We provide 2 helper methods for this exact reason.</span></p><h3 id="h_01HBKQE8YQNT9EEJT9E6TCHY5R">Collect User Data From Filled Forms</h3><p><span style="font-weight: 400;">This method will look into the forms filled out by your users and will try to gather data, such as names, email addresses, usernames, etc.</span><br><span style="font-weight: 400;">All forms will automatically be checked, but you have the option to provide a form element if you would like to collect data only from a specific form, or select a method multiple times for different forms. Also, if you are already providing data for users, then you would not want to overwrite it. You may set the third parameter as true to indicate that data found should be stored in custom properties.</span></p><div class="tabs">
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

&lt;/form&gt;</code></pre><h3 id="h_01HBKQE8YQVVQQBGZ20CS4QT3B">Collect User Data From Facebook</h3><p><span style="font-weight: 400;">If your website uses the Facebook JavaScript SDK, you may use this helper method to automatically collect user data from their Facebook accounts. Select the method right after Facebook SDK initialization and optionally set the object with custom properties and graph paths for values on where to receive them.</span></p><p><span style="font-weight: 400;">Here is an example how to receive data from Facebook, including locations and time zones as custom properties.</span></p><pre class="wysiwyg-code-block"><code class="language-xml">&lt;script src="https://connect.facebook.net/en_US/all.js"&gt;&lt;/script&gt;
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
&lt;/script&gt;</code></pre><h2 id="h_01HBKQE8YQDKTPVJPPZNN6P3MM">Attribution</h2><p><span style="font-weight: 400;">When using Countly attribution analytics, you may also report conversions to the Countly server, e.g. when a visitor purchases an item or registers on your site.</span></p><p><span style="font-weight: 400;">If a user visits your website through the Countly campaign link, the campaign information will be automatically stored by default for this user and used when reporting conversion. </span><span style="font-weight: 400;">If conversion has not yet been reported, the campaign information will be overwritten when that user visits through another campaign link. When you report the conversion, it would report the latest campaign user used to access your website.</span></p><p><span style="font-weight: 400;">However, you may also overwrite that data and provide any specific campaign ID for which you would like to report conversion.</span></p><p><span style="font-weight: 400;">Conversion will not be reported if there is no stored campaign data and you have yet to provide a campaign ID.</span></p><p><span style="font-weight: 400;">Note: Conversion for each user may only be reported once, all other conversions will be ignored for that same user.</span></p><div class="tabs">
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
</div><h2 id="h_01HBKQE8YQTZB25XTDC0BR5A2R">Track Link Clicks</h2><p><span style="font-weight: 400;">This method will track clicks to specific links and will report events with the </span><strong>linkClick</strong><span style="font-weight: 400;"> key as well as the link's text, ID, and URLs as segments.</span></p><p><span style="font-weight: 400;">All links will automatically be tracked by default for the entire page, but you may provide the parent node as a parameter for which to track link clicks.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['track_links']);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_links();</code></pre></div>
</div><p><span style="font-weight: 400;">As soon as you include this one-liner coder, you will automatically be able to see the "linkClick" event in your dashboard as data flows in with the text, ID, and URLs as segments.</span></p><h2 id="h_01HBKQE8YQZY15G8AR9DN7077B">Track Form Submissions</h2><p><span style="font-weight: 400;">This method will automatically track form submissions and collect form data. It will then input values in the form and report them as a Event with the <strong>formSubmit</strong> key.</span></p><p><span style="font-weight: 400;">All forms will automatically be tracked by default for the entire page, but you may provide the parent node as a parameter for which to track forms.</span></p><p><span style="font-weight: 400;">The second parameter controls whether to collect hidden inputs or not. Hidden inputs are not collected by default.</span></p><div class="tabs">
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
</div><h2 id="h_01HBKQE8YQRJ16QBG4AGD1CYKB">Using the Web SDK in Webview</h2><p><span style="font-weight: 400;">If you are going to use the Web SDK in the Webview of your app, there are prerequisites that must be checked to ensure it is fully functioning. There are no known iOS issues at this moment, but some specific settings need to be enabled for Android.</span></p><p><span style="font-weight: 400;">Ensure JavaScript has been enabled for your Webview</span></p><pre class="wysiwyg-code-block"><code class="language-java">myWebView.getSettings().setJavaScriptEnabled(true);
</code></pre><p><span style="font-weight: 400;">Ensure local storage has been enabled</span></p><pre class="wysiwyg-code-block"><code class="language-java">//change the path to where you want to store local storage data
myWebView.getSettings().setDomStorageEnabled(true);
myWebView.getSettings().setDatabaseEnabled(true);
if (Build.VERSION.SDK_INT &lt; Build.VERSION_CODES.KITKAT) {
    myWebView.getSettings().setDatabasePath("/data/data/" + myWebView.getContext().getPackageName() + "/databases/");
}</code></pre><p><span style="font-weight: 400;">If you would like to use Countly both in the native app and Webview, then you would maybe also like to match the device_id between them, so the transitions may be seamless and you may continue to track events and data from both for the same user.</span></p><p><span style="font-weight: 400;">In this case, there are a couple things you should do:</span></p><ol>
<li data-list-item-id="ee124e6177520f1a4c92b683a5951332e"><span style="font-weight: 400;">Defer initializing Countly by putting the initialization code in some function.</span></li>
<li data-list-item-id="ef84a4b7e1e397c96a445c5b3018dd9f4"><span style="font-weight: 400;">Do not track sessions in Webview as they are already tracked by the native app.</span></li>
<li data-list-item-id="e464fab7b59c15423c1c8fdd0ad65d97f"><span style="font-weight: 400;">Pass the device_id to Webview and run the initialization function once Webview has loaded.</span></li>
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

NSString \*js = [NSString stringWithFormat: @"InitializeCountly('%@');", CountlyDeviceInfo.sharedInstance.deviceID];
[myWebView stringByEvaluatingJavaScriptFromString:js];</code></pre></div>
</div><h2 id="h_01HBKQE8YQMM3RVR1H4XG65NQB">Tracking Users with Javascript Disabled</h2><p><span style="font-weight: 400;">In some cases, a user might have JavaScript disabled, meaning normal ways of tracking those users will prove ineffective. In such a case, you may use the transparent 1px x 1px image hosted on your Countly server as reporting the URL and report all the same </span><a href="https://api.count.ly/api/core/bulk/ingestion"><span style="font-weight: 400;">parameters as all the SDKs have been described here</span></a><span style="font-weight: 400;">.</span></p><p><span style="font-weight: 400;">Assuming your Countly is hosted at domain.com and the app_key is "12345", the default setup should look like this:</span></p><pre class="wysiwyg-code-block"><code class="language-xml">&lt;noscript&gt;&lt;img src='http://domain.com/pixel.png?app_key=12345&amp;begin_session=1'/&gt;&lt;/noscript&gt;</code></pre><p><span style="font-weight: 400;">Simply place it anywhere in your HTML code and it should only work if JavaScript is disabled, which means SDK tracking won't work.</span></p><p><span style="font-weight: 400;">This would then track how many total sessions there are in where users have JavaScript disabled. The server will attach the device_id as a no_js by default and add the user profile name as ‘No JS’, so you may easier identify how many users without JavaScript you have.</span></p><p><span style="font-weight: 400;">However, as mentioned before, this accepts any parameters as a normal SDK endpoint does. Thus, if you dynamically generate data via the server, you may also dynamically generate this URL to provide information that you have about the user. That might be the device_id parameter (for identification), OS, OS version, and any other metrics or information you have, as for example</span></p><pre class="wysiwyg-code-block"><code class="language-xml">&lt;noscript&gt;&lt;img src='http://domain.com/pixel.png?app_key=12345&amp;device_id=test@test.com&amp;begin_session=1&amp;metrics={"_os":"Android", "_os_version":"4.1"}'/&gt;&lt;/noscript&gt;</code></pre><h2 id="h_01HBKQE8YQ1ZP1PZXXNAKJWFSH">Multiple Trackers on the Same Domain</h2><p><span style="font-weight: 400;">Sometimes you would like to track different parts of the same domain/website as separate applications.</span></p><p><span style="font-weight: 400;">If you just instantiate the Countly SDK in both places, but with different app IDs, then both of their continuous storages will clash storing information for both apps. There are times when this is exactly what you would like to have happen. Generally, it’s function will share a device_id, and although they might be storing requests together, each will be sent to a different app on the same server.</span></p><p><span style="font-weight: 400;">However, there are situations where you would like to keep them completely separate. To do so you will need to provide a namespace for the different trackers to keep their local storages from clashing.</span></p><p><span style="font-weight: 400;">Simply providing a <strong>namespace </strong>as the init option will suffice.</span></p><div class="tabs">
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
</div><h2 id="h_01HBKQE8YQVAT419MMVF6DT75Z">Cross Website/Domain Tracking</h2><p><span style="font-weight: 400;">You will need to use the same device_id value on the same user in both places to track the same user across different websites or domains.</span></p><p><span style="font-weight: 400;">This may be achieved by passing the device ID as a URL parameter when transferring a user from one website/domain to the other.</span></p><p><span style="font-weight: 400;"><strong>Simply take the device ID value from Countly.device_id and pass it as a URL parameter named cly_device_id as follows: </strong></span><a href="http://newdomain.com/?cly_device_id=your-user-device-id"><span style="font-weight: 400;"><strong>http://newdomain.com/?cly_device_id=your-user-device-id.</strong></span></a></p><h2 id="h_01HBKQE8YQPHFS7P6RJKRZ2Z5K">Tracked Cookie List and Explanations</h2><p>By default, Countly Web SDK uses local storage to keep information between page views, but if local storage is not available, Web SDK will try to fallback to cookies.</p><ul>
<li data-list-item-id="ee9ea22aeadaefaabae46b276835bcd34">
<strong>cly_queue</strong> - a queue of requests that will be made to the server and acknowledged</li>
<li data-list-item-id="eb7f0837ad982575ef0913cc3752ef4de">
<strong>cly_event</strong> - a queue of events reported by SDK</li>
<li data-list-item-id="e639d46087f0f56185f1747f97ada7885">
<strong>cly_remote_configs</strong> - cached remote config from server</li>
<li data-list-item-id="e4a634e280ae734f9d094eef604e362fc">
<strong>cly_ignore</strong> - ignore the user and do not track anything if this is set to true</li>
<li data-list-item-id="e9153c561c3143bddb8f66e686e2868d8">
<strong>cly_id</strong> - current user's device id</li>
<li data-list-item-id="e32c841d5651b314e7010f866135dee43">
<strong>cly_cmp_id</strong> - last campaign id user came from</li>
<li data-list-item-id="ef2911fd5c3f245925174d40cc2601ed1">
<strong>cly_cmp_uid</strong> - user identifier for last campaign</li>
<li data-list-item-id="eb0bcd0b39ec372e461a632ae4f034e4c">
<strong>cly_session</strong> - timestamp when the last session started so we would not call begin_session on each page load</li>
<li data-list-item-id="e291fff69d8409aae98783e1a4e31edf1">
<strong>cly_token</strong> - token passed for retrieving heat map data from the server</li>
<li data-list-item-id="e04fe62a11b1b3e437997c025bffc07d7">
<strong>cly_old_token</strong> - to detect token expiration and reset for action map data</li>
</ul><h2 id="h_01HBKQE8YQCCQRYMYK9BRYS3XQ">Multi Instancing</h2><p>You can initialize Countly multiple times at the same page with different app keys to send information to different apps you own and gather data with higher flexibility and precision. These new instances have all functionality of Countly but depending on your init configuration they would behave differently. You can attach different events to different Countly instances to send events to specific applications even from the same button trigger or much more. A simple integration example would be:</p><div class="tabs">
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
});

    </code></pre></div>
</div><h2 id="h_01HBKQE8YQM18GWZJ1YDPHSZTN">SDK Internal Limits</h2><p>Countly is highly customizable and let's you take a huge part at the control of the system in multiple ways. From customizing segmentation values to changing event keys great liberty comes with the cost of great responsibility. As a sanity check measure Countly relies on internal limits to get a hold of the free flow of values, keys, character and more. These internal limits are again customizable at initialization and current limits and their default values are as follows:</p><ul>
    <li>
      <strong>maxKeyLength</strong> - 128 chars. Keys that exceed this limit
      will be truncated.
    </li>
    <ul>
      This is used for setting the maximum size of all string keys including:
      <li>- event names</li>
      <li>- view names</li>
      <li>- custom trace key name (APM)</li>
      <li>- custom metric key (apm)</li>
      <li>- segmentation key (for all features)</li>
      <li>- custom user property</li>
      <li>
        - custom user property keys that are used for property modifiers
        (mul, push, pull, set, increment, etc)
      </li>
    </ul>
    <li>
      <strong>maxValueSize</strong> - 256 chars. Values that exceed this limit
      will be truncated.
    </li>
    <ul>
      This is used for setting the maximum size of all values in key-value
      pairs including:
      <li>- segmentation value in case of strings (for all features)</li>
      <li>- custom user property string value</li>
      <li>
        - user profile named key (username, email, etc) string values. Except
        "picture" field, that has a limit of 4096 chars
      </li>
      <li>
        - custom user property modifier string values. For example, for modifiers
        like "push", "pull", "setOnce", etc.
      </li>
      <li>- breadcrumb text</li>
      <li>
        - manual feedback widget reporting fields (reported as event)
      </li>
      <li>- rating widget response (reported as event)</li>
    </ul>
    <li>
      <strong>maxSegmentationValues</strong> - 100 dev entries. Entries that
      exceed this limit will be removed.<br>
      To set the maximum amount of custom segmentation that can be recorded
      in one event.
    </li>
    <li>
      <strong>maxBreadcrumbCount</strong> - 100 entries. If the limit is exceeded,
      the oldest entry will be removed.<br>
      To limit the amount of breadcrumbs that can be recorded before the oldest
      one is deleted from the logs.
    </li>
    <li>
      <strong>maxStackTraceLinesPerThread</strong> - 30 lines. Lines that exceed
      this entry will be removed.<br>
      Sets the maximum number of stack trace lines that can be recorded per
      thread.
    </li>
    <li>
      <strong>maxStackTraceLineLength</strong> - 200 chars. Lines that exceed
      this limit will be truncated.<br>
      This can set the maximum number of characters that is allowed per stack
      trace line. This also limits the crash message length.
    </li>
  </ul><p>To change these default values all you have to do is to set the properties during the initialization:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.debug = false;
Countly.app_key = "YOUR_APP_KEY";
Countly.device_id = "1234-1234-1234-1234";
Countly.url = "https://try.count.ly";
Countly.max_key_length = 500;
Countly.max_value_size = 12;
Countly.max_segmentation_values = 23;
Countly.max_breadcrumb_count = 80;
Countly.max_stack_trace_lines_per_thread = 50;
Countly.max_stack_trace_line_length = 300;
</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
    debug:false,
    app_key:"YOUR_APP_KEY",
    device_id:"1234-1234-1234-1234",
    url: "https://try.count.ly",
    max_key_length: 500,
    max_value_size: 12,
    max_segmentation_values: 23,
    max_breadcrumb_count: 80,
    max_stack_trace_lines_per_thread: 50,
    max_stack_trace_line_length: 300
});</code></pre></div>
</div><h2 id="h_01HBKQE8YQ4R2YWAMCSARNHBS3">Setting Maximum Request Queue Size</h2><p>When you initialize Countly, you can specify a value for the queue_size flag. This flag limits the number of requests that can be stored in the request queue when the Countly server is unavailable or experiencing connection problems.</p><p>If the server is down, requests sent to it will be queued on the device. If the number of queued requests becomes excessive, it can cause problems with delivering the requests to the server, and can also take up valuable storage space on the device. To prevent this from happening, the queue_size flag limits the number of requests that can be stored in the queue.</p><p>If the number of requests in the queue reaches the queue_size limit, the oldest requests in the queue will be dropped, and the newest requests will take their place. This ensures that the queue doesn't become too large, and that the most recent requests are prioritized for delivery.</p><p>If you do not specify a value for the queue_size flag, the default setting of 1,000 will be used.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.queue_size = 5000;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
    app_key:"YOUR_APP_KEY",
    url: "https://try.count.ly",
    queue_size: 5000
});</code></pre></div>
</div><h2 id="h_01HBKQE8YQWBTAFG3K5YMAX8YD">UTM Tags</h2><p>If you are providing possible users links to your website, and if you would like to track those users who have clicked those links, you can do so by using some utm tags within your links and Countly web SDK would recognize and record these users for you.</p><p>The web SDK offers you two options to set these tags in your links. First you can use the default tags that has been set to be recognized by the SDK by default. These tags are 'source', 'medium', 'campaign', 'term' and 'content'. If you add any or all of these tags into your links as query Countly would recognize and record them accordingly. An example usage of the default tags is as follows:</p><pre class="wysiwyg-code-block"><code class="language-javascript">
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
</div><p>The values you have provided will be captured and stored as user properties, under the keys 'utm_source', 'utm_medium', 'utm_campaign', 'utm_term' and 'utm_content' if you have used the default tags or as 'utm_yourCustomTag1', 'utm_yourCustomTag1'... if you have used custom tags, together with the corresponding user when a user clicks that link. This will enable you to segment users in all places around the dashboard, where granular data is used and segmentation capabilities are provided.</p><h2 id="h_01HBKQE8YQV9SS0RGAH7KHK4KF">GA Adapter</h2><p>If you are using Google Universal Analytics in your website and you would also like to integrate Countly to your project, GA Adapter plugin can help you send your Google Analytics data also to your Countly server without any extra integration. This plugin will recognize your Google Analytics data and convert them into Countly events and send it to your server, so you can observe your analytics data from your Countly dashboard with ease.</p><p>There are 3 steps you have to follow to enable the GA Adapter plugin:</p><ol>
<li data-list-item-id="e992f6d910bffdf18d40ee5a18dde3c9a">First integrate Countly into your project (You can reach details from <a href="https://support.count.ly/hc/en-us/articles/360037441932-Web-analytics-JavaScript-#minimal-setup">here</a>)</li>
<li data-list-item-id="eb6c7e74f3d4def6cb8eac41ca84df0a1">Then declare the plugin script before your Google Analytics implementation block</li>
<li data-list-item-id="ee1335bce660c0e4181f0b9936aa451b6">Finally, add 'CountlyGAAdapter();' into your Google Analytics snippet</li>
</ol><p>A simple implementation would look something like this:</p><div><pre class="wysiwyg-code-block"><code class="language-xml">// ...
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
</div><h1 id="h_01HBKQE8YRJK1CPV31WMX74R3E">FAQ</h1><h2 id="h_01HBKQE8YSVHP6A9F2AZERTPZT">Can I integrate Countly Web SDK to my TypeScript Project</h2><p>TypeScript is a strict syntactical superset of JavaScript. It helps you catch errors early by adding static typing to the language. It compiles down to basic JavaScript so it can be used anywhere JavaScript can run, whether Node.js or browser.</p><p>Countly Web SDK is written in basic JavaScript so it is compatible with your TypeScript projects by enabling allowJs in your project's tsconfig.json file. However as we use javascript features that can run in the browser, your project must also be runnable on the browser.</p><h2 id="h_01HBKQE8YSTH7XE1GJNXSWK6V8">Ignoring your own bots</h2><p>The default behavior of Countly Web SDK is to ignore bots crawling your site to provide you a more accurate user analytics data. However, Countly can't detect and block all bots crawling the internet as we use the userAgent string to detect bots and spammy bots can hide by providing conventional UserAgent. However, this is not the case for a bot that you have created your own.</p><p>To include your bots to be also ignored by the Countly Web SDK you have to include 'CountlySiteBot' in your userAgent string. This enables your SDK to recognize your bot as one of the bots to be ignored and the SDK would stop recording data for your bot.</p><h2 id="h_01HBKQE8YSFFFEPZ3GZX0BJDF0">Why aren’t I able to see AngularJS errors on the Countly dashboard?</h2><p>AngularJs swallows errors by default. You will need to extend Angular's <code>$exceptionHandler</code> to call <code>Countly.log_error()</code>. For more information, <a href="https://www.bennadel.com/blog/2542-logging-client-side-errors-with-angularjs-and-stacktrace-js.htm">see this blog post</a>.</p>