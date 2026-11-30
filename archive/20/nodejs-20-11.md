---
title: "NodeJS (20.11)"
id: 4410672825881
url: https://support.countly.com/hc/en-us/articles/4410672825881-NodeJS-20-11
section: "SDK Archive"
edited_at: 2026-10-30T20:43:05Z
---

<p>This documentation shows how to use Countly NodeJS SDK to track your nodejs running device or server, like tracking your API.</p><style>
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
  </style><p>Before starting, for those who have examined our mobile SDKs - we can tell that events or tags that are used in mobile SDKs are quite similar to those we use in Javascript code. For example, it's possible to modify custom property values of user details, with modification commands like inc, mul, max, or min. Likewise, any event can be sent with segmentation easily.</p><div class="callout callout--info">
<h3 class="callout__title" id="h_01HBJFVGMQSZ254Q64N9933H5P">What is an APP KEY?</h3>
<p>You'll see APP_KEY definition above. This key is generated automatically when you create a website for tracking on Countly dashboard. Note that APP KEY is different from API KEY, which is used to send data via API calls.</p>
<p>To retrieve your APP_KEY, go to Management -&gt; Applications and select your app, and you will see App Key field</p>
</div><div class="img-container"><img src="https://count.ly/images/guide/XmwUJ7VZSF2GConV76xY_app_key.png"></div><h1 id="h_01HBJFVGMQAWKCKJ85AV28AYHS">Setting up</h1><p>To add the SDK to your project, you would use a command similar to these:</p><div class="tabs">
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
<h3 class="callout__title" id="h_01HBJFVGMQMXRMY4BHE8RZ368D">Which API HOST name should I use to send data to?</h3>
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
});</code></pre><h1 id="h_01HBJFVGMQQR0K654GVY5K36X1">Setup properties</h1><p>Here are the properties you can setup on Countly initialization</p><ul>
<li data-list-item-id="efdc12829fd8e41ce75e1735dc038f92d">
<strong>app_key</strong> - mandatory, app key for your app created in Countly</li>
<li data-list-item-id="e4507cc92bbb63a54b4fff657d269990c">
<strong>device_id</strong> - to identify a visitor, will be auto generated if not provided</li>
<li data-list-item-id="ecaf5601106d3590b21004b1320cd718b">
<strong>url</strong> - your Countly server url (default: "https://cloud.count.ly"), you must use your own server URL here</li>
<li data-list-item-id="e33ce357dba8d64751a7aec16f856bcb6">
<strong>app_version</strong> - (optional) the version of your app or website</li>
<li data-list-item-id="eadfbab2a30622e000172676bfe2b6eeb">
<strong>country_code</strong> - (optional) country code for your visitor</li>
<li data-list-item-id="e5e3843d915a97f594e8d6a88162ec582">
<strong>city</strong> - (optional) name of the city of your visitor</li>
<li data-list-item-id="eab8835372199db5e1e0b9c57add5f61d">
<strong>ip_address</strong> - (optional) ip address of your visitor</li>
<li data-list-item-id="e2a981a3b4415df786a90be4eb3d0e5a3">
<strong>debug</strong> - output debug info into console (default: false)</li>
<li data-list-item-id="ea37691da17d5ce4c417abb5f48de5206">
<strong>interval</strong> - set an interval how often to check if there is any data to report and report it (default: 500 ms)</li>
<li data-list-item-id="e5838a0912614caa3ca63ce84692ceda0">
<strong>fail_timeout</strong> - set time in seconds to wait after failed connection to server (default: 60 seconds)</li>
<li data-list-item-id="e28ee7ea885075a8d162dc79a4be45ab9">
<strong>session_update</strong> - how often in seconds should session be extended (default: 60 seconds)</li>
<li data-list-item-id="efa8d5d032b57313546964a01b5065b9e">
<strong>max_events</strong> - maximum amount of events to send in one batch (default: 10)</li>
<li data-list-item-id="e0c0c235f589303e82bda6a3dfb73f6b3">
<strong>force_post</strong> - force using post method for all requests (default: false)</li>
<li data-list-item-id="ea4df47fed7c8dbe3a8a9c4ab4c1c5cd8">
<strong>storage_path</strong> - where SDK would store data, including id, queues, etc (default: "../data/")</li>
<li data-list-item-id="ec13b9778b001639227973cf2ac86cce4">
<strong>require_consent</strong> - pass true if you are implementing GDPR compatible consent management. It would prevent running any functionality without proper consent (default: false)</li>
<li data-list-item-id="ecf9932237d01e201e9dba3d56a3d1a29">
<strong>remote_config</strong> - Enable automatic remote config fetching, provide callback function to be notified when fetching done (default: false)</li>
<li data-list-item-id="e9167112f84c2e354924d72dff34e70cf">
<strong>http_options</strong> - function to get http options by reference and overwrite them, before running each request</li>
<li data-list-item-id="e11bcd3be753fbf6aa5a9350abe5be1b7">
<strong>max_logs</strong> - maximum amount of breadcrumbs to store for crash logs (default: 100)</li>
<li data-list-item-id="e071180145552dda6c327bbdfd6ec32a6">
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
});</code></pre><h1 id="h_01HBJFVGMQR56YQ9047TX6RBXZ">Helper methods</h1><p>Helper methods created to allow you easily track most common actions</p><h3 id="h_01HBJFVGMQV1QGZE6ZWXYJZPES">Track Views</h3><p>This method allows you to track different parts of your application, called views. You can track how much time is spent on each part of the application.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_view("viewname");</code></pre><p>And optionally, as the third parameter, you can provide view segments (key/value pairs) to track together with the view. There is a list of reserved segment keys that should not be used:</p><ul>
<li data-list-item-id="e2a4087dea1bf593e6b1ce5c63d91f8fb">start</li>
<li data-list-item-id="e530c1656eac9a591b2f82fb79fbbe91b">visit</li>
<li data-list-item-id="ef511b559d49ec1db219cb87ee3089af1">bounce</li>
<li data-list-item-id="ee00b2808d43a0d4fc2e9e8dde4995cfb">end</li>
<li data-list-item-id="e45b855fb9a15a4d5307636ebe7e674c8">name</li>
<li data-list-item-id="ecf9ce4f58b1a4779552dd44e92ab3414">domain</li>
<li data-list-item-id="e96bba03fbddeba5268f258554bafaa9e">view</li>
<li data-list-item-id="e1106c8e945e78d7bd791c4a4eb72ba2f">segment</li>
<li data-list-item-id="e4e1b177f82535e49fbba84b6530059b3">platform</li>
</ul><pre class="wysiwyg-code-block"><code class="language-javascript">//Provide view segments
Countly.track_view("viewname", {theme:"red", mode:"fullscreen"});</code></pre><h3 id="h_01HBJFVGMQ7RSEQ02EWB40WX2Z">Report conversion</h3><p>When using Countly attribution analytics, you can also report conversion to Countly server, like for example when visitor purchased something or registered.</p><p>Note: that conversion for each user may be reported only once, all other conversions will be ignored for this same user</p><pre class="wysiwyg-code-block"><code class="language-javascript">//or provide campaign id yourself
Countly.report_conversion("MyCampaignID");</code></pre><h3 id="h_01HBJFVGMRZN2DFM6XVXT0VS64">Make raw request</h3><p>Sometimes if you are switching between users a lot, or changing some other data, which is hard to handle over multiple processes, etc. You can simply make a raw request with all possible SDK parameters described in <a href="https://api.count.ly/api/core/bulk/ingestion" target="_blank" rel="noopener noreferrer">API reference</a></p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.request({
  app_key:"somekey",
  devide_id:"someid",
  events:"[{'key':'val','count':1}]",
  metrics:"{'_os':'Linux'}",
  begin_session:1
});</code></pre><h1 id="h_01HBJFVGMRB946X0GKFZBC6WV4">Events</h1><h3 id="h_01HBJFVGMR441S2DPAWA66RVZB">Adding an event</h3><p>An event is a way to track any custom actions or other data you want to track from your website. You can also provide segments to be able to view breakdown of action by provided segment values.</p><p>An event consists of Javascript object with keys: * key - the name of the event (mandatory) * count - number of events (default: 1) * sum - sum to report with event (optional) * dur - duration to report with event (optional) * segmentation - an object with key/value pairs to report with event as segments</p><p>Here is an example of adding an event with all possible properties:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.add_event({
  "key": "click",
  "count": 1,
  "sum": 1.5,
  "dur": 30,
  "segmentation": {
    "key1": "value1",
    "key2": "value2"
  }
});</code></pre><div class="callout callout--warning">
<h3 class="callout__title" id="h_01HBJFVGMRKSXQNCZ3X3XMFS2S">Data passed should be in UTF-8</h3>
<p>All data passed to Countly instance via SDK or API should be in UTF-8.</p>
</div><h3 id="h_01HBJFVGMRWHY127WXBNGW4Y0M">Timed Events</h3><p>You can report time or duration with every event by providing <strong>dur</strong> property of the events object. But if you want, you can also let Web SDK to track duration of some specific event for you, you can use <strong>start_event</strong> and <strong>end_event</strong> methods.</p><p>Firstly you can start tracking event time by providing name of the event (which later on will be used as key for event object)</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.start_event("timedEvent")</code></pre><p>Countly will internally mark the start of event and will wait until you end event with <strong>end_event</strong> method, setting up <strong>dur</strong> property based on how much time has passed since <strong>start_event</strong> for same event name was called.</p><pre class="wysiwyg-code-block"><code class="language-javascript">//end event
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
});</code></pre><h1 id="h_01HBJFVGMRBFZSXHWSX7EVYV0Q">User Profiles and Custom data</h1><h3 id="h_01HBJFVGMRWJSEEP885RVJWYTP">User details</h3><p>If you have any details about the user/visitor, you can provide Countly with that information. This will allow you track each and specific user on "User Profiles" tab, which is available with <a href="http://count.ly/enterprise-edition">Countly Enterprise</a>.</p><p>The list of possible parameters you can pass is:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.user_details({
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
 });</code></pre><h3 id="h_01HBJFVGMR3XXY9CBTYCQQDT3F">Modifying custom data</h3><p>Additionally you can do different manipulations on custom data values, like increment current value on server or store array of values under same property.</p><p>Below is the list of available methods:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.userData.set(key, value) //set custom property
Countly.userData.set_once(key, value) //set custom property only if property does not exist
Countly.userData.increment(key) //increment value in key by one
Countly.userData.increment_by(key, value) //increment value in key by provided value
Countly.userData.multiply(key, value) //multiply value in key by provided value
Countly.userData.max(key, value) //save max value between current and provided
Countly.userData.min(key, value) //save min value between current and provided
Countly.userData.push(key, value) //add value to key as array element
Countly.userData.push_unique(key, value) //add value to key as array element, but only store unique values in array
Countly.userData.pull(key, value) //remove value from array under property with key as name
Countly.userData.save() //send userData to server</code></pre><h1 id="h_01HBJFVGMRCNRQGTX6A556JVAA">Tracking Javascript errors</h1><p>Countly also provides a way to track NodeJS errors on your server.</p><p>To automatically capture and report Javascript errors on your server, call the following function:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_errors()</code></pre><p>You can additionally add more segments or properties/values to track with error reports, by providing an object with key/values to add to error reports.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_errors({
  "facebook_sdk": "2.3",
  "jquery": "1.8"
})</code></pre><p>Apart from reporting unhandled errors automatically, you can also report handled exceptions to server too, so you can figure out how and even if you need to handle them later on. And optionally you can again provide custom segments to be used in the report (or use the ones provided with <strong>track_error</strong> method as default ones)</p><p><strong>Countly.log_error(error, segments);</strong></p><pre class="wysiwyg-code-block"><code class="language-javascript">try{
  //do something here
}
catch(ex){
  //report error to Countly
  Countly.log_error(ex);
}</code></pre><p>To better understand what happened prior to getting an error, you can leave out breadcrumbs through out the code, on different actions. This breadcrumb will be then combined in single log and reported to server too.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.add_log("user clicked button a");</code></pre><h1 id="h_01HBJFVGMR236TC35CTDN4400B">Other methods</h1><h3 id="h_01HBJFVGMRQFEQPQAN8ZYKEMVM">Changing Device ID</h3><p>In some cases you may want to change the ID of the user/device that you provided or Countly generated automatically, for example, when user was changed.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.change_id("myNewId");</code></pre><p>In some cases, you may also need to change user's device ID in a way, that server will merge data of both user IDs (existing and new ID you provided) on the server, e.g., when user used website without authenticating and have recorded some data, and then authenticated and you want to change ID to your internal id of this user, to keep tracking it across multiple devices.</p><p>This call will merge any data recorded for current ID and save it as user with new provided ID.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.change_id("myNewId", true);</code></pre><h1 id="h_01HBJFVGMRSKR0XGTF3DKPND39">Tracking a session</h1><h3 id="h_01HBJFVGMRTV95BZP4SPSSBCZ1">Beginning a session</h3><p>This method would allow you to control sessions manually. Use it only, if you don't call track_sessions method.</p><p>If <strong>noHeartBeat</strong> is true, then Countly SDK won't extend session automatically, and you would need to do that manually.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.begin_session(noHeartBeat);</code></pre><h3 id="h_01HBJFVGMR4ME8A7BQNM70WENX">Extending a session</h3><p>By default (if <strong>noHeartBeat</strong> was not provided in <strong>begin_session</strong>) Countly SDK will extend session itself, but if you chose not to, then you can extend is using this method and provide seconds since last call <strong>begin_session</strong> or <strong>session_duration</strong> call, whatever was the last one.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.session_duration(sec)</code></pre><h3 id="h_01HBJFVGMR75XST9F363PWWVJ5">Ending a session</h3><p>When visitor is leaving your app or website, you should end his session with this method, optionally providing amount of seconds since last <strong>begin session</strong> or <strong>session_duration</strong> calls, whatever was the last one.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.end_session(sec)</code></pre><h1 id="h_01HBJFVGMR4SAPYTW78GCB935B">Performance monitoring</h1><p>You can report a trace using <strong>report_trace</strong> method. Contents of it depend on which trace you report.</p><p>Here is an example of how to report network trace:</p><pre class="wysiwyg-code-block"><code class="language-javascript">//report network trace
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
});</code></pre><h2 id="h_01HBJFVGMRBENYGD7QE3EM8P14">Report feedback</h2><p>If there is any way you can get some user feedback, there is not a simple method to report collected data to Countly.</p><pre class="wysiwyg-code-block"><code class="language-javascript">//user feedback
Countly.report_feedback({
    widget_id:"1234567890",
    contactMe: true,
    rating: 5,
    email: "user@domain.com",
    comment: "Very good"
});</code></pre><p> </p>