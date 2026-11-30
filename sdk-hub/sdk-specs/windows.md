---
title: "Windows"
id: 360037754691
url: https://support.countly.com/hc/en-us/articles/360037754691-Windows
section: "SDK Specs"
edited_at: 2026-11-24T14:46:19Z
---

<p>This documentation is for the Countly Windows SDK version 26.1.X. The SDK source code repository can be found <a href="https://github.com/Countly/countly-sdk-windows" target="_blank" rel="noopener noreferrer">here</a>.</p><div>
<p>The Countly Windows SDK implements the following explicit flavors:</p>
<ul>
<li data-list-item-id="ebddfbba21aec59d482deb71107e610dd">.NET Standard 2.0</li>
<li data-list-item-id="eec193d7b1f53ac592d241ad374f56ff6">.NET Framework 3.5</li>
<li data-list-item-id="ef0d1e51198e503dee072e6ca6c391b7d">.NET Framework 4.5</li>
</ul>
</div><p>The SDK is distributed as two NuGet packages: <code>Countly</code>, which is the core analytics SDK, and <code>Countly.UI.WebView2</code>, which is an optional UI package that displays feedback widgets and content in desktop applications.</p><p>To examine the example integrations please have a look <a href="#h_01HNFMRRC2N7DE6WB88PJ8DXA4">here</a>.</p><style>
    .tab-text-content {
      border: 1px solid #d8dcde;
      padding: 20px;
      border-radius: 6px;
      background: #fff;
    }
    .wysiwyg-code-block {
      background: #fff;
      padding: 15px;
      border-radius: 4px;
      border: 1px solid #d8dcde;
      font-family: monospace;
      white-space: pre;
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
  </style><h1 id="h_01HABTXQF7822Y2MQ0PHE8ARYH">Adding the SDK to the Project</h1><p>To install the package, you can use either the NuGet Package Manager or the Package Manager Console. When you install a package, NuGet records the dependency, either in your project file or a <code>packages.config</code> file (depending on the project format).</p><ol>
<li data-list-item-id="ee6cdbe55eeca827994b7cf91cc556dfa">In Solution Explorer, right-click <strong>References/Dependencies</strong> and choose <strong>Manage NuGet Packages</strong>.<br><img src="https://support.countly.com/hc/article_attachments/29589180729244" width="735" height="469">
</li>
<li data-list-item-id="e385f6b37a6d1f5105b33f878321318d5">Choose "nuget.org" as the <strong>Package source</strong>, select the <strong>Browse</strong> tab, search for <strong>Countly</strong>, select that package in the list, and select <strong>Install</strong>:<img src="https://support.countly.com/hc/article_attachments/29589180730652" width="1145" height="272">
</li>
<li data-list-item-id="e9c435594a65249203f847b12fbbd1dfb">Accept any license prompts.</li>
</ol><h2 id="h_01KZZGGJWS52871J82XN17EX84">Adding the UI Package</h2><p>The optional <code>Countly.UI.WebView2</code> package is only needed if you want the SDK to display feedback widgets (WPF and WinForms) or content (WPF) on screen. It targets .NET Framework 4.6.2 and .NET 8.0 (Windows), and it depends on the core <code>Countly</code> package and <code>Microsoft.Web.WebView2</code>.</p><p>You can install it the same way from nuget.org by searching for <strong>Countly.UI.WebView2</strong>, or from the Package Manager Console:</p><pre class="language-bash">Install-Package Countly.UI.WebView2</pre><p>At runtime the package requires the Microsoft Edge WebView2 Evergreen Runtime on the machine. It is preinstalled on Windows 11 and on most updated Windows 10 devices. You can check its availability with:</p><pre class="language-csharp">bool available = WebView2Runtime.IsAvailable(out string version);</pre><p>If the runtime is missing, presentation calls log the problem and return without showing anything: they never throw.</p><h1 id="h_01HABTXQF7MZ5YDN38PTFQ6B4K">SDK Integration</h1><p class="anchor-heading">Before you can use any Countly functionality, you need to call <code>Countly.Instance.Init</code> to initiate the SDK.</p><h2 id="h_01HABTXQF7GE3ZK9NC41QE68ME">Minimal Setup</h2><p>The shortest way to initiate the SDK is with this call:</p><pre class="language-csharp">//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "COUNTLY_SERVER_URL";
cc.appKey = "COUNTLY_APP_KEY";
cc.appVersion = "1.2.3";

//initiate the SDK with your preferences
Countly.Instance.Init(cc);</pre><p>In the <code>CountlyConfig</code> object, you provide appKey and your Countly server URL. Please check <a href="https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#h_01HABSX9KX44C9SF48WRPQNCP3">here</a> for more information on how to acquire your application key (APP_KEY) and server URL.</p><p><strong>Note:</strong> The SDK targets multiple profiles. Therefore for some of them, there are feature differences. Either with additional function calls or with additional fields in the CountlyConfig object.</p><div class="callout callout--info"><p>If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from <a href="https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#h_01HABSX9KXE6YKVETHDWPP8J3K" target="blank">here</a>.</p></div><h2 id="h_01HABTXQF79D0GQFAPY6K8C37H">SDK Data Storage</h2><p>Cached requests and other SDK relevant information is stored in files in a named folder. All platform targets call that folder "countly".</p><p>All platform targets except .net35 will use <a href="https://docs.microsoft.com/en-us/dotnet/standard/io/isolated-storage">IsolatedStorage</a> for that. .net35 will store that named folder in the same folder as the executable by default.</p><p>If there are permission limitations for your app targeting .net35, then there is a call where you can change the path for the named storage folder. You can change that by using this:</p><pre class="language-csharp">Countly.SetCustomDataPath("C:\path\to\new\folder\");</pre><h2 id="h_01HABTXQF7WJC67B24Q8DGE9PF">SDK Notes</h2><h3 id="h_01HABTXQF7K6MEWFKJR5D5GVPR">Additional Info for UWP Project Setup</h3><p>It is possible to register an unhandled crash handler during SDK initialization. To do that, you need to provide a link to your application.</p><pre class="language-csharp">var cc = new CountlyConfig
{
  serverUrl = "SERVER_URL",
  appKey = "APP_KEY",
  appVersion = "1.2.3",
};

await Countly.Instance.Init(cc);</pre><h1 id="h_01HABTXQF7QV573QQXWM8HWVX3">SDK Logging / Debug Mode</h1><p>The first thing you should do while integrating our SDK is to enable logging. If logging is enabled, then our SDK will print out debug messages about its internal state and encounter problems. To enable logging you need to do the following two steps:</p><p><strong>Step 1</strong>: Enable SDK logging using the following call:</p><pre class="language-csharp">Countly.IsLoggingEnabled = true;</pre><p>You can turn it on and off in any place of your code.</p><p><strong>Step 2</strong>: Go to project properties, select the 'Build' tab and make sure the following things are correct.</p><ul>
<li data-list-item-id="e148e220d7b11c272448553cd6b8b7713">Configuration: Debug</li>
<li data-list-item-id="e21d502dacee60981c71fc68cb9b25e53">"Define DEBUG constant" is checked</li>
</ul><p><img src="https://support.countly.com/hc/article_attachments/6537183236249" alt="mceclip1.png"></p><p>Log messages written in the application will show up in 'Output' windows.</p><p><img src="https://support.countly.com/hc/article_attachments/6537211113369" alt="mceclip4.png"></p><h2 id="h_01KZZGGJWSSQW2MFR2SF7S8959">Log Listener</h2><p>You may want to capture the SDK logs with your own logging infrastructure, e.g., in release builds where printing to the console is not desirable. For that, you can register a log listener during initialization. The listener receives every SDK log message together with its level, and it fires independently of the console logging flag.</p><pre class="language-csharp">//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "COUNTLY_SERVER_URL";
cc.appKey = "COUNTLY_APP_KEY";
cc.appVersion = "1.2.3";

//register a log listener
cc.SetLogListener((message, level) =&gt; {
    MyLogger.Write(level + ": " + message);
});

//initiate the SDK with your preferences
Countly.Instance.Init(cc);</pre><p>The provided log levels are: <code>VERBOSE</code>, <code>DEBUG</code>, <code>INFO</code>, <code>WARNING</code>, and <code>ERROR</code>. An exception thrown inside your listener cannot break the SDK.</p><h1 id="h_01HABTXQF82Z61FH639NC5FGSV">Crash Reporting</h1><p>The Countly SDK for Windows can collect <a href="https://support.count.ly/hc/en-us/articles/4404213566105-Crashes-Errors" target="_blank" rel="noopener noreferrer">Crash Reports</a>, which you may examine and resolve later on the server.</p><h2 id="h_01HABTXQF8Y0RYTXQBPQB8S4T5">Automatic Crash Handling</h2><p>Windows SDK does not have a built in automatic crash handling logic as it tries to be platform agnostic. However automatic crash handling is possible if the project type / platform target supports an unhandled exception handler.</p><p>In that case you would subscribe to that handler and report the received crash to the SDK with the handled exception method <code>RecordException</code> given below by providing the <code>unhandled</code> parameter as <code>true</code>. This way the crash details and device properties would be saved and sent to the server on the next app launch.</p><p>You can check some platform specific recommendations from <a href="#h_01J14B8K2JA0CX21YNCC0EWBRH" target="_blank" rel="noopener noreferrer">here</a>.</p><h2 id="h_01HABTXQF8WV6H2G2XNWXNTFBT">Handled Exceptions</h2><p>You might catch an exception or similar error during your app's runtime. You may also log these handled exceptions to monitor how and when they are happening. To log exceptions you can use the <code>RecordException</code> method:</p><pre class="language-csharp">Dictionary&lt;string, string&gt; customInfo = new Dictionary&lt;string, string&gt;{
  { "customData", "customValue" }
};

try {
  throw new Exception("It is an exception");
} catch (Exception ex) {
  Countly.RecordException(ex.Message, ex.StackTrace, customInfo, false);
}</pre><p>Parameters it takes are:</p><ul>
<li data-list-item-id="e9d0712b6c00d77559fa70d080523463d">
<strong>error -</strong> A string that contains a detailed description of the exception.</li>
<li data-list-item-id="eb88be5f82d455711e31faa6739b76a05">
<strong>stackTrace -</strong> A string that describes the contents of the call stack.</li>
<li data-list-item-id="e451509ae4c3805f31f2c27da62cf39e3">
<strong>customInfo -</strong> A Dictionary with string key/value pairs to be reported with the crash.</li>
<li data-list-item-id="e14251f8e61295352468cfbf9be5b3282">
<strong>unhandled -</strong> A bool value indicating if the crash was fatal or not.</li>
</ul><p>If <code>unhandled</code> is set to <code>true</code> the crash report will be saved and sent at the next app start.</p><p>If you have handled an exception and it turns out to be fatal to your app, you may use the following shorthand method:</p><pre class="language-csharp">Countly.RecordUnhandledException(ex.Message, ex.StackTrace);</pre><h2 id="h_01HABTXQF8XYTZNNY07Z52XPDR">Crash Breadcrumbs</h2><p>Throughout your app, you can record string values (crash breadcrumbs) that could describe previous steps that were taken in your app before the crash. After a crash happens, they will be sent together with the crash report.</p><p>The following command adds a crash breadcrumb:</p><pre class="language-csharp">Countly.Instance.AddCrashBreadCrumb("breadcrumb");</pre><h2 id="h_01HABTXQF8BRT1FY1PR381RVJV">Consent</h2><p>This feature uses <code>Crashes</code> consent. No additional crash logs will be recorded if consent is required and not given.</p><h1 id="h_01HABTXQF8MKDPZ7J8JRS7AAEJ">Events</h1><p>An <a href="http://resources.count.ly/docs/custom-events">event</a> is any type of action that you can send to a Countly instance, e.g., purchases, changed settings, view enabled, and so on, letting you get valuable information about your application.</p><p>There are a couple of values that can be set when recording an event. The main one is the <strong>key</strong> property which would be the identifier/name for that event. For example, in case a user purchased an item in a game, you could create an event with the key 'purchase'.</p><p>Optionally there are also other properties that you might want to set:</p><ul>
<li data-list-item-id="eeeea0e4c11ab5e259dd0b0212b2ee704">
<strong>Count -</strong> a whole numerical value that marks how many times this event has happened. The default value for that is <strong>1</strong>.</li>
<li data-list-item-id="e1cb1534d0e84fb9bed9f8ebc1a80ad4e">
<strong>Sum -</strong> This value would be summed across all events in the dashboard. For example, in-app purchase events sum of purchased items. Its default value is <strong>null</strong>.</li>
<li data-list-item-id="e2be4a23d4deaf7efa0510b34c06c9010">
<strong>Duration -</strong> Used to record and track the duration of events. The default value is <strong>null</strong>.</li>
<li data-list-item-id="e50eff6e1b15fb4edccb47e29444b2e8a">
<strong>Segmentation -</strong> A value where you can provide custom segmentation for your events to track additional information. It is a key and value map. The accepted data types for the value are "String".</li>
</ul><h2 id="h_01HABTXQF8CACQNG6DNTEMRJA2">Recording Events</h2><p>Here is a quick way to record an event:</p><pre class="language-csharp">Countly.RecordEvent("event-key");</pre><p>Based on the example below of an event recording a <strong>purchase</strong>, here is a quick summary of the information for each usage:</p><ul>
<li data-list-item-id="eea25584634cb6e5ad3dee7ecbb8b4f78">Usage 1: how many times <strong>purchase</strong> event occurred.</li>
<li data-list-item-id="e4494a443350902516474a21b6b6d81e1">Usage 2: how many times <strong>purchase</strong> event occurred + the total amount of those purchases.</li>
<li data-list-item-id="e656e2694c8fc8fd1bb54da022189d6b5">Usage 3: how many times <strong>purchase</strong> event occurred + which countries and application versions those purchases were made from.</li>
<li data-list-item-id="e519b1b3fcb0e4e1672a8561cf04febde">Usage 4: how many times <strong>purchase</strong> event occurred + the total amount both of which are also available segmented into countries and application versions.</li>
<li data-list-item-id="e8cd968ec15f5a7bd7a8f4c3fd3fef94c">Usage 5: how many times <strong>purchase</strong> event occurred + the total amount and duration both of which are also available segmented into countries and application versions.</li>
</ul><p><strong>1. Event key and count</strong></p><pre class="language-csharp">await Countly.RecordEvent("purchase", 3);</pre><p><strong>2. Event key, count, and sum</strong></p><pre class="language-csharp">await Countly.RecordEvent("purchase", 3, 0.99);</pre><p><strong>3. Event key and count with segmentation(s)</strong></p><pre class="language-csharp">Segmentation segmentation = new Segmentation();
segmentation.Add("country", "Germany");
segmentation.Add("app_version", "1.0");

await Countly.RecordEvent("purchase", 3, segmentation);</pre><p><strong>4. Event key, count, and sum with segmentation(s)</strong></p><pre class="language-csharp">Segmentation segmentation = new Segmentation();
segmentation.Add("country", "Germany");
segmentation.Add("app_version", "1.0");

await Countly.RecordEvent("purchase", 3, 2.97, segmentation);</pre><p><strong>5. Event key, count, sum, duration with segmentation(s)</strong></p><pre class="language-csharp">Segmentation segmentation = new Segmentation();
segmentation.Add("country", "Germany");
segmentation.Add("app_version", "1.0");

await Countly.RecordEvent("purchase", 3, 2.97, 122.45, segmentation);</pre><p>These are only a few examples of what you can do with Events. You may go beyond those examples and use country, app_version, time_of_day, and any other segmentation of your choice that will provide you with valuable insights.</p><h2 id="h_01HABTXQF92CFPQMRB9MV411MM">Timed Events</h2><p>Timed events are events which gives you the ability to calculate the duration it takes for an event to take place with respect to any arbitrary point you choose. Timed events must be handled manually, where they need a call to start the event and another call to end the event. First call is used to start an internal timer which would continue counting until the second call is used to stop it and record the duration. This second call would end the timer, create an event with the given name and the with the duration from the timer and send it to the event queue. If this second call has not been called or if the app has been closed before calling it, no event would be created. As the timer is stored at the memory of the device, if you close the app before ending the event, you will have to start all over when you open the app later again.</p><pre class="language-csharp">string eventName = "Some event";

//start some event with the event name "Some event"
Countly.Instance.StartEvent(eventName);
//wait some time

//end the event with the same event name "Some event"
Countly.Instance.EndEvent(eventName);</pre><p>You may also provide additional information when ending an event. In that case, you can provide the segmentation, count, or sum values. The default values for those are "null", 1, and 0.</p><pre class="language-csharp">string eventName = "Some event";

//start some event
Countly.Instance.StartEvent(eventName);
//wait some time

Segmentation segmentation = new Segmentation();
segmentation.Add("wall", "orange");

//end the event while also providing segmentation information
Countly.Instance.EndEvent(eventName, segmentation);</pre><p>Here are other options to end timed events:</p><pre class="language-csharp">//end the event while providing segmentation information and count
Countly.Instance.EndEvent("timed-event", segmentation, 4);

//end the event while providing segmentation information, count and sum
Countly.Instance.EndEvent("timed-event", segmentation, 4, 10);</pre><p>You may cancel an already started timed event in case it is not needed anymore:</p><pre class="language-csharp">//start some event
Countly.Instance.StartEvent(eventName);
//wait some time

//cancel the event
Countly.Instance.CancelEvent(eventName);</pre><h2 id="h_01HABTXQF9ZWR02CQHMJ74Y497">Consent</h2><p>This feature uses <code>Events</code> consent. No additional events will be recorded if consent is required and not given.</p><p>When consent is removed, all previously started timed events will be cancelled.</p><h1 id="h_01HABTXQF9T19CW94K1JKR0T4S">Sessions</h1><h2 id="h_01HABTXQF9W6WKTVV7X61DCC7Q">Manual Sessions</h2><p>After you have initiated the SDK, call <code>Countly.Instance.SessionBegin()</code> when you want to start tracking the user session. Usually, that is called in the entry point of the app.</p><p>Call <code>Countly.Instance.SessionEnd()</code> before the app is closed to mark the end of the apps session.</p><p>The SDK will send an update request every 60 seconds, to track how long the session is.</p><p>That time is tracked using an internal timer. Some usage scenarios (like using the SDK in a console application) can prevent the timer from working. In those circumstances, you can manually call <code>Countly.Instance.SessionUpdate(elapsedTime)</code> to track the passage of time. You should still call it about every minute.</p><pre class="language-csharp">//start the user session
Countly.Instance.SessionBegin();

//end the user session
Countly.Instance.SessionEnd();

//update the session manually
int elapsedTime = 60;//elapsed time in seconds
Countly.Instance.SessionUpdate(elapsedTime);</pre><h1 id="h_01HABTXQF9CRMPFGV4SVBTDZ7A">View Tracking</h1><h2 id="h_01HABTXQF9ND3P0REY072BVGFA">Manual View Recording</h2><p>The SDK provides a call to record views in your application. More information about how to use them can be found <a href="https://resources.count.ly/docs/view-analytics">here</a>. You only need to provide the name for the view.</p><pre class="language-csharp">Countly.Instance.RecordView("Some View");</pre><h1 id="h_01HABTXQF9BT70PJB4WDD4DEA8">Device ID Management</h1><p>To link events, sessions, crashes, etc to a user, a deviceId is used. It is usually generated by the SDK. It is then saved locally and then reused on every init unless the developer supplies its own device Id.</p><p>Ideally, the same device Id would be generated on the same device when using the same generation method. This way it would be possible to track users on reinstalls.</p><h2 id="h_01HABTXQF98TYMFMDYV6H6NG0S">Device ID Generation</h2><p>The SDK supports multiple ways for generating that ID, each with its pro's and cons and some limited to a specific compilation target:</p><ul>
<li data-list-item-id="e47bd410a4e201482c55aa2186434c30a">
<strong>windowsGUID</strong> - [all platforms] generates a random GUID that will be used as a device id. Very high chance of being unique. Will generate a new id on a reinstall.</li>
<li data-list-item-id="efaffd1dca6afd0c33916925ba80ee8ac">
<strong>developerSupplied</strong> - The device Id was provided by the developer. Used in cases where developers want to use an id tied to their internal systems/servers.</li>
</ul><p>Device id and generation method can be provided during SDK init. Those values can also bet not set, then the default method for that target will be used.</p><pre class="language-csharp">//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "COUNTLY_SERVER_URL";
cc.appKey = "COUNTLY_APP_KEY";
cc.appVersion = "1.2.3";
cc.developerProvidedDeviceId = "use@email.com";

//initiate the SDK with your preferences
Countly.Instance.Init(cc);</pre><h2 id="h_01KZZGGJWT3GQ75DH9PZEM23JR">Setting the Device ID</h2><p>The recommended way of handling authentication flows (login and logout) is the <code>SetId</code> call. It decides on its own whether the change should merge the data of the two IDs, based on how the current device ID was created:</p><ul>
<li data-list-item-id="ec502f2f2f7890c033ea1fce41d70248f">If the current device ID was generated by the SDK, the change is performed <strong>with a merge</strong>. The anonymous history is attached to the new ID.</li>
<li data-list-item-id="e13a76229f1f709158699dd5ff4a2aef3">If the current device ID was provided by you before, the change is performed <strong>without a merge</strong>. The SDK assumes a different user is now using the app.</li>
</ul><pre class="language-csharp">await Countly.Instance.SetId("new-device-id");</pre><h2 id="h_01HABTXQF9N0EKQNJ65GX4DMRA">Changing Device ID</h2><p>In case your application authenticates users, you might want to change the ID to the one in your backend after they have logged in. This helps you identify a specific user with a specific ID on a device they log in on, and the same scenario can also be used in cases this user logs in using a different way (e.g., another tablet, another mobile phone, or web). In this case, any data stored in your Countly server database associated with the current device ID will be transferred (merged) into the user profile with the device id you specified in the following method call:</p><div class="callout callout--warning"><p><strong>Performance risk.</strong> Changing device id with server merging results in huge load on server as it is rewriting all the user history. This should be done only once per user.</p></div><pre class="language-csharp">Countly.Instance.ChangeDeviceId("new-device-id", true);</pre><p>You might want to track information about another separate user that starts using your app (changing apps account), or your app enters a state where you no longer can verify the identity of the current user (user logs out). In that case, you can change the current device ID to a new one without merging their data. You would call:</p><pre class="language-csharp">Countly.Instance.ChangeDeviceId("new-device-id", false);</pre><p>Doing it this way, will not merge the previously acquired data with the new id.</p><div class="callout callout--warning"><p>If the device ID is changed without merging and consent was enabled, all previously given consent will be removed. This means that all features will cease to function until new consent has been given again for that new device ID.</p></div><p>Do note that every time you change your deviceId without a merge, it will be interpreted as a new user. Therefore implementing id management in a bad way could inflate the users count by quite a lot.</p><h2 id="h_01HABTXQF9503C704R080YHTW2">Retrieving Current Device ID</h2><p>You may want to see what device id Countly is assigning for the specific device. For that, you may use the following calls.</p><pre class="language-csharp">string usedId = await Countly.GetDeviceId();</pre><h1 id="h_01HABTXQF9MFA0FMGZM3NA6M7R">User Location</h1><p>While integrating this SDK into your application, you might want to track your user location. You could use this information to better know your app's user base. There are 4 fields that can be provided:</p><ul>
<li data-list-item-id="e9e144fc1103e0d07a0e52676d070416e">Country code (two-letter ISO standard).</li>
<li data-list-item-id="e5a711222eb632e38d7896c51acaef265">City name (must be set together with the country code).</li>
<li data-list-item-id="ea9ddef970e90be214ea72c43a210c83d">Latitude and longitude values separated by a comma, e.g., "56.42345,123.45325".</li>
<li data-list-item-id="eb8a9c23cdbb7b9eae9572ad163761bca">Your user's IP address.</li>
</ul><h2 id="h_01HABTXQF9H5DVANBT6M9392CA">Setting Location</h2><div class="callout callout--warning"><p>Note that the IP address will only be updated if it was set during the init process.</p></div><p>During init, you can set location info in the configuration:</p><pre class="language-csharp">config.SetLocation(countryCode, city, gpsCoordinates, ipAddress);</pre><p>After SDK initialization, this location info will be sent to the server at the start of the user session. Use <code>SetLocation</code> method to disable or set the location at any time after the SDK Init call.</p><p>For example:</p><pre class="language-csharp">//set user location
String gpsLocation = "63.445821, 10.898868";
String ipAddress = "13.56.33.12";
String country_code = "us";
String city = null;

Countly.Instance.SetLocation(gpsLocation, ipAddress, country_code, city);</pre><p>If there are fields you do not want to set, set them to null. If you are going to reset a field, set it to an empty string.</p><p>If no location is provided, it will be approximated by using GeoIP.</p><h2 id="h_01HABTXQF9PCKAN9GTXXYHBAAJ">Disabling Location</h2><p>Users might want to opt-out of location tracking. To do so call:</p><pre class="language-csharp">//disable location tracking
Countly.Instance.DisableLocation();</pre><p>This will also erase all location info server side.</p><h1 id="h_01HABTXQF9JJKC5F91FNMKHNT5">User Profiles</h1><div class="callout callout--info"><p>This feature is available with an <a href="http://count.ly/enterprise-edition">Enterprise Edition</a> subscription. For information about User Profiles, review <a href="http://resources.count.ly/docs/user-profiles">this documentation</a>.</p></div><h2 id="h_01HABTXQF97FBAZ6G2CV89E6DE">Setting Predefined Values</h2><p>The SDK allows you to upload specific data related to a user to the Countly server. You may set the following predefined data for a particular user:</p><ul>
<li data-list-item-id="e6c94fbcfddd5f193d11ec69782c696d8">
<strong>Name</strong>: Full name of the user.</li>
<li data-list-item-id="ea628d19bb2a07dc1131bb97598301f89">
<strong>Username</strong>: Username of the user.</li>
<li data-list-item-id="ef92ba19c84bc89164f0543dae3bd3868">
<strong>Email</strong>: Email address of the user.</li>
<li data-list-item-id="e3f931cd82b96e775c7d12dc5efede7f8">
<strong>Organization</strong>: Organization the user is working in.</li>
<li data-list-item-id="e127a4cc74180b4bb6e78a53a57e442dc">
<strong>Phone</strong>: Phone number.</li>
<li data-list-item-id="ecc05aaa1f204c4f3abc3d0c972a7b217">
<strong>Picture</strong>: Web-based Url for the user's profile.</li>
<li data-list-item-id="ee80cc7808c833be455051bfc28e3b98c">
<strong>Gender</strong>: Gender of the user (use only single char like 'M' for Male and 'F' for Female).</li>
<li data-list-item-id="e1e4b737b9ff8103c0c8b6b2f7a7805e3">
<strong>BirthYear</strong>: Birth year of the user.</li>
</ul><p>You can save info about user tracking data is related to. Countly provides <code>Countly.UserDetails</code> an object that exposes user-related properties.</p><p>Changed values are cached locally and enqueued for sending automatically, as described in the section below. If you set value as <code>null</code>, you will delete the property.</p><p>Example:</p><pre class="language-csharp">// set name to John
Countly.UserDetails.Name = "John";
// remove name
Countly.UserDetails.Name = null;</pre><h2 id="h_01HABTXQFAE25QX52WCAG0Y15M">Setting Custom Values</h2><p>The SDK gives you the flexibility to send only the custom data to Countly servers, even when you do not want to send other user-related data. <br>You can provide custom properties for user using <code>Custom</code> object</p><pre class="language-csharp">Countly.UserDetails.Custom.Add("city", "london");</pre><h2 id="h_01HABTXQFA5N0RPJ216SVSXK2B">Setting User Picture</h2><p>Additionally, you can upload a picture of the user to the server. Accepted picture formats are .png, .gif and .jpeg and picture will be resized to maximal 150x150 dimensions.</p><pre class="language-csharp">Countly.UserDetails.UploadUserPicture(picture_stream);</pre><p><strong>Note</strong>: dots (.) and dollar signs ($) in key names will be stripped out.</p><h2 id="h_01KZZGGJWTFRPNG2K18G5ANX8W">Saving User Details</h2><p>User property changes are collected locally first, and they are enqueued for sending automatically under the following conditions:</p><ul>
<li data-list-item-id="e191ce02a2798da7fb350ae700815e29b">When an event is recorded.</li>
<li data-list-item-id="eb1a3ce34134d220588d3b61555eb44a5">During an internal timer tick.</li>
<li data-list-item-id="e758d5231fa24ff275e270f9029710412">When a session call is made.</li>
</ul><p>If you want to enqueue the cached user detail changes right away, you can call <code>Save</code> manually:</p><pre class="language-csharp">Countly.UserDetails.Name = "John";
Countly.UserDetails.Custom.Add("city", "London");

//enqueue the cached changes right away
Countly.UserDetails.Save();</pre><h1 id="h_01HABTXQFA0BSMZM04KRSMDVAP">User Consent</h1><p>If you want to comply with GDPR or similar privacy requirements, there is functionality to manage user consent to features.</p><p>More information about GDPR can be found <a href="https://medium.com/countly/countly-the-gdpr-how-worlds-leading-mobile-and-web-analytics-platform-can-help-organizations-5015042fab27">here</a>.</p><h2 id="h_01HABTXQFAP9PK4A5DBEXYNBK5">Setup During Init</h2><p>By default the requirement for consent is disabled. To enable it, you have to do it with the CountlyConfig object by setting <code>consentRequired</code> to <code>true</code>.</p><pre class="language-csharp">//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "COUNTLY_SERVER_URL";
cc.appKey = "COUNTLY_APP_KEY";

//enable consent
cc.consentRequired = true;

//initiate the SDK with your preferences
Countly.Instance.Init(cc);</pre><p>By default, no consent is given. That means that if no consent is enabled, Countly will not work and no network requests, related to features, will be sent. When the consent status of a feature is changed, that change will be sent to the Countly server.</p><p>Consent for features is not persistent and will have to be set every time while initializing countly. Therefore, the storage and persistence of given consent fall on the SDK integrator.</p><p>Feature names in this SDK are stored as an enum called <code>ConsentFeatures</code>.</p><p>Features currently supported by this SDK are:</p><ul>
<li data-list-item-id="eadfd57c6d1f7cd5ed5e12ced2d460dc0">sessions - tracking when, how often and how long users use your app</li>
<li data-list-item-id="e9d4f8a60ab1c920de87e72dba122adb4">events - allow sending events to the server</li>
<li data-list-item-id="eba704120185fe2c2007ae9d3d8a4871f">location - allow sending location information</li>
<li data-list-item-id="e43d930d48d91776c22802067b129de1f">crashes - allow tracking crashes, exceptions, and errors</li>
<li data-list-item-id="e18cb838d4492ba5d594966e13ba1ebb7">users - allow collecting/providing user information, including custom properties</li>
<li data-list-item-id="e9f8213353d1f8339b5ce32e97b7ca1f7">views - allow tracking views</li>
<li data-list-item-id="e4a4e416687a33e7be8ff6a2ccedf74ab">feedback - allow retrieving and reporting feedback widgets</li>
<li data-list-item-id="e32b7ad37e524125d22fddf5de146643a">star-rating - allow recording rating widget results</li>
<li data-list-item-id="efcc75e9add846647bae662a09e60a68b">remote-config - allow downloading remote config values and managing A/B tests</li>
<li data-list-item-id="e7c6cd35e75eeda18e1ab4fa6169a122a">content - allow fetching and displaying content</li>
</ul><p>In case consent is required, you may give consent to features before the SDK Init call. These features consents are not persistent and must be given on every restart.</p><pre class="language-csharp">//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "COUNTLY_SERVER_URL";
cc.appKey = "COUNTLY_APP_KEY";

//enable consent
cc.consentRequired = true;

//set consent features
Dictionary&lt;ConsentFeatures, bool&gt; consent = new Dictionary&lt;ConsentFeatures, bool&gt;();
consent.Add(ConsentFeatures.Crashes, true);
consent.Add(ConsentFeatures.Events, false);
consent.Add(ConsentFeatures.Location, true);
consent.Add(ConsentFeatures.Sessions, false);
consent.Add(ConsentFeatures.Users, false);
cc.givenConsent = consent;

//initiate the SDK with your preferences
Countly.Instance.Init(cc);</pre><h2 id="h_01HABTXQFA70V164HWZN0FHRNE">Changing Consent</h2><p>Consent can also be changed at any other moment in the app after init:</p><pre class="language-csharp">//preparing consent features
Dictionary&lt;ConsentFeatures, bool&gt; consent = new Dictionary&lt;ConsentFeatures, bool&gt;();
consent.Add(ConsentFeatures.Crashes, true);
consent.Add(ConsentFeatures.Events, false);
consent.Add(ConsentFeatures.Location, true);

//changing consent
Countly.Instance.SetConsent(consent);</pre><h1 id="h_01KZZGGJWTSZN8V2777GBCDWMS">Remote Config</h1><p>Remote Config allows you to modify how your app functions or looks by requesting key-value pairs from your Countly server. The returned values may be modified based on the user profile. For more details please see the <a href="https://support.count.ly/hc/en-us/articles/9895605514649-Remote-Config" target="_blank" rel="noopener noreferrer">Remote Config documentation</a>.</p><p>The feature is accessible through the <code>Countly.Instance.RemoteConfig()</code> interface. It uses <code>RemoteConfig</code> consent: if consent is required and not given, the returned interface performs no actions.</p><h2 id="h_01KZZGGJWTE6KQFJKQYMMXJGTQ">Downloading Values</h2><p>To download the remote config values from the server, use <code>DownloadKeys</code>. You can download all keys, only specific keys, or everything except the given keys:</p><pre class="language-csharp">//download all keys for the current user
await Countly.Instance.RemoteConfig().DownloadKeys();

//download only the given keys
await Countly.Instance.RemoteConfig().DownloadKeys(new List&lt;string&gt; { "button_color", "banner_text" });

//download all keys except the given ones
await Countly.Instance.RemoteConfig().DownloadKeys(null, new List&lt;string&gt; { "secret_experiment" });</pre><p>You can also let the SDK download the values automatically by enabling the automatic triggers during init. When enabled, a download is started after initialization finishes, after <code>RemoteConfig</code> consent is given, and after the device ID is changed to a different user:</p><pre class="language-csharp">//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "COUNTLY_SERVER_URL";
cc.appKey = "COUNTLY_APP_KEY";
cc.appVersion = "1.2.3";

//enable automatic remote config download triggers
cc.EnableRemoteConfigAutomaticTriggers();

//initiate the SDK with your preferences
Countly.Instance.Init(cc);</pre><h2 id="h_01KZZGGJWT1ZD658RN6J5QPTY2">Accessing Values</h2><p>Downloaded values are held in memory, and they are replaced when a new download completes. Every entry is returned as an <code>RCData</code> object, which contains the value itself and a flag showing whether the value was calculated for the current user:</p><pre class="language-csharp">//access a single value
RCData data = Countly.Instance.RemoteConfig().GetValue("button_color");
if (data != null &amp;&amp; data.Value != null) {
    string buttonColor = data.Value.ToString();
}

//access all values
IDictionary&lt;string, RCData&gt; allValues = Countly.Instance.RemoteConfig().GetValues();</pre><h2 id="h_01KZZGGJWT52QBYZ584H1QKQN2">A/B Testing</h2><p>By default, downloading remote config values automatically opts the user into the A/B tests of the downloaded keys. If you want to control enrollment yourself, disable the automatic opt-in during init:</p><pre class="language-csharp">//disable automatic A/B test enrollment during downloads
cc.DisableAutoEnrollInABTesting();</pre><p>You can then manage enrollment manually at any time:</p><pre class="language-csharp">//enroll the user into the A/B tests of the given keys
await Countly.Instance.RemoteConfig().EnrollIntoABTestsForKeys(new List&lt;string&gt; { "button_color" });

//exit the A/B tests of the given keys
await Countly.Instance.RemoteConfig().ExitABTestsForKeys(new List&lt;string&gt; { "button_color" });

//exit all A/B tests
await Countly.Instance.RemoteConfig().ExitABTestsForKeys();</pre><h1 id="h_01KZZGGJWTF9CJY05ZC79CCFH5">Feedback Widgets</h1><p>The SDK can retrieve and display the feedback widgets you create in Countly: <a class="cv-until-26.01" href="https://support.count.ly/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-" target="_blank" rel="noopener noreferrer">Surveys, Net Promoter Score® (NPS), and Ratings</a> <a class="cv-since-27.0" href="https://support.countly.com/hc/en-us/articles/30537166942620" target="_blank" rel="noopener noreferrer">Surveys, Net Promoter Score® (NPS), and Ratings</a>.</p><p>This feature uses <code>Feedback</code> consent. Recording the result of a rating widget additionally uses <code>StarRating</code> consent. If consent is required and not given, the returned interface performs no actions.</p><h2 id="h_01KZZGGJWTVXD3AX65E0A8XG6B">Retrieving Available Widgets</h2><p>To get the list of feedback widgets available for the current device and user, call <code>GetAvailableFeedbackWidgets</code>:</p><pre class="language-csharp">CountlyFeedbackWidget[] widgets = await Countly.Instance.Feedback().GetAvailableFeedbackWidgets();</pre><p>Each <code>CountlyFeedbackWidget</code> object contains the widget's <code>widgetId</code>, its <code>type</code> (survey, nps, or rating), its <code>name</code>, and its <code>tags</code>.</p><h2 id="h_01KZZGGJWT4N1N9VM5R3DWS8Y3">Presenting a Widget</h2><p>Presenting widgets on screen requires the <code>Countly.UI.WebView2</code> package. It shows the widget as a borderless, always-on-top card that sizes and positions itself according to the widget's configuration (e.g., in a corner of the screen). The call must be made on the UI thread:</p><pre class="language-csharp">using CountlySDK.UI;

CountlyFeedbackWidget[] widgets = await Countly.Instance.Feedback().GetAvailableFeedbackWidgets();
if (widgets.Length &gt; 0) {
    //"this" is your WPF Window or your WinForms Form
    CountlyWebView.PresentFeedbackWidget(this, widgets[0], () =&gt; {
        //called after the widget is closed
    });
}</pre><p>Overloads exist for WPF (the owner is a <code>Window</code>) and for WinForms (the owner is an <code>IWin32Window</code>). The widget submits its answers to the server by itself, so no additional reporting call is needed.</p><p>By default the widget anchors to the work area of the screen. If you want it to anchor within your application window instead, set the following flag before presenting:</p><pre class="language-csharp">CountlyWebView.ShowWidgetsWithinApp = true;</pre><div class="callout callout--info"><p>For correct sizing and placement, the host application should be per-monitor DPI aware. If the WebView2 runtime is not installed, the call logs the problem and invokes the closed callback without showing anything.</p></div><h2 id="h_01KZZGGJWV4ZG323KFTZ51DK36">Manual Reporting</h2><p>If you want to build your own UI for a widget, first fetch its definition with <code>GetFeedbackWidgetData</code>, and then report the result with <code>ReportFeedbackWidgetManually</code>. Fetching the widget data also marks the widget as shown on the server:</p><pre class="language-csharp">CountlyFeedbackWidget[] widgets = await Countly.Instance.Feedback().GetAvailableFeedbackWidgets();
CountlyFeedbackWidget widget = widgets[0];

//fetch the widget definition to build your own UI
JObject widgetData = await Countly.Instance.Feedback().GetFeedbackWidgetData(widget);

//report a result
Dictionary&lt;string, object&gt; widgetResult = new Dictionary&lt;string, object&gt;();
widgetResult.Add("rating", 5);
widgetResult.Add("comment", "Filled out on desktop");
await Countly.Instance.Feedback().ReportFeedbackWidgetManually(widget, widgetData, widgetResult);

//or mark the widget as closed without an answer
await Countly.Instance.Feedback().ReportFeedbackWidgetManually(widget, widgetData, null);</pre><h2 id="h_01KZZGGJWVWEEY1NGQV96HRWF3">Constructing a Widget URL</h2><p>If you prefer to display a widget in your own web view, you can build its display URL and load it yourself:</p><pre class="language-csharp">string url = await Countly.Instance.Feedback().ConstructFeedbackWidgetUrl(widget);</pre><h1 id="h_01KZZGGJWVBFGV4BGAT081WA9Z">Content</h1><div class="callout callout--warning"><p>This feature is experimental, and its behavior may change in future releases.</p></div><p>The Content feature lets the SDK periodically check your Countly server for content (e.g., messages built with the Content Builder) targeted at the current user, and display it on top of your application. Checking for content is called being in the "content zone".</p><p>This feature uses <code>Content</code> consent. Displaying content requires the <code>Countly.UI.WebView2</code> package and is currently supported for WPF applications.</p><h2 id="h_01KZZGGJWVG9F9VGSY6SWD2AMD">Entering and Exiting the Content Zone</h2><p>On WPF, the UI package registers the display and starts the periodic checks with a single call. Make the call on the UI thread after the SDK has been initialized:</p><pre class="language-csharp">using CountlySDK.UI;

//register the WebView2 content display and enter the content zone
CountlyWebView.EnableContentZone();

//stop checking for and showing content
CountlyWebView.DisableContentZone();</pre><p>The first check happens roughly four seconds after entering the zone. Subsequent checks happen every <code>ContentZoneTimerInterval</code> seconds.</p><h2 id="h_01KZZGGJWVP9H8G2F9PH00R0S8">Refreshing and Previewing Content</h2><p>You can force an immediate content check, or fetch and show one specific content item by its ID:</p><pre class="language-csharp">//force an immediate content check
Countly.Instance.Content().RefreshContentZone();

//fetch and show one specific content item
Countly.Instance.Content().PreviewContent("CONTENT_ID");</pre><h2 id="h_01KZZGGJWVPYN93FWX87HH670C">Configuring Content</h2><p>Two related options are available on the configuration object: the poll interval, and a global callback that is invoked every time a shown content item is closed.</p><pre class="language-csharp">//content zone poll interval in seconds, default 30
//values of 15 seconds or fewer are ignored
cc.ContentZoneTimerInterval = 60;

//called every time a content item is closed
cc.GlobalContentCallback = () =&gt; {
    //e.g., resume paused animations
};</pre><h1 id="h_01KZZGGJWV9QPT1QRPTFAV16VF">SDK Behavior Settings</h1><p>Starting with this release, the SDK fetches its behavior settings from your Countly server during initialization, stores them locally, and applies them on top of your local configuration. This mechanism is enabled by default, and it allows the server to adjust how deployed apps behave without an app update: it can gate tracking and networking, gate individual features (sessions, views, custom events, crash reporting, location, and content), adjust queue sizes, intervals, and internal limits, filter recorded events, segmentation keys, and user properties, define journey trigger events, and drop queued requests older than a configured age.</p><h2 id="h_01KZZGGJWVZ4H5MQZZQFP5QP6T">Providing Settings</h2><p>You can seed the SDK with a settings JSON of your own, e.g., for the very first run or for offline scenarios. Provided settings act as a fallback: settings fetched and stored from the server take precedence over them.</p><pre class="language-csharp">//a full {v,t,c} envelope or a bare config object as JSON
cc.SetSDKBehaviorSettings(sdkBehaviorSettingsJson);</pre><h2 id="h_01KZZGGJWVV72V88M8C1RKECTC">Disabling Updates</h2><p>If you do not want the SDK to fetch behavior settings from the server, you can disable only the network fetch. Provided and previously stored settings still load and apply.</p><pre class="language-csharp">cc.DisableSDKBehaviorSettingsUpdates();</pre><h1 id="h_01HABTXQFAD7RRPHNVJT9XDF6X">Other Features and Notes</h1><h2 id="h_01HABTXQFA9FYPT9FFRADPMMF8">SDK Config Parameters Explained</h2><p>To change the Configuration, update the values of parameters in the <code>CountlyConfig</code> object. Here are the details of the optional parameters:</p><p><strong>developerProvidedDeviceId -</strong> (Optional, string) Your Device ID. It is an optional parameter. <strong>Example:</strong> f16e5af2-8a2a-4f37-965d-qwer5678ui98.</p><p><strong>consentRequired -</strong> (Optional, bool) This is useful during the app run when the user wants to opt-out of SDK features.</p><p><strong>sessionUpdateInterval -</strong> (Optional, int) Sets the interval (in seconds) after which the application will automatically extend the session. The default value is <strong>60</strong> (seconds).</p><p><strong>ContentZoneTimerInterval -</strong> (Optional, int) Sets the content zone poll interval in seconds. The default value is <strong>30</strong>, and values of 15 or fewer are ignored.</p><p><strong>GlobalContentCallback -</strong> (Optional, Action) A callback invoked every time a shown content item is closed.</p><h2 id="h_01KZZGGJWVBMAMNRFT69VT0YJC">Custom Network Request Headers</h2><p>If your infrastructure requires it, e.g., for an authenticating proxy, you can attach custom header key and value pairs to every request the SDK makes:</p><pre class="language-csharp">IDictionary&lt;string, string&gt; headers = new Dictionary&lt;string, string&gt;();
headers.Add("X-Company-Auth", "abc123");

cc.AddCustomNetworkRequestHeaders(headers);</pre><h2 id="h_01KZZGGJWVCGXT49VKT38HFSBD">Parameter Tampering Protection</h2><p>You can provide a salt value which the SDK uses to add a checksum to every request. The server then only accepts requests with a valid checksum, which prevents tampered requests from being recorded.</p><pre class="language-csharp">cc.SetParamaterTamperingProtectionSalt("YOUR_SALT");</pre><div class="callout callout--warning"><p>The same salt must be configured on your Countly server. If the salts do not match, all requests from this SDK instance will be rejected by the server.</p></div><h2 id="h_01KZZGGJWV866YK3AEXGT3J1RA">SDK Health Checks</h2><p>Once per initialization, right after the SDK behavior settings are fetched, the SDK sends a small health check request to the server. It reports the internal warning and error log counts and the status of the last failed request, which helps diagnosing integration problems. If you do not want this request to be sent, you can disable it:</p><pre class="language-csharp">cc.DisableHealthCheck();</pre><h2 id="h_01HNFMRRC2N7DE6WB88PJ8DXA4">Example Integrations</h2><p><a href="https://github.com/Countly/countly-sdk-windows/tree/master/net35">net35</a> solution contains 3 project that are implemented with Net Framework 3.5<br>- <a href="https://github.com/Countly/countly-sdk-windows/tree/master/net35/CountlySample">CountlySample</a> project is a console application that covers most of the functionalities.<br>- <a href="https://github.com/Countly/countly-sdk-windows/tree/master/net35/CountlySampleWindowsForm">CountlySampleWindowsForm</a> project is a Windows Form application that covers basic<br>functionalities.<br>- <a href="https://github.com/Countly/countly-sdk-windows/tree/master/net35/CountlyTestBackendMode">CountlyTestBackendMode</a> project is a Windows Form application that covers events in<br>Backend Mode.</p><p><a href="https://github.com/Countly/countly-sdk-windows/tree/master/net45">net45</a> solution contains 6 project that are implemented with Net Framework 4.5<br>- <a href="https://github.com/Countly/countly-sdk-windows/tree/master/net45/CountlySampleAspNet">CountlySampleAspNet</a> project is a AspNet application that covers basic functionalities.<br>- <a href="https://github.com/Countly/countly-sdk-windows/tree/master/net45/CountlySampleAspNetMVC">CountlySampleAspNetMVC</a> project is a AspNet MVC application that covers basic<br>functionalities.<br>- <a href="https://github.com/Countly/countly-sdk-windows/tree/master/net45/CountlySampleWPF">CountlySampleWPF</a> project is a WPF application that covers basic functionalities.<br>- <a href="https://github.com/Countly/countly-sdk-windows/tree/master/net45/countlySampleConsole">countlySampleConsole</a> project is a console application that covers most of the functionalities.<br>- <a href="https://github.com/Countly/countly-sdk-windows/tree/master/net45/CountlySampleWIndowsForm">CountlySampleWindowsForm</a> project is a Windows Form application that covers basic<br>functionalities.<br>- <a href="https://github.com/Countly/countly-sdk-windows/tree/master/net45/CountlyTestBackendMode">CountlyTestBackendMode</a> project is a Windows Form application that covers events in<br>Backend Mode.</p><p><a href="https://github.com/Countly/countly-sdk-windows/tree/master/netstd">netstd</a> solution contains 5 project that are implemented with Net Standard 2.0<br>- <a href="https://github.com/Countly/countly-sdk-windows/tree/master/netstd/CountlySampleWPF">CountlySampleWPF</a> project is a WPF application that covers basic functionalities.<br>- <a href="https://github.com/Countly/countly-sdk-windows/tree/master/netstd/CountlySampleUWP">CountlySampleUWP</a> project is a UWP application that covers basic functionalities.<br>- <a href="https://github.com/Countly/countly-sdk-windows/tree/master/netstd/CountlyTestBackendMode">CountlyTestBackendMode</a> project is a Windows Form application that covers events in<br>Backend Mode<br>- <a href="https://github.com/Countly/countly-sdk-windows/tree/master/netstd/MauiSampleApp">MauiSampleApp</a> project is a MAUI application that covers basic functionalities.<br>- <a href="https://github.com/Countly/countly-sdk-windows/tree/master/netstd/MauiSampleAppNativeIntegrations">MauiSampleAppNativeIntegrations</a> projects is a MAUI application demonstration of native crash reporting</p><p><a href="https://github.com/Countly/countly-sdk-windows/tree/master/ui">ui</a> folder contains the <code>Countly.UI.WebView2</code> package source and<br>- <a href="https://github.com/Countly/countly-sdk-windows/tree/master/ui/CountlyFeedbackDemo.Wpf">CountlyFeedbackDemo.Wpf</a> project is a WPF application that demonstrates presenting feedback widgets and enabling the content zone.</p><h2 id="h_01HABTXQFAHAQTRDWQ0YVM3VX4">SDK Internal Limits</h2><p>SDK does have configurable fields to manipulate the internal SDK value and key limits. If values or keys provided by the user, would exceed the limits, they would be truncated. <a href="https://support.countly.com/hc/en-us/articles/9290669873305#sdk_internal_limits">Here</a> are the details of these configurable fields.</p><h3 id="h_01HRYGE4SVQTQGPZNQW88RZ68W">Key Length</h3><p><strong>MaxKeyLength -</strong> (int) Maximum size of all string keys. The default value is <strong>128</strong>.</p><pre class="language-csharp">//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "YOUR_SERVER_URL";
cc.appKey = "YOUR_APP_KEY";
cc.MaxKeyLength = 128;

//initiate the SDK with your preferences
Countly.Instance.Init(cc);</pre><h3 id="h_01HRYGG05DWD8GN6DP0FPJZS7C">Value Size</h3><p><strong>MaxValueSize -</strong> (int) Maximum size of all values in our key-value pairs. The default value is <strong>256</strong>.</p><pre class="language-csharp">//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "YOUR_SERVER_URL";
cc.appKey = "YOUR_APP_KEY";
cc.MaxValueSize = 128;

//initiate the SDK with your preferences
Countly.Instance.Init(cc);</pre><h3 id="h_01HRYGG6JJA3GET646JG6ZG1TY">Segmentation Values</h3><p><strong>MaxSegmentationValues -</strong> (int) Max amount of custom (dev provided) segmentation in one event. The default value is <strong>100</strong>.</p><pre class="language-csharp">//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "YOUR_SERVER_URL";
cc.appKey = "YOUR_APP_KEY";
cc.MaxSegmentationValues = 23;

//initiate the SDK with your preferences
Countly.Instance.Init(cc);</pre><h3 id="h_01HRYGGCS3YXJRTHJ9VSXDZC4V">Breadcrumb Count</h3><p><strong>MaxBreadcrumbCount -</strong> (int) maximum amount of breadcrumbs. The default value is <strong>100</strong>.</p><pre class="language-csharp">//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "YOUR_SERVER_URL";
cc.appKey = "YOUR_APP_KEY";
cc.MaxBreadcrumbCount = 50;

//initiate the SDK with your preferences
Countly.Instance.Init(cc);</pre><h3 id="h_01HRYGGKF4V42JA2YNZ1G1CTXE">Stack Trace Lines Per Thread</h3><p><strong>MaxStackTraceLinesPerThread -</strong> (int) Limits how many stack trace lines would be recorded per thread. The default value is <strong>30</strong>.</p><pre class="language-csharp">//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "YOUR_SERVER_URL";
cc.appKey = "YOUR_APP_KEY";
cc.MaxStackTraceLinesPerThread = 10;

//initiate the SDK with your preferences
Countly.Instance.Init(cc);</pre><h3 id="h_01HRYGGQYXB8K231ZB22G7VCSP">Stack Trace Line Length</h3><p><strong>MaxStackTraceLineLength -</strong> (int) Limits how many characters are allowed per stack trace line. The default value is <strong>200</strong>.</p><pre class="language-csharp">//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "YOUR_SERVER_URL";
cc.appKey = "YOUR_APP_KEY";
cc.MaxStackTraceLineLength = 128;

//initiate the SDK with your preferences
Countly.Instance.Init(cc);</pre><h2 id="h_01HJT9W4R283JCJNXZJM0C42VQ">Custom Metrics</h2><p>During some specific circumstances, like beginning a session or requesting remote config, the SDK is sending device metrics.</p><p>It is possible for you to either override the sent metrics (like the application version for some specific variant) or provide either your own custom metrics. If you are providing your own custom metrics, you would need your own custom plugin server-side which would interpret it appropriately. If there is no plugin to handle those custom values, they will be ignored.</p><div><pre class="language-csharp">IDictionary&lt;string, string&gt; metricOverride = new Dictionary&lt;string, string&gt;();
metricOverride["SomeKey"] = "123";
metricOverride["_locale"] = "xx_yy";

//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "http://YOUR_SERVER";
cc.appKey = "YOUR_APP_KEY";
cc.SetMetricOverride(metricOverride);

//initiate the SDK with your preferences
Countly.Instance.Init(cc);</pre></div><p>For more information on the specific metric keys used by Countly, check <a href="https://support.count.ly/hc/en-us/articles/9290669873305#h_01HABT18WWYQ2QYPZY3GHZBA9B" target="_self">here</a>.</p><h2 id="h_01HHHE4NG1BWB112A9F7AYF93M">Backend Mode</h2><p>Backend mode allows sending requests with minimal SDK overhead and with the ability to control to which device ID to attribute the recorded data on a per data point level.</p><p>This feature allows also a fine grain control over to which Countly app the data should be sent.</p><p>Backend mode is mainly intended for server/backend use cases.</p><p>When backend mode is enabled other SDK calls will be ignored.</p><p>When in backend mode, nothing is saved persistently and everything is stored only in memory.</p><p>The backend mode does not have checksum ability.</p><h3 id="h_01HHHV17XPBGMMDAM2HW82QX65">Enabling Backend Mode</h3><p>To enable backend mode you need to call "EnableBackendMode":</p><pre class="language-csharp">CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "YOUR_SERVER_URL";
cc.appKey = "ONE_OF_YOUR_APP_KEYS";
cc.appVersion = "APP_VERSION";
cc.EnableBackendMode();
await Countly.Instance.Init(cc);</pre><p>You would also provide the default appKey.</p><p>For more information on backend mode configuration options, check below.</p><h3 id="h_01HHHV1KDXJNM5FJ8T9KHRB0ZZ">Recording Data</h3><p>For each call, deviceId parameter is mandatory and should be provided. appKey parameter is optional. However, if multi app recording is intended it should be provided.</p><p>If app key is not provided, it fallbacks to given app key while initializing.</p><h4 id="h_01HJQQ9QE1Y5BS2YKW5FYQYPVF">Crash Reporting</h4><p>To report a crash with backend mode this method should be called:</p><pre class="language-csharp">Countly.Instance.BackendMode().RecordException(string deviceId, string error, string stackTrace = null, IList&lt;string&gt; breadcrumbs = null, IDictionary&lt;string, object&gt; customInfo = null, IDictionary&lt;string, string&gt; metrics = null, bool unhandled = false, string appKey = null, long timestamp = 0);</pre><p>For this function to work, only error parameter is required.</p><p>Keep in mind that if you want to send data for a device ID or app key that differs from the ones given during the SDK initialization, you must provide them in the function. Here is a minimal call:</p><pre class="language-csharp">Countly.Instance.BackendMode().RecordException(DEVICE_ID, "Exception");</pre><p>Because there is a possibility to multi device recording, metrics also should be provided if metric recording is intended. Here is the supported metric keys:</p><pre><code class="language-auto language-text">"_os", "_os_version", "_ram_total", "_ram_current", "_disk_total", "_disk_current", "_online", "_muted", "_resolution", "_app_version", "_manufacture", "_device", "_orientation", "_run"</code></pre><p>Optional values:</p><p>- <strong>stackTrace</strong>: if not provided it will be not sent to the server</p><p>- <strong>breadcrumbs</strong>: if not provided it will be not sent to the server</p><p>- <strong>customInfo</strong>: custom segmentation of a crash, if not provided it will be not sent to the server. Supported values for the custom info are int, float, double, long, string and bool.</p><p>- <strong>metrics</strong>: if not provided it will be not sent to the server</p><p>- <strong>unhandled</strong>: if not provided it will be recorded as a handled crash. If unhandled crash reporting is intended true value should be passed to the parameter, ex. unhandled: true</p><p>- <strong>timestamp</strong>: if not provided, it will be set as current timestamp, ex. timestamp: 1703752478530</p><p>Here is a set of examples:</p><pre class="language-csharp">// unhandled crash reporting with metrics
var metrics = new Dictionary&lt;string, string&gt;(){
  {"_os", "Windows"},
  {"_os_version", "Windows10NT"},
  {"_run", "5678"},
  {"_bat", "67"},
  {"_ram_total", "1024"},
};

Countly.Instance.BackendMode().RecordException(DEVICE_ID, "Exception", unhandled: true, metrics: metrics, appKey: APP_KEY);

// crash reporting with all params provided and custom segmentation
var customSegmentation = new Dictionary&lt;string, string&gt;(){
  {"level", 65},
  {"build_version", "45fA2022"},
  {"critical_point", -5.4E-79},
  {"timestamp", 1703752478530},
  {"done", true},
  {"percent", 0.67}
};
var stackTrace = ... // gather stack trace
var breadCrumbs = new List&lt;string&gt; { "Before Init", "After Init" };

Countly.Instance.BackendMode().RecordException(DEVICE_ID, "Exception", stackTrace, breadCrumbs, customSegmentation, metrics, appKey: APP_KEY);

// if needed you can also provide timestamp of the exception by adding timestamp to the call, if you do not provide it will be set as current timestamp
Countly.Instance.BackendMode().RecordException(DEVICE_ID, "Exception", appKey: APP_KEY, timestamp: 1703752478530);</pre><h4 id="h_01HHHEEY3AHKR4XQD22DF8JQKJ">Events</h4><p>To record an event with backend mode this method should be called:</p><pre class="language-csharp">Countly.Instance.BackendMode().RecordEvent(string deviceId, string eventKey, Segmentation segmentations = null, int count = 1, double? sum = null, long? duration = null, string appKey = null, long timestamp = 0);</pre><p>Here are some examples for recording event with the backend mode:</p><pre class="language-csharp">BackendMode bm = Countly.Instance.BackendMode(); // for convenient calling
bm.RecordEvent("device1", "event1", appKey: "app1");
Segmentation segmentation = new Segmentation();
segmentation.Add("uid", "2873673");
long timestamp = 1702467348;
bm.RecordEvent("device2", "event2", segmentation, 2, 8.02, 30, "app2", timestamp);
bm.RecordEvent("device3", "event3", segmentation, appKey: "app3"); // timestamp will be set as current timestamp </pre><h4 id="h_01HJQSGRAM1WV3N6VBVS74EADS">Sessions</h4><p>Also sessions can be tracked with the Backend Mode. There are "BeginSession", "UpdateSession" and "EndSession" methods.</p><p><strong>Begin Session</strong></p><pre class="language-csharp">Countly.Instance.BackendMode().BeginSession(string deviceId, string appKey = null, IDictionary&lt;string, string&gt; metrics = null, IDictionary&lt;string, string&gt; location = null, long timestamp = 0);</pre><p>If no metrics are provided for the BeginSession, it fallbacks to internal metrics collected from the current device.</p><p>Location can be also tracked with providing location parameter of the function. A device's location information can only be tracked with BeginSession call in backend mode.</p><p>If language and country information would like to be tracked, _locale metric must be provided with the BeginSession method.</p><p>Here are examples about BeginSession method.</p><pre class="language-csharp">// minimal call to the BeginSession, this fallbacks to internal metrics and app key
Countly.Instance.BackendMode().BeginSession(DEVICE_ID);

// With custom metrics, location and custom timestamp (timestamp is optional, if not provided, it will be set as current)
var metrics = new Dictionary&lt;string, string&gt;(){
  {"_os", "Windows"},
  {"_os_version", "Windows10NT"},
  {"_locale", "en-US"},
  {"_resolution", "256x256"},
  {"_device", "ETab 4"},
  {"_carrier", "X-mobile"},
  {"_app_version", "1.0"},
};

var location = new Dictionary&lt;string, string&gt;(){
  {"location", "-0.3720234014105792,-159.99741809049596"},
  {"ip", "1.1.1.1"},
  {"city", "New York"},
  {"country_code", "DEU"} // iso country code
};
Countly.Instance.BackendMode().BeginSession(DEVICE_ID, APP_KEY, metrics, location, 1703752478530);</pre><p><strong>Update Session</strong></p><p>Duration is in seconds and required to call update session method.</p><pre class="language-csharp">Countly.Instance.BackendMode().UpdateSession(string deviceId, int duration, string appKey = null, long timestamp = 0);</pre><p>Here are examples about UpdateSession method.</p><pre class="language-csharp">// minimal call to the UpdateSession, this fallbacks to internal metrics and app key
Countly.Instance.BackendMode().UpdateSession(DEVICE_ID, 60);

// with custom timestamp
Countly.Instance.BackendMode().UpdateSession(DEVICE_ID, 45, APP_KEY, 1703752478530);</pre><p><strong>End Session</strong></p><p>Duration is in seconds and required. If it is negative, it will be not sent</p><pre class="language-csharp">Countly.Instance.BackendMode().EndSession(string deviceId, int duration, string appKey = null, long timestamp = 0);</pre><p>Here are examples about EndSession method.</p><pre class="language-csharp">// minimal call to the EndSession, this fallbacks to internal metrics and app key
Countly.Instance.BackendMode().EndSession(DEVICE_ID, -1);

// with custom timestamp and duration
Countly.Instance.BackendMode().EndSession(DEVICE_ID, 45, APP_KEY, 1703752478530);</pre><h4 id="h_01HJQWCX2D7MN5VJDA7VNXVWRW">View Tracking</h4><p>The Windows SDK backend mode provides manual reporting of views. There is no automatic handling of views internally.</p><p>The SDK provides two functions; StartView and StopView</p><p><strong>Start View</strong></p><pre class="language-csharp">Countly.Instance.BackendMode().StartView(string deviceId, string name, Segmentation segmentations = null, string segment = null, string appKey = null, bool firstView = false, long timestamp = 0);</pre><p>name and segment parameters are required. They should not be empty or null.</p><p>Segment is platform for devices or domain for websites.</p><p>If a view is first view in the session or in the design of your flow, firstView parameter must be provided as true. Default is false.</p><p>Here are examples about StartView method.</p><pre class="language-csharp">// minimal call to the StartView
Countly.Instance.BackendMode().StartView(DEVICE_ID, "Login", segment: "Desktop");

Segmentation segmentation = new Segmentation();
segmentation.Add("email", "test@test.test");
segmentation.Add("campaign_user", "true");

// with segmentation, firstView and timestamp
Countly.Instance.BackendMode().StartView(DEVICE_ID, "Login", segmentation, "Desktop", APP_KEY, true, 1703752478530);</pre><p><strong>Stop View</strong></p><pre class="language-csharp">Countly.Instance.BackendMode().StopView(string deviceId, string name, long duration, Segmentation segmentations = null, string segment = null, string appKey = null, long timestamp = 0);</pre><p>name, segment and duration parameters are required. They should not be empty or null.</p><p>Segment is platform for devices or domain for websites.</p><p>Duration in seconds and cannot be less then 0</p><p>Here are examples about StopView method.</p><pre class="language-csharp">// minimal call to the StopView
Countly.Instance.BackendMode().StopView(DEVICE_ID, "Logout", 34, segment: "Android");

Segmentation segmentation = new Segmentation();
segmentation.Add("last_seen", "1994-11-05T13:15:30Z");
segmentation.Add("campaign_user", "false");

// with segmentation and timestamp
Countly.Instance.BackendMode().StopView(DEVICE_ID, "Logout", 56, segmentation, "Gear", APP_KEY, 1703752478530);</pre><h4 id="h_01HJQXEQHXV7YFT3FGCFRQ36D7">Device ID Management</h4><p>It is possible manage device ids with the Windows SDK backend mode.</p><p><strong>Change Device ID With Merge</strong></p><pre class="language-csharp">Countly.Instance.BackendMode().ChangeDeviceIdWithMerge(string newDeviceId, string oldDeviceId, string appKey = null, long timestamp = 0);</pre><p>newDeviceId is required, should not be empty or null</p><p>Here are examples about ChangeDeviceIdWithMerge method.</p><pre class="language-csharp">// minimal call to the ChangeDeviceIdWithMerge, this fallbacks to internal app key
Countly.Instance.BackendMode().ChangeDeviceIdWithMerge(NEW_ID, OLD_ID);

// with custom timestamp
Countly.Instance.BackendMode().ChangeDeviceIdWithMerge(NEW_ID, OLD_ID, APP_KEY, 1703752478530);</pre><h4 id="h_01HJQZ3PMJXQ7CBN2FFPCYWXRR">User Profiles</h4><p>It is possible manage user properties and custom details with the Windows SDK backend mode.</p><pre class="language-csharp">Countly.Instance.BackendMode().RecordUserProperties(string deviceId, IDictionary&lt;string, object&gt; userProperties, string appKey = null, long timestamp = 0);</pre><p>userProperties are required and should not be empty. Current supported data types for the values are: string, int, long, double, float and bool</p><p>Here is the supported predefined keys for user properties. Other than these keys, everything will be a custom property.</p><pre><code class="language-auto language-text">"name", "username", "email", "organization", "phone", "gender", "byear", "picture"</code></pre><p>To set the picture correctly, only URL of the picture should be provided</p><p>Here are examples about RecordUserProperties method.</p><pre class="language-csharp">// minimal call to the RecordUserProperties, this fallbacks to internal app key
var userProperties = new Dictionary&lt;string, object&gt;(){
   {"name", "John"},
   {"username", "Dohn"},
   {"organization", "Fohn"},
   {"email", "johnjohn@john.jo"},
   {"phone", "+123456789"},
   {"gender", "Unkown"},
   {"byear", 1969},
   {"picture", "http://someurl.png"}
};
Countly.Instance.BackendMode().RecordUserProperties(DEVICE_ID, userProperties);

// with custom timestamp and custom properties
userProperties["int"] = 5;
userProperties["long"] = 1044151383000;
userProperties["float"] = 56.45678;
userProperties["string"] = "value";
userProperties["double"] = -5.4E-79;
userProperties["invalid"] = new List&lt;string&gt;(); // this will be eliminated
userProperties["action"] = "{$push: \"black\"}";
userProperties["nullable"] = null; // this will be eliminated
userProperties["marks"] = "{$inc: 1}";
userProperties["point"] = "{$mul: 1.89}"
userProperties["gpa"] = "{$min: 1.89}"
userProperties["gpa"] = "{$max: 1.89}"
userProperties["name"] = "{$setOnce: \"Name\"}"
userProperties["permissions"] = "{$pull: [\"Create\", \"Update\"]}"
userProperties["langs"] = "{$push: [\"Python\", \"Ruby\", \"Ruby\"]}" // this will create two 'Ruby' entry
userProperties["langs"] = "{$addToSet: [\"Python\", \"Python\"]}" // this will create only one 'Python' entry

Countly.Instance.BackendMode().RecordUserProperties(DEVICE_ID, userProperties, APP_KEY, 1703752478530);</pre><p>You may also perform certain manipulations to your custom property values, such as incrementing the current value on a server by a certain amount or storing an array of values under the same property.</p><p>The keys for predefined modification operations are as follows:</p><figure class="wysiwyg-table" style="width: 100%;"><table class="browser-table table--color-header table--bordered" style="margin-left: 0px; margin-right: auto;">
<thead><tr>
<th>Key</th>
<th>Description</th>
<th>Example Usage</th>
</tr></thead>
<tbody>
<tr>
<td>$inc</td>
<td>increment value by provided value</td>
<td><code>props["age"] = "{$inc: 5}"</code></td>
</tr>
<tr>
<td>$mul</td>
<td>multiply value by the provided value</td>
<td><code>props["point"] = "{$mul: 1.89}"</code></td>
</tr>
<tr>
<td>$min</td>
<td>sets minimum value between given and existing</td>
<td><code>props["gpa"] = "{$min: 1.89}"</code></td>
</tr>
<tr>
<td>$max</td>
<td>sets maximum value between given and existing</td>
<td><code>props["gpa"] = "{$max: 1.89}"</code></td>
</tr>
<tr>
<td>$setOnce</td>
<td>set value if it does not exist</td>
<td><code>props["name"] = "{$setOnce: \"Name\"}"</code></td>
</tr>
<tr>
<td>$pull</td>
<td>remove values from an array prop</td>
<td><code>props["permissions"] = "{$pull: [\"Create\", \"Update\"]}"</code></td>
</tr>
<tr>
<td>$push</td>
<td>insert values to an array prop, same values can be added</td>
<td><code>props["langs"] = "{$push: [\"Python\", \"Ruby\"]}"</code></td>
</tr>
<tr>
<td>$addToSet</td>
<td>insert values to an array of unique values, same values are ignored</td>
<td><code>props["langs"] = "{$addToSet: [\"Python\", \"Python\"]}"</code></td>
</tr>
</tbody>
</table></figure><h4 id="h_01HJR0QPH5KYCS80XYZMDE068R">Direct Requests</h4><p>The Windows SDK has ability to send direct/custom requests to the server.</p><pre class="language-csharp">Countly.Instance.BackendMode().RecordDirectRequest(string deviceId, IDictionary&lt;string, string&gt; paramaters, string appKey = null, long timestamp = 0);</pre><p>Parameters should not be empty</p><p>Here are examples about RecordDirectRequest method.</p><p>The internal keys are not overridden by the given key values.</p><pre class="language-csharp">// minimal call to the RecordDirectRequest, this fallbacks to internal app key
var parameters = new Dictionary&lt;string, string&gt;(){
   {"begin_session", "1"},
   {"metrics", ... }, // metrics to provide
   {"location", "-0.3720234014105792,-159.99741809049596" },
   {"sdk_custom_version", "26.1.0:04"},
   {"user_id", "123456789"},
   {"onesignal_id", "..."}
};
Countly.Instance.BackendMode().RecordDirectRequest(DEVICE_ID, parameters);

// with custom timestamp
Countly.Instance.BackendMode().RecordDirectRequest(DEVICE_ID, parameters, APP_KEY, 1703752478530);</pre><h3 id="h_01HHHTMR50NHVM1X61ZFCF7002">Configuring Backend Mode</h3><p>When backend mode is enabled, the SDK will apply limits to request queue and to the event queue. Default limit for the maximum amount of entries that the request queue can hold is 1000. When exceeding that count, the oldest request will be deleted.</p><p>Events are sent periodically (every 60 seconds we would try to send all stored events), and a subsection of events can be sent based on different triggers.</p><p>For a single device ID the default "sending" threshold is 10 events.</p><p>For all events targeted for a single app, the default "sending" threshold is 1000 events.</p><p>For all stored events for a target countly server the default "sending" threshold is 10000.</p><p>These limits can be changed with these additional config calls:</p><pre class="language-csharp">cc.SetMaxRequestQueueSize(1000); // sets request queue max size as 1000
cc.SetEventQueueSizeToSend(100); // sets event queue size per device
cc.SetBackendModeAppEQSizeToSend(1000); // sets event queue size per app
cc.SetBackendModeServerEQSizeToSend(10000); // sets event queue size for server</pre><h2 id="h_01J14B8K2JA0CX21YNCC0EWBRH">Automatic Crash Handling Recommendations</h2><h3 id="h_01J14B2T8W27MFM211KBTX7H1D">.NET MAUI Applications</h3><p>On .NET MAUI applications, when an uncaught exception happens, the <code>AppDomain.UnhandledException</code> event occurs. As it is a cross-platform framework, this affects each platform you target differently, and each one should be handled manually.</p><p>Subscriptions to the uncaught exception events should be placed after the SDK initialization.</p><p>To catch unhandled exceptions, subscribe to the AppDomain.UnhandledException event is needed:</p><pre class="language-csharp">AppDomain.CurrentDomain.UnhandledException += async (sender, args) =&gt; {
  var exception = (Exception)args.ExceptionObject;
  await Countly.RecordException(exception.Message, exception.StackTrace, null, true);
};</pre><p>It is also suggested to subscribe to TaskScheduler.UnobservedTaskException event:</p><pre class="language-csharp">TaskScheduler.UnobservedTaskException += async (sender, args) =&gt; {
  await Countly.RecordException(args.Exception.Message, args.Exception.StackTrace, null, true);
};</pre><p>However, some platforms need additional tweaks to handle uncaught exceptions</p><p>For Android applications:</p><pre class="language-csharp">Android.Runtime.AndroidEnvironment.UnhandledExceptionRaiser += async (sender, args) =&gt; {
  args.Handled = true;
  await Countly.RecordException(args.Exception.Message, args.Exception.StackTrace, null, true);
};</pre><p>For iOS/MacCatalyst applications:</p><p>This is already handled via <code>AppDomain.CurrentDomain.UnhandledException</code> but setting exception mode to UnwindNativeCode is required to catch exceptions correctly on iOS/MacCatalyst.</p><pre class="language-csharp">ObjCRuntime.Runtime.MarshalManagedException += async (_, args) =&gt; {
  args.ExceptionMode = ObjCRuntime.MarshalManagedExceptionMode.UnwindNativeCode;
};</pre><p>If other platforms are used rather than the above ones, please make sure you correctly handle uncaught exceptions for them.</p><p>You can check a sample implementation from our Windows SDK <a href="https://github.com/Countly/countly-sdk-windows/tree/master/netstd/MauiSampleApp">GitHub</a> page.</p><h1 id="h_01HABTXQFAA2KJMX7VB5F0HF31">FAQ</h1><h2 id="h_01HABTXQFAM9J70KBWZYBQVTB4">What Information Is Collected by the SDK?</h2><p>The following description mentions data that is collected by SDK to perform their functions and implement the required features. Before any of it is sent to the server, it is stored locally. For further information please have a look <a href="https://support.count.ly/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HJ5MD0WB97PA9Z04NG2G0AKC">here</a>.</p><h2 id="h_01HABTXQFAK87HNC49QE27H2PP">Is the Windows SDK Compatible With .NET MAUI?</h2><p>.NET Multi-platform App UI (.NET MAUI) is a cross-platform framework for creating native mobile and desktop apps with C# and XAML. It is compatible with all .NET Standard 2.0 libraries.</p><p>One of our Windows SDK targets .NET Standard 2.0 so you should be able to use our Windows SDK in your .NET MAUI applications without any hurdles.</p><p>A sample .NET MAUI application with the SDK integration is available on the Windows SDK <a href="https://github.com/Countly/countly-sdk-windows/blob/staging/netstd/MauiSampleApp/MauiExceptions.cs">GitHub</a> page. It showcases the basic Windows SDK functionalities and a sample automatic crash handling logic.</p><h2 id="h_01KZZGGJWWMVPDQPRKZT2VP8FB">Why Do I Not See Feedback Widgets or Content on Screen?</h2><p>If the presentation calls return without showing anything, check the following, in order:</p><ul>
<li data-list-item-id="e1da681c64ccda547f48bc98c66d0860c">The <code>Countly.UI.WebView2</code> package is installed, and the WebView2 Evergreen Runtime is available on the machine. You can verify it with <code>WebView2Runtime.IsAvailable</code>.</li>
<li data-list-item-id="e6cf87a0de97922d9324cd25f893fc5c4">If consent is required, <code>Feedback</code> or <code>Content</code> consent has been given. Without it, the corresponding interface performs no actions.</li>
<li data-list-item-id="eba628a9189ecc84710afaa729ab11642">The presentation call is made on the UI thread, after the SDK has been initialized.</li>
<li data-list-item-id="eca37d99194d2301e96df478d64375c6b">For content: content display is currently supported on WPF only, and the server must have content targeted at the current user.</li>
<li data-list-item-id="e907be8869d986b2b9291c01083251a08">For feedback widgets: the server must have widgets that target your application.</li>
</ul><h2 id="h_01HQJV3DV0E9NCVB7CXS8XYRCK">The request was aborted: Could not create SSL/TLS secure channel</h2><p>For .NET Framework 4.5 and older versions, the default protocols are SSL 3.0 and TLS 1.0.<br>When working with those .NET versions, WebRequests are created with default protocols. However, because TLS 1.1 is not supported and TLS 1.2 is forced to be used, the protocol should be overridden:</p><pre class="language-csharp">ServicePointManager.SecurityProtocol = SecurityProtocolType.Tls12;</pre><p>Before initialization of the Countly Windows SDK, this should be overridden like above.</p><p><a href="https://stackoverflow.com/questions/2859790/the-request-was-aborted-could-not-create-ssl-tls-secure-channel">Here</a> are the detailed explanations and further discussions about the issue.</p>