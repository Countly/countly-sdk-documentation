---
title: "Windows (20.05)"
id: 4403584269593
url: https://support.countly.com/hc/en-us/articles/4403584269593-Windows-20-05
section: "SDK Archive"
edited_at: 2026-05-19T16:09:30Z
---

<p>This document explains how to install Countly SDK for Windows desktop applications. It applies to version 20.05.</p><div class="callout callout--info">
<p class="callout__title"><span class="wysiwyg-font-size-large"><strong>Minimum Windows version</strong></span></p>
<p>The Countly Windows SDK supports the following operating systems and .NET versions:</p>
<ul>
<li data-list-item-id="e88f3d617359999be23dedbf239ac5940">Windows 8.1</li>
<li data-list-item-id="ec480e7b60def9425f66b4cef91f38fbc">Windows 10</li>
<li data-list-item-id="e0abbd05db466901d843d97b81d0b8edd">Windows 10 Mobile</li>
<li data-list-item-id="e65c6a9cadbdc391c3264f139fa7e14b7">.NET 3.5</li>
<li data-list-item-id="e3a15de0e48019a1367291a2e6f52b6a4">.NET 4.0 Client Profile</li>
<li data-list-item-id="e8875335a2256ce6680559d47a5fa9ad4">.NET 4.5 and above</li>
<li data-list-item-id="ee8c25e37fee05a8d5638ff2f9002f2d1">.NET Standard 2.0</li>
</ul>
</div><div class="callout callout--info">
<p class="callout__title"><span class="wysiwyg-font-size-large"><strong>SDK in transition</strong></span></p>
<p>Historically access to the SDK functions we're accessed through "Countly.FunctionName()". Starting from version 18.10.0 it has been refactored to a singleton, which means that it's functions by calling "Countly.Instance.FunctionName()". At the moment it is still backwards compatible for old functionality, but new features can only be accessed through "Countly.Instance". In the future all call will be accessible only through "Countly.Instance". This documentation will not show the usage of depracated calls.</p>
</div><p>In order to set up Countly SDK in your Windows app, follow these steps:</p><ol>
<li data-list-item-id="e16e2ee8301488651d46cdee350b6d381">In Solution Explorer open context menu on <strong>References - Manage NuGet Packages</strong>.</li>
<li data-list-item-id="e4b0cb953b09695335c2091a0853cce4d">Select nuget.org in Package source.</li>
<li data-list-item-id="e58c39d1dcd71c55d80db20d96b3d9dc8">Type <strong>Countly</strong> in search box.</li>
<li data-list-item-id="ee7689d221b1b492880dab6899c0df299">Select Countly Analytics from results list and click Install button.</li>
</ol><p>The usage of the SDK requires a connection to the server. This connection usually is access to the internet.</p><h1 id="h_01KS0FZDS1CMR176W3J90PW35T">SDK Set up</h1><p>Add <code>using CountlySDK;</code> in the usings section</p><p>Before you can use any Countly functinality, you need to call <code>Countly.Instance.Init</code> to initiate the SDK.</p><p>To that <code>Init</code> call you need to pass a <code>CountlyConfig</code> object where you set up your relevant configuration.</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "http://YOUR_SERVER";
cc.appKey = "YOUR_APP_KEY";
cc.appVersion = "1.2.3";

//initiate the SDK with your preferences
Countly.Instance.Init(cc);</code></pre><p><strong>Note:</strong> Make sure you use App Key (found under Management -&gt; Applications) and not API Key. Entering API Key will not work.</p><p>Make sure you also fill in YOUR_SERVER part, either with IP address or the name of the server you installed Countly on.</p><p>The SDK targets multiple profiles. Therefore for some of them there are feature differences. Either with additional function calls or with additional fields in the CountlyConfig object.</p><h1 id="h_01KS0FZDS1Y6SQ8F9NZN3NF2X3">Additional info for Windows Store project setup</h1><div class="callout callout--danger">
<p class="callout__title"><span class="wysiwyg-font-size-large"><strong>Windows Store build has been removed</strong></span></p>
<p>The following section of documentation will be removed soon</p>
</div><p>As the Countly SDK requires <strong>Internet (Client &amp; Server)</strong> to be enabled. Open Package.appxmanifest, click on Capabilities section and make it enabled</p><p>Add <code>using CountlySDK;</code> in the App.xaml.cs usings section</p><p>You need to call <code>Countly.Instance.SessionBegin();</code> each time when app is activated and <code>await Countly.EndSession();</code> when app is deactivated.</p><p>That would mean adding <code>SessionBegin</code> calls to <code>OnLaunched</code>, <code>OnActivated</code> and <code>OnResuming</code> events and <code>SessionEnd</code> calls to <code>OnLaunched</code> event which is already prepared for you by Visual Studio in <code>App.xaml.cs</code> file. Add initialization code before page navigation happens.</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">protected override void OnLaunched(LaunchActivatedEventArgs e)
{
  
...

	//create the Countly init object
  CountlyConfig cc = new CountlyConfig();
  cc.serverUrl = "http://YOUR_SERVER";
  cc.appKey = "YOUR_APP_KEY";
  cc.appVersion = "1.2.3";
  cc.application = this

  //initiate the SDK with your preferences
  await Countly.Instance.Init(cc)
  
  if (rootFrame.Content == null)
	{
		// Removes the turnstile navigation for startup.
		if (rootFrame.ContentTransitions != null)
		{
			this.transitions = new TransitionCollection();
			foreach (var c in rootFrame.ContentTransitions)
		{
			this.transitions.Add(c);
		}
	}
    
...
}</code></pre><p>Add <code>override</code> method called <code>OnActivated</code> to <code>App.xaml.cs</code> file and call <code>Countly.Instance.SessionBegin();</code> inside</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">protected override void OnActivated(IActivatedEventArgs args)
{
	await Countly.Instance.SessionBegin();
}</code></pre><p>Subscribe to application <code>Resuming</code> method in <code>App</code> constructor.</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">public App()
{
	this.InitializeComponent();
	this.Resuming += this.OnResuming;
	this.Suspending += this.OnSuspending;
}

private void OnResuming(object sender, object e)
{
	await Countly.Instance.SessionBegin();
}</code></pre><p>Update <code>OnSuspending</code> method created by Visual Studio in <code>App.xaml.cs</code> file to handle Countly deactivation logic. Make sure you use async/await statements, so app will not be closed before Countly receives <code>end session</code> event</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">private async void OnSuspending(object sender, SuspendingEventArgs e)
{
	var deferral = e.SuspendingOperation.GetDeferral();

	await Countly.Instance.SessionEnd();

	deferral.Complete();
}</code></pre><h1 id="h_01KS0FZDS1DCZW0V69TT4QB4KM">Additional info for UWP project setup</h1><p>It's possible to register a unhandled crash handler during SDK initialization. To do that, you need to provide a link to your application.</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">var cc = new CountlyConfig
{
  serverUrl = "SERVER_URL",
  appKey = "APP_KEY",
  appKey = "XXXXXXXXXXXXXXXXXXXXXXXXXXXX
  appVersion = "1.2.3",
  application = referenceToApplication //provide link to your application
};

await Countly.Instance.Init(cc);</code></pre><h1 id="h_01KS0FZDS1Q8XDKCF3T95VHHZS">Tracking Sessions</h1><p>After you have initiated the SDK, call <code>Countly.Instance.SessionBegin()</code> when you want to start tracking the user session. Usually that is called in entry point of the app.</p><p>Call <code>Countly.Instance.SessionEnd()</code> before app is closed to mark the end of the apps session.</p><p>The SDK will send a update request every 60 seconds, to track how long the session is.</p><p>That time is tracked using a internal timer. Some usage scenarios (like using the SDK in a console application) can prevent the timer from working. In those circumstances you can manually call <code>Countly.Instance.SessionUpdate(elapsedTime)</code> to track the passage of time. You should still call it about every minute.</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">//start the user session
Countly.Instance.SessionBegin();
  
//end the user session
Countly.Instance.SessionEnd();

//update the session manually
int elapsedTime = 60;//elapsed time in seconds
Countly.Instance.SessionUpdate(elapsedTime);</code></pre><h1 id="h_01KS0FZDS1QVXC9KPP6XF79CCC">Using events</h1><p>In all the examples below we will be recording a <strong>purchase</strong> event. Here is a quick summary what information each usage will provide us.</p><div class="callout callout--warning">
<p class="callout__title"><span class="wysiwyg-font-size-large"><strong>Data passed should be in UTF-8</strong></span></p>
<p>All data passed to Countly instance via SDK or API should be in UTF-8.</p>
</div><ul>
<li data-list-item-id="e027f2a4637e319b9e06d970bbdddd418">Usage 1: how many times <strong>purchase</strong> event occured.</li>
<li data-list-item-id="ea83408abfa7097b0afbdce9b66d3c47f">Usage 2: how many times <strong>purchase</strong> event occured + the total amount of those purchases.</li>
<li data-list-item-id="e506a081d7e12ec268bb5c980e87a8528">Usage 3: how many times <strong>purchase</strong> event occured + which countries and application versions those purchases were made from.</li>
<li data-list-item-id="e2e051dc34f6f54dd9872b87cd4f47da8">Usage 4: how many times <strong>purchase</strong> event occured + the total amount both of which are also available segmented into countries and application versions.</li>
<li data-list-item-id="e80fb6a1b2a4ffeb1bf001bc6e8114292">Usage 5: how many times <strong>purchase</strong> event occured + the total amount both of which are also available segmented into countries and application versions.</li>
</ul><p>First, add <code>using CountlySDK;</code> in the usings section</p><h2 id="h_01KS0FZDS1PZ18AKMP4C75QF6Z">1. Event key and count</h2><pre class="wysiwyg-code-block"><code class="language-auto csharp">Countly.RecordEvent("purchase", 3);</code></pre><h2 id="h_01KS0FZDS1W5EXGS8WWQ3ZQNJH">2. Event key, count and sum</h2><pre class="wysiwyg-code-block"><code class="language-auto csharp">Countly.RecordEvent("purchase", 3, 0.99);</code></pre><h2 id="h_01KS0FZDS13CTDHWZP9G3X92N2">3. Event key and count with segmentation(s)</h2><pre class="wysiwyg-code-block"><code class="language-auto csharp">Segmentation segmentation = new Segmentation();
segmentation.Add("country", "Germany");
segmentation.Add("app_version", "1.0");
Countly.RecordEvent("purchase", 3, segmentation);   

Countly.RecordEvent("purchase", 1, 0.99);
</code></pre><h2 id="h_01KS0FZDS1MS9GWR18B3HN3RP2">4. Event key, count and sum with segmentation(s)</h2><pre class="wysiwyg-code-block"><code class="language-auto csharp">Segmentation segmentation = new Segmentation();
segmentation.Add("country", "Germany");
segmentation.Add("app_version", "1.0");
Countly.RecordEvent("purchase", 3, 2.97, segmentation);
</code></pre><h2 id="h_01KS0FZDS1K1YEA2KM4GKEB9A8">5. Event key, count, sum, duration with segmentation(s)</h2><pre class="wysiwyg-code-block"><code class="language-auto csharp">Segmentation segmentation = new Segmentation();
segmentation.Add("country", "Germany");
segmentation.Add("app_version", "1.0");
Countly.RecordEvent("purchase", 3, 2.97, 122.45, segmentation);</code></pre><h1 id="h_01KS0FZDS14FNDCJZ36658PQWG">Tracking views</h1><p>The SDK provides a call to record views in your application. More information about how to use them can be found <a href="https://resources.count.ly/docs/view-analytics">here</a>. You only need to provide the name for the view.</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">Countly.Instance.RecordView("Some View");</code></pre><h1 id="h_01KS0FZDS18H1EYYHM0V1BMVAD">Managing DeviceId</h1><p>To link events, sessions, crashes, etc to a user, a deviceId is used. It is usually generated by the SDK. It is then saved locally and then reused on every init, unless the developer supplies it's own device Id.</p><p>Ideally the same device Id would be generated on the same device when using the same generation method. This way it would be possible to track users on reinstalls.</p><p>The SDK supports multiple ways for generating that ID, each with it's pro's and con's and some limited to a specific compilation target:</p><ul>
<li data-list-item-id="ed91871322a22577314dda23fd6934990">cpuId - [net35, net40] (we recommend against using this) uses the OS provided CPU id info to generate a hash that is used as a id. It should be possible to generate the same id on a reinstall if the cpu stays the same. On virtual machines and windows 10 devices is not guaranteed to be unique and generates the same id and therefore device id conflicts</li>
<li data-list-item-id="e15d9d0227e96ccc94aac4944d903b65c">multipleWindowsFields - [net35, net40] uses multiple OS provided fields (CPU id, disk serial number, windows serial number, windows username, mac address) to generate a hash that would be used as the device Id. This method should regenerate the same id on a reinstall, provided those source fields do not change</li>
<li data-list-item-id="e2b85ca213a294cd36a9f32ed16a50449">windowsGUID - [all platforms] generates a random GUID that will be used as a device id. Very high chance of being unique. Will generate a new id on a reinstall.</li>
<li data-list-item-id="e88f2d16464fe09143a1bc8089c5e78f0">winHardwareToken - [windows 8 store apps] uses the hardware identification token provided by the OS to generate a hash that will be used as a id. Should be the same on a reinstall. Very high chance of being unique</li>
<li data-list-item-id="e6f91040696cd6e0863a2c2e91c4b7b6f">developerSupplied - The device Id was provided by the developer. Used in cases where developers want to use a id tied to their internal systems/servers.</li>
</ul><p>Device id and generation method can be provided during SDK init. Those values can also bet not set, then the default method for that target will be used.</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "http://YOUR_SERVER";
cc.appKey = "YOUR_APP_KEY";
cc.appVersion = "1.2.3";
cc.developerProvidedDeviceId = "use@email.com";

//initiate the SDK with your preferences
Countly.Instance.Init(cc);</code></pre><p>It is possible to change the device Id after the app is initiated. It can be done with a server side merge and without one. In both cases the new id will be used on further app launches.</p><p>If it is done without a server side merge, then the previous session will end and a new session will be started with the new id.</p><p>With a server side merge, the events, session information and etc will be assigned to the new device id.</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">//changing without a server side merge
Countly.Instance.ChangeDeviceId("newId", false);
Countly.Instance.ChangeDeviceId("newIdAgain");

//changing with a server side merge
Countly.Instance.ChangeDeviceId("ThisIsUnique", true);</code></pre><h1 id="h_01KS0FZDS181QSJQQXV2W6CSNF">Setting up User Profiles</h1><div class="callout callout--info">
<p class="callout__title"><span class="wysiwyg-font-size-large"><strong>Availability</strong></span></p>
<p>This feature is available with <a href="http://count.ly/enterprise-edition">Enterprise Edition</a> subscription.</p>
</div><p>You can save info about user tracking data is related to. Countly provides <code>Countly.UserDetails</code> object that exposes user-related properties</p><p>Each time you change property value, Countly syncs it with a server. If you set value as <code>null</code>, you will delete the property.</p><p><code>Countly.UserDetails.Name = "John";</code> // set name to John <code>Countly.UserDetails.Name = "null";</code> // remove name</p><p>You can provide custom properties for user using <code>Custom</code> object</p><p><code>Countly.UserDetails.Custom.Add("city", "london");</code></p><p>Additionally you can upload picture of the user to the server. Accepted picture formats are .png, .gif and .jpeg and picture will be resized to maximal 150x150 dimensions.</p><p><code>Countly.UserDetails.UploadUserPicture(picture_stream);</code></p><p><strong>Note</strong>: dots (.) and dollar signs ($) in key names will be stripped out.</p><h1 id="h_01KS0FZDS1NED5KE9JR5XBAPS9">Setting up Crash Reports</h1><p>Countly SDK has an ability to automatically collect crash reports which you can examine and resolve later on the server. This applies for Windows Store apps, on other platforms you should subscribe to unhandled exceptions handler manually. Exception details and device properties will be sent on next app launch.</p><p>To log handled exceptions, which are not fatal, use <code>Countly.RecordException;</code> method. You can provide custom properties for crash providing key/value object to store for this crash report and server will segment values for you for the same crash.</p><p>Following command adds crash breadcrumb like log record to the log that will be send together with crash report <code>Countly.AddBreadCrumb;</code></p><h1 id="h_01KS0FZDS153KSJ9GNY6E34F79">Setting user location</h1><p>It's possible to set the user location.</p><p>There are 4 fields that can be provided: * Comma separate latitude and longitude values, for example "56.42345,123.45325" * ip address of your user * country code in the 2 letter iso standard * city name (has to be set together with country code)</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">//set user location
String gpsLocation = "63.445821, 10.898868";
String ipAddress = "13.56.33.12";
String country_code = null;
String city = null;

Countly.Instance.SetLocation(gpsLocation, ipAddress, country_code, city);</code></pre><p>If there are fields you don't want to set, set them to null. If you want to reset a field, set it to empty string.</p><p>If no location is provided, it will be approximated by using geoip.</p><p>If you want to disable tracking of location info, you should disable it:</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">//disable location tracking
Countly.Instance.DisableLocation();</code></pre><p>This will also erase all location info server side.</p><h1 id="h_01KS0FZDS1JVVWFV8ZGYC3E8NT">Using SDK sample</h1><p>The Countly github page for this SDK contains also sample projects. You should be able to download them to test the basic functionality of this SDK and make sure you are using it correct in case you encounter any problems in your application</p><p>The project page can be found <a href="https://github.com/Countly/countly-sdk-windows/">here</a></p><h1 id="h_01KS0FZDS2Z63JTGP518FH83SX">Enabling logging</h1><p>In order to make sure that requests to Countly are sent correctly, you need to enable logging using following:</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">    Countly.IsLoggingEnabled = true;</code></pre><p>You can turn it on and off in any place of your code. This will print debug messages and give better insight in the inner workings of the SDK.</p><h1 id="h_01KS0FZDS2RCHEPWJSR5J3X6CR">User Consent management</h1><p>If you want to comply with GDPR or similar privacy requirements, there is functionality to manage user consent to features.</p><p>By default the requirement for consent is disabled. To enable it, you have to do it with the CountlyConfig object by setting <code>consentRequired</code> to <code>true</code>.</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "http://YOUR_SERVER";
cc.appKey = "YOUR_APP_KEY";

//enable consent
cc.consentRequired = true;

//initiate the SDK with your preferences
Countly.Instance.Init(cc);</code></pre><p>By default no consent is given. That means that if no consent is enabled, Countly will not work and no network requests, related to features, will be sent. When consent status of a feature is changed, that change will be sent to the Countly server.</p><p>Cconsent for features is not persistent and will have to be set every time while initializing countly. Therefore the storage and persistance of given consent falls on the sdk integrator.</p><p>Feature names in this SDK are stored as a enum called <code>ConsentFeatures</code>.</p><p>Features currently supported by this SDK are:</p><ul>
<li data-list-item-id="e17c915804559d1fd04be620942b5c190">sessions - tracking when, how often and how long users use your app</li>
<li data-list-item-id="e463ddafd05b52b1dc5869c0ef2b80696">events - allow sending events to server</li>
<li data-list-item-id="e63bb39eecf83d5e83284fef6610c5e0e">location - allow sending location information</li>
<li data-list-item-id="e862da519dc2728a3a178c877ecc30749">crashes - allow tracking crashes, exceptions and errors</li>
<li data-list-item-id="e1b3485badf85c165f89becf9944a69cb">users - allow collecting/providing user information, including custom properties</li>
</ul><p>Consent for features can be given or removed at any time. Values are set using <code>Dictionary&lt;ConsentFeatures, bool&gt;</code>. That can be done either during init:</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">//create the Countly init object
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
Countly.Instance.Init(cc);</code></pre><p>It can also be done at any other moment in the app after init:</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">//preparing consent features
Dictionary&lt;ConsentFeatures, bool&gt; consent = new Dictionary&lt;ConsentFeatures, bool&gt;();
consent.Add(ConsentFeatures.Crashes, true);
consent.Add(ConsentFeatures.Events, false);
consent.Add(ConsentFeatures.Location, true);

//changing consent
Countly.Instance.SetConsent(consent);</code></pre><h1 id="h_01KS0FZDS2WVX2AZ9N40CTS7SS">Used storage</h1><p>Cached requests and other SDK relevant information is stored in files in a named folder. All platform targets except .net40 call that folder "countly", .net40 calls that folder "countly_data".</p><p>All platform targets except .net35 will use <a href="https://docs.microsoft.com/en-us/dotnet/standard/io/isolated-storage">IsolatedStorage</a> for that. .net35 will store that named folder in the same folder as the executable by default.</p><p>If there are permission limitations for your app targeting .net35, then there is a call where you can change the path for the named storage folder. You can change that by using this:</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">Countly.SetCustomDataPath("C:\path\to\new\folder\");</code></pre>