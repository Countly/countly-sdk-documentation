---
title: "NodeJS (21.11.0)"
id: 6577856570137
url: https://support.countly.com/hc/en-us/articles/6577856570137-NodeJS-21-11-0
section: "SDK Archive"
edited_at: 2026-10-30T20:42:56Z
---

<p>This documentation shows how to use Countly NodeJS SDK to track your nodejs running device or server, like tracking your API. It applies to the SDK version 21.11.0.</p><style>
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
  </style><div class="callout callout--info">
<p class="callout__title"><span class="wysiwyg-font-size-large"><strong>Older documentation</strong></span></p>
<p>To access the documentation for version 20.11 and older, click <a href="https://support.count.ly/hc/en-us/articles/4410672825881" target="blank">here</a>.</p>
</div><p>Before starting, for those who have examined our mobile SDKs - we can tell that events or tags that are used in mobile SDKs are quite similar to those we use in Javascript code. For example, it's possible to modify custom property values of user details, with modification commands like inc, mul, max, or min. Likewise, any event can be sent with segmentation easily.</p><div class="callout callout--info">
<p class="callout__title"><span class="wysiwyg-font-size-large"><strong>What is an APP KEY?</strong></span></p>
<p>You'll see APP_KEY definition above. This key is generated automatically when you create a website for tracking on Countly dashboard. Note that APP KEY is different from API KEY, which is used to send data via API calls.</p>
<p>To retrieve your APP_KEY, go to Management -&gt; Applications and select your app, and you will see App Key field. For more information on how to acquire your application key (APP_KEY) and server URL, please check <a href="https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#acquiring-your-application-key-and-server-url%E2%80%9D.">here</a>.</p>
</div><div class="img-container"><img src="https://count.ly/images/guide/XmwUJ7VZSF2GConV76xY_app_key.png"></div><h1 id="h_01HBFX7GP07MYC0ASQNWYJBR06">Adding the SDK to the project</h1><p>To add the SDK to your project, you would use a command similar to these:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">npm</span> <span class="tabs-link">yarn</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-shell">npm install countly-sdk-nodejs</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-shell">yarn add countly-sdk-nodejs</code></pre></div>
</div><p>Example setup would look like this:</p><pre class="wysiwyg-code-block"><code class="language-javascript">var Countly = require('countly-sdk-nodejs');

Countly.init({
    app_key: "{YOUR-API-KEY}",
    url: "https://API_HOST/",
    debug: true
});


Countly.begin_session();</code></pre><div class="callout callout--info">
<p class="callout__title"><span class="wysiwyg-font-size-large"><strong>Which API HOST name should I use to send data to?</strong></span></p>
<p>If you are using Countly Enterprise trial servers use <code>https://try.count.ly</code>, <code>https://us-try.count.ly</code> or <code>https://asia-try.count.ly</code>. Basically the domain you are accessing your trial dashboard from.</p>
<p>If you use Countly Lite and Countly Enterprise, use your own domain name or IP address like <a href="https://example.com">https://example.com</a> or <a href="https://IP">https://IP</a> (if SSL is setup).</p>
</div><p>Now you can make event calls like:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.add_event({
    "key": "in_app_purchase",
    "count": 3,
    "sum": 2.97,
    "dur": 1000,
    "segmentation": {
        "app_version": "1.0",
        "country": "Germany"
    }
});</code></pre><h2 id="h_01HBFX7GP06HEMMEGJK8TWY4DQ">Setup properties</h2><p>Here are the properties you can setup on Countly initialization</p><ul>
<li data-list-item-id="e009d48205767e8b279d4b22776ba573a">
<strong>app_key</strong> - mandatory, app key for your app created in Countly</li>
<li data-list-item-id="ebf47f7ebc9dedd55dbfe033cd0125553">
<strong>device_id</strong> - to identify a visitor, will be auto generated if not provided</li>
<li data-list-item-id="e6e5eb6fc0d4eb5fe87deb3ae79fcd2c4">
<strong>url</strong> - your Countly server url (default: "https://cloud.count.ly"), you must use your own server URL here</li>
<li data-list-item-id="e8af7543211c9615c8d275a2f3a00d41a">
<strong>app_version</strong> - (optional) the version of your app or website</li>
<li data-list-item-id="e2a00ddf78e11a385e8da58de6a0986aa">
<strong>country_code</strong> - (optional) country code for your visitor</li>
<li data-list-item-id="e5fa397d2b632c2a2d56cd6b3a8015798">
<strong>city</strong> - (optional) name of the city of your visitor</li>
<li data-list-item-id="e47eb99b5608e0740b1bf131503bad9e6">
<strong>ip_address</strong> - (optional) ip address of your visitor</li>
<li data-list-item-id="ebcd8e36e43c4beb3cdc9730ed6230f40">
<strong>debug</strong> - output debug info into console (default: false)</li>
<li data-list-item-id="ea5f9766afe977dca20d02deb3ad6f509">
<strong>interval</strong> - set an interval how often to check if there is any data to report and report it (default: 500 ms)</li>
<li data-list-item-id="e521e2d0d0d6c48d19c90901d94ea14e1">
<strong>fail_timeout</strong> - set time in seconds to wait after failed connection to server (default: 60 seconds)</li>
<li data-list-item-id="ef4479cd263a34850ad3a52ccfdd3e543">
<strong>session_update</strong> - how often in seconds should session be extended (default: 60 seconds)</li>
<li data-list-item-id="e4168725830b2891d3ca26747ed8752e3">
<strong>max_events</strong> - maximum amount of events to send in one batch (default: 10)</li>
<li data-list-item-id="e81d29741d6a5e3057fd673032ebc2b7a">
<strong>force_post</strong> - force using post method for all requests (default: false)</li>
<li data-list-item-id="e0c39739c94caaaa0e43b54b1d78d3a44">
<strong>storage_path</strong> - where SDK would store data, including id, queues, etc (default: "../data/")</li>
<li data-list-item-id="ef28779e3440e76a46bdf6f6badd49613">
<strong>require_consent</strong> - pass true if you are implementing GDPR compatible consent management. It would prevent running any functionality without proper consent (default: false)</li>
<li data-list-item-id="e3223a10b541dcbe4ca233d4b62db97d3">
<strong>remote_config</strong> - Enable automatic remote config fetching, provide callback function to be notified when fetching done (default: false)</li>
<li data-list-item-id="e8b167eaa6c7bd1115939902f75e2c0cd">
<strong>http_options</strong> - function to get http options by reference and overwrite them, before running each request</li>
<li data-list-item-id="e000b032ac4ee3559cff73ec93b54da8c">
<strong>max_logs</strong> - maximum amount of breadcrumbs to store for crash logs (default: 100)</li>
<li data-list-item-id="e753372d86f7f4e4838f1351d1c5a9328">
<strong>metrics</strong> - provide for this user/device, or else will try to collect what's possible</li>
</ul><p>Setting up properties in Countly NodeJS SDK is as follows (if you have your own server, use it instead of try.count.ly):</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
    debug:false,
    app_key:"YOUR_APP_KEY",
    device_id:"1234-1234-1234-1234",
    url: "https://try.count.ly",
    app_version: "1.2",
    country_code: "LV",
    city: "Riga",
    ip_address: "83.140.15.1",
    http_options: function(options){
        options.headers["user-agent"] = "Test";
    },
    metrics:{
        _os: "Ubuntu",
        _os_version: "16.04",
        _device: "aws-server"
    }
});</code></pre><p>Sometimes just turning on the logs during the initialization is all you really need. But sometimes you might want to see the logs only for a small time frame or some particular operation. In those situations you can simply use setLoggingEnabled function to turn the logs on or off as you wish, just like this:</p><pre class="wysiwyg-code-block"><code class="language-javascript">//to turn on the logs
Countly.setLoggingEnabled(true);

//some code in between
//&lt;...&gt;

//to turn off the logs
Countly.setLoggingEnabled(false);</code></pre><h1 id="h_01HBFX7GP0CXHA07JAPSD0T96Z">Crash reporting</h1><p>Countly also provides a way to track NodeJS errors on your server.</p><p>To automatically capture and report Javascript errors on your server, call the following function:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_errors()</code></pre><p>You can additionally add more segments or properties/values to track with error reports, by providing an object with key/values to add to error reports.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_errors({
  "facebook_sdk": "2.3",
  "jquery": "1.8"
})</code></pre><p>Apart from reporting unhandled errors automatically, you can also report handled exceptions to server too, so you can figure out how and even if you need to handle them later on. And optionally you can again provide custom segments to be used in the report (or use the ones provided with <strong>track_error</strong> method as default ones)</p><p><strong>Countly.log_error(error, segments);</strong></p><pre class="wysiwyg-code-block"><code class="language-javascript">try{
  //do something here
}
catch(ex){
  //report error to Countly
  Countly.log_error(ex);
}</code></pre><p>To better understand what happened prior to getting an error, you can leave out breadcrumbs through out the code, on different actions. This breadcrumb will be then combined in single log and reported to server too.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.add_log("user clicked button a");</code></pre><h1 id="h_01HBFX7GP0Y2G8EN7NFPF970ED">Events</h1><h2 id="h_01HBFX7GP0AZ8V4NE9Y24SZ5PZ">Adding an event</h2><p>An event is a way to track any custom actions or other data you want to track from your website. You can also provide segments to be able to view breakdown of action by provided segment values.</p><p>An event consists of Javascript object with keys: * key - the name of the event (mandatory) * count - number of events (default: 1) * sum - sum to report with event (optional) * dur - duration to report with event (optional) * segmentation - an object with key/value pairs to report with event as segments</p><p>Here is an example of adding an event with all possible properties:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.add_event({
  "key": "click",
  "count": 1,
  "sum": 1.5,
  "dur": 30,
  "segmentation": {
    "key1": "value1",
    "key2": "value2"
  }
});</code></pre><div class="callout callout--warning">
<p class="callout__title"><span class="wysiwyg-font-size-large"><strong>Data passed should be in UTF-8</strong></span></p>
<p>All data passed to Countly instance via SDK or API should be in UTF-8.</p>
</div><h2 id="h_01HBFX7GP0DMHGX4RXR9TPYGYZ">Timed Events</h2><p>You can report time or duration with every event by providing <strong>dur</strong> property of the events object. But if you want, you can also let Web SDK to track duration of some specific event for you, you can use <strong>start_event</strong> and <strong>end_event</strong> methods.</p><p>Firstly you can start tracking event time by providing name of the event (which later on will be used as key for event object)</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.start_event("timedEvent")</code></pre><p>Countly will internally mark the start of event and will wait until you end event with <strong>end_event</strong> method, setting up <strong>dur</strong> property based on how much time has passed since <strong>start_event</strong> for same event name was called.</p><pre class="wysiwyg-code-block"><code class="language-javascript">//end event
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
});</code></pre><h1 id="h_01HBFX7GP0QGTHWM3K2W65ZXG3">Session</h1><h2 id="h_01HBFX7GP0RS33B05XEJQTY0YB">Beginning a session</h2><p>This method would allow you to control sessions manually. Use it only, if you don't call track_sessions method.</p><p>If <strong>noHeartBeat</strong> is true, then Countly SDK won't extend session automatically, and you would need to do that manually.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.begin_session(noHeartBeat);</code></pre><h2 id="h_01HBFX7GP0NDAXAARG7YP421YN">Extending a session</h2><p>By default (if <strong>noHeartBeat</strong> was not provided in <strong>begin_session</strong>) Countly SDK will extend session itself, but if you chose not to, then you can extend is using this method and provide seconds since last call <strong>begin_session</strong> or <strong>session_duration</strong> call, whatever was the last one.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.session_duration(sec)</code></pre><h2 id="h_01HBFX7GP0FBVXD1K79W2BB056">Ending a session</h2><p>When visitor is leaving your app or website, you should end his session with this method, optionally providing amount of seconds since last <strong>begin session</strong> or <strong>session_duration</strong> calls, whatever was the last one.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.end_session(sec)</code></pre><h1 id="h_01HBFX7GP0DR99DFSTHKJ5072D">View tracking</h1><p>This method allows you to track different parts of your application, called views. You can track how much time is spent on each part of the application.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_view("viewname");</code></pre><p>And optionally, as the third parameter, you can provide view segments (key/value pairs) to track together with the view. There is a list of reserved segment keys that should not be used:</p><ul>
<li data-list-item-id="e188c47d32a6f4eefd023dc2a995c0084">start</li>
<li data-list-item-id="e22dc148ea06af52cbb05dc34aa482b37">visit</li>
<li data-list-item-id="ec9e2a7550e2067df45dc4e01bc115319">bounce</li>
<li data-list-item-id="ec66a3399512f0937f1455a48a847d04f">end</li>
<li data-list-item-id="e4bb95a10e91165c172f095cf9ad3368a">name</li>
<li data-list-item-id="e44932441809ac92c3f053d287f95c5a9">domain</li>
<li data-list-item-id="e92edc6c1c20849839736d315e5443806">view</li>
<li data-list-item-id="e8f6c97dfe748bdbd6df377ffdddafbf3">segment</li>
<li data-list-item-id="e6a52cba84f51ce158b32000424cf9d55">platform</li>
</ul><pre class="wysiwyg-code-block"><code class="language-javascript">//Provide view segments
Countly.track_view("viewname", {theme:"red", mode:"fullscreen"});</code></pre><h1 id="h_01HBFX7GP05DV0T6N1NSTSH95Y">Device ID management</h1><p>In some cases you may want to change the ID of the user/device that you provided or Countly generated automatically, for example, when user was changed.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.change_id("myNewId");</code></pre><div class="callout callout--warning"><p><span style="font-weight: 400;">If device ID is changed without merging and consent was enabled, all previously given consent will be removed. This means that all features will cease to function until new consent has been given again for that new device ID.</span></p></div><p>In some cases, you may also need to change user's device ID in a way, that server will merge data of both user IDs (existing and new ID you provided) on the server, eg when user used website without authenticating and have recorded some data, and then authenticated and you want to change ID to your internal id of this user, to keep tracking it across multiple devices.</p><p>This call will merge any data recorded for current ID and save it as user with new provided ID.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.change_id("myNewId", true);</code></pre><h1 id="h_01HBFX7GP06SECD7ZHX0X0VX6V">User feedback</h1><p>If there is any way you can get some user feedback, there is not a simple method to report collected data to Countly.</p><pre class="wysiwyg-code-block"><code class="language-javascript">//user feedback
Countly.report_feedback({
    widget_id:"1234567890",
    contactMe: true,
    rating: 5,
    email: "user@domain.com",
    comment: "Very good"
});</code></pre><p> </p><h1 id="h_01HBFX7GP0VFWWE7MET7TWY7DA">User profiles</h1><h2 id="h_01HBFX7GP0T5HZV983RKMCVY86">User details</h2><p>If you have any details about the user/visitor, you can provide Countly with that information. This will allow you track each and specific user on "User Profiles" tab, which is available with <a href="http://count.ly/enterprise-edition">Countly Enterprise</a>.</p><p>The list of possible parameters you can pass is:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.user_details({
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
 });</code></pre><h2 id="h_01HBFX7GP0WYMJ1CB7A6P4ZVHV">Modifying custom data</h2><p>Additionally you can do different manipulations on custom data values, like increment current value on server or store array of values under same property.</p><p>Below is the list of available methods:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.userData.set(key, value) //set custom property
Countly.userData.set_once(key, value) //set custom property only if property does not exist
Countly.userData.increment(key) //increment value in key by one
Countly.userData.increment_by(key, value) //increment value in key by provided value
Countly.userData.multiply(key, value) //multiply value in key by provided value
Countly.userData.max(key, value) //save max value between current and provided
Countly.userData.min(key, value) //save min value between current and provided
Countly.userData.push(key, value) //add value to key as array element
Countly.userData.push_unique(key, value) //add value to key as array element, but only store unique values in array
Countly.userData.pull(key, value) //remove value from array under property with key as name
Countly.userData.save() //send userData to server</code></pre><h1 id="h_01HBFX7GP1R0Z49NA9J9QXBXPN">Application Performance Monitoring</h1><p>You can report a trace using <strong>report_trace</strong> method. Contents of it depend on which trace you report.</p><p>Here is an example of how to report network trace:</p><pre class="wysiwyg-code-block"><code class="language-javascript">//report network trace
Countly.report_trace({
    type: "network", //device or network
    name: "/some/endpoint", //use name to identify trace and group them by
    stz: 1234567890123, //start timestamp in miliseconds
    etz: 1234567890123, //end timestamp in miliseconds
    app_metrics: {
        response_time: 1000,
        response_code: 200,
        response_payload_size: 12345,
        request_payload_size: 5432
    }
});</code></pre><p> And here is an example of device trace:</p><pre class="wysiwyg-code-block"><code class="language-javascript">//user built in method to report app start time
Countly.report_app_start();

//or report device trace manually
Countly.report_trace({
    type: "device", //device or network
    name: "My App", //use name to identify trace and group them by
    stz: 1234567890123, //start timestamp in miliseconds
    etz: 1234567890123, //end timestamp in miliseconds
    app_metrics: {
        duration: 1000,
    }
});</code></pre><p>Or you can report any custom traces to provide duration:</p><pre class="wysiwyg-code-block"><code class="language-javascript">//or report device trace manually
Countly.report_trace({
    type: "device", //device or network
    name: "Some process we launched", //use name to identify trace and group them by
    stz: 1234567890123, //start timestamp in miliseconds
    etz: 1234567890123, //end timestamp in miliseconds
    app_metrics: {
        duration: 1000,
    }
});</code></pre><h1 id="h_01HBFX7GP1WDDBGZ70RBXHFEER">Other features and notes</h1><h2 id="h_01HBFX7GP19TN2D92WW1DKJZYX">Attribution</h2><p>When using Countly attribution analytics, you can also report conversion to Countly server, like for example when visitor purchased something or registered.</p><p>Note: that conversion for each user may be reported only once, all other conversions will be ignored for this same user</p><pre class="wysiwyg-code-block"><code class="language-javascript">//or provide campaign id yourself
Countly.report_conversion("MyCampaignID");</code></pre><h2 id="h_01HBFX7GP1K17700CF6WH5E8KC">Make raw request</h2><p>Sometimes if you are switching between users a lot, or changing some other data, which is hard to handle over multiple processes, etc. You can simply make a raw request with all possible SDK parameters described in <a href="https://api.count.ly/api/core/bulk/ingestion" target="_blank" rel="noopener noreferrer">API reference</a></p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.request({
  app_key:"somekey",
  devide_id:"someid",
  events:"[{'key':'val','count':1}]",
  metrics:"{'_os':'Linux'}",
  begin_session:1
});</code></pre><h2 id="h_01HBFX7GP1KBFBRGTMTBWPNST0">SDK Internal Limits</h2><p>Countly is highly customizable and let's you take a huge part at the control of the system in multiple ways. From customizing segmentation values to changing event keys great liberty comes with the cost of great responsibility. As a sanity check measure Countly relies on internal limits to get a hold of the free flow of values, keys, character and more. These internal limits are again customizable at initialization and current limits and their default values are as follows:</p><ul>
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
      <strong>maxSegmentationValues</strong> - 30 dev entries. Entries that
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
  </ul><p>To change these default values all you have to do is to set the properties during the initialization:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
    app_key:"YOUR_APP_KEY",
    url: "https://try.count.ly",
    max_key_length: 500,
    max_value_size: 12,
    max_segmentation_values: 23,
    max_breadcrumb_count: 80,
    max_stack_trace_lines_per_thread: 50,
    max_stack_trace_line_length: 300
});</code></pre><p> </p>