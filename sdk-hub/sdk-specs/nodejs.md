---
title: "NodeJS"
id: 360037442892
url: https://support.countly.com/hc/en-us/articles/360037442892-NodeJS
section: "SDK Specs"
edited_at: 2026-11-03T19:15:53Z
---

<p>This documentation is for the Countly NodeJS SDK version 26.8.X. The SDK source code repository can be found <a href="https://github.com/Countly/countly-sdk-nodejs" target="_blank" rel="noopener noreferrer">here.</a></p><style>
    .tab-text-content {
      border: 1px solid #d8dcde;
      padding: 20px;
      border-radius: 6px;
      background: #fff;
    }
    .wysiwyg-table {
      overflow-x: auto !important;
      -webkit-overflow-scrolling: touch;
      display: block !important;
    }
    .browser-table {
      width: 100% !important;
      min-width: 500px;
      table-layout: fixed;
      border-collapse: separate;
      border-spacing: 0;
      border: none !important;
      outline: none !important;
      box-shadow: none !important;
    }
    .browser-table th {
      text-align: center;
      border: none !important;
      font-size: 14px !important;
      padding: 12px;
      background: #23ad6a;
      color: #ffffff;
    }
    .browser-table th:first-child {
      border-radius: 6px 0 0 0;
    }
    .browser-table th:last-child {
      border-radius: 0 6px 0 0;
    }
    .browser-table th + th {
      border-left: 1px solid rgba(255, 255, 255, 0.3) !important;
    }
    .browser-table td {
      text-align: center;
      border-top: 1px solid #ddd !important;
      border-right: 1px solid #ddd !important;
      border-bottom: none !important;
      border-left: none !important;
      padding: 10px;
      font-size: 14px;
      color: #333;
    }
    .browser-table td:first-child {
      border-left: none !important;
    }
    .browser-table td:last-child {
      border-right: none !important;
    }
    @media (max-width: 640px) {
      .wysiwyg-table {
        overflow-x: auto !important;
        display: block !important;
      }
      .browser-table {
        min-width: 680px;
      }
      figure.wysiwyg-table > table.browser-table > thead > tr > th,
      figure.wysiwyg-table > table.browser-table > tbody > tr > td {
        white-space: normal !important;
        padding: 10px 8px;
        font-size: 13px !important;
      }
    }
    .browser-table th code {
      color: #333;
    }
    /* Cards: keep the theme's look and the whole-card click target if the editor moves the link inside the card */
    .card-grid > .card {
      flex: 1 1 calc(50% - 16px);
      max-width: calc(50% - 16px);
      box-sizing: border-box;
      position: relative;
    }
    .card-grid.three-cols > .card {
      flex: 1 1 calc(33.333% - 16px);
      max-width: calc(33.333% - 16px);
    }
    .card-icon a,
    .card-icon a:hover,
    .card-icon a:focus {
      color: inherit;
      text-decoration: none;
    }
    .card-text a,
    .card-text a:hover,
    .card-text a:focus {
      color: var(--color-text-primary, #333);
      text-decoration: none;
    }
    .card-text a::after {
      content: "";
      position: absolute;
      top: 0;
      right: 0;
      bottom: 0;
      left: 0;
    }
    @media (max-width: 768px) {
      .card-grid > .card {
        flex: 1 1 100%;
        max-width: 100%;
      }
    }
  </style><p>Countly NodeJS SDK runs with the following Node.js versions and up:</p><figure class="wysiwyg-table" style="width: 100%;"><table class="browser-table table--color-header">
<thead><tr><th colspan="9">Node Versions</th></tr></thead>
<tbody><tr>
<td>^26</td>
<td>^24</td>
<td>^22</td>
<td>^20</td>
<td>^18</td>
<td>^16</td>
<td>^14</td>
<td>^12</td>
<td>^10.12</td>
</tr></tbody>
</table></figure><p>To examine the example integrations, please have a look <a href="#h_01HPK9ZBQXA5AYYG2CVHWWWVHB" target="_blank" rel="noopener noreferrer">here.</a></p><h1 id="h_01HABTSEDFXYDEN0QDRY7DEVR7">Adding the SDK to the project</h1><p>You can reach Countly NodeJS SDK npm package <a href="https://www.npmjs.com/package/countly-sdk-nodejs" target="_blank" rel="noopener noreferrer">here</a>. To add it to your project, you would use a command similar to these with your preferred package manager:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">npm</span> <span class="tabs-link">yarn</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-bash">npm install countly-sdk-nodejs</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-bash">yarn add countly-sdk-nodejs</code></pre></div>
</div><p>After this, you can import and use Countly as you wish inside your project as described below.</p><h1 id="h_01HABTSEDFJ0AZN0699VJPKZJX">SDK Integration</h1><h2 id="h_01HABTSEDFVJHWVBK7YJKB7CSZ">Minimal Setup</h2><p>Wherever you want to integrate Countly NodeJS SDK, you should import 'countly-sdk-nodejs' and initialize Countly. Here, you would also need to provide your application key and server URL. Please check <a href="https://support.countly.com/hc/en-us/articles/900000908046#h_01HABSX9KX44C9SF48WRPQNCP3" target="_blank" rel="noopener noreferrer">here</a> for more information on how to acquire your application key (APP_KEY) and server URL.</p><p>Example basic setup would look like this:</p><pre class="wysiwyg-code-block"><code class="language-javascript">var Countly = require('countly-sdk-nodejs');

Countly.init({
  app_key: "YOUR-APP-KEY",
  url: "https://your_server_url/"
});</code></pre><div class="callout callout--info"><p>If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from <a href="https://support.countly.com/hc/en-us/articles/21273428876700" target="_blank" rel="noopener noreferrer">here</a>.</p></div><h2 id="h_01HABTSEDFRBJ54MX797V7QV2K">SDK Data Storage</h2><p>The SDK stores the device ID and the data it has not sent yet, such as requests, events, and SDK behavior settings, as JSON files in a <code>.countly-storage</code> folder in your app's working directory. The working directory is the folder your app is started from. Add <code>.countly-storage/</code> to your <code>.gitignore</code> file.</p><p>To store the data in another folder, set <code>storage_path</code> during the initialization. A relative path is resolved against the app's working directory:</p><pre class="wysiwyg-code-block"><code class="language-javascript">var Countly = require('countly-sdk-nodejs');

Countly.init({
  app_key: "YOUR-APP-KEY",
  url: "https://your_server_url/",
  // by default it is ".countly-storage" in the app's working directory
  storage_path: "/var/lib/my-app/countly"
});</code></pre><div class="callout callout--warning"><p>Command line tools that are started from different folders, and apps that run in containers, should set an absolute <code>storage_path</code>, for example a folder in the user's home folder or on a mounted volume. Otherwise, each folder or container keeps its own device ID.</p></div><p>If the storage folder is not writable, for example on a read-only file system such as AWS Lambda, the SDK prints a warning, also when logging is off. The device ID and the unsent data then do not survive a restart. Use a writable folder such as <code>/tmp</code>, or the memory storage type (<code>storage_type</code>). The SDK also prints a warning when two Countly instances in the same process use the same storage folder.</p><p>SDK versions up to 24.10.4 stored their data in a <code>data</code> folder inside the SDK package, which every reinstall or upgrade of the package deleted. They also resolved a relative <code>storage_path</code> against the SDK's own folder. At its first start, the SDK moves the data from the old location to the new folder and keeps the old files with a <code>.migrated</code> suffix. If the new folder is not writable, the SDK keeps using the old location.</p><p>CountlyBulk stores its data in <code>.countly-storage/bulk/&lt;app_key&gt;</code>, unless you set <code>storage_path</code>.</p><h2 id="h_01M5A60DBVGNKE5CKRW3KNQ5AV">Sending Data Before the Process Ends</h2><p>The SDK sends the recorded data in the background. It keeps your Node.js process running only while it has data to send and the server answers, so a script ends by itself once its data is delivered. Data that cannot be sent yet, for example because the server cannot be reached, stays stored and is sent at the next start.</p><p>To send all recorded data right away, call <code>flush</code>, for example at the end of a script, a scheduled job, or a serverless function. It returns a promise that resolves with <code>true</code> when everything recorded so far is delivered, and with <code>false</code> when something is still waiting, for example because the server could not be reached or the time limit passed. The time limit is an optional argument, in seconds:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.add_event({ key: "backup_finished" });

// wait at most 5 seconds
Countly.flush(5).then(function(delivered) {
  console.log("Countly data delivered:", delivered);
});</code></pre><p>In a long-running server, call it in your shutdown handler before <code>process.exit()</code>:</p><pre class="wysiwyg-code-block"><code class="language-javascript">process.on("SIGTERM", async function() {
  Countly.end_session();
  await Countly.flush(5);
  process.exit(0);
});</code></pre><p>Instead of using the promise, you can pass a callback as the last argument. It receives the same value.</p><div class="callout callout--info"><p>Call <code>flush</code> when your app ends, not after every recorded item. It sends right away, also right after a failed request and while the SDK pauses sending because the server answered slowly.</p></div><h1 id="h_01HABTSEDFSJWTK0GZKKTYSBMK">SDK Logging</h1><p>If you encounter a problem or want to see if everything is working smoothly just turning on the logs during the initialization is all you really need. You can do so by setting the debug flag as true, during the init. This way you can see the inner workings of the Countly from your console.</p><pre class="wysiwyg-code-block"><code class="language-javascript">var Countly = require('countly-sdk-nodejs');

Countly.init({
  app_key: "YOUR-APP-KEY",
  url: "https://your_server_url/",
  debug: true
});</code></pre><p>But sometimes you might want to see the logs only for a small time frame or some particular operation. In those situations, you can simply use setLoggingEnabled function to turn the logs on or off as you wish, just like this:</p><pre class="wysiwyg-code-block"><code class="language-javascript">//to turn on the logs
Countly.setLoggingEnabled(true);

//some code in between
//&lt;...&gt;

//to turn off the logs
Countly.setLoggingEnabled(false);</code></pre><h1 id="h_01HABTSEDF3VWA2BT8QJQH6NJ7">Crash Reporting</h1><p>Countly also provides a way to track NodeJS errors on your server.</p><p>To automatically capture and report JavaScript errors on your server, call the following function:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_errors()</code></pre><p>An uncaught exception is then recorded as a fatal crash. The SDK stores the crash right away and ends the process with exit code 1, as Node.js does without the SDK. The crash is sent at the next start.</p><p>An unhandled promise rejection is recorded as a non-fatal error, and the process keeps running. Without the SDK, Node.js 15 and newer end the process on an unhandled rejection.</p><p>You can additionally, add more segments or properties/values to track with error reports, by providing an object with key/values to add to error reports.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_errors({
  "facebook_sdk": "2.3",
  "jquery": "1.8"
})</code></pre><p>Apart from reporting unhandled errors automatically, you can also report handled exceptions to server too, so you can figure out how and even if you need to handle them later on. And optionally you can again provide custom segments to be used in the report (or use the ones provided with <strong>track_error</strong> method as default ones).</p><p><strong>Countly.log_error(error, segments);</strong></p><pre class="wysiwyg-code-block"><code class="language-javascript">try{
  //do something here
}
catch(ex){
  //report error to Countly
  Countly.log_error(ex);
}</code></pre><p>To better understand what happened prior to getting an error, you can leave out breadcrumbs through out the code, on different actions. This breadcrumb will be then combined in single log and reported to server too.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.add_log("user clicked button a");</code></pre><h1 id="h_01HABTSEDFRP0KEF7CKVC9F0EN">Events</h1><h2 id="h_01HABTSEDFBFYNW9KRYV3E4WNS">Recording Events</h2><p>An event is a way to track any custom actions or other data you want to track from your app. You can also provide segments to be able to view breakdown of action by provided segment values.</p><p>An event is a JavaScript object with these keys:</p><ul>
<li data-list-item-id="e3698567413716a760de90c3fda69e18b">
<strong>key</strong>: the name of the event (mandatory)</li>
<li data-list-item-id="e61ec01556d5959e0666d0c62d61722c0">
<strong>count</strong>: number of events (default: 1)</li>
<li data-list-item-id="ecf320d3eb08e6359f21fed775a36b560">
<strong>sum</strong>: sum to report with the event (optional)</li>
<li data-list-item-id="e5a129efd06a346d11ecd6a9444548499">
<strong>dur</strong>: duration to report with the event (optional)</li>
<li data-list-item-id="ea91d20af09cec3d373bee4847d73b033">
<strong>segmentation</strong>: an object with key/value pairs to report with the event as segments (optional). BigInt values are sent as text.</li>
</ul><p>Here is an example of adding an event with all possible properties:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.add_event({
  "key": "click",
  "count": 1,
  "sum": 1.5,
  "dur": 30,
  "segmentation": {
    "key1": "value1",
    "key2": "value2"
  }
});</code></pre><div class="callout callout--warning">
<p><strong class="callout__title">Data passed should be in UTF-8</strong></p>
<p>All data passed to Countly instance via SDK or API should be in UTF-8.</p>
</div><h2 id="h_01HABTSEDFJK3D4ZZ1SGQT5N3E">Timed Events</h2><p>You can report time or duration with every event by providing <strong>dur</strong> property of the events object. But if you want, you can also let the SDK track the duration of some specific event for you, with the <strong>start_event</strong> and <strong>end_event</strong> methods.</p><p>First, you can start tracking event time by providing name of the event (which later on will be used as key for event object)</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.start_event("timedEvent")</code></pre><p>Countly will internally mark the start of event and will wait until you end event with <strong>end_event</strong> method, setting up <strong>dur</strong> property based on how much time has passed since <strong>start_event</strong> for same event name was called.</p><pre class="wysiwyg-code-block"><code class="language-javascript">//end event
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
});</code></pre><h1 id="h_01HABTSEDFMAR3E3AT8DGSRZ98">Sessions</h1><h2 id="h_01HABTSEDF4A4P0ZKPFN0MNXYR">Manual Sessions</h2><p>The SDK does not track sessions automatically. Use the methods below to begin, extend, and end sessions yourself.</p><p>If <strong>noHeartBeat</strong> is true, the SDK does not extend the session automatically, and you need to extend it yourself.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.begin_session(noHeartBeat);</code></pre><h2 id="h_01HABTSEDFV69Z7DB61R3HYK5N">Extending a Session</h2><p>By default (if <strong>noHeartBeat</strong> was not provided in <strong>begin_session</strong>) the SDK extends the session itself. If you chose not to, you can extend it with this method and provide the seconds since the last <strong>begin_session</strong> or <strong>session_duration</strong> call, whichever was the last one.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.session_duration(sec)</code></pre><h2 id="h_01HABTSEDFZ22Z8Q8SH0DDMRGS">Ending a Session</h2><p>When a visitor leaves your app, end their session with this method, optionally providing the number of seconds since the last <strong>begin_session</strong> or <strong>session_duration</strong> call, whichever was the last one.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.end_session(sec)</code></pre><h1 id="h_01HABTSEDGBS3Z9EX21HVYSCVS">View Tracking</h1><p>This method allows you to track different parts of your application, called views. You can track how much time is spent on each part of the application.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_view("viewname");</code></pre><p>And optionally, as the second parameter, you can provide view segments (key/value pairs) to track together with the view. There is a list of reserved segment keys that should not be used:</p><ul>
<li data-list-item-id="e2cb1aa68cd9eab5d6a6b2d8752d666d1">start</li>
<li data-list-item-id="ea2a255a6403981a57fb7c0132efd4389">visit</li>
<li data-list-item-id="effe2fb47531810060b46f1fd40c52ac9">bounce</li>
<li data-list-item-id="efb999114f9a4cd8d898f52da1113936a">end</li>
<li data-list-item-id="e622e0110402c2d906cc7bc8c820a2af6">name</li>
<li data-list-item-id="eb9e1470d6cc4089d9fc5087874fa231a">domain</li>
<li data-list-item-id="e7c6484962848c28506896176bbbb83f4">view</li>
<li data-list-item-id="e26d4e7d80053df3d67b76272c5d8b2cd">segment</li>
<li data-list-item-id="e105fa9a2118b795190b94c57e164d7cc">platform</li>
</ul><pre class="wysiwyg-code-block"><code class="language-javascript">//Provide view segments
Countly.track_view("viewname", {theme:"red", mode:"fullscreen"});</code></pre><h1 id="h_01HABTSEDGC162BVG9Y5PZY0YE">Device ID Management</h1><h2 id="h_01JBXH7RBDWXGCPS8T8DQP91FE">Retrieving Current Device ID</h2><p>Countly offers a convenience method (<code>get_device_id</code>) for you to get the current user's device ID:</p><pre class="wysiwyg-code-block"><code class="language-javascript">var id = Countly.get_device_id();</code></pre><p>SDK records the type of an ID. These types are:</p><ul>
<li data-list-item-id="e3f9d9179db90903c1134d07e83423a46"><code>DEVELOPER_SUPPLIED</code></li>
<li data-list-item-id="ef3e6ba21f767342c47e63c36d6426605"><code>SDK_GENERATED</code></li>
</ul><p><code>DEVELOPER_SUPPLIED</code> device ID means this ID was assigned by your internal logic. <code>SDK_GENERATED</code> device ID means the ID was generated randomly by the SDK.</p><p>You can get the device ID type of a user by calling the <code>get_device_id_type</code> function:</p><pre class="wysiwyg-code-block"><code class="language-javascript">var idType = Countly.get_device_id_type();</code></pre><p>You can use the <code>DeviceIdType</code> enums to evaluate the device ID type you retrieved:</p><pre class="wysiwyg-code-block"><code class="language-javascript">var idType = Countly.get_device_id_type();
if (idType === Countly.DeviceIdType.SDK_GENERATED) {
  // ...do something
}
</code></pre><h2 id="h_01JBXH7RBD0G8QM2FV7EBE6488">Changing Device ID</h2><p>You can change the device ID of a user with set_id method:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.set_id("newId");</code></pre><p>This method's effect on the server will be different according to the type of the current ID stored in the SDK at the time you call it:</p><ul>
<li data-list-item-id="e4e30d8ae43ea863156f7e41a00235db4">If current stored ID is <code>SDK_GENERATED</code> then in the server all the information recorded for that device ID will be merged to the new ID you provide and old user with the <code>SDK_GENERATED</code> ID will be erased.</li>
<li data-list-item-id="e82e4e8c8bb01499dd976a659603fc513">If the current stored ID is <code>DEVELOPER_SUPPLIED</code> then in the server it will also create a new user with this new ID if it does not exist.</li>
</ul><div class="callout callout--info"><p>If you need a more complicated logic or using the SDK version 24.10.0 and below then you will need to use this method mentioned <a href="#h_01JCGJTXJW98QZKXSCEWEG9DFN">here</a> instead.</p></div><p>NOTE: The call will reject invalid device ID values. A valid value is not null, not undefined, of type string and is not an empty string.</p><h1 id="h_01HABTSEDG6E0VY2C0FHBGVMGV">Remote Config</h1><p><span style="font-weight: 400;">Remote Config feature enables you to fetch data that you have created in your server. Depending on the conditions you have set, you can fetch data from your server for the specific users that fits those conditions and process the Remote Config data in anyway you want. Whether to change the background color of your site to showing a certain message, the possibilities are virtually endless. For more information on Remote Config please check </span><a href="https://support.countly.com/hc/en-us/articles/9895605514009" target="_blank" rel="noopener noreferrer"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;">.</span><span style="font-weight: 400;"></span></p><h2 id="h_01HABTSEDGR7ACMEZQA35GFTTW">Automatic Remote Config</h2><p><span style="font-weight: 400;">Automatic Remote Config functionality is disabled by default and needs to be explicitly enabled. When automatic Remote Config is enabled, the SDK will try to fetch it upon some specific triggers. For example, after SDK initialization, changing device ID.</span></p><p><span style="font-weight: 400;">You may enable this feature by providing to the </span><em><span style="font-weight: 400;">remote_config</span></em><span style="font-weight: 400;"> flag a callback function or by setting it to true while initializing the SDK.</span></p><p><span style="font-weight: 400;">If you provide a callback, the callback will be called when the Remote Config is initially loaded and when it is reloaded if you change the device_id. This callback should have two parameters, first is for error, and second is for the Remote Config object.</span></p><pre class="wysiwyg-code-block"><code class="language-javascript">// in your Countly init script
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
});</code></pre><h3 id="h_01HABTSEDG0NX9JDM5XT7CGHTB">Fetch All Except Specific Keys</h3><p>Here the first parameter should be set to 'null' or 'undefined' and the keys that you want to omit must be provided as the second parameter as an array of keys as string. As a third parameter you can provide a callback function. <span style="font-weight: 400;">This callback should have two parameters, first is for error, and second is for the Remote Config object.</span></p><pre class="wysiwyg-code-block"><code class="language-javascript">// load all key values except specific keys, as `key1` and `key2'
Countly.fetch_remote_config(null, ["key1","key2"], function(err, remoteConfigs){
  if (!err) {
    console.log(remoteConfigs);
    // or do something else here if you want with remoteConfigs object
  }
});</code></pre><h2 id="h_01HABTSEDG68FV1AGWAMPM9XP7">Accessing Remote Config Values</h2><p><span style="font-weight: 400;">You may call </span><em><span style="font-weight: 400;">get_remote_config</span></em><span style="font-weight: 400;"> each time you would like to receive the Remote Config object of a value for a specific key or all keys from your local storage.</span></p><p><span style="font-weight: 400;">This method should be called once the Remote Config have been successfully loaded, or it will simply return an empty object or undefined values.</span></p><pre class="wysiwyg-code-block"><code class="language-javascript">//get whole Remote Config object
var remoteConfig = Countly.get_remote_config();

//or get value for specific key like 'test'
var test = Countly.get_remote_config("test");</code></pre><h2 id="h_01HABTSEDGWZWG88ZMC5YAZY9G">A/B Testing</h2><p>While fetching Remote Config, the SDK will automatically enroll the user to A/B testing. For more information on A/B testing please check <a class="cv-until-26.01" href="https://support.countly.com/hc/en-us/articles/4416496362393" target="_blank" rel="noopener noreferrer">here</a> <a class="cv-since-27.0" href="https://support.countly.com/hc/en-us/articles/30510236105756" target="_blank" rel="noopener noreferrer">here</a>.</p><h2 id="h_01HABTSEDGB39R2HAXPYK2AM4G">Consent</h2><p>If consents are enabled, to fetch the Remote Config data you have to provide the 'remote-config' consent for this feature to work.</p><h1 id="h_01HABTSEDG3ZAZTK7ARF28M1FH">User Feedback</h1><p>If there is any way you can get some user feedback, there is not a simple method to report collected data to Countly.</p><pre class="wysiwyg-code-block"><code class="language-javascript">//user feedback
Countly.report_feedback({
  widget_id:"1234567890",
  contactMe: true,
  rating: 5,
  email: "user@domain.com",
  comment: "Very good"
});</code></pre><h1 id="h_01HABTSEDG0TDK1PCNWM8QENG0">User Profiles</h1><div class="callout callout--info"><p>User Profiles is a <a href="https://countly.com/enterprise" target="_blank" rel="noopener noreferrer">Countly Enterprise</a> plugin and built-in <a href="https://countly.com/flex" target="_blank" rel="noopener noreferrer">Flex</a>.</p></div><h2 id="h_01HABTSEDG9HV99DN895KFJRCY">Setting User Properties</h2><p>If you have any details about the user/visitor, you can provide that information to Countly. This will allow you to track each and every specific user on the "User Profiles" tab.</p><p>If a parameter is set as an empty string, it will be deleted on the server side.</p><p>The list of possible parameters you can pass is:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.user_details({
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
 });</code></pre><h2 id="h_01HABTSEDGZJXM38TNGRZDK69F">Modifying Data</h2><p>Additionally, you can manipulate custom data values in different ways, like incrementing the current value on the server or storing an array of values under the same property.</p><p>Below is the list of available methods:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.userData.set(key, value) //set custom property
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
});</code></pre><h1 id="h_01M5A6Z3VSG5MXRFHRT806HVZ6">User Consent</h1><p>This section describes how to set up GDPR compliant consent management with the Countly NodeJS SDK.</p><p>When consent management is enabled, each feature of the SDK works only after consent for it is given. The SDK does not store the consent state, so your app stores the user's choices and gives them to the SDK again at every start.</p><h2 id="h_01M5A6Z3VSZNJVEQ5PB9W8C9CG">Feature Names</h2><p>The <strong>Countly.features</strong> property lists the features that need consent:</p><ul>
<li data-list-item-id="e56077cb5a910ab03ed2b1d3f2a4cd1d8">
<strong>sessions</strong>: allows sessions to be tracked</li>
<li data-list-item-id="e26bbc4db817f28b85e870899e16a07b8">
<strong>events</strong>: allows your events to be sent to the server</li>
<li data-list-item-id="e278f59b77356ff37fb783cf1b4b3616e">
<strong>views</strong>: allows views to be tracked</li>
<li data-list-item-id="ec0a929cad85d6ee530a018dacc15882e">
<strong>crashes</strong>: allows errors, crashes, and breadcrumbs to be recorded</li>
<li data-list-item-id="ec4fe3789bed742ca6d62b3db42c49b14">
<strong>attribution</strong>: allows conversions to be reported</li>
<li data-list-item-id="ecdb6b2d640c443f576d562e756487fee">
<strong>users</strong>: allows user details and custom properties to be sent</li>
<li data-list-item-id="e040372c4452a120d690fc0fd89d1ae82">
<strong>location</strong>: allows the country code, city, and IP address to be sent</li>
<li data-list-item-id="e89a08de990437373b0100a227f5eaa47">
<strong>star-rating</strong>: allows star ratings to be reported</li>
<li data-list-item-id="e9aadda1b6302aa046de24ded0cb33d71">
<strong>apm</strong>: allows performance traces to be recorded</li>
<li data-list-item-id="e4a5b1ff88f55a290a9bf5867bd207c33">
<strong>feedback</strong>: allows feedback to be reported</li>
<li data-list-item-id="e0a8aa72cadefe9c5656d8d1be579e4ff">
<strong>remote-config</strong>: allows remote config values to be downloaded</li>
</ul><h2 id="h_01M5A6Z3VSZP0XEZKVWSM3PCK5">Setup During Init</h2><p>To enable consent management, pass true to the <code>require_consent</code> flag during the SDK initialization. The SDK then tracks nothing until consent for a feature is given. SDK Manager can turn the requirement on or off, as described in the SDK Behavior Settings section.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key: "YOUR-APP-KEY",
  url: "https://your_server_url/",
  require_consent: true
});</code></pre><h2 id="h_01M5A6Z3VSCXK3X3C29FJT8212">Changing Consent</h2><p>When the user chooses what may be tracked, store their choice and give it to the SDK with <code>add_consent</code> at every start. You can pass one feature or an array of features. When the user changes their mind, call <code>add_consent</code> or <code>remove_consent</code>. The SDK reports both to the server.</p><pre class="wysiwyg-code-block"><code class="language-javascript">// give consent for one feature or several
Countly.add_consent("sessions");
Countly.add_consent(["events", "views", "crashes"]);

// remove consent
Countly.remove_consent("events");</code></pre><p>If you call <code>begin_session</code> or <code>track_view</code> before the matching consent is given, the SDK keeps the last such call and runs it once the consent is given. A consent change made right before a device ID change or a <code>flush</code> call is sent right away, under the device ID of the user who made it.</p><p>When the device ID is changed without merging, all given consent is removed, as described in the Extended Device ID Management section.</p><h2 id="h_01M5A6Z3VSWW1AEFYJ2G7R7BEC">Feature Groups</h2><p>You can group features under your own name with <code>group_features</code>, and then give or remove consent for the whole group at once:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.group_features({
  activity: ["sessions", "events", "views"],
  info: ["attribution", "users"]
});

// gives consent for sessions, events, and views
Countly.add_consent("activity");</code></pre><h2 id="h_01M5A6Z3VSXVT7PDGHMQ1VN046">Checking Consent</h2><p>To check whether consent is given for a feature or a group, call <code>check_consent</code>. To check whether any consent is given at all, call <code>check_any_consent</code>.</p><pre class="wysiwyg-code-block"><code class="language-javascript">var eventsAllowed = Countly.check_consent("events");
var anyAllowed = Countly.check_any_consent();</code></pre><h1 id="h_01M5A60DBXXHGVW7B2FGDD07V4">Security and Privacy</h1><h2 id="h_01M5A60DBXV879HQM9JY0CFAS1">Parameter Tamper Protection</h2><p>You can set an optional <code>salt</code> that the SDK uses to calculate a checksum of the request data. The SDK sends the checksum with each request, in the <code>checksum256</code> field. Set exactly the same salt on the Countly Server (<strong>Management &gt; Applications &gt; Salt for checksum</strong>). When the salt is set on the server, every request is checked for a valid checksum before it is processed.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key: "YOUR-APP-KEY",
  url: "https://your_server_url/",
  salt: "your_salt"
});</code></pre><div class="callout callout--warning"><p>Do not set a salt for an app that receives data from CountlyBulk. Countly servers do not process bulk data for apps that have a salt, and CountlyBulk prints a warning when <code>salt</code> is set.</p></div><h1 id="h_01HABTSEDHGNE0G3EBG6XX39ZE">Other Features and Notes</h1><h2 id="h_01HAXVDTRGE7AP3385T2HSWWT0">SDK Config Parameters Explained</h2><p>Here are the properties you can set up on Countly initialization:</p><ul>
<li data-list-item-id="e710c13f4af02118f862e2968b2dba141">
<strong>app_key</strong>: Mandatory! The App Key for your app which created in Countly.</li>
<li data-list-item-id="e1b99e4d00c837828905d2174aff8856e">
<strong>url</strong>: Mandatory! Countly server URL. You must use your server URL here!</li>
<li data-list-item-id="e882a6da45d2d09a55ca703a00e83989b">
<strong>device_id</strong>: To identify a visitor, SDK will auto-generate if not provided!</li>
<li data-list-item-id="ed528bf8826d22ccee06d285cbeab52bd">
<strong>clear_stored_device_id</strong>: Erases the device ID stored by an earlier run, so that the <code>device_id</code> you provide is used (default: false).</li>
<li data-list-item-id="eb07da5b89e935af87dfdf85c5cc392f6">
<strong>app_version</strong>: Version of your app or website.</li>
<li data-list-item-id="e1a21f421a379bf8ac5d5db5e1fc87acd">
<strong>country_code</strong>: Country code for your visitor.</li>
<li data-list-item-id="e0ecece0255bd8e175e1b0a4a9e7444e6">
<strong>city</strong>: Name of the city of your visitor.</li>
<li data-list-item-id="edd2b631fffd17c796c5f54fc6e06574f">
<strong>ip_address</strong>: IP address of your visitor.</li>
<li data-list-item-id="e37511b89224266eac5e8afd4f705873b">
<strong>debug</strong>: Output debug info into the console (default: false).</li>
<li data-list-item-id="e71367079ba49af7bb076aa29e028e816">
<strong>interval</strong>: Set an interval how often to check if there is any data to report and report it (default: 500 ms).</li>
<li data-list-item-id="e2163eaade76ee9e8d9e31b6b95551c16">
<strong>fail_timeout</strong>: Set time in seconds to wait after a failed connection to the server (default: 60 seconds).</li>
<li data-list-item-id="eab477396b62ee421c9488d1d2076bb9e">
<strong>request_timeout</strong>: Time in seconds to wait for the server's answer. After that, the request counts as failed and is sent again later (default: 30 seconds, minimum: 1 second).</li>
<li data-list-item-id="e65acf823b82d9191dad2fd1974396ed6">
<strong>session_update</strong>: How often in seconds should session be extended (default: 60 seconds).</li>
<li data-list-item-id="e6612d316f4bc90e8c1d081bf619a7e1a">
<strong>max_events</strong>: Maximum amount of events to send in one batch (default: 100).</li>
<li data-list-item-id="ea15ca1de8d49c0006d35745d6b98e12a">
<strong>queue_size</strong>: Maximum amount of requests to store while they cannot be sent (default: 1000).</li>
<li data-list-item-id="e9bf65f5dc4c2e0d45ba3e7050123cbee">
<strong>force_post</strong>: Force using the post method for all requests (default: false)</li>
<li data-list-item-id="ed133f29c7a46c02081c8b90cf576b0ed">
<strong>salt</strong>: Secret used to add a checksum to every request. See the Parameter Tamper Protection section above.</li>
<li data-list-item-id="ea8d3a7ca1a5b6fa83b30b6fdacdb25e2">
<strong>storage_path</strong>: Where SDK would store data, including id, queues, etc. A relative path is resolved against the app's working directory (default: ".countly-storage").</li>
<li data-list-item-id="ec788760b67d807a864f5033771257fd7">
<p><strong>storage_type</strong>: Determines which storage type will be applied. Built-in storage type options are:</p>
<ul>
<li data-list-item-id="e179f617645cf365947c7ebbcfd33c4f7">File Storage: <code>Countly.StorageTypes.FILE</code>
</li>
<li data-list-item-id="edf1ac4ddf15cc8064ea0b112bb19d3de">Memory Storage: <code>Countly.StorageTypes.MEMORY</code>
</li>
</ul>
<p>If custom_storage_method will be used, do not use the storage type. If the user did not set the storage type, SDK applies the default. Default is: <code>Countly.StorageTypes.FILE</code></p>
</li>
<li data-list-item-id="e74c24b46f4e5cef93ad6696ddce6dbb9">
<p><strong>custom_storage_method</strong>: User-given storage methods that can be used instead of the default File Storage or the optional Memory Storage methods.</p>
<ul>
<li data-list-item-id="e0955e2114c8ae5888b12b025ce7987b9">If no storage_path is provided with the custom method, the storage path will be the default path! (default: ".countly-storage")</li>
<li data-list-item-id="e31ecc9e189db300b73bfc36b47781a27">The object must contain storeGet, storeSet, and storeRemove functions!</li>
</ul>
<div class="callout callout--info"><p>Before applying this configuration option, read <a href="#h_01J9XWNKSARED5HETGGR52XGBK">this section of the document</a> to get more information about providing your storage methods</p></div>
</li>
<li data-list-item-id="e7c86795c36ee8bf8b3edee389f91687a">
<strong>require_consent</strong>: pass true if you are implementing GDPR compatible consent management. It would prevent running any functionality without proper consent (default: false).</li>
<li data-list-item-id="eee3f4a5aff6dc2eb1fc78514e07700c3">
<strong>remote_config</strong>: Enable automatic remote config fetching, provide callback function to be notified when fetching done (default: false).</li>
<li data-list-item-id="e8d8b13210528540f7526a3a7c72c129b">
<strong>http_options</strong>: Function to get http options by reference and overwrite them, before running each request.</li>
<li data-list-item-id="eb46f5fc38bae71ebfc6d3f54aa05e9f7">
<strong>max_breadcrumb_count</strong>: Maximum amount of breadcrumbs to store for crash logs (default: 100)</li>
<li data-list-item-id="e4240f79817eb47b1870c5e33bccd6b74">
<strong>metrics</strong>: Provide metrics override or custom metrics for this user. For more information on the specific metric keys used by Countly, check <a href="https://support.countly.com/hc/en-us/articles/9290669873305#h_01HABT18WWYQ2QYPZY3GHZBA9B" target="_blank" rel="noopener noreferrer">here</a>.</li>
<li data-list-item-id="e7d8ae08f859b8796a1ab79d98978b788">
<strong>standalone_worker</strong>: In a cluster worker, send the worker's data directly instead of handing it to the main process. Needed when the main process does not run the SDK, for example in PM2 cluster mode (default: false). See the Clusters and PM2 section below.</li>
<li data-list-item-id="ecc0602303136930eecc0bb17349fe1db">
<strong>behavior_settings</strong>: SDK behavior settings to use until the settings have been fetched from the server once, in the format SDK Manager exports. See the SDK Behavior Settings section below.</li>
<li data-list-item-id="e5cd216a8eacd9a295e2a353f138b5a54">
<strong>disable_sdk_behavior_settings_updates</strong>: Do not fetch the SDK behavior settings from the server (default: false).</li>
<li data-list-item-id="e44f5c92ea7ade3f9ad899365acdddea5">
<strong>disable_health_check</strong>: Do not send the health check at start (default: false).</li>
<li data-list-item-id="e89d8ba5f3973400a4b0cb0059283e4e5">
<strong>disable_backoff_mechanism</strong>: Never pause sending when the server answers slowly (default: false).</li>
</ul><p>Setting up properties in Countly NodeJS SDK is as follows</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  debug:false,
  app_key:"YOUR_APP_KEY",
  device_id:"1234-1234-1234-1234",
  url: "https://your.server.ly",
  app_version: "1.2",
  country_code: "LV",
  city: "Riga",
  storage_type: Countly.StorageTypes.MEMORY,
  ip_address: "83.140.15.1",
  http_options: function(options){
    options.headers["user-agent"] = "Test";
  },
  metrics:{
    _os: "Ubuntu",
    _os_version: "16.04",
    _device: "aws-server"
  }
});</code></pre><h2 id="h_01HPK9ZBQXA5AYYG2CVHWWWVHB">Example Integrations</h2><p><a href="https://github.com/Countly/countly-sdk-nodejs/blob/master/examples/apm_example.js" target="_blank" rel="noopener noreferrer">apm_example</a> is a simple APM integration.<br><a href="https://github.com/Countly/countly-sdk-nodejs/blob/master/examples/bulk_import_example.js" target="_blank" rel="noopener noreferrer">bulk_import_example</a> is a simple bulk import example.<br><a href="https://github.com/Countly/countly-sdk-nodejs/blob/master/examples/example.js" target="_blank" rel="noopener noreferrer">example</a> covers most of the functionalities.<br><a href="https://github.com/Countly/countly-sdk-nodejs/blob/master/examples/multi-process.js" target="_blank" rel="noopener noreferrer">multi-process</a> is a simple demonstration for multi-instancing the Countly SDK.</p><h2 id="h_01HABTSEDHW6BSYV7VT45G2KFZ">SDK Internal Limits</h2><p>If values or keys provided by the user exceeds certain internal limits, they will be truncated. Please have a look <a href="https://support.countly.com/hc/en-us/articles/9290669873305#sdk_internal_limits" target="_blank" rel="noopener noreferrer">here</a> for the list of properties effected by these limits.</p><p>These limits apply to the data you record. Countly's own events, such as views, star ratings, and feedback, keep their keys and segmentation, so that the server recognizes them. The segmentation you give to <code>track_view</code> is still limited.</p><p>You can override these internal limits during initialization. SDK Manager can change them as well, as described in the SDK Behavior Settings section below.</p><h3 id="h_01HRY51Q9K26ZGFWJS9R87N0WQ">Key Length</h3><p><code>max_key_length</code> - 128 chars by default. Keys that exceed this limit will be truncated.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "YOUR_SERVER_URL",
  max_key_length: 50
});</code></pre><h3 id="h_01HRY51XC20ZVT47JN7GYTAZ7D">Value Size</h3><p><code>max_value_size</code> - 256 chars by default. Values that exceed this limit will be truncated.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "YOUR_SERVER_URL",
  max_value_size: 12
});</code></pre><h3 id="h_01HRY521MHG6HD8P7JQ0BE7S8K">Segmentation Values</h3><p><code>max_segmentation_values</code> - 100 dev entries by default. Key/value pairs that exceed this limit in a single event will be removed.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "YOUR_SERVER_URL",
  max_segmentation_values: 67
});</code></pre><h3 id="h_01HRY526FQC2R9BQRTYB1B2VF0">Breadcrumb Count</h3><p><code>max_breadcrumb_count</code> - 100 entries by default. If the limit is exceeded, the oldest entry will be removed from stored breadcrumbs.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "YOUR_SERVER_URL",
  max_breadcrumb_count: 45
});</code></pre><h3 id="h_01HRY52BYPANSEJ27WFFMWNR1F">Stack Trace Lines Per Thread</h3><p><code>max_stack_trace_lines_per_thread</code> - 30 lines by default. Crash stack trace lines that exceed this limit (per thread) will be removed.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "YOUR_SERVER_URL",
  max_stack_trace_lines_per_thread: 23
});</code></pre><h3 id="h_01HRY52J9BCCYQ00XJ9PWY9PFZ">Stack Trace Line Length</h3><p><code>max_stack_trace_line_length</code> - 200 chars by default. Crash stack trace lines that exceed this limit will be truncated.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "YOUR_SERVER_URL",
  max_stack_trace_line_length: 10
});</code></pre><h2 id="h_01HAXVDTRGNHGD4SW5XH7NBE8W">Setting Maximum Request Queue Size</h2><p>When you initialize Countly, you can specify a value for the <code>queue_size</code> flag. This flag limits the number of requests that can be stored in the request queue when the Countly server is unavailable or experiencing connection problems.</p><p>If the server is down, requests sent to it will be queued on the device. If the number of queued requests becomes excessive, it can cause problems with delivering the requests to the server, and can also take up valuable storage space on the device. To prevent this from happening, the <code>queue_size</code> flag limits the number of requests that can be stored in the queue.</p><p>If the number of requests in the queue reaches the <code>queue_size</code> limit, the oldest requests in the queue will be dropped, and the newest requests will take their place. This ensures that the queue does not become too large, and that the most recent requests are prioritized for delivery. Raw requests made with <code>request</code> count towards this limit as well.</p><p>If you do not specify a value for the <code>queue_size</code> flag, the default setting of 1,000 will be used. SDK Manager can change it with <strong>Request Queue Size</strong>.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "https://try.count.ly",
  queue_size: 5000
});</code></pre><h2 id="h_01M5A60DBYD7PMF5TZX18TCMHM">Request Timeout Duration</h2><p>A request fails when the server sends nothing for 30 seconds, or when the connection closes before the whole answer arrives. The SDK then sends the request again later. To change the time, set <code>request_timeout</code> in seconds. The minimum is one second. The option works the same way in CountlyBulk.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key: "YOUR-APP-KEY",
  url: "https://your_server_url/",
  request_timeout: 60
});</code></pre><h2 id="h_01HAXVDTRK5DCMFC9FKEDKD529">Attribution</h2><p>When using Countly attribution analytics, you can also report conversion to Countly server, for e.g., when visitor purchased something or registered.</p><p>Note: that conversion for each user may be reported only once, all other conversions will be ignored for this same user</p><pre class="wysiwyg-code-block"><code class="language-javascript">//or provide campaign id yourself
Countly.report_conversion("MyCampaignID");</code></pre><h2 id="h_01HAXVDTRKE32GSAT0EJ4MF7G1">Make Direct Request</h2><p>If you are switching between users a lot, or changing some other data, which is hard to handle over multiple processes, etc. You can simply make a raw request with all possible SDK parameters described in <a href="https://api.count.ly/reference/i" target="_blank" rel="noopener noreferrer">API reference</a></p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.request({
  app_key:"somekey", 
  device_id:"someid", 
  events:"[{'key':'val','count':1}]", 
  metrics:"{'_os':'Linux'}",
  begin_session:1
});</code></pre><p>The SDK sends these values as they are, without applying the internal limits, and the request counts towards the request queue size.</p><h2 id="h_01J9XWNKSARED5HETGGR52XGBK">Providing Custom Storage Methods</h2><p>Countly NodeJS SDK permits the user to use their storage methods. To replace the SDK's built-in storage options (File and Memory) during configuration, you can provide preferred storage methods within an object to the <code>custom_storage_method</code> parameter.</p><p>The custom object must contain the storeSet, storeGet, and storeRemove functions for the SDK to accept the user-given methods and function correctly!</p><p>Objects containing the methods with correct naming will be evaluated as valid objects, and the SDK will use the provided custom methods as internal storage methods.</p><p>While evaluating objects, SDK checks for, if:</p><ul>
<li data-list-item-id="e02077ee09610248fe0d9fa87c19bc85c">an object is provided</li>
<li data-list-item-id="ed24336c4be261f22ad59c963457ba966">that object has the valid keys (storeSet, storeGet, storeRemove)</li>
<li data-list-item-id="ed5337d2d3a460bb38ce509f7bd970139">the values are functions</li>
</ul><p>In cases where an invalid object is provided as the custom method, SDK will ignore the provided object and switch back to the default storage type, File storage.</p><p>Keep in mind that passing the internal validity check for the methods does not guarantee that the custom logic applied is correct. You must ensure that your custom implementation functions properly and that the SDK runs without issues when integrated with the custom methods.</p><p>If custom storage methods are provided, do not fill <code>storage_type</code> parameters during configuration.</p><p>If, during configuration, <code>storage_path</code> parameter is not provided, SDK will use the default storage path, a <code>.countly-storage</code> folder in the app's working directory. This parameter must be provided to use custom methods with other desired paths!</p><p>Custom Storage Object must contain the 3 main methods SDK uses internally;</p><ul>
<li data-list-item-id="ed7dfe7bfcdcd24fa2e3a5156e38a3e82">
<strong>storeSet(key, value, callback)</strong> - must save the provided key/value pair into the storage. Callback is a function that is invoked to indicate the result of the operation after the operation is complete or failed. Parameters:<ul>
<li data-list-item-id="e4d55cf3d967c854a220380fde0fef7ab">
<strong>key(string)</strong> - the key to associate with the value.</li>
<li data-list-item-id="e667270a63653d9dcdb2d984581024b74">
<strong>value(null | boolean | number | string | object)</strong> - the value to store (can be null, primitive, or an object).</li>
<li data-list-item-id="e1eb9da0ee6624ce970eeeacb122037c3">
<strong>callback(function)</strong> - after the value is stored under the given key, you should call the callback if given, with the error object of the failed operation or with null if the operation succeeds.</li>
</ul>
</li>
<li data-list-item-id="e0dc459eb107ffff01e94ed856f5b4f85">
<strong>storeGet(key, def)</strong> - must return the value for the provided key. If the value for the key does not exist, it should return the def value. Parameters:<ul>
<li data-list-item-id="e8bb42a17944eb2a9b255652cde6f7f97">
<strong>key(string)</strong> - the key that's associated with the value.</li>
<li data-list-item-id="ec7fa501328f85a3b643d20d9e660f793">
<strong>def(null | boolean | number | string | object)</strong> - default value to use if it doesn't set (can be null, primitive, or an object).</li>
</ul>
</li>
<li data-list-item-id="e439f53ae321df8269bfa7e0044310b23">
<strong>storeRemove(key)</strong> - must remove the key and value from the storage for the provided key. Parameters:<ul><li data-list-item-id="e471736f90890197f1658de959a96f8df">
<strong>key(string)</strong> - the key that's associated with the value to remove.</li></ul>
</li>
</ul><p>Custom Storage Method object should be like this:</p><pre class="wysiwyg-code-block"><code class="language-javascript">const customStorageMethods = {
    /**
     * @example
     * customStorageMethods.storeSet('myKey', 'myValue', function(error) {
     *   if (error) {
     *     console.error('Failed to store value:', error);
     *   } else {
     *     console.log('Value stored successfully.');
     *   }
     * });
     */
    storeSet: function(key, value, callback) {
        // your storeSet method
    },
    /**
     * @example
     * let value = customStorageMethods.storeGet('myKey', 'defaultValue');
     * console.log('Retrieved value:', value);
     */
    storeGet: function(key, def) {
        // your storeGet method
    },
    /**
     * @example
     * customStorageMethods.storeRemove('myKey');
     */
    storeRemove: function(key) {
        // your storeRemove method
    },
};</code></pre><h2 id="h_01JCGJTXJW98QZKXSCEWEG9DFN">Extended Device ID Management</h2><p>In some cases you may want to change the ID of the user/device that you provided or Countly generated automatically, for example, when user was changed.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.change_id("myNewId");</code></pre><div class="callout callout--warning"><p><span style="font-weight: 400;">If device ID is changed without merging and consent was enabled, all previously given consent will be removed. This means that all features will cease to function until new consent has been given again for that new device ID.</span></p></div><p>When you change the device ID without merging, the SDK first sends the previous user's open view duration and unsaved custom property changes under the previous device ID. It also clears the stored remote config values, the crash breadcrumbs, and the calls waiting for consent, so that nothing of the previous user carries over to the new one. Remote config values that were still downloading for the previous user are ignored, and the <code>fetch_remote_config</code> callback receives an error. An empty device ID is ignored with a warning.</p><p>In some cases, you may also need to change user's device ID in a way, that server will merge data of both user IDs (existing and new ID you provided) on the server, for e.g., when user used website without authenticating and have recorded some data, and then authenticated and you want to change ID to your internal id of this user, to keep tracking it across multiple devices.</p><p>This call will merge any data recorded for current ID and save it as user with new provided ID.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.change_id("myNewId", true);</code></pre><h2 id="h_01M5A60DBYQH3WQRYGQGAWVEDW">Clusters and PM2</h2><p>In a Node.js cluster, the workers hand their data to the main process, which sends it, so the main process must run the SDK too. When it does not, for example in PM2 cluster mode, a worker prints a warning, also when logging is off, and nothing it records is sent. In that case, set <code>standalone_worker</code> so that each worker sends its own data:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key: "YOUR-APP-KEY",
  url: "https://your_server_url/",
  standalone_worker: true,
  device_id: "my-service"
});</code></pre><p>Each worker then keeps its data in its own <code>worker-&lt;number&gt;</code> folder inside the storage folder. The folder is numbered by PM2's instance number, or else by the cluster worker ID. The cluster worker ID changes when a worker restarts, so pass a <code>device_id</code> to keep one device ID.</p><p>The workers and the main process exchange messages that have a <code>cly</code> property. Your own <code>message</code> handlers in the main process and in workers receive these messages as well, so ignore messages with a <code>cly</code> property. In a worker that hands its data to the main process, <code>flush</code> resolves <code>false</code>, because the main process sends the data.</p><h2 id="h_01M5A60DBYRFPG5WZY30SYNBAQ">SDK Behavior Settings</h2><p>The SDK follows the SDK behavior settings set for your app in SDK Manager. In the Sidebar of Countly, go to <strong>Utilities &gt; SDK Manager</strong>. The SDK fetches the settings at start, every four hours by default, and after a device ID change. It stores them, so they also apply from the next start on, before the server answers.</p><p>A setting set in SDK Manager takes precedence over the matching init option. When the setting is removed from SDK Manager, the init option or the default applies again. For more information on how the settings work, see <a href="https://support.countly.com/hc/en-us/articles/21551709869980#h_01K01WEVMX2JA8N8SW0QKE7X8C" target="_blank" rel="noopener noreferrer">How SDKs Work</a>.</p><div class="callout callout--info">
<p><strong class="callout__title">Availability</strong></p>
<p>All of the settings below need Countly 26.01 or later. Countly 25.03 offers Allow Tracking and Allow Networking. On older servers, the SDK keeps its init options and defaults.</p>
</div><p>The Node.js SDK follows these settings:</p><ul>
<li data-list-item-id="e0352a16280abc0ac609d81758f14a80e">
<strong>Allow Tracking</strong>: when it is turned off, the SDK records nothing new, including consent changes and <code>request</code> calls. Data recorded before is still sent.</li>
<li data-list-item-id="e1eb06787a93b6d27e2a90187cbf6e04c">
<strong>Allow Networking</strong>: when it is turned off, the SDK keeps new data stored and sends it once networking is turned on again. Meanwhile, <code>flush</code> resolves <code>false</code> right away, and <code>fetch_remote_config</code> calls its callback with an error.</li>
<li data-list-item-id="ebcce481f25ad42687cbed31493d21fb3">
<strong>Allow Session Tracking</strong>, <strong>Allow View Tracking</strong>, <strong>Allow Custom Event Tracking</strong>, <strong>Allow Crash Tracking</strong>, and <strong>Allow Location Tracking</strong>, each on its own.</li>
<li data-list-item-id="e8364596f1c3eb4b1e2ce61b3b400b9e2">
<strong>Require Consent</strong>: SDK Manager can make consent required, or lift a requirement set with <code>require_consent</code>. When SDK Manager does not set it, <code>require_consent</code> applies.</li>
<li data-list-item-id="eb8eca1aa38ca40f9f2434963b938df78">
<strong>Request Queue Size</strong>, <strong>Event Queue Size</strong>, and <strong>Session Update Interval</strong>.</li>
<li data-list-item-id="e04b7f4c81a50bd2c1e98f48e0519e9bd">The SDK limits: <strong>Max Key Length</strong>, <strong>Max Value Size</strong>, <strong>Max Number of Segments</strong>, <strong>Max Breadcrumb Count</strong>, <strong>Max Trace Line Per Thread</strong>, and <strong>Max Trace Length Per Line</strong>.</li>
<li data-list-item-id="eef32976048e7c44ba19b7cab227e5cee">
<strong>Request Drop Age</strong>: queued requests older than this number of hours are dropped instead of sent, and a <code>flush</code> call waiting for them resolves <code>false</code>. It is off by default.</li>
<li data-list-item-id="eae16b659aaa48864a8f78dfabbf13a6b">The backoff settings described in the Backoff Mechanism section below, and <strong>SDK Behavior Update Interval</strong>.</li>
</ul><p>The settings request is sent also when consent is required and not given, and while networking is turned off, so that a change in SDK Manager always reaches the SDK.</p><h3 id="h_01M5A60DBY8HDM7NFJ4BXHVKNB">Providing Settings</h3><p>Until the SDK has fetched the settings once, it uses its init options. To apply settings from the very first start, for example for a process that must not send anything until SDK Manager allows it, download them with the <strong>Download Config</strong> button in SDK Manager, which saves an <code>sdk-config.json</code> file. Then pass its content with <code>behavior_settings</code>. Settings fetched and stored from the server take precedence over them.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key: "YOUR-APP-KEY",
  url: "https://your_server_url/",
  // the file saved with Download Config
  behavior_settings: require("./sdk-config.json")
});</code></pre><p>You can also write the settings yourself, in the same format, for example <code>{ c: { tracking: false } }</code>.</p><h3 id="h_01M5A60DBYBYEZJ1F0P1YW2JC2">Disabling Updates</h3><p>To keep the SDK from fetching the settings, set <code>disable_sdk_behavior_settings_updates</code>. Settings stored earlier and settings passed with <code>behavior_settings</code> still apply.</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key: "YOUR-APP-KEY",
  url: "https://your_server_url/",
  disable_sdk_behavior_settings_updates: true
});</code></pre><h2 id="h_01M5A60DBYA90N015Z9S1VDYZT">SDK Health Check</h2><p>Once per start, after fetching the SDK behavior settings, the SDK sends a health check. It reports the number of errors and warnings the SDK logged, also when logging is off, and the status code and answer of the last request the server refused. It also reports how often sending paused because the server answered slowly, and the app version.</p><p>You can see the results in the Health Check tab of SDK Manager, which helps you find out why data is missing. The SDK keeps the numbers until the server confirms them. The health check is sent also when consent is required and not given, and not while networking is turned off. For more information, see <a href="https://support.countly.com/hc/en-us/articles/21551709869980#h_01K01WF6DNARCG2YS6FQ56MK72" target="_blank" rel="noopener noreferrer">How SDKs Work</a>.</p><p>To turn the health check off, set <code>disable_health_check</code>:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key: "YOUR-APP-KEY",
  url: "https://your_server_url/",
  disable_health_check: true
});</code></pre><h2 id="h_01M5A60DBZM261H6WP31D2AFV5">Backoff Mechanism</h2><p>When the server needs 10 seconds or more to answer a request, the SDK pauses sending for 60 seconds, so that a busy server can recover. It pauses only when its request queue is at most half full and the request was recorded within the last 24 hours, so a large backlog is still sent without pauses. <code>flush</code> does not wait for a pause.</p><p>SDK Manager can change these values with <strong>Backoff Timeout Limit</strong>, <strong>Backoff Requests Queue Percentage</strong>, <strong>Backoff Requests Age</strong>, and <strong>Backoff Delay</strong>, or turn the mechanism off with <strong>Enable Backoff Mechanism</strong>. For a detailed explanation, see <a href="https://support.countly.com/hc/en-us/articles/9290669873305#h_05JJ9EJ330VBFVZRZEWZYSZT30" target="_blank" rel="noopener noreferrer">A Deeper Look at SDK Concepts</a>.</p><p>To never pause, whatever the SDK Manager settings are, set <code>disable_backoff_mechanism</code>:</p><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
  app_key: "YOUR-APP-KEY",
  url: "https://your_server_url/",
  disable_backoff_mechanism: true
});</code></pre><h1 id="h_01HNANT8H3P3W2PXB0CCY2FNBW">FAQ</h1><h2 id="h_01M5A60DBZXDVD73MPZ9AB28KV">Where Does the SDK Store the Data?</h2><p>In a <code>.countly-storage</code> folder in your app's working directory, unless you set <code>storage_path</code>, use the memory storage type, or provide your own storage methods. The SDK Data Storage section above describes the details.</p><h2 id="h_01HNANK3XPZ7429V5Z2FJ9MMZ5">What Information is Collected by the SDK?</h2><p>The data that SDKs gather to carry out their tasks and implement the necessary functionalities is mentioned <a href="https://support.countly.com/hc/en-us/articles/9290669873305#h_01HJ5MD0WB97PA9Z04NG2G0AKC" target="_blank" rel="noopener noreferrer">here</a></p><p>At start, the SDK also sends an SDK behavior settings request and a health check. Both carry the app key, the device ID and its type, the SDK name and version, the app version, and the time of the request. The health check also carries the SDK's own error and warning counts, and the status code and answer of the last request the server refused.</p>