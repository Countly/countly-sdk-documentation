---
title: "Android (22.06)"
id: 15806696414745
url: https://support.countly.com/hc/en-us/articles/15806696414745-Android-22-06
section: "SDK Archive"
edited_at: 2026-07-01T20:27:54Z
---

<p><span style="font-weight: 400;">This document will guide you through the process of Countly SDK installation and it applies to version 22.06.X</span></p><div class="callout callout--info"><p>Click <a href="https://support.count.ly/hc/en-us/articles/360037236571-Downloading-and-Installing-SDKs#android-sdk" target="_self" rel="undefined">here, </a>to access the documentation for older SDK versions.</p></div><p>The Countly Android SDK requires a minimum Android version of 4.2.x (API Level 17). You can take a look at our sample application in the <a href="https://github.com/Countly/countly-sdk-android" target="_self">Github repo</a>. It shows how most of the functionalities can be used.</p><h1 id="h_01KV8CV7KFF66AE643QDJW2359">Adding the SDK to the Project</h1><p><span style="font-weight: 400;">You need to use the MavenCentral repository to download the SDK package. If it is not included in your project, include it, with the following code:</span></p><pre class="wysiwyg-code-block"><code class="language-java">buildscript {
    repositories {
        mavenCentral()
    }
}</code></pre><p><span style="font-weight: 400;">Now, add the Countly SDK dependency (</span><strong>use the latest SDK version currently available from gradle, not specifically the one shown in the sample below</strong><span style="font-weight: 400;">).</span></p><pre class="wysiwyg-code-block"><code class="language-java java">dependencies {
    compile 'ly.count.android:sdk:22.06.0'
}</code></pre><h1 id="h_01KV8CV7KFB7HX7VBBXASNVYYJ">SDK Integration</h1><p>Before you can use any functionality, you have to initiate the SDK. That can be done either in your <code>Application</code> subclass (preferred), or from your main activity <code>onCreate</code> method.</p><h2 id="h_01KV8CV7KFGPEJRDWAFE5MX0TA">Minimal Setup</h2><p>The shortest way to initiate the SDK is with this call:</p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().init(new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));</code></pre><p><span style="font-weight: 400;">It is there that you provide the Android context, your appKey, and your Countly server URL. Please check </span><a href="https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#acquiring-your-application-key-and-server-url"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;"> for more information on how to acquire your application key (APP_KEY) and server URL.</span></p><p>To configure the SDK during init, a config object called "CountlyConfig" is used. Configuration is done by creating such an object and then calling it's provided function calls to enable the functionality that you need. Afterwards, the particular config object is provided to the "init" method.<span style="font-weight: 400;"></span></p><div class="callout callout--info"><p>If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from <a href="https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#how-to-validate-your-countly-integration" target="blank">here</a>.</p></div><h2 id="h_01KV8CV7KFX1DXSRTTEDSEA6QQ">SDK Logging</h2><p><span style="font-weight: 400;">The first thing you should do while integrating our SDK is enabling logging. If logging is enabled, then our SDK will print out debug messages about its internal state and encountered problems. Those messages may be screened in logcat and may use Androids internal log calls.</span></p><p>Call <code>setLoggingEnabled</code> on the config class to enable logging:</p><pre class="wysiwyg-code-block"><code class="language-java">CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
config.setLoggingEnabled(true);</code></pre><h2 id="h_01KV8CV7KFFZ721MK9EMAC6DC7">Device ID</h2><p><span style="font-weight: 400;">All tracked information is tied to a "device ID". A device ID is a unique identifier for your users.</span></p><p><span style="font-weight: 400;">One of the first things you'll need to decide is which device ID generation strategy to use. There are several options defined below:</span></p><p><span style="font-weight: 400;">The easiest method is letting the Countly SDK seamlessly handle the device ID on its own. You may then use the following calls. It will use the default strategy, which currently is OpenUDID (don't forget to finish setting up OpenUDID as described below).</span></p><pre class="wysiwyg-code-block"><code class="language-java java">CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
Countly.sharedInstance().init(config);</code></pre><p><span style="font-weight: 400;">You may specify the device ID by yourself if you have one (it has to be unique for each device). It may be an email or some other internal ID used by your other systems.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
config.setDeviceId("YOUR_DEVICE_ID");
Countly.sharedInstance().init(config);</code></pre><p><span style="font-weight: 400;">You may rely on the Google Advertising ID for device ID generation.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
config.setIdMode(DeviceId.Type.ADVERTISING_ID);
Countly.sharedInstance().init(config);</code></pre><p><span style="font-weight: 400;">In regard to the Google Advertising ID, please ensure you have Google Play services 4.0+ included in your project. Also, note that the Advertising ID silently falls back to OpenUDID in case, it fails to get the Advertising ID when Google Play services are not available on a device.</span></p><p>You may also explicitly use OpenUDID:</p><pre class="wysiwyg-code-block"><code class="language-java java">CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
config.setIdMode(DeviceId.Type.OPEN_UDID);
Countly.sharedInstance().init(config);</code></pre><h2 id="h_01KV8CV7KFGKGSYXPNDZBPP5C8">Adding callbacks</h2><p>After the <code>Countly.sharedInstance().init(...)</code><span style="font-weight: 400;">call, you'll need to add the following calls to all your activities:</span></p><ul>
<li data-list-item-id="e70bd83bb6191065da95dc2fd8148ac76">Call <code>Countly.sharedInstance().onStart(this)</code> in onStart, where <code>this</code> is a link to the current Activity.</li>
<li data-list-item-id="eef6bcee271f8452e56e4dbd09c071aeb">Call <code>Countly.sharedInstance().onStop()</code> in onStop.</li>
<li data-list-item-id="ee2523bf705c93374d699c83080d6bb09">Call <code>Countly.sharedInstance().onConfigurationChanged(newConfig)</code> in onConfigurationChanged if you want to track the orientation changes.</li>
</ul><p><span style="font-weight: 400;">If the "onStart" and "onStop" calls are not added, some functionalities will not work, e.g. automatic sessions will not be tracked. The Countly "onStart" has to be called in the activities "onStart" function, it cannot be called in "onCreate" or in any other place, otherwise, the application will receive exceptions.</span></p><div class="img-container"><img src="https://count.ly/images/guide/283f96f-activity_lifecycle.png"></div><h2 id="h_01KV8CV7KFSNTXP4EKF3PYDD0R">Required App Permissions</h2><p><span style="font-weight: 400;">Additionally, ensure the </span><em><span style="font-weight: 400;">INTERNET</span></em><span style="font-weight: 400;"> and </span><em><span style="font-weight: 400;">ACCESS_NETWORK_STATE</span></em><span style="font-weight: 400;"> permissions are set if there aren’t any, in your manifest file. Those calls should look something like this:</span></p><pre class="wysiwyg-code-block"><code class="language-java">&lt;uses-permission android:name="android.permission.INTERNET"/&gt;
&lt;uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" /&gt;</code></pre><h1 id="h_01KV8CV7KFP1TJ0CDE0C11Z97T">Crash Reporting</h1><p><span style="font-weight: 400;">The Countly SDK for Android has the ability to collect </span><a href="http://resources.count.ly/docs/introduction-to-crash-reporting-and-analytics"><span style="font-weight: 400;">crash reports</span></a><span style="font-weight: 400;">,</span><span style="font-weight: 400;"> which you may examine and resolve later on the server.</span></p><p>In the SDK all crash-related functionality can be browsed from the returned interface on:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().crashes()</code></pre><h2 id="h_01KV8CV7KFGWE8H1ZC29KB8FN8">Automatic Crash Handling</h2><p>To enable automatic crash reporting, call the following function on the config object. <span style="font-weight: 400;">After init, this will enable crash reporting, which will automatically catch uncaught Java exceptions. </span>They will be sent to the dashboard once the app is launched again and the SDK is initiated.</p><pre class="wysiwyg-code-block"><code class="language-java java">config.enableCrashReporting();</code></pre><h2 id="h_01KV8CV7KF74DB0JJBXQB8NHJA">Automatic Crash Report Segmentation</h2><p><span style="font-weight: 400;">You may add a key/value segment to crash reports. For example, you could set which specific library or framework version you used in your app. You may then figure out if there is any correlation between the specific library or another segment and the crash reports.</span></p><p><span style="font-weight: 400;">Use the following function for this purpose:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">config.setCustomCrashSegment(Map&lt;String, String&gt; segments)</code></pre><h2 id="h_01KV8CV7KFZ2W4TBDYF66Q7G5Q">Handled Exceptions</h2><p><span style="font-weight: 400;">You might catch an exception or similar error during your app’s runtime.</span></p><p><span style="font-weight: 400;">You may also log these handled exceptions to monitor how and when they are happening with the following command:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().crashes().recordHandledException(Exception exception);</code></pre><p><span style="font-weight: 400;">If you have handled an exception and it turns out to be fatal to your app, you may use this call:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().crashes().recordUnhandledException(Exception exception);</code></pre><h2 id="h_01KV8CV7KFFTAK4GVWM0VS6F3G">Crash Breadcrumbs</h2><p>Throughout your app you can leave crash breadcrumbs which would describe previous steps that were taken in your app before the crash. After a crash happens, they will be sent together with the crash report.</p><p>Following the command adds crash breadcrumb:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().crashes().addCrashBreadcrumb(String record) </code></pre><h2 id="h_01KV8CV7KFRXDJ0B4K4PSBCVN7">Crash Filtering</h2><p>There might be cases where a crash could contain sensitive information. For such situations, there is a crash filtering option. You can provide a callback which will be called every time a crash is recorded. It gets the string value of the crash, which would be sent to the server, and should return "true" if the crash should not be sent to the server:</p><pre class="wysiwyg-code-block"><code class="language-java">config.setCrashFilterCallback(new CrashFilterCallback() {
    @Override
    public boolean filterCrash(String crash) {
        //returns true if the crash should be ignored
        return crash.contains("secret");
    }
})</code></pre><h2 id="h_01KV8CV7KFTMFJSTW7SQ52W41R">Recording all threads</h2><p>If you would like to record the state of all other threads during an uncaught exception or during the recording of a handled exception, you can call this during init:</p><pre class="wysiwyg-code-block"><code class="language-java">config.setRecordAllThreadsWithCrash();</code></pre><h2 id="h_01KV8CV7KFZ6EBCT6JBF59N23C">Native C++ Crash Reporting</h2><div class="callout callout--warning"><p>Due to the limitations of the <code>dump_syms</code> binary, C++ symbol extraction and automatic upoload of them is only supported on Linux devices.</p></div><p><span style="font-weight: 400;">Countly uses </span><a href="https://github.com/google/breakpad"><span style="font-weight: 400;">Google's Breakpad open source library</span></a><span style="font-weight: 400;"> to be able to report crashes that occurred within the C++ components of your application, assuming there are any. Breakpad provides:</span></p><ul>
<li data-list-item-id="e621561eea3fc60f46b590a6335e5c901">
<span style="font-weight: 400;">a tool for creating symbol files from your object files (</span><code><span style="font-weight: 400;">dump_syms</span></code><span style="font-weight: 400;">)</span>
</li>
<li data-list-item-id="e91dd15c176fedec7c32587633c284bb6"><span style="font-weight: 400;">the ability to detect and record crashes via compact minidump files (crash handler)</span></li>
<li data-list-item-id="efd54b603a0479df252e1713a642a5243"><span style="font-weight: 400;">a tool for generating human readable stack traces by using symbol files and crash minidump files.</span></li>
</ul><div class="img-container"><img src="https://count.ly/images/guide/7cbb985-breakpad.png"></div><p><span style="font-weight: 400;">Countly provides the </span><a href="https://github.com/Countly/countly-sdk-android/tree/master/sdk-native"><span style="font-weight: 400;">sdk_native</span></a><span style="font-weight: 400;"> Android library to add crash handler to your native code and create crash minidump files. The SDK will check for those minidump files and send them automatically to your Countly server upon application start. You would download </span><code><span style="font-weight: 400;">sdk_native</span></code><span style="font-weight: 400;"> from the MavenCentral repository and include it in your project, similar to how you included our SDK (please change the </span><code><span style="font-weight: 400;">LATEST_VERSION</span></code><span style="font-weight: 400;"> below by checking our Maven </span><a href="https://search.maven.org/artifact/ly.count.android/sdk"><span style="font-weight: 400;">page</span></a><span style="font-weight: 400;">, currently 20.11.12):</span></p><pre class="wysiwyg-code-block"><code class="language-java java">// build gradle file 

repositories {
    mavenCentral()
}

dependencies {
    implementation 'ly.count.android:sdk-native:LATEST_VERSION'
}</code></pre><p><span style="font-weight: 400;">Then call our init method as early as possible in your application life cycle to be able to catch crashes that occur during initialization:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">import ly.count.android.sdknative.CountlyNative;

CountlyNative.initNative(getApplicationContext());</code></pre><p><code>getApplicationContext()</code> is needed to determine a storage place for minidump files.</p><h2 id="h_01KV8CV7KFHRH5SDQ7EDZEQNWD">Symbolication</h2><p><span style="font-weight: 400;">You may create Breakpad symbol files yourself and upload them to your Countly server using our UI. They will be needed to create stack traces from minidump files. Countly also developed a Gradle plugin to automate this process. To use the upload plugin in Studio, you first need to include it (the LATEST_VERSION is currently 20.11.12):</span></p><h3 id="h_01KV8CV7KFSPF43GGVRFXX409M">Automatic symbol file upload</h3><pre class="wysiwyg-code-block"><code class="language-java java">apply plugin: ly.count.android.plugins.UploadSymbolsPlugin 

buildscript {
    repositories {
        mavenCentral()
    }
    // for LATEST_VERSION check https://search.maven.org/artifact/ly.count.android/sdk
    dependencies {
        classpath group: 'ly.count.android', 'name': 'sdk-plugin', 'version': 'LATEST_VERSION'
    }
}</code></pre><p><span style="font-weight: 400;">Then you will need to configure a Gradle Countly block for the plugin:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">countly {
    server "https://YOUR_SERVER" 
    app_key "YOUR_APP_KEY"  
}</code></pre><p>Next, you will have two new Gradle tasks available to you: <code>uploadJavaSymbols</code> and <code>uploadNativeSymbols</code>. <code>uploadJavaSymbols</code> is for uploading the <code>mapping.txt</code> file generated by Proguard. After building your project, you may run these tasks through Studio's Gradle tool window (1). They will be available under your app (2) and grouped as Countly tasks (3).</p><div class="img-container"><img src="https://count.ly/images/guide/6ddc195-Selection_006.png"></div><p>Another option is to run them from the command line:</p><pre class="wysiwyg-code-block"><code class="language-java java">./gradlew uploadNativeSymbols

// or if you have subprojects

./gradlew :project-name:uploadNativeSymbols</code></pre><p><span style="font-weight: 400;">You may also configure your build so these tasks will run after every build (leave out the task which is not required for you):</span></p><pre class="wysiwyg-code-block"><code class="language-java java">tasks.whenTaskAdded { task -&gt;
    if (task.name.startsWith('assemble')) {
        //this would upload your Java mapping file
        task.dependsOn('uploadJaveSymbols')
        
        //this would upload your native (c++) symbols
        task.dependsOn('uploadNativeSymbols')
    }
}</code></pre><p><span style="font-weight: 400;">In addition, you may also override some default values in the Countly block in an effort to specify your server and app info.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">countly {
  // required by both tasks
  server "https://try.count.ly"
  app_key "XXXXXX"  // same app_key used for SDK integration

  // optional properties for uploadJavaSymbols. Shown are the default values.

  // location of mapping.txt file relative to project build directory
  mappingFile "outputs/mapping/release/mapping.txt"

  // note that will be saved with the upload and can be checked in the UI
  noteJava "sdk-plugin automatic upload of mapping.txt"

  // optional properties for uploadNativeSymbols. Shown are the default values.

  // directory of .so files relative to project build directory.
  // you can check the tar.gz file created under intermediates/countly
  // BUILD_TYPE could be debug or release
  nativeObjectFilesDir "intermediates/merged_native_libs/BUILD_TYPE"
  
  // path for breakpad tool dump_syms executable 
  dumpSymsPath "/usr/bin/dump_syms" // note that will be saved with the upload and can be checked in the UI noteNative "sdk-plugin automatic upload of breakpad symbols" } 
  </code></pre><p><span style="font-weight: 400;">It is possible that two of these properties will need to be configured manually: </span><code><span style="font-weight: 400;">dumpSymsPath</span></code><span style="font-weight: 400;"> and </span><code><span style="font-weight: 400;">nativeObjectFilesDir</span></code><span style="font-weight: 400;">. The plugin assumes you will run the task after a release build. To test it for debug builds, please change </span><code><span style="font-weight: 400;">nativeObjectFilesDir</span></code><span style="font-weight: 400;"> to </span><code><span style="font-weight: 400;">"intermediates/cmake/debug/obj"</span></code><span style="font-weight: 400;"> (or to wherever your build process puts .so files under the build directory).</span></p><p><span style="font-weight: 400;">We created a </span><a href="https://github.com/Countly/countly-sdk-android/tree/master/app-native"><span style="font-weight: 400;">sample app</span></a><span style="font-weight: 400;"> in our github repo that demonstrates both how to use SDK-native and our upload plugin.</span></p><h1 id="h_01KV8CV7KFWJEFCV0XPBRGT521">Events</h1><p><span style="font-weight: 400;">An</span><a href="http://resources.count.ly/docs/custom-events"><span style="font-weight: 400;"> event</span></a><span style="font-weight: 400;"> is any type of action that you can send to a Countly instance, e.g. purchases, changed settings, view enabled, and so on. This way it's possible to get much more information from your application compared to what is sent from the Android SDK to the Countly instance by default.</span></p><p>All data passed to the Countly server via the SDK or API should be in UTF-8.</p><p> </p><p>In the SDK all event-related functionality can be browsed from the returned interface on:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().events()</code></pre><p> </p><p>When providing segmentation for events, the only valid data types are: "String", "Integer", "Double" and "Boolean". All other types will be ignored.</p><h2 id="h_01KV8CV7KF1BC55ERKG6DYR91K">Recording Events</h2><p><span style="font-weight: 400;">We have provided an example of recording a </span><strong>purchase</strong><span style="font-weight: 400;"> event below. Here is a quick summary of the information with which each usage will provide us:</span></p><ul>
<li data-list-item-id="e39537abdb56573c1e4ffb454712e5271">Usage 1: how many times the <strong>purchase</strong> event occurred.</li>
<li data-list-item-id="e8dc9dab0b9e81cb95beee074d017c4ce">Usage 2: how many times the <strong>purchase</strong> event occurred + the total amount of those purchases.</li>
<li data-list-item-id="e22726ca3988971f26d66a5551a5801f3">Usage 3: how many times the <strong>purchase</strong> event occurred + <span style="font-weight: 400;">from which countries and application versions those purchases were made.</span>
</li>
<li data-list-item-id="e2ee21eac1674770fed1d95134db3ba3c">Usage 4: how many times the <strong>purchase</strong> event occurred + <span style="font-weight: 400;">the total amount, both of which are also available, segmented into countries and application versions.</span>
</li>
<li data-list-item-id="e7bb885efe1090ffdcfe4dd479f0fda38">Usage 5: how many times the <strong>purchase</strong> event occurred + <span style="font-weight: 400;">the total amount, both of which are also available, segmented into countries and application versions + the total duration of those events.</span>
</li>
</ul><p><strong>1. Event key and count</strong></p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().events().recordEvent("purchase", 1);</code></pre><p><strong>2. Event key, count, and sum</strong></p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().events().recordEvent("purchase", 1, 0.99);</code></pre><p><strong>3. Event key and count with segmentation(s)</strong></p><pre class="wysiwyg-code-block"><code class="language-java java">HashMap&lt;String, String&gt; segmentation = new HashMap&lt;String, Object&gt;();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");

Countly.sharedInstance().events().recordEvent("purchase", segmentation, 1);</code></pre><p><strong>4. Event key, count, and sum with segmentation(s)</strong></p><pre class="wysiwyg-code-block"><code class="language-java java">HashMap&lt;String, String&gt; segmentation = new HashMap&lt;String, Object&gt;();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");

Countly.sharedInstance().events().recordEvent("purchase", segmentation, 1, 0.99);</code></pre><p><strong>5. Event key, count, sum, and duration with segmentation(s)</strong></p><pre class="wysiwyg-code-block"><code class="language-java java">HashMap&lt;String, String&gt; segmentation = new HashMap&lt;String, Object&gt;();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");

Countly.sharedInstance().events().recordEvent("purchase", segmentation, 1, 0.99, 60);</code></pre><p><span style="font-weight: 400;">Those are only a few examples of what you can do with events. You may extend those examples and use Country, app_version, game_level, time_of_day, and any other segmentation that will provide you with valuable insights.</span></p><h2 id="h_01KV8CV7KFN7DN8ZFJRXJBY1MK">Timed Events</h2><p><span style="font-weight: 400;">It's possible to create timed events by defining a start and a stop moment.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">String eventName = "Some event";

//start some event
Countly.sharedInstance().events().startEvent(eventName);
//wait some time

//end the event 
Countly.sharedInstance().events().endEvent(eventName);</code></pre><p><span style="font-weight: 400;">You may also provide additional information when ending an event. However, in that case, you have to provide the segmentation, count, and sum. The default values for those are "null", 1 and 0.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">String eventName = "Some event";

//start some event
Countly.sharedInstance().events().startEvent(eventName);
//wait some time

Map&lt;String, String&gt; segmentation = new HashMap&lt;&gt;();
segmentation.put("wall", "orange");

//end the event while also providing segmentation information, count and sum
Countly.sharedInstance().events().endEvent(eventName, segmentation, 4, 34);
</code></pre><p>You may cancel the started timed event in case it is not relevant anymore:</p><pre class="wysiwyg-code-block"><code class="language-java java">//start some event
Countly.sharedInstance().events().startEvent(eventName);
//wait some time

//cancel the event 
Countly.sharedInstance().events().cancelEvent(eventName);</code></pre><h2 id="h_01KV8CV7KFXNRAHD5R16EJGKSD">Past Events</h2><p>In the previous examples, the event creation time is recorded once the event is created.</p><p>In some use cases, you might want to cache and store events by yourself and then record them in the SDK with a past timestamp. The timestamp is a Unix timestamp stored in milliseconds. For that you would use:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().events().recordPastEvent(key, segmentation, count, sum, dur, timestamp)</code></pre><h1 id="h_01KV8CV7KFYG5CB34YE8WJ3266">Sessions</h1><h2 id="h_01KV8CV7KF28J24HW1A2YJJDNF">Automatic Sessions</h2><p>Countly Android SDK comes with built in automatic session tracking functionality. Only thing necessary for this functionality to work is to add the proper calls to your activities after initializing the SDK. For more information you can check <a href="https://support.count.ly/hc/en-us/articles/360037754031-Android#adding-callbacks" target="_self">here</a>.</p><h2 id="h_01KV8CV7KFQPGVNAF60BCQD5BB">Manual Sessions</h2><p>Sometimes it might be preferable to control the session manually instead of relying on the SDK.</p><p>It can be enabled during init with:</p><pre class="wysiwyg-code-block"><code class="language-java">config.enableManualSessionControl();</code></pre><p>Afterwards it is up to the implementer to make calls to:</p><ul>
<li data-list-item-id="e1521d8cc2cdb06d297222a1bcd22b63f">Begin session</li>
<li data-list-item-id="e6de7d031fe95a0f6e9053ea4408e1ea5">Update session duration</li>
<li data-list-item-id="e6d40309b575cb2fcbb118411f5b0721e">End session (also updates duration)</li>
</ul><p>The appropriate call to do that are:</p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().sessions().beginSession();
Countly.sharedInstance().sessions().updateSession();
Countly.sharedInstance().sessions().endSession();</code></pre><p>By default, you should do some session call every 60 seconds after beginning a session so that it is not closed server side. If you would want to increase that duration, you would have to increase the "Maximal Session Duration" in your server API configuration.</p><h1 id="h_01KV8CV7KF4E7Q9ZZ6JXKNZY4W">View Tracking</h1><p>In the SDK all view related functionality can be browsed from the returned interface on:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().views()</code></pre><h2 id="h_01KV8CV7KFAH6982E1DQPR8TT8">Automatic Views</h2><p><span style="font-weight: 400;">View tracking is a way to report every screen view to the Countly dashboard. In order to enable automatic view tracking, call:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">config.setViewTracking(true);</code></pre><p>The tracked views will use the full activity names which include their package name. It would look similar to "com.my.company.activityname".</p><p><span style="font-weight: 400;">It is possible to use short view names that make use of the simple activity name. This would look like "activityname". To use this functionality, call this before calling init:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">config.setAutoTrackingUseShortName(true);</code></pre><h3 id="h_01KV8CV7KF66STPAFDQ9AC5HGN">Automatic View Segmentation</h3><p>It's possible to provide custom segmentation that will be set to all automatically recorded views:</p><pre class="wysiwyg-code-block"><code class="language-java java">Map&lt;String, Object&gt; automaticViewSegmentation = new HashMap&lt;&gt;();
automaticViewSegmentation.put("One", 2);
automaticViewSegmentation.put("Three", 4.44d);
automaticViewSegmentation.put("Five", "Six");

config.setAutomaticViewSegmentation(automaticViewSegmentation);</code></pre><h2 id="h_01KV8CV7KFSXBV7K5JF7WZYSP5">Manual View Recording</h2><p><span style="font-weight: 400;">You may track custom views with the following code snippet as well:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().views().recordView("View name");</code></pre><p>While manually tracking views, you may add your custom segmentation to them like this:</p><pre class="wysiwyg-code-block"><code class="language-java">Map&lt;String, Object&gt; viewSegmentation = new HashMap&lt;&gt;();

viewSegmentation.put("Cats", 123);
viewSegmentation.put("Moons", 9.98d);
viewSegmentation.put("Moose", "Deer");

Countly.sharedInstance().views().recordView("Better view", viewSegmentation);</code></pre><p><span style="font-weight: 400;">To review the resulting data, open the dashboard and go to</span><span style="font-weight: 400;"> </span><code><span style="font-weight: 400;">Analytics &gt; Views</span></code><span style="font-weight: 400;">. For more information on how to use view tracking data to its fullest potential, click </span><a href="http://resources.count.ly/docs/view-analytics"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;">.</span></p><div class="img-container"><img src="https://support.countly.com/hc/article_attachments/27563968244252" alt="001.png"></div><h1 id="h_01KV8CV7KGNVWMMYS79HK6THAZ">Device ID Management</h1><p>When the SDK is initialized the first time and no custom device ID is provided, a random one will be generated. For most use cases that is enough as it provides a random identity to one of your apps users.</p><p>To solve other potential use cases, we provide 3 ways to handle your device id:</p><ul>
<li data-list-item-id="eb2efaf4c2b37669c3c77e1ff8c8d93ad">Changing device ID with merge</li>
<li data-list-item-id="e7838226d6b29133f7a8144f3a2a144a3">Changing device ID without merge</li>
<li data-list-item-id="ea19666dec57d67b395c79625e5250b52">Using a temporary ID</li>
</ul><h2 id="h_01KV8CV7KGSDW66TEWE0TWQQGX">Changing Device ID</h2><p>In case your application authenticates users, you might want to change the ID to the one in your backend after he has logged in. This helps you identify a specific user with a specific ID on a device he logs in, and the same scenario can also be used in cases this user logs in using a different way (e.g another tablet, another mobile phone, or web). In this case, any data stored in your Countly server database associated with the current device ID will be transferred (merged) into user profile with device id you specified in the following method call:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().changeDeviceIdWithMerge("new device ID")</code></pre><p>In other circumstances, you might want to track information about another separate user that starts using your app (changing apps account), or your app enters a state where you no longer can verify the identity of the current user (user logs out). In that case, you can change the current device ID to a new one without merging their data. You would call:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().changeDeviceIdWithoutMerge(DeviceId.Type.OPEN_UDID, null)</code></pre><p>Doing it this way, will not merge the previously acquired data with the new id.</p><p>You can also set Advertising ID as your device ID generation strategy or even supply your own string with <code>DeviceId.Type.DEVELOPER_SPECIFIED</code> type.</p><p>Do note that every time you change your deviceId without a merge, it will be interpreted as a new user. Therefore implementing id management in a bad way could inflate the users count by quite a lot.</p><p>The worst would be to not merge device id on login and generate a new random ID on logout. This way, by repeatedly logging in and out one could generate an infinite amount of users.</p><p>So the recommendation is (depending on your apps use case) either to keep the same deviceId even if the user logs out or to have a predetermined deviceId for when the users on the specific device logs out. The first method would not inflate the user count, but not viable for single device, multiple users use case. The second would create a "multiuser" id for every device and possibly slightly inflate the user count.</p><h2 id="h_01KV8CV7KGAYGDSCWW7Y5ABS9K">Temporary Device ID</h2><p>In the previous ID management approaches, data is still sent to your server, but it adds user inflation risk if badly managed. The use of a temporary ID can help to mitigate such problems.</p><p>During app start or any time after init, you can enter a temporary device ID mode. All requests will be stored internally and not sent to your server until a new device ID is provided. In that case, all events created during this temporary ID mode will be associated with the new device ID and sent to the server.</p><p>To enable this mode during init, you would call this on your config object before init:</p><pre class="wysiwyg-code-block"><code class="language-java">countlyConfig.enableTemporaryDeviceIdMode();</code></pre><p>To enable temporary id after init, you would call:</p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().enableTemporaryIdMode();</code></pre><p>To exit temporary id mode, you would call either "changeDeviceIdWithoutMerge" or "changeDeviceIdWithMerge" or init the SDK with a developer supplied device ID.</p><h2 id="h_01KV8CV7KGXSEQCHEH5E80FHSG">Retrieving Current Device ID</h2><p>You may want to see what device id Countly is assigning for the specific device and what the source of that id is. For that, you may use the following calls. The id type is an enum with the possible values of: "DEVELOPER_SUPPLIED", "OPEN_UDID", "ADVERTISING_ID".</p><pre class="wysiwyg-code-block"><code class="language-java java">String usedId = Countly.sharedInstance().getDeviceID();
Type idType = Countly.sharedInstance().getDeviceIDType();</code></pre><h1 id="h_01KV8CV7KG2MHCYV9YBS2ZTFX7">Push Notifications</h1><div class="callout callout--info">
<p>For Android 13 (API 33) and higher you have to declare push notification permissions in you app's manifest file. For related documentation you can check <a href="https://developer.android.com/develop/ui/views/notifications/notification-permission#declare">here</a>.</p>
<p>Also starting from Android 12 (API 31) notification trampoline is restricted. For more information you can click <a href="https://developer.android.com/about/versions/12/behavior-changes-12#notification-trampolines">here</a>.</p>
</div><p>Countly supports FCM (Firebase Cloud Messaging) and Huawei Push Kit as push notification service providers. The SDK doesn't have any direct dependencies on FCM or HMS libraries and uses reflection instead, so <strong>it's up to application developers to ensure correct dependencies are present</strong> (please refer to our <a href="https://github.com/Countly/countly-sdk-android/blob/master/app/build.gradle" target="_self">Demo app build.gradle</a> for reference).</p><p>By default Countly SDK uses FCM as push notification provider. If FCM is not present in the system, Countly would try to get HMS token instead. It's possible to alter this behaviour by supplying HMS as a preferred provider:</p><pre class="wysiwyg-code-block"><code class="language-java">CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this, Countly.CountlyMessagingMode.PRODUCTION)
.setProvider(Countly.CountlyMessagingProvider.HMS)
CountlyPush.init(countlyConfigPush);</code></pre><h2 id="h_01KV8CV7KG6PG3A5HD9G24HM66">Integration</h2><p>To have the best experience with push notifications, the SDK should be initialized in your Application subclass' "onCreate" method. <span style="font-weight: 400;">Android O and later models require the use of </span><code><span style="font-weight: 400;">NotificationChannel</span></code><span style="font-weight: 400;">s</span>. Use <code>CountlyPush.CHANNEL_ID</code> for Countly-displayed notifications:</p><pre class="wysiwyg-code-block"><code class="language-java java">public class App extends Application {

    @Override
    public void onCreate() {
        super.onCreate();

        if (Build.VERSION.SDK_INT &gt;= Build.VERSION_CODES.O) {

            // Register the channel with the system; you can't change the importance
            // or other notification behaviors after this
            NotificationManager notificationManager = (NotificationManager) getSystemService(NOTIFICATION_SERVICE);
            if (notificationManager != null) {
                // Create the NotificationChannel
                NotificationChannel channel = new NotificationChannel(CountlyPush.CHANNEL_ID, getString(R.string.countly_hannel_name), NotificationManager.IMPORTANCE_DEFAULT);
                channel.setDescription(getString(R.string.countly_channel_description));
                notificationManager.createNotificationChannel(channel);
            }
        }

        Countly.sharedInstance()
                .setLoggingEnabled(true)
                .init(this, "http://try.count.ly", "APP_KEY");

        CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this, Countly.CountlyMessagingMode.PRODUCTION)
        CountlyPush.init(countlyConfigPush);

        FirebaseInstanceId.getInstance().getInstanceId()
                .addOnCompleteListener(new OnCompleteListener&lt;InstanceIdResult&gt;() {
                    @Override
                    public void onComplete(@NonNull Task&lt;InstanceIdResult&gt; task) {
                        if (!task.isSuccessful()) {
                            Log.w(TAG, "getInstanceId failed", task.getException());
                            return;
                        }

                        // Get new Instance ID token
                        String token = task.getResult().getToken();
                        CountlyPush.onTokenRefresh(token);
                    }
                });
    }
}</code></pre><p><span style="font-weight: 400;">Please note that the second parameter in </span><code><span style="font-weight: 400;">CountlyConfigPush()</span></code><span style="font-weight: 400;"> call defines whether a particular device would be handled as a test setup or in production. It's quite handy to separate test devices from production ones by changing </span><code><span style="font-weight: 400;">CountlyMessagingMode</span></code><span style="font-weight: 400;">,</span><span style="font-weight: 400;"> so you could test your notifications before sending them to all your users.</span></p><p><span style="font-weight: 400;">You should add this permission entry into your app manifest:</span><br> </p><pre class="wysiwyg-code-block"><code class="language-java">&lt;uses-permission android:name="${applicationId}.CountlyPush.BROADCAST_PERMISSION" /&gt;</code></pre><p><strong>Additional Intent Redirection checks</strong></p><p>Intent Redirection Vulnerability is an issue that lets your app allow malicious apps to access private app components or files. Google removes apps from Google Play that is susceptible to Intent Redirection Vulnerability. For Push Notifications, we are also using Intent Redirection in our SDK, so for that reason, we have also implemented additional Intent Redirection protection.</p><p>You can set the additional intent redirection check to true for intent redirect security.</p><pre class="wysiwyg-code-block"><code class="language-java">CountlyPush.useAdditionalIntentRedirectionChecks = true;</code></pre><p>If these are enabled then the SDK will enforce additional security checks. More info can be found <a href="https://support.google.com/faqs/answer/9267555?hl=en" target="_blank" rel="noopener noreferrer">here</a>. </p><p>If, for some reason, the 'activity name' does not start with the 'application package name' (for e.g if you are using Android Product/Build Flavors to create multiple apps with the same code base), then you need to provide the additional allowed class and package names for Intent Redirection manually.</p><p>You can set the allowed package and class names for Intent Redirection using this call:</p><pre class="wysiwyg-code-block"><code class="language-java">List&lt;String&gt; allowedClassNames = new ArrayList&lt;&gt;();
allowedClassNames.add("MainActivity");
List&lt;String&gt; allowedPackageNames = new ArrayList&lt;&gt;();
allowedPackageNames.add(getPackageName());

CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this, Countly.CountlyMessagingMode.PRODUCTION)
.setAllowedIntentClassNames(allowedClassNames)
.setAllowedIntentPackageNames(allowedPackageNames);
CountlyPush.init(countlyConfigPush);</code></pre><p>Please follow provider-specific instructions for Firebase and / or Huawei PushKit below.</p><h3 id="h_01KV8CV7KGNREHCBGWHYH5XJ6V">Firebase</h3><h4 id="h_01KV8CV7KGDJVBS1C1EESMKX81">Getting FCM Credentials</h4><p><span style="font-weight: 400;">In order to be able to send notifications through FCM, Countly server needs a FCM server key. </span>In order to get one, open Project settings in <a href="https://console.firebase.google.com">Firebase console</a>:</p><div class="img-container"><img src="https://count.ly/images/guide/57c5e32-Screenshot_2018-04-21_17.20.16.png"></div><p>Select Cloud Messaging tab</p><div class="img-container"><img src="https://count.ly/images/guide/fb244d1-Screenshot-2018-04-21-17.20.41-x.png"></div><p><span style="font-weight: 400;">Copy &amp; paste the FCM key into your application FCM credentials upload form in the Countly server and press “Save changes”.</span></p><div class="img-container"><img src="https://support.countly.com/hc/article_attachments/27563968246940" alt="002.png"></div><h4 id="h_01KV8CV7KGMHJ93JY48RGSPRC7">Integrating FCM into Your App</h4><p><span style="font-weight: 400;">Please review our </span><a href="https://github.com/Countly/countly-sdk-android/tree/master/app" target="_self">Demo app</a><span style="font-weight: 400;"> for a complete integration example.</span></p><p><span style="font-weight: 400;">Once you have followed the Google's guide for </span><a href="https://firebase.google.com/docs/android/setup"><span style="font-weight: 400;">Adding Firebase to your project</span></a><span style="font-weight: 400;">, setting up the Countly FCM is quite easy.</span></p><p><strong>Adding dependencies</strong></p><p><span style="font-weight: 400;">Add the following dependency to your </span><code><span style="font-weight: 400;">build.gradle</span></code><span style="font-weight: 400;"> (</span><strong>use latest Firebase version</strong><span style="font-weight: 400;">):</span></p><pre class="wysiwyg-code-block"><code class="language-java java">
implementation 'com.google.firebase:firebase-messaging:22.0.0'</code></pre><p><span style="font-weight: 400;">Now, we will need to add the </span><code><span style="font-weight: 400;">Service</span></code><span style="font-weight: 400;">. Add a service definition to your </span><code><span style="font-weight: 400;">AndroidManifest.xml</span></code><span style="font-weight: 400;">:</span></p><pre class="wysiwyg-code-block"><code class="language-java xml">&lt;service android:name=".DemoFirebaseMessagingService"&gt;
    &lt;intent-filter&gt;
        &lt;action android:name="com.google.firebase.MESSAGING_EVENT" /&gt;
    &lt;/intent-filter&gt;
&lt;/service&gt;
</code></pre><p>... and add a class for it as well:</p><pre class="wysiwyg-code-block"><code class="language-java java">public class DemoFirebaseMessagingService extends FirebaseMessagingService {
    private static final String TAG = "DemoMessagingService";

    @Override
    public void onNewToken(String token) {
        super.onNewToken(token);

        Log.d("DemoFirebaseService", "got new token: " + token);
        CountlyPush.onTokenRefresh(token);
    }

    @Override
    public void onMessageReceived(RemoteMessage remoteMessage) {
        super.onMessageReceived(remoteMessage);

        Log.d("DemoFirebaseService", "got new message: " + remoteMessage.getData());

        // decode message data and extract meaningful information from it: title, body, badge, etc.
        CountlyPush.Message message = CountlyPush.decodeMessage(remoteMessage.getData());

        if (message != null &amp;&amp; message.has("typ")) {
            // custom handling only for messages with specific "typ" keys
            message.recordAction(getApplicationContext());
            return;
        }

        Intent notificationIntent = null;
        if (message.has("anotherActivity")) {
            notificationIntent = new Intent(getApplicationContext(), AnotherActivity.class);
        }
      
        Boolean result = CountlyPush.displayMessage(getApplicationContext(), message, R.drawable.ic_message, notificationIntent);
        if (result == null) {
            Log.i(TAG, "Message wasn't sent from Countly server, so it cannot be handled by Countly SDK");
        } else if (result) {
            Log.i(TAG, "Message was handled by Countly SDK");
        } else {
            Log.i(TAG, "Message wasn't handled by Countly SDK because API level is too low for Notification support or because currentActivity is null (not enough lifecycle method calls)");
        }
    }

    @Override
    public void onDeletedMessages() {
        super.onDeletedMessages();
    }
}</code></pre><p><span style="font-weight: 400;">This class is responsible for token changes and message handling logic. Countly provides default UI for your notifications, which would display a </span><code><span style="font-weight: 400;">Notification</span></code><span style="font-weight: 400;">,</span><span style="font-weight: 400;"> if your app is in the background, or </span><code><span style="font-weight: 400;">Dialog</span></code><span style="font-weight: 400;">,</span><span style="font-weight: 400;"> if your app is active. It will also automatically report button clicks back to the server for Actioned metric conversion tracking. However, it is completely up to you, whether you would like to use this class or not. Let's have an overview of the </span><code><span style="font-weight: 400;">onMessageReceived</span></code><span style="font-weight: 400;"> method:</span></p><ol>
<li data-list-item-id="ebcad445895ab688230877aa5532d0081">
<span style="font-weight: 400;">It calls </span><code><span style="font-weight: 400;">CountlyPush.decodeMessage()</span></code><span style="font-weight: 400;"> to decode a message from the Countly-specific format. In this way, you'll have a method of accessing standard fields, such as a badge, URL, or your custom data keys.</span>
</li>
<li data-list-item-id="e502d3dd201dd77d602711f137a5e2ac7">
<span style="font-weight: 400;">Then it checks if the message has a </span><code><span style="font-weight: 400;">typ</span></code><span style="font-weight: 400;">custom data key, and if it does, it only records the Actioned metric. Let's assume your custom notification is to preload some data from a remote server. Our demo app has a more in-depth scenario for this case.</span>
</li>
<li data-list-item-id="e7cb36a871faf663c0bc1e8cbf2fd2c2c">
<span style="font-weight: 400;">In case the message also has </span><code><span style="font-weight: 400;">anotherActivity</span></code><span style="font-weight: 400;"> custom data key, it creates a </span><code><span style="font-weight: 400;">notificationIntent</span></code><span style="font-weight: 400;"> to launch the activity, named </span><code><span style="font-weight: 400;">AnotherActivity</span></code><span style="font-weight: 400;">. This intent is only used as default content intent for the user tap on a </span><code><span style="font-weight: 400;">Notification</span></code><span style="font-weight: 400;">. It is not used for</span><code><span style="font-weight: 400;">Dialog</span></code><span style="font-weight: 400;">.</span>
</li>
<li data-list-item-id="ec84d46af01a85ff8ac1d5eb8cc0108d3">
<span style="font-weight: 400;">Then the service calls </span><code><span style="font-weight: 400;">CountlyPush.displayMessage()</span></code><span style="font-weight: 400;">to perform a standard Countly notification displaying logic - </span><code><span style="font-weight: 400;">Notification</span></code><span style="font-weight: 400;">,</span><span style="font-weight: 400;"> assuming your app is in the background or not running, and the </span><code><span style="font-weight: 400;">Dialog</span></code><span style="font-weight: 400;"> is in the foreground. Note that this method takes an </span><code><span style="font-weight: 400;">int</span></code><span style="font-weight: 400;"> resource parameter. It must be compatible with the corresponding version of the Android notification small icon.</span>
</li>
</ol><p><span style="font-weight: 400;">Apart from that which is listed above</span>, the SDK also exposes methods <code>CountlyPush.displayNotification()</code> &amp; <code>CountlyPush.displayDialog()</code> <span style="font-weight: 400;">in case you only</span> need <code>Notification</code> and don't want <code>Dialog</code> or vice versa.</p><p><span style="font-weight: 400;">This is an example of a push notification payload sent from the Countly server:</span></p><pre class="wysiwyg-code-block"><code class="language-java json">{
  collapse_key: “collapse_key”, // if present
  time_to_live: 123,
  data: {
    message: “message string”, // if present
    title: “title string”, // if present
    sound: “sound string”, // if present
    badge: 123, // if present
    c.i: “message id string”,
    c.l: “http://message-wide-url”, // if present
    c.m: “http://rich.media.url.jpg”, // if present
    c.s: “true”, // if sound &amp; message absent
    c.b: [ // if present
      {t: “Button 1 title”, l: “http://button.1.url”},
      {t: “Button 2 title”, l: “http://button.2.url”} // if present
    ],
    // any other data properties if present
  }
}
</code></pre><h3 id="h_01KV8CV7KG4SE8AS8WT5TSVKVD">Huawei PushKit</h3><h4 id="h_01KV8CV7KGE5B6FYMJX26AHDM4">Getting Huawei Credentials</h4><p>Assuming you have followed Huawei's guide of <a href="https://developer.huawei.com/consumer/en/doc/distribution/app/agc-help-createapp-0000001146718717" target="_self">setting up an application</a>, next step would be to <a href="https://developer.huawei.com/consumer/en/doc/distribution/app/agc-enable_service#enable-service" target="_self">enable PushKit</a>. Then <a href="https://developer.huawei.com/consumer/en/doc/development/HMS-Guides/push-receipt" target="_self">enable Receipt status</a>:</p><ul>
<li data-list-item-id="ea6c6dd23c43a39e5872f83b846215b51">enter <code>https://YOUR_COUNTLY_SERVER/i/pushes/huawei</code> into the callback address field, while replacing YOUR_COUNTLY_SERVER with actual server address;</li>
<li data-list-item-id="e1135286712bdf1f6456c10d828f9fd18">and enter your certificate in PEM format (only your certificate, without the rest of the chain; usually first one in <code>openssl s_client -connect YOUR_COUNTLY_SERVER:443 -showcerts</code>). </li>
</ul><p><img src="https://support.countly.com/hc/article_attachments/27563968250140" alt="Screenshot_2020-08-25_at_15.52.49.png"></p><p>Then you'd need to get your App ID &amp; App secret from AppGallery Connect -&gt; My Apps:</p><p><img src="https://support.countly.com/hc/article_attachments/27563985042972" alt="Screenshot_2020-08-25_at_15.49.12.png"></p><p>Copy your App ID &amp; the secret and paste it into Countly dashboard :</p><p><img src="https://support.countly.com/hc/article_attachments/27563968252188" alt="Screenshot_2020-08-25_at_16.04.29.png"></p><h4 id="h_01KV8CV7KG9W111CV2DRYNJ58E">Integrating HMS into Your App</h4><p>HMS implementation in Countly SDK looks very much like FCM: add dependencies, add service definition and the service class. Please refer to our <a href="https://github.com/Countly/countly-sdk-android/tree/master/app" target="_self">Demo app</a> for a reference implementation. Assuming you've already integrated <a href="https://developer.huawei.com/consumer/en/doc/development/HMSCore-Guides/android-integrating-sdk-0000001050040084" target="_self">HMS Core</a> into your app, all you need to do is add a dependency into build.gradle (<strong>use latest dependency version!</strong>):</p><pre class="wysiwyg-code-block"><code class="language-java">implementation 'com.huawei.hms:push:4.0.3.301'
</code></pre><p>... add service definition into AndroidManifest.xml:</p><pre class="wysiwyg-code-block"><code class="language-java">&lt;service
    android:name=".DemoHuaweiMessagingService"
    android:exported="false"&gt;
    &lt;intent-filter&gt;
        &lt;action android:name="com.huawei.push.action.MESSAGING_EVENT" /&gt;
    &lt;/intent-filter&gt;
&lt;/service&gt;</code></pre><p>... and the service itself:</p><pre class="wysiwyg-code-block"><code class="language-java">public class DemoHuaweiMessagingService extends HmsMessageService {
    private static final String TAG = "DemoHuaweiMessagingService";

    @Override
    public void onNewToken(String token) {
        super.onNewToken(token);

        CountlyPush.onTokenRefresh(token, Countly.CountlyMessagingProvider.HMS);
    }

    @SuppressLint("LongLogTag")
    @Override
    public void onMessageReceived(RemoteMessage remoteMessage) {
        super.onMessageReceived(remoteMessage);

        Log.d(TAG, "got new message: " + remoteMessage.getDataOfMap());

        // decode message data and extract meaningful information from it: title, body, badge, etc.
        CountlyPush.Message message = CountlyPush.decodeMessage(remoteMessage.getDataOfMap());
        if (message == null) {
            Log.d(TAG, "Not a Countly message");
            return;
        }

        if (message.has("typ")) {
            // custom handling only for messages with specific "typ" keys
            if (message.data("typ").equals("download")) {
                message.recordAction(getApplicationContext());
                return;
            } else if (message.data("typ").equals("promo")) {
                return;
            }
        }

        Intent intent = null;
        if (message.has("another")) {
            intent = new Intent(getApplicationContext(), ActivityExampleOthers.class);
        }
        Boolean result = CountlyPush.displayMessage(getApplicationContext(), message, R.drawable.ic_message, intent);
        if (result == null) {
            Log.i(TAG, "Message doesn't have anything to display or wasn't sent from Countly server, so it cannot be handled by Countly SDK");
        } else if (result) {
            Log.i(TAG, "Message was handled by Countly SDK");
        } else {
            Log.i(TAG, "Message wasn't handled by Countly SDK because API level is too low for Notification support or because currentActivity is null (not enough lifecycle method calls)");
        }
    }
}</code></pre><p>... which is almost identical to the FCM demo service. </p><h2 id="h_01KV8CV7KGFPZ3B49GJMCW4RMR">Customizing Push Messages</h2><h3 id="h_01KV8CV7KGBWWWMS9K5Y5VTF4A">Custom Notification Sound</h3><div class="callout callout--warning"><p>If you would like to use a custom sound in your push notifications, they must be present on the device. They cannot be linked from the internet.</p></div><p><span style="font-weight: 400;">For you to use a custom notification sound, there are 2 things you will need to do.</span></p><p><span style="font-weight: 400;">First, you will need to prepare the URI that will link to the resource on your device. It would look something like this:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">String soundUri = ContentResolver.SCHEME_ANDROID_RESOURCE + "://"+ getApplicationContext().getPackageName() + "/" + R.raw.notif_sound;</code></pre><p><span style="font-weight: 400;">You would then send this URI as part of the push notification, using the "Send sound" field. This should cover devices with the Android SDK version less than 26.</span></p><p><span style="font-weight: 400;">For devices with the SDK version 26+, you will also need to provide this URI during the notification channel setup. It would look something like this:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">AudioAttributes audioAttributes = new AudioAttributes.Builder()
           .setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION)
           .setUsage(AudioAttributes.USAGE_NOTIFICATION)
           .build();

channel.setSound(soundUri, audioAttributes);</code></pre><p>More info about that here: <a href="https://stackoverflow.com/questions/48986856/android-notification-setsound-is-not-working">https://stackoverflow.com/questions/48986856/android-notification-setsound-is-not-working</a></p><h3 id="h_01KV8CV7KGAD6BBGTBZR269X3V">Automatic Message Handling</h3><p><span style="font-weight: 400;">Countly handles most common message handling tasks for you. For example, it generates and shows </span><code><span style="font-weight: 400;">Notification</span></code><span style="font-weight: 400;"> or </span><code><span style="font-weight: 400;">Dialog</span></code><span style="font-weight: 400;"> and tracks conversion rates automatically. In most cases, it’s not necessary for you to know how it works, but if you would like to customize the behavior or exchange it with your own implementation, here is a more in-depth explanation of what it does.</span></p><p><span style="font-weight: 400;">First, the received notification payload is analyzed and, if it's a Countly notification (if it has a </span><code><span style="font-weight: 400;">"c"</span></code><span style="font-weight: 400;"> dictionary in the payload), it processes it. Otherwise, or if the notification analysis says it is a </span><code><span style="font-weight: 400;">Data-only</span></code><span style="font-weight: 400;"> notification (you're the one responsible for message processing), it does nothing.</span></p><p><span style="font-weight: 400;">Next, it automatically makes callbacks to the Countly Messaging server to calculate the number of open push notifications which got open and the number of notifications with positive reactions.</span></p><p><span style="font-weight: 400;">Here are the explanations of common usage scenarios that are handled automatically: </span></p><ul>
<li data-list-item-id="ecd3e2b1a4332c974f67067fd76ef43c2">
<span style="font-weight: 400;">It doesn't do anything, apart from conversion tracking if you specify it as a </span><code><span style="font-weight: 400;">Data-only</span></code><span style="font-weight: 400;"> notification in the dashboard. This effectively sets a special flag in the message payload, so you may process it on your own.</span>
</li>
<li data-list-item-id="ee1cec3b6a89b50c5207e03d13d7ffc91">
<span style="font-weight: 400;">It displays a </span><code><span style="font-weight: 400;">Notification</span></code><span style="font-weight: 400;"> whenever a message arrives, and your application is in the background.</span>
</li>
<li data-list-item-id="e32f27e4a67031e3e1cfa65d98f92b241">
<span style="font-weight: 400;">It displays </span><code><span style="font-weight: 400;">Dialog</span></code><span style="font-weight: 400;"> when a new message arrives, and your application is in the foreground. </span>
</li>
<li data-list-item-id="e46bcf33db4e6ddb6a4844feb74b608d6">
<span style="font-weight: 400;">It displays </span><code><span style="font-weight: 400;">Dialog</span></code><span style="font-weight: 400;"> when a new message with an action arrives (open URL), and the user responds to it by swiping or tapping the notification.</span>
</li>
</ul><p>A <code>Dialog</code> <span style="font-weight: 400;">always has a message, but the set of displayed buttons depends on the message type:</span></p><ul>
<li data-list-item-id="edd8491878f22ea69be90404fb81ac9db"><span style="font-weight: 400;">It displays a single ‘Cancel’ button for notifications without any actions (only a text message).</span></li>
<li data-list-item-id="e92b82b747468dd6a443e3d53c869ca4d">
<span style="font-weight: 400;">For notifications with a </span><strong>URL</strong><span style="font-weight: 400;"> (for instance, you ask the user to open a link to some blog post), it displays both the ‘Cancel’ &amp; ‘Open’ buttons.</span>
</li>
<li data-list-item-id="ee968321b465282890c316705e664a11d"><span style="font-weight: 400;">It displays the corresponding buttons for notifications with custom buttons.</span></li>
</ul><h2 id="h_01KV8CV7KGG02542REVNSF9TR6">Deep Links</h2><p><span style="font-weight: 400;">When using Countly push notifications, you may benefit from Android deep links in your application for the buttons you provide. Those are basically links for specific activities of your application. A link may either be a generic ‘http’ link, such as </span><code><span style="font-weight: 400;">http://www.oneexample.com/survey</span></code><span style="font-weight: 400;">,</span><span style="font-weight: 400;"> or a link with a custom URI (uniform resource indicator) scheme, such as </span><code><span style="font-weight: 400;">otherexample://things</span></code><span style="font-weight: 400;">.</span></p><p><span style="font-weight: 400;">In order for Android deep links to work, you will need to specify the intent filters in your application's manifest for the specific groups of links you would like to use.</span></p><p><span style="font-weight: 400;">A deeper guide on how to configure your application to use deep links may be found </span><a href="https://developer.android.com/training/app-links/deep-linking.html"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;">.</span></p><h2 id="h_01KV8CV7KG9KKPETV3SRG06Z5G">Receiving Data Only Notifications</h2><p><span style="font-weight: 400;">You may also completely disable the push notification handling made by the Countly SDK. To do so, just add </span><code><span style="font-weight: 400;">true</span></code><span style="font-weight: 400;"> to the end of your </span><code><span style="font-weight: 400;">initMessaging()</span></code><span style="font-weight: 400;">call:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance()
    .init(this, "YOUR_SERVER", "APP_KEY", null, DeviceId.Type.ADVERTISING_ID)
    .initMessaging(this, CountlyActivity.class, "PROJECT_NUMBER", Countly.CountlyMessagingMode.TEST, true);

</code></pre><p><span style="font-weight: 400;">This parameter effectively disables any UI interactions and </span><code><span style="font-weight: 400;">Activity</span></code><span style="font-weight: 400;"> instantiation from the Countly SDK. To enable the custom processing of push notifications, you may either register your own </span><code><span style="font-weight: 400;">WakefulBroadcastReceiver</span></code><span style="font-weight: 400;"> or use </span><a href="https://support.count.ly/hc/en-us/articles/360037754031-Android#push-notifications"><span style="font-weight: 400;">our example with the broadcast action</span></a><span style="font-weight: 400;">. Once you have switched off the default push notification UI, please make sure to call </span><code><span style="font-weight: 400;">CountlyMessaging.recordMessageOpen(id)</span></code>whenever a push notification is delivered to your device, and <code>CountlyMessaging.recordMessageAction(id, index)</code><span style="font-weight: 400;">, </span><span style="font-weight: 400;">whenever a user positively reacts to your notification. </span><code><span style="font-weight: 400;">id</span></code><span style="font-weight: 400;"> is a message ID string you may receive from the </span><code><span style="font-weight: 400;">c.i</span></code><span style="font-weight: 400;"> key of the push notification payload. </span><code><span style="font-weight: 400;">index</span></code><span style="font-weight: 400;"> is optional and used to identify the type of action as follows: 0 for the tap on the notification in drawer, 1 for tap on first button of rich push, 2 for tap on the second button if there is any.</span></p><h2 id="h_01KV8CV7KGK19S66A21ADFJ22S">Handling Push Callbacks</h2><p><span style="font-weight: 400;">When receiving a push notification, the user may click the notification directly or they may click the button. When a user clicks anywhere on the push notification, an intent is launched to open the provided link. This may be a web page URL or a deep link. If you have configured your app, so that opening this intent will open an activity of your app, it should be possible to track which button was pressed.</span></p><p><span style="font-weight: 400;">There is also the option to add additional metadata to those intents. The included meta information contains data, such as which button was pressed, which link was given in the notification, the title, and the message of the notification.</span></p><p><span style="font-weight: 400;">This functionality is disabled by default, and the additional metadata might be added as extras to the intent.</span></p><p><span style="font-weight: 400;">In order to enable this functionality, you will need to call the following function before initializing Countly messaging:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().setPushIntentAddMetadata(true);</code></pre><p><span style="font-weight: 400;">To access those extras from the intent, you should use these names:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">ProxyActivity.intentExtraButtonLink
ProxyActivity.intentExtraMessageText
ProxyActivity.intentExtraMessageTitle
ProxyActivity.intentExtraWhichButton</code></pre><p><span style="font-weight: 400;">To read the extra from the intent, you would use something similar to this:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">String buttonUrl = intent.getStringExtra(ProxyActivity.intentExtraButtonLink);</code></pre><div class="callout callout--info"><p><span style="font-weight: 400;">You've probably noticed that we used </span><code><span style="font-weight: 400;">Countly.CountlyMessagingMode.TEST</span></code><span style="font-weight: 400;"> in our example. That is because we are currently building the application only for testing purposes. Countly separates users who run apps built for test and for release. This way you'll be able to test messages before sending them to all your users. When releasing your app, please use </span><code><span style="font-weight: 400;">Countly.CountlyMessagingMode.PRODUCTION</span></code><span style="font-weight: 400;">.</span></p></div><h1 id="h_01KV8CV7KG1N883ZMS5ZY651MT">User Location</h1><p><span style="font-weight: 400;">While integrating this SDK into your application, you might want to track your user location. You could use this information to better know your app’s user base or to send them tailored push notifications based on their coordinates. There are 4 fields that may be provided:</span></p><ul>
<li data-list-item-id="e4e6b55c7945c00077454a7873d769b08"><span style="font-weight: 400;">Country code in the two-letter, ISO standard</span></li>
<li data-list-item-id="ee53efb51486d650e2b7e92652c047ae3"><span style="font-weight: 400;">City name (must be set together with the country code)</span></li>
<li data-list-item-id="ef838da9b776b1cf7e5b83a379ff4f69a">
<span style="font-weight: 400;">Latitude and longitude values separated by a comma, e.g.</span> "56.42345,123.45325"</li>
<li data-list-item-id="e7ba9d4181b1b4e2eb78c6d2e6af7a93b"><span style="font-weight: 400;">Your user’s IP address</span></li>
</ul><h2 id="h_01KV8CV7KGQKT4NHK94VSYDFJJ">Setting Location</h2><p>During init you can set location info that will be sent during the start of the user session:</p><pre class="wysiwyg-code-block"><code class="language-java">config.setLocation(countryCode, city, gpsCoordinates, ipAddress);</code></pre><p>Note that the ipAddress will only be updated if set through the init process.</p><pre class="wysiwyg-code-block"><code class="language-java java">//set user location
String countryCode = "us";
String city = "Houston";
String latitude = "29.634933";
String longitude = "-95.220255";
String ipAddress = null;

Countly.sharedInstance().setLocation(countryCode, city, latitude + "," + longitude, ipAddress);</code></pre><p>When those values are set, a separate request will be created to send them sent. Except for ip address, because Countly Server processes IP address only when starting a session.</p><p>If you don't want to set specific fields, set them to null.</p><h2 id="h_01KV8CV7KGF3DPNESVEMNWQNSZ">Disabling Location</h2><p>Also during init, you can disable location:</p><pre class="wysiwyg-code-block"><code class="language-java">config.setDisableLocation();</code></pre><p>Users might want to opt-out of location tracking. To do so, call:</p><pre class="wysiwyg-code-block"><code class="language-java java">//disable location
Countly.sharedInstance().disableLocation();</code></pre><p><span style="font-weight: 400;">This action will erase the cached location data from the device and the server.</span></p><h1 id="h_01KV8CV7KGRWMNPAE8FX3T7HV3">Remote Config</h1><p><span style="font-weight: 400;">Remote config allows you to modify how your app functions or looks by requesting key-value pairs from your Countly server. The returned values may be modified based on the user profile. For more details, please see the </span><a href="https://resources.count.ly/docs/remote-config"><span style="font-weight: 400;">Remote Config documentation</span></a><span style="font-weight: 400;">.</span></p><h2 id="h_01KV8CV7KGWV5DT0FS52ZBKW79">Automatic Remote Config</h2><p><span style="font-weight: 400;">There are two ways of acquiring remote config data: automatic download or manual request. Automatic remote config has been disabled by default and, therefore, without developer intervention, no remote config values will be requested.</span></p><p><span style="font-weight: 400;">Automatic value download happens when the SDK is initiated or when the device ID is changed. You have to call </span><code><span style="font-weight: 400;">setRemoteConfigAutomaticDownload</span></code><span style="font-weight: 400;"> before init to enable it. As an optional value, you may provide a callback to be informed when the request is finished.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().setRemoteConfigAutomaticDownload(true, new RemoteConfig.RemoteConfigCallback() {
            @Override
            public void callback(String error) {
                if(error == null) {
                    Toast.makeText(activity, "Automatic remote config download has completed", Toast.LENGTH_LONG).show();
                } else {
                    Toast.makeText(activity, "Automatic remote config download encountered a problem, " + error, Toast.LENGTH_LONG).show();
                }
            }
        });
Countly.sharedInstance().init(appC, COUNTLY_SERVER_URL, COUNTLY_APP_KEY);</code></pre><p><span style="font-weight: 400;">If the callback returns a non-null value, you can expect that the request failed and no values were updated.</span></p><p><span style="font-weight: 400;">When performing an automatic update, all locally stored values are replaced with the ones received (all locally stored values are deleted and replaced by new ones). It is possible that a previously valid key will return no value after an update.</span></p><h2 id="h_01KV8CV7KGXFKEMWH8R0SRN36H">Manual Remote Config</h2><p><span style="font-weight: 400;">There are three ways for manually requesting a remote config update: * Manually updating everything * Manually updating specific keys * Manually updating everything except specific keys.</span></p><p><span style="font-weight: 400;">Each of these requests also has a callback. If the callback returns a non-null value, the request will encounter an error and fail.</span></p><p><span style="font-weight: 400;">Functionally, the manual update for </span><span style="font-weight: 400;">everything </span><code><span style="font-weight: 400;">remoteConfigUpdate</span></code><span style="font-weight: 400;"> is</span><span style="font-weight: 400;"> the same as the automatic update - it replaces all stored values with the ones from the server (all locally stored values are deleted and replaced with new ones). The advantage is that you can make the request whenever it is desirable for you. It has a callback to let you know when it has finished.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().remoteConfigUpdate(new RemoteConfig.RemoteConfigCallback() {
            @Override
            public void callback(String error) {
                if(error == null) {
                    Toast.makeText(activity, "Update finished", Toast.LENGTH_SHORT).show();
                } else {
                    Toast.makeText(activity, "Error: " + error, Toast.LENGTH_SHORT).show();
                }
            }
        });</code></pre><p><span style="font-weight: 400;">Or you might only want to update specific key values. To do so, you will need to call </span><code><span style="font-weight: 400;">updateRemoteConfigForKeysOnly</span></code><span style="font-weight: 400;"> with the list of keys you would like to be updated. That list is an array with the string values of those keys. It has a callback to let you know when the request has finished.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().updateRemoteConfigForKeysOnly(new String[]{"aa", "dd"}, new RemoteConfig.RemoteConfigCallback() {
            @Override
            public void callback(String error) {
                if(error == null) {
                    Toast.makeText(activity, "Update with inclusion finished", Toast.LENGTH_SHORT).show();
                } else {
                    Toast.makeText(activity, "Error: " + error, Toast.LENGTH_SHORT).show();
                }
            }
        });</code></pre><p><span style="font-weight: 400;">Or you might want to update all the values except a few defined keys. To do so,  call </span><code><span style="font-weight: 400;">updateRemoteConfigExceptKeys</span></code><span style="font-weight: 400;">. The key list is an array with string values of the keys. It has a callback to let you know when the request has finished.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().updateRemoteConfigExceptKeys(new String[]{"aa", "dd"}, new RemoteConfig.RemoteConfigCallback() {
            @Override
            public void callback(String error) {
                if (error == null) {
                    Toast.makeText(activity, "Update with exclusion finished", Toast.LENGTH_SHORT).show();
                } else {
                    Toast.makeText(activity, "Error: " + error, Toast.LENGTH_SHORT).show();
                }
            }
        });</code></pre><p><span style="font-weight: 400;">When making requests with an "inclusion" or "exclusion" array, if those arrays are empty or null, they will function the same as a simple manual request and will update all the values. This means it will also erase all keys not returned by the server.</span></p><h2 id="h_01KV8CV7KGD4VPRF9SNAVHEAJY">Accessing Remote Config Values</h2><p>To request a stored value, call <code>getRemoteConfigValueForKey</code> with the specified key. If it returns <code>null</code> <span style="font-weight: 400;">then no value was found. The SDK has no knowledge of the returned value type, and therefore, it will return the </span><code><span style="font-weight: 400;">Object</span></code> <span style="font-weight: 400;">. The developer then needs to cast it to the appropriate type. The returned values may also be </span><code><span style="font-weight: 400;">JSONArray</span></code><span style="font-weight: 400;">, </span><code>JSONObject</code>, or just a simple value, such as <code>int</code>.</p><pre class="wysiwyg-code-block"><code class="language-java java">Object value_1 = Countly.sharedInstance().getRemoteConfigValueForKey("aa");
Object value_2 = Countly.sharedInstance().getRemoteConfigValueForKey("bb");
Object value_3 = Countly.sharedInstance().getRemoteConfigValueForKey("cc");
Object value_4 = Countly.sharedInstance().getRemoteConfigValueForKey("dd");

int int_value = (int) value_1;
double double_value = (double) value_2;
JSONArray jArray = (JSONArray) value_3;
JSONObject jobj = (JSONObject) value_4;</code></pre><h2 id="h_01KV8CV7KG8AV9M73EA0EXJW66">Clearing Stored Values</h2><p><span style="font-weight: 400;">At some point, you might like to erase all the values downloaded from the server. You will need to call one function to do so.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().remoteConfigClearValues();</code></pre><h1 id="h_01KV8CV7KGADMBZEJC308H5PZG">User Feedback</h1><p><span style="font-weight: 400;">There are a couple ways of receiving feedback from your users: star-rating dialog, the rating widget and the feedback widgets (survey, nps).</span></p><p><span style="font-weight: 400;">Star-rating dialog allows users to give feedback as a rating from 1 to 5. The rating widget allows users to rate using the same 1 to 5 rating system as well as leave a text comment. Feedback widgets (survey, nps) allow for even more textual feedback from users.</span></p><h2 id="h_01KV8CV7KGQC0KCP6DPQ0K4S13">Ratings</h2><h3 id="h_01KV8CV7KG6V9ZWX6N8K3T0GXF">Star Rating Dialog</h3><p><span style="font-weight: 400;">Star-rating integration provides a dialog for receiving users’ feedback about the application. It contains a title, a simple message explaining its uses, a 1-to-5-star meter for receiving users’ ratings, and a dismiss button in case the user does not want to give a rating.</span></p><p><span style="font-weight: 400;">This star rating has nothing to do with the Google Play Store ratings and reviews. It is just for getting brief feedback from users to be displayed on the Countly dashboard. If the user dismisses the star-rating dialog without providing a rating, the event will not be recorded.</span></p><p><span style="font-weight: 400;">The star-rating dialog's title, message, and dismiss button text may be customized either through the init function or the </span><code><span style="font-weight: 400;">SetStarRatingDialogTexts</span></code><span style="font-weight: 400;"> function. If you don't want to override one of those values, set it to "null".</span></p><pre class="wysiwyg-code-block"><code class="language-java java">//set it through the init function
Countly.sharedInstance().init(context, serverURL, appKey, deviceID, idMode, starRatingLimit, starRatingCallback, "Custom title", "Custom message", "Custom dismiss button text");

//Use the designated function:
Countly.sharedInstance().setStarRatingDialogTexts(context, "Custom title", "Custom message", "Custom dismiss button text");
</code></pre><p><span style="font-weight: 400;">The star-rating dialog can be displayed in 2 ways:</span></p><ul>
<li data-list-item-id="e6c3291245bf22b4d5720b1e4713c2038">Manually by the developer</li>
<li data-list-item-id="e7e0fc2382c37d787c6d4f387e53d3b7b">Automatically, depending on the session count</li>
</ul><p><span style="font-weight: 400;">In order to display the star-rating dialog manually, you must call the </span><code><span style="font-weight: 400;">ShowStarRating</span></code><span style="font-weight: 400;"> function. Optionally, you may provide the callback functions. There is no limit on how many times the star-rating dialog may be displayed manually.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">//show the star rating without a callback
Countly.sharedInstance().showStarRating(context, null);

//show the star rating with a callback
Countly.sharedInstance().showStarRating(context, callback)</code></pre><p><span style="font-weight: 400;">The star-rating dialog will be displayed automatically when an application's session count reaches the specified limit, i.e. once for each new version of the application. This session count limit may be specified upon initial configuration or through the </span><code><span style="font-weight: 400;">SetAutomaticStarRatingSessionLimit</span></code><span style="font-weight: 400;"> function. The default limit is 3. Once the star-rating dialog has been displayed automatically, it will not be displayed again, unless a new app version comes along.</span></p><p><span style="font-weight: 400;">You will need to pass the activity context during init in order to show the automatic star-rating dialog.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">//set the rating limit through the init function
int starRatingLimit = 5;
Countly.sharedInstance().init(context, serverURL, appKey, deviceID, idMode, starRatingLimit, starRatingCallback, starRatingTextTitle, starRatingTextMessage, starRatingTextDismiss);

//set it through the designated function
Countly.sharedInstance().starRatingLimit(context, 5);</code></pre><p><span style="font-weight: 400;">If you would like to enable the automatic star-rating function, use the </span><code><span style="font-weight: 400;">SetIfStarRatingShownAutomatically</span></code><span style="font-weight: 400;"> function, it is disabled by default.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">//enable automatic star rating
Countly.sharedInstance().ratings().setIfStarRatingShownAutomatically(true);

//disable automatic star rating
Countly.sharedInstance().ratings().setIfStarRatingShownAutomatically(false);</code></pre><p><span style="font-weight: 400;">If you would like to have the star rating shown only once per app's lifetime and not for each new version, use the </span><code><span style="font-weight: 400;">SetStarRatingDisableAskingForEachAppVersion</span></code><span style="font-weight: 400;"> function.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">//disable star rating for each new version
Countly.sharedInstance().setStarRatingDisableAskingForEachAppVersion(true);

//enable star rating for each new version
Countly.sharedInstance().setStarRatingDisableAskingForEachAppVersion(false);</code></pre><p><span style="font-weight: 400;">The star-rating callback provides functions for two events. </span><code><span style="font-weight: 400;">OnRate</span></code><span style="font-weight: 400;"> is called when the user chooses a rating. </span><code><span style="font-weight: 400;">OnDismiss</span></code><span style="font-weight: 400;"> is called when the user clicks the back button, clicks outside the dialog, or clicks the "Dismiss" button. The callback provided in the init function is only used when displaying the automatic star rating. Only the provided callback will be used for the manual star rating.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">StarRatingCallback callback = new StarRatingCallback() {
    @Override
    public void OnRate(int rating) {
      //the user rated the app
    }

    @Override
    public void OnDismiss() {
      //the star rating dialog was dismissed
    }
};</code></pre><h3 id="h_01KV8CV7KG5H5T5TYYQXQAA7XG">Rating Widget</h3><p><span style="font-weight: 400;">The rating widget shows a server configured widget to your user devices.</span></p><div class="img-container"><img src="https://support.countly.com/hc/article_attachments/27563985046428" alt="003.png"></div><p><span style="font-weight: 400;">It's possible to configure any of the shown text fields and replace them with a custom string of your choice.</span></p><p><span style="font-weight: 400;">In addition to a 1 to 5 rating, users may also leave a text comment along with an email, should the user desire to be contacted by the app developer.</span></p><p><span style="font-weight: 400;">Trying to show the rating widget is a single call, but, in reality, it’s a two-step process. Before it is displayed, the SDK attempts to contact the server to receive more information regarding the dialog. Therefore, a network connection is needed.</span></p><p><span style="font-weight: 400;">You may try to show the widget after you have initialized the SDK. To do so, you will first need to receive the widget ID from your server:</span></p><div class="img-container"><img src="https://support.countly.com/hc/article_attachments/27563968254108" alt="004.png"></div><p><span style="font-weight: 400;">Using the widget ID, you may call the function to show the widget popup:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">String widgetId = "xxxxx";
String closeButtonText = "Close";
Countly.sharedInstance().ratings().showFeedbackPopup(widgetId, closeButtonText, activity, new FeedbackRatingCallback() {
  @Override
  public void callback(String error) {
    if(error != null){
      Toast.makeText(activity, "Encountered error while showing raging widget dialog: [" + error + "]", Toast.LENGTH_LONG).show();
    }
  }
});</code></pre><h3 id="h_01KV8CV7KGK1A0K7B37CB6FR5W">Manual Rating Reporting</h3><p>You may want to display your own custom UI to query users about the information in the rating widget. In case you do that, you would then report that rating result manually. To do that you would use the following call:</p><pre class="wysiwyg-code-block"><code class="language-java java">String widgetId = "5f15c01425f83c169c33cb65";
int rating = 3;
String email = "foo@bar.garr";
String comment = "Ragnaros should watch out";
Boolean userCanBeContacted = true;
Countly.sharedInstance().ratings().recordManualRating(widgetId, rating, email, comment, userCanBeContacted);</code></pre><h2 id="h_01KV8CV7KGN4RTNZZHEC8MGTJG">Feedback Widget</h2><p>It is possible to display 2 kinds of feedback widgets: <a href="https://support.count.ly/hc/en-us/articles/900003407386-NPS-Net-Promoter-Score-" target="_blank" rel="noopener noreferrer">nps</a> and <a href="https://support.count.ly/hc/en-us/articles/900004337763-Surveys" target="_blank" rel="noopener noreferrer">survey.</a> Both widgets are shown as webviews.</p><p>They both use the same code mechanisms. </p><p>Before any feedback widgets can be shown, you need to create them in your countly dashboard.</p><p>When the widgets are created, you need to use 2 calls in your SDK: one to get all currently available widgets for this user and the second to display a chosen widget.</p><p>To get your available widget list, you would use:</p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().feedback().getAvailableFeedbackWidgets(new RetrieveFeedbackWidgets() {
    @Override public void onFinished(List&lt;CountlyFeedbackWidget&gt; retrievedWidgets, String error) {

    }
});</code></pre><p>From the callback you would get the list of all available widgets that apply to the current device id.</p><p>The objects in the returned list look like this:</p><pre class="wysiwyg-code-block"><code class="language-java">class CountlyFeedbackWidget {
    public String widgetId;
    public FeedbackWidgetType type;
    public String name;
}</code></pre><p>To determine what kind of widget that is, you would check the "type" value. The potential values are:</p><pre class="wysiwyg-code-block"><code class="language-java">FeedbackWidgetType {survey, nps}</code></pre><p>You would then use the widget type and description (which is the same as provided in the dashboard) to decide which widget to show.</p><p>After you have decided which widget you want to display, you would provide that object to the following function:</p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().feedback().presentFeedbackWidget(chosenWidget, context, "Close", new FeedbackCallback() {
    @Override public void onFinished(String error) {

    }
});</code></pre><h3 id="h_01KV8CV7KGJ0CQ4XYN2ZSS4PYZ">Manual Reporting</h3><p>There might be some usecases where you might to use the native UI or a custom UI you have created instead of our webview solution. In those cases you would have to request all the widget related information and then report the result manually.</p><p>For a sample integration, have a look at our sample app in the repo.</p><p>First you would need to retrieve the available widget list with the previously mentioned `getAvailableFeedbackWidgets` call. After that you would have a list of possible `CountlyFeedbackWidget` objects. You would pick the one widget you would want to display.</p><p>Having the `CountlyFeedbackWidget` object of the widget you would want to display, you would use the following call to retrieve the widget information:</p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().feedback().getFeedbackWidgetData(chosenWidget, new RetrieveFeedbackWidgetData() {
    @Override public void onFinished(JSONObject retrievedWidgetData, String error) {

    }
}</code></pre><p>`retrievedWidgetData` would contain a JSON with all of the required information to present the widget yourself.</p><p>After you have collected the required information from your users, you would package the responses into a `Map&lt;String, Object&gt;` and then use it, the widgetInformation and the widgetData to report the feedback result with the following call:</p><pre class="wysiwyg-code-block"><code class="language-java">//this contains the reported results
Map&lt;String, Object&gt; reportedResult = new HashMap&lt;&gt;();

//
// You would fill out the results here. That step is not displayed in this sample
//

//report the results to the SDK
Countly.sharedInstance().feedback().reportFeedbackWidgetManually(widgetToReport, retrievedWidgetData, reportedResult);</code></pre><p>If the user would have closed the widget, you would report that by passaing a "null" reportedResult.</p><p>For more information regarding the returned data structure and how to structure the response, you would look <a href="https://support.count.ly/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts" target="_self">here</a>.</p><h1 id="h_01KV8CV7KGK8XYYNWTWBH2ZXXJ">User Profiles</h1><p><span style="font-weight: 400;">Available with Enterprise Edition, User Profiles is a tool that helps you identify users, their devices, event timelines, and application crash information. User Profiles may contain any information you either collect or is collected automatically by the Countly SDK.</span></p><p><span style="font-weight: 400;">You may send user-related information to Countly and let the Countly dashboard show and segment this data. You may also send a notification to a group of users. For more information about User Profiles, review </span><a href="http://resources.count.ly/docs/user-profiles"><span style="font-weight: 400;">this documentation</span></a><span style="font-weight: 400;">.</span></p><p><span style="font-weight: 400;">You must call the </span><code><span style="font-weight: 400;">Countly.userData.setUserData</span></code><span style="font-weight: 400;"> function in order to provide information regarding the current user. You may call this function by providing a bundle of only the predefined fields, or you may call this function while also providing a second bundle of fields with your custom keys. After you have provided the user profile information, you must save it by calling </span><code><span style="font-weight: 400;">Countly.userData.save()</span></code><span style="font-weight: 400;">.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">//Update the user profile using only predefined fields
Map&lt;String, String&gt; predefinedFields = new HashMap&lt;&gt;();
Countly.userData.setUserData(predefinedFields);
Countly.userData.save()


//Update the user profile using predefined and custom fields
Map&lt;String, String&gt; predefinedFields = new HashMap&lt;&gt;();
Map&lt;String, String&gt; customFields = new HashMap&lt;&gt;();
Countly.userData.setUserData(predefinedFields, customFields);
Countly.userData.save()</code></pre><p>The keys for predefined user data fields are as follows:</p><figure class="wysiwyg-table wysiwyg-table-align-left"><table>
<thead><tr>
<th>Key</th>
<th>Type</th>
<th>Description</th>
</tr></thead>
<tbody>
<tr>
<td>name</td>
<td>String</td>
<td>User's full name</td>
</tr>
<tr>
<td>username</td>
<td>String</td>
<td>User's nickname</td>
</tr>
<tr>
<td>email</td>
<td>String</td>
<td>User's email address</td>
</tr>
<tr>
<td>organization</td>
<td>String</td>
<td>User's organization name</td>
</tr>
<tr>
<td>phone</td>
<td>String</td>
<td>User's phone number</td>
</tr>
<tr>
<td>picture</td>
<td>String</td>
<td>URL to avatar or profile picture of the user</td>
</tr>
<tr>
<td>picturePath</td>
<td>String</td>
<td>Local path to the user's avatar or profile picture</td>
</tr>
<tr>
<td>gender</td>
<td>String</td>
<td>User's gender as M for male and F for female</td>
</tr>
<tr>
<td>byear</td>
<td>String</td>
<td>User's year of birth as integer</td>
</tr>
</tbody>
</table></figure><p><span style="font-weight: 400;">Using "" for strings or a negative number for 'byear' will effectively delete that property.</span></p><p><span style="font-weight: 400;"><strong>You may use any key values to be stored and displayed on your Countly backend for custom user properties. </strong></span><strong>Note: keys with . or $ symbols will have those symbols removed.</strong></p><h2 id="h_01KV8CV7KG46903G7WRXPS50P9">Modifying Data</h2><p><span style="font-weight: 400;">Additionally, you may perform different manipulations on your custom data values, such as incrementing the current value on a server or storing an array of values under the same property.</span></p><p><span style="font-weight: 400;">You will find the list of available methods below:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">//set one custom properties
Countly.userData.setProperty("test", "test");
//increment used value by 1
Countly.userData.increment("used");
//increment used value by provided value
Countly.userData.incrementBy("used", 2);
//multiply value by provided value
Countly.userData.multiply("used", 3);
//save maximal value
Countly.userData.saveMax("highscore", 300);
//save minimal value
Countly.userData.saveMin("best_time",60);
//set value if it does not exist
Countly.userData.setOnce("tag", "test");
//insert value to array of unique values
Countly.userData.pushUniqueValue("type", "morning");
//insert value to array which can have duplocates
Countly.userData.pushValue("type", "morning");
//remove value from array
Countly.userData.pullValue("type", "morning");

//send provided values to server
Countly.userData.save();</code></pre><p>In the end, always call <strong>Countly.userData.save()</strong> to send them to the server.</p><h2 id="h_01KV8CV7KGNPJTYSENWVEXNDP3">Orientation Tracking</h2><p>To record your applications orientation changes, you need to enable it on your init object like:</p><pre class="wysiwyg-code-block"><code class="language-java">config.setTrackOrientationChanges(true);</code></pre><p>You need to add this to all of your activities where you want to track orientation:</p><pre class="wysiwyg-code-block"><code class="language-java">android:configChanges="orientation|screenSize"</code></pre><p>Inside of your manifest, it would look something like this:</p><pre class="wysiwyg-code-block"><code class="language-java">&lt;activity
    android:name=".ActivityExample"
    android:label="@string/activity_name"
    android:configChanges="orientation|screenSize"&gt;
&lt;/activity&gt;</code></pre><p>To finish your setup for orientation tracking, you need to set up the android callback for "onConfigurationChanged". In those you would have to call "Countly.sharedInstance().onConfigurationChanged(newConfig)". You may set it up similarly to this:</p><pre class="wysiwyg-code-block"><code class="language-java java">@Override
public void onConfigurationChanged (Configuration newConfig){
    super.onConfigurationChanged(newConfig);
    Countly.sharedInstance().onConfigurationChanged(newConfig);
}</code></pre><h1 id="h_01KV8CV7KGR9C70WAB67ZPHWSX">Application Performance Monitoring</h1><p>This SDK provides a few mechanisms for APM. To browse some of the provided functionality, check the returned interface from here:</p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().apm()</code></pre><p>While using APM calls, you have the ability to provide trace keys by which you can track those parameters in your dashboard. Those keys have to abide by the following regex:</p><pre class="wysiwyg-code-block"><code class="language-java">/^[a-zA-Z][a-zA-Z0-9_]*$/</code></pre><p>In short, only Latin letters, numbers, and underscores can be used. The key can not start with an underscore or number. The key also has to be shorter than 32 characters.</p><h2 id="h_01KV8CV7KG26CSXNVHFZK70WKD">Custom Traces</h2><p>Currently, you can use custom traces to record the duration of application processes. At the end of them, you can also provide any additionally gathered data.</p><p>The trace key uniquely identifies the thing you are tracking and the same name will be shown in the dashboard. The SDK does not support tracking multiple events with the same key.</p><p>To start a custom trace, use:</p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().apm().startTrace(String traceKey);</code></pre><p>To end a custom trace, use:</p><pre class="wysiwyg-code-block"><code class="language-java">Map&lt;String, Integer&gt; customMetric = new HashMap();
customMetric.put("ABC", 1233);
customMetric.put("C44C", 1337);

Countly.sharedInstance().apm().endTrace(String traceKey, customMetric);</code></pre><p>The provided Map of integer values that will be added to that trace in the dashboard.</p><h2 id="h_01KV8CV7KHTZDFEMSAXAEBQCT1">Network Traces</h2><p>You can use the APM to track your requests.</p><p>Call this just before making your network request:</p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().apm().startNetworkRequest(String networkTraceKey, String uniqueId);</code></pre><p>`NetworkTraceKey` would be a unique identifier of the API endpoint you are targeting. `UniqueId` is an identifier for requests for a specific traceKey. In case you have overlapping network requests, you would have a unique id for each of the requests. `NetworkTraceKey` and `UniqueId` are used as a pair to uniquely identify the request you are making.</p><p>Call this after your network request is done:</p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().apm().endNetworkRequest(String networkTraceKey, String uniqueId, int responseCode, int requestPayloadSize, int responsePayloadSize);</code></pre><p>You would provide the same `NetworkTraceKey` and `UniqueId` as starting the request and then also provided the received response code, sent payload size in bytes, and received payload size in bytes.</p><h2 id="h_01KV8CV7KH6W1ESDYEPETD8ZN8">Automatic Device Traces</h2><p>Currently, the Android SDK provides 3 automatic traces:</p><ul>
<li data-list-item-id="e4be4b13b25221f38f75628523101c6df">App start time</li>
<li data-list-item-id="eb6d4a5b0027ddceadcf25fbe52e91f7a">App time in the background</li>
<li data-list-item-id="e7c85b0d78eed0f1136811f6fa62d1b1f">App time in foreground</li>
</ul><p>To record app start time you need to implement 3 things.</p><p>First, you must enable this feature in config on init:</p><pre class="wysiwyg-code-block"><code class="language-java">config.setRecordAppStartTime(true)</code></pre><p>Second, you must call `Countly.applicationOnCreate();` right after your application classes `onCreate` like:</p><pre class="wysiwyg-code-block"><code class="language-java">public class App extends Application {
    @Override
    public void onCreate() {
        super.onCreate();
        Countly.applicationOnCreate();
        ...
    }
}</code></pre><p>Third, you must initialize countly in your apps Application onStart callback.</p><p>If you do this, you will get the correct on start times.</p><h2 id="h_01KV8CV7KHZKJ6BH37W77VC36T">App Time in Background / Foreground</h2><p>Countly will record the time your users spend in the foreground and background. For this to work, your users need to be given any consent. You also need to provide your Application class to your config object with "setApplication" during init.</p><h1 id="h_01KV8CV7KHPG8CS90QAV3VEQ91">User Consent</h1><p><span style="font-weight: 400;">In an effort to comply with GDPR, starting from 18.04, Countly provides ways to toggle different Countly features on/off depending on the given consent.</span></p><h2 id="h_01KV8CV7KHAVV4BVVZM459BW3X">Setup During Init</h2><p><span style="font-weight: 400;">The requirement for consent is disabled by default. To enable it, you will have to call </span><code><span style="font-weight: 400;">setRequiresConsent</span></code><span style="font-weight: 400;"> with </span><code><span style="font-weight: 400;">true</span></code><span style="font-weight: 400;"> before initializing Countly.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().setRequiresConsent(true);
Countly.sharedInstance().init(appC, COUNTLY_SERVER_URL, COUNTLY_APP_KEY);</code></pre><p><span style="font-weight: 400;">By default, no consent is given. That means that if no consent is enabled, Countly will not work and no network requests related to its features will be sent. When the consent status of a feature is changed, that change will be sent to the Countly server.</span></p><p><span style="font-weight: 400;">For all features, except </span><code><span style="font-weight: 400;">push</span></code><span style="font-weight: 400;">, consent is not persistent and will have to be set each time before Countly init. Therefore, the storage and persistence of the given consent falls on the SDK integrator.</span></p><p><span style="font-weight: 400;">Consent for features may be given and revoked at any time, but if it is given after Countly init, some features may only work in part.</span></p><p><span style="font-weight: 400;">If consent is removed, but the appropriate function can't be called before the app closes, it should be done upon the next app start, so that any relevant server-side features may be disabled (such as the reverse geo IP for location).</span></p><p><span style="font-weight: 400;">Feature names in the Android SDK are stored as static fields in the class called </span><code><span style="font-weight: 400;">CountlyFeatureNames</span></code><span style="font-weight: 400;">.</span></p><p>The current features are:</p><p>* <code>sessions</code> - tracking when, how often and how long users use your app.</p><p>* <code>events</code> - allow sending events to the server.</p><p>* <code>views</code> - allow the tracking of which views user visits.</p><p>* <code>location</code> - allow the sending of location information.</p><p>* <code>crashes</code> - allow the tracking of crashes, exceptions, and errors.</p><p>* <code>attribution</code> - allow tracking of which campaign did the user come from.</p><p>* <code>users</code> - allow the collecting/providing of user information, including custom properties.</p><p>* <code>push</code> - allow push notifications.</p><p>* <code>starRating</code> - allow their rating and feedback to be sent.</p><p>* <code>apm</code> - allow usage of APM features and collection of APM related. data</p><p>* <code>feedback</code> - allow to show the survey and nps feedback widgets.</p><p>* <code>remoteConfig</code> - allow to download remote config values from your server.</p><h2 id="h_01KV8CV7KH6BFTSGB6KWAAMT58">Changing Consent</h2><p><span style="font-weight: 400;">There are 3 ways of changing feature consent:</span></p><ul><li data-list-item-id="ee5ac752aa2b214de8b03f2f96c0c847b">
<code><span style="font-weight: 400;">giveConsent</span></code><span style="font-weight: 400;">/</span><code><span style="font-weight: 400;">removeConsent</span></code><span style="font-weight: 400;"> - gives or removes consent to a specific feature.</span>
</li></ul><pre class="wysiwyg-code-block"><code class="language-java java">// give consent to "sessions" feature
Countly.sharedInstance().giveConsent(new String[]{Countly.CountlyFeatureNames.sessions});

// remove consent from "sessions" feature
Countly.sharedInstance().removeConsent(new String[]{Countly.CountlyFeatureNames.sessions});</code></pre><ul><li data-list-item-id="e410c3b6189f9d4062d1c2769d9a5df6e">
<code>setConsent</code> - set consent to a specific (true/false) value</li></ul><pre class="wysiwyg-code-block"><code class="language-java java">// give consent to "sessions" feature
Countly.sharedInstance().setConsent(new String[]{Countly.CountlyFeatureNames.sessions}, true);

// remove consent from "sessions" feature
Countly.sharedInstance().setConsent(new String[]{Countly.CountlyFeatureNames.sessions}, false);</code></pre><ul><li data-list-item-id="e340506869b4d44279c532ede8300252d">
<code>setConsentFeatureGroup</code> - set consent for a feature group to a specific (true/false) value</li></ul><pre class="wysiwyg-code-block"><code class="language-java java">// prepare features that should be added to the group
String[] groupFeatures = new String[]{ Countly.CountlyFeatureNames.sessions, Countly.CountlyFeatureNames.location };

String groupName = "featureGroup1";

// give consent to "sessions" and "location" feature with a single consent group call
Countly.sharedInstance().setConsentFeatureGroup(groupName, true);

// remove consent from "sessions" and "location" feature with a single consent group call
Countly.sharedInstance().setConsentFeatureGroup(groupName, false);</code></pre><h2 id="h_01KV8CV7KH0AKB9SCHGBGRCGEA">Feature Groups</h2><p><span style="font-weight: 400;">Features may be put into groups. By doing this, you may give/remove consent to multiple features in the same call. They may be created using </span><code><span style="font-weight: 400;">createFeatureGroup</span></code><span style="font-weight: 400;">. Those groups are not persistent and must be created on every restart.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">// prepare features that should be added to the group
String[] groupFeatures = new String[]{ Countly.CountlyFeatureNames.sessions, Countly.CountlyFeatureNames.location };

// create the feature group
Countly.sharedInstance().createFeatureGroup("groupName", groupFeatures);</code></pre><h1 id="h_01KV8CV7KHMVBRWAFDXDFZFEKG">Security and Privacy</h1><h2 id="h_01KV8CV7KHMEFG7RX27NSAKGNJ">Parameter Tamper Protection</h2><p><span style="font-weight: 400;">You may set the optional </span><code><span style="font-weight: 400;">salt</span></code><span style="font-weight: 400;"> to be used for calculating the checksum of requested data which will be sent with each request, using the </span><code><span style="font-weight: 400;">&amp;checksum</span></code><span style="font-weight: 400;"> field. You will need to set exactly the same </span><code><span style="font-weight: 400;">salt</span></code><span style="font-weight: 400;"> on the Countly server. If the </span><code><span style="font-weight: 400;">salt</span></code><span style="font-weight: 400;"> on the Countly server is set, all requests would be checked for the validity of the </span><code><span style="font-weight: 400;">&amp;checksum</span></code><span style="font-weight: 400;"> field before being processed.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().enableParameterTamperingProtection("salt");</code></pre><h2 id="h_01KV8CV7KH3F0RQQHD3BQ2Y4X8">SSL Certificate Pinning</h2><p>Public key and certificate pinning are techniques that improve communication security by eliminating the threat of <a href="https://en.wikipedia.org/wiki/Man-in-the-middle_attack">man-in-the-middle attack (MiM)</a> in SSL connections. </p><p>When you supply a list of acceptable SSL certificates to Countly SDK with either <code>countlyConfig.enablePublicKeyPinning()</code> or <code>countlyConfig.enableCertificatePinning()</code>, it will ensure that connection is made with one of the public keys specified or one of the certificates specified respectively. Using whole certificate pinning is somewhat safer, but using public key pinning is preferred since certificates can be rotated and do expire while public keys don't (assuming you don't change your CA).</p><p>Pinning is done during init through the CountlyConfig object.</p><p>To get the current public key or whole certificate from your server you can use one of these snippets (replace try.count.ly with your server name):</p><pre class="wysiwyg-code-block"><code class="language-java">//get the public key
openssl s_client -connect try.count.ly:443 | openssl x509 -pubkey -noout

//get the list of certificates
openssl s_client -connect try.count.ly:443 -showcerts</code></pre><p>In the certificate case, the first entry would be the certificate for your server (what you need to enter into SDK configuration) and the rest would be the chain of trust to the root certificate authority.</p><p>Here is an example of public key pinning for the <strong>try.count.ly</strong> server.</p><pre class="wysiwyg-code-block"><code class="language-java">//sample certificate for the countly try server
String[] certificates = new String[] {
    "MIIGnjCCBYagAwIBAgIRAN73cVA7Y1nD+S8rToAqBpQwDQYJKoZIhvcNAQELBQAwgY8xCzAJ"
        + "BgNVBAYTAkdCMRswGQYDVQQIExJHcmVhdGVyIE1hbmNoZXN0ZXIxEDAOBgNVBAcTB1"
        + "NhbGZvcmQxGDAWBgNVBAoTD1NlY3RpZ28gTGltaXRlZDE3MDUGA1UEAxMuU2VjdGln"
        + "byBSU0EgRG9tYWluIFZhbGlkYXRpb24gU2VjdXJlIFNlcnZlciBDQTAeFw0yMDA2MD"
        + "EwMDAwMDBaFw0yMjA5MDMwMDAwMDBaMBUxEzARBgNVBAMMCiouY291bnQubHkwggEi"
        + "MA0GCSqGSIb3DQEBAQUAA4IBDwAwggEKAoIBAQCl9zmATVRwrGRtRQJcmBmA+zc/ZL"
        + "io3YfkwXO2w8u9lnw60J4JpPNn9OnGcxdM+sqbXKU3jTdjY4j3yaA6NlWibq2jU2x6"
        + "HT2sS+I5gFFE/6tO53WqjoMk48i3FkyoJDittwtQrVaRGcP8RjJH0pfXaP+JLrLAgg"
        + "HuW3tCFqYzkWi3uLGVjQbSIRNiXsM3FI0UMEa/x1I3U4hLjMjH28KagZbZLWnHOvks"
        + "AvGLg3xQkS+GSQ+6ARZ2/bGh5O9q4hCCCk0/PpwAXmrOnWtwrNuwHcCDOvuB22JxLd"
        + "t8jQDYrjwtJIvq4Yut8FQPv/75SKoETWWHyxe0x5NsB34UwA/BAgMBAAGjggNsMIID"
        + "aDAfBgNVHSMEGDAWgBSNjF7EVK2K4Xfpm/mbBeG4AY1h4TAdBgNVHQ4EFgQU8uf/ND"
        + "Rt8cu+AwARVIGXPMfxGbQwDgYDVR0PAQH/BAQDAgWgMAwGA1UdEwEB/wQCMAAwHQYD"
        + "VR0lBBYwFAYIKwYBBQUHAwEGCCsGAQUFBwMCMEkGA1UdIARCMEAwNAYLKwYBBAGyMQ"
        + "ECAgcwJTAjBggrBgEFBQcCARYXaHR0cHM6Ly9zZWN0aWdvLmNvbS9DUFMwCAYGZ4EM"
        + "AQIBMIGEBggrBgEFBQcBAQR4MHYwTwYIKwYBBQUHMAKGQ2h0dHA6Ly9jcnQuc2VjdG"
        + "lnby5jb20vU2VjdGlnb1JTQURvbWFpblZhbGlkYXRpb25TZWN1cmVTZXJ2ZXJDQS5j"
        + "cnQwIwYIKwYBBQUHMAGGF2h0dHA6Ly9vY3NwLnNlY3RpZ28uY29tMB8GA1UdEQQYMB"
        + "aCCiouY291bnQubHmCCGNvdW50Lmx5MIIB9AYKKwYBBAHWeQIEAgSCAeQEggHgAd4A"
        + "dQBGpVXrdfqRIDC1oolp9PN9ESxBdL79SbiFq/L8cP5tRwAAAXJwTJ0kAAAEAwBGME"
        + "QCIEErTN/aGJ8LV9brGklKeGAXMg1EN/FUxXDu13kNfXhcAiBrKMYe+W4flPyuLNm5"
        + "jp6FJwtUTZPNpZ+TmM40dRdwjQB0AN+lXqtogk8fbK3uuF9OPlrqzaISpGpejjsSwC"
        + "BEXCpzAAABcnBMncsAAAQDAEUwQwIfEYSpsSDtKpmj9ZmRWsx73G622N74v09JDjzP"
        + "bkg9RQIgUelIqSwqu69JanH7losrqTTsjwNv+3QJBNJ6GxJKkh0AdgBvU3asMfAxGd"
        + "iZAKRRFf93FRwR2QLBACkGjbIImjfZEwAAAXJwTJ0YAAAEAwBHMEUCIQCMBaaQAoua"
        + "97R+z2zONMUq1XsDP5aoAiutZG4XxuQ6wAIgW1p6XS3az4CCqjwbDKxL9qEnw8fWd+"
        + "yLx2skviSsTS0AdwApeb7wnjk5IfBWc59jpXflvld9nGAK+PlNXSZcJV3HhAAAAXJw"
        + "TJ1PAAAEAwBIMEYCIQDg1YFbJPPKDIyrFZJ9rtrUklkh2k/wpgwjDuIp7tPtOgIhAL"
        + "dZl9s/qISsFm2E64ruYbdE4HKR1ZJ0zbIXOZcds7XXMA0GCSqGSIb3DQEBCwUAA4IB"
        + "AQB2Ar1h2X/S4qsVlw0gEbXO//6Rj8mTB4BFW6c5r84n0vTwvA78h003eX00y0ymxO"
        + "i5hkqB8gd1IUSWP1R1ijYtBVPdFi+SsMjUsB5NKquQNlWpo0GlFjRlcXnDC6R6toN2"
        + "QixJb47VM40Vmn2g0ZuMGfy1XoQKvIyRosT92jGm1YcF+nLEHBDr+89apZ8sUpFfWo"
        + "AnCom+8sBGwje6zP10eBbprHyzM8snvdwo/QNLAzLcvVNKP+Sr4H7HKzec3g1+THI0"
        + "M72TzoguJcOZQEI6Pd+FIP5Xad53rq4jCtRGwYrsieH49a3orBnkkJvUKni+mtkxMb"
        + "PTJ7eeMmX9g/0h"
};

CountlyConfig countlyConfig = new CountlyConfig(getApplicationContext(), "c4608d0a021b1cef0f8cb031f51200e9cbe48dd4", "https://try.count.ly");
countlyConfig.enablePublicKeyPinning(certificates);
Countly.sharedInstance().init(countlyConfig);</code></pre><p>In case you get a <code>CertificateException</code> with <code>"Public keys didn't pass checks"</code> that means the certificate or public key for the reached server did not match to any one of the provided ones. Usually, it means that your provided certificate is wrong.</p><p>In case you encounter some other certificate or SSL related exception, <a href="https://developer.android.com/training/articles/security-ssl" target="_blank" rel="noopener noreferrer">here </a>is a list of the common reasons for issues.</p><p>In case of those issues, sometimes a good way of exploring the cause of the problem further is the same openssl certificate command:</p><pre class="wysiwyg-code-block"><code class="language-java">openssl s_client -connect try.count.ly:443 -showcerts</code></pre><p>It's error codes can sometimes lead you to a solution.</p><p>A common issue, which can be encountered is that the server's certificate does not contain the full chain of trust in it and it shows only 1 entry. In such cases, <a href="https://serverfault.com/questions/875297/verify-return-code-21-unable-to-verify-the-first-certificate-lets-encrypt-apa" target="_blank" rel="noopener noreferrer">this</a> may be helpful.</p><h2 id="h_01KV8CV7KH818YJ868T85XGE7T">Using Proguard</h2><p><span style="font-weight: 400;">Proguard obfuscates the OpenUDID &amp; Countly Messaging classes. If you use OpenUDID or Countly Messaging in your application, you will need to add the following lines to your Proguard rules file:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">-keep class org.openudid.** { *; }
-keep class ly.count.android.sdk.** { *; }</code></pre><p>More info can be found <a href="https://developer.android.com/studio/build/shrink-code#keep-code" target="_blank" rel="noopener noreferrer">here</a>.</p><h1 id="h_01KV8CV7KHVVCP2NS6JKKPBYDZ">Other Features and Notes</h1><h2 id="h_01KV8CV7KHT7AQ1AZ0GK6B4NTW">SDK Config Parameters Explained</h2><p>These are the methods that lets you set values in your Countly config object:</p><ul>
<li data-list-item-id="efd74453752d10cf29cdc42033d54af5e">
<strong>setContext(Context context)</strong> - Mandatory. Sets Android context.</li>
<li data-list-item-id="e1a529696d813a9f9abee5b045fffaeb3">
<strong>setServerURL(String serverURL)</strong> - Mandatory. Sets the URL of the Countly server to submit data to.</li>
<li data-list-item-id="e29408d8e13fc4c0341b6a5510961fa5d">
<strong>setAppKey(String appKey)</strong> - Mandatory. Sets the app key for the application being tracked.</li>
<li data-list-item-id="eb068d61695fcb5fa02cc8d3c59883137">
<strong>setDeviceId(String deviceID)</strong> - Sets the unique ID for the device the app is running on. Null means that Countly will use OpenUDID or Google Advertising ID.</li>
<li data-list-item-id="e2774af1638d2d3153d30aea052b5c4a3">
<strong>setIdMode(DeviceId.Type idMode)</strong> - Deprecated. Use setIdMode(DeviceIdType idMode) instead.</li>
<li data-list-item-id="efc8163ff818ec92604f1c68a8417135d">
<strong>setIdMode(DeviceIdType idMode)</strong> - Sets the device ID generation strategy Countly should use (OpenUDID or Google Advertising ID).</li>
<li data-list-item-id="e1706756dc295a4fcd91f5e53bcce858b">
<strong>setStarRatingSessionLimit(int starRatingLimit)</strong> - Sets the limit after how many sessions the automatic star rating dialog is shown.</li>
<li data-list-item-id="e29746d7b1da0475189f2ff7132025a28">
<strong>setStarRatingCallback(StarRatingCallback starRatingCallback)</strong> - Sets the callback function that will be called from the automatic star rating dialog.</li>
<li data-list-item-id="ee3238473f6b613705de92eca4b32e3ad">
<strong>setStarRatingTextTitle(String starRatingTextTitle)</strong> - Sets the title text for the star rating dialogs.</li>
<li data-list-item-id="e546e9351319dc9a9a5356783aacf31ad">
<strong>setStarRatingTextMessage(String starRatingTextMessage)</strong> - Sets the message text for the star rating dialogs.</li>
<li data-list-item-id="e479b9a3aecbeda889bb47d52b6bf288b">
<strong>setStarRatingTextDismiss(String starRatingTextDismiss)</strong> - Sets the dismiss button text for the star rating dialogs.</li>
<li data-list-item-id="ee44cdafb4a343b9311cde583031131d1">
<strong>setLoggingEnabled(boolean enabled)</strong> - Enables or disables internal debugging logs.</li>
<li data-list-item-id="ed3d456eed863ae6da50b63a0c6ef3b6b">
<strong>enableCrashReporting()</strong> - Enables uncaught crash reporting.</li>
<li data-list-item-id="e8c1fdcdc34b2a7535b1fc4e090363c21">
<strong>setViewTracking(boolean enable)</strong> - Enables or disables automatic view tracking.</li>
<li data-list-item-id="efa341b7370daa587362aafc841d49df3">
<strong>setAutoTrackingUseShortName(boolean enable)</strong> - Enables or disables the use of short names for automatic activity tracking.</li>
<li data-list-item-id="ec8b488bafaf3feb796b0f926b91a02f0">
<strong>setAutomaticViewSegmentation(Map&lt;String, Object&gt; segmentation)</strong> - Sets the automatic view segmentation.</li>
<li data-list-item-id="e5afb257336ef06e668051973db66b4bb">
<strong>setAutoTrackingExceptions(Class[] exceptions)</strong> - Sets activities to be excluded from automatic view tracking.</li>
<li data-list-item-id="e7286c7ce4344c69dcbd120baa45a0d2d">
<strong>addCustomNetworkRequestHeaders(Map&lt;String, String&gt; customHeaderValues)</strong> - Adds custom header key/value pairs to each request.</li>
<li data-list-item-id="e715ccf598d9b61a601bd507d4e9c0aaf">
<strong>setPushIntentAddMetadata(boolean enable)</strong> - Enables or disables adding metadata to push intents.</li>
<li data-list-item-id="e3ce1b78ddbd081b57ae9b7e2be77beb2">
<strong>setRemoteConfigAutomaticDownload(boolean enabled, RemoteConfig.RemoteConfigCallback callback)</strong> - If enabled, automatically downloads the newest remote config values.</li>
<li data-list-item-id="ebd8062304b52d9010c902a3fb0e25512">
<strong>setRequiresConsent(boolean shouldRequireConsent)</strong> - Set if consent should be required.</li>
<li data-list-item-id="e4920024b573dc58c3133a830a756337d">
<strong>setConsentEnabled(String[] featureNames)</strong> - Sets which features are enabled in case consent is required.</li>
<li data-list-item-id="e53003084ba7c358eee0e75c86afedfee">
<strong>setHttpPostForced(boolean isForced)</strong> - Set the override for forcing to use HTTP POST for all connections to the server.</li>
<li data-list-item-id="eae2f6ad9b459e4bfee1263077fe95e5d">
<strong>enableTemporaryDeviceIdMode()</strong> - Enable temporary device ID mode.</li>
<li data-list-item-id="ee509373c00470c92d09157b48c8ddc75">
<strong>setCrashFilterCallback(CrashFilterCallback callback)</strong> - Set crash filter callback.</li>
<li data-list-item-id="e00e30392e1796ca072303f79f49fac69">
<strong>setParameterTamperingProtectionSalt(String salt)</strong> - Set parameter tampering protection salt.</li>
<li data-list-item-id="e57347b90d56df2229fad697406f20d94">
<strong>setTrackOrientationChanges(boolean shouldTrackOrientation)</strong> - Set track orientation changes.</li>
<li data-list-item-id="ee6fe4d00b2352a6631e142989cf63c8d">
<strong>setRecordAllThreadsWithCrash()</strong> - Set record all threads with crash.</li>
<li data-list-item-id="e67e3f78b0c292deb5b831ca56a160334">
<strong>setEnableAttribution()</strong> - Enables or disables attribution.</li>
<li data-list-item-id="e83ada945f19e7c69b02135776079c371">
<strong>enablePublicKeyPinning()</strong> - Allows public key pinning by providing a list of SSL certificates.</li>
<li data-list-item-id="e08465ce873b9a02e3d16284e7feabebf">
<strong>enableCertificatePinning()</strong> - Allows certificate pinning by providing a list of SSL certificates.</li>
<li data-list-item-id="e112793dec8ab49720cc8c116a55c1077">
<strong>setShouldIgnoreAppCrawlers()</strong> - Specifies if the Countly SDK should ignore app crawlers.</li>
<li data-list-item-id="ec85857ec8646baef37648be215ea48d8">
<strong>setAppCrawlerNames()</strong> - Specifies the names of app crawlers to be ignored.</li>
<li data-list-item-id="e9ec161e130e1d6feb79a3bc324a8b79d">
<strong>setEventQueueSizeToSend()</strong> - Sets the threshold for event grouping.</li>
<li data-list-item-id="e09ca574b1ed964f9fa1947a2b28aae32">
<strong>enableManualSessionControl()</strong> - Enables manual session control.</li>
<li data-list-item-id="e469c2a4cc7246f858ff9fec5b8d1a63e">
<strong>setCustomCrashSegment()</strong> - Sets custom crash segmentation information to be added to all recorded crashes.</li>
<li data-list-item-id="e3ecd0a6979d20a7e2c9001a271969f8c">
<strong>setRecordAllThreadsWithCrash()</strong> - Sets record all threads with crash.</li>
<li data-list-item-id="e6ba2a200ddf8d4c0f6985ef18c668bc5">
<strong>checkForNativeCrashDumps(boolean checkForDumps)</strong> - Set the check for native crash dumps.</li>
<li data-list-item-id="e218d36da9f745c0598607212b8203d46">
<strong>setUpdateSessionTimerDelay(int delay)</strong> - Sets the interval for the automatic session update calls (min value 1 sec, max value 10 min).</li>
<li data-list-item-id="edcd22f29f5eae0545396a4ba36ab3fbc">
<strong>setCountlyStore(CountlyStore store)</strong> - Sets the Countly store for use during testing.</li>
<li data-list-item-id="ef93b8274b6b1a41286d6a19a73c3075f">
<strong>setDisableUpdateSessionRequests(boolean disable)</strong> - Disables periodic session time updates.</li>
<li data-list-item-id="ed0ce94663be3d0ba7dc82c04d631db89">
<strong>setIfStarRatingDialogIsCancellable(boolean isCancellable)</strong> - Sets if the star rating dialog is cancellable.</li>
<li data-list-item-id="e3c4289cf99777d8f6167d2d926088f21">
<strong>setIfStarRatingShownAutomatically(boolean isShownAutomatically)</strong> - Sets if the star rating should be shown automatically.</li>
<li data-list-item-id="ea624cdc076e2999b7bce4c1eb4f21f73">
<strong>setStarRatingDisableAskingForEachAppVersion(boolean disableAsking)</strong> - Sets if the star rating is shown only once per app lifetime.</li>
<li data-list-item-id="e316992973bceb20702e6864df29b7c22">
<strong>setApplication(Application application)</strong> - Sets the link to the application class.</li>
<li data-list-item-id="e39b5497ee95d0588f09f086a74da4f4d">
<strong>setRecordAppStartTime(boolean recordAppStartTime)</strong> - Enables the recording of the app start time.</li>
<li data-list-item-id="e1a71124efd8796ae652602c71b6b0938">
<strong>setDisableLocation()</strong> - Disables location tracking.</li>
<li data-list-item-id="ec1cd9190ad2ec9d4f43da951e46515b4">
<strong>setLocation(String country_code, String city, String gpsCoordinates, String ipAddress)</strong> - Sets location parameters.</li>
<li data-list-item-id="ebcb8728c0f245fbd77c228afb56ba318">
<strong>setMetricOverride(Map&lt;String, String&gt; providedMetricOverride)</strong> - Sets the metrics you want to override or additional custom metrics you want to provide.</li>
<li data-list-item-id="ec35e7615ca530956924b40e4fbbad8b0">
<strong>setAppStartTimestampOverride(long appStartTimestampOverride)</strong> - Overrides the app start timestamp.</li>
<li data-list-item-id="ee45b51e20523b1951e670742325f1c52">
<strong>enableManualAppLoadedTrigger()</strong> - Enables manual trigger of the moment when the app has finished loading.</li>
<li data-list-item-id="e8e7c6caf85ea27c63bfd014bab34f402">
<strong>enableManualForegroundBackgroundTriggerAPM()</strong> - Enables manual control of triggers.</li>
<li data-list-item-id="e6d7b610c27963b56672f16f9902a3eeb">
<strong>setLogListener(ModuleLog.LogCallback logCallback)</strong> - Adds a log callback that duplicates all logs done by the SDK.</li>
<li data-list-item-id="eb648f6f42371c5d9f3d7211d2eb81014">
<strong>setMaxRequestQueueSize(int newMaxSize)</strong> - Sets the new maximum size for the request queue.</li>
<li data-list-item-id="e84c4b566d6ee4c2aaecd8444ae1c9ecb">
<strong>setDirectAttribution(String campaignType, String campaignData)</strong> - Reports direct user attribution.</li>
<li data-list-item-id="ee981459d8e7ad84b6de3f1e46ab8ea54">
<strong>setIndirectAttribution(Map&lt;String, String&gt; attributionValues)</strong> - Reports indirect user attribution.</li>
<li data-list-item-id="ea1c815bd0d1475e438891b3c1584538c">
<strong>setUserProperties(Map&lt;String, Object&gt; userProperties)</strong> - Provides user properties that would be sent as soon as possible.</li>
<li data-list-item-id="ee90e01df370c1262f5554ccbff190dfb">
<strong>enableExplicitStorageMode()</strong> - If this mode is enabled then the SDK not write the request and event queues to disk until the explicit write signal is given.</li>
</ul><h2 id="h_01KV8CV7KHEXMBDNAHV4XGV9GJ">Setting Event Queue Threshold</h2><p>Events get grouped together and are sent either every minute or after the unsent event count reaches a threshold. By default it is 10. If you would like to change this, call:</p><pre class="wysiwyg-code-block"><code class="language-java">config.setEventQueueSizeToSend(6);</code></pre><h2 id="h_01KV8CV7KHQW7QFBZF77REM4M9">Checking If the SDK Has Been Initialized</h2><p><span style="font-weight: 400;">In case you would like to check if init has been called, you may use the following function:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().isInitialized();</code></pre><h2 id="h_01KV8CV7KHS6EA6FZTCM0TQDRZ">Attribution</h2><p><a href="https://support.count.ly/hc/en-us/articles/360037639271-Attribution-Analytics">Countly Attribution Analytics</a> allows you to measure your marketing campaign performance by attributing installs from specific campaigns. This feature is available for the Enterprise Edition, but currently server side support for this is limited.</p><p><span style="font-weight: 400;"><strong>For more information about how to set up your campaigns, please </strong></span><a href="https://support.count.ly/hc/en-us/articles/360037639271-Attribution-Analytics"><span style="font-weight: 400;"><strong>review this documentation</strong></span></a><span style="font-weight: 400;"><strong>.</strong></span></p><p><span style="font-weight: 400;"><strong>To report install attribution, you would perform the following request:</strong></span></p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().attribution().recordDirectAttribution("countly", "{'cid':'campaign_id', 'cuid':'campaign_user_id'}");</code></pre><p><span style="font-weight: 400;"><strong>In the place of "campaign_id" you would put your retrieved campaign ID value, and in place of "campaign_user_id" you would put your campaign user ID.</strong></span></p><p><span style="font-weight: 400;"><strong>For information on how to get these install attribution values, we recommend looking into </strong></span><a href="https://developer.android.com/reference/com/android/installreferrer/api/InstallReferrerClient" target="_blank" rel="noopener noreferrer"><span style="font-weight: 400;"><strong>"InstallReferrerClient".</strong></span></a><span style="font-weight: 400;"></span></p><p><span style="font-weight: 400;"><strong>If you would want to record the advertising ID of the user, you would execute the following code with the retrieved value:</strong></span></p><pre class="wysiwyg-code-block"><code class="language-java">Map&lt;String, String&gt; attributionValues = new HashMap&lt;&gt;();
attributionValues.put(AttributionIndirectKey.AdvertisingID, "valid_advertising_id_value");
Countly.sharedInstance().attribution().recordIndirectAttribution(attributionValues);</code></pre><p> </p><h2 id="h_01KV8CV7KHJAMT83NG6Q8S1AH9">Forcing HTTP POST</h2><p>If the data sent to the server is short enough, the SDK will use HTTP GET requests. To override that behavior so that HTTP POST requests are used in all cases, you will need to set "setHttpPostForced" flag as true in your init config.</p><pre class="wysiwyg-code-block"><code class="language-java java">// enable it at your init config
CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
config.setHttpPostForced(true);

// or set it to false
config.setHttpPostForced(false);
</code></pre><h2 id="h_01KV8CV7KHC2114Y8AHRHVRPSX">Custom HTTP Header Values</h2><p><span style="font-weight: 400;">In case you would like to add custom header key/value pairs to each request sent to the Countly server, you may make the following call:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">HashMap&lt;String, String&gt; customHeaderValues = new HashMap&lt;&gt;();
customHeaderValues.put("foo", "bar");

Countly.sharedInstance().addCustomNetworkRequestHeaders(customHeaderValues);</code></pre><p><span style="font-weight: 400;">The provided values will override any previously stored value pairs. In case you would like to erase any previously stored pairs, provide </span><code><span style="font-weight: 400;">null</span></code><span style="font-weight: 400;">.</span></p><h2 id="h_01KV8CV7KHYW8XGPGSGCCJA99S">Custom Metrics</h2><p>During some specific circumstances, like beginning a session or requesting remote config, the SDK is sending device metrics.</p><p>It is possible for you to either override the sent metrics (like the application version for some specific variant) or provide either your own custom metrics. If you are providing your own custom metrics, you would need your own custom plugin server-side which would interpret it appropriately. If there is no plugin to handle those custom values, they will be ignored.</p><pre class="wysiwyg-code-block"><code class="language-java">//provide custom metric values
Map&lt;String, String&gt; metricOverride = new HashMap&lt;&gt;();
metricOverride.put("SomeKey", "123");
metricOverride.put("_app_version", "custom_version-123");

setMetricOverride(metricOverride);</code></pre><h2 id="h_01KV8CV7KH55TTWCSWPJR6D02W">Receiving and Showing Badge Numbers from Push Notifications</h2><p><span style="font-weight: 400;">While showing badges isn't supported natively for versions before Android O, there are some devices and launchers that support it. Therefore, you may want to implement such a feature in your app. However, not all devices will support badges.</span></p><p><span style="font-weight: 400;">While creating a new message in the messaging overview and preparing its content, there is an optional prompt called "Add iOS badge". You may use this prompt to also send badges to Android devices.</span></p><div class="img-container"><img src="https://count.ly/images/guide/5fbc4a2-Ekran_Resmi_2017-01-27_07.15.34.png"></div><p><span style="font-weight: 400;">In order to receive this badge number in your application, you must subscribe to the broadcasts about received messages. There you will be informed about all received push notifications using Message and the bundle. The badge number is sent with the key "badge". You may use it to extract the badge number from the bundle received and then use it to display badge numbers with your implementation of choice.</span></p><p><span style="font-weight: 400;">In the example below, we use a badge library called </span><a href="https://github.com/leolin310148/ShortcutBadger"><span style="font-weight: 400;">ShortcutBadger</span></a><span style="font-weight: 400;">, which is used for showing badge notifications on Android devices. You can reach instructions on how to implement it into your Android project </span><a href="https://github.com/leolin310148/ShortcutBadger#usage" target="_blank" rel="noopener noreferrer">here</a><span style="font-weight: 400;">.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">/** Register for broadcast action if you need to be notified when Countly message received */
messageReceiver = new BroadcastReceiver() {
    @Override
    public void onReceive(Context context, Intent intent) {
        Message message = intent.getParcelableExtra(CountlyMessaging.BROADCAST_RECEIVER_ACTION_MESSAGE);
        Log.i("CountlyActivity", "Got a message with data: " + message.getData());

        //Badge related things
        Bundle data = message.getData();
        String badgeString = data.getString("badge");
        try {
            int badgeCount = Integer.parseInt(badgeString);

            boolean succeded = ShortcutBadger.applyCount(getApplicationContext(), badgeCount);
            if(!succeded) {
                Toast.makeText(getApplicationContext(), "Unable to put badge", Toast.LENGTH_SHORT).show();
            }
        } catch (NumberFormatException exception) {
            Toast.makeText(getApplicationContext(), "Unable to parse given badge number", Toast.LENGTH_SHORT).show();
        }
    }
};
IntentFilter filter = new IntentFilter();
filter.addAction(CountlyMessaging.getBroadcastAction(getApplicationContext()));
registerReceiver(messageReceiver, filter);</code></pre><h2 id="h_01KV8CV7KH8QY2NVSHHKCSSYWV">Checking If onStart Has Been Called</h2><p><span style="font-weight: 400;">For some applications, there might a use case where the developer would like to check if the Countly SDK </span><code><span style="font-weight: 400;">onStart</span></code><span style="font-weight: 400;"> function has been called. To do so, they may use the following call:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().hasBeenCalledOnStart();</code></pre><h2 id="h_01KV8CV7KH716ZQJBFSH738APR">Ignoring App Crawlers</h2><p><span style="font-weight: 400;">Sometimes server data might be polluted with app crawlers which are not real users, and you would like to ignore them. Starting from the 17.05 release, it's possible to ignore app crawlers by filtering on the app level. The current version does that, using device names. Internally, the Countly SDK has a list of crawler device names. If a device name matches one from that list, no information is sent to the server.</span></p><p><span style="font-weight: 400;">At the moment, that list has only one entry: "Calypso AppCrawler". In the future we might add more crawler device names if such are reported. If you have encountered a crawler that is not on that list, and you would like to ignore it, you may add it to your SDK list yourself by calling </span><code><span style="font-weight: 400;">addAppCrawlerName</span></code><span style="font-weight: 400;">.</span></p><p><span style="font-weight: 400;">Currently, the SDK ignores crawlers by default. If you would like to change this setting, use </span><code><span style="font-weight: 400;">ifShouldIgnoreCrawlers</span></code><span style="font-weight: 400;">. If you would like to check if the current device was detected as a crawler, use </span><code><span style="font-weight: 400;">isDeviceAppCrawler</span></code><span style="font-weight: 400;">. Detection is done in the init function, meaning you would have to add the crawler names before that and perform the check after.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">//set that the sdk should ignore app crawlers
Countly.sharedInstance().ifShouldIgnoreCrawlers(true);

//set that the sdk should not ignore app crawlers
Countly.sharedInstance().ifShouldIgnoreCrawlers(false);

//add another app crawler device name to ignore
Countly.sharedInstance().addAppCrawlerName("App crawler");

//returns true if this device is detected as a app crawler and false otherwise
Countly.sharedInstance().isDeviceAppCrawler();f</code></pre><h2 id="h_01KV8CV7KHYKMZVZGC5955CJR8">Interacting with the Internal Request Queue</h2><p>When recording events or activities, the requests don't always get sent immediately. Events get grouped together and sometimes there is no connection to the server and the requests can't be sent.</p><p>There are two ways how to interact with this request queue at the moment. </p><p>You can force the SDK to try to send the requests immediately:</p><pre class="wysiwyg-code-block"><code class="language-java">//Doing internally stored requests
Countly.sharedInstance().doStoredRequests();</code></pre><p>This way the SDK will not wait for its internal triggers and it will try to empty the queue on demand.</p><p>There are some circumstances where you would want to delete all stored requests. Then you would call:</p><pre class="wysiwyg-code-block"><code class="language-java">//Delete all stored requests in queue
Countly.sharedInstance().flushRequestQueues();</code></pre><h2 id="h_01KV8CV7KH13A85YNBWPR2TS5S">Direct Request</h2><p><span style="font-weight: 400;">This feature allows you to create custom functionality or implement features that the SDK might be lacking at that moment.</span></p><p><span style="font-weight: 400;">This feature should not be used lightly as improper usage can lead to problems.</span></p><p><span style="font-weight: 400;">This exposes a call where you can provide custom key/value pairs with </span><code><span style="font-weight: 400;">Map&lt;String, String&gt;</span></code><span style="font-weight: 400;">. These will be added to a base request created by the SDK. The base parameters will have things like time-related fields, device ID, app key, checksums, etc. These base parameters are protected fields and can't be overridden.</span></p><p><span style="font-weight: 400;">If consent would be required then the SDK will make sure that any consent has been given. The SDK will not perform any additional consent checks. It is up to the developer to make sure that they have the right consent to record the information they are trying to record.</span></p><p><span style="font-weight: 400;">These key/value pairs should be of simple string or stringified JSON. The simplest way to pass a stringified JSON is to create a JSONObject/JSONArray and call the toString() function on it to convert it to a stringified JSON.</span><br> </p><pre class="wysiwyg-code-block"><code class="language-java">Map&lt;String, String&gt; requestMap = new HashMap&lt;&gt;();
requestMap.put("city", "Istanbul");
requestMap.put("country_code", "TR");
requestMap.put("ip_address", "41.0082,28.9784");

try {
    JSONObject event = new JSONObject();
    event.putOpt("key", "test");
    event.putOpt("count", "5");
    event.putOpt("sum", "2");
    event.putOpt("dur", "2000");

    JSONObject ffJson = new JSONObject();
    ffJson.putOpt("type", "FF");
    ffJson.putOpt("start_time", 123456789);
    ffJson.putOpt("end_time", 123456789);

    JSONObject skipJson = new JSONObject();
    skipJson.putOpt("type", "skip");
    skipJson.putOpt("start_time", 123456789);
    skipJson.putOpt("end_time", 123456789);

    JSONObject resumeJson = new JSONObject();
    resumeJson.putOpt("type", "resume_play");
    resumeJson.putOpt("start_time", 123456789);
    resumeJson.putOpt("end_time", 123456789);

    JSONArray trickPlay = new JSONArray();
    trickPlay.put(ffJson);
    trickPlay.put(skipJson);
    trickPlay.put(resumeJson);

    JSONObject segmentation = new JSONObject();
    segmentation.putOpt("trickplay", trickPlay);
    event.putOpt("segmentation", segmentation);

    JSONArray events = new JSONArray();
    events.put(event);
    requestMap.put("events",events.toString());
} catch (JSONException e) {
    e.printStackTrace();
}
Countly.sharedInstance().requestQueue().addDirectRequest(requestMap);</code></pre><h2 id="h_01KV8CV7KHFNMQFHSNJXTBRS5S">Explicit Storage Mode</h2><p>In some scenarios you might prefer your app to perform less writes to the devices storage. This mode exists for these scenarios.</p><p>If this mode is enabled then the SDK's request queue and event queue will be kept only in memory and will not be persisted to storage when changes occur. For those changes to be persisted, the host app has to give an explicit signal.</p><p>Using this mode has a high risk of data loss and data duplication in case the persistance synchronization is not implemented correctly. </p><p>This mode is enable during init with the following config option:</p><pre class="wysiwyg-code-block"><code class="language-java">config.enableExplicitStorageMode();</code></pre><p>To write the memory queues to storage you would use the following call:</p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().requestQueue().esWriteCachesToPersistence();</code></pre><h1 id="h_01KV8CV7KHWN6W3EFGTEW0344N">FAQ</h1><h2 id="h_01KV8CV7KHKCJSF8JCZBM0TXT4">What Information is Collected by the SDK</h2><p>The following description mentions data that is collected by SDK's to perform their functions and implement the required features. Before any of it is sent to the server, it is stored locally.</p><p>* When sending any network requests to the server, the following things are sent in addition of the main data:<br>- Timestamp of when the request is creted<br>- Current hour<br>- Current day of week<br>- Current timezone<br>- SDK version<br>- SDK name</p><p>* If sessions are used then it would record the session start time, end time and duration</p><p>* If sessions are used then also device metrics are collected which contains:<br>- Device model<br>- Device type (phone, tablet, etc)<br>- Screen resolution<br>- Screen density<br>- OS name<br>- OS version<br>- App version<br>- Locale identifier<br>- Carrier name</p><p>* The current device orientation</p><p>* When generating a device ID, if no custom ID is provided, the SDK will use:<br>- Secure.ANDROID_ID as the default ID and advertising id as a fallback devices ID</p><p>* If push notification are used:<br>- The devices push notification token<br>- If the user clicks on the notification then the time of the click and on which button the user has clicked on </p><p>* If automatic view tracking is enabled, it will collect:<br>- activity class name </p><p>* If feedback or rating widgets are used, it will collect the users input and time of the widgets completion</p><p>* When events are recorded, the time of when the event is recorded, will be collected</p><p>* If the consent feature is used, the SDK will collect and send what consent has been given to the SDK or removed from the SDK</p><p>* If crash tracking is enabled, it will collect the following information at the time of the crash:<br>- OS name<br>- OS version<br>- Device model<br>- Device architecture<br>- Device resolution<br>- App version<br>- Time of the crash<br>- Crash stacktrace<br>- Error description<br>- Total RAM<br>- Currently used RAM<br>- Total disk size<br>- Currently used disk size<br>- Device battery level<br>- Device orientation<br>- If there is a network connection<br>- If the app is in the background<br>- How long has the application been running<br>- If the device has been rooted</p><p>Any other information like data in custom events, location, user profile information or other manual requests depends on what the developer decides to provide and is not collected by the SDK itself.</p><h2 id="h_01KV8CV7KHYDM415SV4EHZNGH9">How can I build the Android SDK?</h2><p><span style="font-weight: 400;">If you need to customize our Android SDK to fit your needs, you may find it </span><a href="https://github.com/Countly/countly-sdk-android"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;"> among our Countly Github repositories as an Android Studio project. Modules included in the project are:</span></p><figure class="wysiwyg-table wysiwyg-table-align-left"><table>
<thead><tr>
<th>Module Name</th>
<th>Description</th>
</tr></thead>
<tbody>
<tr>
<td><code>sdk</code></td>
<td>Countly Android SDK.</td>
</tr>
<tr>
<td><code>app</code></td>
<td>Sample app to test <code>sdk</code>
</td>
</tr>
<tr>
<td><code>sdk-native</code></td>
<td>Module needed for <a href="https://resources.count.ly/docs/countly-sdk-for-android#section-native-c-crash-reporting">Native C++ crash reporting</a>
</td>
</tr>
<tr>
<td><code>app-native</code></td>
<td>Sample app to test <code>sdk-native</code>
</td>
</tr>
</tbody>
</table></figure><p><span style="font-weight: 400;">Recently, Android Studio versions have a </span><a href="https://github.com/Countly/countly-sdk-android/issues/96#issuecomment-492327285"><span style="font-weight: 400;">bug</span></a><span style="font-weight: 400;"> which</span><span style="font-weight: 400;"> you may encounter when building your project in Studio. If you see a build error such as </span><code><span style="font-weight: 400;">SIMPLE: Error configuring</span></code><span style="font-weight: 400;">,</span><span style="font-weight: 400;"> please check your text view for the build Gradle output. If you see this error </span><code><span style="font-weight: 400;">CMake was unable to find a build program corresponding to "Ninja". CMAKE_MAKE_PROGRAM is not set</span></code><span style="font-weight: 400;">,</span><span style="font-weight: 400;"> then you need to make </span><code><span style="font-weight: 400;">ninja</span></code><span style="font-weight: 400;"> available in your </span><span style="font-weight: 400;">PATH</span><span style="font-weight: 400;">. If you are using </span><code><span style="font-weight: 400;">cmake</span></code><span style="font-weight: 400;"> embedded in Studio, </span><code><span style="font-weight: 400;">ninja</span></code><span style="font-weight: 400;"> may be found in the </span><code><span style="font-weight: 400;">&lt;sdk_location&gt;/cmake/&lt;cmake_version&gt;/bin</span></code><span style="font-weight: 400;"> directory.</span></p><p><span style="font-weight: 400;">There is a build step for the </span><code><span style="font-weight: 400;">sdk-native</span></code><span style="font-weight: 400;"> module which takes place outside of Studio. You may find the related code and build scripts in </span><code><span style="font-weight: 400;">sdk-native/src/cpp_precompilation</span></code><span style="font-weight: 400;">. We are working on building a breakpad library with an appropriate ndk version to integrate this step into your Studio build. Meanwhile, it seems OK to use the library files in </span><code><span style="font-weight: 400;">sdk-native/src/main/jniLibs/</span></code><span style="font-weight: 400;"> that are externally built.</span></p><h2 id="h_01KV8CV7KHNKXVBPP8B2AVK5X0">Which Operating Systems are Supported?</h2><p>Our Android SDK should be able support Android based operating systems without issues. It should also work without any major issues on devices that don't have Google services, for example, on Huawei devices which have the HarmonyOS operating system.</p><h2 id="h_01KV8CV7KH6RA78397DCEV04A9">Is it Possible to Use Android SDK with Another Crash SDK?</h2><p>It should be fine to use Countly together with another crash SDK. If you would like to track caught exception, you would just pass them to both SDKs. When catching uncaught exceptions with both, there are some uncertainties. Although in Android there can be only one uncaught exception handler, you can save the previous handler and when receiving an uncaught exception, pass it also to the saved one. We can't be certain how other SDKs are implemented or if the OS would give enough time to propagate the exception through all handlers. Therefore, if you want to use Countly with another crash SDK, we advise to initialize Countly as the last one.</p><h2 id="h_01KV8CV7KH37R5EXXPCE0EJQ9J">How Can I Tell Which Countly Android SDK Version I am Using?</h2><p>The Countly class has a public static string called <code>COUNTLY_SDK_VERSION_STRING</code> that contains the current SDK version. You can access it by calling <code>Countly.COUNTLY_SDK_VERSION_STRING</code>. It would return something similar to "20.11.10".</p>