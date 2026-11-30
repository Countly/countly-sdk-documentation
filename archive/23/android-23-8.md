---
title: "Android (23.8)"
id: 26446610705049
url: https://support.countly.com/hc/en-us/articles/26446610705049-Android-23-8
section: "SDK Archive"
edited_at: 2026-05-19T12:56:41Z
---

<p><span style="font-weight: 400;">This document will guide you through the process of Countly SDK installation and it applies to version 23.8.X</span></p><div class="callout callout--info"><p>Click <a href="https://support.count.ly/hc/en-us/articles/360037236571-Downloading-and-Installing-SDKs#android-sdk" target="_self" rel="undefined">here, </a>to access the documentation for older SDK versions.</p></div><p>The Countly Android SDK requires a minimum Android version of 4.2.x (API Level 17). You can take a look at our sample application in the <a href="https://github.com/Countly/countly-sdk-android" target="_self">Github repo</a>. It shows how most of the functionalities can be used.</p><h1 id="h_01HAVQDM5SZRDX323EDDTNNMEF">Adding the SDK to the Project</h1><p><span style="font-weight: 400;">You need to use the MavenCentral repository to download the SDK package. If it is not included in your project, include it, with the following code:</span></p><pre class="wysiwyg-code-block"><code class="language-auto">buildscript {
    repositories {
        mavenCentral()
    }
}</code></pre><p><span style="font-weight: 400;">Now, add the Countly SDK dependency (</span><strong>use the latest SDK version currently available from gradle, not specifically the one shown in the sample below</strong><span style="font-weight: 400;">).</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">dependencies {
    implementation 'ly.count.android:sdk:23.8.0'
}</code></pre><h1 id="h_01HAVQDM5SKEGK68HD5082KAZH">SDK Integration</h1><p>Before you can use any functionality, you have to initiate the SDK. That can be done either in your <code>Application</code> subclass (preferred), or from your main activity <code>onCreate</code> method.</p><h2 id="h_01HAVQDM5SPR8WSAQ76DEREE2E">Minimal Setup</h2><p>The shortest way to initiate the SDK is with this call:</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.sharedInstance().init(new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));</code></pre><p><span style="font-weight: 400;">It is there that you provide the Android context, your appKey, and your Countly server URL. Please check </span><a href="https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#acquiring-your-application-key-and-server-url"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;"> for more information on how to acquire your application key (APP_KEY) and server URL.</span></p><p>To configure the SDK during init, a config object called "CountlyConfig" is used. Configuration is done by creating such an object and then calling it's provided function calls to enable the functionality that you need. Afterwards, the particular config object is provided to the "init" method.<span style="font-weight: 400;"></span></p><div class="callout callout--info"><p>If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from <a href="https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#how-to-validate-your-countly-integration" target="blank">here</a>.</p></div><h2 id="h_01HAVQDM5S6PHPV8SAQ32HDXXT">SDK Logging</h2><p><span style="font-weight: 400;">The first thing you should do while integrating our SDK is enable logging. If logging is enabled, then our SDK will print out debug messages about its internal state and encountered problems. Those messages may be screened in logcat and may use Android's internal log calls.</span></p><p>Call <code>setLoggingEnabled</code> on the config class to enable logging:</p><pre class="wysiwyg-code-block"><code class="language-auto">CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
config.setLoggingEnabled(true);</code></pre><p>For more information on where to find the SDK logs you can check the documentation <a href="https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#finding-sdk-logs" target="blank">here</a>.</p><h2 id="h_01HAVQDM5SCJ6J2H4ATE3WMFV1">Device ID</h2><p><span style="font-weight: 400;">All tracked information is tied to a "device ID". A device ID is a unique identifier for your users.</span></p><p><span style="font-weight: 400;">One of the first things you'll need to decide is which device ID generation strategy to use. There are several options defined below:</span></p><p><span style="font-weight: 400;">The easiest method is letting the Countly SDK seamlessly handle the device ID on its own. You may then use the following calls. It will use the default strategy, which currently is OpenUDID.</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
Countly.sharedInstance().init(config);</code></pre><p><span style="font-weight: 400;">You may specify the device ID by yourself if you have one (it has to be unique for each device). It may be an email or some other internal ID used by your other systems.</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
config.setDeviceId("YOUR_DEVICE_ID");
Countly.sharedInstance().init(config);</code></pre><pre class="wysiwyg-code-block"><code class="language-auto java"> </code></pre><h2 id="h_01HAVQDM5SXG0Q4MRTDYXJRA8H">Adding callbacks</h2><p>After the <code>Countly.sharedInstance().init(...)</code><span style="font-weight: 400;">call, you'll need to add the following calls to all your activities:</span></p><ul>
<li data-list-item-id="e154f6bc9573e0a7dd3f83a4b2c422ecf">Call <code>Countly.sharedInstance().onStart(this)</code> in onStart, where <code>this</code> is a link to the current Activity.</li>
<li data-list-item-id="ef612f40adac8daebc4881b57e5c68c4a">Call <code>Countly.sharedInstance().onStop()</code> in onStop.</li>
<li data-list-item-id="e287ec467f65abf63d47855cdfed54c5b">Call <code>Countly.sharedInstance().onConfigurationChanged(newConfig)</code> in onConfigurationChanged if you want to track the orientation changes.</li>
</ul><p><span style="font-weight: 400;">If the "onStart" and "onStop" calls are not added, some functionalities will not work, e.g. automatic sessions will not be tracked. The Countly "onStart" has to be called in the activities "onStart" function, it cannot be called in "onCreate" or in any other place, otherwise, the application will receive exceptions.</span></p><div class="img-container"><img src="https://count.ly/images/guide/283f96f-activity_lifecycle.png"></div><h2 id="h_01HAVQDM5SZSAZR4ZRD4Q1F1RR">Required App Permissions</h2><p><span style="font-weight: 400;">Additionally, ensure the </span><em><span style="font-weight: 400;">INTERNET</span></em><span style="font-weight: 400;"> and </span><em><span style="font-weight: 400;">ACCESS_NETWORK_STATE</span></em><span style="font-weight: 400;"> permissions are set if there aren’t any, in your manifest file. Those calls should look something like this:</span></p><pre class="wysiwyg-code-block"><code class="language-auto">&lt;uses-permission android:name="android.permission.INTERNET"/&gt;
&lt;uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" /&gt;</code></pre><h1 id="h_01HAVQDM5SSRZASQPBFV5YG0QV">Crash Reporting</h1><p><span style="font-weight: 400;">The Countly SDK for Android has the ability to collect </span><a href="http://resources.count.ly/docs/introduction-to-crash-reporting-and-analytics"><span style="font-weight: 400;">crash reports</span></a><span style="font-weight: 400;">,</span><span style="font-weight: 400;"> which you may examine and resolve later on the server.</span></p><p>In the SDK all crash-related functionality can be browsed from the returned interface on:</p><pre class="wysiwyg-code-block"><code class="language-auto java">Countly.sharedInstance().crashes()</code></pre><h2 id="h_01HAVQDM5S4J1CPZM9S6V1XWGG">Automatic Crash Handling</h2><p>To enable automatic crash reporting, call the following function on the config object. <span style="font-weight: 400;">After init, this will enable crash reporting, which will automatically catch uncaught Java exceptions. </span>They will be sent to the dashboard once the app is launched again and the SDK is initiated.</p><pre class="wysiwyg-code-block"><code class="language-auto java">config.enableCrashReporting();</code></pre><h2 id="h_01HAVQDM5S32DXG50VTJWQ8XJY">Automatic Crash Report Segmentation</h2><p><span style="font-weight: 400;">You may add a key/value segment to crash reports. For example, you could set which specific library or framework version you used in your app. You may then figure out if there is any correlation between the specific library or another segment and the crash reports.</span></p><p><span style="font-weight: 400;">Use the following function for this purpose:</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">config.setCustomCrashSegment(Map&lt;String, String&gt; segments)</code></pre><h2 id="h_01HAVQDM5S5JQR96A55W4WA3ZQ">Handled Exceptions</h2><p><span style="font-weight: 400;">You might catch an exception or similar error during your app’s runtime.</span></p><p><span style="font-weight: 400;">You may also log these handled exceptions to monitor how and when they are happening with the following command:</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">Countly.sharedInstance().crashes().recordHandledException(Exception exception);</code></pre><p><span style="font-weight: 400;">If you have handled an exception and it turns out to be fatal to your app, you may use this call:</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">Countly.sharedInstance().crashes().recordUnhandledException(Exception exception);</code></pre><h2 id="h_01HAVQDM5S4VR5M3H2GCMCY8S8">Crash Breadcrumbs</h2><p>Throughout your app you can leave crash breadcrumbs which would describe previous steps that were taken in your app before the crash. After a crash happens, they will be sent together with the crash report.</p><p>Following the command adds crash breadcrumb:</p><pre class="wysiwyg-code-block"><code class="language-auto java">Countly.sharedInstance().crashes().addCrashBreadcrumb(String record) </code></pre><h2 id="h_01HAVQDM5TQA2GG1ST6KSP2W56">Crash Filtering</h2><p>There might be cases where a crash could contain sensitive information. For such situations, there is a crash filtering option. You can provide a callback which will be called every time a crash is recorded. It gets the string value of the crash, which would be sent to the server, and should return "true" if the crash should not be sent to the server:</p><pre class="wysiwyg-code-block"><code class="language-auto">config.setCrashFilterCallback(new CrashFilterCallback() {
    @Override
    public boolean filterCrash(String crash) {
        //returns true if the crash should be ignored
        return crash.contains("secret");
    }
})</code></pre><h2 id="h_01HAVQDM5TH6A662XBT0WZ7B7Y">Recording all threads</h2><p>If you would like to record the state of all other threads during an uncaught exception or during the recording of a handled exception, you can call this during init:</p><pre class="wysiwyg-code-block"><code class="language-auto">config.setRecordAllThreadsWithCrash();</code></pre><h2 id="h_01HAVQDM5TFKEHBN5G8J9VSP37">Native C++ Crash Reporting</h2><div class="callout callout--warning"><p>Due to the limitations of the <code>dump_syms</code> binary, C++ symbol extraction and automatic upoload of them is only supported on Linux devices.</p></div><p><span style="font-weight: 400;">Countly uses </span><a href="https://github.com/google/breakpad"><span style="font-weight: 400;">Google's Breakpad open source library</span></a><span style="font-weight: 400;"> to be able to report crashes that occurred within the C++ components of your application, assuming there are any. Breakpad provides:</span></p><ul>
<li data-list-item-id="edbca31acbc440925440b5ee61c7066b1">
<span style="font-weight: 400;">a tool for creating symbol files from your object files (</span><code><span style="font-weight: 400;">dump_syms</span></code><span style="font-weight: 400;">)</span>
</li>
<li data-list-item-id="e12b19bd9674f0a09bbe818b63016ab37"><span style="font-weight: 400;">the ability to detect and record crashes via compact minidump files (crash handler)</span></li>
<li data-list-item-id="e1fef84301a9316a83c3cb7f78c13931f"><span style="font-weight: 400;">a tool for generating human readable stack traces by using symbol files and crash minidump files.</span></li>
</ul><div class="img-container"><img src="https://count.ly/images/guide/7cbb985-breakpad.png"></div><p><span style="font-weight: 400;">Countly provides the </span><a href="https://github.com/Countly/countly-sdk-android/tree/master/sdk-native"><span style="font-weight: 400;">sdk_native</span></a><span style="font-weight: 400;"> Android library to add crash handler to your native code and create crash minidump files. The SDK will check for those minidump files and send them automatically to your Countly server upon application start. You would download </span><code><span style="font-weight: 400;">sdk_native</span></code><span style="font-weight: 400;"> from the MavenCentral repository and include it in your project, similar to how you included our SDK (please change the </span><code><span style="font-weight: 400;">LATEST_VERSION</span></code><span style="font-weight: 400;"> below by checking our Maven </span><a href="https://search.maven.org/artifact/ly.count.android/sdk"><span style="font-weight: 400;">page</span></a><span style="font-weight: 400;">, currently 20.11.12):</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">// build gradle file

repositories {
    mavenCentral()
}

dependencies {
    implementation 'ly.count.android:sdk-native:LATEST_VERSION'
}</code></pre><p><span style="font-weight: 400;">Then call our init method as early as possible in your application life cycle to be able to catch crashes that occur during initialization:</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">import ly.count.android.sdknative.CountlyNative;

CountlyNative.initNative(getApplicationContext());</code></pre><p><code>getApplicationContext()</code> is needed to determine a storage place for minidump files.</p><h2 id="h_01HAVQDM5TVAQT2CSB5JN46Y1P">Symbolication</h2><p><span style="font-weight: 400;">You may create Breakpad symbol files yourself and upload them to your Countly server using our UI. They will be needed to create stack traces from minidump files. Countly also developed a Gradle plugin to automate this process. To use the upload plugin in Studio, you first need to include it (the LATEST_VERSION is currently 20.11.12):</span></p><h3 id="h_01HAVQDM5TDW9QZDBDY4PWKSBV">Automatic symbol file upload</h3><pre class="wysiwyg-code-block"><code class="language-auto java">apply plugin: ly.count.android.plugins.UploadSymbolsPlugin

buildscript {
    repositories {
        mavenCentral()
    }
    // for LATEST_VERSION check &lt;https://search.maven.org/artifact/ly.count.android/sdk&gt;
    dependencies {
        classpath group: 'ly.count.android', 'name': 'sdk-plugin', 'version': 'LATEST_VERSION'
    }
}</code></pre><p><span style="font-weight: 400;">Then you will need to configure a Gradle Countly block for the plugin:</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">countly {
    server "https://YOUR_SERVER"
    app_key "YOUR_APP_KEY"  
}</code></pre><p>Next, you will have two new Gradle tasks available to you: <code>uploadJavaSymbols</code> and <code>uploadNativeSymbols</code>. <code>uploadJavaSymbols</code> is for uploading the <code>mapping.txt</code> file generated by Proguard. After building your project, you may run these tasks through Studio's Gradle tool window (1). They will be available under your app (2) and grouped as Countly tasks (3).</p><div class="img-container"><img src="https://count.ly/images/guide/6ddc195-Selection_006.png"></div><p>Another option is to run them from the command line:</p><pre class="wysiwyg-code-block"><code class="language-auto java">./gradlew uploadNativeSymbols

// or if you have subprojects

./gradlew :project-name:uploadNativeSymbols</code></pre><p><span style="font-weight: 400;">You may also configure your build so these tasks will run after every build (leave out the task which is not required for you):</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">tasks.whenTaskAdded { task -&gt;
    if (task.name.startsWith('assemble')) {
        //this would upload your Java mapping file
        task.dependsOn('uploadJaveSymbols')

        //this would upload your native (c++) symbols
        task.dependsOn('uploadNativeSymbols')
    }
}</code></pre><p><span style="font-weight: 400;">In addition, you may also override some default values in the Countly block in an effort to specify your server and app info.</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">countly {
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
  </code></pre><p><span style="font-weight: 400;">It is possible that two of these properties will need to be configured manually: </span><code><span style="font-weight: 400;">dumpSymsPath</span></code><span style="font-weight: 400;"> and </span><code><span style="font-weight: 400;">nativeObjectFilesDir</span></code><span style="font-weight: 400;">. The plugin assumes you will run the task after a release build. To test it for debug builds, please change </span><code><span style="font-weight: 400;">nativeObjectFilesDir</span></code><span style="font-weight: 400;"> to </span><code><span style="font-weight: 400;">"intermediates/cmake/debug/obj"</span></code><span style="font-weight: 400;"> (or to wherever your build process puts .so files under the build directory).</span></p><p><span style="font-weight: 400;">We created a </span><a href="https://github.com/Countly/countly-sdk-android/tree/master/app-native"><span style="font-weight: 400;">sample app</span></a><span style="font-weight: 400;"> in our github repo that demonstrates both how to use SDK-native and our upload plugin.</span></p><h1 id="h_01HAVQDM5T91A747VG56537NN9">Events</h1><p><span style="font-weight: 400;">An</span><a href="http://resources.count.ly/docs/custom-events"><span style="font-weight: 400;"> event</span></a><span style="font-weight: 400;"> is any type of action that you can send to a Countly instance, e.g. purchases, changed settings, view enabled, and so on. This way it's possible to get much more information from your application compared to what is sent from the Android SDK to the Countly instance by default.</span></p><p>All data passed to the Countly server via the SDK or API should be in UTF-8.</p><p> </p><p>In the SDK all event-related functionality can be browsed from the returned interface on:</p><pre class="wysiwyg-code-block"><code class="language-auto java">Countly.sharedInstance().events()</code></pre><p> </p><p>When providing segmentation for events, the only valid data types are: "String", "Integer", "Double" and "Boolean". All other types will be ignored.</p><h2 id="h_01HAVQDM5TT3KRX8YBCCFZ8RKG">Recording Events</h2><p><span style="font-weight: 400;">We have provided an example of recording a </span><strong>purchase</strong><span style="font-weight: 400;"> event below. Here is a quick summary of the information with which each usage will provide us:</span></p><ul>
<li data-list-item-id="eb43549bb4b7440e7c2df820f4562f9c4">Usage 1: how many times the <strong>purchase</strong> event occurred.</li>
<li data-list-item-id="e707a531eea395e45f8329c29be8d40d7">Usage 2: how many times the <strong>purchase</strong> event occurred + the total amount of those purchases.</li>
<li data-list-item-id="e2f541214aa85aa3942b466ccb0fd8f3b">Usage 3: how many times the <strong>purchase</strong> event occurred + <span style="font-weight: 400;">from which countries and application versions those purchases were made.</span>
</li>
<li data-list-item-id="e36ba9decb370edacabbff042fbb7ae7b">Usage 4: how many times the <strong>purchase</strong> event occurred + <span style="font-weight: 400;">the total amount, both of which are also available, segmented into countries and application versions.</span>
</li>
<li data-list-item-id="edda6055d8f361dd1477fce7c315835f9">Usage 5: how many times the <strong>purchase</strong> event occurred + <span style="font-weight: 400;">the total amount, both of which are also available, segmented into countries and application versions + the total duration of those events.</span>
</li>
</ul><p><strong>1. Event key and count</strong></p><pre class="wysiwyg-code-block"><code class="language-auto java">Countly.sharedInstance().events().recordEvent("purchase", 1);</code></pre><p><strong>2. Event key, count, and sum</strong></p><pre class="wysiwyg-code-block"><code class="language-auto java">Countly.sharedInstance().events().recordEvent("purchase", 1, 0.99);</code></pre><p><strong>3. Event key and count with segmentation(s)</strong></p><pre class="wysiwyg-code-block"><code class="language-auto java">HashMap&lt;String, String&gt; segmentation = new HashMap&lt;String, Object&gt;();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");

Countly.sharedInstance().events().recordEvent("purchase", segmentation, 1);</code></pre><p><strong>4. Event key, count, and sum with segmentation(s)</strong></p><pre class="wysiwyg-code-block"><code class="language-auto java">HashMap&lt;String, String&gt; segmentation = new HashMap&lt;String, Object&gt;();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");

Countly.sharedInstance().events().recordEvent("purchase", segmentation, 1, 0.99);</code></pre><p><strong>5. Event key, count, sum, and duration with segmentation(s)</strong></p><pre class="wysiwyg-code-block"><code class="language-auto java">HashMap&lt;String, String&gt; segmentation = new HashMap&lt;String, Object&gt;();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");

Countly.sharedInstance().events().recordEvent("purchase", segmentation, 1, 0.99, 60);</code></pre><p><span style="font-weight: 400;">Those are only a few examples of what you can do with events. You may extend those examples and use Country, app_version, game_level, time_of_day, and any other segmentation that will provide you with valuable insights.</span></p><h2 id="h_01HAVQDM5T2DRTGX5JCCG4FY7A">Timed Events</h2><p><span style="font-weight: 400;">It's possible to create timed events by defining a start and a stop moment.</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">String eventName = "Some event";

//start some event
Countly.sharedInstance().events().startEvent(eventName);
//wait some time

//end the event
Countly.sharedInstance().events().endEvent(eventName);</code></pre><p><span style="font-weight: 400;">You may also provide additional information when ending an event. However, in that case, you have to provide the segmentation, count, and sum. The default values for those are "null", 1 and 0.</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">String eventName = "Some event";

//start some event
Countly.sharedInstance().events().startEvent(eventName);
//wait some time

Map&lt;String, String&gt; segmentation = new HashMap&lt;&gt;();
segmentation.put("wall", "orange");

//end the event while also providing segmentation information, count and sum
Countly.sharedInstance().events().endEvent(eventName, segmentation, 4, 34);
</code></pre><p>You may cancel the started timed event in case it is not relevant anymore:</p><pre class="wysiwyg-code-block"><code class="language-auto java">//start some event
Countly.sharedInstance().events().startEvent(eventName);
//wait some time

//cancel the event
Countly.sharedInstance().events().cancelEvent(eventName);</code></pre><h2 id="h_01HAVQDM5TXYJ82VFC7D3XKWK1">Past Events</h2><p>In the previous examples, the event creation time is recorded once the event is created.</p><p>In some use cases, you might want to cache and store events by yourself and then record them in the SDK with a past timestamp. The timestamp is a Unix timestamp stored in milliseconds. For that you would use:</p><pre class="wysiwyg-code-block"><code class="language-auto java">Countly.sharedInstance().events().recordPastEvent(key, segmentation, count, sum, dur, timestamp)</code></pre><h1 id="h_01HAVQDM5T14975HJ27TKPN43E">Sessions</h1><h2 id="h_01HAVQDM5TPNFY7Z7RNWANTVB6">Automatic Sessions</h2><p>Countly Android SDK comes with built in automatic session tracking functionality. Only thing necessary for this functionality to work is to add the proper calls to your activities after initializing the SDK. For more information you can check <a href="https://support.count.ly/hc/en-us/articles/360037754031-Android#adding-callbacks" target="_self">here</a>.</p><h2 id="h_01HAVQDM5TBV8FDMH3JE23ZPQB">Manual Sessions</h2><p>Sometimes it might be preferable to control the session manually instead of relying on the SDK.</p><p>It can be enabled during init with:</p><pre class="wysiwyg-code-block"><code class="language-auto">config.enableManualSessionControl();</code></pre><p>Afterwards it is up to the implementer to make calls to:</p><ul>
<li data-list-item-id="eed725ea930e61846d0ec5720c609890b">Begin session</li>
<li data-list-item-id="efe3203bd7791663d5bd17a524d38b01e">Update session duration</li>
<li data-list-item-id="e8082811200d445c2b045d73dde5c6181">End session (also updates duration)</li>
</ul><p>The appropriate call to do that are:</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.sharedInstance().sessions().beginSession();
Countly.sharedInstance().sessions().updateSession();
Countly.sharedInstance().sessions().endSession();</code></pre><p>By default, you should do some session call every 60 seconds after beginning a session so that it is not closed server side. If you would want to increase that duration, you would have to increase the "Maximal Session Duration" in your server API configuration.</p><h1 id="h_01HAVQDM5T4KYTSDG1BQ41WDM1">View Tracking</h1><p>In the SDK all view related functionality can be browsed from the returned interface on:</p><pre class="wysiwyg-code-block"><code class="language-auto java">Countly.sharedInstance().views()</code></pre><h2 id="h_01HAVQDM5TD5ZGVAC5GCABTXTF">Automatic Views</h2><p><span style="font-weight: 400;">View tracking is a way to report every screen view to the Countly dashboard. In order to enable automatic view tracking, call:</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">config.setViewTracking(true);</code></pre><p>The tracked views will use the full activity names which include their package name. It would look similar to "com.my.company.activityname".</p><p><span style="font-weight: 400;">It is possible to use short view names that make use of the simple activity name. This would look like "activityname". To use this functionality, call this before calling init:</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">config.setAutoTrackingUseShortName(true);</code></pre><h3 id="h_01HAVQDM5TN6T6FVYTKY855FHM">Automatic View Segmentation</h3><p>It's possible to provide custom segmentation that will be set to all automatically recorded views:</p><pre class="wysiwyg-code-block"><code class="language-auto java">Map&lt;String, Object&gt; automaticViewSegmentation = new HashMap&lt;&gt;();
automaticViewSegmentation.put("One", 2);
automaticViewSegmentation.put("Three", 4.44d);
automaticViewSegmentation.put("Five", "Six");

config.setAutomaticViewSegmentation(automaticViewSegmentation);</code></pre><h3 id="h_01HHNWEKDGQXAB9R2XAN4FBJYZ">Automatic View Exceptions</h3><p>I you want to exclude certain activities from automatic view tracking you can let the SDK know during initialization by passing them in an array:</p><pre class="wysiwyg-code-block"><code class="language-auto java">config.setAutomaticViewTrackingExclusions(Class[] exclusions);</code></pre><h2 id="h_01HAVQDM5TAM7FDYHWYNEA244T">Manual View Recording</h2><p><span style="font-weight: 400;">The SDK provides various ways to track views. You can have a single view at a given time or track multiple views according to your needs. Each view would have its own unique view ID which could be used for manipulating the view further.</span></p><h3 id="h_01HHNXGAJ3J8YHYDSX7J8S180R"><span style="font-weight: 400;">Auto Stopped Views</span></h3><p><span style="font-weight: 400;">An easy way to track views is with using the auto stopped views. These views would stop if another view starts. You can start an auto stopped view with or without segmentation like this:</span></p><pre class="wysiwyg-code-block"><code class="language-auto">// without segmentation
Countly.sharedInstance().views().startAutoStoppedView("View Name");

// Or with segmentation
Map&lt;String, Object&gt; viewSegmentation = new HashMap&lt;&gt;();

viewSegmentation.put("Cats", 123);
viewSegmentation.put("Moons", 9.98d);
viewSegmentation.put("Moose", "Deer");

Countly.sharedInstance().views().startAutoStoppedView("View Name", viewSegmentation);
</code></pre><p><span style="font-weight: 400;">It would return a string view ID:</span></p><pre class="wysiwyg-code-block"><code class="language-auto">String id = Countly.sharedInstance().views().startAutoStoppedView("View Name");</code></pre><h3 id="h_01HHNY1G0SVAKPH1BAKJTVVSBZ"><span style="font-weight: 400;">Regular Views</span></h3><p><span style="font-weight: 400;">You can start a view that would not close when another views starts like this:</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">Countly.sharedInstance().views().startView("View Name");</code></pre><p>While manually tracking views, you may add your custom segmentation to them like this:</p><pre class="wysiwyg-code-block"><code class="language-auto">Map&lt;String, Object&gt; viewSegmentation = new HashMap&lt;&gt;();

viewSegmentation.put("Cats", 123);
viewSegmentation.put("Moons", 9.98d);
viewSegmentation.put("Moose", "Deer");

Countly.sharedInstance().views().startView("View Name", viewSegmentation);</code></pre><p>These views would also return a string view ID when they are called.</p><h3 id="h_01HHNY9513MGDDJMP3SDWV4KWW">Stopping Views</h3><p>You can stop a view with its name or its view ID. To stop it with its name:</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.sharedInstance().views().stopViewWithName("View Name");</code></pre><p><span style="font-weight: 400;">You can provide a segmentation while doing so:</span></p><pre class="wysiwyg-code-block"><code class="language-auto">Map&lt;String, Object&gt; viewSegmentation = new HashMap&lt;&gt;();

viewSegmentation.put("Cats", 123);
viewSegmentation.put("Moons", 9.98d);
viewSegmentation.put("Moose", "Deer");

Countly.sharedInstance().views().stopViewWithName("View Name", viewSegmentation);
</code></pre><p><span style="font-weight: 400;">If there are multiple views with the same name (they would have different identifiers) but if you try to stop one with that name the SDK would close one of those randomly.</span></p><p><span style="font-weight: 400;">To stop a view with its view ID:</span></p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.sharedInstance().views().stopViewWithID("View ID");</code></pre><p><span style="font-weight: 400;">You can provide a segmentation while doing so:</span></p><pre class="wysiwyg-code-block"><code class="language-auto">Map&lt;String, Object&gt; viewSegmentation = new HashMap&lt;&gt;();

viewSegmentation.put("Cats", 123);
viewSegmentation.put("Moons", 9.98d);
viewSegmentation.put("Moose", "Deer");

Countly.sharedInstance().views().stopViewWithID("View ID", viewSegmentation);
</code></pre><p>You can also stop all running views at once with a segmentation:</p><pre class="wysiwyg-code-block"><code class="language-auto">Map&lt;String, Object&gt; viewSegmentation = new HashMap&lt;&gt;();

viewSegmentation.put("Cats", 123);
viewSegmentation.put("Moons", 9.98d);
viewSegmentation.put("Moose", "Deer");

Countly.sharedInstance().views().stopAllViews(viewSegmentation);</code></pre><h3 id="h_01HHNYPKFGD5CC7SJECDWQ7EXB">Simultaneous View Tracking</h3><p>If you are starting multiple views at the same time it might be necessary for you to pause some views while others are still continuing. This can be achieved by using the unique identifier you get while starting a view.</p><p>To pause a view with its ID:</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.sharedInstance().views().pauseViewWithID("View ID");</code></pre><p><span style="font-weight: 400;">To resume a view with its ID:</span></p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.sharedInstance().views().resumeViewWithID("View ID");</code></pre><h2 id="h_01HHNZ0MAP34090BTSV1KAYD4J"><span style="font-weight: 400;">Global View Segmentation</span></h2><p><span style="font-weight: 400;">You can set a global segmentation to be send with all views when it ends:</span></p><pre class="wysiwyg-code-block"><code class="language-auto">Map&lt;String, Object&gt; viewSegmentation = new HashMap&lt;&gt;();

viewSegmentation.put("Cats", 123);
viewSegmentation.put("Moons", 9.98d);
viewSegmentation.put("Moose", "Deer");

Countly.sharedInstance().views().setGlobalViewSegmentation(viewSegmentation);
</code></pre><p><span style="font-weight: 400;">You can update this segmentation any time you want:</span></p><pre class="wysiwyg-code-block"><code class="language-auto">Map&lt;String, Object&gt; viewSegmentation = new HashMap&lt;&gt;();

viewSegmentation.put("Cats", 123);
viewSegmentation.put("Moons", 9.98d);
viewSegmentation.put("Moose", "Deer");

Countly.sharedInstance().views().updateGlobalViewSegmentation(viewSegmentation);</code></pre><p><span style="font-weight: 400;">To review the resulting data from view tracking, open the dashboard and go to</span><span style="font-weight: 400;"> </span><code><span style="font-weight: 400;">Analytics &gt; Views</span></code><span style="font-weight: 400;">. For more information on how to use view tracking data to its fullest potential, click </span><a href="http://resources.count.ly/docs/view-analytics"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;">.</span></p><div class="img-container"><img src="https://support.countly.com/hc/article_attachments/26446554210585" alt="001.png"></div><h1 id="h_01HAVQDM5TMQ1QR8F433J3B5P3">Device ID Management</h1><p>When the SDK is initialized the first time and no custom device ID is provided, a random one will be generated. For most use cases that is enough as it provides a random identity to one of your apps users.</p><p>To solve other potential use cases, we provide 3 ways to handle your device id:</p><ul>
<li data-list-item-id="e26662ef457c1a5ac5f88a825d5e4e4a0">Changing device ID with merge</li>
<li data-list-item-id="edf3cff385538213f69c443b33423242a">Changing device ID without merge</li>
<li data-list-item-id="ebc0c228dbc51746d2531759c41d6fb43">Using a temporary ID</li>
</ul><h2 id="h_01HAVQDM5TPKRQAZGXW73GBM90">Changing Device ID</h2><p>In case your application authenticates users, you might want to change the ID to the one in your backend after he has logged in. This helps you identify a specific user with a specific ID on a device he logs in, and the same scenario can also be used in cases this user logs in using a different way (e.g another tablet, another mobile phone, or web). In this case, any data stored in your Countly server database associated with the current device ID will be transferred (merged) into user profile with device id you specified in the following method call:</p><pre class="wysiwyg-code-block"><code class="language-auto java">Countly.sharedInstance().deviceId().changeWithMerge("new device ID")</code></pre><p>In other circumstances, you might want to track information about another separate user that starts using your app (changing apps account), or your app enters a state where you no longer can verify the identity of the current user (user logs out). In that case, you can change the current device ID to a new one without merging their data. You would call:</p><pre class="wysiwyg-code-block"><code class="language-auto java">Countly.sharedInstance().deviceId().changeWithoutMerge("new device ID")</code></pre><p>Doing it this way, will not merge the previously acquired data with the new id.</p><p>Do note that every time you change your deviceId without a merge, it will be interpreted as a new user. Therefore implementing id management in a bad way could inflate the users count by quite a lot.</p><p>The worst would be to not merge device id on login and generate a new random ID on logout. This way, by repeatedly logging in and out one could generate an infinite amount of users.</p><p>So the recommendation is (depending on your apps use case) either to keep the same deviceId even if the user logs out or to have a predetermined deviceId for when the users on the specific device logs out. The first method would not inflate the user count, but not viable for single device, multiple users use case. The second would create a "multi-user" id for every device and possibly slightly inflate the user count.</p><h2 id="h_01HAVQDM5TY12M81SJ1NSXT2E2">Temporary Device ID</h2><p>In the previous ID management approaches, data is still sent to your server, but it adds user inflation risk if badly managed. The use of a temporary ID can help to mitigate such problems.</p><p>During app start or any time after init, you can enter a temporary device ID mode. All requests will be stored internally and not sent to your server until a new device ID is provided. In that case, all events created during this temporary ID mode will be associated with the new device ID and sent to the server.</p><p>To enable this mode during init, you would call this on your config object before init:</p><pre class="wysiwyg-code-block"><code class="language-auto">countlyConfig.enableTemporaryDeviceIdMode();</code></pre><p>To enable temporary id after init, you would call:</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.sharedInstance().deviceId().enableTemporaryIdMode();</code></pre><p>To exit temporary id mode, you would call either "changeDeviceIdWithoutMerge" or "changeDeviceIdWithMerge" or init the SDK with a developer supplied device ID.</p><h2 id="h_01HAVQDM5TFNY28PE95YTTS7YT">Retrieving Current Device ID</h2><p>You may want to see what device id Countly is assigning for the specific device and what the source of that id is. For that, you may use the following calls. The id type is an enum with the possible values of: "DEVELOPER_SUPPLIED", "OPEN_UDID", "ADVERTISING_ID".</p><pre class="wysiwyg-code-block"><code class="language-auto java">String usedId = Countly.sharedInstance().deviceId().getID();
Type idType = Countly.sharedInstance().deviceId().getType();</code></pre><h1 id="h_01HAVQDM5TNGS4ZR4109W4S5TK">Push Notifications</h1><div class="callout callout--info">
<p>For Android 13 (API 33) and higher you have to declare push notification permissions in you app's manifest file. For related documentation you can check <a href="https://developer.android.com/develop/ui/views/notifications/notification-permission#declare">here</a>.</p>
<p>Also starting from Android 12 (API 31) notification trampoline is restricted. For more information you can click <a href="https://developer.android.com/about/versions/12/behavior-changes-12#notification-trampolines">here</a>.</p>
</div><p>Countly supports FCM (Firebase Cloud Messaging) and Huawei Push Kit as push notification service providers. The SDK doesn't have any direct dependencies on FCM or HMS libraries and uses reflection instead, so <strong>it's up to application developers to ensure correct dependencies are present</strong> (please refer to our <a href="https://github.com/Countly/countly-sdk-android/blob/master/app/build.gradle" target="_self">Demo app build.gradle</a> for reference).</p><p>By default Countly SDK uses FCM as push notification provider. If FCM is not present in the system, Countly would try to get HMS token instead. It's possible to alter this behaviour by supplying HMS as a preferred provider:</p><pre class="wysiwyg-code-block"><code class="language-auto">CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this, Countly.CountlyMessagingMode.PRODUCTION)
.setProvider(Countly.CountlyMessagingProvider.HMS)
CountlyPush.init(countlyConfigPush);</code></pre><h2 id="h_01HAVQDM5T196CVPSG134PEDGQ">Integration</h2><p>To have the best experience with push notifications, the SDK should be initialized in your Application subclass' "onCreate" method. <span style="font-weight: 400;">Android O and later models require the use of </span><code><span style="font-weight: 400;">NotificationChannel</span></code><span style="font-weight: 400;">s</span>. Use <code>CountlyPush.CHANNEL_ID</code> for Countly-displayed notifications:</p><pre class="wysiwyg-code-block"><code class="language-auto java">public class App extends Application {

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
}</code></pre><p><span style="font-weight: 400;">Please note that the second parameter in </span><code><span style="font-weight: 400;">CountlyConfigPush()</span></code><span style="font-weight: 400;"> call defines whether a particular device would be handled as a test setup or in production. It's quite handy to separate test devices from production ones by changing </span><code><span style="font-weight: 400;">CountlyMessagingMode</span></code><span style="font-weight: 400;">,</span><span style="font-weight: 400;"> so you could test your notifications before sending them to all your users.</span></p><p><span style="font-weight: 400;">You should add this permission entry into your app manifest:</span><br> </p><pre class="wysiwyg-code-block"><code class="language-auto">&lt;uses-permission android:name="${applicationId}.CountlyPush.BROADCAST_PERMISSION" /&gt;</code></pre><p><strong>Additional Intent Redirection checks</strong></p><p>Intent Redirection Vulnerability is an issue that lets your app allow malicious apps to access private app components or files. Google removes apps from Google Play that is susceptible to Intent Redirection Vulnerability. For Push Notifications, we are also using Intent Redirection in our SDK, so for that reason, we have also implemented additional Intent Redirection protection.</p><p>You can set the additional intent redirection check to true for intent redirect security.</p><pre class="wysiwyg-code-block"><code class="language-auto">CountlyPush.useAdditionalIntentRedirectionChecks = true;</code></pre><p>If these are enabled then the SDK will enforce additional security checks. More info can be found <a href="https://support.google.com/faqs/answer/9267555?hl=en" target="_blank" rel="noopener noreferrer">here</a>. </p><p>If, for some reason, the 'activity name' does not start with the 'application package name' (for e.g if you are using Android Product/Build Flavors to create multiple apps with the same code base), then you need to provide the additional allowed class and package names for Intent Redirection manually.</p><p>You can set the allowed package and class names for Intent Redirection using this call:</p><pre class="wysiwyg-code-block"><code class="language-auto">List&lt;String&gt; allowedClassNames = new ArrayList&lt;&gt;();
allowedClassNames.add("MainActivity");
List&lt;String&gt; allowedPackageNames = new ArrayList&lt;&gt;();
allowedPackageNames.add(getPackageName());

CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this, Countly.CountlyMessagingMode.PRODUCTION)
.setAllowedIntentClassNames(allowedClassNames)
.setAllowedIntentPackageNames(allowedPackageNames);
CountlyPush.init(countlyConfigPush);</code></pre><p>Please follow provider-specific instructions for Firebase and / or Huawei PushKit below.</p><h3 id="h_01HAVQDM5TN4XSRHM5NPVQ8THG">Firebase</h3><h4 id="h_01HAVQDM5TDXHRVHJR8F6VX2D2">Getting FCM Credentials</h4><p><span style="font-weight: 400;">In order to be able to send notifications through FCM, Countly server needs a FCM server key. </span>In order to get one, open Project settings in <a href="https://console.firebase.google.com">Firebase console</a>:</p><div class="img-container"><img src="https://count.ly/images/guide/57c5e32-Screenshot_2018-04-21_17.20.16.png"></div><p>Select Cloud Messaging tab</p><div class="img-container"><img src="https://count.ly/images/guide/fb244d1-Screenshot-2018-04-21-17.20.41-x.png"></div><p><span style="font-weight: 400;">Copy &amp; paste the FCM key into your application FCM credentials upload form in the Countly server and press “Save changes”.</span></p><div class="img-container"><img src="https://support.countly.com/hc/article_attachments/26446610692121" alt="002.png"></div><h4 id="h_01HAVQDM5TAA8KNV9Y79HAAZS8">Integrating FCM into Your App</h4><p><span style="font-weight: 400;">Please review our </span><a href="https://github.com/Countly/countly-sdk-android/tree/master/app" target="_self">Demo app</a><span style="font-weight: 400;"> for a complete integration example.</span></p><p><span style="font-weight: 400;">Once you have followed the Google's guide for </span><a href="https://firebase.google.com/docs/android/setup"><span style="font-weight: 400;">Adding Firebase to your project</span></a><span style="font-weight: 400;">, setting up the Countly FCM is quite easy.</span></p><p><strong>Adding dependencies</strong></p><p><span style="font-weight: 400;">Add the following dependency to your </span><code><span style="font-weight: 400;">build.gradle</span></code><span style="font-weight: 400;"> (</span><strong>use latest Firebase version</strong><span style="font-weight: 400;">):</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">
implementation 'com.google.firebase:firebase-messaging:23.1.2'</code></pre><p><span style="font-weight: 400;">Now, we will need to add the </span><code><span style="font-weight: 400;">Service</span></code><span style="font-weight: 400;">. Add a service definition to your </span><code><span style="font-weight: 400;">AndroidManifest.xml</span></code><span style="font-weight: 400;">:</span></p><pre class="wysiwyg-code-block"><code class="language-auto xml">&lt;service android:name=".DemoFirebaseMessagingService"&gt;
    &lt;intent-filter&gt;
        &lt;action android:name="com.google.firebase.MESSAGING_EVENT" /&gt;
    &lt;/intent-filter&gt;
&lt;/service&gt;
</code></pre><p>... and add a class for it as well (for Flutter and React-Native project this step is not needed as the SDK adds the service files implicitly):</p><pre class="wysiwyg-code-block"><code class="language-auto java">public class DemoFirebaseMessagingService extends FirebaseMessagingService {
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
<li data-list-item-id="e606b750dae5a05e3a9a063df7f57cd96">
<span style="font-weight: 400;">It calls </span><code><span style="font-weight: 400;">CountlyPush.decodeMessage()</span></code><span style="font-weight: 400;"> to decode a message from the Countly-specific format. In this way, you'll have a method of accessing standard fields, such as a badge, URL, or your custom data keys.</span>
</li>
<li data-list-item-id="e3fea5b31ee4a3f8968760fda8a10297e">
<span style="font-weight: 400;">Then it checks if the message has a </span><code><span style="font-weight: 400;">typ</span></code><span style="font-weight: 400;">custom data key, and if it does, it only records the Actioned metric. Let's assume your custom notification is to preload some data from a remote server. Our demo app has a more in-depth scenario for this case.</span>
</li>
<li data-list-item-id="e051ad2c8af28f76916032458c810f9d3">
<span style="font-weight: 400;">In case the message also has </span><code><span style="font-weight: 400;">anotherActivity</span></code><span style="font-weight: 400;"> custom data key, it creates a </span><code><span style="font-weight: 400;">notificationIntent</span></code><span style="font-weight: 400;"> to launch the activity, named </span><code><span style="font-weight: 400;">AnotherActivity</span></code><span style="font-weight: 400;">. This intent is only used as default content intent for the user tap on a </span><code><span style="font-weight: 400;">Notification</span></code><span style="font-weight: 400;">. It is not used for</span><code><span style="font-weight: 400;">Dialog</span></code><span style="font-weight: 400;">.</span>
</li>
<li data-list-item-id="e17146d948c8fccdcac77f6fa057d5198">
<span style="font-weight: 400;">Then the service calls </span><code><span style="font-weight: 400;">CountlyPush.displayMessage()</span></code><span style="font-weight: 400;">to perform a standard Countly notification displaying logic - </span><code><span style="font-weight: 400;">Notification</span></code><span style="font-weight: 400;">,</span><span style="font-weight: 400;"> assuming your app is in the background or not running, and the </span><code><span style="font-weight: 400;">Dialog</span></code><span style="font-weight: 400;"> is in the foreground. Note that this method takes an </span><code><span style="font-weight: 400;">int</span></code><span style="font-weight: 400;"> resource parameter. It must be compatible with the corresponding version of the Android notification small icon.</span>
</li>
</ol><p><span style="font-weight: 400;">Apart from that which is listed above</span>, the SDK also exposes methods <code>CountlyPush.displayNotification()</code> &amp; <code>CountlyPush.displayDialog()</code> <span style="font-weight: 400;">in case you only</span> need <code>Notification</code> and don't want <code>Dialog</code> or vice versa.</p><p><span style="font-weight: 400;">This is an example of a push notification payload sent from the Countly server:</span></p><pre class="wysiwyg-code-block"><code class="language-auto json">{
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
</code></pre><h3 id="h_01HAVQDM5TRPPPKPT4ZCWMCT26">Huawei PushKit</h3><h4 id="h_01HAVQDM5TJ3FBWYNVZP793D6S">Getting Huawei Credentials</h4><p>Assuming you have followed Huawei's guide of <a href="https://developer.huawei.com/consumer/en/doc/distribution/app/agc-help-createapp-0000001146718717" target="_self">setting up an application</a>, next step would be to <a href="https://developer.huawei.com/consumer/en/doc/distribution/app/agc-enable_service#enable-service" target="_self">enable PushKit</a>. Then <a href="https://developer.huawei.com/consumer/en/doc/development/HMS-Guides/push-receipt" target="_self">enable Receipt status</a>:</p><ul>
<li data-list-item-id="e3cecf141e21abec3e6aa22af8e3594a0">enter <code>https://YOUR_COUNTLY_SERVER/i/pushes/huawei</code> into the callback address field, while replacing YOUR_COUNTLY_SERVER with actual server address;</li>
<li data-list-item-id="e7169acc63458b35a05e5cdb860511b5b">and enter your certificate in PEM format (only your certificate, without the rest of the chain; usually first one in <code>openssl s_client -connect YOUR_COUNTLY_SERVER:443 -showcerts</code>). </li>
</ul><p><img src="https://support.countly.com/hc/article_attachments/26446610693401" alt="Screenshot_2020-08-25_at_15.52.49.png"></p><p>Then you'd need to get your App ID &amp; App secret from AppGallery Connect -&gt; My Apps:</p><p><img src="https://support.countly.com/hc/article_attachments/26446610694809" alt="Screenshot_2020-08-25_at_15.49.12.png"></p><p>Copy your App ID &amp; the secret and paste it into Countly dashboard :</p><p><img src="https://support.countly.com/hc/article_attachments/26446554221465" alt="Screenshot_2020-08-25_at_16.04.29.png"></p><h4 id="h_01HAVQDM5TG1ZQ0FZVS0N9SCX5">Integrating HMS into Your App</h4><p>HMS implementation in Countly SDK looks very much like FCM: add dependencies, add service definition and the service class. Please refer to our <a href="https://github.com/Countly/countly-sdk-android/tree/master/app" target="_self">Demo app</a> for a reference implementation. Assuming you've already integrated <a href="https://developer.huawei.com/consumer/en/doc/development/HMSCore-Guides/android-integrating-sdk-0000001050040084" target="_self">HMS Core</a> into your app, all you need to do is add a dependency into build.gradle (<strong>use latest dependency version!</strong>):</p><pre class="wysiwyg-code-block"><code class="language-auto">implementation 'com.huawei.hms:push:4.0.3.301'
</code></pre><p>... add service definition into AndroidManifest.xml:</p><pre class="wysiwyg-code-block"><code class="language-auto">&lt;service
    android:name=".DemoHuaweiMessagingService"
    android:exported="false"&gt;
    &lt;intent-filter&gt;
        &lt;action android:name="com.huawei.push.action.MESSAGING_EVENT" /&gt;
    &lt;/intent-filter&gt;
&lt;/service&gt;</code></pre><p>... and the service itself:</p><pre class="wysiwyg-code-block"><code class="language-auto">public class DemoHuaweiMessagingService extends HmsMessageService {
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
}</code></pre><p>... which is almost identical to the FCM demo service. </p><h2 id="h_01HAVQDM5T4FK7SDGWXDWGZW4N">Customizing Push Messages</h2><h3 id="h_01HAVQDM5TZ37DMR7CVMDRHDX6">Custom Notification Sound</h3><div class="callout callout--warning"><p>If you would like to use a custom sound in your push notifications, they must be present on the device. They cannot be linked from the internet.</p></div><p><span style="font-weight: 400;">For you to use a custom notification sound, there are 2 things you will need to do.</span></p><p><span style="font-weight: 400;">First, you will need to prepare the URI that will link to the resource on your device. It would look something like this:</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">String soundUri = ContentResolver.SCHEME_ANDROID_RESOURCE + "://"+ getApplicationContext().getPackageName() + "/" + R.raw.notif_sound;</code></pre><p><span style="font-weight: 400;">You would then send this URI as part of the push notification, using the "Send sound" field. This should cover devices with the Android SDK version less than 26.</span></p><p><span style="font-weight: 400;">For devices with the SDK version 26+, you will also need to provide this URI during the notification channel setup. It would look something like this:</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">AudioAttributes audioAttributes = new AudioAttributes.Builder()
           .setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION)
           .setUsage(AudioAttributes.USAGE_NOTIFICATION)
           .build();

channel.setSound(soundUri, audioAttributes);</code></pre><p>More info about that here: <a href="https://stackoverflow.com/questions/48986856/android-notification-setsound-is-not-working">https://stackoverflow.com/questions/48986856/android-notification-setsound-is-not-working</a></p><h3 id="h_01HAVQDM5TKR1NTAZ6WGH84C1S">Automatic Message Handling</h3><p><span style="font-weight: 400;">Countly handles most common message handling tasks for you. For example, it generates and shows </span><code><span style="font-weight: 400;">Notification</span></code><span style="font-weight: 400;"> or </span><code><span style="font-weight: 400;">Dialog</span></code><span style="font-weight: 400;"> and tracks conversion rates automatically. In most cases, it’s not necessary for you to know how it works, but if you would like to customize the behavior or exchange it with your own implementation, here is a more in-depth explanation of what it does.</span></p><p><span style="font-weight: 400;">First, the received notification payload is analyzed and, if it's a Countly notification (if it has a </span><code><span style="font-weight: 400;">"c"</span></code><span style="font-weight: 400;"> dictionary in the payload), it processes it. Otherwise, or if the notification analysis says it is a </span><code><span style="font-weight: 400;">Data-only</span></code><span style="font-weight: 400;"> notification (you're the one responsible for message processing), it does nothing.</span></p><p><span style="font-weight: 400;">Next, it automatically makes callbacks to the Countly Messaging server to calculate the number of open push notifications which got open and the number of notifications with positive reactions.</span></p><p><span style="font-weight: 400;">Here are the explanations of common usage scenarios that are handled automatically: </span></p><ul>
<li data-list-item-id="e92fde11cc56c5f07e7268841876271c7">
<span style="font-weight: 400;">It doesn't do anything, apart from conversion tracking if you specify it as a </span><code><span style="font-weight: 400;">Data-only</span></code><span style="font-weight: 400;"> notification in the dashboard. This effectively sets a special flag in the message payload, so you may process it on your own.</span>
</li>
<li data-list-item-id="eef2de0529aebec718bc141771221494a">
<span style="font-weight: 400;">It displays a </span><code><span style="font-weight: 400;">Notification</span></code><span style="font-weight: 400;"> whenever a message arrives, and your application is in the background.</span>
</li>
<li data-list-item-id="e14c70047c98177de57a1f62a0dc3e534">
<span style="font-weight: 400;">It displays </span><code><span style="font-weight: 400;">Dialog</span></code><span style="font-weight: 400;"> when a new message arrives, and your application is in the foreground. </span>
</li>
<li data-list-item-id="e9f452ce6d7e23b6ede0f639a5d93ee95">
<span style="font-weight: 400;">It displays </span><code><span style="font-weight: 400;">Dialog</span></code><span style="font-weight: 400;"> when a new message with an action arrives (open URL), and the user responds to it by swiping or tapping the notification.</span>
</li>
</ul><p>A <code>Dialog</code> <span style="font-weight: 400;">always has a message, but the set of displayed buttons depends on the message type:</span></p><ul>
<li data-list-item-id="eec5d8104922d0df57fa5867ae77370ff"><span style="font-weight: 400;">It displays a single ‘Cancel’ button for notifications without any actions (only a text message).</span></li>
<li data-list-item-id="eb7dc28fc2eb847e74976a8e58866cbd6">
<span style="font-weight: 400;">For notifications with a </span><strong>URL</strong><span style="font-weight: 400;"> (for instance, you ask the user to open a link to some blog post), it displays both the ‘Cancel’ &amp; ‘Open’ buttons.</span>
</li>
<li data-list-item-id="e0c596a2e847f0eebe1d97462982f01d2"><span style="font-weight: 400;">It displays the corresponding buttons for notifications with custom buttons.</span></li>
</ul><h2 id="h_01HAVQDM5TWYC5ZTJGVNPP1A1Z">Deep Links</h2><p><span style="font-weight: 400;">When using Countly push notifications, you may benefit from Android deep links in your application for the buttons you provide. Those are basically links for specific activities of your application. A link may either be a generic ‘http’ link, such as </span><code><span style="font-weight: 400;">http://www.oneexample.com/survey</span></code><span style="font-weight: 400;">,</span><span style="font-weight: 400;"> or a link with a custom URI (uniform resource indicator) scheme, such as </span><code><span style="font-weight: 400;">otherexample://things</span></code><span style="font-weight: 400;">.</span></p><p><span style="font-weight: 400;">In order for Android deep links to work, you will need to specify the intent filters in your application's manifest for the specific groups of links you would like to use.</span></p><p><span style="font-weight: 400;">A deeper guide on how to configure your application to use deep links may be found </span><a href="https://developer.android.com/training/app-links/deep-linking.html"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;">.</span></p><h2 id="h_01HAVQDM5V8045P5B76H5SN3DY">Handling Push Callbacks</h2><p><span style="font-weight: 400;">When receiving a push notification, the user may click the notification directly or they may click the button. When a user clicks anywhere on the push notification, an intent is launched to open the provided link. This may be a web page URL or a deep link. If you have configured your app, so that opening this intent will open an activity of your app, it should be possible to track which button was pressed.</span></p><p><span style="font-weight: 400;">There is also the option to add additional metadata to those intents. The included meta information contains data, such as which button was pressed, which link was given in the notification, the title, and the message of the notification.</span></p><p><span style="font-weight: 400;">This functionality is disabled by default, and the additional metadata might be added as extras to the intent.</span></p><p><span style="font-weight: 400;">In order to enable this functionality, you will need to call the following function before initializing Countly messaging:</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">Countly.sharedInstance().setPushIntentAddMetadata(true);</code></pre><p><span style="font-weight: 400;">To access those extras from the intent, you should use these names:</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">ProxyActivity.intentExtraButtonLink
ProxyActivity.intentExtraMessageText
ProxyActivity.intentExtraMessageTitle
ProxyActivity.intentExtraWhichButton</code></pre><p><span style="font-weight: 400;">To read the extra from the intent, you would use something similar to this:</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">String buttonUrl = intent.getStringExtra(ProxyActivity.intentExtraButtonLink);</code></pre><div class="callout callout--info"><p><span style="font-weight: 400;">You've probably noticed that we used </span><code><span style="font-weight: 400;">Countly.CountlyMessagingMode.TEST</span></code><span style="font-weight: 400;"> in our example. That is because we are currently building the application only for testing purposes. Countly separates users who run apps built for test and for release. This way you'll be able to test messages before sending them to all your users. When releasing your app, please use </span><code><span style="font-weight: 400;">Countly.CountlyMessagingMode.PRODUCTION</span></code><span style="font-weight: 400;">.</span></p></div><h1 id="h_01HAVQDM5V188C0YEHXB0E6238">User Location</h1><p><span style="font-weight: 400;">While integrating this SDK into your application, you might want to track your user location. You could use this information to better know your app’s user base or to send them tailored push notifications based on their coordinates. There are 4 fields that may be provided:</span></p><ul>
<li data-list-item-id="e71dd882621c88c382b3c8ad597744df1"><span style="font-weight: 400;">Country code in the two-letter, ISO standard</span></li>
<li data-list-item-id="e5abb4565faedc1644a2a9cddb553ca6d"><span style="font-weight: 400;">City name (must be set together with the country code)</span></li>
<li data-list-item-id="e7904c2b2c38de90a5eaad574ad3094a9">
<span style="font-weight: 400;">Latitude and longitude values separated by a comma, e.g.</span> "56.42345,123.45325"</li>
<li data-list-item-id="eaebb01ba13362e03bc6ff7ab0d4aaa65"><span style="font-weight: 400;">Your user’s IP address</span></li>
</ul><h2 id="h_01HAVQDM5VPS925BCWAP1WYQ74">Setting Location</h2><p>During init you can set location info that will be sent during the start of the user session:</p><pre class="wysiwyg-code-block"><code class="language-auto">config.setLocation(countryCode, city, gpsCoordinates, ipAddress);</code></pre><p>Note that the ipAddress will only be updated if set through the init process.</p><pre class="wysiwyg-code-block"><code class="language-auto java">//set user location
String countryCode = "us";
String city = "Houston";
String latitude = "29.634933";
String longitude = "-95.220255";
String ipAddress = null;

Countly.sharedInstance().setLocation(countryCode, city, latitude + "," + longitude, ipAddress);</code></pre><p>When those values are set, a separate request will be created to send them sent. Except for ip address, because Countly Server processes IP address only when starting a session.</p><p>If you don't want to set specific fields, set them to null.</p><h2 id="h_01HAVQDM5V9GK1GKDAQB2AF6JZ">Disabling Location</h2><p>Also during init, you can disable location:</p><pre class="wysiwyg-code-block"><code class="language-auto">config.setDisableLocation();</code></pre><p>Users might want to opt-out of location tracking. To do so, call:</p><pre class="wysiwyg-code-block"><code class="language-auto java">//disable location
Countly.sharedInstance().disableLocation();</code></pre><p><span style="font-weight: 400;">This action will erase the cached location data from the device and the server.</span></p><h1 id="h_01HAVQDM5VZMRFC551YX1JQSZR">Remote Config</h1><p><span style="font-weight: 400;">Remote config allows you to modify how your app functions or looks by requesting key-value pairs from your Countly server. The returned values may be modified based on the user properties. For more details, please see the </span><a href="https://resources.count.ly/docs/remote-config"><span style="font-weight: 400;">Remote Config documentation</span></a><span style="font-weight: 400;">.</span></p><p>Once downloaded, Remote config values will be saved persistently and available on your device between app restarts unless they are erased.</p><p><span style="font-weight: 400;">The two ways of acquiring remote config data are enabling automatic download triggers or manual requests.</span></p><p>If a full download of remote config values is performed, the previous list of values is replaced with the new one. If a partial download is performed, only the retrieved keys are updated, and values that are not part of that download stay as they were. A previously valid key may return no value after a full download.</p><h2 id="h_01HC28ZP7GHQCAFNGW4DMFQ7S5">Downloading Values</h2><h3 id="h_01HAVQDM5VYSTANWQYMYJJ9PKD">Automatic Remote Config Triggers</h3><p><span style="font-weight: 400;">Automatic remote config triggers have been turned off by default; therefore, no remote config values will be requested without developer intervention.</span></p><p><span style="font-weight: 400;">The automatic download triggers that would trigger a full value download are:</span></p><ul>
<li data-list-item-id="e2d7c6d31e1a2791b03d3a9f9facd251e"><span style="font-weight: 400;">when the SDK has finished initializing</span></li>
<li data-list-item-id="e36323b284e6849698dbfdf7d80e9326a"><span style="font-weight: 400;">after the device ID is changed without merging</span></li>
<li data-list-item-id="e9846ff44dc2483e892e75ef501347ea6"><span style="font-weight: 400;">when user gets out of temp ID mode</span></li>
<li data-list-item-id="ef23c4943e136e2686ed11dd422b2fa9f"><span style="font-weight: 400;">when 'remote-config' consent is given after it had been removed before (if consents are enabled)</span></li>
</ul><p>To enable the automatic triggers, you have to call <code class="java">enableRemoteConfigAutomaticTriggers</code> on the configuration object you will provide during init.</p><pre class="wysiwyg-code-block"><code class="language-auto java">CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.enableRemoteConfigAutomaticTriggers(); // necessary to enable the feature
Countly.sharedInstance().init(config);
</code></pre><p>Another thing you can do is to enable value caching with the <code class="java">enableRemoteConfigValueCaching</code> flag. If all values were not updated, you would have metadata indicating if a value belongs to the old or current user.</p><pre class="wysiwyg-code-block"><code class="language-auto java">CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.enableRemoteConfigValueCaching();
Countly.sharedInstance().init(config);</code></pre><h3 id="h_01HAVQDM5V9WNQ3X02ZRF07QCM">Manual Calls</h3><p>There are three ways to trigger remote config value download manually:</p><ul>
<li data-list-item-id="ea2c2c1704a82aa4e0a2b5d90fdd13e5b"><span style="font-weight: 400;">Manually downloading all keys</span></li>
<li data-list-item-id="e6f00d4b4ec4e28146ae6f3deacbcf427"><span style="font-weight: 400;">Manually downloading specific keys</span></li>
<li data-list-item-id="ea6fda74bb6fd0e111918a7b4ab2a28b4">Manually downloading, omitting (everything except) keys.</li>
</ul><p><span style="font-weight: 400;">Each of these calls also has an optional parameter that you can provide a RCDownloadCallback to, which would be triggered when the download attempt has finished.</span></p><p><code class="java"><span style="font-weight: 400;">dowloadAllKeys</span></code><span style="font-weight: 400;"> is</span><span style="font-weight: 400;"> the same as the automatically triggered update - it replaces all stored values with the ones from the server (all locally stored values are deleted and replaced with new ones).</span></p><p><span style="font-weight: 400;">Or you might only want to update specific key values. To do so, you will need to call </span><code class="java"><span style="font-weight: 400;">downloadSpecificKeys</span></code><span style="font-weight: 400;"> to downloads new values for the wanted keys. Those are provided with a String array.</span></p><p><span style="font-weight: 400;">Or you might want to update all the values except a few defined keys. To do so,  call </span><code class="java"><span style="font-weight: 400;">downloadOmittingKeys</span></code><span style="font-weight: 400;"> would update all values except the provided keys</span><span style="font-weight: 400;">. The keys are provided with a String array.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">All Keys</span> <span class="tabs-link">Certain Keys</span> <span class="tabs-link">Omit Keys</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-auto java">Countly.sharedInstance().remoteConfig().downloadAllKeys(new RCDownloadCallback() {
    @Override
    public void callback(RequestResult rResult, String error, boolean fullValueUpdate, Map&lt;String, RCData&gt; downloadedValues) {
        if (rResult == RequestResult.Success) {
            // do sth
        } else {
            // do sth
        }
    }
});</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-auto java">Countly.sharedInstance().remoteConfig().downloadSpecificKeys(String[] keysToInclude, new RCDownloadCallback() {
    @Override
    public void callback(RequestResult rResult, String error, boolean fullValueUpdate, Map&lt;String, RCData&gt; downloadedValues) {
        if (rResult == RequestResult.Success) {
            // do sth
        } else {
            // do sth
        }
    }
});</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-auto java">Countly.sharedInstance().remoteConfig().downloadOmittingKeys(String[] keysToOmit, new RCDownloadCallback() {
    @Override
    public void callback(RequestResult rResult, String error, boolean fullValueUpdate, Map&lt;String, RCData&gt; downloadedValues) {
        if (rResult == RequestResult.Success) {
            // do sth
        } else {
            // do sth
        }
    }
});</code></pre></div>
</div><p><span style="font-weight: 400;">When making requests with an "inclusion" or "exclusion" array, if those arrays are empty or null, they will function the same as a </span><code class="java"><span style="font-weight: 400;">dowloadAllKeys</span></code><span style="font-weight: 400;"> request and will update all the values. This means it will also erase all keys not returned by the server.</span></p><h2 id="h_01HAVQDM5VD64KDJDNB99P6DW8">Accessing Values</h2><p>To get a stored value, call <code class="java">getValue</code> with the specified key. This returns an RCData object that contains the value of the key and the metadata about that value's owner. If value in RCData was <code>null</code> <span style="font-weight: 400;">then no value was found or the value was </span><code><span style="font-weight: 400;">null</span></code><span style="font-weight: 400;">.</span>  </p><pre class="wysiwyg-code-block"><code class="language-auto java">Object value_1 = Countly.sharedInstance().remoteConfig().getValue("key_1").value;
Object value_2 = Countly.sharedInstance().remoteConfig().getValue("key_2").value;
Object value_3 = Countly.sharedInstance().remoteConfig().getValue("key_3").value;
Object value_4 = Countly.sharedInstance().remoteConfig().getValue("key_4").value;

int int_value = (int) value_1;
double double_value = (double) value_2;
JSONArray jArray = (JSONArray) value_3;
JSONObject jobj = (JSONObject) value_4;</code></pre><p>If you want to get all values together you can use <code class="java">getAllValues</code> which returns a Map&lt;String, RCData&gt;. <span style="font-weight: 400;">The SDK does not know the returned value type, so, it will return the </span><code><span style="font-weight: 400;">Object</span></code><span style="font-weight: 400;">. The developer then needs to cast it to the appropriate type. The returned values may also be </span><code><span style="font-weight: 400;">JSONArray</span></code><span style="font-weight: 400;">, </span><code>JSONObject</code>, or just a simple value, such as <code>int</code>.</p><pre class="wysiwyg-code-block"><code class="language-auto java">Map&lt;String, RCData&gt; allValues = Countly.sharedInstance().remoteConfig().getAllValues();

int int_value = (int) allValues["key_1"].value ;
double double_value = (double) allValues["key_2"].value;
JSONArray jArray = (JSONArray) allValues["key_3"].value;
JSONObject jobj = (JSONObject) allValues["key_4"].value;</code></pre><p>RCData object has two keys: value (Object) and isCurrentUsersData (Boolean). Value holds the data sent from the server for the key that the RCData object belongs to. The isCurrentUsersData is only false when there was a device ID change, but somehow (or intentionally) a remote config value was not updated.</p><pre class="wysiwyg-code-block"><code class="language-auto java">Class RCData {
  Object value;
  Boolean isCurrentUsersData;
}</code></pre><h2 id="01HC28ZGER22N7H4R30JN622TG">Clearing Stored Values</h2><p><span style="font-weight: 400;">At some point, you might like to erase all the values downloaded from the server. You will need to call one function to do so.</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">Countly.sharedInstance().remoteConfig().clearAll();</code></pre><h2 id="01HC292DJC2JTQ8GWVZGB4E9R9">Global Download Callbacks</h2><p>Also, you may provide a global callback function to be informed when the remote config download request is finished with <code class="java">remoteConfigRegisterGlobalCallback</code> during the SDK initialization:</p><pre class="wysiwyg-code-block"><code class="language-auto java">CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.remoteConfigRegisterGlobalCallback(RCDownloadCallback callback);
Countly.sharedInstance().init(config);
</code></pre><p>RCDownloadCallback is called when the remote config download request is finished, and it would have the following parameters:</p><ul>
<li data-list-item-id="e17a6bdf981bac205676f98a6dcd0b372">
<code class="java">rResult</code>: RequestResult Enum (either <span class="hljs-built_in">Error</span>, Success or NetworkIssue)</li>
<li data-list-item-id="e812dcd6f64edbcf3accfaf61701ad34b">
<code class="java">error</code>: String (error message. "null" if there is no error)</li>
<li data-list-item-id="edb80916ce3e98bae5692e68951eba57e">
<code class="java">fullValueUpdate</code>: boolean ("true" - all values updated, "false" - a subset of values updated)</li>
<li data-list-item-id="ebc1c59e74ba99382d2a64ce0b8780c03">
<code class="java">downloadedValues</code>: Map&lt;String, RCData&gt; (the whole downloaded remote config values)</li>
</ul><pre class="wysiwyg-code-block"><code class="language-auto java">RCDownloadCallback {
  void callback(RequestResult rResult, String error, boolean fullValueUpdate, Map&lt;String, RCData&gt; downloadedValues)
}
</code></pre><p><code class="java">downloadedValues</code> would be the downloaded remote config data where the keys are remote config keys, and their value is stored in RCData class with metadata showing to which user data belongs. The data owner will always be the current user.</p><p>You can also register (or remove) callbacks to do different things after the SDK initialization. You can register these callbacks multiple times:</p><pre class="wysiwyg-code-block"><code class="language-auto java">// register a callback
Countly.sharedInstance().remoteConfig().registerDownloadCallback(RCDownloadCallback callback);

// remove a callback
Countly.sharedInstance().remoteConfig().removeDownloadCallback(RCDownloadCallback callback);</code></pre><h2 id="h_01HC29WSH81A3XXAQ8V2CJBTK6">A/B Testing</h2><p>Your users' participation in A/B tests can be coupled with or decoupled from the Remote Config feature in multiple ways. Possible ways to enroll or remove your users for A/B tests are listed below.</p><h3 id="h_01HAVQDM5VQYSTXC19GAHEJRJH">Enrollment on Download</h3><p>You can enroll to available experiments when downloading the Remote Config values automatically. To do this you should call <code>enrollABOnRCDownload</code> method on the CountlyConfig object you pass for the initialization:</p><pre class="wysiwyg-code-block"><code class="language-auto java">CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.enrollABOnRCDownload ();
Countly.sharedInstance().init(config);</code></pre><h3 id="h_01HC2A5JDVP2RCW9RJ4VD9FSET">Enrollment on Access</h3><div class="callout callout--warning"><p>Available starting from version 23.8.3</p></div><p>You can enroll to A/B tests while getting RC values from storage. You can use <code>getValueAndEnroll</code> while getting a single value and <code>getAllValuesAndEnroll</code> while getting all values to enroll to the keys that exist. If no value was stored for those keys these functions would not enroll the user. Both of these functions works the same way with their non-enrolling variants mentioned above, namely; <code>getValue</code> and <code>getValues</code>.</p><h3 id="h_01HC2A664CBKM7TFJQEW3MQ3BM">Enrollment on Action</h3><p>To enroll a user into the A/B tests for the given keys you use the following method:</p><pre class="wysiwyg-code-block"><code class="language-auto java">Countly.sharedInstance().remoteConfig().enrollIntoABTestsForKeys(String[] keys);</code></pre><p>Here the keys array is the mandatory parameter for this method to work.</p><h3 id="h_01HC2A74SSYYG84AZ4TC081E67">Exiting A/B Tests</h3><p>If you want to remove users from A/B tests of certain keys you can use the following function:</p><pre class="wysiwyg-code-block"><code class="language-auto java">Countly.sharedInstance().remoteConfig().exitABTestsForKeys(String[] keys);</code></pre><p>Here if no keys are provided it would remove the user from all A/B tests instead.</p><h1 id="01HC29WEYDQWW3351APKG4219Q">User Feedback</h1><p><span style="font-weight: 400;">There are a couple ways of receiving feedback from your users: star-rating dialog, the rating widget and the feedback widgets (survey, nps).</span></p><p><span style="font-weight: 400;">Star-rating dialog allows users to give feedback as a rating from 1 to 5. The rating widget allows users to rate using the same 1 to 5 rating system as well as leave a text comment. Feedback widgets (survey, nps) allow for even more textual feedback from users.</span></p><h2 id="h_01HAVQDM5VDY31NB5X2KRAKKW9">Ratings</h2><h3 id="h_01HAVQDM5V8DKE0V808A24Z7W0">Star Rating Dialog</h3><p><span style="font-weight: 400;">Star-rating integration provides a dialog for receiving users’ feedback about the application. It contains a title, a simple message explaining its uses, a 1-to-5-star meter for receiving users’ ratings, and a dismiss button in case the user does not want to give a rating.</span></p><p><span style="font-weight: 400;">This star rating has nothing to do with the Google Play Store ratings and reviews. It is just for getting brief feedback from users to be displayed on the Countly dashboard. If the user dismisses the star-rating dialog without providing a rating, the event will not be recorded.</span></p><p><span style="font-weight: 400;">The star-rating dialog's title, message, and dismiss button text may be customized either through the init function or the </span><code><span style="font-weight: 400;">SetStarRatingDialogTexts</span></code><span style="font-weight: 400;"> function. If you don't want to override one of those values, set it to "null".</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">//set it through the init function
Countly.sharedInstance().init(context, serverURL, appKey, deviceID, idMode, starRatingLimit, starRatingCallback, "Custom title", "Custom message", "Custom dismiss button text");

//Use the designated function:
Countly.sharedInstance().setStarRatingDialogTexts(context, "Custom title", "Custom message", "Custom dismiss button text");
</code></pre><p><span style="font-weight: 400;">The star-rating dialog can be displayed in 2 ways:</span></p><ul>
<li data-list-item-id="e14da75388a0a30ce98f6c53a5ab1939c">Manually by the developer</li>
<li data-list-item-id="e2961094829eff7746907d997854366ce">Automatically, depending on the session count</li>
</ul><p><span style="font-weight: 400;">In order to display the star-rating dialog manually, you must call the </span><code><span style="font-weight: 400;">ShowStarRating</span></code><span style="font-weight: 400;"> function. Optionally, you may provide the callback functions. There is no limit on how many times the star-rating dialog may be displayed manually.</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">//show the star rating without a callback
Countly.sharedInstance().showStarRating(context, null);

//show the star rating with a callback
Countly.sharedInstance().showStarRating(context, callback)</code></pre><p><span style="font-weight: 400;">The star-rating dialog will be displayed automatically when an application's session count reaches the specified limit, i.e. once for each new version of the application. This session count limit may be specified upon initial configuration or through the </span><code><span style="font-weight: 400;">SetAutomaticStarRatingSessionLimit</span></code><span style="font-weight: 400;"> function. The default limit is 3. Once the star-rating dialog has been displayed automatically, it will not be displayed again, unless a new app version comes along.</span></p><p><span style="font-weight: 400;">You will need to pass the activity context during init in order to show the automatic star-rating dialog.</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">//set the rating limit through the init function
int starRatingLimit = 5;
Countly.sharedInstance().init(context, serverURL, appKey, deviceID, idMode, starRatingLimit, starRatingCallback, starRatingTextTitle, starRatingTextMessage, starRatingTextDismiss);

//set it through the designated function
Countly.sharedInstance().starRatingLimit(context, 5);</code></pre><p><span style="font-weight: 400;">If you would like to enable the automatic star-rating function, use the </span><code><span style="font-weight: 400;">SetIfStarRatingShownAutomatically</span></code><span style="font-weight: 400;"> function, it is disabled by default.</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">//enable automatic star rating
Countly.sharedInstance().ratings().setIfStarRatingShownAutomatically(true);

//disable automatic star rating
Countly.sharedInstance().ratings().setIfStarRatingShownAutomatically(false);</code></pre><p><span style="font-weight: 400;">If you would like to have the star rating shown only once per app's lifetime and not for each new version, use the </span><code><span style="font-weight: 400;">SetStarRatingDisableAskingForEachAppVersion</span></code><span style="font-weight: 400;"> function.</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">//disable star rating for each new version
Countly.sharedInstance().setStarRatingDisableAskingForEachAppVersion(true);

//enable star rating for each new version
Countly.sharedInstance().setStarRatingDisableAskingForEachAppVersion(false);</code></pre><p><span style="font-weight: 400;">The star-rating callback provides functions for two events. </span><code><span style="font-weight: 400;">OnRate</span></code><span style="font-weight: 400;"> is called when the user chooses a rating. </span><code><span style="font-weight: 400;">OnDismiss</span></code><span style="font-weight: 400;"> is called when the user clicks the back button, clicks outside the dialog, or clicks the "Dismiss" button. The callback provided in the init function is only used when displaying the automatic star rating. Only the provided callback will be used for the manual star rating.</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">StarRatingCallback callback = new StarRatingCallback() {
    @Override
    public void OnRate(int rating) {
      //the user rated the app
    }

    @Override
    public void OnDismiss() {
      //the star rating dialog was dismissed
    }
};</code></pre><h3 id="h_01HAVQDM5V37XAD39H8SN0TD1Q">Rating Widget</h3><p><span style="font-weight: 400;">The rating widget shows a server configured widget to your user devices.</span></p><div class="img-container"><img src="https://support.countly.com/hc/article_attachments/26446610700057" alt="003.png"></div><p><span style="font-weight: 400;">It's possible to configure any of the shown text fields and replace them with a custom string of your choice.</span></p><p><span style="font-weight: 400;">In addition to a 1 to 5 rating, users may also leave a text comment along with an email, should the user desire to be contacted by the app developer.</span></p><p><span style="font-weight: 400;">Trying to show the rating widget is a single call, but, in reality, it’s a two-step process. Before it is displayed, the SDK attempts to contact the server to receive more information regarding the dialog. Therefore, a network connection is needed.</span></p><p><span style="font-weight: 400;">You may try to show the widget after you have initialized the SDK. To do so, you will first need to receive the widget ID from your server:</span></p><div class="img-container"><img src="https://support.countly.com/hc/article_attachments/26446554224409" alt="004.png"></div><p><span style="font-weight: 400;">Using the widget ID, you may call the function to show the widget popup:</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">String widgetId = "xxxxx";
String closeButtonText = "Close";
Countly.sharedInstance().ratings().presentRatingWidgetWithID(widgetId, closeButtonText, activity, new FeedbackRatingCallback() {
  @Override
  public void callback(String error) {
    if(error != null){
      Toast.makeText(activity, "Encountered error while showing raging widget dialog: [" + error + "]", Toast.LENGTH_LONG).show();
    }
  }
});</code></pre><h3 id="h_01HAVQDM5VV16WPAS7KE5KFT11">Manual Rating Reporting</h3><p>You may want to display your own custom UI to query users about the information in the rating widget. In case you do that, you would then report that rating result manually. To do that you would use the following call:</p><pre class="wysiwyg-code-block"><code class="language-auto java">String widgetId = "5f15c01425f83c169c33cb65";
int rating = 3;
String email = "foo@bar.garr";
String comment = "Ragnaros should watch out";
Boolean userCanBeContacted = true;
Countly.sharedInstance().ratings().recordRatingWidgetWithID(widgetId, rating, email, comment, userCanBeContacted);</code></pre><h2 id="h_01HAVQDM5VNQE1BKTPNSXMX3BM">Feedback Widget</h2><p>It is possible to display 3 kinds of feedback widgets: <a href="https://support.count.ly/hc/en-us/articles/900003407386-NPS-Net-Promoter-Score-" target="_blank" rel="noopener noreferrer">nps</a>, <a href="https://support.count.ly/hc/en-us/articles/900004337763-Surveys" target="_blank" rel="noopener noreferrer">survey</a> and <a href="https://support.count.ly/hc/en-us/articles/360037641291-Ratings" target="_blank" rel="noopener noreferrer">rating</a>. All widgets are shown as webviews and should be approached using the same methods.</p><div class="callout callout--warning"><p>Before any feedback widget can be shown, you need to create them in your countly dashboard.</p></div><p>After you have created widgets at your dashboard you can reach their related information as a list, corresponding to the current user's device ID, by providing a callback to the getAvailableFeedbackWidgets method, which returns the list as the first parameter and error as the second:</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.sharedInstance().feedback().getAvailableFeedbackWidgets(new RetrieveFeedbackWidgets() {
    @Override public void onFinished(List&lt;CountlyFeedbackWidget&gt; retrievedWidgets, String error) {

 // error handling here

 // do something with the returned list here like pick a widget and then show that widget etc...

    }
});</code></pre><p>The objects in the returned list would look like this:</p><pre class="wysiwyg-code-block"><code class="language-auto">class CountlyFeedbackWidget {
    public String widgetId;
    public FeedbackWidgetType type;
    public String name;
    public String[] tags; 
}</code></pre><p>Here all the values are same with the values that can be seen at your Countly server like the widget ID, widget type, widget name and the tags you have passed while creating the widget. Tags can contain information that you would like to have in order to keep track of the widget you have created. Its usage is totally left to the developer.</p><p>Potential 'type' values are:</p><pre class="wysiwyg-code-block"><code class="language-auto">FeedbackWidgetType {survey, nps, rating}</code></pre><p>After you have decided which widget you want to display, you would provide that object to the following function as the first parameter. Second parameter is app context, third is the close button text (if null mo close buttom would be shown) and third is a callback incase an error happens:</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.sharedInstance().feedback().presentFeedbackWidget(chosenWidget, context, "Close", new FeedbackCallback() {
    // maybe show a toast when the widget is closed

    @Override public void onFinished(String error) {

 // error handling here

    }
});</code></pre><h3 id="h_01HAVQDM5V90VKV6QA45CK8Z49">Manual Reporting</h3><p>There might be some cases where you might want to use the native UI or a custom UI you have created instead of our webview solution. At those times you would want to request all the information related to that widget and then report the result manually.</p><div class="callout callout--info"><p>For a sample integration, have a look at our <a href="https://github.com/Countly/countly-sdk-android/blob/master/app/src/main/java/ly/count/android/demo/ActivityExampleFeedback.java#L232" target="_blank" rel="noopener noreferrer">sample app</a> at our github repo.</p></div><p>Initial steps for manually reporing your widget results are same with the steps you take to display a rating widget. First you would need to retrieve the available widget list with the previously mentioned <code>getAvailableFeedbackWidgets</code> method. After that you would have a list of possible <code>CountlyFeedbackWidget</code> objects. You would pick the widget you want to display and pass that widget object to the function below as the first parameter. Secong paramater is a callback that would return the widget data as first parameter and the error as second:</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.sharedInstance().feedback().getFeedbackWidgetData(chosenWidget, new RetrieveFeedbackWidgetData() {
    @Override public void onFinished(JSONObject retrievedWidgetData, String error) {

    }
}</code></pre><p>Here the retrievedWidgetData would yield to a JSON Object with all of the information you would need to present the widget by yourself.</p><div class="callout callout--info"><p>For how this retrievedWidgetData would look like and in depth information on this topic please check our detailed article <a href="https://support.count.ly/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#reporting-a-feedback-widget-manually" target="_blank" rel="noopener noreferrer">here</a>.</p></div><p>After you have collected the required information from your users with the help of the <code>retrievedWidgetData</code> you have recieved, you would then package the responses into a Map&lt;String, Object&gt;, and then pass it (reportedResult) together with the widget object you picked from the retrieved widget list (widgetToReport) and the <code>retrievedWidgetData</code> to report the feedback result with the following call:</p><pre class="wysiwyg-code-block"><code class="language-auto">//this contains the reported results
Map&lt;String, Object&gt; reportedResult = new HashMap&lt;&gt;();

//
// You would fill out the results here. That step is not displayed in this sample check the detailed documentation linked above
//

//report the results to the SDK
Countly.sharedInstance().feedback().reportFeedbackWidgetManually(widgetToReport, retrievedWidgetData, reportedResult);</code></pre><p>If the user would have closed the widget, you would report that by passing a "null" as the reportedResult.</p><h1 id="h_01HAVQDM5V9WJ0K26PAYZF71R3">User Profiles</h1><p><span style="font-weight: 400;">Available with Enterprise Edition, User Profiles is a tool that helps you identify users, their devices, event timelines, and application crash information. User Profiles may contain any information you either collect or is collected automatically by the Countly SDK.</span></p><p><span style="font-weight: 400;">You may send user-related information to Countly and let the Countly dashboard show and segment this data. You may also send a notification to a group of users. For more information about User Profiles, review </span><a href="https://support.count.ly/hc/en-us/articles/4403281285913-User-Profiles" target="_self" rel="undefined">this documentation</a><span style="font-weight: 400;">.</span><span style="font-weight: 400;"></span></p><p><span style="font-weight: 400;">You would call </span><code>Countly.sharedInstance().userProfile().</code>to see the available functionality for modifying user properties.</p><p><span style="font-weight: 400;">The usual workflow would include calling </span><code><span style="font-weight: 400;">Countly.sharedInstance().userProfile().setProperty(key, value)</span></code><span style="font-weight: 400;">function in order to provide information regarding the current user. These can either be the predefined fields or any custom fields you would want to set. After you have provided the user profile information, you must save it by calling </span><code><span style="font-weight: 400;">Countly.userData.save()</span></code><span style="font-weight: 400;">. This would then create a request and send it to the server.</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">// Update the user profile with multiple values
Map&lt;String, Object&gt; userInformation = new HashMap&lt;&gt;();
// Set user information
// ...

Countly.sharedInstance().userProfile().setProperties(userInformation);
Countly.sharedInstance().userProfile().save();

//Update the user profile by setting multiple values in a map
Map&lt;String, String&gt; setValues = new HashMap&lt;&gt;();
// Set user information in the map
// ...
Countly.sharedInstance().userProfile().setProperties(setValues);
Countly.sharedInstance().userProfile().save();</code></pre><p>The keys for predefined user data fields are as follows:</p><figure class="wysiwyg-table wysiwyg-table-align-left"><table>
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
</table></figure><p><span style="font-weight: 400;">Using "" for strings or a negative number for 'byear' will effectively delete that property.</span></p><p><span style="font-weight: 400;"><strong>You may use any key values to be stored and displayed on your Countly backend for custom user properties. </strong></span><strong>Note: keys with . or $ symbols will have those symbols removed.</strong></p><h2 id="h_01HAVQDM5V1TKVHB4XM726FRG6">Modifying Data</h2><p><span style="font-weight: 400;">Additionally, you may perform different manipulations on your custom data values, such as incrementing the current value on a server or storing an array of values under the same property.</span></p><p><span style="font-weight: 400;">You will find the list of available methods below:</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">//set one custom properties
Countly.sharedInstance().userProfile().setProperty("test", "test");
//increment used value by 1
Countly.sharedInstance().userProfile().increment("used");
//increment used value by provided value
Countly.sharedInstance().userProfile().incrementBy("used", 2);
//multiply value by provided value
Countly.sharedInstance().userProfile().multiply("used", 3);
//save maximal value
Countly.sharedInstance().userProfile().saveMax("highscore", 300);
//save minimal value
Countly.sharedInstance().userProfile().saveMin("best_time",60);
//set value if it does not exist
Countly.sharedInstance().userProfile().setOnce("tag", "test");
//insert value to array of unique values
Countly.sharedInstance().userProfile().pushUnique("type", "morning");
//insert value to array which can have duplocates
Countly.sharedInstance().userProfile().push("type", "morning");
//remove value from array
Countly.sharedInstance().userProfile().pull("type", "morning");

//send provided values to server
Countly.sharedInstance().userProfile().save();</code></pre><p>In the end, always call <strong>Countly.sharedInstance().userProfile().save()</strong> to send them to the server.</p><h2 id="h_01HAVQDM5VN01PPTK6B39509QZ">Orientation Tracking</h2><p>To record your applications orientation changes, you need to enable it on your init object like:</p><pre class="wysiwyg-code-block"><code class="language-auto">config.setTrackOrientationChanges(true);</code></pre><p>You need to add this to all of your activities where you want to track orientation:</p><pre class="wysiwyg-code-block"><code class="language-auto">android:configChanges="orientation|screenSize"</code></pre><p>Inside of your manifest, it would look something like this:</p><pre class="wysiwyg-code-block"><code class="language-auto">&lt;activity
    android:name=".ActivityExample"
    android:label="@string/activity_name"
    android:configChanges="orientation|screenSize"&gt;
&lt;/activity&gt;</code></pre><p>To finish your setup for orientation tracking, you need to set up the android callback for "onConfigurationChanged". In those you would have to call "Countly.sharedInstance().onConfigurationChanged(newConfig)". You may set it up similarly to this:</p><pre class="wysiwyg-code-block"><code class="language-auto java">@Override
public void onConfigurationChanged (Configuration newConfig){
    super.onConfigurationChanged(newConfig);
    Countly.sharedInstance().onConfigurationChanged(newConfig);
}</code></pre><h1 id="h_01HAVQDM5V6XZVC2VKJ8FAH4RZ">Application Performance Monitoring</h1><p>This SDK provides a few mechanisms for APM. To browse some of the provided functionality, check the returned interface from here:</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.sharedInstance().apm()</code></pre><p>While using APM calls, you have the ability to provide trace keys by which you can track those parameters in your dashboard. Those keys have to abide by the following regex:</p><pre class="wysiwyg-code-block"><code class="language-auto">/^[a-zA-Z][a-zA-Z0-9_]*$/</code></pre><p>In short, only Latin letters, numbers, and underscores can be used. The key can not start with an underscore or number. The key also has to be shorter than 32 characters.</p><h2 id="h_01HAVQDM5VX8KPWX1H4C11M7CT">Custom Traces</h2><p>Currently, you can use custom traces to record the duration of application processes. At the end of them, you can also provide any additionally gathered data.</p><p>The trace key uniquely identifies the thing you are tracking and the same name will be shown in the dashboard. The SDK does not support tracking multiple events with the same key.</p><p>To start a custom trace, use:</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.sharedInstance().apm().startTrace(String traceKey);</code></pre><p>To end a custom trace, use:</p><pre class="wysiwyg-code-block"><code class="language-auto">Map&lt;String, Integer&gt; customMetric = new HashMap();
customMetric.put("ABC", 1233);
customMetric.put("C44C", 1337);

Countly.sharedInstance().apm().endTrace(String traceKey, customMetric);</code></pre><p>The provided Map of integer values that will be added to that trace in the dashboard.</p><h2 id="h_01HAVQDM5V1NMVMCGPEC7X9P2A">Network Traces</h2><p>You can use the APM to track your requests.</p><p>Call this just before making your network request:</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.sharedInstance().apm().startNetworkRequest(String networkTraceKey, String uniqueId);</code></pre><p>`NetworkTraceKey` would be a unique identifier of the API endpoint you are targeting. `UniqueId` is an identifier for requests for a specific traceKey. In case you have overlapping network requests, you would have a unique id for each of the requests. `NetworkTraceKey` and `UniqueId` are used as a pair to uniquely identify the request you are making.</p><p>Call this after your network request is done:</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.sharedInstance().apm().endNetworkRequest(String networkTraceKey, String uniqueId, int responseCode, int requestPayloadSize, int responsePayloadSize);</code></pre><p>You would provide the same `NetworkTraceKey` and `UniqueId` as starting the request and then also provided the received response code, sent payload size in bytes, and received payload size in bytes.</p><h2 id="h_01HAVQDM5V5QDXFR1G3P3926Z3">Automatic Device Traces</h2><p>Currently, the Android SDK provides 3 automatic traces:</p><ul>
<li data-list-item-id="e19e0def09417488126e5c8e706eb604f">App start time</li>
<li data-list-item-id="e73910fefbbfb2ff2c213598b8991ab68">App time in the background</li>
<li data-list-item-id="e8f2a07c4047e92af86eac06661f5ca3e">App time in foreground</li>
</ul><p>To record app start time you need to implement 3 things.</p><p>First, you must enable this feature in config on init:</p><pre class="wysiwyg-code-block"><code class="language-auto">config.setRecordAppStartTime(true)</code></pre><p>Second, you must call `Countly.applicationOnCreate();` right after your application classes `onCreate` like:</p><pre class="wysiwyg-code-block"><code class="language-auto">public class App extends Application {
    @Override
    public void onCreate() {
        super.onCreate();
        Countly.applicationOnCreate();
        ...
    }
}</code></pre><p>Third, you must initialize countly in your apps Application onStart callback.</p><p>If you do this, you will get the correct on start times.</p><h2 id="h_01HAVQDM5V5NQYRG4BZZ1RKKAY">App Time in Background / Foreground</h2><p>Countly will record the time your users spend in the foreground and background. For this to work, your users need to be given any consent. You also need to provide your Application class to your config object with "setApplication" during init.</p><h1 id="h_01HAVQDM5V1ZB8ECYTH1SPR3Q7">User Consent</h1><p><span style="font-weight: 400;">In an effort to comply with GDPR, starting from 18.04, Countly provides ways to toggle different Countly features on/off depending on the given consent.</span></p><h2 id="h_01HAVQDM5V9TH7NQNWADXD7BS6">Setup During Init</h2><p><span style="font-weight: 400;">The requirement for consent is disabled by default. To enable it, you will have to call </span><code><span style="font-weight: 400;">setRequiresConsent</span></code><span style="font-weight: 400;"> with </span><code><span style="font-weight: 400;">true</span></code><span style="font-weight: 400;"> before initializing Countly.</span></p><pre class="wysiwyg-code-block"><code class="language-auto">CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.setRequiresConsent(true);
Countly.sharedInstance().init(config);</code></pre><p><span style="font-weight: 400;">By default, no consent is given. That means that if no consent is enabled, Countly will not work and no network requests related to its features will be sent. When the consent status of a feature is changed, that change will be sent to the Countly server.</span></p><p><span style="font-weight: 400;">For all features, except </span><code><span style="font-weight: 400;">push</span></code><span style="font-weight: 400;">, consent is not persistent and will have to be set each time before Countly init. Therefore, the storage and persistence of the given consent falls on the SDK integrator.</span></p><p><span style="font-weight: 400;">Consent for features may be given and revoked at any time, but if it is given after Countly init, some features may only work in part.</span></p><p><span style="font-weight: 400;">If consent is removed, but the appropriate function can't be called before the app closes, it should be done upon the next app start, so that any relevant server-side features may be disabled (such as the reverse geo IP for location).</span></p><p><span style="font-weight: 400;">Feature names in the Android SDK are stored as static fields in the class called </span><code><span style="font-weight: 400;">CountlyFeatureNames</span></code><span style="font-weight: 400;">.</span></p><p>The current features are:</p><p>* <code>sessions</code> - tracking when, how often and how long users use your app.</p><p>*<code>events</code> - allow sending events to the server.</p><p>* <code>views</code> - allow the tracking of which views user visits.</p><p>*<code>location</code> - allow the sending of location information.</p><p>* <code>crashes</code> - allow the tracking of crashes, exceptions, and errors.</p><p>*<code>attribution</code> - allow tracking of which campaign did the user come from.</p><p>* <code>users</code> - allow the collecting/providing of user information, including custom properties.</p><p>*<code>push</code> - allow push notifications.</p><p>* <code>starRating</code> - allow their rating and feedback to be sent.</p><p>*<code>apm</code> - allow usage of APM features and collection of APM related. data</p><p>* <code>feedback</code> - allow to show the survey and nps feedback widgets.</p><p>* <code>remoteConfig</code> - allow to download remote config values from your server.</p><h2 id="h_01HAVQDM5VH4GZ0YG1S0G6XWGZ">Changing Consent</h2><p><span style="font-weight: 400;">There are 3 ways of changing feature consent:</span></p><ul><li data-list-item-id="e1c69155d7765257e739bdb9b8fe6d4ec">
<code><span style="font-weight: 400;">giveConsent</span></code><span style="font-weight: 400;">/</span><code><span style="font-weight: 400;">removeConsent</span></code><span style="font-weight: 400;"> - gives or removes consent to a specific feature.</span>
</li></ul><pre class="wysiwyg-code-block"><code class="language-auto java">// give consent to "sessions" feature
Countly.sharedInstance().giveConsent(new String[]{Countly.CountlyFeatureNames.sessions});

// remove consent from "sessions" feature
Countly.sharedInstance().removeConsent(new String[]{Countly.CountlyFeatureNames.sessions});</code></pre><ul><li data-list-item-id="e0816608f11b1ea2c93582637e449471c">
<code>setConsent</code> - set consent to a specific (true/false) value</li></ul><pre class="wysiwyg-code-block"><code class="language-auto java">// give consent to "sessions" feature
Countly.sharedInstance().setConsent(new String[]{Countly.CountlyFeatureNames.sessions}, true);

// remove consent from "sessions" feature
Countly.sharedInstance().setConsent(new String[]{Countly.CountlyFeatureNames.sessions}, false);</code></pre><ul><li data-list-item-id="e59313f78614825c5c621b4974c55cd8c">
<code>setConsentFeatureGroup</code> - set consent for a feature group to a specific (true/false) value</li></ul><pre class="wysiwyg-code-block"><code class="language-auto java">// prepare features that should be added to the group
String[] groupFeatures = new String[]{ Countly.CountlyFeatureNames.sessions, Countly.CountlyFeatureNames.location };

String groupName = "featureGroup1";

// give consent to "sessions" and "location" feature with a single consent group call
Countly.sharedInstance().setConsentFeatureGroup(groupName, true);

// remove consent from "sessions" and "location" feature with a single consent group call
Countly.sharedInstance().setConsentFeatureGroup(groupName, false);</code></pre><h2 id="h_01HAVQDM5VJQQ6HG65RTFF30V5">Feature Groups</h2><p><span style="font-weight: 400;">Features may be put into groups. By doing this, you may give/remove consent to multiple features in the same call. They may be created using </span><code><span style="font-weight: 400;">createFeatureGroup</span></code><span style="font-weight: 400;">. Those groups are not persistent and must be created on every restart.</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">// prepare features that should be added to the group
String[] groupFeatures = new String[]{ Countly.CountlyFeatureNames.sessions, Countly.CountlyFeatureNames.location };

// create the feature group
Countly.sharedInstance().createFeatureGroup("groupName", groupFeatures);</code></pre><h1 id="h_01HAVQDM5VQ3PVAC0AHJ116BCQ">Security and Privacy</h1><h2 id="h_01HAVQDM5V4JB48BB1H8JQQKT2">Parameter Tamper Protection</h2><p><span style="font-weight: 400;">You may set the optional </span><code><span style="font-weight: 400;">salt</span></code><span style="font-weight: 400;"> to be used for calculating the checksum of requested data which will be sent with each request, using the </span><code><span style="font-weight: 400;">&amp;checksum</span></code><span style="font-weight: 400;"> field. You will need to set exactly the same </span><code><span style="font-weight: 400;">salt</span></code><span style="font-weight: 400;"> on the Countly server. If the </span><code><span style="font-weight: 400;">salt</span></code><span style="font-weight: 400;"> on the Countly server is set, all requests would be checked for the validity of the </span><code><span style="font-weight: 400;">&amp;checksum</span></code><span style="font-weight: 400;"> field before being processed.</span></p><pre class="wysiwyg-code-block"><code class="language-auto">CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.setParameterTamperingProtectionSalt("salt");
Countly.sharedInstance().init(config);</code></pre><h2 id="h_01HAVQDM5VSW75AMVE99287SBX">SSL Certificate Pinning</h2><p>Public key and certificate pinning are techniques that improve communication security by eliminating the threat of <a href="https://en.wikipedia.org/wiki/Man-in-the-middle_attack">man-in-the-middle attack (MiM)</a> in SSL connections. </p><p>When you supply a list of acceptable SSL certificates to Countly SDK with either <code>countlyConfig.enablePublicKeyPinning()</code> or <code>countlyConfig.enableCertificatePinning()</code>, it will ensure that connection is made with one of the public keys specified or one of the certificates specified respectively. Using whole certificate pinning is somewhat safer, but using public key pinning is preferred since certificates can be rotated and do expire while public keys don't (assuming you don't change your CA).</p><p>Pinning is done during init through the CountlyConfig object.</p><p>To get the current public key or whole certificate from your server you can use one of these snippets (replace try.count.ly with your server name):</p><pre class="wysiwyg-code-block"><code class="language-auto">//get the public key
openssl s_client -connect try.count.ly:443 | openssl x509 -pubkey -noout

//get the list of certificates
openssl s_client -connect try.count.ly:443 -showcerts</code></pre><p>In the certificate case, the first entry would be the certificate for your server (what you need to enter into SDK configuration) and the rest would be the chain of trust to the root certificate authority.</p><p>Here is an example of public key pinning for the <strong>try.count.ly</strong> server.</p><pre class="wysiwyg-code-block"><code class="language-auto">//sample certificate for the countly try server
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
Countly.sharedInstance().init(countlyConfig);</code></pre><p>In case you get a <code>CertificateException</code> with <code>"Public keys didn't pass checks"</code> that means the certificate or public key for the reached server did not match to any one of the provided ones. Usually, it means that your provided certificate is wrong.</p><p>In case you encounter some other certificate or SSL related exception, <a href="https://developer.android.com/training/articles/security-ssl" target="_blank" rel="noopener noreferrer">here </a>is a list of the common reasons for issues.</p><p>In case of those issues, sometimes a good way of exploring the cause of the problem further is the same openssl certificate command:</p><pre class="wysiwyg-code-block"><code class="language-auto">openssl s_client -connect try.count.ly:443 -showcerts</code></pre><p>It's error codes can sometimes lead you to a solution.</p><p>A common issue, which can be encountered is that the server's certificate does not contain the full chain of trust in it and it shows only 1 entry. In such cases, <a href="https://serverfault.com/questions/875297/verify-return-code-21-unable-to-verify-the-first-certificate-lets-encrypt-apa" target="_blank" rel="noopener noreferrer">this</a> may be helpful.</p><h2 id="h_01HAVQDM5WB4SK90KZYJE329MK">Using Proguard</h2><p><span style="font-weight: 400;">Proguard obfuscates the Messaging classes. If you use Countly Messaging in your application, you will need to add the following lines to your Proguard rules file:</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">-keep class ly.count.android.sdk.** {*; }</code></pre><p>More info can be found <a href="https://developer.android.com/studio/build/shrink-code#keep-code" target="_blank" rel="noopener noreferrer">here</a>.</p><h1 id="h_01HAVQDM5WSC106V395S088B7G">Other Features and Notes</h1><h2 id="h_01HAVQDM5W7FF117WDF6NGFV5K">SDK Config Parameters Explained</h2><p>These are the methods that lets you set values in your Countly config object:</p><ul>
<li data-list-item-id="e7fca1beaba99820503b4d13a66f00ec7">
<strong>setContext(Context context)</strong> - Mandatory. Sets Android context.</li>
<li data-list-item-id="e9dbcbc8a14df14d048043524bcf97f32">
<strong>setServerURL(String serverURL)</strong> - Mandatory. Sets the URL of the Countly server to submit data to.</li>
<li data-list-item-id="efed615d44b3fee3ac220f510258c0416">
<strong>setAppKey(String appKey)</strong> - Mandatory. Sets the app key for the application being tracked.</li>
<li data-list-item-id="e203088d11027843b3dce8d31c6ac5bf4">
<strong>setDeviceId(String deviceID)</strong> - Sets the unique ID for the device the app is running on. Null means that Countly will use OpenUDID or Google Advertising ID.</li>
<li data-list-item-id="e80fc370136571a30bc7b66015d2e1472">
<strong>setIdMode(DeviceIdType idMode)</strong> - Sets the device ID generation strategy Countly should use (OpenUDID or Google Advertising ID).</li>
<li data-list-item-id="e8532464db561636c2139a2b3b13cc94c">
<strong>setStarRatingSessionLimit(int starRatingLimit)</strong> - Sets the limit after how many sessions the automatic star rating dialog is shown.</li>
<li data-list-item-id="e024bd259f33f264ec854f178aacab305">
<strong>setStarRatingCallback(StarRatingCallback starRatingCallback)</strong> - Sets the callback function that will be called from the automatic star rating dialog.</li>
<li data-list-item-id="e73db333a9868c0932b067d5f1482fb66">
<strong>setStarRatingTextTitle(String starRatingTextTitle)</strong> - Sets the title text for the star rating dialogs.</li>
<li data-list-item-id="e09f3e4f325983d253047f6f9ca44d2bc">
<strong>setStarRatingTextMessage(String starRatingTextMessage)</strong> - Sets the message text for the star rating dialogs.</li>
<li data-list-item-id="e3948d22b131fa6376490f7bc43783087">
<strong>setStarRatingTextDismiss(String starRatingTextDismiss)</strong> - Sets the dismiss button text for the star rating dialogs.</li>
<li data-list-item-id="eae4ea090d9feedbc25c45cef41aaa8ac">
<strong>setLoggingEnabled(boolean enabled)</strong> - Enables or disables internal debugging logs.</li>
<li data-list-item-id="e617c34cafe5f5dbc3bcba2cbe2fd0a1b">
<strong>enableCrashReporting()</strong> - Enables uncaught crash reporting.</li>
<li data-list-item-id="e58c20c3dd79a74fc1554db3bcb0c2688">
<strong>setViewTracking(boolean enable)</strong> - Enables or disables automatic view tracking.</li>
<li data-list-item-id="e88bc5d57369d8b77fb035e8fc6634ec1">
<strong>setAutoTrackingUseShortName(boolean enable)</strong> - Enables or disables the use of short names for automatic activity tracking.</li>
<li data-list-item-id="ed949aa811dfd5905a36ae16b66dd233c">
<strong>setAutomaticViewSegmentation(Map&lt;String, Object&gt; segmentation)</strong> - Sets the automatic view segmentation.</li>
<li data-list-item-id="ed5cd549d2b36cfbd286b7437d6e53378">
<strong>setAutoTrackingExceptions(Class[] exceptions)</strong> - Sets activities to be excluded from automatic view tracking.</li>
<li data-list-item-id="eab573b6b7de3e394b91ef1ad7baa503c">
<strong>addCustomNetworkRequestHeaders(Map&lt;String, String&gt; customHeaderValues)</strong> - Adds custom header key/value pairs to each request.</li>
<li data-list-item-id="eadf5ed320bf33a8a9f216011f657d5cc">
<strong>setPushIntentAddMetadata(boolean enable)</strong> - Enables or disables adding metadata to push intents.</li>
<li data-list-item-id="e840588c49f109ed63af9a73430b7f863">
<strong>setRemoteConfigAutomaticDownload(boolean enabled, RemoteConfigCallback callback)</strong> - If enabled, automatically downloads the newest remote config values.</li>
<li data-list-item-id="ea8b598daf2d66bbc98207981f012c1eb">
<strong>setRequiresConsent(boolean shouldRequireConsent)</strong> - Set if consent should be required.</li>
<li data-list-item-id="e64e30aac7b87ce96915e4a90a3c20589">
<strong>setConsentEnabled(String[] featureNames)</strong> - Sets which features are enabled in case consent is required.</li>
<li data-list-item-id="ebc20b01f6910b0cba00e97dbaa574c9e">
<strong>setHttpPostForced(boolean isForced)</strong> - Set the override for forcing to use HTTP POST for all connections to the server.</li>
<li data-list-item-id="ea176eb4bc366acd895e174b274f35ce8">
<strong>enableTemporaryDeviceIdMode()</strong> - Enable temporary device ID mode.</li>
<li data-list-item-id="ea73e1d4c6a9639cefe2540551f019f08">
<strong>setCrashFilterCallback(CrashFilterCallback callback)</strong> - Set crash filter callback.</li>
<li data-list-item-id="eb8a711c5368ade5b38462d4e89f52c17">
<strong>setParameterTamperingProtectionSalt(String salt)</strong> - Set parameter tampering protection salt.</li>
<li data-list-item-id="e145570a094d520427a09511b1d65b4fa">
<strong>setTrackOrientationChanges(boolean shouldTrackOrientation)</strong> - Set track orientation changes.</li>
<li data-list-item-id="ed036f68a5c7c0ea1c04d9b4f489dcda1">
<strong>setRecordAllThreadsWithCrash()</strong> - Set record all threads with crash.</li>
<li data-list-item-id="eae95a46439614c00bbd13b8d0c9b455c">
<strong>setEnableAttribution()</strong> - Enables or disables attribution.</li>
<li data-list-item-id="e7afb9847e0cc8990ac5646634bacb63c">
<strong>enablePublicKeyPinning()</strong> - Allows public key pinning by providing a list of SSL certificates.</li>
<li data-list-item-id="e83465ef7756e2adfcdccea8fa71c3359">
<strong>enableCertificatePinning()</strong> - Allows certificate pinning by providing a list of SSL certificates.</li>
<li data-list-item-id="e62115100f13623d94ad1bbff3a1e5596">
<strong>setShouldIgnoreAppCrawlers()</strong> - Specifies if the Countly SDK should ignore app crawlers.</li>
<li data-list-item-id="ed72b1f6d97191fa6c1f5d25d08b696bc">
<strong>setAppCrawlerNames()</strong> - Specifies the names of app crawlers to be ignored.</li>
<li data-list-item-id="e40b52232576cb175b9ff7653e5cd7491">
<strong>setEventQueueSizeToSend()</strong> - Sets the threshold for event grouping.</li>
<li data-list-item-id="e3295c872a16a42f942f0269a038d8803">
<strong>enableManualSessionControl()</strong> - Enables manual session control.</li>
<li data-list-item-id="e1fa002cb0f8adb055b53c831c5b62d8d">
<strong>setCustomCrashSegment()</strong> - Sets custom crash segmentation information to be added to all recorded crashes.</li>
<li data-list-item-id="e7b700bf13336e4ac40af0b84041680be">
<strong>setRecordAllThreadsWithCrash()</strong> - Sets record all threads with crash.</li>
<li data-list-item-id="e390e18ea26d667240c24b5dd9fffed95">
<strong>checkForNativeCrashDumps(boolean checkForDumps)</strong> - Set the check for native crash dumps.</li>
<li data-list-item-id="e2f0c0b6621e17a4ab6b56b45d65affac">
<strong>setUpdateSessionTimerDelay(int delay)</strong> - Sets the interval for the automatic session update calls (min value 1 sec, max value 10 min).</li>
<li data-list-item-id="efb5222e08912da4d86cb97709e9c727f">
<strong>setCountlyStore(CountlyStore store)</strong> - Sets the Countly store for use during testing.</li>
<li data-list-item-id="e9c3c73587a7b3dc387a68a36bef84668">
<strong>setDisableUpdateSessionRequests(boolean disable)</strong> - Disables periodic session time updates.</li>
<li data-list-item-id="e5fd942fc5904cb5c166de70568fa7840">
<strong>setIfStarRatingDialogIsCancellable(boolean isCancellable)</strong> - Sets if the star rating dialog is cancellable.</li>
<li data-list-item-id="eb073a939c6afc2a459c2806f74b5d1da">
<strong>setIfStarRatingShownAutomatically(boolean isShownAutomatically)</strong> - Sets if the star rating should be shown automatically.</li>
<li data-list-item-id="e8e6dff1133323bb219d6ccdb70ca2075">
<strong>setStarRatingDisableAskingForEachAppVersion(boolean disableAsking)</strong> - Sets if the star rating is shown only once per app lifetime.</li>
<li data-list-item-id="e9373c48a2177d0bcb7fa3340d3bfe093">
<strong>setApplication(Application application)</strong> - Sets the link to the application class.</li>
<li data-list-item-id="ec478285d6eef603ed76255ca2e46da1d">
<strong>setRecordAppStartTime(boolean recordAppStartTime)</strong> - Enables the recording of the app start time.</li>
<li data-list-item-id="ea11ecf009f3349306f6a21f5c5f91e96">
<strong>setDisableLocation()</strong> - Disables location tracking.</li>
<li data-list-item-id="eb10a5d01e1839956ea6bcbc1dac63120">
<strong>setLocation(String country_code, String city, String gpsCoordinates, String ipAddress)</strong> - Sets location parameters.</li>
<li data-list-item-id="ebe9379fd1837455c139d4021c1e2c8af">
<strong>setMetricOverride(Map&lt;String, String&gt; providedMetricOverride)</strong> - Sets the metrics you want to override or additional custom metrics you want to provide. For more information on this, check <a href="#h_01GVJB16Q86TAX1AJ0QZZ5VR9N" target="_self">here</a>.</li>
<li data-list-item-id="ee2ed405d6d60ac00aa7a9f154dd23b40">
<strong>setAppStartTimestampOverride(long appStartTimestampOverride)</strong> - Overrides the app start timestamp.</li>
<li data-list-item-id="ef50e5800795b0a0a90c0e657a32723e3">
<strong>enableManualAppLoadedTrigger()</strong> - Enables manual trigger of the moment when the app has finished loading.</li>
<li data-list-item-id="e2e4fac587d270af7d24b4c0e22aa0392">
<strong>enableManualForegroundBackgroundTriggerAPM()</strong> - Enables manual control of triggers.</li>
<li data-list-item-id="e029c5e48335379f37c48dab091feac09">
<strong>setLogListener(ModuleLog.LogCallback logCallback)</strong> - Adds a log callback that duplicates all logs done by the SDK.</li>
<li data-list-item-id="ed701a808d7075450902dc739e76b6dd6">
<strong>setMaxRequestQueueSize(int newMaxSize)</strong> - Sets the new maximum size for the request queue.</li>
<li data-list-item-id="efb0f49fe4716990900ca969872742558">
<strong>setDirectAttribution(String campaignType, String campaignData)</strong> - Reports direct user attribution.</li>
<li data-list-item-id="ed5c1140dece8f2a6713688c3d245503a">
<strong>setIndirectAttribution(Map&lt;String, String&gt; attributionValues)</strong> - Reports indirect user attribution.</li>
<li data-list-item-id="e286bff30df91fb992b26b106e7b2aa6f">
<strong>setUserProperties(Map&lt;String, Object&gt; userProperties)</strong> - Provides user properties that would be sent as soon as possible.</li>
<li data-list-item-id="e9dda21020363d0df2c0ffab54a8ac0b3">
<strong>enableExplicitStorageMode()</strong> - If this mode is enabled then the SDK not write the request and event queues to disk until the explicit write signal is given.</li>
</ul><h2 id="h_01HAVQDM5WJGFZ1DHDZR246KHR">Setting Event Queue Threshold</h2><p>Events get grouped together and are sent either every minute or after the unsent event count reaches a threshold. By default it is 10. If you would like to change this, call:</p><pre class="wysiwyg-code-block"><code class="language-auto">config.setEventQueueSizeToSend(6);</code></pre><h2 id="h_01HAVQDM5WA5VVGKQ621NGQBM5">Setting Maximum Request Queue Size</h2><p>When you initialize Countly, you can specify a value for the setMaxRequestQueueSize flag. This flag limits the number of requests that can be stored in the request queue when the Countly server is unavailable or experiencing connection problems.</p><p>If the server is down, requests sent to it will be queued on the device. If the number of queued requests becomes excessive, it can cause problems with delivering the requests to the server, and can also take up valuable storage space on the device. To prevent this from happening, the setMaxRequestQueueSize flag limits the number of requests that can be stored in the queue.</p><p>If the number of requests in the queue reaches the setMaxRequestQueueSize limit, the oldest requests in the queue will be dropped, and the newest requests will take their place. This ensures that the queue doesn't become too large, and that the most recent requests are prioritized for delivery.</p><p>If you do not specify a value for the setMaxRequestQueueSize flag, the default setting of 1,000 will be used.</p><pre class="wysiwyg-code-block"><code class="language-auto Java">config.setMaxRequestQueueSize(5000);</code></pre><h2 id="h_01HAVQDM5WN10RWACEV23XM4F1">Checking If the SDK Has Been Initialized</h2><p><span style="font-weight: 400;">In case you would like to check if init has been called, you may use the following function:</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">Countly.sharedInstance().isInitialized();</code></pre><h2 id="h_01HAVQDM5WX9QJWDJ4GM0CCHTB">Attribution</h2><p><a href="https://support.count.ly/hc/en-us/articles/360037639271-Attribution-Analytics">Countly Attribution Analytics</a> allows you to measure your marketing campaign performance by attributing installs from specific campaigns. This feature is available for the Enterprise Edition, but currently server side support for this is limited.</p><p><span style="font-weight: 400;"><strong>For more information about how to set up your campaigns, please </strong></span><a href="https://support.count.ly/hc/en-us/articles/360037639271-Attribution-Analytics"><span style="font-weight: 400;"><strong>review this documentation</strong></span></a><span style="font-weight: 400;"><strong>.</strong></span></p><p><span style="font-weight: 400;"><strong>To report install attribution, you would perform the following request:</strong></span></p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.sharedInstance().attribution().recordDirectAttribution("countly", "{'cid':'campaign_id', 'cuid':'campaign_user_id'}");</code></pre><p><span style="font-weight: 400;"><strong>In the place of "campaign_id" you would put your retrieved campaign ID value, and in place of "campaign_user_id" you would put your campaign user ID.</strong></span></p><p><span style="font-weight: 400;"><strong>For information on how to get these install attribution values, we recommend looking into </strong></span><a href="https://developer.android.com/reference/com/android/installreferrer/api/InstallReferrerClient" target="_blank" rel="noopener noreferrer"><span style="font-weight: 400;"><strong>"InstallReferrerClient".</strong></span></a><span style="font-weight: 400;"></span></p><p><span style="font-weight: 400;"><strong>If you would want to record the advertising ID of the user, you would execute the following code with the retrieved value:</strong></span></p><pre class="wysiwyg-code-block"><code class="language-auto">Map&lt;String, String&gt; attributionValues = new HashMap&lt;&gt;();
attributionValues.put(AttributionIndirectKey.AdvertisingID, "valid_advertising_id_value");
Countly.sharedInstance().attribution().recordIndirectAttribution(attributionValues);</code></pre><p> </p><h2 id="h_01HAVQDM5W0N9ZJFASS6KMGPD2">Forcing HTTP POST</h2><p>If the data sent to the server is short enough, the SDK will use HTTP GET requests. To override that behavior so that HTTP POST requests are used in all cases, you will need to set "setHttpPostForced" flag as true in your init config.</p><pre class="wysiwyg-code-block"><code class="language-auto java">// enable it at your init config
CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
config.setHttpPostForced(true);

// or set it to false
config.setHttpPostForced(false);
</code></pre><h2 id="h_01HAVQDM5W8GFBCZ3B8CFT5BHF">Custom HTTP Header Values</h2><p><span style="font-weight: 400;">In case you would like to add custom header key/value pairs to each request sent to the Countly server, you may make the following call:</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">HashMap&lt;String, String&gt; customHeaderValues = new HashMap&lt;&gt;();
customHeaderValues.put("foo", "bar");

Countly.sharedInstance().addCustomNetworkRequestHeaders(customHeaderValues);</code></pre><p><span style="font-weight: 400;">The provided values will override any previously stored value pairs. In case you would like to erase any previously stored pairs, provide </span><code><span style="font-weight: 400;">null</span></code><span style="font-weight: 400;">.</span></p><h2 id="h_01GVJB16Q86TAX1AJ0QZZ5VR9N">Custom Metrics</h2><p>During some specific circumstances, like beginning a session or requesting remote config, the SDK is sending device metrics.</p><p>It is possible for you to either override the sent metrics (like the application version for some specific variant) or provide either your own custom metrics. If you are providing your own custom metrics, you would need your own custom plugin server-side which would interpret it appropriately. If there is no plugin to handle those custom values, they will be ignored.</p><pre class="wysiwyg-code-block"><code class="language-auto">//provide custom metric values
Map&lt;String, String&gt; metricOverride = new HashMap&lt;&gt;();
metricOverride.put("SomeKey", "123");
metricOverride.put("_app_version", "custom_version-123");

setMetricOverride(metricOverride);</code></pre><p>For more information on the specific metric keys used by Countly, check <a href="https://support.count.ly/hc/en-us/articles/9290669873305#setting-custom-user-metrics" target="_self">here</a>.</p><h2 id="h_01HAVQDM5W9DMJ3Y6NXNCCVW0J">Log Listener</h2><p>Android SDK lets you handle its internal logs by allowing you to provide a callback to listen to its log output. This callback must be put inside the Countly config object with the help of the <code>setLogListener()</code> method. This callback should return two parameters: first, the String log message, and second, the log level enum. Using these two pieces of information, you should be able to do anything you see fit with these logs.</p><p>An example usage:</p><pre class="wysiwyg-code-block"><code class="language-auto">
 CountlyConfig config = (new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL))
            .setLoggingEnabled(true)
            .setLogListener(new ModuleLog.LogCallback() {
                @Override public void LogHappened(String logMessage, ModuleLog.LogLevel logLevel) {
                    // do something according to the log level
                    switch (logLevel) {
                        case Verbose:
                            // do something
                            break;
                        case Debug:
                            // do something
                            break;
                        case Info:
                            // do something
                            break;
                        case Warning:
                            // do something
                            break;
                        case Error:
                            // do something
                            break;
                    }
                }
            });
</code></pre><h2 id="h_01HAVQDM5WA2JSJS8Z6RBXFP0E">Receiving and Showing Badge Numbers from Push Notifications</h2><p><span style="font-weight: 400;">While showing badges isn't supported natively for versions before Android O, there are some devices and launchers that support it. Therefore, you may want to implement such a feature in your app. However, not all devices will support badges.</span></p><p><span style="font-weight: 400;">While creating a new message in the messaging overview and preparing its content, there is an optional prompt called "Add iOS badge". You may use this prompt to also send badges to Android devices.</span></p><div class="img-container"><img src="https://count.ly/images/guide/5fbc4a2-Ekran_Resmi_2017-01-27_07.15.34.png"></div><p><span style="font-weight: 400;">In order to receive this badge number in your application, you must subscribe to the broadcasts about received messages. There you will be informed about all received push notifications using Message and the bundle. The badge number is sent with the key "badge". You may use it to extract the badge number from the bundle received and then use it to display badge numbers with your implementation of choice.</span></p><p><span style="font-weight: 400;">In the example below, we use a badge library called </span><a href="https://github.com/leolin310148/ShortcutBadger"><span style="font-weight: 400;">ShortcutBadger</span></a><span style="font-weight: 400;">, which is used for showing badge notifications on Android devices. You can reach instructions on how to implement it into your Android project </span><a href="https://github.com/leolin310148/ShortcutBadger#usage" target="_blank" rel="noopener noreferrer">here</a><span style="font-weight: 400;">.</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">/** Register for broadcast action if you need to be notified when Countly message received */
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
registerReceiver(messageReceiver, filter);</code></pre><h2 id="h_01HAVQDM5WVPT3XKJ34J970NPA">Checking If onStart Has Been Called</h2><p><span style="font-weight: 400;">For some applications, there might a use case where the developer would like to check if the Countly SDK </span><code><span style="font-weight: 400;">onStart</span></code><span style="font-weight: 400;"> function has been called. To do so, they may use the following call:</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">Countly.sharedInstance().hasBeenCalledOnStart();</code></pre><h2 id="h_01HAVQDM5W40D12YAEZ9SW29KK">Ignoring App Crawlers</h2><p><span style="font-weight: 400;">Sometimes server data might be polluted with app crawlers which are not real users, and you would like to ignore them. Starting from the 17.05 release, it's possible to ignore app crawlers by filtering on the app level. The current version does that, using device names. Internally, the Countly SDK has a list of crawler device names. If a device name matches one from that list, no information is sent to the server.</span></p><p><span style="font-weight: 400;">At the moment, that list has only one entry: "Calypso AppCrawler". In the future we might add more crawler device names if such are reported. If you have encountered a crawler that is not on that list, and you would like to ignore it, you may add it to your SDK list yourself by calling </span><code><span style="font-weight: 400;">addAppCrawlerName</span></code><span style="font-weight: 400;">.</span></p><p><span style="font-weight: 400;">Currently, the SDK ignores crawlers by default. If you would like to change this setting, use </span><code><span style="font-weight: 400;">ifShouldIgnoreCrawlers</span></code><span style="font-weight: 400;">. If you would like to check if the current device was detected as a crawler, use </span><code><span style="font-weight: 400;">isDeviceAppCrawler</span></code><span style="font-weight: 400;">. Detection is done in the init function, meaning you would have to add the crawler names before that and perform the check after.</span></p><pre class="wysiwyg-code-block"><code class="language-auto java">CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);

//set that the sdk should ignore app crawlers
config.setShouldIgnoreAppCrawlers(true);

//set that the sdk should not ignore app crawlers
config.setShouldIgnoreAppCrawlers(false);

//add app crawler device names to ignore
config.setAppCrawlerNames(new String[] { "App Crawler" });

//returns true if this device is detected as a app crawler and false otherwise
Countly.sharedInstance().requestQueue().isDeviceAppCrawler();</code></pre><h2 id="h_01HAVQDM5WXRHGD4ETK4THSKXY">Interacting with the Internal Request Queue</h2><p>When recording events or activities, the requests don't always get sent immediately. Events get grouped together and sometimes there is no connection to the server and the requests can't be sent.</p><p>There are two ways how to interact with this request queue at the moment. </p><p>You can force the SDK to try to send the requests immediately:</p><pre class="wysiwyg-code-block"><code class="language-auto">//Doing internally stored requests
Countly.sharedInstance().requestQueue().attemptToSendStoredRequests();</code></pre><p>This way the SDK will not wait for its internal triggers and it will try to empty the queue on demand.</p><p>There are some circumstances where you would want to delete all stored requests. Then you would call:</p><pre class="wysiwyg-code-block"><code class="language-auto">//Delete all stored requests in queue
Countly.sharedInstance().requestQueue().flushQueues();</code></pre><h2 id="h_01HAVQDM5W7W375FCJET7Z57CW">Direct Request</h2><p><span style="font-weight: 400;">This feature allows you to create custom functionality or implement features that the SDK might be lacking at that moment.</span></p><p><span style="font-weight: 400;">This feature should not be used lightly as improper usage can lead to problems.</span></p><p><span style="font-weight: 400;">This exposes a call where you can provide custom key/value pairs with </span><code><span style="font-weight: 400;">Map&lt;String, String&gt;</span></code><span style="font-weight: 400;">. These will be added to a base request created by the SDK. The base parameters will have things like time-related fields, device ID, app key, checksums, etc. These base parameters are protected fields and can't be overridden.</span></p><p><span style="font-weight: 400;">If consent would be required then the SDK will make sure that any consent has been given. The SDK will not perform any additional consent checks. It is up to the developer to make sure that they have the right consent to record the information they are trying to record.</span></p><p><span style="font-weight: 400;">These key/value pairs should be of simple string or stringified JSON. The simplest way to pass a stringified JSON is to create a JSONObject/JSONArray and call the toString() function on it to convert it to a stringified JSON.</span><br> </p><pre class="wysiwyg-code-block"><code class="language-auto">Map&lt;String, String&gt; requestMap = new HashMap&lt;&gt;();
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
Countly.sharedInstance().requestQueue().addDirectRequest(requestMap);</code></pre><h2 id="h_01HAVQDM5WCX9V0KET8KJG69WH">Explicit Storage Mode</h2><p>The Explicit Storage Mode is a feature that allows you to control the frequency of writes to your device's storage.</p><p>With this mode enabled, the Countly SDK's request and event queues will be stored only in memory and will not be automatically persisted to storage when changes occur. Instead, the host app must explicitly signal when the queues should be persisted to storage.</p><p>Please note that using this mode increases the risk of data loss and data duplication if persistence synchronization is not implemented correctly.</p><p>To enable Explicit Storage Mode during initialization, use the following configuration option:</p><pre class="wysiwyg-code-block"><code class="language-auto">config.enableExplicitStorageMode();</code></pre><p>To write the memory queues to storage, use the following method:</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.sharedInstance().requestQueue().esWriteCachesToPersistence();</code></pre><p>If you want know if any writes were performed, you can also use the following variant. It allows you to set a callback that would inform you if anything was written to storage. If your memory cache state would be the same as your perisent storage state, no writes would be performed.</p><pre class="wysiwyg-code-block"><code class="language-auto">Countly.sharedInstance().requestQueue().esWriteCachesToPersistence(new ExplicitStorageCallback() {
    @Override public void WriteToStorageFinished(boolean writeWasPerformed) {
        if (writeWasPerformed) {
            Log.d(Countly.TAG, "Memory cache ouf of sync with persistent storage. New state was written to storage.");
        } else {
            Log.d(Countly.TAG, "Memory cache matches persistent storage. No writes were performed.");
        }
    }
});</code></pre><p>Like mentioned before, inpropper usage can lead to data loss or data duplication.</p><p>Data loss can occur when you have recorded new data and there is no or slow connection to your server. If your app would crash or exit before the SDK is able to send that data or before you had the ability to call <code>esWriteCacheToStorage</code> , that information would be lost.</p><p>Data duplication can occur when you have recorded data and have called <code>esWriteCacheToStorage</code> before it is sent to your server. This would then persist the "full" queues to storage. After this point the data would have been successfully sent to your server, but then no call would be made to <code>esWriteCacheToStorage</code> before the app crashes or exits. During the next init of the SDK it would then load the persistent state from storage to memory and try sending those requests. When that would happen, the SDK would attempt to send requests that were already successfully sent to the server.</p><p>We recommend using Explicit Storage Mode only in scenarios where reducing the frequency of writes to storage is critical to the performance of your app. In other scenarios, we recommend using the default storage behavior provided by the Countly SDK.</p><h2 id="h_01HAVQDM5W6FJH42AFSGV7FZ2T">Server Configuration</h2><div class="callout callout--warning"><p>This is an experimental feature!</p></div><p>You can make your SDK fetch some configurations you have set in your Countly server by setting <code>enableServerConfiguration</code> during init:</p><pre class="wysiwyg-code-block"><code class="language-auto java">config.enableServerConfiguration()</code></pre><h2 id="h_01HAVQDM5W9GE8E1C64J6SDFSA">A/B Testing Variant Information</h2><p>You can access all the A/B test variants for your Countly application within your mobile app. This information can be useful while testing your app with different variants. There are four calls you can use for downloading, accessing, and enrolling for your variants.</p><h3 id="h_01HAVQDM5WJ8CE1M91VEM19Q50">Downloading Test Variants</h3><p>You can download a map of all A/B testing parameters (keys) and variants associated with it:</p><pre class="wysiwyg-code-block"><code class="language-auto java">Countly.sharedInstance().remoteConfig().TestingDownloadVariantInformation(RCVariantCallback completionCallback)</code></pre><p>You can provide an RCVariantCallback (which is optional) to be called when the fetching process ends. Depending on the situation, this would return a RequestResponse Enum (Success, NetworkIssue, or Error) as the first parameter and a String error as the second parameter if there was an error ("null" otherwise). A sample usage would be like this:</p><pre class="wysiwyg-code-block"><code class="language-auto java">Countly.sharedInstance().remoteConfig().TestingDownloadVariantInformation(new RCVariantCallback() {
    @Override
    public void callback(RequestResponse result, String error) {
        if (result == RequestResponse.Success) {
            // do sth after the success
        } else {
            // do sth after failure
        }
    }
});
</code></pre><h3 id="h_01HAVQDM5W9H55CWDRP16AQD8M">Accessing Fetched Test Variants</h3><p>When test variants are downloaded, they are saved to the memory. If the memory is erased, you must download the variants again. So a common flow is to use the fetched values right after fetching them. To access all fetched values, you can use:</p><pre class="wysiwyg-code-block"><code class="language-auto java">Countly.sharedInstance().remoteConfig().testingGetAllVariants()</code></pre><p>This would return a Map&lt;String, String[]&gt; where a test's parameter is associated with all variants under that parameter. The parameter would be the key, and its value would be a String Array of variants. For example:</p><pre class="wysiwyg-code-block"><code class="language-auto java">{
  "key_1" : ["variant_1", "variant_2"],
  "key_2" : ["variant_3"]
}
</code></pre><p>Or instead you can get the variants of a specific key:</p><pre class="wysiwyg-code-block"><code class="language-auto java">Countly.sharedInstance().remoteConfig().testingGetVariantsForKey(String valueKey)</code></pre><p>This would only return a String Array (String[]) of variants for that specific key. If no variants were present for a key, it would return an empty array. A typical result would look like this:</p><pre class="wysiwyg-code-block"><code class="language-auto java">["variant_1", "variant_2"]
</code></pre><h3 id="h_01HAVQDM5WZC2205HT23Z4Y14R">Enrolling For a Variant</h3><p>After fetching A/B testing parameters and variants from your server, next you would like to enroll the user to a specific variant. To do this, you can use the following method:</p><pre class="wysiwyg-code-block"><code class="language-auto java">Countly.sharedInstance().remoteConfig().testingEnrollIntoVariant(String keyName, String variantName, RCVariantCallback completionCallback)</code></pre><p>Here the 'valueKey' would be the parameter of your A/B test, and 'variantName' is the variant you have fetched and selected to enroll for. The RCVariantCallback callback function is optional and works the same way as explained above in the Downloading Test Variants section.</p><h2 id="h_01HD3ZJYNBDW19BCE6NM12HM7T">Drop Old Requests</h2><div class="callout callout--warning"><p>Available starting from version 23.8.3</p></div><p>If you are concerned about your app being used sparsely over a long time frame, old requests inside the request queue might not be important. If, for any reason, you don't want to get data older than a certain timeframe, you can configure the SDK to drop old requests:</p><pre class="wysiwyg-code-block"><code class="language-auto java">config.setRequestDropAgeHours(10)</code></pre><p>By using the <code>setRequestDropAgeHours</code> method while configuring the SDK initialization options, you can set a timeframe (in hours) after which the requests would be removed from the request queue. For example, by setting this option to 10, the SDK would ensure that no request older than 10 hours would be sent to the server.</p><h1 id="h_01HAVQDM5WK09GD0427C636XGW">FAQ</h1><h2 id="h_01HAVQDM5WG0QKAZZWKRMNWTB7">What Information is Collected by the SDK</h2><p>The following description mentions data that is collected by SDK's to perform their functions and implement the required features. Before any of it is sent to the server, it is stored locally.</p><p>* When sending any network requests to the server, the following things are sent in addition of the main data:<br>- Timestamp of when the request is creted<br>- Current hour<br>- Current day of week<br>- Current timezone<br>- SDK version<br>- SDK name</p><p>* If sessions are used then it would record the session start time, end time and duration</p><p>* If sessions are used then also device metrics are collected which contains:<br>- Device model<br>- Device type (phone, tablet, etc)<br>- Screen resolution<br>- Screen density<br>- OS name<br>- OS version<br>- App version<br>- Locale identifier<br>- Carrier name</p><p>* The current device orientation</p><p>* When generating a device ID, if no custom ID is provided, the SDK will use:<br>- Secure.ANDROID_ID as the default ID and advertising id as a fallback devices ID</p><p>* If push notification are used:<br>- The devices push notification token<br>- If the user clicks on the notification then the time of the click and on which button the user has clicked on </p><p>* If automatic view tracking is enabled, it will collect:<br>- activity class name </p><p>* If feedback or rating widgets are used, it will collect the users input and time of the widgets completion</p><p>* When events are recorded, the time of when the event is recorded, will be collected</p><p>* If the consent feature is used, the SDK will collect and send what consent has been given to the SDK or removed from the SDK</p><p>* If crash tracking is enabled, it will collect the following information at the time of the crash:<br>- OS name<br>- OS version<br>- Device model<br>- Device architecture<br>- Device resolution<br>- App version<br>- Time of the crash<br>- Crash stacktrace<br>- Error description<br>- Total RAM<br>- Currently used RAM<br>- Total disk size<br>- Currently used disk size<br>- Device battery level<br>- Device orientation<br>- If there is a network connection<br>- If the app is in the background<br>- How long has the application been running<br>- If the device has been rooted</p><p>Any other information like data in custom events, location, user profile information or other manual requests depends on what the developer decides to provide and is not collected by the SDK itself.</p><h2 id="h_01HAVQDM5W8YY460M5PN3JEGX3">How can I build the Android SDK?</h2><p><span style="font-weight: 400;">If you need to customize our Android SDK to fit your needs, you may find it </span><a href="https://github.com/Countly/countly-sdk-android"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;"> among our Countly Github repositories as an Android Studio project. Modules included in the project are:</span></p><figure class="wysiwyg-table wysiwyg-table-align-left"><table>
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
</table></figure><p><span style="font-weight: 400;">Recently, Android Studio versions have a </span><a href="https://github.com/Countly/countly-sdk-android/issues/96#issuecomment-492327285"><span style="font-weight: 400;">bug</span></a><span style="font-weight: 400;"> which</span><span style="font-weight: 400;"> you may encounter when building your project in Studio. If you see a build error such as </span><code><span style="font-weight: 400;">SIMPLE: Error configuring</span></code><span style="font-weight: 400;">,</span><span style="font-weight: 400;"> please check your text view for the build Gradle output. If you see this error </span><code><span style="font-weight: 400;">CMake was unable to find a build program corresponding to "Ninja". CMAKE_MAKE_PROGRAM is not set</span></code><span style="font-weight: 400;">,</span><span style="font-weight: 400;"> then you need to make </span><code><span style="font-weight: 400;">ninja</span></code><span style="font-weight: 400;"> available in your </span><span style="font-weight: 400;">PATH</span><span style="font-weight: 400;">. If you are using </span><code><span style="font-weight: 400;">cmake</span></code><span style="font-weight: 400;"> embedded in Studio, </span><code><span style="font-weight: 400;">ninja</span></code><span style="font-weight: 400;"> may be found in the </span><code><span style="font-weight: 400;">&lt;sdk_location&gt;/cmake/&lt;cmake_version&gt;/bin</span></code><span style="font-weight: 400;"> directory.</span></p><p><span style="font-weight: 400;">There is a build step for the </span><code><span style="font-weight: 400;">sdk-native</span></code><span style="font-weight: 400;"> module which takes place outside of Studio. You may find the related code and build scripts in </span><code><span style="font-weight: 400;">sdk-native/src/cpp_precompilation</span></code><span style="font-weight: 400;">. We are working on building a breakpad library with an appropriate ndk version to integrate this step into your Studio build. Meanwhile, it seems OK to use the library files in </span><code><span style="font-weight: 400;">sdk-native/src/main/jniLibs/</span></code><span style="font-weight: 400;"> that are externally built.</span></p><h2 id="h_01HAVQDM5WD1VR3JFCV0XVAYC3">Which Operating Systems are Supported?</h2><p>Our Android SDK should be able support Android based operating systems without issues. It should also work without any major issues on devices that don't have Google services, for example, on Huawei devices which have the HarmonyOS operating system.</p><h2 id="h_01HAVQDM5WPQP6759SQ8WNGZK0">Is it Possible to Use Android SDK with Another Crash SDK?</h2><p>It should be fine to use Countly together with another crash SDK. If you would like to track caught exception, you would just pass them to both SDKs. When catching uncaught exceptions with both, there are some uncertainties. Although in Android there can be only one uncaught exception handler, you can save the previous handler and when receiving an uncaught exception, pass it also to the saved one. We can't be certain how other SDKs are implemented or if the OS would give enough time to propagate the exception through all handlers. Therefore, if you want to use Countly with another crash SDK, we advise to initialize Countly as the last one.</p><h2 id="h_01HAVQDM5WNWBZCSDAF2M3DMZ8">How Can I Tell Which Countly Android SDK Version I am Using?</h2><p>The Countly class has a public static string called <code>COUNTLY_SDK_VERSION_STRING</code> that contains the current SDK version. You can access it by calling <code>Countly.COUNTLY_SDK_VERSION_STRING</code>. It would return something similar to "20.11.10".</p>