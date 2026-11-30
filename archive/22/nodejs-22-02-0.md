---
title: "NodeJS (22.02.0)"
id: 13579891019929
url: https://support.countly.com/hc/en-us/articles/13579891019929-NodeJS-22-02-0
section: "SDK Archive"
edited_at: 2026-10-30T20:43:03Z
---

<p>This documentation shows how to use Countly NodeJS SDK to track your nodejs running device or server, like tracking your API. It applies to the SDK version 22.02.0.</p><style>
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
<p>To access the documentation for version 20.11 and older, click <a href="https://support.count.ly/hc/en-us/articles/6577856570137" target="blank">here</a>.</p>
</div><p>Countly NodeJS runs with the following node versions and up:</p><figure class="wysiwyg-table" style="width: 100%;"><table class="browser-table table--color-header table--bordered">
<thead><tr><th colspan="5">Node Versions</th></tr></thead>
<tbody><tr>
<td>^18</td>
<td>^17</td>
<td>^16</td>
<td>^14.15</td>
<td>^12.22</td>
</tr></tbody>
</table></figure><p>If you want to get the Countly NodeJS SDK codebase locally you can go to the github repo <a href="https://www.npmjs.com/package/countly-sdk-nodejs">here</a> and download it inside your project folder by executing the lines:</p><pre class="wysiwyg-code-block"><code class="language-javascript">git clone https://github.com/Countly/countly-sdk-nodejs.git
</code></pre><h1 id="h_01KS0F2A8TB40PGSZF6CXME0WH">Adding the SDK to the project</h1><p>You can reach Countly NodeJS SDK npm package <a href="https://www.npmjs.com/package/countly-sdk-nodejs">here</a>. To add it to your project, you would use a command similar to these with your preferred package manager:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">npm</span> <span class="tabs-link">yarn</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-shell">npm install countly-sdk-nodejs</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-shell">yarn add countly-sdk-nodejs</code></pre></div>
</div><p>After this you can import and use Countly as you wish inside your project as described below.</p><h1 id="h_01KS0F2A8TQWQQGNWQB5J5ERW2">SDK Integration</h1><h2 id="h_01KS0F2A8TNDDJHYJPX49RFWVV">Minimal Setup</h2><p>Where ever you want to integrate Countly NodeJS SDK, you should import 'countly-sdk-nodejs' and initialize Countly. Here you would also need to provide your application key and server URL. For more information on how to acquire your application key (APP_KEY) and server URL, please check <a href="https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#acquiring-your-application-key-and-server-url">here</a>.</p><p>Example basic setup would look like this:</p><pre class="wysiwyg-code-block"><code class="language-javascript">var Countly = require('countly-sdk-nodejs');

Countly.init({
    app_key: "YOUR-APP-KEY",
    url: "https://your_server_url/"
});</code></pre><h2 id="h_01KS0F2A8V50RYQYKDRTHF3SRT">SDK Logging</h2><p>If you encounter a problem or want to see if everything is working smoothly just turning on the logs during the initialization is all you really need. You can do so by setting the debug flag as true, during the init. This way you can see the inner workings of the Countly from your console.</p><pre class="wysiwyg-code-block"><code class="language-javascript">var Countly = require('countly-sdk-nodejs');

Countly.init({
    app_key: "YOUR-APP-KEY",
    url: "https://your_server_url/",
    debug: true
});</code></pre><p>But sometimes you might want to see the logs only for a small time frame or some particular operation. In those situations you can simply use setLoggingEnabled function to turn the logs on or off as you wish, just like this:</p><pre class="wysiwyg-code-block"><code class="language-javascript">//to turn on the logs
Countly.setLoggingEnabled(true);

//some code in between
//&lt;...&gt;

//to turn off the logs
Countly.setLoggingEnabled(false);</code></pre><h2 id="h_01KS0F2A8VC1AG34548RJBHFWV">SDK Data Storage</h2><p>Countly stores information like requests, events and device ID locally as JSON objects before using it to ensure data consistency. Default location of this stored data is at the base of your project under a folder called Data. You can change the location or file name during the initialization by using the storage_path flag:</p><pre class="wysiwyg-code-block"><code class="language-javascript">var Countly = require('countly-sdk-nodejs');

Countly.init({
    app_key: "YOUR-APP-KEY",
    url: "https://your_server_url/",
    // by default it is "../data/"
    storage_path: "../your_storage/path"
});</code></pre><h1 id="h_01KS0F2A8VKPWX9Z400DPH8NJM">Crash reporting</h1><p>Countly also provides a way to track NodeJS errors on your server.</p><p>To automatically capture and report Javascript errors on your server, call the following function:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_errors()</code></pre><p>You can additionally add more segments or properties/values to track with error reports, by providing an object with key/values to add to error reports.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_errors({
  "facebook_sdk": "2.3",
  "jquery": "1.8"
})</code></pre><p>Apart from reporting unhandled errors automatically, you can also report handled exceptions to server too, so you can figure out how and even if you need to handle them later on. And optionally you can again provide custom segments to be used in the report (or use the ones provided with <strong>track_error</strong> method as default ones)</p><p><strong>Countly.log_error(error, segments);</strong></p><pre class="wysiwyg-code-block"><code class="language-javascript">try{
  //do something here
}
catch(ex){
  //report error to Countly
  Countly.log_error(ex);
}</code></pre><p>To better understand what happened prior to getting an error, you can leave out breadcrumbs through out the code, on different actions. This breadcrumb will be then combined in single log and reported to server too.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.add_log("user clicked button a");</code></pre><h1 id="h_01KS0F2A8VP1B4G9TB6JW5RCP4">Events</h1><h2 id="h_01KS0F2A8VQY0G9DTSTC84PKSP">Adding an event</h2><p>An event is a way to track any custom actions or other data you want to track from your website. You can also provide segments to be able to view breakdown of action by provided segment values.</p><p>An event consists of Javascript object with keys: * key - the name of the event (mandatory) * count - number of events (default: 1) * sum - sum to report with event (optional) * dur - duration to report with event (optional) * segmentation - an object with key/value pairs to report with event as segments</p><p>Here is an example of adding an event with all possible properties:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.add_event({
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
</div><h2 id="h_01KS0F2A8VNXN3ED5BGQ4B25V6">Timed Events</h2><p>You can report time or duration with every event by providing <strong>dur</strong> property of the events object. But if you want, you can also let Web SDK to track duration of some specific event for you, you can use <strong>start_event</strong> and <strong>end_event</strong> methods.</p><p>Firstly you can start tracking event time by providing name of the event (which later on will be used as key for event object)</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.start_event("timedEvent")</code></pre><p>Countly will internally mark the start of event and will wait until you end event with <strong>end_event</strong> method, setting up <strong>dur</strong> property based on how much time has passed since <strong>start_event</strong> for same event name was called.</p><pre class="wysiwyg-code-block"><code class="language-javascript">//end event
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
});</code></pre><h1 id="h_01KS0F2A8V7JSW6MYM6Q47PXCB">Session</h1><h2 id="h_01KS0F2A8V94PPBVJ0011H4SEB">Beginning a session</h2><p>This method would allow you to control sessions manually. Use it only, if you don't call track_sessions method.</p><p>If <strong>noHeartBeat</strong> is true, then Countly SDK won't extend session automatically, and you would need to do that manually.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.begin_session(noHeartBeat);</code></pre><h2 id="h_01KS0F2A8V4V0TPHFW75PDXY4S">Extending a session</h2><p>By default (if <strong>noHeartBeat</strong> was not provided in <strong>begin_session</strong>) Countly SDK will extend session itself, but if you chose not to, then you can extend is using this method and provide seconds since last call <strong>begin_session</strong> or <strong>session_duration</strong> call, whatever was the last one.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.session_duration(sec)</code></pre><h2 id="h_01KS0F2A8V3BZZHPN0KTB4CMQY">Ending a session</h2><p>When visitor is leaving your app or website, you should end his session with this method, optionally providing amount of seconds since last <strong>begin session</strong> or <strong>session_duration</strong> calls, whatever was the last one.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.end_session(sec)</code></pre><h1 id="h_01KS0F2A8V9FCD7YH3NTDJJK9E">View tracking</h1><p>This method allows you to track different parts of your application, called views. You can track how much time is spent on each part of the application.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_view("viewname");</code></pre><p>And optionally, as the third parameter, you can provide view segments (key/value pairs) to track together with the view. There is a list of reserved segment keys that should not be used:</p><ul>
<li data-list-item-id="e49d5068a73d6b8062c4c373d8de7ebd9">start</li>
<li data-list-item-id="e1343cee71507b5f16124ad6e82b03d80">visit</li>
<li data-list-item-id="e0d033d77e38ce96b387dd0ee407f5dfb">bounce</li>
<li data-list-item-id="e862926e6bcbd419b5c02bf7778f0151c">end</li>
<li data-list-item-id="e04d19b4a72aba289a98686dc096ae10b">name</li>
<li data-list-item-id="eac449109f387f2542cadff263b7e17ef">domain</li>
<li data-list-item-id="e67f150dc0c0ccbf2f5c747d774eb3bbd">view</li>
<li data-list-item-id="e33f664ba500978d1320007909febbb3e">segment</li>
<li data-list-item-id="e1e491b7f94da4e8306b94ee56727cc31">platform</li>
</ul><pre class="wysiwyg-code-block"><code class="language-javascript">//Provide view segments
Countly.track_view("viewname", {theme:"red", mode:"fullscreen"});</code></pre><h1 id="h_01KS0F2A8VPZ08G3RASW2YDGTQ">Device ID management</h1><p>In some cases you may want to change the ID of the user/device that you provided or Countly generated automatically, for example, when user was changed.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.change_id("myNewId");</code></pre><div class="callout callout--warning"><p><span style="font-weight: 400;">If device ID is changed without merging and consent was enabled, all previously given consent will be removed. This means that all features will cease to function until new consent has been given again for that new device ID.</span></p></div><p>In some cases, you may also need to change user's device ID in a way, that server will merge data of both user IDs (existing and new ID you provided) on the server, eg when user used website without authenticating and have recorded some data, and then authenticated and you want to change ID to your internal id of this user, to keep tracking it across multiple devices.</p><p>This call will merge any data recorded for current ID and save it as user with new provided ID.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.change_id("myNewId", true);</code></pre><h1 id="h_01KS0F2A8VKBWMRV8V3XBA5FDE">User feedback</h1><p>If there is any way you can get some user feedback, there is not a simple method to report collected data to Countly.</p><pre class="wysiwyg-code-block"><code class="language-javascript">//user feedback
Countly.report_feedback({
    widget_id:"1234567890",
    contactMe: true,
    rating: 5,
    email: "user@domain.com",
    comment: "Very good"
});</code></pre><p> </p><h1 id="h_01KS0F2A8V7H0B7YDNYPVQJ2B3">User profiles</h1><h2 id="h_01KS0F2A8VP776XB5MH73ZNTPA">User details</h2><p>If you have any details about the user/visitor, you can provide Countly with that information. This will allow you track each and specific user on "User Profiles" tab, which is available with <a href="http://count.ly/enterprise-edition">Countly Enterprise Edition</a>.</p><p>The list of possible parameters you can pass is:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.user_details({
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
 });</code></pre><h2 id="h_01KS0F2A8VAZN1S8BNP66BK1CR">Modifying custom data</h2><p>Additionally you can do different manipulations on custom data values, like increment current value on server or store array of values under same property.</p><p>Below is the list of available methods:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.userData.set(key, value) //set custom property
Countly.userData.set_once(key, value) //set custom property only if property does not exist
Countly.userData.increment(key) //increment value in key by one
Countly.userData.increment_by(key, value) //increment value in key by provided value
Countly.userData.multiply(key, value) //multiply value in key by provided value
Countly.userData.max(key, value) //save max value between current and provided
Countly.userData.min(key, value) //save min value between current and provided
Countly.userData.push(key, value) //add value to key as array element
Countly.userData.push_unique(key, value) //add value to key as array element, but only store unique values in array
Countly.userData.pull(key, value) //remove value from array under property with key as name
Countly.userData.save() //send userData to server</code></pre><h1 id="h_01KS0F2A8VYNTQ97R5RZ8K6QDT">Application Performance Monitoring</h1><p>You can report a trace using <strong>report_trace</strong> method. Contents of it depend on which trace you report.</p><p>Here is an example of how to report network trace:</p><pre class="wysiwyg-code-block"><code class="language-javascript">//report network trace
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
});</code></pre><h1 id="h_01KS0F2A8VTF21GE37S4Z1TJ48">Other features and notes</h1><h2 id="h_01KS0F2A8VT2QRXB7469H6XXTF">Attribution</h2><p>When using Countly attribution analytics, you can also report conversion to Countly server, like for example when visitor purchased something or registered.</p><p>Note: that conversion for each user may be reported only once, all other conversions will be ignored for this same user</p><pre class="wysiwyg-code-block"><code class="language-javascript">//or provide campaign id yourself
Countly.report_conversion("MyCampaignID");</code></pre><h2 id="h_01KS0F2A8V0BT85ZA1D2K8ARD8">Make raw request</h2><p>Sometimes if you are switching between users a lot, or changing some other data, which is hard to handle over multiple processes, etc. You can simply make a raw request with all possible SDK parameters described in <a href="https://api.count.ly/api/core/bulk/ingestion" target="_blank" rel="noopener noreferrer">API reference</a></p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.request({
  app_key:"somekey",
  devide_id:"someid",
  events:"[{'key':'val','count':1}]",
  metrics:"{'_os':'Linux'}",
  begin_session:1
});</code></pre><h2 id="h_01KS0F2A8V2Y73RRE8EDPPE9EM">SDK Config Parameters Explained</h2><p>Here are the properties you can setup on Countly initialization</p><ul>
<li data-list-item-id="eb601ce513b9cd686ddcace0ef913f4e6">
<strong>app_key</strong> - mandatory, app key for your app created in Countly</li>
<li data-list-item-id="e6a96c5d38f4bcf226ff696440d247c8a">
<strong>device_id</strong> - to identify a visitor, will be auto generated if not provided</li>
<li data-list-item-id="e3132c600b2710ad411a542892ce5338d">
<strong>url</strong> - your Countly server url (default: "https://cloud.count.ly"), you must use your own server URL here</li>
<li data-list-item-id="e8c1be410f7d7155aae0250602f6e14e5">
<strong>app_version</strong> - (optional) the version of your app or website</li>
<li data-list-item-id="e8ee76f0828ce94280e6ca0bbae958187">
<strong>country_code</strong> - (optional) country code for your visitor</li>
<li data-list-item-id="eb93526499b1e45092a63780e1a267dd4">
<strong>city</strong> - (optional) name of the city of your visitor</li>
<li data-list-item-id="eb3edd6a4a7646009fed885d00ec7456e">
<strong>ip_address</strong> - (optional) ip address of your visitor</li>
<li data-list-item-id="ec89b4a282912631cc502dfd54d555c88">
<strong>debug</strong> - output debug info into console (default: false)</li>
<li data-list-item-id="ed89faeb98505d4c9f0e66feb568e7e98">
<strong>interval</strong> - set an interval how often to check if there is any data to report and report it (default: 500 ms)</li>
<li data-list-item-id="e0a778f1b572df695e2e5f31fc3678de5">
<strong>fail_timeout</strong> - set time in seconds to wait after failed connection to server (default: 60 seconds)</li>
<li data-list-item-id="e8cb951a6bf0f0b5fa5a8c222545d8d42">
<strong>session_update</strong> - how often in seconds should session be extended (default: 60 seconds)</li>
<li data-list-item-id="e470ea8da16403554b176936fd01178af">
<strong>max_events</strong> - maximum amount of events to send in one batch (default: 10)</li>
<li data-list-item-id="eecfc568c27d72253193a33d9cbab133f">
<strong>force_post</strong> - force using post method for all requests (default: false)</li>
<li data-list-item-id="ee39335f9b30d5c2641a2787ef0428398">
<strong>storage_path</strong> - where SDK would store data, including id, queues, etc (default: "../data/")</li>
<li data-list-item-id="ea942859b58100720ce0c26063de70e3e">
<strong>require_consent</strong> - pass true if you are implementing GDPR compatible consent management. It would prevent running any functionality without proper consent (default: false)</li>
<li data-list-item-id="e37c11b82d31ea04a7b42d0348aa6887b">
<strong>remote_config</strong> - Enable automatic remote config fetching, provide callback function to be notified when fetching done (default: false)</li>
<li data-list-item-id="ef94ece3da851bec003830d5e6d9667ac">
<strong>http_options</strong> - function to get http options by reference and overwrite them, before running each request</li>
<li data-list-item-id="e152301ca68ecbfd67b4e418f75c8a420">
<strong>max_logs</strong> - maximum amount of breadcrumbs to store for crash logs (default: 100)</li>
<li data-list-item-id="e55c0fb2a1b72025b7a0ad02081832143">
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
});</code></pre><h2 id="h_01KS0F2A8V3CF2TZ4WK09VSNNT">SDK Internal Limits</h2><p>Countly is highly customizable and let's you take a huge part at the control of the system in multiple ways. From customizing segmentation values to changing event keys great liberty comes with the cost of great responsibility. As a sanity check measure Countly relies on internal limits to get a hold of the free flow of values, keys, character and more. These internal limits are again customizable at initialization and current limits and their default values are as follows:</p><ul>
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