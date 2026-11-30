---
title: "NodeJS (22.06)"
id: 16515548811676
url: https://support.countly.com/hc/en-us/articles/16515548811676-NodeJS-22-06
section: "SDK Archive"
edited_at: 2026-11-03T19:15:38Z
---

<p>This documentation shows how to use Countly NodeJS SDK to track your nodejs running device or server, like tracking your API. It applies to the SDK version 22.06.0.</p><style>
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
  </style><div class="callout callout--info"><p>Click <a href="https://support.count.ly/hc/en-us/articles/360037236571-Downloading-and-Installing-SDKs#h_01H9QCP8G7S1YR45QYHX6DQJ4D" target="_self" rel="undefined">here, </a>to access the documentation for older SDK versions.</p></div><p>Countly NodeJS runs with the following node versions, and up:</p><figure class="wysiwyg-table" style="width: 100%;"><table class="browser-table table--color-header table--bordered">
<thead><tr><th colspan="5">Node Versions</th></tr></thead>
<tbody><tr>
<td>^18</td>
<td>^17</td>
<td>^16</td>
<td>^14.15</td>
<td>^12.22</td>
</tr></tbody>
</table></figure><p>If you want to get the Countly NodeJS SDK codebase locally you can go to the GitHub repo <a href="https://github.com/Countly/countly-sdk-nodejs">here</a> and download it inside your project folder by executing the lines:</p><pre class="wysiwyg-code-block"><code class="language-javascript">git clone https://github.com/Countly/countly-sdk-nodejs.git
</code></pre><h1 id="h_01HABTSEDFXYDEN0QDRY7DEVR7">Adding the SDK to the project</h1><p>You can reach Countly NodeJS SDK npm package <a href="https://www.npmjs.com/package/countly-sdk-nodejs">here</a>. To add it to your project, you would use a command similar to these with your preferred package manager:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">npm</span> <span class="tabs-link">yarn</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-shell">npm install countly-sdk-nodejs</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-shell">yarn add countly-sdk-nodejs</code></pre></div>
</div><p>After this, you can import and use Countly as you wish inside your project as described below.</p><h1 id="h_01HABTSEDFJ0AZN0699VJPKZJX">SDK Integration</h1><h2 id="h_01HABTSEDFVJHWVBK7YJKB7CSZ">Minimal Setup</h2><p>Wherever you want to integrate Countly NodeJS SDK, you should import 'countly-sdk-nodejs' and initialize Countly. Here, you would also need to provide your application key and server URL. Please check <a href="https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#h_01HABSX9KX44C9SF48WRPQNCP3">here</a> for more information on how to acquire your application key (APP_KEY) and server URL.</p><p>Example basic setup would look like this:</p><pre class="wysiwyg-code-block"><code class="language-javascript">var Countly = require('countly-sdk-nodejs');

Countly.init({
    app_key: "YOUR-APP-KEY",
    url: "https://your_server_url/"
});</code></pre><div class="callout callout--info"><p>If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from <a href="https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#h_01HABSX9KXE6YKVETHDWPP8J3K" target="blank">here</a>.</p></div><h2 id="h_01HABTSEDFSJWTK0GZKKTYSBMK">SDK Logging</h2><p>If you encounter a problem or want to see if everything is working smoothly just turning on the logs during the initialization is all you really need. You can do so by setting the debug flag as true, during the init. This way you can see the inner workings of the Countly from your console.</p><pre class="wysiwyg-code-block"><code class="language-javascript">var Countly = require('countly-sdk-nodejs');

Countly.init({
    app_key: "YOUR-APP-KEY",
    url: "https://your_server_url/",
    debug: true
});</code></pre><p>But sometimes you might want to see the logs only for a small time frame or some particular operation. In those situations, you can simply use setLoggingEnabled function to turn the logs on or off as you wish, just like this:</p><pre class="wysiwyg-code-block"><code class="language-javascript">//to turn on the logs
Countly.setLoggingEnabled(true);

//some code in between
//&lt;...&gt;

//to turn off the logs
Countly.setLoggingEnabled(false);</code></pre><h2 id="h_01HABTSEDFRBJ54MX797V7QV2K">SDK Data Storage</h2><p>Countly stores information like requests, events and device ID locally as JSON objects before using it to ensure data consistency. Default location of this stored data is at the base of your project under a folder called Data. You can change the location or file name during the initialization by using the storage_path flag:</p><pre class="wysiwyg-code-block"><code class="language-javascript">var Countly = require('countly-sdk-nodejs');

Countly.init({
    app_key: "YOUR-APP-KEY",
    url: "https://your_server_url/",
    // by default it is "../data/"
    storage_path: "../your_storage/path"
});</code></pre><h1 id="h_01HABTSEDF3VWA2BT8QJQH6NJ7">Crash reporting</h1><p>Countly also provides a way to track NodeJS errors on your server.</p><p>To automatically capture and report Javascript errors on your server, call the following function:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_errors()</code></pre><p>You can additionally, add more segments or properties/values to track with error reports, by providing an object with key/values to add to error reports.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_errors({
  "facebook_sdk": "2.3",
  "jquery": "1.8"
})</code></pre><p>Apart from reporting unhandled errors automatically, you can also report handled exceptions to server too, so you can figure out how and even if you need to handle them later on. And optionally you can again provide custom segments to be used in the report (or use the ones provided with <strong>track_error</strong> method as default ones).</p><p><strong>Countly.log_error(error, segments);</strong></p><pre class="wysiwyg-code-block"><code class="language-javascript">try{
  //do something here
}
catch(ex){
  //report error to Countly
  Countly.log_error(ex);
}</code></pre><p>To better understand what happened prior to getting an error, you can leave out breadcrumbs through out the code, on different actions. This breadcrumb will be then combined in single log and reported to server too.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.add_log("user clicked button a");</code></pre><h1 id="h_01HABTSEDFRP0KEF7CKVC9F0EN">Events</h1><h2 id="h_01HABTSEDFBFYNW9KRYV3E4WNS">Adding an event</h2><p>An event is a way to track any custom actions or other data you want to track from your website. You can also provide segments to be able to view breakdown of action by provided segment values.</p><p>An event consists of Javascript object with keys: * key - the name of the event (mandatory) * count - number of events (default: 1) * sum - sum to report with event (optional) * dur - duration to report with event (optional) * segmentation - an object with key/value pairs to report with event as segments</p><p>Here is an example of adding an event with all possible properties:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.add_event({
  "key": "click",
  "count": 1,
  "sum": 1.5,
  "dur": 30,
  "segmentation": {
    "key1": "value1",
    "key2": "value2"
  }
});</code></pre><div class="callout callout--warning">
<p><strong>Data passed should be in UTF-8</strong></p>
<p>All data passed to Countly instance via SDK or API should be in UTF-8.</p>
</div><h2 id="h_01HABTSEDFJK3D4ZZ1SGQT5N3E">Timed Events</h2><p>You can report time or duration with every event by providing <strong>dur</strong> property of the events object. But if you want, you can also let Web SDK to track duration of some specific event for you, you can use <strong>start_event</strong> and <strong>end_event</strong> methods.</p><p>First, you can start tracking event time by providing name of the event (which later on will be used as key for event object)</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.start_event("timedEvent")</code></pre><p>Countly will internally mark the start of event and will wait until you end event with <strong>end_event</strong> method, setting up <strong>dur</strong> property based on how much time has passed since <strong>start_event</strong> for same event name was called.</p><pre class="wysiwyg-code-block"><code class="language-javascript">//end event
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
});</code></pre><h1 id="h_01HABTSEDFMAR3E3AT8DGSRZ98">Session</h1><h2 id="h_01HABTSEDF4A4P0ZKPFN0MNXYR">Beginning a session</h2><p>This method would allow you to control sessions manually. Use it only, if you don't call track_sessions method.</p><p>If <strong>noHeartBeat</strong> is true, then Countly SDK won't extend session automatically, and you will need to do that manually.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.begin_session(noHeartBeat);</code></pre><h2 id="h_01HABTSEDFV69Z7DB61R3HYK5N">Extending a session</h2><p>By default (if <strong>noHeartBeat</strong> was not provided in <strong>begin_session</strong>) Countly SDK will extend session itself, but if you chose not to, then you can extend is using this method and provide seconds since last call <strong>begin_session</strong> or <strong>session_duration</strong> call, whatever was the last one.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.session_duration(sec)</code></pre><h2 id="h_01HABTSEDFZ22Z8Q8SH0DDMRGS">Ending a session</h2><p>When visitor is leaving your app or website, you should end his session with this method, optionally providing amount of seconds since last <strong>begin session</strong> or <strong>session_duration</strong> calls, whatever was the last one.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.end_session(sec)</code></pre><h1 id="h_01HABTSEDGBS3Z9EX21HVYSCVS">View tracking</h1><p>This method allows you to track different parts of your application, called views. You can track how much time is spent on each part of the application.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_view("viewname");</code></pre><p>And optionally, as the third parameter, you can provide view segments (key/value pairs) to track together with the view. There is a list of reserved segment keys that should not be used:</p><ul>
<li data-list-item-id="e975bf2ef6fb063c6c8c16682eeda2796">start</li>
<li data-list-item-id="e9df69a9180c044c5a6f6552071337d9a">visit</li>
<li data-list-item-id="ec2a22a03ff527c4123f6753a436b9649">bounce</li>
<li data-list-item-id="e93d61412e30c3660c268cc13eeeb8cf1">end</li>
<li data-list-item-id="ea18350bca9b001faf9d72212e8ec781b">name</li>
<li data-list-item-id="ebd8e22052794b14b9cd13f4d12303878">domain</li>
<li data-list-item-id="efc298248309376938436756fe381b194">view</li>
<li data-list-item-id="e26eb19e9423c842a2e8748d120bdf9a8">segment</li>
<li data-list-item-id="e85ee3031fa377bd040fbc4120ac81a6d">platform</li>
</ul><pre class="wysiwyg-code-block"><code class="language-javascript">//Provide view segments
Countly.track_view("viewname", {theme:"red", mode:"fullscreen"});</code></pre><h1 id="h_01HABTSEDGC162BVG9Y5PZY0YE">Device ID management</h1><p>In some cases you may want to change the ID of the user/device that you provided or Countly generated automatically, for example, when user was changed.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.change_id("myNewId");</code></pre><div class="callout callout--warning"><p><span style="font-weight: 400;">If device ID is changed without merging and consent was enabled, all previously given consent will be removed. This means that all features will cease to function until new consent has been given again for that new device ID.</span></p></div><p>In some cases, you may also need to change user's device ID in a way, that server will merge data of both user IDs (existing and new ID you provided) on the server, for e.g., when user used website without authenticating and have recorded some data, and then authenticated and you want to change ID to your internal id of this user, to keep tracking it across multiple devices.</p><p>This call will merge any data recorded for current ID and save it as user with new provided ID.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.change_id("myNewId", true);</code></pre><h1 id="h_01HABTSEDG6E0VY2C0FHBGVMGV">Remote Config</h1><p><span style="font-weight: 400;">Remote Config feature enables you to fetch data that you have created in your server. Depending on the conditions you have set, you can fetch data from your server for the specific users that fits those conditions and process the Remote Config data in anyway you want. Whether to change the background color of your site to showing a certain message, the possibilities are virtually endless. For more information on Remote Config please check </span><a href="https://support.count.ly/hc/en-us/articles/9895605514009-Remote-Config" target="_blank" rel="noopener noreferrer"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;">.</span><span style="font-weight: 400;"></span></p><h2 id="h_01HABTSEDGR7ACMEZQA35GFTTW">Automatic Remote Config</h2><p><span style="font-weight: 400;">Automatic Remote Config functionality is disabled by default and needs to be explicitly enabled. When automatic Remote Config is enabled, the SDK will try to fetch it upon some specific triggers. For example, after SDK initialization, changing device ID.</span></p><p><span style="font-weight: 400;">You may enable this feature by providing to the </span><em><span style="font-weight: 400;">remote_config</span></em><span style="font-weight: 400;"> flag a callback function or by setting it to true while initializing the SDK.</span></p><p><span style="font-weight: 400;">If you provide a callback, the callback will be called when the Remote Config is initially loaded and when it is reloaded if you change the device_id. This callback should have two parameters, first is for error, and second is for the Remote Config object.</span></p><pre class="wysiwyg-code-block"><code class="language-javascript">// in your Countly init script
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
});</code></pre><h2 id="h_01HABTSEDGQV4P1MM5W7HABRCE">Manual Remote Config</h2><p><span style="font-weight: 400;">If you want, you can manually fetch the Remote Config in order to receive the latest value anytime after the initialization. To do so you have to use the </span><em><span style="font-weight: 400;">fetch_remote_config</span></em><span style="font-weight: 400;"> call. This method is also used for reloading the values for updating them according to the latest changes you made on your server.</span></p><p><span style="font-weight: 400;">By using this method, you can simply load the entire object or load some specific keys or omit some specific keys in order to decrease the amount of data transfer needed, assuming the values for some of the keys are large. This call will automatically save the fetched keys internally.</span></p><h3 id="h_01HABTSEDGVWNJFBFXNFD5AS9K">Fetch All Keys</h3><p>Here you so not need to provide any parameters to the call but providing a callback is the recommended practice. <span style="font-weight: 400;">This callback should have two parameters, first is for error, and second is for the Remote Config object.</span></p><pre class="wysiwyg-code-block"><code class="language-javascript">// load the whole configuration object with a callback
Countly.fetch_remote_config(function(err, remoteConfigs){
  if (!err) {
    console.log(remoteConfigs);
  // or do something else here if you want with remoteConfigs object
  }
});

// or whole configuration object with no params
Countly.fetch_remote_config();</code></pre><h3 id="h_01HABTSEDG5EKWQAJS4ZBJFDN9">Fetch Specific Keys</h3><p>Here the keys should be provided as string values in an array, as the first parameter in <em>fetch_remote_config</em> call. You can provide a callback function as a second parameter. <span style="font-weight: 400;">This callback should have two parameters, first is for error, and second is for the Remote Config object.</span></p><pre class="wysiwyg-code-block"><code class="language-javascript">// load specific keys only, as `key1` and `key2`
Countly.fetch_remote_config(["key1","key2"], function(err, remoteConfigs){
  if (!err) {
    console.log(remoteConfigs);
    // or do something else here if you want with remoteConfigs object
  }
});

</code></pre><h3 id="h_01HABTSEDG0NX9JDM5XT7CGHTB">Fetch All Except Specific Keys</h3><p>Here the first parameter should be set to 'null' or 'undefined' and the keys that you want to omit must be provided as the second parameter as an array of keys as string. As a third parameter you can provide a callback function. <span style="font-weight: 400;">This callback should have two parameters, first is for error, and second is for the Remote Config object.</span></p><pre class="wysiwyg-code-block"><code class="language-javascript">// load all key values except specific keys, as `key1` and `key2'
Countly.fetch_remote_config(null, ["key1","key2"], function(err, remoteConfigs){
  if (!err) {
    console.log(remoteConfigs);
    // or do something else here if you want with remoteConfigs object
  }
});</code></pre><h2 id="h_01HABTSEDG68FV1AGWAMPM9XP7">Accessing Remote Config Values</h2><p><span style="font-weight: 400;">You may call </span><em><span style="font-weight: 400;">get_remote_config</span></em><span style="font-weight: 400;"> each time you would like to receive the Remote Config object of a value for a specific key or all keys from your local storage.</span></p><p><span style="font-weight: 400;">This method should be called once the Remote Config have been successfully loaded, or it will simply return an empty object or undefined values.</span></p><pre class="wysiwyg-code-block"><code class="language-javascript">//get whole Remote Config object
var remoteConfig = Countly.get_remote_config();

//or get value for specific key like 'test'
var test = Countly.get_remote_config("test");</code></pre><h2 id="h_01HABTSEDGWZWG88ZMC5YAZY9G">A/B Testing</h2><p>While fetching Remote Config, the SDK will automatically enroll the user to A/B testing. For more information on A/B testing please check <a class="cv-until-26.01" href="https://support.count.ly/hc/en-us/articles/4416496362393-A-B-Testing-" target="_blank" rel="noopener noreferrer">here</a> <a class="cv-since-27.0" href="https://support.countly.com/hc/en-us/articles/30510236105756" target="_blank" rel="noopener noreferrer">here</a>.</p><h2 id="h_01HABTSEDGB39R2HAXPYK2AM4G">Consent</h2><p>If consents are enabled, to fetch the Remote Config data you have to provide the 'remote-config' consent for this feature to work.</p><h1 id="h_01HABTSEDG3ZAZTK7ARF28M1FH">User feedback</h1><p>If there is any way you can get some user feedback, there is not a simple method to report collected data to Countly.</p><pre class="wysiwyg-code-block"><code class="language-javascript">//user feedback
Countly.report_feedback({
    widget_id:"1234567890",
    contactMe: true,
    rating: 5,
    email: "user@domain.com",
    comment: "Very good"
});</code></pre><p> </p><h1 id="h_01HABTSEDG0TDK1PCNWM8QENG0">User profiles</h1><h2 id="h_01HABTSEDG9HV99DN895KFJRCY">User details</h2><p>If you have any details about the user/visitor, you can provide Countly with that information. This will allow you track each and specific user on "User Profiles" tab, which is available with <a href="http://count.ly/enterprise-edition">Countly Enterprise Edition</a>.</p><p>The list of possible parameters you can pass is:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.user_details({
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
 });</code></pre><h2 id="h_01HABTSEDGZJXM38TNGRZDK69F">Modifying custom data</h2><p>Additionally you can do different manipulations on custom data values, like increment current value on server or store array of values under same property.</p><p>Below is the list of available methods:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.userData.set(key, value) //set custom property
Countly.userData.set_once(key, value) //set custom property only if property does not exist
Countly.userData.increment(key) //increment value in key by one
Countly.userData.increment_by(key, value) //increment value in key by provided value
Countly.userData.multiply(key, value) //multiply value in key by provided value
Countly.userData.max(key, value) //save max value between current and provided
Countly.userData.min(key, value) //save min value between current and provided
Countly.userData.push(key, value) //add value to key as array element
Countly.userData.push_unique(key, value) //add value to key as array element, but only store unique values in array
Countly.userData.pull(key, value) //remove value from array under property with key as name
Countly.userData.save() //send userData to server</code></pre><h1 id="h_01HABTSEDGD3AXBPQCKMA0PN95">Application Performance Monitoring</h1><p>You can report a trace using <strong>report_trace</strong> method. Contents of it depend on which trace you report.</p><p>Here is an example of how to report network trace:</p><pre class="wysiwyg-code-block"><code class="language-javascript">//report network trace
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
});</code></pre><h1 id="h_01HABTSEDHGNE0G3EBG6XX39ZE">Other features and notes</h1><h2 id="h_01HAXVDTRGE7AP3385T2HSWWT0">SDK Config Parameters Explained</h2><p>Here are the properties you can setup on Countly initialization</p><ul>
<li data-list-item-id="eadabb79f73ccfecb859f6ac0aebed2be">
<strong>app_key</strong> - mandatory, App key for your app created in Countly.</li>
<li data-list-item-id="e434fd06ca0f90bd392f51e45a1f4aaa6">
<strong>device_id</strong> - To identify a visitor, will be auto generated if not provided.</li>
<li data-list-item-id="eceba166a2d5729a4eb65ad6d2f9bf337">
<strong>url</strong> - Your Countly server url (default: "https://cloud.count.ly"), you must use your own server URL here.</li>
<li data-list-item-id="e5b58d167f60724473ba13b4061adadc6">
<strong>app_version</strong> - (optional) The version of your app or website.</li>
<li data-list-item-id="eb81c08422774b3dd2d6114eebf4a81ae">
<strong>country_code</strong> - (optional) Country code for your visitor.</li>
<li data-list-item-id="e8237b173a63377f8d1b1f7d42157e857">
<strong>city</strong> - (optional) Name of the city of your visitor.</li>
<li data-list-item-id="e4d5035f177796a84f4b00d61113949d4">
<strong>ip_address</strong> - (optional) IP address of your visitor.</li>
<li data-list-item-id="ea2defdb84fa2137f8f8d7bd915d0727e">
<strong>debug</strong> - output debug info into console (default: false).</li>
<li data-list-item-id="e9c42456f497a7f9fe391c22626c65ff4">
<strong>interval</strong> - set an interval how often to check if there is any data to report and report it (default: 500 ms).</li>
<li data-list-item-id="eed37cf481b95fdcc8a3a555f485733ea">
<strong>fail_timeout</strong> - set time in seconds to wait after failed connection to server (default: 60 seconds).</li>
<li data-list-item-id="e37db4d62384a4bc73b2cde3afcbb91a4">
<strong>session_update</strong> - how often in seconds should session be extended (default: 60 seconds).</li>
<li data-list-item-id="e28ad198eb56719626294a2ac00a02361">
<strong>max_events</strong> - maximum amount of events to send in one batch (default: 10).</li>
<li data-list-item-id="e718f1d96355b738ad4d4ba4636108028">
<strong>force_post</strong> - force using post method for all requests (default: false)</li>
<li data-list-item-id="e0fe8a3bd36ec4c13f2af1fba6fd0da84">
<strong>storage_path</strong> - where SDK would store data, including id, queues, etc (default: "../data/").</li>
<li data-list-item-id="ecd597e5e762fed7f13f8de13d2c29fef">
<strong>require_consent</strong> - pass true if you are implementing GDPR compatible consent management. It would prevent running any functionality without proper consent (default: false).</li>
<li data-list-item-id="ef249d02b6b3e558f574e7156c928a94f">
<strong>remote_config</strong> - Enable automatic remote config fetching, provide callback function to be notified when fetching done (default: false).</li>
<li data-list-item-id="e7e77ddde2618be160dad0747bbfec7d8">
<strong>http_options</strong> - function to get http options by reference and overwrite them, before running each request.</li>
<li data-list-item-id="ee6613bb95c0bf6ac3773144e3295ec59">
<strong>max_logs</strong> - maximum amount of breadcrumbs to store for crash logs (default: 100)</li>
<li data-list-item-id="e597b5fd9909f5a5656b6fcccb0e18657">
<strong>metrics</strong> - provide metrics override or custom metrics for this user. For more information on the specific metric keys used by Countly, check <a href="https://support.count.ly/hc/en-us/articles/9290669873305#h_01HABT18WWYQ2QYPZY3GHZBA9B" target="_self">here</a>.</li>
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
});</code></pre><h2 id="h_01HABTSEDHW6BSYV7VT45G2KFZ">SDK Internal Limits</h2><p>Countly is highly customizable and let's you take a huge part at the control of the system in multiple ways. From customizing segmentation values to changing event keys. Great liberty comes with the cost of great responsibility. As a sanity check measure Countly relies on internal limits to get a hold of the free flow of values, keys, character and more. These internal limits are again customizable at initialization and current limits and their default values are as follows:</p><ul>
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
  </ul><p>To change these default values, all you have to do is to set the properties during the initialization:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
    app_key:"YOUR_APP_KEY",
    url: "https://try.count.ly",
    max_key_length: 500,
    max_value_size: 12,
    max_segmentation_values: 23,
    max_breadcrumb_count: 80,
    max_stack_trace_lines_per_thread: 50,
    max_stack_trace_line_length: 300
});</code></pre><h2 id="h_01HAXVDTRGNHGD4SW5XH7NBE8W">Setting Maximum Request Queue Size</h2><p>When you initialize Countly, you can specify a value for the queueSize flag. This flag limits the number of requests that can be stored in the request queue when the Countly server is unavailable or experiencing connection problems.</p><p>If the server is down, requests sent to it will be queued on the device. If the number of queued requests becomes excessive, it can cause problems with delivering the requests to the server, and can also take up valuable storage space on the device. To prevent this from happening, the queueSize flag limits the number of requests that can be stored in the queue.</p><p>If the number of requests in the queue reaches the queueSize limit, the oldest requests in the queue will be dropped, and the newest requests will take their place. This ensures that the queue doesn't become too large, and that the most recent requests are prioritized for delivery.</p><p>If you do not specify a value for the queueSize flag, the default setting of 1,000 will be used.</p><div class="javascript"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
    app_key:"YOUR_APP_KEY",
    url: "https://try.count.ly",
    queueSize: 5000
});</code></pre></div><h2 id="h_01HAXVDTRK5DCMFC9FKEDKD529">Attribution</h2><p>When using Countly attribution analytics, you can also report conversion to Countly server, for e.g., when visitor purchased something or registered.</p><p>Note: that conversion for each user may be reported only once, all other conversions will be ignored for this same user</p><pre class="wysiwyg-code-block"><code class="language-javascript">//or provide campaign id yourself
Countly.report_conversion("MyCampaignID");</code></pre><h2 id="h_01HAXVDTRKE32GSAT0EJ4MF7G1">Make raw request</h2><p>If you are switching between users a lot, or changing some other data, which is hard to handle over multiple processes, etc. You can simply make a raw request with all possible SDK parameters described in <a href="https://api.count.ly/api/core/bulk/ingestion">API reference</a></p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.request({
  app_key:"somekey",
  devide_id:"someid",
  events:"[{'key':'val','count':1}]",
  metrics:"{'_os':'Linux'}",
  begin_session:1
});</code></pre><p> </p>