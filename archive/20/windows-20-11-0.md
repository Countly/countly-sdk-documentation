---
title: "Windows (20.11.0)"
id: 4413138651161
url: https://support.countly.com/hc/en-us/articles/4413138651161-Windows-20-11-0
section: "SDK Archive"
edited_at: 2026-05-19T16:09:03Z
---

<p>This document explains how to install Countly SDK for Windows desktop applications. It applies to version 20.11.0.</p><div class="callout callout--info">
<p class="callout__title"><span class="wysiwyg-font-size-large"><strong>Minimum Windows version</strong></span></p>
<p>The Countly Windows SDK supports the following operating systems and .NET versions:</p>
<ul>
<li data-list-item-id="edbf29acef4a8105bc02139605f9e2f4c">Windows 8.1</li>
<li data-list-item-id="e4d1112fd7cd5d40f0ce8aa1a69a72a5e">Windows 10</li>
<li data-list-item-id="e2555d7187b652741be0808a746c35b0d">Windows 10 Mobile</li>
<li data-list-item-id="e56ec4805e8df067888c621b15c1e8f9a">.NET 3.5</li>
<li data-list-item-id="e5f41f18252c6494e56c2a9fdfe1eb1ae">.NET 4.0 Client Profile</li>
<li data-list-item-id="e6dbbbaf70d8cd105466ed36680740b46">.NET 4.5 and above</li>
<li data-list-item-id="e7a855c696e794526c2e6e4227c49b1c9">.NET Standard 2.0</li>
</ul>
</div><div class="callout callout--info">
<p class="callout__title"><span class="wysiwyg-font-size-large"><strong>Older documentation</strong></span></p>
<p>To access the documentation for version 20.05 click <a href="https://support.count.ly/hc/en-us/articles/4403584269593">here.</a></p>
</div><p>In order to set up Countly SDK in your Windows app, follow these steps:</p><ol>
<li data-list-item-id="e3ec4a50d2610201fc794a2c819a6f3db">In Solution Explorer open context menu on <strong>References - Manage NuGet Packages</strong>.</li>
<li data-list-item-id="e8838bbd68ec602413a862d845b825c82">Select nuget.org in Package source.</li>
<li data-list-item-id="efa6bcb7dd5d18f588db9180c6a3db4fb">Type <strong>Countly</strong> in search box.</li>
<li data-list-item-id="eeebcf621a238156908e6659fcf86fb0f">Select Countly Analytics from results list and click Install button.</li>
</ol><p>The usage of the SDK requires a connection to the server. This connection usually is access to the internet.</p><p><span class="wysiwyg-font-size-large"><strong>SDK sample app</strong></span></p><p>The Countly github page for this SDK contains also sample projects. You should be able to download them to test the basic functionality of this SDK and make sure you are using it correct in case you encounter any problems in your application</p><p>The project page can be found <a href="https://github.com/Countly/countly-sdk-windows/">here</a></p><h1 class="anchor-heading" id="sdk-integration" tabindex="-1">SDK Integration</h1><h2 class="anchor-heading" id="minimal-setup">Minimal Setup</h2><p>Before you can use any Countly functionality, you need to call <code>Countly.Instance.Init</code> to initiate the SDK.</p><p>To that <code>Init</code> call, you need to pass a <code>CountlyConfig</code> object where you set up your relevant configuration.</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "http://YOUR_SERVER";
cc.appKey = "YOUR_APP_KEY";
cc.appVersion = "1.2.3";

//initiate the SDK with your preferences
Countly.Instance.Init(cc);</code></pre><p><strong>appKey - </strong>(Mandatory) The “App Key” for the app that you created on the Countly server. Example<strong>:</strong> 124qw3er5u678qwef88d6123456789qwertyui123.</p><p><strong>serverUrl -</strong> (Mandatory) The URL of the Countly server where you are going to post your requests. Example<strong>:</strong> <a href="https://us-try.count.ly/">https://try.count.ly/</a></p><p><strong>Note:</strong>The SDK targets multiple profiles. Therefore for some of them, there are feature differences. Either with additional function calls or with additional fields in the CountlyConfig object.</p><h3 class="anchor-heading" id="providing-the-application-key">Providing the application key</h3><p>Also called "appKey" as shorthand. The application key is used to identify for which application this information is tracked. You receive this value by creating a new application in your Countly dashboard and accessing it in its application management screen.</p><p><strong>Note: </strong>Ensure you are using the App Key (found under Management -&gt; Applications) and not the API Key. Entering the API Key will not work.</p><h3 class="anchor-heading" id="providing-the-server-url">Providing the server URL</h3><p>If you are using Countly Enterprise trial servers, use <code>https://try.count.ly</code>, <code>https://us-try.count.ly</code> or <code>https://asia-try.count.ly</code> It is basically the domain from which you are accessing your trial dashboard.</p><p>If you use both Countly Lite and Countly Enterprise, use your own domain name or IP address, such as <a href="https://example.com/">https://example.com</a> or <a href="https://ip/">https://IP</a> (if SSL has been set up).</p><h2 class="anchor-heading" id="enabling-logging">SDK logging / debug mode</h2><p>In order to make sure that requests to Countly are sent correctly, you need to enable logging using the following:</p><pre class="wysiwyg-code-block"><code class="language-auto csharp hljs">    Countly.IsLoggingEnabled = true;</code></pre><p>You can turn it on and off in any place of your code. This will print debug messages and give better insight into the inner workings of the SDK.</p><h2 class="anchor-heading" id="sdk-data-storage">SDK data storage</h2><p>Cached requests and other SDK relevant information is stored in files in a named folder. All platform targets except .net40 call that folder "countly", .net40 calls that folder "countly_data".</p><p>All platform targets except .net35 will use <a href="https://docs.microsoft.com/en-us/dotnet/standard/io/isolated-storage">IsolatedStorage</a> for that. .net35 will store that named folder in the same folder as the executable by default.</p><p>If there are permission limitations for your app targeting .net35, then there is a call where you can change the path for the named storage folder. You can change that by using this:</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">Countly.SetCustomDataPath("C:\path\to\new\folder\");</code></pre><h2 class="anchor-heading" id="sdk-notes" tabindex="-1">SDK notes</h2><h3 id="h_01HBJGGBT62YQHRXFWVZ20KE29">Additional info for Windows Store project setup</h3><div class="callout callout--danger">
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
}</code></pre><h3 id="h_01HBJGGBT77RFKG6YJM6GTF4BE">Additional info for UWP project setup</h3><p>It's possible to register a unhandled crash handler during SDK initialization. To do that, you need to provide a link to your application.</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">var cc = new CountlyConfig
{
  serverUrl = "SERVER_URL",
  appKey = "APP_KEY",
  appKey = "XXXXXXXXXXXXXXXXXXXXXXXXXXXX
  appVersion = "1.2.3",
  application = referenceToApplication //provide link to your application
};

await Countly.Instance.Init(cc);</code></pre><h1 class="anchor-heading" id="crash-reporting" tabindex="-1">Crash reporting</h1><h2 class="anchor-heading" id="automatic-crash-handling">Automatic crash handling</h2><p>Countly SDK has an ability to automatically collect crash reports which you can examine and resolve later on the server. This applies for Windows Store apps, on other platforms you should subscribe to unhandled exceptions handler manually. Exception details and device properties will be sent on next app launch.</p><h2 class="anchor-heading" id="handled-exceptions">Handled exceptions</h2><p>To log handled exceptions, which are not fatal, use <code>Countly.RecordException;</code> the method. You can provide custom properties for crash providing key/value object to store for this crash report and server will segment values for you for the same crash.</p><pre class="wysiwyg-code-block"><code class="language-auto">Dictionary&lt;string, string&gt; customInfo = new Dictionary&lt;string, string&gt;
{
{ "customData", "importantStuff" }
};

Countly.RecordException(ex.Message, ex.StackTrace, customInfo);</code></pre><h2 class="anchor-heading" id="crash-breadcrumbs">Crash breadcrumbs</h2><p>Throughout your app, you can leave crash breadcrumbs Mandatory that would describe previous steps that were taken in your app before the crash. After a crash happens, they will be sent together with the crash report.</p><p>The following command adds a crash breadcrumb:</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.AddBreadCrumb("breadcrumb");</code></pre><h1 id="h_01HBJGGBT7CE24T6W5GY0XAKZW">Events</h1><p>An <a href="http://resources.count.ly/docs/custom-events">event</a> is any type of action that you can send to a Countly instance, e.g., purchases, changed settings, view enabled, and so on, letting you get valuable information about your application.</p><div class="callout callout--warning">
<h2 class="anchor-heading" id="recording-events">Recording events</h2>
<p>Here is a quick way to record an event:</p>
<pre class="wysiwyg-code-block"><code class="language-auto csharp">Countly.RecordEvent("event-key");</code></pre>
<p>Based on the example below of an event recording a <strong>purchase</strong>, here is a quick summary of the information for each usage:</p>
</div><ul>
<li data-list-item-id="e4fb471fb07bf2532ab5000e84a19be79">Usage 1: how many times <strong>purchase</strong> event occured.</li>
<li data-list-item-id="e15a8611a557a77bd811ea474d3049322">Usage 2: how many times <strong>purchase</strong> event occured + the total amount of those purchases.</li>
<li data-list-item-id="ed6139eef9cba7de167ae26d1896c7b98">Usage 3: how many times <strong>purchase</strong> event occured + which countries and application versions those purchases were made from.</li>
<li data-list-item-id="e6cfc92bd712c8f1dd9fec863ea64c46e">Usage 4: how many times <strong>purchase</strong> event occured + the total amount both of which are also available segmented into countries and application versions.</li>
<li data-list-item-id="e1a58e9eff3e13ece5f1a66c6a332f42d">Usage 5: how many times <strong>purchase</strong> event occured + the total amount both of which are also available segmented into countries and application versions.</li>
</ul><p>First, add <code>using CountlySDK;</code> in the usings section</p><h2 id="h_01HBJGGBT7B7D4APHM5XV6FBX1">1. Event key and count</h2><pre class="wysiwyg-code-block"><code class="language-auto csharp">Countly.RecordEvent("purchase", 3);</code></pre><h2 id="h_01HBJGGBT7D5HEKBR54ZHN4J8F">2. Event key, count and sum</h2><pre class="wysiwyg-code-block"><code class="language-auto csharp">Countly.RecordEvent("purchase", 3, 0.99);</code></pre><h2 id="h_01HBJGGBT76MYZFAH7G8XAMXM7">3. Event key and count with segmentation(s)</h2><pre class="wysiwyg-code-block"><code class="language-auto csharp">Segmentation segmentation = new Segmentation();
segmentation.Add("country", "Germany");
segmentation.Add("app_version", "1.0");
Countly.RecordEvent("purchase", 3, segmentation);   

Countly.RecordEvent("purchase", 1, 0.99);
</code></pre><h2 id="h_01HBJGGBT7P3XV4CDGW128EJVP">4. Event key, count and sum with segmentation(s)</h2><pre class="wysiwyg-code-block"><code class="language-auto csharp">Segmentation segmentation = new Segmentation();
segmentation.Add("country", "Germany");
segmentation.Add("app_version", "1.0");
Countly.RecordEvent("purchase", 3, 2.97, segmentation);
</code></pre><h2 id="h_01HBJGGBT764BW47N138G0RRWD">5. Event key, count, sum, duration with segmentation(s)</h2><pre class="wysiwyg-code-block"><code class="language-auto csharp">Segmentation segmentation = new Segmentation();
segmentation.Add("country", "Germany");
segmentation.Add("app_version", "1.0");
Countly.RecordEvent("purchase", 3, 2.97, 122.45, segmentation);</code></pre><h1 id="h_01HBJGGBT7YS5KEQT9YZ80MMRZ">Sessions</h1><h2 id="h_01HBJGGBT7PAFG5NKA04B4QDG4">Manual sessions</h2><p>After you have initiated the SDK, call <code>Countly.Instance.SessionBegin()</code> when you want to start tracking the user session. Usually, that is called in the entry point of the app.</p><p>Call <code>Countly.Instance.SessionEnd()</code> before the app is closed to mark the end of the apps session.</p><p>The SDK will send an update request every 60 seconds, to track how long the session is.</p><p>That time is tracked using an internal timer. Some usage scenarios (like using the SDK in a console application) can prevent the timer from working. In those circumstances, you can manually call <code>Countly.Instance.SessionUpdate(elapsedTime)</code> to track the passage of time. You should still call it about every minute.</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">//start the user session
Countly.Instance.SessionBegin();
  
//end the user session
Countly.Instance.SessionEnd();

//update the session manually
int elapsedTime = 60;//elapsed time in seconds
Countly.Instance.SessionUpdate(elapsedTime);</code></pre><h1 id="h_01HBJGGBT7C095Y1BHMKH1XFN5">View tracking</h1><h2 class="anchor-heading" id="manual-view-recording">Manual view recording</h2><p>The SDK provides a call to record views in your application. More information about how to use them can be found <a href="https://resources.count.ly/docs/view-analytics">here</a>. You only need to provide the name for the view.</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">Countly.Instance.RecordView("Some View");</code></pre><h1 class="anchor-heading" id="device-id-management" tabindex="-1">Device ID management</h1><p>To link events, sessions, crashes, etc to a user, a deviceId is used. It is usually generated by the SDK. It is then saved locally and then reused on every init unless the developer supplies its own device Id.</p><p>Ideally, the same device Id would be generated on the same device when using the same generation method. This way it would be possible to track users on reinstalls.</p><h2 class="anchor-heading" id="device-id-generation">Device ID generation</h2><p>The SDK supports multiple ways for generating that ID, each with its pro's and cons and some limited to a specific compilation target:</p><ul>
<li data-list-item-id="e9c569b3927bedc888cb05cf90a402034">
<strong>cpuId</strong> - [net35, net40] (we recommend against using this) uses the OS-provided CPU id info to generate a hash that is used as an id. It should be possible to generate the same id on a reinstall if the CPU stays the same. On virtual machines and Windows 10 devices are not guaranteed to be unique and generate the same id and therefore device id conflicts</li>
<li data-list-item-id="e18e8157c6567712418df8addaed2a089">
<strong>multipleWindowsFields</strong> - [net35, net40] uses multiple OS-provided fields (CPU id, disk serial number, windows serial number, windows username, mac address) to generate a hash that would be used as the device Id. This method should regenerate the same id on a reinstall, provided those source fields do not change</li>
<li data-list-item-id="e0688ea21736d9e54cec999e613999cf9">
<strong>windowsGUID</strong> - [all platforms] generates a random GUID that will be used as a device id. Very high chance of being unique. Will generate a new id on a reinstall.</li>
<li data-list-item-id="ecd6dafc3f1558805d2e1a14a5b1a8f78">winHardwareToken - [windows 8 store apps] uses the hardware identification token provided by the OS to generate a hash that will be used as an id. Should be the same on a reinstall. Very high chance of being unique</li>
<li data-list-item-id="e0c377b6f44c1d5892c9850be6b9a80ce">
<strong>developerSupplied</strong> - The device Id was provided by the developer. Used in cases where developers want to use an id tied to their internal systems/servers.</li>
</ul><p>Device id and generation method can be provided during SDK init. Those values can also bet not set, then the default method for that target will be used.</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "http://YOUR_SERVER";
cc.appKey = "YOUR_APP_KEY";
cc.appVersion = "1.2.3";
cc.developerProvidedDeviceId = "use@email.com";

//initiate the SDK with your preferences
Countly.Instance.Init(cc);</code></pre><h2 class="anchor-heading" id="changing-device-id">Changing device ID</h2><p>It is possible to change the device Id after the app is initiated. It can be done with a server-side merge and without one. In both cases, the new id will be used on further app launches.</p><p>If it is done without a server-side merge, then the previous session will end and a new session will be started with the new id.</p><p>With a server-side merge, the events, session information and etc will be assigned to the new device id.</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">//changing without a server side merge
Countly.Instance.ChangeDeviceId("newId", false);
Countly.Instance.ChangeDeviceId("newIdAgain");

//changing with a server side merge
Countly.Instance.ChangeDeviceId("ThisIsUnique", true);</code></pre><h1 id="h_01HBJGGBT77MMGC0Q4N1WYZ2AM">User location</h1><p>While integrating this SDK into your application, you might want to track your user location. You could use this information to better know your app’s user base. There are 4 fields that can be provided:</p><ul>
<li data-list-item-id="e13a75660505f2a9fc88e32624f2cbad7">Country code (two-letter ISO standard).</li>
<li data-list-item-id="edaf260d2df3bcc97b9d1c022b304962d">City name (must be set together with the country code).</li>
<li data-list-item-id="e9f5fd4773496cb6d08704b3e53676715">Latitude and longitude values separated by a comma, e.g. "56.42345,123.45325".</li>
<li data-list-item-id="e7a094a79cd3fc25b97b24e279434d92e">Your user’s IP address.</li>
</ul><h2 class="anchor-heading" id="setting-location">Setting location</h2><p>After SDK initialization, you can set location info.</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">//set user location
String gpsLocation = "63.445821, 10.898868";
String ipAddress = "13.56.33.12";
String country_code = null;
String city = null;

Countly.Instance.SetLocation(gpsLocation, ipAddress, country_code, city);</code></pre><p>If there are fields you don't want to set, set them to null. If you want to reset a field, set it to an empty string.</p><p>If no location is provided, it will be approximated by using GeoIP.</p><h2 class="anchor-heading" id="disabling-location" tabindex="-1">Disabling location</h2><p>Users might want to opt-out of location tracking. To do so call:</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">//disable location tracking
Countly.Instance.DisableLocation();</code></pre><p>This will also erase all location info server side.</p><h1 id="h_01HBJGGBT7P9NJSNN3YGAC4ZGH">User Profiles</h1><div class="callout callout--info"><p>This feature is available with <a href="http://count.ly/enterprise-edition">Countly Enterprise</a> subscription. For information about User Profiles, review <a href="http://resources.count.ly/docs/user-profiles">this documentation</a>.</p></div><h2 class="anchor-heading" id="setting-predefined-values">Setting predefined values</h2><p>The SDK allows you to upload specific data related to a user to the Countly server. You may set the following predefined data for a particular user:</p><ul>
<li data-list-item-id="ea33872b025fc7c50b84810de05ea16ff">
<strong>Name</strong>: Full name of the user.</li>
<li data-list-item-id="eedced1696930ef9e485de6fa90da5997">
<strong>Username</strong>: Username of the user.</li>
<li data-list-item-id="e282089301714efb48ba0941c86a34843">
<strong>Email</strong>: Email address of the user.</li>
<li data-list-item-id="e5df44972bdcdc7fff3e32da43306f0b0">
<strong>Organization</strong>: Organization the user is working in.</li>
<li data-list-item-id="ec4dc7b063cf7c8f5af8a4ef0d59e1f6d">
<strong>Phone</strong>: Phone number.</li>
<li data-list-item-id="e0eae586a8e069ab42e67d0ea437a9092">
<strong>Picture</strong>: Web-based Url for the user’s profile.</li>
<li data-list-item-id="e82a9d90bed3d7c698b6f79155a3d23ab">
<strong>Gender</strong>: Gender of the user (use only single char like ‘M’ for Male and ‘F’ for Female).</li>
<li data-list-item-id="e31a9b51fd1727aea9e0fccd8f1287cd1">
<strong>BirthYear</strong>: Birth year of the user.</li>
</ul><p>You can save info about user tracking data is related to. Countly provides <code>Countly.UserDetails</code> an object that exposes user-related properties</p><p>Each time you change a property value, Countly syncs it with a server. If you set value as <code>null</code>, you will delete the property.</p><p>Example:</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.UserDetails.Name = "John";</code></pre><pre><br> </pre><pre class="wysiwyg-code-block"><code class="language-auto">Countly.UserDetails.Name = "null";</code></pre><h2 class="anchor-heading" id="setting-custom-values">Setting custom values</h2><p>The SDK gives you the flexibility to send only the custom data to Countly servers, even when you don’t want to send other user-related data. <br>You can provide custom properties for user using <code>Custom</code> object</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.UserDetails.Custom.Add("city", "london");</code></pre><h2 class="anchor-heading" id="h_01KS0FYGV9JYAJKX72E07KM049">Setting User picture</h2><p>Additionally, you can upload a picture of the user to the server. Accepted picture formats are .png, .gif and .jpeg and picture will be resized to maximal 150x150 dimensions.</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.UserDetails.UploadUserPicture(picture_stream);</code></pre><p><strong>Note</strong>: dots (.) and dollar signs ($) in key names will be stripped out.</p><h1 id="h_01HBJGGBT7VW0908YP7ATCW5V3">User consent</h1><p>If you want to comply with GDPR or similar privacy requirements, there is functionality to manage user consent to features.</p><h2 class="anchor-heading" id="setup-during-init">Setup during init</h2><p>By default the requirement for consent is disabled. To enable it, you have to do it with the CountlyConfig object by setting <code>consentRequired</code> to <code>true</code>.</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">//create the Countly init object
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "http://YOUR_SERVER";
cc.appKey = "YOUR_APP_KEY";

//enable consent
cc.consentRequired = true;

//initiate the SDK with your preferences
Countly.Instance.Init(cc);</code></pre><p>By default, no consent is given. That means that if no consent is enabled, Countly will not work and no network requests, related to features, will be sent. When the consent status of a feature is changed, that change will be sent to the Countly server.</p><p>Consent for features is not persistent and will have to be set every time while initializing countly. Therefore the storage and persistence of given consent fall on the SDK integrator.</p><p>Feature names in this SDK are stored as an enum called <code>ConsentFeatures</code>.</p><p>Features currently supported by this SDK are:</p><ul>
<li data-list-item-id="e70681f84bdda9adf671b807d2633b26a">sessions - tracking when, how often and how long users use your app</li>
<li data-list-item-id="e86ec72e9d421ff235a880e3eb7b114c2">events - allow sending events to the server</li>
<li data-list-item-id="e165bc1f178a4a43b82bba6cf0f97e89b">location - allow sending location information</li>
<li data-list-item-id="e8ebb63fcba731786f81d3c39d906806e">crashes - allow tracking crashes, exceptions, and errors</li>
<li data-list-item-id="eca40562bdeb9c00fad82b6ba7bb1918a">users - allow collecting/providing user information, including custom properties</li>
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
Countly.Instance.Init(cc);</code></pre><h2 class="anchor-heading" id="changing-consent">Changing consent</h2><p>Consent can also be changed at any other moment in the app after init:</p><pre class="wysiwyg-code-block"><code class="language-auto csharp">//preparing consent features
Dictionary&lt;ConsentFeatures, bool&gt; consent = new Dictionary&lt;ConsentFeatures, bool&gt;();
consent.Add(ConsentFeatures.Crashes, true);
consent.Add(ConsentFeatures.Events, false);
consent.Add(ConsentFeatures.Location, true);

//changing consent
Countly.Instance.SetConsent(consent);</code></pre><h1 class="anchor-heading" id="h_01HBJGGBT7TPGJ4V0SNZ3EMWGV" tabindex="-1">Other features</h1><h1 class="anchor-heading" id="faq" tabindex="-1">FAQ</h1><h2 class="anchor-heading" id="what-information-is-collected-by-the-sdk">What information is collected by the SDK</h2><p>The following description mentions data that is collected by SDK to perform their functions and implement the required features. Before any of it is sent to the server, it is stored locally.</p><p>* When sending any network requests to the server, the following things are sent in addition to the main data:<br>- Timestamp of when the request is created<br>- Current hour<br>- Current day of week<br>- Current timezone<br>- SDK version<br>- SDK name</p><p>* If sessions are used then it would record the session start time, end time, and duration</p><p>* If sessions are used then also device metrics are collected which contains:<br>- Screen resolution<br>- Screen density<br>- OS name<br>- OS version<br>- App version<br>- Locale identifier</p><p>* When events are recorded, the following information collected:<br>- Time of event<br>- Current hour<br>- Current day of week</p><p>* If crash tracking is enabled, it will collect the following information at the time of the crash:<br>- OS name<br>- OS version<br>- Device resolution<br>- App version<br>- Time of the crash<br>- Crash stack trace<br>- Error description<br>- Total RAM<br>- If there is a network connection<br> </p><p>Any other information like data in events, location, user profile information, or other manual requests depends on what the developer decides to provide and is not collected by the SDK itself.</p>