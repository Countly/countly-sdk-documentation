---
title: "React Native (Bridge) (20.04)"
id: 900003765726
url: https://support.countly.com/hc/en-us/articles/900003765726-React-Native-Bridge-20-04
section: "SDK Archive"
edited_at: 2026-05-19T16:00:54Z
---

<p>This documentation applies to the version 20.4.</p><div class="callout callout--info">
<p class="callout__title"><span class="wysiwyg-font-size-large"><strong>React Native Bridge is a successor to the React Native SDK</strong></span></p>
<p>The React Native SDK, which was developed earlier, will soon be end-of-life and will no longer be maintained. Please use this (bridge) SDK for a more complete and more tested version.</p>
</div><p><span style="font-weight: 400;">This is the Countly SDK for React Native applications. It features bridging, meaning it includes all the functionalities that Android and iOS SDKs provide rather than having those functionalities as React Native code.</span></p><h1 id="h_01HBEMBC0TYXRS2TC32JV7XXSX">Creating a new application</h1><p><span style="font-weight: 400;">In order to use the React Native SDK, please use the following commands to create a new React Native application.</span></p><pre class="wysiwyg-code-block"><code class="language-auto shell">npm install -g react-native-cli     # Install React Native
react-native init AwesomeProject    # Create a new project

cd AwesomeProject                   # Go to that directory
react-native run-android # OR       # Run the android project
react-native run-ios                # Run the iOS project

# New terminal
adb reverse tcp:8081 tcp:8081       # Link Android port
npm start                           # Run the build server</code></pre><h1 id="h_01HBEMBC0TEQHXBCCXEK0SGZQ0">Installing the Countly SDK</h1><p><span style="font-weight: 400;">Run the following snippet in the root directory of your React Native project to install the npm dependencies and link </span><strong>native libraries</strong><span style="font-weight: 400;">.</span></p><pre class="wysiwyg-code-block"><code class="language-auto"># Include the Countly Class in the file that you want to use.
npm install --save https://github.com/Countly/countly-sdk-react-native-bridge.git
# OR 
npm install --save countly-sdk-react-native-bridge@19.8.5

# Linking the library to your app

# react-native &lt; 0.60. For both Android and iOS
react-native link countly-sdk-react-native-bridge
cd node_modules/countly-sdk-react-native-bridge/ios/
pod install 
cd ../../../

# react-native &gt;= 0.60 for iOS (Android will autolink)
cd ios 
pod install
cd ..</code></pre><h1 id="h_01HBEMBC0T9GDK0B9NSCH2PN3E">Implementation</h1><p><span style="font-weight: 400;">We will need to call two methods (init and start) in order to set up our SDK. You may also like to specify other parameters at this step (i.e. whether logging will be used). These methods should only be called once during the app's lifecycle and should be done as early as possible. Your main App component's </span><code><span style="font-weight: 400;">componentDidMount</span></code><span style="font-weight: 400;">method may be a good place. </span></p><p><span style="font-weight: 400;">See the serverURL value in the code snippet below. If you are using Countly Enterprise trial servers, use </span><a href="https://try.count.ly" target="_self"><span style="font-weight: 400;">https://try.count.ly</span></a><span style="font-weight: 400;">,</span><span style="font-weight: 400;"> </span><a href="https://us-try.count.ly/"><span style="font-weight: 400;">https://us-try.count.ly</span></a><span style="font-weight: 400;"> or </span><a href="https://asia-try.count.ly./"><span style="font-weight: 400;">https://asia-try.count.ly.</span></a><span style="font-weight: 400;"> In other words, use the domain from which you are accessing your trial dashboard.</span></p><p><span style="font-weight: 400;">If you use both Countly Lite and Countly Enterprise, use your own domain name or IP address, such as </span><em><span style="font-weight: 400;">https://example.com</span></em><span style="font-weight: 400;"> or </span><em><span style="font-weight: 400;">https://IP</span></em><span style="font-weight: 400;"> (if SSL is setup).</span></p><pre class="wysiwyg-code-block"><code class="language-auto javascript">import Countly from 'countly-sdk-react-native-bridge';

// initialize
// modify serverURL to your own.  
var serverURL = "https://mycompany.count.ly";
var appKey = "f0b2ac6919f718a13821575db28c0e2971e05ec5";
var deviceId = null; // or use some string that identifies current app user
Countly.init(serverURL, appKey, deviceId);

// configure other Countly parameters if needed
Countly.enableParameterTamperingProtection("salt");
Countly.enableLogging();
...

// start session tracking
Countly.start(); 
</code></pre><p><span style="font-weight: 400;">After init and start have been called once, you may use the commands in the rest of this document to send additional data and metrics to your server. </span></p><h1 id="h_01HBEMBC0T1KZWN2HBY5TTFFQR">User Location</h1><p>Countly allows you to send GeoLocation-based push notifications to your users. By default, the Countly Server uses the GeoIP database to deduce a user's location. However, if your app has a better way of detecting location, you may send this information to the Countly Server by using the <code>setLocationInit</code> or<code>setLocation</code> method.</p><div class="callout callout--info">
<p class="callout__title"><span class="wysiwyg-font-size-large"><strong>Minimum Countly SDK Version</strong></span></p>
<p><code>setLocationInit</code> feature is only supported by the minimum SDK version 20.04.7.</p>
</div><p>Recommended using <code>setLocationInit</code> method before initialization to sent location. This include:</p><ul>
<li data-list-item-id="e4c2233f6acd5e310564a83e2e3d7e801">
<code>countryCode</code> a string in ISO 3166-1 alpha-2 format country code</li>
<li data-list-item-id="e3cf5403741337059c357f2ee2008fbc2">
<code>city</code> a string specifying city name</li>
<li data-list-item-id="e8f3e8256cf90ec642a18f91f5a669889">
<code>location</code> a string comma separated latitude and longitude</li>
<li data-list-item-id="eef1b077ea70c6ce27b1a7f5b35cc083c">
<code>IP</code> a string specifying an IP address in IPv4 or IPv6 format</li>
</ul><div><pre class="wysiwyg-code-block"><code class="language-auto">var countryCode = "us"; 
var city = "Houston"; 
var latitude = "29.634933"; 
var longitude = "-95.220255"; 
var ipAddress = "103.238.105.167"; 

Countly.setLocationInit(countryCode, city, latitude + "," + longitude, ipAddress);</code></pre></div><p><span style="font-weight: 400;">GeoLocation info recording methods may also be called at any time after the Countly SDK has started.</span><br><span style="font-weight: 400;">Use this </span><code><span style="font-weight: 400;">setLocation</span></code><span style="font-weight: 400;"> method </span><span style="font-weight: 400;"></span></p><div><pre class="wysiwyg-code-block"><code class="language-auto">var countryCode = "us"; 
var city = "Houston"; 
var latitude = "29.634933"; 
var longitude = "-95.220255"; 
var ipAddress = "103.238.105.167"; 

Countly.setLocation(countryCode, city, latitude + "," + longitude, ipAddress);</code></pre></div><p><span style="font-weight: 400;">The following will erase any cached location data from the device and stop further location tracking.</span></p><p><span style="font-weight: 400;">If, after disabling location, the </span><code><span style="font-weight: 400;">setLocation</span></code><span style="font-weight: 400;">is called with any non-null value, tracking will resume.</span></p><pre class="wysiwyg-code-block"><code class="language-auto javascript">//disable location tracking
Countly.disableLocation();</code></pre><h1 id="h_01HBEMBC0VSVQY233S0W94MV8P">Custom events</h1><p><span style="font-weight: 400;">You will find a quick summary on how to use custom events recording methods and what information they provide located below. For more information about how custom events and segmentations work, </span><a href="http://resources.count.ly/docs/custom-events"><span style="font-weight: 400;">review this guide</span></a><span style="font-weight: 400;"> first.</span></p><p><span style="font-weight: 400;">Note that all data passed to the Countly instance via the SDK or API should be in UTF-8.</span></p><pre class="wysiwyg-code-block"><code class="language-auto javascript">// Example for sending basic custom event
var event = {"eventName":"basic_event","eventCount":1};
Countly.sendEvent(event);

// Example for event with sum
var event = {"eventName":"Event With Sum","eventCount":1,"eventSum":"0.99"};
Countly.sendEvent(event);

// Example for event with segment
var event = {"eventName":"Event With Segment","eventCount":1};
event.segments = {"Country" : "Germany", "Age" : "28"};
Countly.sendEvent(event);

// Example for event with segment and sum
var event = {"eventName":"Event With Sum And Segment","eventCount":1,"eventSum":"0.99"};
event.segments = {"Country" : "Germany", "Age" : "28"};
Countly.sendEvent(event);

// Timed events
// Basic timed event
Countly.startEvent("timedEvent");
Countly.endEvent("timedEvent");

// Timed event with a sum
Countly.startEvent("timedEvent");
var event = {
  "eventName": "timedEvent",
  "eventSum": "0.99"
};
Countly.endEvent(event);

// Timed event with segment
Countly.startEvent("timedEvent");
var event = {
  "eventName": "timedEvent"
};
event.segments = {
  "Country": "Germany",
  "Age": "28"
};
Countly.endEvent(event);

// Timed event with segment, sum and count
Countly.startEvent("timedEvent");
var event = {
  "eventName": "timedEvent",
  "eventCount": 1,
  "eventSum": "0.99"
};
event.segments = {
  "Country": "Germany",
  "Age": "28"
};
Countly.endEvent(event);
</code></pre><h1 id="h_01HBEMBC0VP3F9BGTZ50K3FTJF">User Profiles</h1><p><span style="font-weight: 400;">If you have any details about the user/visitor, you may provide Countly with that information. This will allow you to track each specific user on the "User Profiles" tab, which is available with Countly Enterprise.</span></p><p><span style="font-weight: 400;">In order to set a user profile, use the code snippet below. After you send a user’s data, it may be viewed under Dashboard &gt; User Profiles.</span></p><pre class="wysiwyg-code-block"><code class="language-auto javascript">// Example for setting user data
var options = {};
options.name = "Nicola Tesla";
options.username = "nicola";
options.email = "info@nicola.tesla";
options.organization = "Trust Electric Ltd";
options.phone = "+90 822 140 2546";
options.picture = "http://www.trust.electric/images/people/nicola.png";
options.picturePath = "";
options.gender = "M";
options.byear = 1919;
Countly.setUserData(options);</code></pre><p><span style="font-weight: 400;">Countly also supports custom user properties where you can attach custom data for each user. In order to set or modify a user's data (e.g., increment, multiply, etc.), the following code sample may be used.</span></p><pre class="wysiwyg-code-block"><code class="language-auto javascript">// examples for custom user properties
Countly.userData.setProperty("keyName", "keyValue"); //set custom property
Countly.userData.setOnce("keyName", 200); //set custom property only if property does not exist
Countly.userData.increment("keyName"); //increment value in key by one
Countly.userData.incrementBy("keyName", 10); //increment value in key by provided value
Countly.userData.multiply("keyName", 20); //multiply value in key by provided value
Countly.userData.saveMax("keyName", 100); //save max value between current and provided
Countly.userData.saveMin("keyName", 50); //save min value between current and provided
Countly.userData.setOnce("setOnce", 200);//insert value to array of unique values
Countly.userData.pushUniqueValue("type", "morning");//insert value to array of unique values
Countly.userData.pushValue("type", "morning");//insert value to array which can have duplicates
Countly.userData.pullValue("type", "morning");//remove value from array</code></pre><h1 id="h_01HBEMBC0VS7YV1KWF4509MRA8">Crash reporting</h1><p><span style="font-weight: 400;">With this feature, the Countly SDK will generate a crash report if your application crashes due to an exception and send it to the Countly server for further inspection.</span></p><p><span style="font-weight: 400;">If a crash report cannot be delivered to the server (e.g., no internet connection, unavailable server), then the SDK stores the crash report locally in order to try again at a later time.</span></p><p><span style="font-weight: 400;">You will need to call the following method before calling init in order to activate automatic crash reporting.</span></p><pre class="wysiwyg-code-block"><code class="language-auto javascript">// Using countly crash reports
Countly.enableCrashReporting();
Countly.init(...);</code></pre><p><span style="font-weight: 400;">You may also add breadcrumb crash logs to your crash report using </span><code class="javascript"><span style="font-weight: 400;">addCrashLog</span></code><span style="font-weight: 400;"> and catch and send exceptions manually yourself using </span><code class="javascript"><span style="font-weight: 400;">logException</span></code><span style="font-weight: 400;">. Please review the example code below:</span></p><pre class="wysiwyg-code-block"><code class="language-auto javascript">Countly.addCrashLog("User Performed Step A");
setTimeout(() =&gt; { Countly.addCrashLog("User Performed Step B");}, 1000);
setTimeout(() =&gt; { Countly.addCrashLog("User Performed Step C");}, 1500);
setTimeout(() =&gt; {
   try {
     var a = {};
     var x = a.b.c; // this will throw an error.
   } catch (exc) {   
     var stack = exc.stack.toString();
     const customSegments = {"external_lib_version": "4.2.7", "theme": "dark"};
     const nonfatal = true;
     Countly.logException(stack, nonfatal, customSegments);
   }
},2000);
</code></pre><p><code class="javascript"><span style="font-weight: 400;">logException</span></code><span style="font-weight: 400;">takes a string for the stack trace, a boolean flag indicating if the crash is considered fatal or not, and a segments dictionary to add additional data to your crash report.</span></p><h1 id="h_01HBEMBC0V2HJ0EG4B59BW47JD">View tracking</h1><p><span style="font-weight: 400;">You may manually add your own views in your application, and each view will be visible under </span><code><span style="font-weight: 400;">Analytics &gt; Views</span></code><span style="font-weight: 400;">. Below you may see two examples of sending a view using the </span><code><span style="font-weight: 400;">Countly.recordview</span></code><span style="font-weight: 400;"> function.</span></p><pre class="wysiwyg-code-block"><code class="language-auto javascript">// record a view on your application
Countly.recordView("My Home Page");
Countly.recordView("Profile Page");</code></pre><p><span style="font-weight: 400;">While tracking views, you may want to add custom segmentation to them.</span></p><pre class="wysiwyg-code-block"><code class="language-auto">// record view with segments
Countly.recordView("View with Segment", {"version": "1.0", "_facebook_version": "0.0.1"})</code></pre><h1 id="h_01HBEMBC0VED9Q5HSYP3SCP7PW">Application Performance Monitoring</h1><div class="callout callout--info">
<p class="callout__title"><span class="wysiwyg-font-size-large"><strong>Minimum Countly SDK Version</strong></span></p>
<p>This feature is only supported by the minimum SDK version 20.04.7.</p>
</div><p>Performance Monitoring feature allows you to analyze your application's performance on various aspects. For more details please see <a href="https://support.count.ly/hc/en-us/articles/900000819806-Performance-monitoring" target="_self">Performance Monitoring documentation</a>.</p><p>Here is how you can utilize Performance Monitoring feature in your apps:</p><p>First, you need to enable Performance Monitoring feature::</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.enableApm(); // Enable APM features.</code></pre><p>With this, Countly SDK will start measuring some performance traces automatically. Those include app foreground time, app background time. Additionally, custom traces and network traces can be manually recorded.</p><h2 id="h_01HBEMBC0V52QYW0MGMABV2BP1">Custom trace</h2><p><span class="Apple-converted-space">You may also measure any operation you want and record it using custom traces. First, you need to start a trace by using the </span><code class="objectivec"><span class="Apple-converted-space">startTrace(traceKey)</span></code><span class="Apple-converted-space"> method:</span></p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.startTrace(traceKey);</code></pre><p>Then you may end it using the <code class="objectivec"><span class="Apple-converted-space">endTrace(traceKey, customMetric)</span></code><span class="Apple-converted-space">method, optionally passing any metrics as key-value pairs:</span></p><pre class="wysiwyg-code-block"><code class="language-auto">String traceKey = "Trace Key";
Map&lt;String, int&gt; customMetric = {
  "ABC": 1233,
  "C44C": 1337
};
Countly.endTrace(traceKey, customMetric);</code></pre><p>The duration of the custom trace will be automatically calculated on ending. Trace names should be non-zero length valid strings. Trying to start a custom trace with the already started name will have no effect. Trying to end a custom trace with already ended (or not yet started) name will have no effect.</p><p>You may also cancel any custom trace you started, using <code class="objectivec"><span class="Apple-converted-space">cancelTrace(traceKey)</span></code><span class="Apple-converted-space">method:</span></p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.cancelTrace(traceKey);</code></pre><p>Additionally, if you need you may cancel all custom traces you started, using <code class="objectivec"><span class="Apple-converted-space">clearAllTraces()</span></code><span class="Apple-converted-space">method:</span></p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.clearAllTraces(traceKey);</code></pre><h2 id="h_01HBEMBC0VQ9VSDDM5Q2MM36F7">Network trace</h2><p>You may record manual network traces using the<code>recordNetworkTrace(networkTraceKey, responseCode, requestPayloadSize, responsePayloadSize, startTime, endTime)</code> method.</p><p>A network trace is a collection of measured information about a network request.<br>When a network request is completed, a network trace can be recorded manually to be analyzed in the Performance Monitoring feature later with the following parameters: </p><p>- <code>networkTraceKey</code>: A non-zero length valid string<br>- <code>responseCode</code>: HTTP status code of the received response<br>- <code>requestPayloadSize</code>: Size of the request's payload in bytes<br>- <code>responsePayloadSize</code>: Size of the received response's payload in bytes<br>- <code>startTime</code>: UNIX time stamp in milliseconds for the starting time of the request<br>- <code>endTime</code>: UNIX time stamp in milliseconds for the ending time of the request</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.recordNetworkTrace(networkTraceKey, responseCode, requestPayloadSize, responsePayloadSize, startTime, endTime);</code></pre><h1 id="h_01HBEMBC0VY01FY5QZGRQFT7YC">Remote Config</h1><p><span style="font-weight: 400;">Remote config allows you to modify how your app functions or looks by requesting key-value pairs from your Countly server. The returned values may be modified based on the user profile. For more details, please review this </span><a href="https://resources.count.ly/docs/remote-config"> <span style="font-weight: 400;">Remote Config documentation</span></a><span style="font-weight: 400;">.</span></p><pre class="wysiwyg-code-block"><code class="language-auto javascript">// remoteConfigUpdate will update all remote config values
Countly.remoteConfigUpdate(function(data){ 
	console.log(data);
});

// updateRemoteConfigForKeysOnly will update only those values which keyname are pass in array
Countly.updateRemoteConfigForKeysOnly(["test1"],function(data){
	console.log(data);
});

// updateRemoteConfigExceptKeys will update only values except which keyname are pass in array
Countly.updateRemoteConfigExceptKeys(["test1"],function(data){
	console.log(data);
});
      
// getRemoteConfigValueForKey will fetch remote config values for keyname sent
Countly.getRemoteConfigValueForKey("test1",function(data){
	console.log(data);
});</code></pre><h1 id="h_01HBEMBC0VTECBDKJYRM245DVZ">Clearing Stored Remote Config values</h1><p><span style="font-weight: 400;">At some point, you might want to erase all the values downloaded from the server. To do so, you will need to call the following function:</span></p><pre class="wysiwyg-code-block"><code class="language-auto javascript">Countly.remoteConfigClearValues();
</code></pre><h1 id="h_01HBEMBC0V8F47T9A1S49T139T">User Consent management</h1><p><span style="font-weight: 400;">In an effort to be compliant with GDPR and other data privacy regulations, Countly provides ways to toggle different Countly tracking features on/off depending on a user's given consent. To learn more about how Countly manages this issue and what capabilities we provide to our customers, please visit our guide on the </span><a href="https://resources.count.ly/docs/compliance-hub"><span style="font-weight: 400;">Compliance Hub plugin</span></a><span style="font-weight: 400;">.</span><br> </p><p>Currently, available features with consent control are as follows:</p><ul>
<li data-list-item-id="e79c2e6702f250671df19a4c52a8f87d9">sessions - tracking when, how often and how long users use your app</li>
<li data-list-item-id="eac83e2af6dc02ad570c1a083f1eaf88a">events - allow sending custom events to the server</li>
<li data-list-item-id="ecd820b480816f6c127b21ba611523dd4">views - allow tracking which views user visits</li>
<li data-list-item-id="e95eefd46e7e9043c3caa69a0e8332c05">location - allow sending location information</li>
<li data-list-item-id="e6be01da77acd101e26b9584b0351aaeb">crashes - allow tracking crashes, exceptions and errors</li>
<li data-list-item-id="e8fb8335ccab5dbba8d56c8f5d7426abd">attribution - allow tracking from which campaign did user come</li>
<li data-list-item-id="e8e36ffd0b49d90ae0df1d12e4f6b2f48">users - allow collecting/providing user information, including custom properties</li>
<li data-list-item-id="e71cccab0c7cb7b9bb7c6930436edc645">push - allow push notifications</li>
<li data-list-item-id="efdcda04227c8c1dbb27034a058215660">star-rating - allow sending their rating and feedback</li>
<li data-list-item-id="e5bb903fc4b5d4913e0634c9ba94e0088">apm - allow application performance monitoring</li>
</ul><p><span style="font-weight: 400;">Since the React Native Bridge SDK employs our IOS and Android SDKs, you may also be interested in reviewing their relevant documentation on this topic (</span><a href="https://resources.count.ly/docs/countly-sdk-for-ios-and-os-x#section-consents"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;"> and </span><a href="https://resources.count.ly/docs/countly-sdk-for-android#section-user-consent-management"><span style="font-weight: 400;">here, </span></a><span style="font-weight: 400;">respectively).</span></p><p><span style="font-weight: 400;">Next we will go over the methods that are available in this SDK.</span></p><figure class="wysiwyg-table wysiwyg-table-align-left"><table>
<thead><tr>
<th>Method</th>
<th>Parameters / Examples</th>
<th>Description</th>
</tr></thead>
<tbody>
<tr>
<td><code>setRequiresConsent</code></td>
<td>boolean</td>
<td>
<span style="font-weight: 400;">The requirement for checking consent is disabled by default. To enable it, you will have to call </span><code><span style="font-weight: 400;">setRequiresConsent</span></code><span style="font-weight: 400;">with </span><code><span style="font-weight: 400;">true</span></code><span style="font-weight: 400;">before initializing Countly. You may also pass a consent flag as true/false when you call the </span><code><span style="font-weight: 400;">Countly.init</span></code><span style="font-weight: 400;">.</span>
</td>
</tr>
<tr>
<td><code>giveConsentInit</code></td>
<td>string array of strings</td>
<td>
<span style="font-weight: 400;">To add consent for a single feature (string parameter) or a subset of features (array of strings parameter). Use this method for giving consent before </span><span style="font-weight: 400;">initializing.</span><br><br><span style="font-weight: 400;"><strong>This feature is only supported by the minimum SDK version 20.04.7.</strong></span><br> </td>
</tr>
<tr>
<td><code>giveConsent</code></td>
<td>string array of strings</td>
<td>
<span style="font-weight: 400;">To add consent for a single feature (string parameter) or a subset of features (array of strings parameter). Use this method if want to give consent after </span><span style="font-weight: 400;">initializing.</span> </td>
</tr>
<tr>
<td><code>removeConsent</code></td>
<td>string array of strings</td>
<td><span style="font-weight: 400;">To remove consent for a single feature (string parameter) or a subset of features (array of strings parameter).</span></td>
</tr>
<tr>
<td><code>giveAllConsent</code></td>
<td>none</td>
<td>To give consent for all available features.</td>
</tr>
<tr>
<td><code>removeAllConsent</code></td>
<td>none</td>
<td>To remove consent for all available features.</td>
</tr>
</tbody>
</table></figure><pre class="wysiwyg-code-block"><code class="language-auto javascript">// Usage examples

Countly.setRequiresConsent(true);

// for a single feature
Countly.giveConsentInit("events");
Countly.giveConsent("events");
Countly.removeConsent("events");

// for a subset of features
Countly.giveConsentInit(["events", "views", "star-rating", "crashes"]);
Countly.giveConsent(["events", "views", "star-rating", "crashes"]);
Countly.removeConsent(["events", "views", "star-rating", "crashes"]);

// for all available features
Countly.giveAllConsent();
Countly.removeAllConsent();</code></pre><p><span style="font-weight: 400;">The string values corresponding to the features that will be used in the </span><code><span style="font-weight: 400;">giveConsent</span></code><span style="font-weight: 400;"> or </span><code><span style="font-weight: 400;">removeConsent</span></code><span style="font-weight: 400;">methods may be found </span><a href="https://resources.count.ly/docs/sdk-development-guide#section-exposing-available-features-for-consent"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;">. In addition, please review our platform SDK documents if the feature is applicable or not for that platform.</span></p><h1 id="h_01HBEMBC0V5H1C0BF44417G7PW">Device ID</h1><p><span style="font-weight: 400;">When the SDK is initialized for the first time and no device ID is provided, a device ID will be generated by SDK.</span><span style="font-weight: 400;"></span></p><p><span style="font-weight: 400;">For iOS: the device ID generated by SDK is the Identifier For Vendor (IDFV)</span><br><span style="font-weight: 400;">For Android:  the device ID generated by SDK is the OpenUDID or Google Advertising ID</span></p><p><span style="font-weight: 400;">You may provide your own custom device ID when initializing the SDK</span></p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.init(SERVER_URL, APP_KEY, DEVICE_ID)</code></pre><h2 id="h_01HBEMBC0VC9ZQYBGX6GFZKSR6">Changing the Device ID<span style="font-weight: 400;"></span>
</h2><p><span style="font-weight: 400;">You may configure/change the device ID anytime using:</span><br> </p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.changeDeviceId(DEVICE_ID, ON_SERVER);</code></pre><p>You may either allow the device to be counted as a new device or merge existing data on the server. If the<code>onServer</code> bool is set to <code>true</code>, the old device ID on the server will be replaced with the new one, and data associated with the old device ID will be merged automatically.<br>Otherwise, if <code>onServer</code> bool is set to <code>false</code>, the device will be counted as a new device on the server.<br> </p><h2 class="anchor-heading" id="temporary-device-id">Temporary Device ID</h2><p>You may use a temporary device ID mode for keeping all requests on hold until the real device ID is set later. </p><p>You can enable temporary device ID <span style="font-weight: 400;">when initializing the SDK:</span></p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.init(SERVER_URL, APP_KEY, "TemporaryDeviceID")</code></pre><p>To enable a temporary device ID after init, you would call:</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.changeDeviceId("TemporaryDeviceID", ON_SERVER);</code></pre><p> <strong>Note:</strong> When passing <code>TemporaryDeviceID</code> for <code>deviceID</code> parameter, argument for <code>onServer</code>parameter does not matter.</p><p>As long as the device ID value is <code>TemporaryDeviceID</code>, the SDK will be in temporary device ID mode and all requests will be on hold, but they will be persistently stored.</p><p>When in temporary device ID mode, method calls for presenting feedback widgets and updating remote config will be ignored.</p><p>Later, when the real device ID is set using <code>Countly.changeDeviceId(DEVICE_ID, ON_SERVER);</code> method, all requests which have been kept on hold until that point will start with the real device ID</p><h1 id="h_01HBEMBC0WQNSY95Y6FDB8ZZXC">Enabling/disabling logging</h1><p><span style="font-weight: 400;">If logging is enabled, our SDK will then print out debug messages regarding its internal state and problems encountered. Logging is disabled by default. Enabling it during development is also advised. Enabling it before init is recommended so you may see the initialization process logs.</span></p><pre class="wysiwyg-code-block"><code class="language-auto javascript">Countly.enableLogging();
 Countly.init(...);
 ...
 // to disable it again later 
 Countly.disableLogging();


</code></pre><h1 id="h_01HBEMBC0WAZNYGJ247N2B1FW6">Forcing HTTP POST</h1><p><span style="font-weight: 400;">If the data sent to the server is short enough, the SDK will use HTTP GET requests. In the event you would like an override so that HTTP POST may be used in all cases, call the "setHttpPostForced" function after you have called "init". You may use the same function later in the app’s life cycle to disable the override. This function has to be called every time the app starts.</span></p><pre class="wysiwyg-code-block"><code class="language-auto javascript">  
// enabling the override
Countly.setHttpPostForced(true);
  
// disabling the override
Countly.setHttpPostForced(false);</code></pre><h1 id="h_01HBEMBC0WSE1263E650E1BSX2">Checking if init has been called</h1><p><span style="font-weight: 400;">You may use the following function in the event you would like to check if init has been called:</span></p><pre class="wysiwyg-code-block"><code class="language-auto javascript">Countly.isInitialized().then(result =&gt; console.log(result)); // true or false
</code></pre><h1 id="h_01HBEMBC0WJ0Q99JGPH2G71QF9">Checking if onStart has been called</h1><p><span style="font-weight: 400;">For some Android applications there might be a use case where the developer would like to check if the Countly SDK onStart function has been called. To do so, they may use the following call:</span></p><pre class="wysiwyg-code-block"><code class="language-auto javascript">Countly.hasBeenCalledOnStart().then(result =&gt; console.log(result)); // true or false </code></pre><h1 id="h_01HBEMBC0WY03N0JZ31KRPAR22">Rich Push Notifications</h1><p><span style="font-weight: 400;">Please first check our </span><a href="https://resources.count.ly/docs/countly-push-guide"><span style="font-weight: 400;">Push Notifications Guide</span></a><span style="font-weight: 400;"> to see how you can use this feature. Since Android and IOS handles notifications differently (from how you can send them externally to how they are handled in native code), we need to provide different instructions for these two platforms.</span></p><h1 id="h_01HBEMBC0WN4G6CG1JWWZRSE77">Android Setup and Usage of Push Notifications</h1><p>The following setup code is required starting from version 20.4.5. </p><ol>
<li data-list-item-id="ee7eb841a79358e69fd3ce926cd0c6631">First thing you need to do is a FCM id and a google-services.json file. You would input that FCM id into your apps configuration in your countly dashboard. You also need to copy your google-services.json file to your android apps directory, which most likely is in "./android/app".</li>
<li data-list-item-id="e43bb0dab9b53a3c5587a058172ba50f2">You need to add firebase dependencies to your android apps gradle file, which most likely is located in "./android/app/build.gradle", so start by opening that file.</li>
<li data-list-item-id="e97b080dac51e4af5c3078bf92b4003b1">Inside the dependency section add  the "firebase-messaging" dependency with a call similar to "implementation 'com.google.firebase:firebase-messaging:20.1.7'"</li>
<li data-list-item-id="e59ec390da82b28db5d9b3570dc4ba7c9">At the bottom of your gradle file add this line "apply plugin: 'com.google.gms.google-services'"</li>
<li data-list-item-id="e69f3bb2442cc7271eec7bbd55bdead68">Open you android projects gradle file, which most likely is located in "./android/build.gradle"</li>
<li data-list-item-id="e97d72ddb3c5e3173fbdc25a313f99e53">Add the following call in the dependency section "classpath 'com.google.gms:google-services:3.2.0'"</li>
</ol><h1 id="h_01HBEMBC0WBN59SWJ144R5E9XS">JS Push Method Implementation</h1><p>First, when setting up push for the React Native SDK, you would first select the push token mode. This would allow you to choose either test or production modes, push token mode should be set before init.</p><pre class="wysiwyg-code-block"><code class="language-auto">// Important call this method before init method
Countly.pushTokenType(Countly.messagingMode.DEVELOPMENT, "Channel Name", "Channel Description");
// Countly.messagingMode.DEVELOPMENT
// Countly.messagingMode.PRODUCTION
// Countly.messagingMode.ADHOC</code></pre><p>When you are finally ready to initialise Countly push, you would call Countly.askForNotificationPermission(), this function should be call after init.</p><pre class="wysiwyg-code-block"><code class="language-auto">// Call this method any time.
Countly.askForNotificationPermission();
// This method will ask for permission, 
// and send push token to countly server.</code></pre><p>React Native JS code to receive notification data. Call anywhere or event before init.</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.registerForNotification(function(theNotification){
console.log(JSON.stringify(theNotification));
});</code></pre><h1 id="h_01HBEMBC0WERJDW5FT2S4ZXPFW">iOS Push Notification Documentation</h1><p class="has-line-data" data-line-start="2" data-line-end="3">Note: This documentation assumes, that you have created the necessary certificate and you have proper app bundle id.</p><p class="has-line-data" data-line-start="4" data-line-end="5">STEP 1: Make sure you have proper app bundle id and team selected.</p><p class="has-line-data" data-line-start="6" data-line-end="12">STEP 2: Add Capabilities<br>             1. Push Notification<br>             2. Background Mode - Remote Notifications<br>             Go into your AwesomeProject/ios dir and open AwesomeProject.xcworkspace workspace.              Select the top project “AwesomeProject” and select the “Signing &amp; Capabilities” tab. Add 2 new Capabilities using “+” button:<br>             Background Mode capability and tick Remote Notifications.<br>             Push Notifications capability</p><h1 id="h_01HBEMBC0W75NNF555HVNFKXT9"><img src="https://support.countly.com/hc/article_attachments/23482524850329" alt="Screenshot_2020-05-05_at_1.43.11_PM.png"></h1><p class="has-line-data" data-line-start="13" data-line-end="14"><img src="https://support.countly.com/hc/article_attachments/23482524850841" alt="Screenshot_2020-05-05_at_1.43.21_PM.png"></p><p class="has-line-data" data-line-start="13" data-line-end="14"><img src="https://support.countly.com/hc/article_attachments/23482524854681" alt="Screenshot_2020-05-05_at_1.43.36_PM.png"></p><p class="has-line-data" data-line-start="13" data-line-end="14"><img src="https://support.countly.com/hc/article_attachments/23482524855321" alt="Screenshot_2020-05-05_at_1.43.49_PM.png"></p><p>STEP 3: Place below code in there respective files.</p><p>### AppDelegate.m</p><p>Add header file<br>`#import "CountlyReactNative.h"`<br>`#import &lt;UserNotifications/UserNotifications.h&gt;`</p><p><br>Before `@end` add these methods:</p><pre class="wysiwyg-code-block"><code class="language-auto">  -(void)userNotificationCenter:(UNUserNotificationCenter *)center didReceiveNotificationResponse:(UNNotificationResponse
  *)response withCompletionHandler:(void (^)(void))completionHandler{

     NSLog(@"didReceiveNotificationResponse");

     NSDictionary *notification = response.notification.request.content.userInfo;

     [CountlyReactNative onNotification: notification];

     completionHandler();

  }
  
  //Called when a notification is delivered to a foreground app.

  -(void)userNotificationCenter:(UNUserNotificationCenter *)center willPresentNotification:(UNNotification
  *)notification withCompletionHandler:(void (^)(UNNotificationPresentationOptions
  options))completionHandler

  {

      NSLog(@"didReceiveNotificationResponse");

     NSDictionary *userInfo = notification.request.content.userInfo;

     [CountlyReactNative onNotification: userInfo];

     completionHandler(UNAuthorizationOptionSound | UNAuthorizationOptionAlert
  | UNAuthorizationOptionBadge);

  }
</code></pre><h1 id="h_01HBEMBC0WXEXXV0N4QCVMZ1RD">Rich Push Notification</h1><p class="has-line-data" data-line-start="61" data-line-end="71">STEP 1: Creating Notification Service Extension<br>             Editor -&gt; Add Target -&gt;<br>             Make sure <code>ios</code> is selected<br>             Make sure <code>Notification Service Extension</code> is selected<br>             Click <code>Next</code><br>             Enter Product Name e.g. <code>CountlyNSE</code><br>             Language <code>Objective-C</code><br>             Click <code>Finish</code><br>             It will ask for a modal / popup <code>Activate “CountlyNSE” scheme?</code><br>             Choose <code>Cancel</code></p><p class="has-line-data" data-line-start="72" data-line-end="81"><img src="https://support.countly.com/hc/article_attachments/23482524856089" alt="b0b0f12-f62249f-screen-1.png"></p><p class="has-line-data" data-line-start="72" data-line-end="81"><img src="https://support.countly.com/hc/article_attachments/23482496946073" alt="04c2353-17d2fec-screen-2.png"></p><p class="has-line-data" data-line-start="72" data-line-end="81">STEP 2: Adding Compile Source<br>              Under <code>TARGETS</code> select <code>CountlyNSE</code><br>             Select <code>Build Phases</code><br>             Expand <code>Compile Sources</code><br>             Drag and Drop <code>CountlyNotificationService.h</code> and <code>CountlyNotificationService.m</code> file<br>             Note: Make sure you have checked "Copy if necessary"<br>             Note: You may also find this file in <code>Xcode</code> under <code>Pods(Project) -&gt; Pods(Folder) -&gt; Countly</code><br>             Note: You may also find this file in <code>Finder</code> under <code>AwesomeProject/ios/Pods/Countly</code><br>             Note: You may also find this file in <code>Xcode</code> under <code>AwesomeProject(Project) -&gt; Libraries(Folder) -&gt; countly-sdk-react-native-bridge(Project)-&gt;src(Folder)</code><br>             Note: You may also find this file in <code>Finder</code> under <code>node_modules/countly-sdk-react-native-bridge/ios/Pods/Countly</code></p><p class="has-line-data" data-line-start="82" data-line-end="86"><img src="https://support.countly.com/hc/article_attachments/23482524859801" alt="Screenshot_2020-05-05_at_1.44.05_PM.png"></p><p class="has-line-data" data-line-start="82" data-line-end="86"> </p><p class="has-line-data" data-line-start="82" data-line-end="86">STEP 3: Updating NotificationService file<br>              Under <code>AwesomeProject(Project) -&gt; CountlyNSE(Folder) -&gt; NotificationService.m</code><br>             Add import header <code>#import "CountlyNotificationService.h"</code><br>             Add the following line at the end of <code>didReceiveNotificationRequest:withContentHandler:</code></p><pre class="wysiwyg-code-block"><code class="language-auto">    - (void)didReceiveNotificationRequest:(UNNotificationRequest *)request withContentHandler:(void (^)(UNNotificationContent * _Nonnull))contentHandler
    {
        self.contentHandler = contentHandler;
        self.bestAttemptContent = [request.content mutableCopy];    
        //delete existing template code, and add this line
        [CountlyNotificationService didReceiveNotificationRequest:request withContentHandler:contentHandler];
    }
    

    Note: Please make sure you configure App Transport Security setting in extension's Info.plist file also, just like the main application. Otherwise media attachments from non-https sources can not be loaded.
    
    Note: Please make sure you check Deployment Target version of extension target is 10, not 10.3 (or whatever minor version Xcode set automatically). Otherwise users running iOS versions lower than Deployment Target value can not get rich push notifications.

    Note: To send push messages to applications that are Debug build use Countly.messagingMode.DEVELOPMENT, for App Store built ones use Countly.messagingMode.PRODUCTION, and for TestFlight/Ad Hoc builds use Countly.messagingMode.ADHOC.    </code></pre><h1 id="h_01HBEMBC0WEKPMRK311WE576TR">Attribution analytics &amp; install campaigns </h1><div class="callout callout--info">
<p class="callout__title"><span class="wysiwyg-font-size-large"><strong>Minimum Countly SDK Version</strong></span></p>
<p>This feature is only supported by the minimum SDK version 20.04.6.</p>
</div><p><a href="https://count.ly/attribution-analytics">Countly Attribution Analytics</a> allows you to measure your marketing campaign performance by attributing installs from specific campaigns. This feature is available for Countly Enterprise.</p><p>Call this before init.</p><pre class="wysiwyg-code-block"><code class="language-auto">// Enable to measure your marketing campaign performance by attributing installs from specific campaigns.
Countly.enableAttribution();</code></pre><div class="callout callout--info">
<p class="callout__title"><span class="wysiwyg-font-size-large"><strong>Minimum Countly SDK Version</strong></span></p>
<p>This feature is only supported by the minimum SDK version 20.04.8.</p>
</div><p>From version 20.04.8+ for iOS use <code><span style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">Countly</span><span style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">.</span><span style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">recordAttributionID("IDFA")</span></code><span style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;"> function instead of </span><code><span style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">Countly.enableAttribution()</span></code></p><p>You can use <code><span style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">Countly</span><span style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">.</span><span style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">recordAttributionID</span></code> function to specify IDFA for campaign attribution</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.recordAttributionID("IDFA_VALUE_YOU_GET_FROM_THE_SYSTEM");</code></pre><p>For iOS 14+ apple changes regarding Application tracking, you need to ask the user for permission to track Application.</p><p>For IDFA you can use this plugin, this plugin also supports iOS 14+ changes for Application tracking permission:<br><a href="https://github.com/ijunaid/react-native-advertising-id.git">https://github.com/ijunaid/react-native-advertising-id.git</a></p><p>Here is how to use this plugin with Countly attribution feature:</p><div><pre class="wysiwyg-code-block"><code class="language-auto">npm install --save <a href="https://github.com/ijunaid/react-native-advertising-id.git">https://github.com/ijunaid/react-native-advertising-id.git</a>

cd ./ios
pod install

NSUserTrackingUsageDescription
Add "Privacy - Tracking Usage Description" in your ios info.plist file.

#Example Code for Countly attribution feature to support iOS 14+.

import RNAdvertisingId from 'react-native-advertising-id';

if (Platform.OS.match("ios")) {
RNAdvertisingId.getAdvertisingId()
.then(response =&gt; {
Countly.recordAttributionID(response.advertisingId);
})
.catch(error =&gt; console.error(error));
}
else {
Countly.enableAttribution(); // Enable to measure your marketing campaign performance by attributing installs from specific campaigns.
}</code></pre></div><h1 id="h_01HBEMBC0W3YGR55KZE5SYV8N6">Getting user feedback</h1><p><span style="font-weight: 400;">There are two ways of getting feedback from your users: Star-rating dialog and the feedback widget.</span></p><p><span style="font-weight: 400;">Star-rating dialog allows users to give feedback as a rating from 1 through 5. The feedback widget allows you to receive the same 1 through 5 rating and also a text comment.</span></p><h2 id="h_01HBEMBC0W9FFYA6CBP0QGNNCF"><strong>Feedback widget</strong></h2><p><span style="font-weight: 400;">The feedback widget displays a server configured widget to your user devices.</span></p><div class="img-container"><img src="https://count.ly/images/guide/ea55d24-072bb00-t1.png"></div><p><span style="font-weight: 400;">It's possible to configure any of the shown text fields and replace them with a custom string of your choice.</span></p><p><span style="font-weight: 400;">In addition to a 1 through 5 rating, it is possible for users to leave a text comment and an email, should the user like to be contacted by the app developer.</span></p><p><span style="font-weight: 400;">Trying to show the rating widget is a single call,  however, there is a two-set process underneath. Before it is shown, the SDK tries to contact the server to get more information about the dialog. Therefore, a network connection to it is needed.</span></p><p><span style="font-weight: 400;">You may try to display the widget after you have initialized the SDK. To do so, you will first need to get the widget ID from your server:</span></p><div class="img-container"><img src="https://count.ly/images/guide/f773cf4-2dd58c6-t2.png"></div><p><span style="font-weight: 400;">You may call the function to show the widget popup using the widget ID:</span></p><pre class="wysiwyg-code-block"><code class="language-auto javascript">Countly.showFeedbackPopup("WidgetId", "Button Text");</code></pre><h1 id="h_01HBEMBC0WYQDE9KNAP6EBD030">Star-rating dialog</h1><p><span style="font-weight: 400;">Star-rating integration provides a dialog for getting users’ feedback about the application. It contains a title, a simple message explaining its purpose, a 1 through 5-star meter for getting users rating, and a dismiss button in case the user does not want to give a rating.</span></p><p><span style="font-weight: 400;">This star rating has nothing to do with Google Play Store ratings and reviews. It is simply for getting a brief feedback from your users to be displayed on the Countly dashboard. If the user dismisses the star-rating dialog without giving a rating, the event will not be recorded.</span></p><pre class="wysiwyg-code-block"><code class="language-auto javascript">Countly.showStarRating();</code></pre><h1 id="h_01HBEMBC0WBEPPTXVZ399C5G16">Native C++ Crash Reporting</h1><p><span style="font-weight: 400;">If you have some C++ libraries in your Android app, the React Native Bridge SDK allows you to record possible crashes in your Countly server by integrating the </span><code><span style="font-weight: 400;">sdk-native</span></code><span style="font-weight: 400;">developed within our </span><a href="https://github.com/Countly/countly-sdk-android"><span style="font-weight: 400;">Android SDK</span></a><span style="font-weight: 400;">. You may receive more information on how this works </span><a href="https://resources.count.ly/docs/countly-sdk-for-android#section-native-c-crash-reporting"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;">.</span></p><p><span style="font-weight: 400;">As this feature is optional, you will need to uncomment some parts in our SDK files in order to make it available. First, go to </span><code><span style="font-weight: 400;">android/build.gradle</span></code><span style="font-weight: 400;">and add the package dependency (all file paths in this section are given relative to the </span><code><span style="font-weight: 400;">countly-sdk-react-native-bridge</span></code><span style="font-weight: 400;">which was </span><code><span style="font-weight: 400;">npm</span></code><span style="font-weight: 400;">installed above):</span></p><pre class="wysiwyg-code-block"><code class="language-auto shell">dependencies {
    implementation 'ly.count.android:sdk-native:19.02.3'    
}</code></pre><p><span style="font-weight: 400;">Next, uncomment the following in the </span><code><span style="font-weight: 400;">android/src/main/java/ly/count/android/sdk/react/CountlyReactNative.java</span></code><span style="font-weight: 400;">file:</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">import ly.count.android.sdknative.CountlyNative;
    
@ReactMethod
  public void initNative(){
  CountlyNative.initNative(getReactApplicationContext());
}
	
@ReactMethod
  public void testCrash(){
  CountlyNative.crash();
}
    </code></pre><p><span style="font-weight: 400;">Now modify </span><code><span style="font-weight: 400;">Countly.js</span></code><span style="font-weight: 400;">to connect from JS to these new methods:</span></p><pre class="wysiwyg-code-block"><code class="language-auto javascript">Countly.initNative = function(){
    CountlyReactNative.initNative();
}

Countly.testCrash = function(){
    CountlyReactNative.testCrash();
}</code></pre><p><span style="font-weight: 400;">If you are using our sample app in </span><code><span style="font-weight: 400;">example/App.js</span></code><span style="font-weight: 400;">,</span><span style="font-weight: 400;"> you may also uncomment the following parts in it for easy testing:</span></p><pre class="wysiwyg-code-block"><code class="language-auto javascript">initNative(){
  Countly.initNative();
};

testCrash(){
  Countly.testCrash();
}

// ...

            &lt; Button onPress = { this.initNative } title = "Init Native" color = "#00b5ad"&gt; 
            &lt; Button onPress = { this.testCrash } title = "Test Native Crash" color = "crimson"&gt; 

</code></pre><p><span style="font-weight: 400;">We suggest calling </span><code><span style="font-weight: 400;">Countly.initNative()</span></code><span style="font-weight: 400;">;</span><span style="font-weight: 400;"> as soon as your app is initialized to be able to catch setup time crashes. Sending crash dump files to the server will be taken care of by the Android SDK during the next app initialization. We also provide a gradle plugin which automatically uploads symbol files to your server (these are needed for the symbolication of crash dumps). You may integrate it to your React Native project as explained in the relevant Android documentation </span><a href="https://resources.count.ly/docs/countly-sdk-for-android#section-native-c-crash-reporting"><span style="font-weight: 400;">page</span></a><span style="font-weight: 400;">.</span></p><p><span style="font-weight: 400;">This is what the debug logs will look like if you are going to use this feature:</span></p><pre class="wysiwyg-code-block"><code class="language-auto text">$ adb logcat -s Countly:V countly_breakpad_cpp:V

# when Countly.initNative() is called 

D/countly_breakpad_cpp(123): breakpad initialize succeeded. dump files will be saved at /Countly/CrashDumps

# when a crash occurs (you may trigger one by Countly.testCrash())

D/countly_breakpad_cpp(123): DumpCallback started
D/countly_breakpad_cpp(123): DumpCallback ==&gt; succeeded path=/Countly/CrashDumps/30f6d9b8-b3b2-1553-2efe0ba2-36588990.dmp

# when app is run again after the crash 

D/Countly (124): Initializing...
D/Countly (124): Checking for native crash dumps
D/Countly (124): Native crash folder exists, checking for dumps
D/Countly (124): Crash dump folder contains [1] files
D/Countly (124): Recording native crash dump: [30f6d9b8-b3b2-1553-2efe0ba2-36588990.dmp]</code></pre><h3 id="h_01HBEMBC0WF165KBTH7GY2HHD5">Pinned Certificate (Call this method before init)</h3><h4 id="h_01HBEMBC0WZ6KEGQMXKC81B68X">Terminal</h4><pre class="wysiwyg-code-block"><code class="language-auto">openssl s_client -connect try.count.ly:443 -showcerts</code></pre><p>Run the above command and copy the content inside begin certificate and end certificate.</p><p>Example files are here:<br><a href="https://github.com/Countly/countly-sdk-react-native-bridge/blob/dev-nicolson/example/android.count.ly.cer">https://github.com/Countly/countly-sdk-react-native-bridge/blob/master/example/android.count.ly.cer</a><br><a href="https://github.com/Countly/countly-sdk-react-native-bridge/blob/dev-nicolson/example/ios.count.ly.cer">https://github.com/Countly/countly-sdk-react-native-bridge/blob/master/example/ios.count.ly.cer</a></p><p>Both files are different, android only needs the cert string, iOS needs the entire .cer file.</p><h4 id="h_01HBEMBC0W5TB7E7KFWHZCWAFC">Android</h4><pre class="wysiwyg-code-block"><code class="language-auto">cd AwesomeProject
ls
count.ly.cer
mkdir -p ./android/app/src/main/assets/
cp ./count.ly.cer ./android/app/src/main/assets/</code></pre><h4 id="h_01HBEMBC0W7CGPE61EER36BA1P">iOS</h4><pre class="wysiwyg-code-block"><code class="language-auto">open ./ios/AwesomeProject.xcworkspace
Right click on AwesomeProject and select `New Group` (ScreenShot 1)
Name it `Resources`
Drag and Drop count.ly.cer file under that folder (ScreenShot 2)
Make sure copy bundle resources has your certificate (Screenshot 4).</code></pre><pre class="wysiwyg-code-block"><code class="language-auto">

</code></pre><p><img src="https://support.countly.com/hc/article_attachments/23482524867353" alt="Screenshot_Pinned_Certificate_2.png"></p><pre class="wysiwyg-code-block"><code class="language-auto"> </code></pre><h4 id="h_01HBEMBC0W6ABJ91T64M0VRSBV">JS</h4><pre class="wysiwyg-code-block"><code class="language-auto">Countly.pinnedCertificates("count.ly.cer");</code></pre><p>Note: "count.ly.cer" is the name of the file. Replace this file with the one you have.</p>