---
title: "Windows (22.06)"
id: 19142855719705
url: https://support.countly.com/hc/en-us/articles/19142855719705-Windows-22-06
section: "SDK Archive"
edited_at: 2026-05-19T16:06:54Z
---

<p>This document explains how to install Countly SDK for Windows desktop applications. It applies to version 22.06.X.</p><div class="callout callout--info"><p>Click <a href="https://support.count.ly/hc/en-us/articles/360037236571-Downloading-and-Installing-SDKs#windows-sdk" target="_self" rel="undefined">here, </a>to access the documentation for older SDK versions.</p></div><div>
<p>The Countly Windows SDK implements the following flavors:</p>
<ol>
<li data-list-item-id="ef32bd700059cf5549222fcc28c0a1c76">Universal Windows Platform</li>
<li data-list-item-id="ecdada3e33ef4503437117c4caf3d6e90">.NET Standard, Version=2.0</li>
<li data-list-item-id="eb1aed98320548ae06b16e9b101eb04d4">.NET Portable, Version=4.5</li>
<li data-list-item-id="ede653560ffeb199914ccf1a888079eae">.NET Framework, Version=v3.5</li>
<li data-list-item-id="e333c6b49f2e9718fc1dd915a34d44ea9">.NET Framework, Version=v4.0, Profile=Client</li>
</ol>
</div><p>The Countly GitHub page for this SDK contains also sample projects. You should be able to download them to test the basic functionality of this SDK and make sure you are using it correctly. In case you encounter any problems in your application,</p><p>The project page can be found <a href="https://github.com/Countly/countly-sdk-windows/">here</a></p><h1 id="h_01KS0FTG1NP1TPQWYWEK50GCVQ">Adding the SDK to the Project</h1><p>To install the package, you can use either the NuGet Package Manager or the Package Manager Console. When you install a package, NuGet records the dependency, either in your project file or a <code>packages.config</code> file (depending on the project format).</p><ol>
<li data-list-item-id="eb67a08f627660ccd59c3075b06708b03">In Solution Explorer, right-click <strong>References</strong> and choose <strong>Manage NuGet Packages</strong>.<img src="https://support.countly.com/hc/article_attachments/19142839036313" alt="image-NuGet-packages.png">
</li>
<li data-list-item-id="e63c96ac2f69767714b86d36bdeaabc03">Choose "nuget.org" as the <strong>Package source</strong>, select the <strong>Browse</strong> tab, search for <strong>Countly</strong>, select that package in the list, and select <strong>Install</strong>:<img src="https://support.countly.com/hc/article_attachments/19142855710105" alt="mceclip0.png">
</li>
<li data-list-item-id="e6cd3c7a865aaa94de4983c024566aad8">Accept any license prompts.</li>
</ol><h1 id="h_01KS0FTG1NS6S3FBZVSBY6RMAZ">SDK Integration</h1><p class="anchor-heading">Before you can use any Countly functionality, you need to call <code>Countly.Instance.Init</code> to initiate the SDK.</p><h2 id="h_01KS0FTG1NQ95YEYAM0EQ367K1">Minimal Setup</h2><p>The shortest way to initiate the SDK is with this call:</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "http://YOUR_SERVER";
cc.appKey = "YOUR_APP_KEY";
cc.appVersion = "1.2.3";

//initiate the SDK with your preferences
Countly.Instance.Init(cc);</code></pre><p>In the <code>CountlyConfig</code> object, you provide appKey and your Countly server URL. Please check <a href="https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#acquiring-your-application-key-and-server-url">here</a> for more information on how to acquire your application key (APP_KEY) and server URL.</p><p><strong>Note: </strong>The SDK targets multiple profiles. Therefore for some of them, there are feature differences. Either with additional function calls or with additional fields in the CountlyConfig object.</p><div class="callout callout--info"><p>If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from <a href="https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#how-to-validate-your-countly-integration" target="blank">here</a>.</p></div><h2 id="h_01KS0FTG1NNT6R318RMTBH75ZG">SDK Logging / Debug Mode</h2><p>The first thing you should do while integrating our SDK is to enable logging. If logging is enabled, then our SDK will print out debug messages about its internal state and encounter problems. To enable logging you need to do the following two steps:</p><p><strong>Step 1</strong>: Enable SDK logging using the following call:</p><pre class="wysiwyg-code-block"><code class="language-auto csharp hljs">    Countly.IsLoggingEnabled = true;</code></pre><p>You can turn it on and off in any place of your code. </p><p><strong>Step 2</strong>: Go to project properties, select the 'Build' tab and make sure the following things are correct.</p><ul>
<li data-list-item-id="e1524d8a77c1392e1aa73be13e1a69812">Configuration: Debug</li>
<li data-list-item-id="edccb94c7379c179f7d7a47ba93384bfa">"Define DEBUG constant" is checked</li>
</ul><p><img src="https://support.countly.com/hc/article_attachments/19142884313625" alt="mceclip1.png"></p><p>Log messages written in the application will show up in 'Output' windows.</p><p><img src="https://support.countly.com/hc/article_attachments/19142887410841" alt="mceclip4.png"></p><h2 id="h_01KS0FTG1NDZ4SC1R1QBRKPMHB">SDK Data Storage</h2><p>Cached requests and other SDK relevant information is stored in files in a named folder. All platform targets except .net40 call that folder "countly", .net40 calls that folder "countly_data".</p><p>All platform targets except .net35 will use <a href="https://docs.microsoft.com/en-us/dotnet/standard/io/isolated-storage">IsolatedStorage</a> for that. .net35 will store that named folder in the same folder as the executable by default.</p><p>If there are permission limitations for your app targeting .net35, then there is a call where you can change the path for the named storage folder. You can change that by using this:</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">Countly.SetCustomDataPath("C:\path\to\new\folder\");</code></pre><h2 id="h_01KS0FTG1NAYF105J70QGBY053">SDK Notes</h2><h3 id="h_01KS0FTG1NPJAGE61JHC2CXKHV">Additional Info for UWP Project Setup</h3><p>It's possible to register an unhandled crash handler during SDK initialization. To do that, you need to provide a link to your application.</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">var cc = new CountlyConfig
{
  serverUrl = "SERVER_URL",
  appKey = "APP_KEY",
  appKey = "XXXXXXXXXXXXXXXXXXXXXXXXXXXX
  appVersion = "1.2.3",
  application = referenceToApplication //provide link to your application
};

await Countly.Instance.Init(cc);</code></pre><h1 id="h_01KS0FTG1NFYP7A5H4S40E05KK">Crash Reporting</h1><p>The Countly SDK for Windows can collect <a href="http://resources.count.ly/docs/introduction-to-crash-reporting-and-analytics">Crash Reports</a>, which you may examine and resolve later on the server.</p><h2 id="h_01KS0FTG1NNHX0PS1FYSBYCRJB">Automatic Crash Handling</h2><p>Countly SDK has the ability to automatically collect crash reports which you can examine and resolve later on the server. You should subscribe to the unhandled exceptions handler manually. Exception details and device properties will be sent on the next app launch.</p><h2 id="h_01KS0FTG1NKQ9GEY90C70YYPW5">Handled Exceptions</h2><p>You might catch an exception or similar error during your app’s runtime. You may also log these handled exceptions to monitor how and when they are happening. To log exceptions use the following code snippet:</p><pre class="wysiwyg-code-block"><code class="language-auto">Dictionary&lt;string, string&gt; customInfo = new Dictionary&lt;string, string&gt;
{
{ "customData", "importantStuff" }
};

try {
    throw new Exception("It is an exception");
} catch (Exception ex) {
    Countly.RecordException(ex.Message, ex.StackTrace, customInfo, false);
}</code></pre><p>Here is the detail of the parameters:</p><ul>
<li data-list-item-id="e4246ba50aebd8a57957df532ee3ba219">
<strong>error -</strong> A string that contains a detailed description of the exception.</li>
<li data-list-item-id="e686346493c68fda3d03176e5102017f1">
<strong>stackTrace -</strong> A string that describes the contents of the call stack.</li>
<li data-list-item-id="e4f44843a8eec9da1a5c8368ecdd89490">
<strong>customInfo - </strong>Custom key/values to be reported.</li>
<li data-list-item-id="e6a4bd71d29d11b56439eed6f7e77f7ff">
<strong>unhandled -</strong>  (bool) Set false if the error is fatal.</li>
</ul><p>If you have handled an exception and it turns out to be fatal to your app, you may use the following calls:</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.RecordUnhandledException(ex.Message, ex.StackTrace, customInfo, true);</code></pre><h2 id="h_01KS0FTG1NZ6KKEY2GPXYJ4FBC">Crash Breadcrumbs</h2><p>Throughout your app, you can leave crash breadcrumbs Mandatory that would describe previous steps that were taken in your app before the crash. After a crash happens, they will be sent together with the crash report.</p><p>The following command adds a crash breadcrumb:</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.Instance.AddCrashBreadCrumb("breadcrumb");</code></pre><h2 id="h_01KS0FTG1NNE9Q3A3WPB3VD432">Consent</h2><p>This feature uses <code>Crashes</code> consent. No additional crash logs will be recorded if consent is required and not given.</p><h1 id="h_01KS0FTG1NG8G7Y8369WN567VJ">Events</h1><p>An <a href="http://resources.count.ly/docs/custom-events">event</a> is any type of action that you can send to a Countly instance, e.g. purchases, changed settings, view enabled, and so on, letting you get valuable information about your application.</p><p>There are a couple of values that can be set when recording an event. The main one is the <strong>key</strong> property which would be the identifier/name for that event.  For example, in case a user purchased an item in a game, you could create an event with the key 'purchase'.</p><p>Optionally there are also other properties that you might want to set:</p><ul>
<li data-list-item-id="edcc31bf88cdef63d8a80b8d69a3bc432">
<strong>Count -</strong>  a whole numerical value that marks how many times this event has happened. The default value for that is <strong>1</strong>.</li>
<li data-list-item-id="e33383c6f2ef85d442aa3abf923662f10">
<strong>Sum -</strong> This value would be summed across all events in the dashboard. For example, in-app purchase events sum of purchased items. Its default value is <strong>null</strong>.</li>
<li data-list-item-id="e5429ec8fe04c2129bafcb8b41e9e5044">
<strong>Duration - </strong>Used to record and track the duration of events. The default value is <strong>null</strong>.</li>
<li data-list-item-id="eea4d1efdecc67164c9f6eb88b3301e2e">
<strong>Segmentation- </strong>A value where you can provide custom segmentation for your events to track additional information. It is a key and value map. The accepted data types for the value are "String". </li>
</ul><h2 id="h_01KS0FTG1PACZK2BEFPM5JD5VX">Recording Events</h2><p>Here is a quick way to record an event:</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">Countly.RecordEvent("event-key");</code></pre><p>Based on the example below of an event recording a <strong>purchase</strong>, here is a quick summary of the information for each usage:</p><ul>
<li data-list-item-id="ef175cb15716e5df1bc0a1a947c53bc99">Usage 1: how many times <strong>purchase</strong> event occured.</li>
<li data-list-item-id="e69f1466d613f5f353b42073a73a68d57">Usage 2: how many times <strong>purchase</strong> event occured + the total amount of those purchases.</li>
<li data-list-item-id="ec9b434bd3dce837173a61c0cecbd57c3">Usage 3: how many times <strong>purchase</strong> event occured + which countries and application versions those purchases were made from.</li>
<li data-list-item-id="eea963325a81ec8c1d0cb270a2a6a7595">Usage 4: how many times <strong>purchase</strong> event occured + the total amount both of which are also available segmented into countries and application versions.</li>
<li data-list-item-id="e0e338dcccd0b560c721e9e6a53e5c979">Usage 5: how many times <strong>purchase</strong> event occured + the total amount both of which are also available segmented into countries and application versions.</li>
</ul><p><strong>1. Event key and count</strong></p><pre class="wysiwyg-code-block"><code class="language-auto csharp">await Countly.RecordEvent("purchase", 3);</code></pre><p><strong>2.</strong> <strong>Event key, count, and sum</strong></p><pre class="wysiwyg-code-block"><code class="language-auto csharp">await Countly.RecordEvent("purchase", 3, 0.99);</code></pre><p><strong>3. Event key and count with segmentation(s)</strong></p><pre class="wysiwyg-code-block"><code class="language-auto csharp">Segmentation segmentation = new Segmentation();
segmentation.Add("country", "Germany");
segmentation.Add("app_version", "1.0");
await Countly.RecordEvent("purchase", 3, segmentation);
</code></pre><p><strong>4. Event key, count, and sum with segmentation(s)</strong></p><pre class="wysiwyg-code-block"><code class="language-auto csharp">Segmentation segmentation = new Segmentation();
segmentation.Add("country", "Germany");
segmentation.Add("app_version", "1.0");
await Countly.RecordEvent("purchase", 3, 2.97, segmentation);
</code></pre><p><strong>5. Event key, count, sum, duration with segmentation(s)</strong></p><pre class="wysiwyg-code-block"><code class="language-auto csharp">Segmentation segmentation = new Segmentation();
segmentation.Add("country", "Germany");
segmentation.Add("app_version", "1.0");
await Countly.RecordEvent("purchase", 3, 2.97, 122.45, segmentation);</code></pre><p>These are only a few examples of what you can do with Events. You may go beyond those examples and use country, app_version, time_of_day, and any other segmentation of your choice that will provide you with valuable insights.</p><h2 id="h_01KS0FTG1PEG52R73KCGQ2279B">Timed Events</h2><p>Timed events are events which gives you the ability to calculate the duration it takes for an event to take place with respect to any arbitrary point you choose. Timed events must be handled manually, where they need a call to start the event and another call to end the event. First call is used to start an internal timer which would continue counting until the second call is used to stop it and record the duration. This second call would end the timer, create an event with the given name and the with the duration from the timer and send it to the event queue. If this second call has not been called or if the app has been closed before calling it, no event would be created. As the timer is stored at the memory of the device, if you close the app before ending the event, you will have to start all over when you open the app later again.</p><pre class="wysiwyg-code-block"><code class="language-auto java">string eventName = "Some event";

//start some event with the event name "Some event"
Countly.Instance.StartEvent(eventName);
//wait some time

//end the event with the same event name "Some event"
Countly.Instance.EndEvent(eventName);</code></pre><p>You may also provide additional information when ending an event. In that case, you can provide the segmentation, count, or sum values. The default values for those are "null", 1, and 0.</p><pre class="wysiwyg-code-block"><code class="language-auto java">string eventName = "Some event";

//start some event
Countly.Instance.StartEvent(eventName);
//wait some time

Segmentation segmentation = new Segmentation();
segmentation.Add("wall", "orange");

//end the event while also providing segmentation information
Countly.Instance.EndEvent(eventName, segmentation);
</code></pre><p>Here are other options to end timed events:</p><pre class="wysiwyg-code-block"><code class="language-auto java">//end the event while providing segmentation information and count
Countly.Instance.EndEvent("timed-event", segmentation, 4);

//end the event while providing segmentation information, count and sum
Countly.Instance.EndEvent("timed-event", segmentation, 4, 10);</code></pre><p>You may cancel an already started timed event in case it is not needed anymore:</p><pre class="wysiwyg-code-block"><code class="language-auto java">//start some event
Countly.Instance.StartEvent(eventName);
//wait some time

//cancel the event
Countly.Instance.CancelEvent(eventName);</code></pre><h2 id="h_01KS0FTG1PV5ZPFYY231MX1T1C">Consent</h2><p>This feature uses <code>Events</code> consent. No additional events will be recorded if consent is required and not given.</p><p>When consent is removed, all previously started timed events will be cancelled.</p><h1 id="h_01KS0FTG1PAW8TSGBJC3EK6HAJ">Sessions</h1><h2 id="h_01KS0FTG1PGJ7FNGTNQ28QJY2S">Manual Sessions</h2><p>After you have initiated the SDK, call <code>Countly.Instance.SessionBegin()</code> when you want to start tracking the user session. Usually, that is called in the entry point of the app.</p><p>Call <code>Countly.Instance.SessionEnd()</code> before the app is closed to mark the end of the apps session.</p><p>The SDK will send an update request every 60 seconds, to track how long the session is.</p><p>That time is tracked using an internal timer. Some usage scenarios (like using the SDK in a console application) can prevent the timer from working. In those circumstances, you can manually call <code>Countly.Instance.SessionUpdate(elapsedTime)</code> to track the passage of time. You should still call it about every minute.</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">//start the user session
Countly.Instance.SessionBegin();

//end the user session
Countly.Instance.SessionEnd();

//update the session manually
int elapsedTime = 60;//elapsed time in seconds
Countly.Instance.SessionUpdate(elapsedTime);</code></pre><h1 id="h_01KS0FTG1PVYSK7P1YJVJHBK5B">View Tracking</h1><h2 id="h_01KS0FTG1PSF83WWDH3YR42GSN">Manual View Recording</h2><p>The SDK provides a call to record views in your application. More information about how to use them can be found <a href="https://resources.count.ly/docs/view-analytics">here</a>. You only need to provide the name for the view.</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">Countly.Instance.RecordView("Some View");</code></pre><h1 id="h_01KS0FTG1PBV0CDC03903XJVBN">Device ID Management</h1><p>To link events, sessions, crashes, etc to a user, a deviceId is used. It is usually generated by the SDK. It is then saved locally and then reused on every init unless the developer supplies its own device Id.</p><p>Ideally, the same device Id would be generated on the same device when using the same generation method. This way it would be possible to track users on reinstalls.</p><h2 id="h_01KS0FTG1PVR7M8HZKBBZT4KWK">Device ID Generation</h2><p>The SDK supports multiple ways for generating that ID, each with its pro's and cons and some limited to a specific compilation target:</p><ul>
<li data-list-item-id="e4bf3410a25d3bcc14cae8acd6d6aa7be">
<strong>cpuId</strong> - [net35, net40] (we recommend against using this) uses the OS-provided CPU id info to generate a hash that is used as an id. It should be possible to generate the same id on a reinstall if the CPU stays the same. On virtual machines and Windows 10 devices are not guaranteed to be unique and generate the same id and therefore device id conflicts.</li>
<li data-list-item-id="ea33e96f9afcde237c0ed06c73f4c7cfe">
<strong>multipleWindowsFields</strong> - [net35, net40] uses multiple OS-provided fields (CPU id, disk serial number, windows serial number, windows username, mac address) to generate a hash that would be used as the device Id. This method should regenerate the same id on a reinstall, provided those source fields do not change.</li>
<li data-list-item-id="e2a8ecc891c519ee04cda6a2b2e5c0725">
<strong>windowsGUID</strong> - [all platforms] generates a random GUID that will be used as a device id. Very high chance of being unique. Will generate a new id on a reinstall.</li>
<li data-list-item-id="e14500f0d36ca40caf45d5b482a655fbe">
<strong>developerSupplied</strong> - The device Id was provided by the developer. Used in cases where developers want to use an id tied to their internal systems/servers.</li>
</ul><p>Device id and generation method can be provided during SDK init. Those values can also bet not set, then the default method for that target will be used.</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "http://YOUR_SERVER";
cc.appKey = "YOUR_APP_KEY";
cc.appVersion = "1.2.3";
cc.developerProvidedDeviceId = "use@email.com";

//initiate the SDK with your preferences
Countly.Instance.Init(cc);</code></pre><h2 id="h_01KS0FTG1PMSKH91431S1RK392">Changing Device ID</h2><p>In case your application authenticates users, you might want to change the ID to the one in your backend after he has logged in. This helps you identify a specific user with a specific ID on a device he logs in, and the same scenario can also be used in cases this user logs in using a different way (e.g another tablet, another mobile phone, or web). In this case, any data stored in your Countly server database associated with the current device ID will be transferred (merged) into the user profile with the device id you specified in the following method call:</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.Instance.ChangeDeviceId("new-device-id", true);</code></pre><p>You might want to track information about another separate user that starts using your app (changing apps account), or your app enters a state where you no longer can verify the identity of the current user (user logs out). In that case, you can change the current device ID to a new one without merging their data. You would call:</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.Instance.ChangeDeviceId("new-device-id", false);</code></pre><p>Doing it this way, will not merge the previously acquired data with the new id.</p><div class="callout callout--warning"><p><span style="font-weight: 400;">If the device ID is changed without merging and consent was enabled, all previously given consent will be removed. This means that all features will cease to function until new consent has been given again for that new device ID.</span></p></div><p>Do note that every time you change your deviceId without a merge, it will be interpreted as a new user. Therefore implementing id management in a bad way could inflate the users count by quite a lot.</p><h2 id="h_01KS0FTG1PP425W30VYK38B448">Retrieving Current Device ID</h2><p>You may want to see what device id Countly is assigning for the specific device. For that, you may use the following calls.</p><pre class="wysiwyg-code-block"><code class="language-auto java hljs">string usedId = await Countly.GetDeviceId();</code></pre><h1 id="h_01KS0FTG1P1XT6VH5WQ4S84Q30">User Location</h1><p>While integrating this SDK into your application, you might want to track your user location. You could use this information to better know your app’s user base. There are 4 fields that can be provided:</p><ul>
<li data-list-item-id="e8f5ae134af9074f9803a9c5a82a86c5c">Country code (two-letter ISO standard).</li>
<li data-list-item-id="e2fb1e90622587f84e7434b9e81487689">City name (must be set together with the country code).</li>
<li data-list-item-id="e6c0462932db9190bef70a28bd20af5dd">Latitude and longitude values separated by a comma, e.g. "56.42345,123.45325".</li>
<li data-list-item-id="edf72a86a07a3c21beaecb7ed3be94e8b">Your user’s IP address.</li>
</ul><h2 id="h_01KS0FTG1P255RDE8P06HZ7XN7">Setting Location</h2><div class="callout callout--warning"><p>Note that the IP address will only be updated if it was set during the init process.</p></div><p>During init, you can set location info in the configuration:</p><pre class="wysiwyg-code-block"><code class="language-auto">config.SetLocation(countryCode, city, gpsCoordinates, ipAddress);</code></pre><p>After SDK initialization, this location info will be sent to the server at the start of the user session. Use <code>SetLocation</code> method to disable or set the location at any time after the SDK Init call.</p><p>For example:</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">//set user location
String gpsLocation = "63.445821, 10.898868";
String ipAddress = "13.56.33.12";
String country_code = "us";
String city = null;

Countly.Instance.SetLocation(gpsLocation, ipAddress, country_code, city);</code></pre><p>If there are fields you don't want to set, set them to null. If you're going to reset a field, set it to an empty string.</p><p>If no location is provided, it will be approximated by using GeoIP.</p><h2 id="h_01KS0FTG1P8CCMMVC7VM953V9V">Disabling Location</h2><p>Users might want to opt-out of location tracking. To do so call:</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">//disable location tracking
Countly.Instance.DisableLocation();</code></pre><p>This will also erase all location info server side.</p><h1 id="h_01KS0FTG1PS8180NV336XBHWSX">User Profiles</h1><div class="callout callout--info"><p>This feature is available with an <a href="http://count.ly/enterprise-edition">Enterprise Edition</a> subscription. For information about User Profiles, review <a href="http://resources.count.ly/docs/user-profiles">this documentation</a>.</p></div><h2 id="h_01KS0FTG1P5CEXBQ3BQ7R7R7PV">Setting Predefined Values</h2><p>The SDK allows you to upload specific data related to a user to the Countly server. You may set the following predefined data for a particular user:</p><ul>
<li data-list-item-id="eae7b08b5564f5e43c1c5ce6c68c17ec5">
<strong>Name</strong>: Full name of the user.</li>
<li data-list-item-id="edc51b407c834bf2f9a49e9ffa25b64e9">
<strong>Username</strong>: Username of the user.</li>
<li data-list-item-id="e2e5ac8348cbe0a4da48fc239bf8aa61c">
<strong>Email</strong>: Email address of the user.</li>
<li data-list-item-id="e306640be2c9dde40feb8ee62f3c9ba11">
<strong>Organization</strong>: Organization the user is working in.</li>
<li data-list-item-id="ef473c592f01a00cf17133975efd941e0">
<strong>Phone</strong>: Phone number.</li>
<li data-list-item-id="e9305cdc29932c10beceeba15e76dc6f4">
<strong>Picture</strong>: Web-based Url for the user’s profile.</li>
<li data-list-item-id="ee152cb6e28fbc4672a727189111cf32d">
<strong>Gender</strong>: Gender of the user (use only single char like ‘M’ for Male and ‘F’ for Female).</li>
<li data-list-item-id="e2fa7cca5675d8251a14dd209992846f4">
<strong>BirthYear</strong>: Birth year of the user.</li>
</ul><p>You can save info about user tracking data is related to. Countly provides <code>Countly.UserDetails</code> an object that exposes user-related properties</p><p>Each time you change a property value, Countly syncs it with a server. If you set value as <code>null</code>, you will delete the property.</p><p>Example:</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.UserDetails.Name = "John";</code></pre><pre><br> </pre><pre class="wysiwyg-code-block"><code class="language-auto">Countly.UserDetails.Name = "null";</code></pre><h2 id="h_01KS0FTG1QEN66Y4TBYJ9SJKHX">Setting Custom Values</h2><p>The SDK gives you the flexibility to send only the custom data to Countly servers, even when you don’t want to send other user-related data. <br>You can provide custom properties for user using <code>Custom</code> object</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.UserDetails.Custom.Add("city", "london");</code></pre><h2 id="h_01KS0FTG1QM9Y2FC7D9HVDAV3Y">Setting User Picture</h2><p>Additionally, you can upload a picture of the user to the server. Accepted picture formats are .png, .gif and .jpeg and picture will be resized to maximal 150x150 dimensions.</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.UserDetails.UploadUserPicture(picture_stream);</code></pre><p><strong>Note</strong>: dots (.) and dollar signs ($) in key names will be stripped out.</p><h1 id="h_01KS0FTG1QZX3AZCZEMXZXHS5F">User Consent</h1><p>If you want to comply with GDPR or similar privacy requirements, there is functionality to manage user consent to features.</p><h2 id="h_01KS0FTG1QQAY21HSRW64QRMZE">Setup During Init</h2><p>By default the requirement for consent is disabled. To enable it, you have to do it with the CountlyConfig object by setting <code>consentRequired</code> to <code>true</code>.</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "http://YOUR_SERVER";
cc.appKey = "YOUR_APP_KEY";

//enable consent
cc.consentRequired = true;

//initiate the SDK with your preferences
Countly.Instance.Init(cc);</code></pre><p>By default, no consent is given. That means that if no consent is enabled, Countly will not work and no network requests, related to features, will be sent. When the consent status of a feature is changed, that change will be sent to the Countly server.</p><p>Consent for features is not persistent and will have to be set every time while initializing countly. Therefore, the storage and persistence of given consent fall on the SDK integrator.</p><p>Feature names in this SDK are stored as an enum called <code>ConsentFeatures</code>.</p><p>Features currently supported by this SDK are:</p><ul>
<li data-list-item-id="e7b80991b88f89553260c8859179d16c6">sessions - tracking when, how often and how long users use your app</li>
<li data-list-item-id="e27b8ca9afb2a726b8e7a980e1be555b9">events - allow sending events to the server</li>
<li data-list-item-id="e1fdaaf45b36836e96385567194a3691d">location - allow sending location information</li>
<li data-list-item-id="e706d14e63f8547673e903b07d8164001">crashes - allow tracking crashes, exceptions, and errors</li>
<li data-list-item-id="ebd76d216f7c215552366513faeafb304">users - allow collecting/providing user information, including custom properties</li>
</ul><p>In case consent is required, you may give consent to features before the SDK Init call. These features consents are not persistent and must be given on every restart.</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "http://YOUR_SERVER";
cc.appKey = "YOUR_APP_KEY";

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
Countly.Instance.Init(cc);</code></pre><h2 id="h_01KS0FTG1QN5SP5DK1P2XDB8JT">Changing Consent</h2><p>Consent can also be changed at any other moment in the app after init:</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">//preparing consent features
Dictionary&lt;ConsentFeatures, bool&gt; consent = new Dictionary&lt;ConsentFeatures, bool&gt;();
consent.Add(ConsentFeatures.Crashes, true);
consent.Add(ConsentFeatures.Events, false);
consent.Add(ConsentFeatures.Location, true);

//changing consent
Countly.Instance.SetConsent(consent);</code></pre><h1 id="h_01KS0FTG1QZ8M8Z4VZFQ2JN37B">Other Features and Notes</h1><h2 id="h_01KS0FTG1QT7PXGMW89V69QHWK">SDK Config Parameters Explained</h2><p>To change the Configuration, update the values of parameters in the "<code class="csharp">CountlyConfig</code><strong> </strong>object. Here are the details of the optional parameters:</p><p><strong>developerProvidedDeviceId - </strong>(Optional, string) Your Device ID. It is an optional parameter. <strong>Example:</strong> f16e5af2-8a2a-4f37-965d-qwer5678ui98.</p><p><strong>consentRequired- </strong>(Optional, bool) This is useful during the app run when the user wants to opt-out of SDK features.</p><p><strong>sessionUpdateInterval -</strong> (Optional, int) Sets the interval (in seconds) after which the application will automatically extend the session. The default value is<strong> 60 </strong>(seconds).</p><h2 id="h_01KS0FTG1QD169VKWFVPH5VAKD">SDK Internal Limits</h2><p>SDK does have configurable fields to manipulate the internal SDK value and key limits. If values or keys provided by the user, would exceed the limits, they would be truncated. Here are the details of these configurable fields:</p><p><strong>MaxKeyLength - </strong>(int) Maximum size of all string keys. The default value is <strong>128</strong>. </p><p><strong>MaxValueLength - </strong>(int) Maximum size of all values in our key-value pairs. The default value is <strong>256</strong>. </p><p><strong>MaxSegmentationValues - </strong>(int) Max amount of custom (dev provided) segmentation in one event. The default value is <strong>256</strong>. </p><p><strong>MaxStackTraceLinesPerThread - </strong>(int) Limits how many stack trace lines would be recorded per thread. The default value is <strong>30</strong>. </p><p><strong>MaxStackTraceLineLength - </strong>(int) Limits how many characters are allowed per stack trace line. The default value is <strong>200</strong>.</p><p><strong>MaxBreadcrumbCount - </strong>(int)maximum amount of breadcrumbs. The default value is <strong>100</strong>.</p><h1 id="h_01KS0FTG1QWZ8PV1CTEDT2D4M1">FAQ</h1><h2 id="h_01KS0FTG1Q17PV7R9QBS4EM8BW">What Information Is Collected by the SDK</h2><p>The following description mentions data that is collected by SDK to perform their functions and implement the required features. Before any of it is sent to the server, it is stored locally.</p><p>* When sending any network requests to the server, the following things are sent in addition to the main data:<br>- Timestamp of when the request is created<br>- Current hour<br>- Current day of week<br>- Current timezone<br>- SDK version<br>- SDK name</p><p>* If sessions are used then it would record the session start time, end time, and duration</p><p>* If sessions are used then also device metrics are collected which contains:<br>- Screen resolution<br>- Screen density<br>- OS name<br>- OS version<br>- App version<br>- Locale identifier</p><p>* When events are recorded, the following information collected:<br>- Time of event<br>- Current hour<br>- Current day of week</p><p>* If crash tracking is enabled, it will collect the following information at the time of the crash:<br>- OS name<br>- OS version<br>- Device resolution<br>- App version<br>- Time of the crash<br>- Crash stack trace<br>- Error description<br>- Total RAM<br>- If there is a network connection<br> </p><p>Any other information like data in events, location, user profile information, or other manual requests depends on what the developer decides to provide and is not collected by the SDK itself.</p><h2 id="h_01KS0FTG1QW7511ZGS1EG5Z7J3">Is Windows SDK Compatible With .Net Maui</h2><p>.NET Multi-platform App UI (.NET MAUI) is a cross-platform framework for creating native mobile and desktop apps with C# and XAML. It is compatible with .NET 6 runtime (or rather .NET Core 5). All .NET Core versions (2.0 and above) are compatible with .NET Standard 2.0 libraries.</p><p>As one of our Windows SDK flavors targets '.NET Standard' you should be able to use our Windows SDK in your .Net Maui applications without any hurdle.</p><p>However there a couple of issues to touch upon. On .NET MAUI applications, when an uncaught exception happens the <code>AppDomain.UnhandledException</code> event occurs. As it is a cross-platform framework this effects the each platform you target differently and each one should need. For Android applications all exceptions should go through the <code>Android.Runtime.AndroidEnvironment.UnhandledExceptionRaiser</code> event instead of the <code>AppDomain.CurrentDomain.UnhandledException</code> event. And for iOS and Mac Catalyst, handling of the <code>UnwindNativeCode</code> value is necessary.</p><p>So for reporting native crashes using <a class="editor-rtfLink" href="https://gist.github.com/mattjohnsonpint/7b385b7a2da7059c4a16562bc5ddb3b7" target="_blank" rel="noopener noreferrer">this</a> class in your project would provide a handler that would work on major platforms with the mentioned logic. To handle uncaught exceptions correctly we catch iOS and Android errors at lines <a class="editor-rtfLink" href="https://gist.github.com/mattjohnsonpint/7b385b7a2da7059c4a16562bc5ddb3b7#file-mauiexceptions-cs-L29" target="_blank" rel="noopener noreferrer">29</a> and <a class="editor-rtfLink" href="https://gist.github.com/mattjohnsonpint/7b385b7a2da7059c4a16562bc5ddb3b7#file-mauiexceptions-cs-L40" target="_blank" rel="noopener noreferrer">40</a> respectively. After catching them, we route all unhandled exceptions from different platforms through <a href="https://gist.github.com/mattjohnsonpint/7b385b7a2da7059c4a16562bc5ddb3b7#file-mauiexceptions-cs-L8" target="_self">this</a> event handler.</p><p>Usage:</p><pre class="c-mrkdwn__pre wysiwyg-code-block" data-stringify-type="pre"><code class="language-auto">MauiExceptions.UnhandledException += (sender, args) =&gt;
 {
   Countly.RecordException(args.ExceptionObject.ToString(), null, null, true).Wait();
 };</code></pre><p><span data-preserver-spaces="true">Windows SDK </span><a href="https://github.com/Countly/countly-sdk-windows/" target="_self"><span data-preserver-spaces="true">GitHub</span></a><span data-preserver-spaces="true"> page contains a sample project to test the basic functionality.</span></p>