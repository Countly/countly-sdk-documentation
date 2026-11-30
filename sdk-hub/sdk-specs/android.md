---
title: "Android"
id: 360037754031
url: https://support.countly.com/hc/en-us/articles/360037754031-Android
section: "SDK Specs"
edited_at: 2026-11-30T08:57:18Z
---

<p>This documentation is for the Countly Android SDK version 26.8.X. The SDK source code repository can be found <a href="https://github.com/Countly/countly-sdk-android">here</a>.</p><p>The Countly Android SDK requires a minimum Android version of 5.0 (API Level 21).</p><p>To examine the example integrations please have a look <a href="#h_01HND059CTVC4QBVMB6P4CSVE7">here</a>.</p><h1 id="h_01HAVQDM5SZRDX323EDDTNNMEF">Adding the SDK to the Project</h1><p>The SDK is published to the Countly Maven repository at <code>https://maven.countly.com</code>. Add the repository once, next to <code>google()</code> and <code>mavenCentral()</code>, in the <code>dependencyResolutionManagement</code> block of your <code>settings.gradle</code> file (or in the <code>allprojects</code> block of the root <code>build.gradle</code> file in older projects):</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">settings.gradle</span> <span class="tabs-link">settings.gradle.kts</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-java java">dependencyResolutionManagement {
  repositories {
    google()
    mavenCentral()
    maven {
      url = 'https://maven.countly.com'
      content { includeGroupByRegex 'ly\\.count\\..*' }
    }
  }
}</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-java java">dependencyResolutionManagement {
  repositories {
    google()
    mavenCentral()
    maven {
      url = uri("https://maven.countly.com")
      content { includeGroupByRegex("ly\\.count\\..*") }
    }
  }
}</code></pre></div>
</div><div class="callout callout--info"><p>Versions up to 26.1.6 remain available on Maven Central, and newer versions are published only to the Countly Maven repository. The files are signed with the same key as before (<code>FC8DB0DE234A273BA45E562FB8C83A079A5BBD0C</code>). With the <code>content</code> filter, Gradle looks up only Countly packages in this repository.</p></div><p><span style="font-weight: 400;">Now, add the Countly SDK dependency (</span><strong>use the latest SDK version currently available, not specifically the one shown in the sample below</strong><span style="font-weight: 400;">).</span></p><pre class="wysiwyg-code-block"><code class="language-java java">dependencies {
  implementation 'ly.count.android:sdk:26.8.1'
}</code></pre><div class="callout callout--info"><p>The SDK supports API levels up to 37. Your project needs a <code>compileSdk</code> of 24 or higher, and the minimum supported Android version is 5.0 (API Level 21).</p></div><h1 id="h_01HAVQDM5SKEGK68HD5082KAZH">SDK Integration</h1><p>Before you can use any functionality, you have to initiate the SDK. That can be done either in your <code>Application</code> subclass (preferred), or from your main activity <code>onCreate</code> method.</p><h2 id="h_01HAVQDM5SPR8WSAQ76DEREE2E">Minimal Setup</h2><p>The shortest way to initiate the SDK is with this call:</p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().init(new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));</code></pre><p><span style="font-weight: 400;">Using the Application class is the recommended approach for integrating the Countly Android SDK. When provided, the SDK automatically registers for lifecycle callbacks, eliminating the need for manual </span><code><span style="font-weight: 400;">onStart</span></code><span style="font-weight: 400;"> and </span><code><span style="font-weight: 400;">onStop</span></code><span style="font-weight: 400;"> calls. This simplifies setup and management.</span></p><p><span style="font-weight: 400;">It is there that you provide the Android context, your appKey, and your Countly server URL. Please check </span><a href="https://support.countly.com/hc/en-us/articles/900000908046#h_01HABSX9KX44C9SF48WRPQNCP3"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;"> for more information on how to acquire your application key (APP_KEY) and server URL.</span></p><p>To configure the SDK during init, a config object called "CountlyConfig" is used. Configuration is done by creating such an object and then calling it's provided function calls to enable the functionality that you need. Afterwards, the particular config object is provided to the "init" method.<span style="font-weight: 400;"></span></p><div class="callout callout--info"><p>If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from <a href="https://support.countly.com/hc/en-us/articles/900000908046#h_01HABSX9KXE6YKVETHDWPP8J3K" target="_blank" rel="noopener noreferrer">here</a>.</p></div><h2 id="h_01HAVQDM5SXG0Q4MRTDYXJRA8H">Adding callbacks</h2><p>After the <code>Countly.sharedInstance().init(...)</code><span style="font-weight: 400;">call, you'll need to add the following calls to all your activities. If Application class is provided during init you can omit this step:</span></p><ul>
<li data-list-item-id="e6922ee17cff77f48559c220d3beb9cfe">Call <code>Countly.sharedInstance().onStart(this)</code> in onStart, where <code>this</code> is a link to the current Activity.</li>
<li data-list-item-id="e51b33698f525a0389d74033273bbae76">Call <code>Countly.sharedInstance().onStop()</code> in onStop.</li>
<li data-list-item-id="e4e46c3a4c01a63c66adbfb7cf8d7f190">Call <code>Countly.sharedInstance().onConfigurationChanged(newConfig)</code> in onConfigurationChanged if you want to track the orientation changes.</li>
</ul><p><span style="font-weight: 400;">If the "onStart" and "onStop" calls are not added, some functionalities will not work, e.g. automatic sessions will not be tracked. The Countly "onStart" has to be called in the activities "onStart" function, it cannot be called in "onCreate" or in any other place, otherwise, the application will receive exceptions.</span></p><div class="img-container"><img src="https://archive.count.ly/images/guide/283f96f-activity_lifecycle.png"></div><h2 id="h_01HAVQDM5SZSAZR4ZRD4Q1F1RR">Required App Permissions</h2><p><span style="font-weight: 400;">Additionally, ensure the </span><em><span style="font-weight: 400;">INTERNET</span></em><span style="font-weight: 400;"> and </span><em><span style="font-weight: 400;">ACCESS_NETWORK_STATE</span></em><span style="font-weight: 400;"> permissions are set if there aren’t any, in your manifest file. Those calls should look something like this:</span></p><pre class="wysiwyg-code-block"><code class="language-java">&lt;uses-permission android:name="android.permission.INTERNET"/&gt;
&lt;uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" /&gt;</code></pre><h1 id="h_01MULTIINSTANCE0001">Managing Multiple Instances</h1><p>An app can report to more than one Countly app at the same time, for example to your own app and to a partner's. Next to the default instance from <code>Countly.sharedInstance()</code>, you can create named instances. Each named instance has its own config, storage, request and event queues, device ID, session, and consent state.</p><pre class="wysiwyg-code-block"><code class="language-java java">CountlyConfig partnerConfig = new CountlyConfig(this, PARTNER_APP_KEY, PARTNER_SERVER_URL);
Countly partner = Countly.instance("partner");
partner.init(partnerConfig);

// each instance records on its own
Countly.sharedInstance().events().recordEvent("event_a");
partner.events().recordEvent("event_b");</code></pre><p>The name is the only identity of an instance: calling <code>Countly.instance(name)</code> again with the same name returns the same instance. Any stable string works as a name. A <code>null</code> or empty name returns the default instance.</p><div class="callout callout--warning"><p>A named instance starts with empty storage. It does not reuse the device ID of the default instance, so unless its config gives one, it generates a device ID and the Countly Server sees a new user. It also does not send what the default instance has queued. Do not move an existing integration from <code>Countly.sharedInstance()</code> onto a named instance. Keep the default instance as your primary one and add named instances next to it.</p></div><h2 id="h_01MULTIINSTANCE0002">Accessing Instances</h2><p><code>Countly.instance(name)</code> creates the instance when it does not exist yet. To get an instance without creating one, use <code>Countly.getInstance(name)</code>, which returns <code>null</code> for an unknown name. <code>Countly.listInstances()</code> returns the names of the instances that have been created so far, whether or not they are initialized.</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly partner = Countly.getInstance("partner");
if (partner != null &amp;&amp; partner.isInitialized()) {
  partner.events().recordEvent("purchase");
}

List&lt;String&gt; instanceNames = Countly.listInstances();</code></pre><h2 id="h_01MULTIINSTANCE0003">Removing an Instance</h2><p>When you no longer need a named instance, remove it:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.removeInstance("partner");</code></pre><p>Removing stops the instance and frees it, but keeps its stored data. Its queued requests and events, device ID, consent state, and cached remote config values stay on the device. To use the name again, get a new instance with <code>Countly.instance(name)</code> and initialize it, and it continues from the stored data. A reference that you kept from before the removal no longer works: its <code>init</code> call is ignored. The default instance cannot be removed.</p><h2 id="h_01MULTIINSTANCE0004">Limitations</h2><ul>
<li>Push notifications and native crash reporting stay with the default instance. Set them up on <code>Countly.sharedInstance()</code>.</li>
<li>One content or feedback widget is shown at a time across all instances.</li>
<li>A named instance records unhandled crashes only when its own config enables crash reporting.</li>
<li>Each initialized instance has its own threads, timers, and storage files. Use a few fixed names instead of creating instances from unbounded dynamic names.</li>
<li>Give each instance its own <code>CountlyConfig</code> object. Sharing one config object works, but a change made to it later can also affect the other instances.</li>
</ul><h1 id="h_01HAVQDM5S6PHPV8SAQ32HDXXT">SDK Logging</h1><p><span style="font-weight: 400;">The first thing you should do while integrating our SDK is enable logging. If logging is enabled, then our SDK will print out debug messages about its internal state and encountered problems. Those messages may be screened in logcat and may use Android's internal log calls.</span></p><p>Call <code>setLoggingEnabled</code> on the config class to enable logging:</p><pre class="wysiwyg-code-block"><code class="language-java">CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
config.setLoggingEnabled(true);</code></pre><p>For more information on where to find the SDK logs you can check the documentation <a href="https://support.countly.com/hc/en-us/articles/900000908046#h_01HABSX9KXC5S8Q1NQWDZ33HXC" target="blank">here</a>.</p><p>If you want to make sure the SDK keeps its console (logcat) logging disabled in production builds, even when logging is enabled through <code>setLoggingEnabled</code>, call this on the config object:</p><pre class="wysiwyg-code-block"><code class="language-java java">config.disableSDKLoggingInProduction();</code></pre><p>A production build is detected as one that is not flagged debuggable in its application info. This only affects console output. A log listener provided through <code>setLogListener</code> keeps receiving logs.</p><p>To check whether logging is enabled:</p><pre class="wysiwyg-code-block"><code class="language-java java">boolean loggingEnabled = Countly.sharedInstance().isLoggingEnabled();</code></pre><h1 id="h_01HAVQDM5SSRZASQPBFV5YG0QV">Crash Reporting</h1><p><span style="font-weight: 400;">The Countly SDK for Android has the ability to collect </span><a href="https://support.countly.com/hc/en-us/articles/4404213566105"><span style="font-weight: 400;">crash reports</span></a><span style="font-weight: 400;">,</span><span style="font-weight: 400;"> which you may examine and resolve later on the server.</span></p><p>In the SDK all crash-related functionality can be browsed from the returned interface on:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().crashes()</code></pre><h2 id="h_01HAVQDM5S4J1CPZM9S6V1XWGG">Automatic Crash Handling</h2><p>To enable automatic crash reporting, call the following function on the config object. <span style="font-weight: 400;">After init, this will enable crash reporting, which will automatically catch uncaught Java exceptions. </span>They will be sent to the dashboard once the app is launched again and the SDK is initiated.</p><p>Another Crash SDK can be used alongside Countly Android SDK. Android only allows one uncaught exception handler, though handlers can be chained. Since there is no guarantee the OS will allow enough time for all handlers to process, initialize Countly last to use automatic crash handling on a best-effort basis.</p><pre class="wysiwyg-code-block"><code class="language-java java">config.crashes.enableCrashReporting();</code></pre><h2 id="h_01HAVQDM5S32DXG50VTJWQ8XJY">Automatic Crash Report Segmentation</h2><p><span style="font-weight: 400;">You may add a key/value segment to crash reports. For example, you could set which specific library or framework version you used in your app. You may then figure out if there is any correlation between the specific library or another segment and the crash reports.</span></p><p><span style="font-weight: 400;">Use the following function for this purpose:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">config.crashes.setCustomCrashSegmentation(Map&lt;String, Object&gt; segmentation)</code></pre><h2 id="h_01HAVQDM5S5JQR96A55W4WA3ZQ">Handled Exceptions</h2><p><span style="font-weight: 400;">You might catch an exception or similar error during your app’s runtime.</span></p><p><span style="font-weight: 400;">You may also log these handled exceptions to monitor how and when they are happening with the following command:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().crashes().recordHandledException(Exception exception);</code></pre><p><span style="font-weight: 400;">If you have handled an exception and it turns out to be fatal to your app, you may use this call:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().crashes().recordUnhandledException(Exception exception);</code></pre><h2 id="h_01HAVQDM5S4VR5M3H2GCMCY8S8">Crash Breadcrumbs</h2><p>Throughout your app you can leave crash breadcrumbs which would describe previous steps that were taken in your app before the crash. After a crash happens, they will be sent together with the crash report.</p><p>Following the command adds crash breadcrumb:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().crashes().addCrashBreadcrumb(String record) </code></pre><h2 id="h_01HAVQDM5TQA2GG1ST6KSP2W56">Crash Filtering</h2><p>There might be cases where a crash could contain sensitive information. For such situations, there is a crash filtering option that can discard or modify a crash.</p><p>To filter a crash you should provide a callback to the config object using the <code class="java">crashes.setGlobalCrashFilterCallback</code> method during initialization. This callback will be called every time a crash is recorded.</p><p>The callback receives a <code>CrashData</code> object, which contains all the information about the crash that would be sent to the server:</p><pre class="wysiwyg-code-block"><code class="language-java java">class CrashData {
  String stackTrace;
  Map&lt;String, Object&gt; crashSegmentation;
  List&lt;String&gt; breadcrumbs;
  boolean fatal;
  Map&lt;String, Object&gt; crashMetrics;
}</code></pre><p>- <strong>stackTrace</strong>: Concatenated stack trace with new lines.</p><p>- <strong>crashSegmentation</strong>: Combination of automatic crash report segmentation and segmentation given while recording the crash.</p><p>- <strong>breadcrumbs</strong>: List of recorded breadcrumbs.</p><p>- <strong>fatal</strong>: Indicates whether or not a crash is unhandled.</p><p>- <strong>crashMetric</strong>: Crash related <a href="https://support.countly.com/hc/en-us/articles/9290669873305#h_01HJ5V4WX0XFP7FC8ETDC3B96M">metrics</a> recorded by the SDK.</p><p>You can modify or filter the crash using the getter and setter methods provided by the CrashData. After modifying the crash, to send the crash to the server, you should return 'false.' If the callback returns 'true' the crash will be discarded:</p><pre class="wysiwyg-code-block"><code class="language-java java">config.crashes.setGlobalCrashFilterCallback(new GlobalCrashFilterCallback() {
  @Override
  public boolean filterCrash(CrashData crash) {
    // You may want to omit a secret from the stack trace to protect it
    crash.setStackTrace(crash.getStackTrace().replace("secret", "*****"));
    // or if crash segmentation contains a secret key, it can me omitted
    if (crash.getCrashSegmentation().containsKey("secret")) {
      // You can change a crash is handled or not
      crash.setFatal(false);
      // The secret value could be overridden easily to protect it
      crash.getCrashSegmentation().put("secret", "*****");
    }

    // Maybe when reporting crashes, only a device  permitted to report the crashes for testing or debugging
    if (crash.getCrashMetrics().containsKey("_device")) {
      // if metrics has a device other than an Android, discard crash
      Object device = crash.getCrashMetrics().get("_device");
      if (device instanceof String) {
        return !device.equals("Android");
      } else {
        // if value not found or not a string, discard the crash
        return true;
      }
    }
    return false;
  }
});</code></pre><h2 id="h_01HAVQDM5TH6A662XBT0WZ7B7Y">Recording all threads</h2><p>If you would like to record the state of all other threads during an uncaught exception or during the recording of a handled exception, you can call this during init:</p><pre class="wysiwyg-code-block"><code class="language-java">config.crashes.enableRecordAllThreadsWithCrash();</code></pre><h2 id="h_01HAVQDM5TFKEHBN5G8J9VSP37">Native C++ Crash Reporting</h2><div class="callout callout--warning"><p>Due to the limitations of the <code>dump_syms</code> binary, C++ symbol extraction and automatic upoload of them is only supported on Linux devices.</p></div><p><span style="font-weight: 400;">Countly uses </span><a href="https://github.com/google/breakpad"><span style="font-weight: 400;">Google's Breakpad open source library</span></a><span style="font-weight: 400;"> to be able to report crashes that occurred within the C++ components of your application, assuming there are any. Breakpad provides:</span></p><ul>
<li data-list-item-id="e944c68227cedf15ef4f9a02a34912efe">
<span style="font-weight: 400;">a tool for creating symbol files from your object files (</span><code><span style="font-weight: 400;">dump_syms</span></code><span style="font-weight: 400;">)</span>
</li>
<li data-list-item-id="e20b98236d085f5c5c553cb9682bcd84f"><span style="font-weight: 400;">the ability to detect and record crashes via compact minidump files (crash handler)</span></li>
<li data-list-item-id="efc07a57b1192e87f0b6cedc7a5563d44"><span style="font-weight: 400;">a tool for generating human readable stack traces by using symbol files and crash minidump files.</span></li>
</ul><div class="img-container"><img src="https://archive.count.ly/images/guide/7cbb985-breakpad.png"></div><p><span style="font-weight: 400;">Countly provides the </span><a href="https://github.com/Countly/countly-sdk-android/tree/master/sdk-native"><span style="font-weight: 400;">sdk_native</span></a><span style="font-weight: 400;"> Android library to add crash handler to your native code and create crash minidump files. The SDK will check for those minidump files and send them automatically to your Countly server upon application start. You would download </span><code><span style="font-weight: 400;">sdk_native</span></code><span style="font-weight: 400;"> from the Countly Maven repository and include it in your project, the same way you include the SDK (see </span><a href="#h_01HAVQDM5SZRDX323EDDTNNMEF">Adding the SDK to the Project</a><span style="font-weight: 400;"> for the repository). </span><code>sdk-native</code><span style="font-weight: 400;"> has its own version number, which can differ from the SDK's version because it is released only when it changes. Use its latest version (currently 26.8.0):</span></p><pre class="wysiwyg-code-block"><code class="language-java java">dependencies {
  implementation 'ly.count.android:sdk-native:26.8.0'
}</code></pre><p><span style="font-weight: 400;">Then call our init method as early as possible in your application life cycle to be able to catch crashes that occur during initialization:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">import ly.count.android.sdknative.CountlyNative;

CountlyNative.initNative(getApplicationContext());</code></pre><p><code>getApplicationContext()</code> is needed to determine a storage place for minidump files.</p><h2 id="h_01HAVQDM5TVAQT2CSB5JN46Y1P">Symbolication</h2><p><span style="font-weight: 400;">You may create Breakpad symbol files yourself and upload them to your Countly server using our UI. They will be needed to create stack traces from minidump files. Countly also developed a Gradle plugin to automate this process. To use the upload plugin in Studio, you first need to include it:</span></p><h3 id="h_01HAVQDM5TDW9QZDBDY4PWKSBV">Automatic symbol file upload</h3><p>The upload plugin is published to the Countly Maven repository and has its own version number, which is released only when the plugin changes. Gradle looks for plugins in the <code>pluginManagement</code> repositories, so add the repository there as well (or to <code>buildscript { repositories { } }</code> when you put the plugin on the buildscript classpath):</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">settings.gradle</span> <span class="tabs-link">settings.gradle.kts</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-java java">pluginManagement {
  repositories {
    gradlePluginPortal()
    google()
    mavenCentral()
    maven {
      url = 'https://maven.countly.com'
      content { includeGroupByRegex 'ly\\.count\\..*' }
    }
  }
}</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-java java">pluginManagement {
  repositories {
    gradlePluginPortal()
    google()
    mavenCentral()
    maven {
      url = uri("https://maven.countly.com")
      content { includeGroupByRegex("ly\\.count\\..*") }
    }
  }
}</code></pre></div>
</div><p>Then apply the plugin:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">build.gradle</span> <span class="tabs-link">build.gradle.kts</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-java java">plugins {
  id "ly.count.android.plugins.upload-symbols" version "26.8.0"
}</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-java java">plugins {
  id("ly.count.android.plugins.upload-symbols") version "26.8.0"
}</code></pre></div>
</div><p>If you have root level gradle file and want to enable the plugin for sub-projects, add <code>apply false</code> to the end of the lines. And in sub-projects add it to <code>plugins</code> block without version part.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">build.gradle</span> <span class="tabs-link">build.gradle.kts</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-java java">// in root level gradle file
plugins {
  id "ly.count.android.plugins.upload-symbols" version "26.8.0" apply false
}
    
// in sub-project gradle file
plugins {
  id "ly.count.android.plugins.upload-symbols"
}</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-java java">// in root level gradle file
plugins {
  id("ly.count.android.plugins.upload-symbols") version "26.8.0" apply false
}
    
// in sub-project gradle file
plugins {
  id("ly.count.android.plugins.upload-symbols")
}</code></pre></div>
</div><p>If you do not have <code>plugins</code> block in sub-projects, you can add them via:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">build.gradle</span> <span class="tabs-link">build.gradle.kts</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-java java">apply plugin: ly.count.android.plugins.UploadSymbolsPlugin
</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-java java">apply(plugin = "ly.count.android.plugins.upload-symbols")
</code></pre></div>
</div><p><span style="font-weight: 400;">Then you will need to configure a Gradle Countly block for the plugin:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">build.gradle</span> <span class="tabs-link">build.gradle.kts</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-java java">countly {
  server "https://YOUR_SERVER"
  app_key "YOUR_APP_KEY"  
}</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-java java">countly {
  server = "https://YOUR_SERVER"
  app_key = "YOUR_APP_KEY"  
}</code></pre></div>
</div><p>Next, you will have two new Gradle tasks available to you: <code>uploadJavaSymbols</code> and <code>uploadNativeSymbols</code>. <code>uploadJavaSymbols</code> is for uploading the <code>mapping.txt</code> file generated by Proguard. Both tasks fail the build when the server rejects the upload, and <code>uploadJavaSymbols</code> also fails it when the mapping file is missing. After building your project, you may run these tasks through Studio's Gradle tool window (1). They will be available under your app (2) and grouped as Countly tasks (3).</p><div class="img-container"><img src="https://archive.count.ly/images/guide/6ddc195-Selection_006.png"></div><p>Another option is to run them from the command line:</p><pre class="wysiwyg-code-block"><code class="language-java java">./gradlew uploadNativeSymbols

// or if you have subprojects

./gradlew :project-name:uploadNativeSymbols</code></pre><p><span style="font-weight: 400;">You may also configure your build so these tasks will run after every build (leave out the task which is not required for you):</span></p><pre class="wysiwyg-code-block"><code class="language-java java">tasks.whenTaskAdded { task -&gt;
  if (task.name.startsWith('assemble')) {
    //this would upload your Java mapping file
    task.dependsOn('uploadJaveSymbols')

    //this would upload your native (c++) symbols
    task.dependsOn('uploadNativeSymbols')
  }
}</code></pre><p><span style="font-weight: 400;">In addition, you may also override some default values in the Countly block in an effort to specify your server and app info.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">build.gradle</span> <span class="tabs-link">build.gradle.kts</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-java java">countly {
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
}</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-java java">countly {
  // required by both tasks
  server = "https://try.count.ly"
  app_key = "XXXXXX"  // same app_key used for SDK integration

  // optional properties for uploadJavaSymbols. Shown are the default values.

  // location of mapping.txt file relative to project build directory
  mappingFile = "outputs/mapping/release/mapping.txt"

  // note that will be saved with the upload and can be checked in the UI
  noteJava = "sdk-plugin automatic upload of mapping.txt"

  // optional properties for uploadNativeSymbols. Shown are the default values.

  // directory of .so files relative to project build directory.
  // you can check the tar.gz file created under intermediates/countly
  // BUILD_TYPE could be debug or release
  nativeObjectFilesDir = "intermediates/merged_native_libs/BUILD_TYPE"

  // path for breakpad tool dump_syms executable
  dumpSymsPath = "/usr/bin/dump_syms" // note that will be saved with the upload and can be checked in the UI noteNative "sdk-plugin automatic upload of breakpad symbols" }
}</code></pre></div>
</div><p><span style="font-weight: 400;">It is possible that two of these properties will need to be configured manually: </span><code><span style="font-weight: 400;">dumpSymsPath</span></code><span style="font-weight: 400;"> and </span><code><span style="font-weight: 400;">nativeObjectFilesDir</span></code><span style="font-weight: 400;">. The plugin assumes you will run the task after a release build. To test it for debug builds, please change </span><code><span style="font-weight: 400;">nativeObjectFilesDir</span></code><span style="font-weight: 400;"> to </span><code><span style="font-weight: 400;">"intermediates/cmake/debug/obj"</span></code><span style="font-weight: 400;"> (or to wherever your build process puts .so files under the build directory).</span></p><p><span style="font-weight: 400;">We created a </span><a href="https://github.com/Countly/countly-sdk-android/tree/master/app-native"><span style="font-weight: 400;">sample app</span></a><span style="font-weight: 400;"> in our github repo that demonstrates both how to use SDK-native and our upload plugin.</span></p><h1 id="h_01HAVQDM5T91A747VG56537NN9">Events</h1><p><span style="font-weight: 400;">An</span><a href="https://support.countly.com/hc/en-us/articles/4403721560857"><span style="font-weight: 400;"> event</span></a><span style="font-weight: 400;"> is any type of action that you can send to a Countly instance, e.g. purchases, changed settings, view enabled, and so on. This way it's possible to get much more information from your application compared to what is sent from the Android SDK to the Countly instance by default.</span></p><p>All data passed to the Countly server via the SDK or API should be in UTF-8.</p><p> </p><p>In the SDK all event-related functionality can be browsed from the returned interface on:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().events()</code></pre><p>When providing segmentation for events, the following primitive data types are supported: "String," "Integer," "Double," and "Boolean." Additionally, arrays, Lists, and JSONArrays composed of these primitive types are also supported. Please note that no other data types will be recorded.</p><h2 id="h_01HAVQDM5TT3KRX8YBCCFZ8RKG">Recording Events</h2><p><span style="font-weight: 400;">We have provided an example of recording a </span><strong>purchase</strong><span style="font-weight: 400;"> event below. Here is a quick summary of the information with which each usage will provide us:</span></p><ul>
<li data-list-item-id="eb9e0cfe10579727d67ec21ad9365e725">Usage 1: how many times the <strong>purchase</strong> event occurred.</li>
<li data-list-item-id="ef0990217ed89c0d532a32e96301488bb">Usage 2: how many times the <strong>purchase</strong> event occurred + the total amount of those purchases.</li>
<li data-list-item-id="e8d04891826cac4f3f31a948801b48343">Usage 3: how many times the <strong>purchase</strong> event occurred + <span style="font-weight: 400;">from which countries and application versions those purchases were made.</span>
</li>
<li data-list-item-id="ea7433f5ea8199f5ec2b7733c016e5622">Usage 4: how many times the <strong>purchase</strong> event occurred + <span style="font-weight: 400;">the total amount, both of which are also available, segmented into countries and application versions.</span>
</li>
<li data-list-item-id="e4a4219c3333aafcad4d34125dd1c1863">Usage 5: how many times the <strong>purchase</strong> event occurred + <span style="font-weight: 400;">the total amount, both of which are also available, segmented into countries and application versions + the total duration of those events.</span>
</li>
</ul><p><strong>1. Event key and count</strong></p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().events().recordEvent("purchase", 1);</code></pre><p><strong>2. Event key, count, and sum</strong></p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().events().recordEvent("purchase", 1, 0.99);</code></pre><p><strong>3. Event key and count with segmentation(s)</strong></p><pre class="wysiwyg-code-block"><code class="language-java java">Map&lt;String, Object&gt; segmentation = new ConcurrentHashMap&lt;&gt;();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));

Countly.sharedInstance().events().recordEvent("purchase", segmentation, 1);</code></pre><p><strong>4. Event key, count, and sum with segmentation(s)</strong></p><pre class="wysiwyg-code-block"><code class="language-java java">Map&lt;String, Object&gt; segmentation = new ConcurrentHashMap&lt;&gt;();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));

Countly.sharedInstance().events().recordEvent("purchase", segmentation, 1, 0.99);</code></pre><p><strong>5. Event key, count, sum, and duration with segmentation(s)</strong></p><pre class="wysiwyg-code-block"><code class="language-java java">Map&lt;String, Object&gt; segmentation = new ConcurrentHashMap&lt;&gt;();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));

Countly.sharedInstance().events().recordEvent("purchase", segmentation, 1, 0.99, 60);</code></pre><p><span style="font-weight: 400;">Those are only a few examples of what you can do with events. You may extend those examples and use Country, app_version, game_level, time_of_day, and any other segmentation that will provide you with valuable insights.</span></p><h2 id="h_01HAVQDM5T2DRTGX5JCCG4FY7A">Timed Events</h2><p><span style="font-weight: 400;">It's possible to create timed events by defining a start and a stop moment.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">String eventName = "Some event";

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
Countly.sharedInstance().events().cancelEvent(eventName);</code></pre><h2 id="h_01HAVQDM5TXYJ82VFC7D3XKWK1">Past Events</h2><p>In the previous examples, the event creation time is recorded once the event is created.</p><p>In some use cases, you might want to cache and store events by yourself and then record them in the SDK with a past timestamp. The timestamp is a Unix timestamp stored in milliseconds. For that you would use:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().events().recordPastEvent(key, segmentation, count, sum, dur, timestamp)</code></pre><h1 id="h_01HAVQDM5T14975HJ27TKPN43E">Sessions</h1><h2 id="h_01HAVQDM5TPNFY7Z7RNWANTVB6">Automatic Sessions</h2><p>Countly Android SDK comes with built in automatic session tracking functionality. Only thing necessary for this functionality to work is to add the proper calls to your activities after initializing the SDK. For more information you can check <a href="#h_01HAVQDM5SXG0Q4MRTDYXJRA8H" target="_self">here</a>.</p><h2 id="h_01HAVQDM5TBV8FDMH3JE23ZPQB">Manual Sessions</h2><p>Sometimes it might be preferable to control the session manually instead of relying on the SDK.</p><p>It can be enabled during init with:</p><pre class="wysiwyg-code-block"><code class="language-java">config.enableManualSessionControl();</code></pre><p>Afterwards it is up to the implementer to make calls to:</p><ul>
<li data-list-item-id="e5a4b95ff1b4a2e38bfccea565ccd9109">Begin session</li>
<li data-list-item-id="efa096281938e118e22931191816fb86a">Update session duration</li>
<li data-list-item-id="ec903224122c70ca638c608f020078eff">End session (also updates duration)</li>
</ul><p>The appropriate call to do that are:</p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().sessions().beginSession();
Countly.sharedInstance().sessions().updateSession();
Countly.sharedInstance().sessions().endSession();</code></pre><p>By default, you should do some session call every 60 seconds after beginning a session so that it is not closed server side. If you would want to increase that duration, you would have to increase the "Maximal Session Duration" in your server API configuration.</p><h3 id="h_01HVKEZN4D4FYXAVD5V9HRC9VW">Hybrid Mode</h3><p>You can modify the manual session control by giving the control of <code>updateSession</code> calls to the SDK. This way you would only need to call <code>beginSession</code> and <code>endSession</code> methods and SDK would handle the rest.</p><pre class="wysiwyg-code-block"><code class="language-java">// after enabling manual sessions
config.enableManualSessionControlHybridMode();</code></pre><h1 id="h_01J7191100003PJ0HZHYR8GS5B">Content Zone</h1><p>The Content Zone feature enhances user engagement by delivering various types of content blocks, such as in-app messaging, ads, or user engagement prompts by utilizing Journeys. These content blocks are dynamically served from the content builder on the server, ensuring that users receive relevant and up-to-date information.</p><p>Content support is available only on Android API level 28 and above.</p><div class="callout callout--warning"><p>If you want the SDK to never use a WebView, use the <code>ly.count.android:sdk-nw</code> artifact. That build keeps every WebView based interface disabled, so it does not show content blocks, and the configuration can not turn the behavior back on. The <code>ly.count.android:sdk</code> artifact shows them as documented here.</p></div><div class="callout callout--info"><p>For learning how you can use Journeys &amp; Content Builder to create In-App messages you can check <a href="https://support.countly.com/hc/en-us/articles/18995770340380" target="_blank" rel="noopener noreferrer">this</a> article.</p></div><p>Only thing you need to do to enable the this feature and start fetching content from the server according to your Journeys, use the following method:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().contents().enterContentZone()</code></pre><p>This call will retrieve and display any available content for the user. It will also regularly check if a new content is available, and if it is, will fetch and show it to the user.</p><p>You can also enter the content zone without code, with the Content Zone setting in SDK Manager (Enable Content Zone in Countly versions before 27.0). The SDK applies this setting only when it starts, and on the very first start, when the first SDK behavior settings arrive. A change of the setting while the app runs takes effect at the next start, so the setting never exits a content zone that your app entered.</p><h2 id="h_01KDQ1E5TS4SQ43G0XBBG31000">Fine Tuning Content</h2><p>Content checks happens in every 30 seconds by default. It could be configurable while initializing the SDK (min. 15 seconds.)</p><pre class="wysiwyg-code-block"><code class="language-java java">countlyConfig.content.setZoneTimerInterval(60); //in seconds</code></pre><p>If you need to trigger a Journey and display its content after a specific user action you can use the method below to fasten the process:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().contents().refreshContentZone()</code></pre><p>When you want to exit from content zone and stop SDK from checking for available content you can use this method:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().contents().exitContentZone()</code></pre><p>To get informed when a user closes a content you can register a global content callback during SDK initialization:</p><pre class="wysiwyg-code-block"><code class="language-java java">countlyConfig.content.setGlobalContentCallback(callback);</code></pre><pre class="wysiwyg-code-block"><code class="language-java java">interface ContentCallback {
  void onContentCallback(ContentStatus contentStatus, Map&lt;String, Object&gt; contentData);
}</code></pre><p>The <code>contentStatus</code> will indicate either <code>COMPLETED</code> or <code>CLOSED</code>.</p><h2>Content Triggers</h2><p>From version 26.8.1, with Countly 27.0.1 or later, the SDK shows the content of a journey or a campaign right after the action that starts it. The server sends the list of these actions, the content triggers, with the SDK behavior settings. When your app records one of them while the content zone is entered, the SDK sends its queued data and asks for the content at once, instead of waiting for the next content check.</p><p>A content trigger can be:</p><ul>
<li>an event, by its key,</li>
<li>a view, when it starts or when it ends,</li>
<li>the start of a session,</li>
<li>a change of user properties,</li>
<li>a handled exception,</li>
<li>a change of consent.</li>
</ul><p>For the same content trigger, the SDK asks for content at most once in 10 seconds. When a journey starts on any view, any user property change or any error, this limit is 60 seconds. If none of the queued requests can be sent for 2.5 seconds, for example while the backoff mechanism holds them back, the SDK does not ask for the content, and the next regular content check gets it. If the server has no content yet, the SDK asks again after 1 second, up to 3 requests in total.</p><p>Content triggers arrive with the SDK behavior settings, so they need the settings updates to be on. With an older server, or when you turn content triggers off, only the event keys and view names in the Journey Trigger Events and Journey Trigger Views settings of SDK Manager make the SDK ask for content in this way. Countly 27.0.1 marks these two settings as deprecated.</p><p>To turn content triggers off:</p><pre class="wysiwyg-code-block"><code class="language-java java">countlyConfig.content.disableAutoContentTriggers();</code></pre><p>This call is experimental, and it can change in a future release.</p><h2 id="h_01KF15HEE4AV65R6X1HN3C4579">Deep Links</h2><p>You can create deep links with content buttons on Journey creation screen:</p><figure class="wysiwyg-image"><img style="aspect-ratio: 527/211;" src="https://support.countly.com/hc/article_attachments/24856982028956" width="527" height="211"></figure><p>This will work on the same principles with Push Notifications so you can check out our <a href="#h_01HAVQDM5TWYC5ZTJGVNPP1A1Z" target="_blank" rel="noopener noreferrer">documentation below</a> to see what you need (like <strong>intent filters.</strong>) In addition to that, if you would like the content to be closed during intent redirection you can add <code>&amp;close=1</code> to the end of your deep links.</p><div class="callout callout--info"><p>As of 26.1.5, links that carry their own query parameters, such as deep links with parameters, are parsed correctly. On earlier versions those query additions were not supported.</p></div><p>You can restrict which URI schemes content and Feedback Widget overlay links are allowed to open through <code>ACTION_VIEW</code>. When you provide a non-empty list, only links whose scheme is in the list are opened. When left empty (the default), any scheme except the known-dangerous ones ("file", "content", "javascript", "jar", "data") is allowed, so http(s) and deep links keep working. Schemes are matched case-insensitively.</p><pre class="wysiwyg-code-block"><code class="language-java java">List&lt;String&gt; allowedSchemes = new ArrayList&lt;&gt;();
allowedSchemes.add("https");
allowedSchemes.add("myapp");
countlyConfig.content.setAllowedIntentSchemes(allowedSchemes);</code></pre><h3 id="h_01KG2615CONTENTURLHDLR0001">Handling Links in Your App</h3><p>By default, the SDK opens a link from the content or Feedback Widget web view with an <code>ACTION_VIEW</code> intent, which hands the link over to the system browser or to whichever app claims it. If you would rather route the link yourself, for example to send your own deep links straight to the correct screen, provide a handler during initialization. Return <code>true</code> from the handler when your app has handled the URL. Returning <code>false</code>, or not providing a handler at all, makes the SDK open the URL as usual.</p><pre class="wysiwyg-code-block"><code class="language-java java">countlyConfig.content.setContentUrlHandler(new ContentUrlHandler() {
  @Override
  public boolean onContentUrl(String url) {
    if (url.startsWith("myapp://")) {
      navigateToScreen(url); // route the deep link inside your app
      return true;
    }
    return false; // let the SDK open the link
  }
});</code></pre><div class="callout callout--warning"><p>This is an experimental feature, so it may receive breaking changes.</p></div><h2 id="h_01KFN2T2137ZATTMJZ7VPBSEZ7">Display Options</h2><p>SDK offers two distinct ways for you to display your content. Immersive mode is on by default and avoids cutouts but if you find it too aggressive you can switch to safe area mode during SDK initialization to also avoid navigation bar and status bar:</p><pre class="wysiwyg-code-block"><code class="language-java java">// IMMERSIVE or SAFE_AREA
config.setWebviewDisplayOption(WebViewDisplayOption);</code></pre><figure class="wysiwyg-image"><img style="aspect-ratio: 2513/1397;" src="https://support.countly.com/hc/article_attachments/25626859477020" width="2513" height="1397"></figure><p>If you want to turn off all WebView-based UI in the SDK, you can disable it during initialization. When disabled, the SDK never creates or shows a WebView for any feature. This covers the Content feature overlay, Feedback Widgets (surveys, NPS, and rating widgets), and the rating popup. WebView UI is enabled by default.</p><pre class="wysiwyg-code-block"><code class="language-java java">config.disableWebView();</code></pre><p>As of 26.1.5, the SDK also reports the theme your app is currently rendering with, light or dark, when it requests content, Feedback Widgets, and rating widgets, so they are displayed in matching conditions. This happens automatically and requires no configuration. When the theme cannot be resolved, the widget is displayed with its default appearance.</p><h2 id="h_01CONTENTSEGMENT0001">Global Content Segmentation</h2><p>You can add segmentation to every content event and to the feedback widget events that the SDK records:</p><pre class="wysiwyg-code-block"><code class="language-java java">Map&lt;String, Object&gt; segmentation = new HashMap&lt;&gt;();
segmentation.put("campaign", "spring");
Countly.sharedInstance().contents().setGlobalContentSegmentation(segmentation);

// to clear it
Countly.sharedInstance().contents().setGlobalContentSegmentation(null);</code></pre><p>The segmentation is kept while the app runs, also when a session ends and a new one starts, and it is not stored. It is not added to the events of the <code>ratings()</code> interface, such as a rating recorded with <code>recordRatingWidgetWithID</code>. Keys that these events use themselves, such as "rating", "closed", "dismissed", and answer keys, are dropped from it.</p><div class="callout callout--info"><p>This is an experimental feature, and it can change in a future release.</p></div><h2 id="h_01CONTENTPREVIEW0001">Previewing Content</h2><p>To show one specific content, for example while you test it, preview it by its ID. This fetches the content once and does not start periodic content updates:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().contents().previewContent("CONTENT_ID");</code></pre><div class="callout callout--info"><p>This is an experimental feature, and it can change in a future release.</p></div><h1 id="h_01HAVQDM5T4KYTSDG1BQ41WDM1">View Tracking</h1><p>In the SDK all view related functionality can be browsed from the returned interface on:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().views()</code></pre><p>While going to the background, all running views will be automatically stopped, and while coming to the foreground, all stopped views will be automatically started.</p><h2 id="h_01HAVQDM5TD5ZGVAC5GCABTXTF">Automatic Views</h2><p><span style="font-weight: 400;">View tracking is a way to report every screen view to the Countly dashboard. In order to enable automatic view tracking, call:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">config.enableAutomaticViewTracking();</code></pre><p>The tracked views will use the full activity names which include their package name. It would look similar to "com.my.company.activityname".</p><p><span style="font-weight: 400;">It is possible to use short view names that make use of the simple activity name. This would look like "activityname". To use this functionality, call this before calling init:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">config.enableAutomaticViewShortNames();</code></pre><p>If you want to add segmentation to all your automatic views, please have a look <a href="#h_01HHNZ0MAP34090BTSV1KAYD4J">here</a>.</p><p>If you want to exclude certain activities from automatic view tracking, you can let the SDK know during initialization by passing them in an array:</p><pre class="wysiwyg-code-block"><code class="language-java java">config.setAutomaticViewTrackingExclusions(Class[] exclusions);</code></pre><h2 id="h_01HAVQDM5TAM7FDYHWYNEA244T">Manual View Recording</h2><p>The SDK provides various ways to track views. You can have a single view at a given time or track multiple views according to your needs. Each view would have its own unique view ID which could be used for manipulating the view further.</p><h3 id="h_01HHNXGAJ3J8YHYDSX7J8S180R">Auto Stopped Views</h3><p>An easy way to track views is with using the auto stopped views. These views would stop if another view starts. You can start an auto stopped view with or without segmentation like this:</p><pre class="wysiwyg-code-block"><code class="language-java java">// without segmentation
Countly.sharedInstance().views().startAutoStoppedView("View Name");
  
// Or with segmentation
Map&lt;String, Object&gt; segmentation = new ConcurrentHashMap&lt;&gt;();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));

Countly.sharedInstance().views().startAutoStoppedView("View Name", segmentation);</code></pre><p><span style="font-weight: 400;">It would return a string view ID:</span></p><pre class="wysiwyg-code-block"><code class="language-java">String id = Countly.sharedInstance().views().startAutoStoppedView("View Name");</code></pre><h3 id="h_01HHNY1G0SVAKPH1BAKJTVVSBZ">Regular Views</h3><p>Opposed to "auto stopped views", with regular views you can have multiple of them started at the same time, and then you can control them independently.</p><p>You can start a view that would not close when another views starts like this:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().views().startView("View Name");</code></pre><p>While manually tracking views, you may add your custom segmentation to them like this:</p><pre class="wysiwyg-code-block"><code class="language-java java">Map&lt;String, Object&gt; segmentation = new ConcurrentHashMap&lt;&gt;();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));
  
Countly.sharedInstance().views().startView("View Name", segmentation);</code></pre><p>These views would also return a string view ID when they are called.</p><h3 id="h_01HHNY9513MGDDJMP3SDWV4KWW">Stopping Views</h3><p>You can stop a view with its name or its view ID. To stop it with its name:</p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().views().stopViewWithName("View Name");</code></pre><p>You can provide a segmentation while doing so:</p><pre class="wysiwyg-code-block"><code class="language-java java">Map&lt;String, Object&gt; segmentation = new ConcurrentHashMap&lt;&gt;();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));

Countly.sharedInstance().views().stopViewWithName("View Name", segmentation);</code></pre><p><span style="font-weight: 400;">If there are multiple views with the same name (they would have different identifiers) but if you try to stop one with that name the SDK would close one of those randomly.</span></p><p><span style="font-weight: 400;">To stop a view with its view ID:</span></p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().views().stopViewWithID("View ID");</code></pre><p><span style="font-weight: 400;">You can provide a segmentation while doing so:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">Map&lt;String, Object&gt; segmentation = new ConcurrentHashMap&lt;&gt;();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));

Countly.sharedInstance().views().stopViewWithID("View ID", segmentation);</code></pre><p>You can also stop all running views at once with a segmentation:</p><pre class="wysiwyg-code-block"><code class="language-java java">Map&lt;String, Object&gt; segmentation = new ConcurrentHashMap&lt;&gt;();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));
  
Countly.sharedInstance().views().stopAllViews(segmentation);</code></pre><h3 id="h_01HHNYPKFGD5CC7SJECDWQ7EXB">Pausing and Resuming Views</h3><p>If you are starting multiple views at the same time it might be necessary for you to pause some views while others are still continuing. This can be achieved by using the unique identifier you get while starting a view.</p><p>Pausing and resuming views will only impact a single view, ensuring it receives the correct duration.</p><p>To pause a view with its ID:</p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().views().pauseViewWithID("View ID");</code></pre><p><span style="font-weight: 400;">To resume a view with its ID:</span></p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().views().resumeViewWithID("View ID");</code></pre><h3 id="h_01HHNZEE94N9FH6GYZTR4A1H0M">Adding Segmentation to Started Views</h3><p><span style="font-weight: 400;">You can add segmentation values to a view before it ends. This can be done as many times as desired and the final segmentation that will be send to the server would be the cumulative sum of all segmentations. However if a certain segmentation value for a specific key has been updated, the latest value will be used.</span></p><p><span style="font-weight: 400;">To add segmentation to a view using its view ID:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">String viewID = Countly.sharedInstance().views().startView("View Name");

Map&lt;String, Object&gt; segmentation = new ConcurrentHashMap&lt;&gt;();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));
  
Countly.sharedInstance().views().addSegmentationToViewWithID(viewID, segmentation);</code></pre><p><span style="font-weight: 400;">To add segmentation to a view using its name:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">String viewName = "View Name";
Countly.sharedInstance().views().startView(viewName);
  
Map&lt;String, Object&gt; segmentation = new ConcurrentHashMap&lt;&gt;();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));
  
Countly.sharedInstance().views().addSegmentationToViewWithName(viewName, segmentation);</code></pre><h2 id="h_01HHNZ0MAP34090BTSV1KAYD4J">Global View Segmentation</h2><p><span style="font-weight: 400;">You can set a global segmentation to be send with all views when it ends:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">Map&lt;String, Object&gt; segmentation = new ConcurrentHashMap&lt;&gt;();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));

Countly.sharedInstance().views().setGlobalViewSegmentation(segmentation);
</code></pre><p><span style="font-weight: 400;">You can update this segmentation any time you want:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">Map&lt;String, Object&gt; segmentation = new ConcurrentHashMap&lt;&gt;();
segmentation.put("country", "Germany");
segmentation.put("app_version", "1.0");
segmentation.put("rating", 10);
segmentation.put("precision", 324.54678d);
segmentation.put("timestamp", 1234567890L);
segmentation.put("clicked", false);
segmentation.put("languages", new String[] { "en", "de", "fr" });
segmentation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
segmentation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));
  
Countly.sharedInstance().views().updateGlobalViewSegmentation(segmentation);</code></pre><p><span style="font-weight: 400;">To review the resulting data from view tracking, open the dashboard and go to</span><span style="font-weight: 400;"> </span><code><span style="font-weight: 400;">Analytics &gt; Views</span></code><span style="font-weight: 400;">. For more information on how to use view tracking data to its fullest potential, click </span><a class="cv-until-26.01" href="https://support.countly.com/hc/en-us/articles/4431589003545#h_01HAWAJ8QP89XMBYDBPWBPQ14C"><span style="font-weight: 400;">here</span></a> <a class="cv-since-27.0" href="https://support.countly.com/hc/en-us/articles/30020293856156"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;">.</span></p><div class="img-container"><img src="https://support.countly.com/hc/article_attachments/9508351988121" alt="001.png"></div><h1 id="h_01HAVQDM5TMQ1QR8F433J3B5P3">Device ID Management</h1><p><span style="font-weight: 400;">All tracked information is tied to a "device ID". A device ID is a unique identifier for your users. When the SDK is initialized the first time and no custom device ID is provided, a random one will be generated. For most use cases that is enough as it provides a random identity to one of your apps users.</span></p><p><span style="font-weight: 400;">One of the first things you'll need to decide is which device ID generation strategy to use. There are several options defined below:</span></p><p><span style="font-weight: 400;">The easiest method is letting the Countly SDK seamlessly handle the device ID on its own. You may then use the following calls. It will use the default strategy, which currently is UUID.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
Countly.sharedInstance().init(config);</code></pre><p><span style="font-weight: 400;">You may specify the device ID by yourself if you have one (it has to be unique for each device). It may be an email or some other internal ID used by your other systems.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
config.setDeviceId("YOUR_DEVICE_ID");
Countly.sharedInstance().init(config);</code></pre><h2 id="h_01HAVQDM5TPKRQAZGXW73GBM90">Changing Device ID</h2><p>You can change the device ID of an user with setID method:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().deviceId().setID("newId");</code></pre><p>This method's effect on the server will be different according to the type of the current ID stored in the SDK at the time you call it:</p><ul>
<li data-list-item-id="ec243dc967f3429280225019176ce5a38">If current stored ID is <code>DeviceIdType.OPEN_UDID</code> then in the server all the information recorded for that device ID will be merged to the new ID you provide and old user with the <code>DeviceIdType.OPEN_UDID</code> ID will be erased.</li>
<li data-list-item-id="e94afbaee5df86e309c5c7a427e590dfe">If the current stored ID is <code>DeviceIdType.DEVELOPER_SUPPLIED</code> or <code>DeviceIdType.TEMPORARY_ID</code> then in the server it will also create a new user with this new ID if it does not exist.</li>
</ul><div class="callout callout--info"><p>If you need a more complicated logic or using the SDK version 24.4.1 and below then you will need to use this method mentioned <a href="#h_01JCGHKHE44J6TCC0JTYB4HDCR">here</a> instead.</p></div><p>NOTE: The call will reject invalid device ID values. A valid value is not null and is not an empty string.</p><h2 id="h_01HAVQDM5TY12M81SJ1NSXT2E2">Temporary Device ID</h2><p>In the previous ID management approaches, data is still sent to your server, but it adds user inflation risk if badly managed. The use of a temporary ID can help to mitigate such problems.</p><p>During app start or any time after init, you can enter a temporary device ID mode. All requests will be stored internally and not sent to your server until a new device ID is provided. In that case, all events created during this temporary ID mode will be associated with the new device ID and sent to the server.</p><p>To enable this mode during init, you would call this on your config object before init:</p><pre class="wysiwyg-code-block"><code class="language-java">countlyConfig.enableTemporaryDeviceIdMode();</code></pre><p>To enable temporary id after init, you would call:</p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().deviceId().enableTemporaryIdMode();</code></pre><p>To exit temporary id mode, you would call "setID" or init the SDK with a developer supplied device ID.</p><h2 id="h_01CLEARDEVICEID00001">Clearing the Stored Device ID</h2><p>The SDK stores the device ID on the first run and keeps using it on every later start, so a device ID given in the config on a later start is ignored. To make the SDK resolve the device ID again during initialization, enable clearing the stored device ID:</p><pre class="wysiwyg-code-block"><code class="language-java java">CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.setDeviceId("new_device_id");
config.enableClearStoredDeviceId();</code></pre><p>The SDK then uses the device ID given with <code>setDeviceId</code>, or generates a new one when none is given. Only the device ID is cleared, and no merge request is sent. Recorded events that are not in a request yet, and requests held back by temporary device ID mode, are sent under the new device ID. Requests that are already in the queue keep the previous device ID.</p><div class="callout callout--warning"><p>The cleared device ID cannot be recovered. When the SDK generates the device ID, leaving this option enabled in a released app creates a new user on every app start. Use it only during development and testing.</p></div><h2 id="h_01HAVQDM5TFNY28PE95YTTS7YT">Retrieving Current Device ID</h2><p>You may want to see what device id Countly is assigning for the specific device and what the source of that id is. For that, you may use the following calls. The id type is an enum with the possible values of: "DEVELOPER_SUPPLIED", "OPEN_UDID", "TEMPORARY_ID".</p><pre class="wysiwyg-code-block"><code class="language-java java">String usedId = Countly.sharedInstance().deviceId().getID();
DeviceIdType idType = Countly.sharedInstance().deviceId().getType();</code></pre><h1 id="h_01HAVQDM5TNGS4ZR4109W4S5TK">Push Notifications</h1><div class="callout callout--info">
<p>For Android 13 (API 33) and higher you have to declare push notification permissions in you app's manifest file. For related documentation you can check <a href="https://developer.android.com/develop/ui/views/notifications/notification-permission#declare">here</a>.</p>
<p>Also starting from Android 12 (API 31) notification trampoline is restricted. For more information you can click <a href="https://developer.android.com/about/versions/12/behavior-changes-12#notification-trampolines">here</a>.</p>
</div><p>Countly supports FCM (Firebase Cloud Messaging) and Huawei Push Kit as push notification service providers. The SDK doesn't have any direct dependencies on FCM or HMS libraries and uses reflection instead, so <strong>it's up to application developers to ensure correct dependencies are present</strong> (please refer to our <a href="https://github.com/Countly/countly-sdk-android/blob/master/app/build.gradle" target="_self">Demo app build.gradle</a> for reference).</p><p>By default Countly SDK uses FCM as push notification provider. If FCM is not present in the system, Countly would try to get HMS token instead. It's possible to alter this behaviour by supplying HMS as a preferred provider:</p><pre class="wysiwyg-code-block"><code class="language-java java">CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this).setProvider(Countly.CountlyMessagingProvider.HMS);
CountlyPush.init(countlyConfigPush);</code></pre><h2 id="h_01HAVQDM5T196CVPSG134PEDGQ">Integration</h2><p>To have the best experience with push notifications, the SDK should be initialized in your Application subclass' "onCreate" method. <span style="font-weight: 400;">Android O and later models require the use of </span><code><span style="font-weight: 400;">NotificationChannel</span></code><span style="font-weight: 400;">s</span>. Use <code>CountlyPush.CHANNEL_ID</code> for Countly-displayed notifications:</p><pre class="wysiwyg-code-block"><code class="language-java java">public class App extends Application {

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

    CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL)
      .setLoggingEnabled(true);
    Countly.sharedInstance().init(config);

    CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this)
      .setProvider(Countly.CountlyMessagingProvider.FCM);
    CountlyPush.init(countlyConfigPush);
    
    FirebaseMessaging.getInstance().getToken().addOnCompleteListener(new OnCompleteListener() {
      @Override
      public void onComplete(@NonNull Task task) {
        if (!task.isSuccessful()) {
          Log.w(Countly.TAG, "Fetching FCM registration token failed", task.getException());
          return;
        }

        // Get new FCM registration token
        String token = task.getResult();
        CountlyPush.onTokenRefresh(token);
      }
    });
  }
}</code></pre><p><span style="font-weight: 400;">You should add this permission entry into your app manifest:</span><br> </p><pre class="wysiwyg-code-block"><code class="language-java">&lt;uses-permission android:name="${applicationId}.CountlyPush.BROADCAST_PERMISSION" /&gt;</code></pre><h3 id="h_01KFSECREDIR0000000000INTR">Additional Intent Redirection checks</h3><p>Intent Redirection Vulnerability is an issue that lets your app allow malicious apps to access private app components or files. Google removes apps from Google Play that is susceptible to Intent Redirection Vulnerability. For Push Notifications, we are also using Intent Redirection in our SDK, so for that reason, we have also implemented additional Intent Redirection protection.</p><p>You can enable the additional intent redirection checks on the push config object for intent redirect security:</p><pre class="wysiwyg-code-block"><code class="language-java java">CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this)
  .enableAdditionalIntentRedirectionChecks();
CountlyPush.init(countlyConfigPush);</code></pre><p>When these are enabled the SDK will enforce additional security checks. More info can be found <a href="https://support.google.com/faqs/answer/9267555?hl=en" target="_blank" rel="noopener noreferrer">here</a>.</p><div class="callout callout--warning"><p>The static field <code>CountlyPush.useAdditionalIntentRedirectionChecks</code> is deprecated as of 26.1.4 and no longer has any effect. Use <code>CountlyConfigPush.enableAdditionalIntentRedirectionChecks()</code> instead, otherwise the stricter push intent redirection checks stay disabled.</p></div><p>When the additional checks are enabled, the intent's target class must be allow-listed explicitly, even when it belongs to your own application package. If, for some reason, the 'activity name' does not start with the 'application package name' (for e.g if you are using Android Product/Build Flavors to create multiple apps with the same code base), then you need to provide the additional allowed class and package names for Intent Redirection manually.</p><p>You can set the allowed package and class names for Intent Redirection using this call:</p><pre class="wysiwyg-code-block"><code class="language-java java">List&lt;String&gt; allowedClassNames = new ArrayList&lt;&gt;();
allowedClassNames.add("MainActivity");
List&lt;String&gt; allowedPackageNames = new ArrayList&lt;&gt;();
allowedPackageNames.add(getPackageName());

CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this)
  .enableAdditionalIntentRedirectionChecks()
  .setAllowedIntentClassNames(allowedClassNames)
  .setAllowedIntentPackageNames(allowedPackageNames);
CountlyPush.init(countlyConfigPush);</code></pre><p>You can also restrict which URI schemes notification links are allowed to open through <code>ACTION_VIEW</code>. When you provide a non-empty list, only links whose scheme is in the list are opened. When left empty (the default), any scheme except the known-dangerous ones ("file", "content", "javascript", "jar") is allowed, so http(s) and deep links keep working. Schemes are matched case-insensitively.</p><pre class="wysiwyg-code-block"><code class="language-java java">List&lt;String&gt; allowedSchemes = new ArrayList&lt;&gt;();
allowedSchemes.add("https");
allowedSchemes.add("myapp");

CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this)
  .setAllowedIntentSchemes(allowedSchemes);
CountlyPush.init(countlyConfigPush);</code></pre><p>As of 26.1.5, you can apply the recommended push hardening in a single call with <code>CountlyConfigPush.enableRecommendedSecuritySettings(List)</code>, which enables the additional intent redirection checks and allow-lists the activity classes you provide. See <a href="#h_01KG2615RECOMMENDEDSEC001">Recommended Security Settings</a>.</p><p>Please follow provider-specific instructions for Firebase and / or Huawei Push Kit below.</p><h3 id="h_01HAVQDM5TN4XSRHM5NPVQ8THG">Firebase</h3><p id="h_01HNFBR840AQ9N49PH47614NF6">Before implementing FCM to your application you would need to get Push Notification credentials from your Firebase Console and upload them to your Countly server. (If you have not done that already you can follow <a href="#h_01HNF9WBDT037TDHVHRSEPEMZV">this</a> guide.)</p><h4 id="h_01HAVQDM5TAA8KNV9Y79HAAZS8">Integrating FCM into Your App</h4><p><span style="font-weight: 400;">Please review our </span><a href="https://github.com/Countly/countly-sdk-android/tree/master/app" target="_self">Demo app</a><span style="font-weight: 400;"> for a complete integration example.</span></p><p><span style="font-weight: 400;">Once you have followed the Google's guide for </span><a href="https://firebase.google.com/docs/android/setup"><span style="font-weight: 400;">Adding Firebase to your project</span></a><span style="font-weight: 400;">, setting up the Countly FCM is quite easy.</span></p><p><strong>Adding dependencies</strong></p><p><span style="font-weight: 400;">Add the following dependency to your </span><code><span style="font-weight: 400;">build.gradle</span></code><span style="font-weight: 400;"> (</span><strong>use latest Firebase version</strong><span style="font-weight: 400;">):</span></p><pre class="wysiwyg-code-block"><code class="language-java java">//latest firebase-messaging version that is available
implementation 'com.google.firebase:firebase-messaging:LATEST'</code></pre><p><span style="font-weight: 400;">Now, we will need to add the </span><code><span style="font-weight: 400;">Service</span></code><span style="font-weight: 400;">. Add a service definition to your </span><code><span style="font-weight: 400;">AndroidManifest.xml</span></code><span style="font-weight: 400;">:</span></p><pre class="wysiwyg-code-block"><code class="language-java xml">&lt;service android:name=".DemoFirebaseMessagingService"&gt;
  &lt;intent-filter&gt;
    &lt;action android:name="com.google.firebase.MESSAGING_EVENT" /&gt;
  &lt;/intent-filter&gt;
&lt;/service&gt;
</code></pre><p>... and add a class for it as well (for Flutter and React-Native project this step is not needed as the SDK adds the service files implicitly):</p><pre class="wysiwyg-code-block"><code class="language-java java">public class DemoFirebaseMessagingService extends FirebaseMessagingService {
  private static final String TAG = "DemoMessagingService";

  @Override
  public void onNewToken(@NotNull String token) {
    super.onNewToken(token);

    Log.d("DemoFirebaseService", "got new token: " + token);
    CountlyPush.onTokenRefresh(token);
  }

  @Override
  public void onMessageReceived(@NotNull RemoteMessage remoteMessage) {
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
<li data-list-item-id="e7c03cd24c261c596adbc11fcfb921e4c">
<span style="font-weight: 400;">It calls </span><code><span style="font-weight: 400;">CountlyPush.decodeMessage()</span></code><span style="font-weight: 400;"> to decode a message from the Countly-specific format. In this way, you'll have a method of accessing standard fields, such as a badge, URL, or your custom data keys.</span>
</li>
<li data-list-item-id="e27330fc4d7ee66916b28d06a6028baa5">
<span style="font-weight: 400;">Then it checks if the message has a </span><code><span style="font-weight: 400;">typ</span></code><span style="font-weight: 400;">custom data key, and if it does, it only records the Actioned metric. Let's assume your custom notification is to preload some data from a remote server. Our demo app has a more in-depth scenario for this case.</span>
</li>
<li data-list-item-id="e456fc63b1ab3955c7c7e9babab02aaa8">
<span style="font-weight: 400;">In case the message also has </span><code><span style="font-weight: 400;">anotherActivity</span></code><span style="font-weight: 400;"> custom data key, it creates a </span><code><span style="font-weight: 400;">notificationIntent</span></code><span style="font-weight: 400;"> to launch the activity, named </span><code><span style="font-weight: 400;">AnotherActivity</span></code><span style="font-weight: 400;">. This intent is only used as default content intent for the user tap on a </span><code><span style="font-weight: 400;">Notification</span></code><span style="font-weight: 400;">. It is not used for</span><code><span style="font-weight: 400;">Dialog</span></code><span style="font-weight: 400;">.</span>
</li>
<li data-list-item-id="e91d1148c917ddc11f77ac7df70c1931a">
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
</code></pre><h3 id="h_01HAVQDM5TRPPPKPT4ZCWMCT26">Huawei Push Kit</h3><p id="h_01HNFCJ3YFC7TK307ATR3GNYM1">Before implementing HMS to your application you would need to get Push Notification credentials for the Push Kit and upload them to your Countly server. (If you have not done that already you can follow <a href="#h_01HNF9WBDT037TDHVHRSEPEMZV">this</a> guide.)</p><h4 id="h_01HAVQDM5TG1ZQ0FZVS0N9SCX5">Integrating HMS into Your App</h4><p>HMS implementation in Countly SDK looks very much like FCM: add dependencies, add service definition and the service class. Please refer to our <a href="https://github.com/Countly/countly-sdk-android/tree/master/app" target="_self">Demo app</a> for a reference implementation. Assuming you've already integrated <a href="https://developer.huawei.com/consumer/en/doc/development/HMSCore-Guides/android-integrating-sdk-0000001050040084" target="_self">HMS Core</a> into your app, all you need to do is add a dependency into build.gradle (<strong>use latest dependency version!</strong>):</p><pre class="wysiwyg-code-block"><code class="language-java">implementation 'com.huawei.hms:push:4.0.3.301'
</code></pre><p>... add service definition into AndroidManifest.xml:</p><pre class="wysiwyg-code-block"><code class="language-java xml">&lt;service 
  android:name=".DemoHuaweiMessagingService"
  android:exported="false"&gt;
  &lt;intent-filter&gt;
    &lt;action android:name="com.huawei.push.action.MESSAGING_EVENT" /&gt;
  &lt;/intent-filter&gt;
&lt;/service&gt;
</code></pre><p>... and the service itself:</p><pre class="wysiwyg-code-block"><code class="language-java java">public class DemoHuaweiMessagingService extends HmsMessageService {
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
}</code></pre><p>... which is almost identical to the FCM demo service. </p><h2 id="h_01HAVQDM5T4FK7SDGWXDWGZW4N">Customizing Push Messages</h2><h3 id="h_01HAVQDM5TZ37DMR7CVMDRHDX6">Custom Notification Sound</h3><div class="callout callout--warning"><p>If you would like to use a custom sound in your push notifications, they must be present on the device. They cannot be linked from the internet.</p></div><p><span style="font-weight: 400;">For you to use a custom notification sound, there are 2 things you will need to do.</span></p><p><span style="font-weight: 400;">First, you will need to prepare the URI that will link to the resource on your device. It would look something like this:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">String soundUri = ContentResolver.SCHEME_ANDROID_RESOURCE + "://"+ getApplicationContext().getPackageName() + "/" + R.raw.notif_sound;</code></pre><p><span style="font-weight: 400;">You would then send this URI as part of the push notification, using the "Send sound" field. This should cover devices with the Android SDK version less than 26.</span></p><p><span style="font-weight: 400;">For devices with the SDK version 26+, you will also need to provide this URI during the notification channel setup. It would look something like this:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">AudioAttributes audioAttributes = new AudioAttributes.Builder()
  .setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION)
   .setUsage(AudioAttributes.USAGE_NOTIFICATION)
   .build();

channel.setSound(soundUri, audioAttributes);</code></pre><p>More info about that here: <a href="https://stackoverflow.com/questions/48986856/android-notification-setsound-is-not-working">https://stackoverflow.com/questions/48986856/android-notification-setsound-is-not-working</a></p><h3 id="h_01PUSHLARGEICON00001">Large Icons and Collapse Keys</h3><p>A push message can carry a large icon, which is shown next to the notification text, and a collapse key. A notification whose message has the same collapse key as a notification that is already shown replaces that notification instead of being shown next to it. You can read both values from a received message with <code>message.largeIcon()</code> and <code>message.collapseKey()</code>.</p><p>The large icon is either an http(s) URL of an image or the name of a drawable or mipmap resource in your app. A resource that is referenced only by its name is invisible to resource shrinking, so keep it with a <code>tools:keep</code> entry in <code>res/raw/keep.xml</code>:</p><pre class="wysiwyg-code-block"><code class="language-xml">&lt;?xml version="1.0" encoding="utf-8"?&gt;
&lt;resources xmlns:tools="http://schemas.android.com/tools"
    tools:keep="@drawable/push_large_icon" /&gt;</code></pre><h3 id="h_01PUSHACCENTCOLOR001">Setting the Notification Accent Color</h3><p>To set the accent color of the notifications the SDK shows on Android 5.1 (API Level 22) and later, provide its alpha, red, green, and blue components, each from 0 to 255:</p><pre class="wysiwyg-code-block"><code class="language-java java">CountlyPush.setNotificationAccentColor(255, 0, 120, 215);</code></pre><h3 id="h_01HAVQDM5TKR1NTAZ6WGH84C1S">Automatic Message Handling</h3><p><span style="font-weight: 400;">Countly handles most common message handling tasks for you. For example, it generates and shows </span><code><span style="font-weight: 400;">Notification</span></code><span style="font-weight: 400;"> or </span><code><span style="font-weight: 400;">Dialog</span></code><span style="font-weight: 400;"> and tracks conversion rates automatically. In most cases, it’s not necessary for you to know how it works, but if you would like to customize the behavior or exchange it with your own implementation, here is a more in-depth explanation of what it does.</span></p><p><span style="font-weight: 400;">First, the received notification payload is analyzed and, if it's a Countly notification (if it has a </span><code><span style="font-weight: 400;">"c"</span></code><span style="font-weight: 400;"> dictionary in the payload), it processes it. Otherwise, or if the notification analysis says it is a </span><code><span style="font-weight: 400;">Data-only</span></code><span style="font-weight: 400;"> notification (you're the one responsible for message processing), it does nothing.</span></p><p><span style="font-weight: 400;">Next, it automatically makes callbacks to the Countly Messaging server to calculate the number of open push notifications which got open and the number of notifications with positive reactions.</span></p><p><span style="font-weight: 400;">Here are the explanations of common usage scenarios that are handled automatically: </span></p><ul>
<li data-list-item-id="e075481ef92a6a8536bfcb2dc3976826a">
<span style="font-weight: 400;">It doesn't do anything, apart from conversion tracking if you specify it as a </span><code><span style="font-weight: 400;">Data-only</span></code><span style="font-weight: 400;"> notification in the dashboard. This effectively sets a special flag in the message payload, so you may process it on your own.</span>
</li>
<li data-list-item-id="e06662b11ca976bfc6173b10b1e4294a2">
<span style="font-weight: 400;">It displays a </span><code><span style="font-weight: 400;">Notification</span></code><span style="font-weight: 400;"> whenever a message arrives, and your application is in the background.</span>
</li>
<li data-list-item-id="e22b6c7196fa96e4d067fe8699dc47290">
<span style="font-weight: 400;">It displays </span><code><span style="font-weight: 400;">Dialog</span></code><span style="font-weight: 400;"> when a new message arrives, and your application is in the foreground. </span>
</li>
<li data-list-item-id="e7ad3b1749b27f73a32ee676fd9f7f260">
<span style="font-weight: 400;">It displays </span><code><span style="font-weight: 400;">Dialog</span></code><span style="font-weight: 400;"> when a new message with an action arrives (open URL), and the user responds to it by swiping or tapping the notification.</span>
</li>
</ul><p>A <code>Dialog</code> <span style="font-weight: 400;">always has a message, but the set of displayed buttons depends on the message type:</span></p><ul>
<li data-list-item-id="e1885611e77f38ae8ca2b3d854327485e"><span style="font-weight: 400;">It displays a single ‘Cancel’ button for notifications without any actions (only a text message).</span></li>
<li data-list-item-id="ecf6a4456d17a1b90163a7fb07f2f329f">
<span style="font-weight: 400;">For notifications with a </span><strong>URL</strong><span style="font-weight: 400;"> (for instance, you ask the user to open a link to some blog post), it displays both the ‘Cancel’ &amp; ‘Open’ buttons.</span>
</li>
<li data-list-item-id="eedb065e52884e31a5eda44e0db6d941e"><span style="font-weight: 400;">It displays the corresponding buttons for notifications with custom buttons.</span></li>
</ul><h3 id="h_01PUSHMESSAGEDATA001">Reading Message Data</h3><p>When you handle a message yourself, <code>CountlyPush.decodeMessage</code> gives you a <code>CountlyPush.Message</code>. The methods for single values, such as <code>title()</code> or <code>badge()</code>, return <code>null</code> when the message does not carry that value:</p><ul>
<li>
<strong>id()</strong> - The Countly message ID.</li>
<li>
<strong>title()</strong> and <strong>message()</strong> - The title and the text of the message.</li>
<li>
<strong>sound()</strong> - "default" for the default sound, otherwise the URI of a sound in your app's resources.</li>
<li>
<strong>badge()</strong> - The badge number.</li>
<li>
<strong>link()</strong> - The default link to open.</li>
<li>
<strong>media()</strong> - The URL of a JPEG or PNG image.</li>
<li>
<strong>largeIcon()</strong> and <strong>collapseKey()</strong> - The large icon and the collapse key, explained <a href="#h_01PUSHLARGEICON00001" target="_self">here</a>.</li>
<li>
<strong>buttons()</strong> - The buttons of the message. Each button has an <code>index()</code> starting from 1, a <code>title()</code>, and a <code>link()</code>.</li>
<li>
<strong>dataKeys()</strong>, <strong>has(String key)</strong>, and <strong>data(String key)</strong> - The keys in the message data, including standard keys such as "title" and "message", and their values.</li>
</ul><p>To record that the user acted on the message, call <code>message.recordAction(context)</code>. For a button, call <code>message.recordAction(context, buttonIndex)</code> or <code>button.recordAction(context)</code>.</p><h2 id="h_01HAVQDM5TWYC5ZTJGVNPP1A1Z">Deep Links</h2><p><span style="font-weight: 400;">When using Countly push notifications, you may benefit from Android deep links in your application for the buttons you provide. Those are basically links for specific activities of your application. A link may either be a generic 'http' link, such as </span><code><span style="font-weight: 400;">http://www.oneexample.com/survey</span></code><span style="font-weight: 400;">, or a link with a custom URI (Uniform Resource Identifier) scheme, such as </span><code><span style="font-weight: 400;">otherexample://things</span></code><span style="font-weight: 400;">.</span></p><p><span style="font-weight: 400;">In order for Android deep links to work, you will need to specify the intent filters in your application's manifest for the specific groups of links you would like to use.</span></p><p><span style="font-weight: 400;">A deeper guide on how to configure your application to use deep links may be found </span><a href="https://developer.android.com/training/app-links/deep-linking.html"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;">.</span></p><p><span style="font-weight: 400;">When a user clicks a push notification or its buttons, an intent is launched to open the provided link. This may be a web page URL or a deep link.</span></p><h3 id="h_01KH1T06V8JYCEEHP84XFBF6XE">Custom URL Handler</h3><p><span style="font-weight: 400;">You can set a custom URL handler to intercept and handle notification button URLs yourself. If the handler returns </span><code><span style="font-weight: 400;">true</span></code><span style="font-weight: 400;">, the URL is considered handled and the SDK will not perform any default action. If it returns </span><code><span style="font-weight: 400;">false</span></code><span style="font-weight: 400;">, the SDK will handle the URL normally.</span></p><pre class="language-java">public interface CountlyNotificationButtonURLHandler {
  // true if it is handled, false otherwise
  boolean onClick(String url);
}

CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this)
  .setNotificationButtonURLHandler(url - {
    if(url.contains("myschema://myUrl")){
      return true;
    }
    return false;
  });
CountlyPush.init(countlyConfigPush);</pre><h2 id="h_01HNF9WBDT037TDHVHRSEPEMZV">Setting up Credentials</h2><p>To use Push Notifications in your application you would need to acquire credentials from the PN service of your choice (Firebase or Huawei) and then upload these credentials to your Countly server.</p><h3 id="h_01HNF9WBDTWYNW05YZ9M5X6HNN">Acquiring Credentials</h3><h4 id="h_01HNFBD33ZXXPES6GD02ZM2QM6">Firebase</h4><p><span style="font-weight: 400;">In order to be able to send notifications through FCM, Countly server needs a FCM service account file. In order to get one please follow these steps mentioned </span><a href="https://support.countly.com/hc/en-us/articles/9290669873305#h_01JDMZ7F8TKB254YF62DTWC2JP"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;">.</span></p><h4 id="h_01HNFBDKJPQ5492DGFP9YDM5EQ">Huawei</h4><p>Assuming you have followed Huawei's guide of <a href="https://developer.huawei.com/consumer/en/doc/distribution/app/agc-help-createapp-0000001146718717" target="_self">setting up an application</a>, next step would be to <a href="https://developer.huawei.com/consumer/en/doc/distribution/app/agc-enable_service#enable-service" target="_self">enable PushKit</a>. Then <a href="https://developer.huawei.com/consumer/en/doc/development/HMS-Guides/push-receipt" target="_self">enable Receipt status</a>:</p><ul>
<li data-list-item-id="ec8eabc8d1f4af6df5f5130203afcd666">enter <code>https://YOUR_COUNTLY_SERVER/i/pushes/huawei</code> into the callback address field, while replacing YOUR_COUNTLY_SERVER with actual server address;</li>
<li data-list-item-id="e24cbda1ec21622c60eb3960c139842b2">and enter your certificate in PEM format (only your certificate, without the rest of the chain; usually first one in <code>openssl s_client -connect YOUR_COUNTLY_SERVER:443 -showcerts</code>).</li>
</ul><p><img src="https://support.countly.com/hc/article_attachments/900003139063" alt="Screenshot_2020-08-25_at_15.52.49.png"></p><p>Then you'd need to get your App ID &amp; App secret from AppGallery Connect -&gt; My Apps:</p><p><img src="https://support.countly.com/hc/article_attachments/900003139103" alt="Screenshot_2020-08-25_at_15.49.12.png"></p><h3 id="h_01HNF9WVXKZZ5F6B0MK3AW7F3X">Setting up the Dashboard</h3><h4 id="h_01HNFBDXP0SSKTH7CPJ8ZTGP40">Firebase</h4><p><span style="font-weight: 400;">Copy &amp; paste the FCM keys you get from your Firebase console into Management &gt; Applications &gt;  Push Notifications &gt; Google FCM credentials upload form in your Countly server and press “Save changes”:</span></p><p><img src="https://support.countly.com/hc/article_attachments/28254475243801" alt="002.png"></p><h4 id="h_01HNFBE6CHKD70TNTAD0QARMCN">Huawei</h4><p>Copy your App ID &amp; the secret you got from your Huawei app gallery and paste it <span style="font-weight: 400;">into Management &gt; Applications &gt; Push Notifications &gt; Huawei Push Kit upload form in your Countly server and press “Save changes”:</span></p><p><img src="https://support.countly.com/hc/article_attachments/28254475261721" alt="003.png"></p><h1 id="h_01HAVQDM5V188C0YEHXB0E6238">User Location</h1><p><span style="font-weight: 400;">While integrating this SDK into your application, you might want to track your user location. You could use this information to better know your app’s user base or to send them tailored push notifications based on their coordinates. There are 4 fields that may be provided:</span></p><ul>
<li data-list-item-id="ec2b5be5727a80ab6c1c037b8cb7ffd24"><span style="font-weight: 400;">Country code in the two-letter, ISO standard</span></li>
<li data-list-item-id="e26a32d9948535d99f228b83703b0aa69"><span style="font-weight: 400;">City name (must be set together with the country code)</span></li>
<li data-list-item-id="e755df25c1f5f49c31721f199d9cce96c">
<span style="font-weight: 400;">Latitude and longitude values separated by a comma, e.g.</span> "56.42345,123.45325"</li>
<li data-list-item-id="e8d90d320c2b38a62a7ccd6f6a2ce19a7"><span style="font-weight: 400;">Your user’s IP address</span></li>
</ul><h2 id="h_01HAVQDM5VPS925BCWAP1WYQ74">Setting Location</h2><p>During init you can set location info that will be sent during the start of the user session:</p><pre class="wysiwyg-code-block"><code class="language-java">config.setLocation(countryCode, city, gpsCoordinates, ipAddress);</code></pre><p>Note that the ipAddress will only be updated if set through the init process.</p><pre class="wysiwyg-code-block"><code class="language-java java">//set user location
String countryCode = "us";
String city = "Houston";
String latitude = "29.634933";
String longitude = "-95.220255";
String ipAddress = null;

Countly.sharedInstance().location().setLocation(countryCode, city, latitude + "," + longitude, ipAddress);</code></pre><p>When those values are set, a separate request will be created to send them sent. Except for ip address, because Countly Server processes IP address only when starting a session.</p><p>If you don't want to set specific fields, set them to null.</p><h2 id="h_01HAVQDM5V9GK1GKDAQB2AF6JZ">Disabling Location</h2><p>Also during init, you can disable location:</p><pre class="wysiwyg-code-block"><code class="language-java">config.setDisableLocation();</code></pre><p>Users might want to opt-out of location tracking. To do so, call:</p><pre class="wysiwyg-code-block"><code class="language-java java">//disable location
Countly.sharedInstance().location().disableLocation();</code></pre><p><span style="font-weight: 400;">This action will erase the cached location data from the device and the server.</span></p><h1 id="h_01HAVQDM5VZMRFC551YX1JQSZR">Remote Config</h1><p><span style="font-weight: 400;">Remote config allows you to modify how your app functions or looks by requesting key-value pairs from your Countly server. The returned values may be modified based on the user properties. For more details, please see the </span><a href="https://support.countly.com/hc/en-us/articles/9895605514009"><span style="font-weight: 400;">Remote Config documentation</span></a><span style="font-weight: 400;">.</span></p><p>Once downloaded, Remote config values will be saved persistently and available on your device between app restarts unless they are erased.</p><p><span style="font-weight: 400;">The two ways of acquiring remote config data are enabling automatic download triggers or manual requests.</span></p><p>If a full download of remote config values is performed, the previous list of values is replaced with the new one. If a partial download is performed, only the retrieved keys are updated, and values that are not part of that download stay as they were. A previously valid key may return no value after a full download.</p><h2 id="h_01HC28ZP7GHQCAFNGW4DMFQ7S5">Downloading Values</h2><h3 id="h_01HAVQDM5VYSTANWQYMYJJ9PKD">Automatic Remote Config Triggers</h3><p><span style="font-weight: 400;">Automatic remote config triggers have been turned off by default; therefore, no remote config values will be requested without developer intervention.</span></p><p><span style="font-weight: 400;">The automatic download triggers that would trigger a full value download are:</span></p><ul>
<li data-list-item-id="ea2d5f24a39b58f4a7229bfa940ffc173"><span style="font-weight: 400;">when the SDK has finished initializing</span></li>
<li data-list-item-id="e92cc1c6ba7276550a308328ddfe8b341"><span style="font-weight: 400;">after the device ID is changed without merging</span></li>
<li data-list-item-id="e961c5653a9f4ed5bdeebe303d3a0af85"><span style="font-weight: 400;">when user gets out of temp ID mode</span></li>
<li data-list-item-id="e956947c4d87f4e15bcfef82faaf8cdcb"><span style="font-weight: 400;">when 'remote-config' consent is given after it had been removed before (if consents are enabled)</span></li>
</ul><p>To enable the automatic triggers, you have to call <code class="java">enableRemoteConfigAutomaticTriggers</code> on the configuration object you will provide during init.</p><pre class="wysiwyg-code-block"><code class="language-java java">CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.enableRemoteConfigAutomaticTriggers(); // necessary to enable the feature
Countly.sharedInstance().init(config);
</code></pre><p>Another thing you can do is to enable value caching with the <code class="java">enableRemoteConfigValueCaching</code> flag. If all values were not updated, you would have metadata indicating if a value belongs to the old or current user.</p><pre class="wysiwyg-code-block"><code class="language-java java">CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.enableRemoteConfigValueCaching();
Countly.sharedInstance().init(config);</code></pre><h3 id="h_01HAVQDM5V9WNQ3X02ZRF07QCM">Manual Calls</h3><p>There are three ways to trigger remote config value download manually:</p><ul>
<li data-list-item-id="ecfdbc21669d8565a296bbe72f3c700b6"><span style="font-weight: 400;">Manually downloading all keys</span></li>
<li data-list-item-id="e919163c6ef4f25597d09fabd01888c86"><span style="font-weight: 400;">Manually downloading specific keys</span></li>
<li data-list-item-id="e88f8c377a76b9abf5540ea401a91161a">Manually downloading, omitting (everything except) keys.</li>
</ul><p><span style="font-weight: 400;">Each of these calls also has an optional parameter that you can provide a RCDownloadCallback to, which would be triggered when the download attempt has finished.</span></p><p><code class="java"><span style="font-weight: 400;">dowloadAllKeys</span></code><span style="font-weight: 400;"> is</span><span style="font-weight: 400;"> the same as the automatically triggered update - it replaces all stored values with the ones from the server (all locally stored values are deleted and replaced with new ones).</span></p><p><span style="font-weight: 400;">Or you might only want to update specific key values. To do so, you will need to call </span><code class="java"><span style="font-weight: 400;">downloadSpecificKeys</span></code><span style="font-weight: 400;"> to downloads new values for the wanted keys. Those are provided with a String array.</span></p><p><span style="font-weight: 400;">Or you might want to update all the values except a few defined keys. To do so,  call </span><code class="java"><span style="font-weight: 400;">downloadOmittingKeys</span></code><span style="font-weight: 400;"> would update all values except the provided keys</span><span style="font-weight: 400;">. The keys are provided with a String array.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">All Keys</span> <span class="tabs-link">Certain Keys</span> <span class="tabs-link">Omit Keys</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().remoteConfig().downloadAllKeys(new RCDownloadCallback() {
  @Override
  public void callback(RequestResult rResult, String error, boolean fullValueUpdate, Map&lt;String, RCData&gt; downloadedValues) {
    if (rResult == RequestResult.Success) {
      // do sth
    } else {
      // do sth
    }
  }
});</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().remoteConfig().downloadSpecificKeys(String[] keysToInclude, new RCDownloadCallback() {
  @Override
  public void callback(RequestResult rResult, String error, boolean fullValueUpdate, Map&lt;String, RCData&gt; downloadedValues) {
    if (rResult == RequestResult.Success) {
      // do sth
    } else {
      // do sth
    }
  }
});</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().remoteConfig().downloadOmittingKeys(String[] keysToOmit, new RCDownloadCallback() {
  @Override
  public void callback(RequestResult rResult, String error, boolean fullValueUpdate, Map&lt;String, RCData&gt; downloadedValues) {
    if (rResult == RequestResult.Success) {
      // do sth
    } else {
      // do sth
    }
  }
});</code></pre></div>
</div><p><span style="font-weight: 400;">When making requests with an "inclusion" or "exclusion" array, if those arrays are empty or null, they will function the same as a </span><code class="java"><span style="font-weight: 400;">dowloadAllKeys</span></code><span style="font-weight: 400;"> request and will update all the values. This means it will also erase all keys not returned by the server.</span></p><h2 id="h_01HAVQDM5VD64KDJDNB99P6DW8">Accessing Values</h2><p>To get a stored value, call <code class="java">getValue</code> with the specified key. This returns an RCData object that contains the value of the key and the metadata about that value's owner. If value in RCData was <code>null</code> <span style="font-weight: 400;">then no value was found or the value was </span><code><span style="font-weight: 400;">null</span></code><span style="font-weight: 400;">.</span>  </p><pre class="wysiwyg-code-block"><code class="language-java java">Object value_1 = Countly.sharedInstance().remoteConfig().getValue("key_1").value;
Object value_2 = Countly.sharedInstance().remoteConfig().getValue("key_2").value;
Object value_3 = Countly.sharedInstance().remoteConfig().getValue("key_3").value;
Object value_4 = Countly.sharedInstance().remoteConfig().getValue("key_4").value;

int int_value = (int) value_1;
double double_value = (double) value_2;
JSONArray jArray = (JSONArray) value_3;
JSONObject jobj = (JSONObject) value_4;</code></pre><p>If you want to get all values together you can use <code class="java">getValues</code> which returns a Map&lt;String, RCData&gt;. <span style="font-weight: 400;">The SDK does not know the returned value type, so, it will return the </span><code><span style="font-weight: 400;">Object</span></code><span style="font-weight: 400;">. The developer then needs to cast it to the appropriate type. The returned values may also be </span><code><span style="font-weight: 400;">JSONArray</span></code><span style="font-weight: 400;">, </span><code>JSONObject</code>, or just a simple value, such as <code>int</code>.</p><pre class="wysiwyg-code-block"><code class="language-java java">Map&lt;String, RCData&gt; allValues = Countly.sharedInstance().remoteConfig().getValues();

int int_value = (int) allValues["key_1"].value ;
double double_value = (double) allValues["key_2"].value;
JSONArray jArray = (JSONArray) allValues["key_3"].value;
JSONObject jobj = (JSONObject) allValues["key_4"].value;</code></pre><p>RCData object has two keys: value (Object) and isCurrentUsersData (Boolean). Value holds the data sent from the server for the key that the RCData object belongs to. The isCurrentUsersData is only false when there was a device ID change, but somehow (or intentionally) a remote config value was not updated.</p><pre class="wysiwyg-code-block"><code class="language-java java">Class RCData {
  Object value;
  Boolean isCurrentUsersData;
}</code></pre><h2 id="01HC28ZGER22N7H4R30JN622TG">Clearing Stored Values</h2><p><span style="font-weight: 400;">At some point, you might like to erase all the values downloaded from the server. You will need to call one function to do so.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().remoteConfig().clearAll();</code></pre><h2 id="01HC292DJC2JTQ8GWVZGB4E9R9">Global Download Callbacks</h2><p>Also, you may provide a global callback function to be informed when the remote config download request is finished with <code class="java">RemoteConfigRegisterGlobalCallback</code> during the SDK initialization:</p><pre class="wysiwyg-code-block"><code class="language-java java">CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.RemoteConfigRegisterGlobalCallback(RCDownloadCallback callback);
Countly.sharedInstance().init(config);
</code></pre><p>RCDownloadCallback is called when the remote config download request is finished, and it would have the following parameters:</p><ul>
<li data-list-item-id="efcf03df6a8f00adfdccb277f9aafa304">
<code class="java">rResult</code>: RequestResult Enum (either <span class="hljs-built_in">Error</span>, Success or NetworkIssue)</li>
<li data-list-item-id="e8446e6082e6417338ad06ef7194b356e">
<code class="java">error</code>: String (error message. "null" if there is no error)</li>
<li data-list-item-id="e80c1b701a0d28d02c25ab09437ef2f57">
<code class="java">fullValueUpdate</code>: boolean ("true" - all values updated, "false" - a subset of values updated)</li>
<li data-list-item-id="ebfda67dacfc84f20062c1ee2109d7f28">
<code class="java">downloadedValues</code>: Map&lt;String, RCData&gt; (the whole downloaded remote config values)</li>
</ul><pre class="wysiwyg-code-block"><code class="language-java java">RCDownloadCallback {
  void callback(RequestResult rResult, String error, boolean fullValueUpdate, Map&lt;String, RCData&gt; downloadedValues)
}
</code></pre><p><code class="java">downloadedValues</code> would be the downloaded remote config data where the keys are remote config keys, and their value is stored in RCData class with metadata showing to which user data belongs. The data owner will always be the current user.</p><p>You can also register (or remove) callbacks to do different things after the SDK initialization. You can register these callbacks multiple times:</p><pre class="wysiwyg-code-block"><code class="language-java java">// register a callback
Countly.sharedInstance().remoteConfig().registerDownloadCallback(RCDownloadCallback callback);

// remove a callback
Countly.sharedInstance().remoteConfig().removeDownloadCallback(RCDownloadCallback callback);</code></pre><h2 id="h_01HC29WSH81A3XXAQ8V2CJBTK6">A/B Testing</h2><p>Your users' participation in A/B tests can be coupled with or decoupled from the Remote Config feature in multiple ways. Possible ways to enroll or remove your users for A/B tests are listed below.</p><h3 id="h_01HAVQDM5VQYSTXC19GAHEJRJH">Enrollment on Download</h3><p>You can enroll to available experiments when downloading the Remote Config values automatically. To do this you should call <code>enrollABOnRCDownload</code> method on the CountlyConfig object you pass for the initialization:</p><pre class="wysiwyg-code-block"><code class="language-java java">CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.enrollABOnRCDownload ();
Countly.sharedInstance().init(config);</code></pre><h3 id="h_01HC2A5JDVP2RCW9RJ4VD9FSET">Enrollment on Access</h3><p>You can enroll to A/B tests while getting RC values from storage. You can use <code>getValueAndEnroll</code> while getting a single value and <code>getAllValuesAndEnroll</code> while getting all values to enroll to the keys that exist. If no value was stored for those keys these functions would not enroll the user. Both of these functions works the same way with their non-enrolling variants mentioned above, namely; <code>getValue</code> and <code>getValues</code>.</p><h3 id="h_01HC2A664CBKM7TFJQEW3MQ3BM">Enrollment on Action</h3><p>To enroll a user into the A/B tests for the given keys you use the following method:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().remoteConfig().enrollIntoABTestsForKeys(String[] keys);</code></pre><p>Here the keys array is the mandatory parameter for this method to work.</p><h3 id="h_01HC2A74SSYYG84AZ4TC081E67">Exiting A/B Tests</h3><p>If you want to remove users from A/B tests of certain keys you can use the following function:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().remoteConfig().exitABTestsForKeys(String[] keys);</code></pre><p>Here if no keys are provided it would remove the user from all A/B tests instead.</p><h1 id="01HC29WEYDQWW3351APKG4219Q">User Feedback</h1><p><span style="font-weight: 400;">There are several ways to receive user feedback: the Star Rating Dialog and the Feedback Widgets (Survey, NPS, Rating).</span></p><p><span style="font-weight: 400;">Star Rating Dialog allows users to give feedback by rating it from 1 to 5. Feedback Widgets (Survey, NPS, Rating) allow for even more textual feedback from users.</span></p><h2 id="h_01HAVQDM5VDY31NB5X2KRAKKW9">Star Rating Dialog</h2><p><span style="font-weight: 400;">Star-rating integration provides a dialog for receiving users’ feedback about the application. It contains a title, a simple message explaining its uses, a 1-to-5-star meter for receiving users’ ratings, and a dismiss button in case the user does not want to give a rating.</span></p><p><span style="font-weight: 400;">This star rating has nothing to do with the Google Play Store ratings and reviews. It is just for getting brief feedback from users to be displayed on the Countly dashboard. If the user dismisses the star-rating dialog without providing a rating, the event will not be recorded.</span></p><p><span style="font-weight: 400;">The star-rating dialog's title, message, and dismiss button text may be customized through the countly configuration.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.setStarRatingSessionLimit(LIMIT);
config.setStarRatingCallback(new StarRatingCallback() {
    @Override public void onRate(int rating) {
        Log.i(Countly.TAG, "Rating: " + rating);
    }

    @Override public void onDismiss() {
        Log.i(Countly.TAG, "Rating dialog was dismissed");
    }
});
config.setStarRatingTextTitle("Custom title");
config.setStarRatingTextMessage("Custom message");
config.setStarRatingTextDismiss("Custom dismiss button text");

Countly.sharedInstance().init(config);
</code></pre><p><span style="font-weight: 400;">The star-rating dialog can be displayed in 2 ways:</span></p><ul>
<li data-list-item-id="eaf3b0661b12fcd0aa2f1bef16bd512ef">Manually by the developer</li>
<li data-list-item-id="efa91deb7a49f1b901714ae7fbe438908">Automatically, depending on the session count</li>
</ul><p><span style="font-weight: 400;">In order to display the star-rating dialog manually, you must call the </span><code><span style="font-weight: 400;">ShowStarRating</span></code><span style="font-weight: 400;"> function. Optionally, you may provide the callback functions. There is no limit on how many times the star-rating dialog may be displayed manually.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">//show the star rating without a callback
Countly.sharedInstance().ratings().showStarRating(activity, null);

//show the star rating with a callback
Countly.sharedInstance().ratings().showStarRating(activity, callback)</code></pre><p><span style="font-weight: 400;">The star-rating dialog will be displayed automatically when an application's session count reaches the specified limit, i.e. once for each new version of the application. This session count limit may be specified upon initial configuration or through the </span><code><span style="font-weight: 400;">SetAutomaticStarRatingSessionLimit</span></code><span style="font-weight: 400;"> function. The default limit is 5. Once the star-rating dialog has been displayed automatically, it will not be displayed again, unless a new app version comes along.</span></p><p><span style="font-weight: 400;">You will need to pass the activity context during init to show the automatic star-rating dialog.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">//set the rating limit through the configuration
int starRatingLimit = 5;
config.setStarRatingSessionLimit(starRatingLimit);</code></pre><p><span style="font-weight: 400;">If you would like to enable the automatic star-rating function, use the </span><code><span style="font-weight: 400;">SetIfStarRatingShownAutomatically</span></code><span style="font-weight: 400;"> function, it is disabled by default.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">//enable automatic star rating
config.setIfStarRatingShownAutomatically(true);

//disable automatic star rating
config.setIfStarRatingShownAutomatically(false);</code></pre><p><span style="font-weight: 400;">If you would like to have the star rating shown only once per app's lifetime and not for each new version, use the </span><code><span style="font-weight: 400;">SetStarRatingDisableAskingForEachAppVersion</span></code><span style="font-weight: 400;"> function.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">//disable star rating for each new version
config.setStarRatingDisableAskingForEachAppVersion(true);

//enable star rating for each new version
config.setStarRatingDisableAskingForEachAppVersion(false);</code></pre><p><span style="font-weight: 400;">The star-rating callback provides functions for two events. </span><code><span style="font-weight: 400;">OnRate</span></code><span style="font-weight: 400;"> is called when the user chooses a rating. </span><code><span style="font-weight: 400;">OnDismiss</span></code><span style="font-weight: 400;"> is called when the user clicks the back button, clicks outside the dialog, or clicks the "Dismiss" button. The callback provided in the init function is only used when displaying the automatic star rating. Only the provided callback will be used for the manual star rating.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">StarRatingCallback callback = new StarRatingCallback() {
  @Override
  public void onRate(int rating) {
    //the user rated the app
  }

  @Override
  public void onDismiss() {
    //the star rating dialog was dismissed
  }
};</code></pre><p>To read the session count that the automatic star rating has counted for the current app version, or the session limit, or to reset the count to 0:</p><pre class="wysiwyg-code-block"><code class="language-java java">int sessionCount = Countly.sharedInstance().ratings().getCurrentVersionsSessionCount();
int sessionLimit = Countly.sharedInstance().ratings().getAutomaticStarRatingSessionLimit();

Countly.sharedInstance().ratings().clearAutomaticStarRatingSessionCount();</code></pre><h2 id="h_01RATINGWIDGETID0001">Rating Widget</h2><p>To show a rating widget that you created in Countly, pass its widget ID:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().ratings().presentRatingWidgetWithID(widgetId, "Close", activity, new FeedbackRatingCallback() {
  @Override
  public void callback(String error) {
    if (error != null) {
      // the widget could not be shown
    }
  }
});</code></pre><p>If you show your own rating UI instead, record the result for the widget manually:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().ratings().recordRatingWidgetWithID(widgetId, 4, "user@example.com", "Great app", true);</code></pre><p>The rating is a value from 1 to 5, and a value outside that range is recorded as 1 or 5. The e-mail and the comment can be <code>null</code>, and the last parameter tells whether the user agreed to be contacted. A <code>null</code> or empty widget ID throws an <code>IllegalStateException</code>.</p><h2 id="h_01HAVQDM5VNQE1BKTPNSXMX3BM">Feedback Widget</h2><div class="callout callout--info"><p>Feedback Widgets is a <a href="https://countly.com/enterprise" target="_blank" rel="noopener noreferrer">Countly Enterprise</a> plugin.</p></div><div class="callout callout--warning"><p>If you want the SDK to never use a WebView, use the <code>ly.count.android:sdk-nw</code> artifact. That build keeps every WebView based interface disabled, so it does not display Feedback Widgets, and the configuration can not turn the behavior back on. Retrieving the list of available widgets and reporting results manually are still supported there, so you may present your own interface and report the results with the manual reporting methods described below.</p></div><p>It is possible to display 3 kinds of feedback widgets: <a class="cv-until-26.01" href="https://support.countly.com/hc/en-us/articles/4652903481753#h_01HAY62C2QB9K7CRDJ90DSDM0D" target="_blank" rel="noopener noreferrer">NPS</a> <a class="cv-since-27.0" href="https://support.countly.com/hc/en-us/articles/30537166942620" target="_blank" rel="noopener noreferrer">NPS</a>, <a class="cv-until-26.01" href="https://support.countly.com/hc/en-us/articles/4652903481753#h_01HAY62C2Q965ZDAK31TJ6QDRY" target="_blank" rel="noopener noreferrer">Survey,</a> <a class="cv-since-27.0" href="https://support.countly.com/hc/en-us/articles/30537166942620" target="_blank" rel="noopener noreferrer">Survey,</a> and <a class="cv-until-26.01" href="https://support.countly.com/hc/en-us/articles/4652903481753#h_01HAY62C2R4S05V7WJC5DEVM0N" target="_blank" rel="noopener noreferrer">Rating</a> <a class="cv-since-27.0" href="https://support.countly.com/hc/en-us/articles/30535855337756" target="_blank" rel="noopener noreferrer">Rating</a>.</p><p>For more detailed information about Feedback Widgets, you can refer to <a class="cv-until-26.01" href="https://support.countly.com/hc/en-us/articles/4652903481753" target="_blank" rel="noopener noreferrer">here</a> <a class="cv-since-27.0" href="https://support.countly.com/hc/en-us/articles/30537166942620" target="_blank" rel="noopener noreferrer">here</a>.</p><div class="callout callout--warning"><p>Before any feedback widget can be shown, you need to create them in your Countly dashboard.</p></div><p>After you have created widgets on your dashboard, you can reach the methods to show them from the feedback interface of your Countly instance:</p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().feedback()</code></pre><p>You can display a random active widget for the widget type you want with one of these methods:</p><pre class="wysiwyg-code-block"><code class="language-java">.presentNPS(Context context)
.presentRating(Context context)
.presentSurvey(Context context)

// Example:
Countly.sharedInstance().feedback().presentNPS(this);
</code></pre><p>If you want to show a specific widget according to its name, ID or one of its tags then you can use these methods:</p><pre class="wysiwyg-code-block"><code class="language-java">.presentNPS(Context context, String nameIDorTag)
.presentRating(Context context, String nameIDorTag)
.presentSurvey(Context context, String nameIDorTag)

// Example:
Countly.sharedInstance().feedback().presentNPS(this, "/home-page");
</code></pre><p>If an empty nameIDorTag is provided it will show the first feedback widget by its type.</p><p>If you need to know when the widget you are showing is closed you can use these methods to provide a callback which will be called when the widget closes:</p><pre class="wysiwyg-code-block"><code class="language-java">.presentNPS(Context context, String nameIDorTag, FeedbackCallback devCallback)
.presentRating(Context context, String nameIDorTag, FeedbackCallback devCallback)
.presentSurvey(Context context, String nameIDorTag, FeedbackCallback devCallback)

// Example:
Countly.sharedInstance().feedback().presentNPS(this, "MyNetPromoterScore", new ModuleFeedback.FeedbackCallback() {
  @Override public void onClosed() {
    Toast.makeText(ActivityExampleFeedback.this, "The feedback widget was closed", Toast.LENGTH_LONG).show();
  }

  @Override public void onFinished(String error) {
    if (error != null) {
      Toast.makeText(ActivityExampleFeedback.this, "Encountered error while presenting the feedback widget: [" + error + "]", Toast.LENGTH_LONG).show();
    }
  }
});
</code></pre><p>The "devCallback" parameter has two callbacks: - "onClosed" which will be called when the feedback widget is closed - "onFinished" which will be called on some internal errors and it will direct the error via "error" parameter.</p><p>For more in-depth information on retrieving feedback widgets, understanding object structures, or presenting them yourself, please refer to the following <a href="https://support.countly.com/hc/en-us/articles/9290669873305#h_01HABT18WTFWFNKVPJJ6G6DEM4" target="_blank" rel="noopener noreferrer">resource</a>.</p><p>To choose the widget yourself, retrieve the list of available widgets with <code>getAvailableFeedbackWidgets</code> and pass the one you want to <code>presentFeedbackWidget</code>:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().feedback().getAvailableFeedbackWidgets(new ModuleFeedback.RetrieveFeedbackWidgets() {
  @Override
  public void onFinished(List&lt;ModuleFeedback.CountlyFeedbackWidget&gt; retrievedWidgets, String error) {
    if (error != null || retrievedWidgets.isEmpty()) {
      return;
    }

    ModuleFeedback.CountlyFeedbackWidget chosenWidget = retrievedWidgets.get(0);
    Countly.sharedInstance().feedback().presentFeedbackWidget(chosenWidget, context, new ModuleFeedback.FeedbackCallback() {
      @Override
      public void onClosed() {
        // the widget was closed
      }

      @Override
      public void onFinished(String error) {
        // "error" is null when there was no error
      }
    });
  }
});</code></pre><h3 id="h_01J9TZ3WBW2ZKNBCQNDEQBW174">Manual Reporting</h3><p>There might be some cases where you might want to use the native UI or a custom UI you have created instead of our webview solution. At those times you would want to request all the information related to that widget and then report the result manually.</p><div class="callout callout--info"><p>For a sample integration, have a look at our <a href="https://github.com/Countly/countly-sdk-android/blob/master/app/src/main/java/ly/count/android/demo/ActivityExampleFeedback.java#L232" target="_blank" rel="noopener noreferrer">sample app</a> at our github repo.</p></div><p>Initial steps for manually reporing your widget results are same with the steps you take to display a rating widget. First you would need to retrieve the available widget list with the previously mentioned <code>getAvailableFeedbackWidgets</code> method. After that you would have a list of possible <code>CountlyFeedbackWidget</code> objects. You would pick the widget you want to display and pass that widget object to the function below as the first parameter. Secong paramater is a callback that would return the widget data as first parameter and the error as second:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().feedback().getFeedbackWidgetData(chosenWidget, new RetrieveFeedbackWidgetData() {
  @Override 
  public void onFinished(JSONObject retrievedWidgetData, String error) {

  }
}</code></pre><p>Here the retrievedWidgetData would yield to a JSON Object with all of the information you would need to present the widget by yourself.</p><div class="callout callout--info"><p>For how this retrievedWidgetData would look like and in depth information on this topic please check our detailed article <a href="https://support.countly.com/hc/en-us/articles/9290669873305#h_01HABT18WT0D08H8DR2BAD77T2" target="_blank" rel="noopener noreferrer">here</a>.</p></div><p>After you have collected the required information from your users with the help of the <code>retrievedWidgetData</code> you have recieved, you would then package the responses into a Map&lt;String, Object&gt;, and then pass it (reportedResult) together with the widget object you picked from the retrieved widget list (widgetToReport) and the <code>retrievedWidgetData</code> to report the feedback result with the following call:</p><pre class="wysiwyg-code-block"><code class="language-java java">//this contains the reported results
Map&lt;String, Object&gt; reportedResult = new HashMap&lt;&gt;();

//
// You would fill out the results here. That step is not displayed in this sample check the detailed documentation linked above
//

//report the results to the SDK
Countly.sharedInstance().feedback().reportFeedbackWidgetManually(widgetToReport, retrievedWidgetData, reportedResult);</code></pre><p>If the user has closed the widget, you would report that by passing a "null" as the reported result.</p><h2 id="h_01J1YX5G6WJVY7KHZPTP8Z8G2W">Consent</h2><p>If consents are enabled, to use Feedback Widgets, you have to provide the 'feedback' and to use Star Rating Dialog you have to provide the 'starRating' consent for these features to work.</p><h1 id="h_01HAVQDM5V9WJ0K26PAYZF71R3">User Profiles</h1><div class="callout callout--info"><p>User Profiles is a <a href="https://countly.com/enterprise" target="_blank" rel="noopener noreferrer">Countly Enterprise</a> plugin and built-in <a href="https://countly.com/flex" target="_blank" rel="noopener noreferrer">Flex</a>.</p></div><p>User Profiles is a tool for identifying users, their devices, event timelines, and application crash information. It may contain any information you collect or that is collected automatically by the Countly SDK.</p><p>You may send user-related information to Countly and let the Countly Dashboard show and segment this data. You may also send a notification to a group of users. For more information about User Profiles, review <a href="https://support.countly.com/hc/en-us/articles/4403281285913" target="_blank" rel="noopener noreferrer">this documentation</a></p><h2 id="h_01J47DCBMMFRVW76KFDDJ6HD55">Setting User Properties</h2><p>In the SDK, the typical workflow involves using the following methods to provide information about the current user:</p><pre class="wysiwyg-code-block"><code class="language-java java">// Provide multiple properties at once within a map
Countly.sharedInstance().userProfile().setProperties(Map&lt;String, Object&gt; userProperties);

// Provide single user property as key and value
Countly.sharedInstance().userProfile().setProperty(String key, Object value);</code></pre><p>These methods allow you to set predefined fields or any custom fields you wish to include. While saving User Profile data by calling <code>Countly.sharedInstance().userProfile().save()</code> is not mandatory; if required, manually saving User Profile data by that call can still be applied. Recorded User Profile data is automatically sent when:</p><ul>
<li data-list-item-id="e1245af6f11e9910628a3bce2b7218fb3">An event is recorded</li>
<li data-list-item-id="e5022a546b3cc599ba1ecf8567f308e4b">A session update occurs</li>
<li data-list-item-id="e2989a7e845e041af0b71d2c0beffb9f1">The device ID changes</li>
</ul><p>The keys for predefined user data fields are as follows:</p><figure class="wysiwyg-table wysiwyg-table-align-left"><table>
<thead><tr>
<th style="text-align: center;">Key</th>
<th style="text-align: center;">Type</th>
<th style="text-align: center;">Description</th>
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
<td>int</td>
<td>User's year of birth as integer</td>
</tr>
</tbody>
</table></figure><p><span style="font-weight: 400;">Using "" for strings or a negative number for 'byear' will effectively delete that property.</span></p><p><span style="font-weight: 400;">When providing properties, the following primitive data types are supported: "String," "Integer," "Double," and "Boolean." Additionally, arrays, Lists, and JSONArrays composed of these primitive types are also supported. Please note that no other data types will be recorded.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">// Update the user profile with multiple values
Map&lt;String, Object&gt; userInformation = new HashMap&lt;&gt;();
userInformation.put("byear", 2024);
userInformation.put("name", "Beduk");
userInformation.put("level", 56);
userInformation.put("languages", new String[] { "en", "de", "fr" });
userInformation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
userInformation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));
// Set user information
// ...

Countly.sharedInstance().userProfile().setProperties(userInformation);
Countly.sharedInstance().userProfile().save();</code></pre><p><span style="font-weight: 400;"><strong>You may use any key values to be stored and displayed on your Countly backend for custom user properties. </strong></span><strong>Note: keys with . or $ symbols will have those symbols removed.</strong></p><h2 id="h_01HAVQDM5V1TKVHB4XM726FRG6">Modifying Data</h2><p><span style="font-weight: 400;">Additionally, you may perform different manipulations on your custom data values, such as incrementing the current value on a server or storing an array of values under the same property.</span></p><p><span style="font-weight: 400;">You will find the list of available methods below:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">//set one custom properties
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
//insert value to array which can have duplicates
Countly.sharedInstance().userProfile().push("type", "morning");
//remove value from array
Countly.sharedInstance().userProfile().pull("type", "morning");

//send provided values to server
Countly.sharedInstance().userProfile().save();</code></pre><p>To drop the property changes that you made but did not save yet:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().userProfile().clear();</code></pre><h2 id="h_01HAVQDM5VN01PPTK6B39509QZ">Orientation Tracking</h2><p>Tracking of orientation changes is enabled by default. To stop recording your application's orientation changes, you need to disable it on your init object like:</p><pre class="wysiwyg-code-block"><code class="language-java">config.setTrackOrientationChanges(false);</code></pre><p>You need to add this to all of your activities where you want to track orientation:</p><pre class="wysiwyg-code-block"><code class="language-java">android:configChanges="orientation|screenSize"</code></pre><p>Inside of your manifest, it would look something like this:</p><pre class="wysiwyg-code-block"><code class="language-java xml">&lt;activity
  android:name=".ActivityExample"
  android:label="@string/activity_name"
  android:configChanges="orientation|screenSize"&gt;
&lt;/activity&gt;</code></pre><p>To finish your setup for orientation tracking, you need to provide an application class to the config object via "setApplication." This will automatically catch orientation changes for all activities connected to the given application class.</p><p>Otherwise, you must set up the Android callback to "onConfigurationChanged." In those, you would have to call "Countly.sharedInstance().onConfigurationChanged(newConfig)". You may set it up similarly to this:</p><pre class="wysiwyg-code-block"><code class="language-java java">@Override
public void onConfigurationChanged (Configuration newConfig){
  super.onConfigurationChanged(newConfig);
  Countly.sharedInstance().onConfigurationChanged(newConfig);
}
</code></pre><h1 id="h_01HAVQDM5V6XZVC2VKJ8FAH4RZ">Application Performance Monitoring</h1><p>This SDK provides a few mechanisms for APM. To browse some of the provided functionality, check the returned interface from here:</p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().apm()</code></pre><p>While using APM calls, you have the ability to provide trace keys by which you can track those parameters in your dashboard. Those keys have to abide by the following regex:</p><pre class="wysiwyg-code-block"><code class="language-java">/^[a-zA-Z][a-zA-Z0-9_]*$/</code></pre><p>In short, only Latin letters, numbers, and underscores can be used. The key can not start with an underscore or number. The key also has to be shorter than 32 characters.</p><h2 id="h_01HAVQDM5VX8KPWX1H4C11M7CT">Custom Traces</h2><p>Currently, you can use custom traces to record the duration of application processes. At the end of them, you can also provide any additionally gathered data.</p><p>The trace key uniquely identifies the thing you are tracking and the same name will be shown in the dashboard. The SDK does not support tracking multiple events with the same key.</p><p>To start a custom trace, use:</p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().apm().startTrace(String traceKey);</code></pre><p>To end a custom trace, use:</p><pre class="wysiwyg-code-block"><code class="language-java java">Map&lt;String, Integer&gt; customMetric = new HashMap();
customMetric.put("ABC", 1233);
customMetric.put("C44C", 1337);

Countly.sharedInstance().apm().endTrace(String traceKey, customMetric);</code></pre><p>The provided Map of integer values that will be added to that trace in the dashboard.</p><p>To cancel a started trace without recording it, or to cancel all started traces:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().apm().cancelTrace("Some_trace_key");
Countly.sharedInstance().apm().cancelAllTraces();</code></pre><h2 id="h_01HAVQDM5V1NMVMCGPEC7X9P2A">Network Traces</h2><p>You can use the APM to track your requests.</p><p>Call this just before making your network request:</p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().apm().startNetworkRequest(String networkTraceKey, String uniqueId);</code></pre><p>`NetworkTraceKey` would be a unique identifier of the API endpoint you are targeting. `UniqueId` is an identifier for requests for a specific traceKey. In case you have overlapping network requests, you would have a unique id for each of the requests. `NetworkTraceKey` and `UniqueId` are used as a pair to uniquely identify the request you are making.</p><p>Call this after your network request is done:</p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().apm().endNetworkRequest(String networkTraceKey, String uniqueId, int responseCode, int requestPayloadSize, int responsePayloadSize);</code></pre><p>You would provide the same `NetworkTraceKey` and `UniqueId` as starting the request and then also provided the received response code, sent payload size in bytes, and received payload size in bytes.</p><p>If you measure the request yourself, record the whole network trace with one call, giving the start and end timestamps in milliseconds:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().apm().recordNetworkTrace("api/endpoint.com", 200, 450, 1200, requestStartTimestampMs, requestEndTimestampMs);</code></pre><p>The parameters are the trace key, the response code, the request and response payload sizes in bytes, and the start and end timestamps.</p><h2 id="h_01HAVQDM5V5QDXFR1G3P3926Z3">Automatic Device Traces</h2><p>Currently, the Android SDK provides 3 automatic traces:</p><ul>
<li data-list-item-id="ee4f0ab153a988d7151154bc76655f07b">App start time</li>
<li data-list-item-id="e2f67c904bca8d5a4ac236ead1e0eca78">App time in the background</li>
<li data-list-item-id="e3932b780fcffad1fc81e5836cd4ab51e">App time in foreground</li>
</ul><p>To record app start time you need to implement 2 things.</p><p>First, you must enable this feature in config on init:</p><pre class="wysiwyg-code-block"><code class="language-java">config.apm.enableAppStartTimeTracking()</code></pre><p>Second, you must initialize countly in your apps Application onStart callback.</p><p>If you do this, you will get the correct on start times.</p><p>By default, the app counts as loaded when its first activity starts. If your app finishes loading later, enable the manual trigger and report that moment yourself:</p><pre class="wysiwyg-code-block"><code class="language-java java">config.apm.enableAppStartTimeTracking();
config.apm.enableManualAppLoadedTrigger();

// when your app has finished loading
Countly.sharedInstance().apm().setAppIsLoaded();</code></pre><p>If your app starts before the SDK can measure it, you can give the app start timestamp in milliseconds yourself:</p><pre class="wysiwyg-code-block"><code class="language-java java">config.apm.setAppStartTimestampOverride(appStartTimestampMs);</code></pre><h2 id="h_01HAVQDM5V5NQYRG4BZZ1RKKAY">App Time in Background / Foreground</h2><p>Countly will record the time your users spend in the foreground and background. For this to work, your users need to be given any consent and enable foreground/background tracking. You also need to provide your Application class to your config object with "setApplication" during init. Enable this feature on init:</p><pre class="wysiwyg-code-block"><code class="language-java">config.apm.enableForegroundBackgroundTracking()</code></pre><h1 id="h_01HAVQDM5V1ZB8ECYTH1SPR3Q7">User Consent</h1><p><span style="font-weight: 400;">In an effort to comply with GDPR Countly provides ways to toggle different Countly features on/off depending on the given consent.</span></p><p>More information about GDPR can be found <a href="https://medium.com/countly/countly-the-gdpr-how-worlds-leading-mobile-and-web-analytics-platform-can-help-organizations-5015042fab27">here</a>.</p><h2 id="h_01HAVQDM5V9TH7NQNWADXD7BS6">Setup During Init</h2><p><span style="font-weight: 400;">The requirement for consent is disabled by default. To enable it, you will have to call </span><code><span style="font-weight: 400;">setRequiresConsent</span></code><span style="font-weight: 400;"> with </span><code><span style="font-weight: 400;">true</span></code><span style="font-weight: 400;"> before initializing Countly.</span></p><pre class="wysiwyg-code-block"><code class="language-java">CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.setRequiresConsent(true);
Countly.sharedInstance().init(config);</code></pre><p><span style="font-weight: 400;">By default, no consent is given. That means that if no consent is enabled, Countly will not work and no network requests related to its features will be sent. When the consent status of a feature is changed, that change will be sent to the Countly server.</span><br><span style="font-weight: 400;">With below calls, consents for features will be given while initializing the SDK.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">// give all consents for all features
config.giveAllConsents()

// give consents for the features which specified below
config.setConsentEnabled(String[] featureNames)</code></pre><p><span style="font-weight: 400;">For all features, except </span><code><span style="font-weight: 400;">push</span></code><span style="font-weight: 400;">, consent is not persistent and will have to be set each time before Countly init. Therefore, the storage and persistence of the given consent falls on the SDK integrator.</span></p><p><span style="font-weight: 400;">Consent for features may be given and revoked at any time, but if it is given after Countly init, some features may only work in part.</span></p><p><span style="font-weight: 400;">If consent is removed, but the appropriate function can't be called before the app closes, it should be done upon the next app start, so that any relevant server-side features may be disabled (such as the reverse geo IP for location).</span></p><p><span style="font-weight: 400;">Feature names in the Android SDK are stored as static fields in the class called </span><code><span style="font-weight: 400;">CountlyFeatureNames</span></code><span style="font-weight: 400;">.</span></p><p>The current features are:</p><p>* <code>sessions</code> - tracking when, how often and how long users use your app.</p><p>*<code>events</code> - allow sending events to the server.</p><p>* <code>views</code> - allow the tracking of which views user visits.</p><p>*<code>location</code> - allow the sending of location information.</p><p>* <code>crashes</code> - allow the tracking of crashes, exceptions, and errors.</p><p>*<code>attribution</code> - allow tracking of which campaign did the user come from.</p><p>* <code>users</code> - allow the collecting/providing of user information, including custom properties.</p><p>*<code>push</code> - allow push notifications.</p><p>* <code>starRating</code> - allow their rating and feedback to be sent.</p><p>*<code>apm</code> - allow usage of APM features and collection of APM related. data</p><p>* <code>feedback</code> - allow to show the survey and nps feedback widgets.</p><p>* <code>remoteConfig</code> - allow to download remote config values from your server.</p><p>* <code>content</code> - allow to enter content zone to receive contents from the server.</p><p>* <code>metrics</code> - allow to send manual metrics data</p><h2 id="h_01HAVQDM5VH4GZ0YG1S0G6XWGZ">Changing Consent</h2><p><span style="font-weight: 400;">There are 4 ways of changing feature consent:</span></p><ul><li data-list-item-id="e69bb47983bf04d3e9d485d60bcddcd97">
<code><span style="font-weight: 400;">giveConsentAll</span></code><span style="font-weight: 400;">/</span><code><span style="font-weight: 400;">removeConsentAll</span></code><br> </li></ul><pre class="wysiwyg-code-block"><code class="language-java java">// give consent for all features
Countly.sharedInstance().consent().giveConsentAll()

// remove consent for all features
Countly.sharedInstance().consent().removeConsentAll()</code></pre><ul><li data-list-item-id="e3999cc2a23e3c6354c32d3419775bc80">
<code><span style="font-weight: 400;">giveConsent</span></code><span style="font-weight: 400;">/</span><code><span style="font-weight: 400;">removeConsent</span></code><span style="font-weight: 400;"> - gives or removes consent to a specific feature.</span><span style="font-weight: 400;"></span>
</li></ul><pre class="wysiwyg-code-block"><code class="language-java java">// give consent to "sessions" feature
Countly.sharedInstance().consent().giveConsent(new String[]{Countly.CountlyFeatureNames.sessions});

// remove consent from "sessions" feature
Countly.sharedInstance().consent().removeConsent(new String[]{Countly.CountlyFeatureNames.sessions});</code></pre><ul><li data-list-item-id="e74a40d339f960974ead92cbb9c354dcd">
<code>setConsent</code> - set consent to a specific (true/false) value</li></ul><pre class="wysiwyg-code-block"><code class="language-java java">// give consent to "sessions" feature
Countly.sharedInstance().consent().setConsent(new String[]{Countly.CountlyFeatureNames.sessions}, true);

// remove consent from "sessions" feature
Countly.sharedInstance().consent().setConsent(new String[]{Countly.CountlyFeatureNames.sessions}, false);</code></pre><ul><li data-list-item-id="ecacb1cfe95ef4191d6b0085f42368bea">
<code>setConsentFeatureGroup</code> - set consent for a feature group to a specific (true/false) value</li></ul><pre class="wysiwyg-code-block"><code class="language-java java">// prepare features that should be added to the group
// features groups need to be created before setting consent for them, see below
String[] groupFeatures = new String[]{ Countly.CountlyFeatureNames.sessions, Countly.CountlyFeatureNames.location };

String groupName = "featureGroup1";

// give consent to "sessions" and "location" feature with a single consent group call
Countly.sharedInstance().consent().setConsentFeatureGroup(groupName, true);

// remove consent from "sessions" and "location" feature with a single consent group call
Countly.sharedInstance().consent().setConsentFeatureGroup(groupName, false);</code></pre><p>To check whether a feature has consent:</p><pre class="wysiwyg-code-block"><code class="language-java java">boolean eventsAllowed = Countly.sharedInstance().consent().getConsent(Countly.CountlyFeatureNames.events);</code></pre><p>To print the consent state of every feature to the SDK log, for example while debugging (logging must be enabled):</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().consent().checkAllConsent();</code></pre><h2 id="h_01HAVQDM5VJQQ6HG65RTFF30V5">Feature Groups</h2><p><span style="font-weight: 400;">Features may be put into groups. By doing this, you may give/remove consent to multiple features in the same call. They may be created using </span><code><span style="font-weight: 400;">createFeatureGroup</span></code><span style="font-weight: 400;">. Those groups are not persistent and must be created on every restart.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">// prepare features that should be added to the group
String[] groupFeatures = new String[]{ Countly.CountlyFeatureNames.sessions, Countly.CountlyFeatureNames.location };

// create the feature group
Countly.sharedInstance().consent().createFeatureGroup("groupName", groupFeatures);</code></pre><h1 id="h_01HAVQDM5VQ3PVAC0AHJ116BCQ">Security and Privacy</h1><h2 id="h_01HAVQDM5V4JB48BB1H8JQQKT2">Parameter Tamper Protection</h2><p><span style="font-weight: 400;">You may set the optional </span><code><span style="font-weight: 400;">salt</span></code><span style="font-weight: 400;"> to be used for calculating the checksum of requested data which will be sent with each request, using the </span><code><span style="font-weight: 400;">&amp;checksum</span></code><span style="font-weight: 400;"> field. You will need to set exactly the same </span><code><span style="font-weight: 400;">salt</span></code><span style="font-weight: 400;"> on the Countly server. If the </span><code><span style="font-weight: 400;">salt</span></code><span style="font-weight: 400;"> on the Countly server is set, all requests would be checked for the validity of the </span><code><span style="font-weight: 400;">&amp;checksum</span></code><span style="font-weight: 400;"> field before being processed.</span></p><pre class="wysiwyg-code-block"><code class="language-java">CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.setParameterTamperingProtectionSalt("salt");
Countly.sharedInstance().init(config);</code></pre><h2 id="h_01HAVQDM5VSW75AMVE99287SBX">SSL Certificate Pinning</h2><p>Public key and certificate pinning are techniques that improve communication security by eliminating the threat of <a href="https://en.wikipedia.org/wiki/Man-in-the-middle_attack">man-in-the-middle attack (MiM)</a> in SSL connections. </p><p>When you supply a list of acceptable SSL certificates to Countly SDK with either <code>countlyConfig.enablePublicKeyPinning()</code> or <code>countlyConfig.enableCertificatePinning()</code>, it will ensure that connection is made with one of the public keys specified or one of the certificates specified respectively. Using whole certificate pinning is somewhat safer, but using public key pinning is preferred since certificates can be rotated and do expire while public keys don't (assuming you don't change your CA).</p><p>Pinning is done during init through the CountlyConfig object.</p><p>For more information on how to acquire the public key or the certificate, have a look <a href="https://support.countly.com/hc/en-us/articles/9290669873305#h_01HDNHXZ2Y30VG0D1TKCYPHJXT" target="_blank" rel="noopener noreferrer">here</a>.</p><p>Here is an example of public key pinning for a example server.</p><pre class="wysiwyg-code-block"><code class="language-java java">//sample certificate for the countly try server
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

CountlyConfig countlyConfig = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
countlyConfig.enablePublicKeyPinning(certificates);
Countly.sharedInstance().init(countlyConfig);</code></pre><p>In case you get a <code>CertificateException</code> with <code>"Public keys didn't pass checks"</code> that means the certificate or public key for the reached server did not match to any one of the provided ones. Usually, it means that your provided certificate is wrong.</p><p>In case you still have issues, have a look <a href="https://support.countly.com/hc/en-us/articles/9290669873305#h_01HDNJK8PAE5GEQWRFDS4KD6S6" target="_blank" rel="noopener noreferrer">here</a>.</p><h2 id="h_01KG2615SSLFACTORY0000001">Custom SSL Socket Factory</h2><p>If your app must route the SDK's traffic through your own TLS provider, for example a FIPS 140-3 validated cryptographic module, or must enforce a specific TLS protocol version or cipher suite, you can provide your own <code>SSLSocketFactory</code> during initialization. The SDK then uses it for all of its HTTPS requests, which covers session, event, remote config, feedback, rating, content availability, health check, and preflight requests.</p><pre class="wysiwyg-code-block"><code class="language-java java">SSLSocketFactory sslSocketFactory = myTlsProvider.createSocketFactory();

CountlyConfig countlyConfig = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
countlyConfig.setCustomSSLSocketFactory(sslSocketFactory);
Countly.sharedInstance().init(countlyConfig);</code></pre><p>Protocol and cipher suite restrictions must be applied inside the factory you supply, for example by wrapping it and calling <code>setEnabledProtocols</code> and <code>setEnabledCipherSuites</code> on every socket it creates, or through <code>SSLParameters</code>. The SDK applies the factory as it is. Passing a null value leaves the default behavior unchanged.</p><p>The following limits apply:</p><ul>
<li data-list-item-id="ecca8b5e70b76494d1f8d45fc5eec5c82">The factory is used only for <code>https://</code> server URLs. It has no effect on a plain <code>http://</code> server URL.</li>
<li data-list-item-id="e53b30a4c6da55bfd1fcdee4a6b98a602">It takes precedence over public key and certificate pinning. When you provide both, the SDK uses your factory and does not apply its built-in pinning trust manager, so add pinning to your own factory if you need it.</li>
<li data-list-item-id="ef54b74b5be32a13c594b4e885b5b715f">It does not cover the WebView that renders content, Feedback Widgets, and rating widgets, because the Android WebView uses its own network stack. It also does not cover push notification image downloads.</li>
</ul><h2 id="h_01KFSECUIINTENT00000000WV">UI and Intent Security</h2><p>The SDK opens links and shows WebView-based UI for several features. The following configuration options let you harden and, where needed, disable this behavior. Each option is documented in full in its feature section:</p><ul>
<li data-list-item-id="ec2e52eac97d64bc0f6f350f1567608ec">
<strong>Additional push intent redirection checks</strong> - enable <code>CountlyConfigPush.enableAdditionalIntentRedirectionChecks()</code> so a notification action is only dispatched when the intent's target package and class are allow-listed. See <a href="#h_01KFSECREDIR0000000000INTR">Additional Intent Redirection checks</a>.</li>
<li data-list-item-id="ee0371224013f4e1b5e02a2a66241f4fd">
<strong>Allowed intent schemes</strong> - restrict which URI schemes links may open through <code>ACTION_VIEW</code>. Available for push notifications (<a href="#h_01KFSECREDIR0000000000INTR">Push Notifications</a>, <code>CountlyConfigPush.setAllowedIntentSchemes(List)</code>) and for content and Feedback Widget overlays (<a href="#h_01KF15HEE4AV65R6X1HN3C4579">Content Deep Links</a>, <code>content.setAllowedIntentSchemes(List)</code>). When left empty, any scheme except the known-dangerous ones ("file", "content", "javascript", "jar") is allowed.</li>
<li data-list-item-id="e4efbd2d398a7bf1772b309be7b4add0b">
<strong>Disabling WebView-based UI</strong> - call <code>config.disableWebView()</code> to stop the SDK from ever creating or showing a WebView, covering the Content overlay, Feedback Widgets, and the rating popup. See <a href="#h_01KFN2T2137ZATTMJZ7VPBSEZ7">Display Options</a>.</li>
<li data-list-item-id="e18fc316e51ab686b0e3f8ddbb270115d">
<strong>Disabling console logging in production</strong> - call <code>config.disableSDKLoggingInProduction()</code> to keep the SDK's logcat output disabled in non-debuggable builds, even when logging is enabled. See <a href="#h_01HAVQDM5S6PHPV8SAQ32HDXXT">SDK Logging</a>.</li>
<li data-list-item-id="ed0e683e61fe0244eeb88377b7bd1de47">
<strong>Handling content links in your app</strong> - provide <code>content.setContentUrlHandler(ContentUrlHandler)</code> so your app routes links opened from the content and Feedback Widget web view instead of the SDK handing them to an <code>ACTION_VIEW</code> intent. See <a href="#h_01KG2615CONTENTURLHDLR0001">Handling Links in Your App</a>.</li>
</ul><h3 id="h_01KG2615RECOMMENDEDSEC001">Recommended Security Settings</h3><p>If you want the recommended hardening without setting each option by hand, you can apply it in a single call. On the main config object, this disables all WebView-based UI and keeps console logging off in production, non-debuggable builds:</p><pre class="wysiwyg-code-block"><code class="language-java java">countlyConfig.enableRecommendedSecuritySettings();</code></pre><p>Use this only when your app does not use the SDK's Content, Feedback Widget, or rating widget UI, because the call disables that UI. If your app does use it, set the individual options you need instead.</p><p>Push notifications have their own call, which enables the additional intent redirection checks and allow-lists the activity classes your notifications may open:</p><pre class="wysiwyg-code-block"><code class="language-java java">List&lt;String&gt; allowedClassNames = new ArrayList&lt;&gt;();
allowedClassNames.add("ly.count.android.demo.MainActivity");

CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this)
  .enableRecommendedSecuritySettings(allowedClassNames);
CountlyPush.init(countlyConfigPush);</code></pre><div class="callout callout--warning"><p>Provide every activity your notifications may open, using fully qualified class names. When the list is empty, every matching notification click is rejected.</p></div><h2 id="h_01HAVQDM5WB4SK90KZYJE329MK">Using Proguard</h2><p>The Countly Android SDK does not require specific proguard exclusions and can be fully obfuscated.</p><p>If you are using the Huawei Push Kit for Push Notifications, make sure to add these recommended proguard rules</p><pre class="wysiwyg-code-block"><code class="language-java java">-ignorewarnings
-keepattributes *Annotation*
-keepattributes Exceptions
-keepattributes InnerClasses
-keepattributes Signature
-keepattributes SourceFile,LineNumberTable
-keep class com.huawei.hianalytics.**{*;}
-keep class com.huawei.updatesdk.**{*;}
-keep class com.huawei.hms.**{*;}</code></pre><p>For the most up-to-date Huawei Push Kit proguard rules recommendations, have a look <a href="https://developer.huawei.com/consumer/en/doc/HMSCore-Guides/android-config-obfuscation-scripts-0000001050176973">here</a>.</p><p>More info about proguard, obfuscation, and code shrinking can be found <a href="https://developer.android.com/studio/build/shrink-code#keep-code" target="_blank" rel="noopener noreferrer">here</a>.</p><h1 id="h_01HAVQDM5WSC106V395S088B7G">Other Features and Notes</h1><h2 id="h_01HAVQDM5W7FF117WDF6NGFV5K">SDK Config Parameters Explained</h2><p>These are the methods that lets you set values in your Countly config object:</p><ul>
<li data-list-item-id="ef56bebcf5283192d1e1a7007318dda1e">
<strong>setContext(Context context)</strong> - Mandatory. Sets Android context.</li>
<li data-list-item-id="e48e6ebce353c07e482c9486fb8f0b1c1">
<strong>setServerURL(String serverURL)</strong> - Mandatory. Sets the URL of the Countly server to submit data to.</li>
<li data-list-item-id="e3b41c6f1142e394b66c974192522668d">
<strong>setAppKey(String appKey)</strong> - Mandatory. Sets the app key for the application being tracked.</li>
<li data-list-item-id="e44ddba596bb3ea5cd4b93bfd6b95f288">
<strong>setDeviceId(String deviceID)</strong> - Sets the unique ID for the device the app is running on. Null means that Countly will use the random UUID generation method.</li>
<li data-list-item-id="e24c6ace07f03ec1ccf040bad36b5031d">
<strong>setStarRatingSessionLimit(int starRatingLimit)</strong> - Sets the limit after how many sessions the automatic star rating dialog is shown.</li>
<li data-list-item-id="ecd6cf98f23754b360a0afd335280bf79">
<strong>setStarRatingCallback(StarRatingCallback starRatingCallback)</strong> - Sets the callback function that will be called from the automatic star rating dialog.</li>
<li data-list-item-id="e734fb8083ae2d5e43489f7a96d162d3e">
<strong>setStarRatingTextTitle(String starRatingTextTitle)</strong> - Sets the title text for the star rating dialogs.</li>
<li data-list-item-id="e3cb0a47d3a73edee3861b7cfdf177e1d">
<strong>setStarRatingTextMessage(String starRatingTextMessage)</strong> - Sets the message text for the star rating dialogs.</li>
<li data-list-item-id="eb20302ee412ef3ce831b1d6e20e3dee0">
<strong>setStarRatingTextDismiss(String starRatingTextDismiss)</strong> - Sets the dismiss button text for the star rating dialogs.</li>
<li data-list-item-id="ee437b34cf20406ef4ea518904e609c21">
<strong>setLoggingEnabled(boolean enabled)</strong> - Enables or disables internal debugging logs.</li>
<li data-list-item-id="e3ccb77c6e6e0ec5236101d83edbc7cb6">
<strong>crashes.enableCrashReporting()</strong> - Enables uncaught crash reporting.</li>
<li data-list-item-id="e738b013e3c02cff625ae1ee18a427d75">
<strong>setGlobalViewSegmentation(Map&lt;String, Object&gt; segmentation)</strong> - Sets the global view segmentation to be added all views.</li>
<li data-list-item-id="edfa6c182691838dd889f376f523cc08a">
<strong>setAutomaticViewTrackingExclusions(Class[] exceptions)</strong> - Sets activities to be excluded from automatic view tracking.</li>
<li data-list-item-id="ec3c3511ecf0fafa72ec7d252a9ca0822">
<strong>addCustomNetworkRequestHeaders(Map&lt;String, String&gt; customHeaderValues)</strong> - Adds custom header key/value pairs to each request.</li>
<li data-list-item-id="e73dcc59b9e68bb54088e89d7097241cd">
<strong>setPushIntentAddMetadata(boolean enable)</strong> - Enables or disables adding metadata to push intents.</li>
<li data-list-item-id="ed84f02ed5225b98025f5b5b662dfd884">
<strong>setRequiresConsent(boolean shouldRequireConsent)</strong> - Set if consent should be required.</li>
<li data-list-item-id="e60af134841579b289c9870ab267ec3b7">
<strong>setConsentEnabled(String[] featureNames)</strong> - Sets which features are enabled in case consent is required.</li>
<li data-list-item-id="edfe182cf76745987da351a3a6d429317">
<strong>setHttpPostForced(boolean isForced)</strong> - Set the override for forcing to use HTTP POST for all connections to the server.</li>
<li data-list-item-id="ef8d53344356d1731ea9fa9090c67c4d1">
<strong>enableTemporaryDeviceIdMode()</strong> - Enable temporary device ID mode.</li>
<li data-list-item-id="ee5274102adc7afbf56eb7b8277f2af8f">
<strong>setParameterTamperingProtectionSalt(String salt)</strong> - Set parameter tampering protection salt.</li>
<li data-list-item-id="eb18db10465015da8f272b01db117b65f">
<strong>setTrackOrientationChanges(boolean shouldTrackOrientation)</strong> - Set track orientation changes.</li>
<li data-list-item-id="e516ac21189e93e849984629268346fd3">
<strong>enablePublicKeyPinning()</strong> - Allows public key pinning by providing a list of SSL certificates.</li>
<li data-list-item-id="e85677937934be3442d23221d47c4a179">
<strong>enableCertificatePinning()</strong> - Allows certificate pinning by providing a list of SSL certificates.</li>
<li data-list-item-id="e05a4e41a71d20e9f04bd74ab9dfc9ca5">
<strong>setShouldIgnoreAppCrawlers()</strong> - Specifies if the Countly SDK should ignore app crawlers.</li>
<li data-list-item-id="e9e2ecdb31e41d634fa84aae3ff07fe32">
<strong>setAppCrawlerNames()</strong> - Specifies the names of app crawlers to be ignored.</li>
<li data-list-item-id="ec25ccad0418e89de873dda52d3233a82">
<strong>setEventQueueSizeToSend()</strong> - Sets the threshold for event grouping.</li>
<li data-list-item-id="e250581b07d1cf4dfc408ad681a4070b3">
<strong>enableManualSessionControl()</strong> - Enables manual session control.</li>
<li data-list-item-id="eda9c0f8eaf1f19b6531a30e46b3d9d01">
<strong>setUpdateSessionTimerDelay(int delay)</strong> - Sets the interval for the automatic session update calls (min value 1 sec, max value 10 min).</li>
<li data-list-item-id="ee63bb85244d25aa8b7c0c36a005901a5">
<strong>setIfStarRatingDialogIsCancellable(boolean isCancellable)</strong> - Sets if the star rating dialog is cancellable.</li>
<li data-list-item-id="ed07d082d598e6ee5551317e3ae1a2f74">
<strong>setIfStarRatingShownAutomatically(boolean isShownAutomatically)</strong> - Sets if the star rating should be shown automatically.</li>
<li data-list-item-id="e782228ac163642dbf946b55fe8fe95fa">
<strong>setStarRatingDisableAskingForEachAppVersion(boolean disableAsking)</strong> - Sets if the star rating is shown only once per app lifetime.</li>
<li data-list-item-id="e251ce85888e162df2eac918d9084ac00">
<strong>setApplication(Application application)</strong> - Sets the link to the application class.</li>
<li data-list-item-id="e016db0856a00e8ad9e4559db4afec373">
<strong>apm.enableAppStartTimeTracking()</strong> - Enables the recording of the app start time.</li>
<li data-list-item-id="e626017c43a578352c0bdd0d1acbf33b5">
<strong>setDisableLocation()</strong> - Disables location tracking.</li>
<li data-list-item-id="ea90a595eb08b5d513678fda071c10cb8">
<strong>setLocation(String country_code, String city, String gpsCoordinates, String ipAddress)</strong> - Sets location parameters.</li>
<li data-list-item-id="e89277be131f61039ce37a38df2b72b04">
<strong>setMetricOverride(Map&lt;String, String&gt; providedMetricOverride)</strong> - Sets the metrics you want to override or additional custom metrics you want to provide. For more information on this, check <a href="#h_01GVJB16Q86TAX1AJ0QZZ5VR9N" target="_self">here</a>.</li>
<li data-list-item-id="e4249dc808f419d1d55ec135815ecfbd2">
<strong>apm.setAppStartTimestampOverride(long appStartTimestampOverride)</strong> - Overrides the app start timestamp.</li>
<li data-list-item-id="e45edd286436711c9c23103704742907e">
<strong>apm.enableManualAppLoadedTrigger()</strong> - Enables manual trigger of the moment when the app has finished loading.</li>
<li data-list-item-id="e99c5d24b90924b0a16fa64ac73fc8d3d">
<strong>apm.enableForegroundBackgroundTracking()</strong> - Enables automatic control of triggers.</li>
<li data-list-item-id="e79ab3705b33316988772881664acb796">
<strong>setLogListener(ModuleLog.LogCallback logCallback)</strong> - Adds a log callback that duplicates all logs done by the SDK.</li>
<li data-list-item-id="ed9a0708b39a23b1f931e9bb80d83b738">
<strong>setMaxRequestQueueSize(int newMaxSize)</strong> - Sets the new maximum size for the request queue.</li>
<li data-list-item-id="edd9f78f87f2bb177317ee49cd9d8e7e5">
<strong>setDirectAttribution(String campaignType, String campaignData)</strong> - Reports direct user attribution.</li>
<li data-list-item-id="e2a8a04dab9bc14ce0ebd8a6569f56f8a">
<strong>setIndirectAttribution(Map&lt;String, String&gt; attributionValues)</strong> - Reports indirect user attribution.</li>
<li data-list-item-id="ed75d7690035d53717e703c1346118ed9">
<strong>disableGradualRequestCleaner()</strong> - When enabled, all overflowing requests are removed at once instead of in batches.</li>
<li data-list-item-id="e82f47a1839fce4347814b192e281ad92">
<strong>setUserProperties(Map&lt;String, Object&gt; userProperties)</strong> - Provides user properties that would be sent as soon as possible.</li>
<li data-list-item-id="e49574bd0f941af3abb47f8234c89c956">
<strong>setUseSerialExecutor(boolean useSerial)</strong> - to select immediate requests' executor type.</li>
<li data-list-item-id="e1a1366550aea9e0513e81944897c1089">
<strong>setWebviewDisplayOption(WebViewDisplayOption)</strong> - to control how Content and Feedback Widgets are displayed.<ul>
<li data-list-item-id="e9ee5014e3b13f3a16bcee86cd495e4b3">
<strong>IMMERSIVE</strong> (default): Full-screen display (except cutouts).</li>
<li data-list-item-id="e6322823c9a1bcff743477943e01cf7bd">
<strong>SAFE_AREA</strong>: Omits status bar, navigation bar and cutouts when displaying WebView.</li>
</ul>
</li>
<li data-list-item-id="e0f1ea6b6f7d11b7bbd4a212343775c33">
<strong>enableExplicitStorageMode()</strong> - If this mode is enabled then the SDK not write the request and event queues to disk until the explicit write signal is given.</li>
<li data-list-item-id="eeeffe9fc01d84ca5b1df20747fcd9c61">
<strong>setRequestTimeoutDuration(int requestTimeoutDuration)</strong> - Set the request's timeout duration in seconds. Mininum is 1 second, default is 30 seconds.</li>
<li data-list-item-id="e6fb370a34f0fdf935497e0d54de51b33">
<strong>disableStoringDefaultPushConsent()</strong> - Disable storing the default push consent on initialization. By default, if consent is required and push consent is not set, the SDK was storing push consent as false on initialization.</li>
<li data-list-item-id="e56e45cb0e12428da9b1cac6c5f47a94f">
<strong>disableViewRestartForManualRecording()</strong> - To disable auto close/restart behavior of manual views on app background/foreground actions.</li>
<li data-list-item-id="e882c069d804c27c81a904cd4ed765556">
<strong>disableSDKLoggingInProduction()</strong> - Keeps the SDK's console (logcat) logging disabled in production (non-debuggable) builds, even when logging is enabled. Does not affect a registered log listener.</li>
<li data-list-item-id="e4afbea448a6e1039ca3e6ca2c916e35d">
<strong>disableWebView()</strong> - Disables all WebView-based UI in the SDK (Content overlay, Feedback Widgets, and the rating popup). WebView UI is enabled by default.</li>
<li data-list-item-id="ef034052488c2452bb622660ace4cc201">
<strong>content.setAllowedIntentSchemes(List&lt;String&gt; allowedIntentSchemes)</strong> - Restricts which URI schemes content and Feedback Widget overlay links may open. Empty (the default) allows any scheme except the known-dangerous ones.</li>
<li data-list-item-id="e999c6d4ae6b67e8b4eacc119bae8c61d">
<strong>setCustomSSLSocketFactory(SSLSocketFactory sslSocketFactory)</strong> - Provides a custom <code>SSLSocketFactory</code> that the SDK uses for all of its HTTPS requests. Takes precedence over public key and certificate pinning. For more information on this, check <a href="#h_01KG2615SSLFACTORY0000001" target="_self">here</a>.</li>
<li data-list-item-id="ebfd9cd3711206586905d0e295570fa7f">
<strong>enableRecommendedSecuritySettings()</strong> - Applies the recommended security hardening in a single call: disables all WebView-based UI and keeps console logging off in production, non-debuggable builds. For more information on this, check <a href="#h_01KG2615RECOMMENDEDSEC001" target="_self">here</a>.</li>
<li data-list-item-id="ee13c933bb271f744dce77e8b39f4ac1f">
<strong>content.setContentUrlHandler(ContentUrlHandler contentUrlHandler)</strong> - Provides a handler that is called when a link is opened from the content or Feedback Widget web view, so your app can route it instead of the SDK opening it. For more information on this, check <a href="#h_01KG2615CONTENTURLHDLR0001" target="_self">here</a>.</li>
<li>
<strong>enableClearStoredDeviceId()</strong> - Clears the device ID stored by a previous run during initialization, so the SDK uses the device ID given in the config or generates a new one. Meant for development and testing. For more information on this, check <a href="#h_01CLEARDEVICEID00001" target="_self">here</a>.</li>
<li>
<strong>disableHealthCheck()</strong> - Disables the health check request that the SDK sends once per initialization. For more information on this, check <a href="#h_01HEALTHCHECK000001" target="_self">here</a>.</li>
<li>
<strong>setMetricProvider(MetricProvider metricProvider)</strong> - Provides your own values for individual device metrics. For more information on this, check <a href="#h_01GVJB16Q86TAX1AJ0QZZ5VR9N" target="_self">here</a>.</li>
<li>
<strong>enableRequestCompression()</strong> - Sends request bodies gzip-compressed to servers that accept them. For more information on this, see Request Compression.</li>
<li>
<strong>content.disableAutoContentTriggers()</strong> - Stops the SDK from asking for the content of a journey or a campaign right after the action that starts it. For more information on this, see Content Triggers.</li>
</ul><h2 id="h_01HND059CTVC4QBVMB6P4CSVE7">Example Integrations</h2><p><a href="https://github.com/Countly/countly-sdk-android/tree/master/app">app</a> module is an example integration that is written in Java. It covers most of the functionalities.</p><p><a href="https://github.com/Countly/countly-sdk-android/tree/master/app-kotlin">app-kotlin</a> module is an example integration that is written in Kotlin.</p><p><a href="https://github.com/Countly/countly-sdk-android/tree/master/app-native">app-native</a> module is an example demonstration of native crash reporting in Java.</p><h2 id="h_01HAVQDM5WJGFZ1DHDZR246KHR">Setting Event Queue Threshold</h2><p>Events get grouped together and are sent either every minute or after the unsent event count reaches a threshold. By default it is 10. If you would like to change this, call:</p><pre class="wysiwyg-code-block"><code class="language-java">config.setEventQueueSizeToSend(6);</code></pre><h2 id="h_01HAVQDM5WA5VVGKQ621NGQBM5">Setting Maximum Request Queue Size</h2><p>When you initialize Countly, you can specify a value for the setMaxRequestQueueSize flag. This flag limits the number of requests that can be stored in the request queue when the Countly server is unavailable or experiencing connection problems.</p><p>If the server is down, requests sent to it will be queued on the device. If the number of queued requests becomes excessive, it can cause problems with delivering the requests to the server, and can also take up valuable storage space on the device. To prevent this from happening, the setMaxRequestQueueSize flag limits the number of requests that can be stored in the queue.</p><p>If the number of requests in the queue reaches the setMaxRequestQueueSize limit, the oldest requests in the queue will be dropped, and the newest requests will take their place. This ensures that the queue doesn't become too large, and that the most recent requests are prioritized for delivery.</p><p>If you do not specify a value for the setMaxRequestQueueSize flag, the default setting of 1,000 will be used.</p><pre class="wysiwyg-code-block"><code class="language-java Java">config.setMaxRequestQueueSize(5000);</code></pre><h2 id="h_01HAVQDM5WN10RWACEV23XM4F1">Checking If the SDK Has Been Initialized</h2><p><span style="font-weight: 400;">In case you would like to check if init has been called, you may use the following function:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().isInitialized();</code></pre><h2 id="h_01HV0RVRH2HFWQD8Z532GC8280">SDK Internal Limits</h2><p>Countly SDKs have internal limits to prevent users from unintentionally sending large amounts of data to the server. If these limits are exceeded, the data will be truncated to keep it within the limit. You can check the exact parameters these limits affect from <a href="https://support.countly.com/hc/en-us/articles/9290669873305#sdk_internal_limits">here</a>.</p><h3 id="h_01HV0RVRH27YXZ19NBQF7MGJFD">Key Length</h3><p>Limits the maximum size of all user set keys (default: 128 chars):</p><pre class="wysiwyg-code-block"><code class="language-java java">CountlyConfig config = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.sdkInternalLimits.setMaxKeyLength(32);</code></pre><h3 id="h_01HV0RXX50GBFP4SPJ2DRMRJV8">Value Size</h3><p>Limits the size of all user-set string segmentation (or their equivalent) values (default: 256 chars):</p><pre class="wysiwyg-code-block"><code class="language-java java">CountlyConfig config = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.sdkInternalLimits.setMaxValueSize(128);</code></pre><h3 id="h_01PICTURELIMIT000001">Picture URL Length</h3><p>Limits the size of the user profile picture URL or path, which the value size limit does not cover because a picture URL is usually longer than other values (default: 4096 chars):</p><pre class="wysiwyg-code-block"><code class="language-java java">CountlyConfig config = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.sdkInternalLimits.setMaxValueSizePicture(2048);</code></pre><h3 id="h_01HV0RY0X9CJCZ0BB3FRZ0AR2H">Segmentation Values</h3><p>Limits the amount of user-set segmentation key-value pairs (default: 100 entries):</p><pre class="wysiwyg-code-block"><code class="language-java java">CountlyConfig config = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.sdkInternalLimits.setMaxSegmentationValues(50);</code></pre><h3 id="h_01HV0SQHSK61930WJX137VX6WV">Breadcrumb Count</h3><p>Limits the amount of user-set breadcrumbs that can be recorded (default: 100 entries, exceeding this deletes the oldest one):</p><pre class="wysiwyg-code-block"><code class="language-java java">CountlyConfig config = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.sdkInternalLimits.setMaxBreadcrumbCount(50);</code></pre><h3 id="h_01HV0SQHSMSX4ATZ7C6VFE7MX2">Stack Trace Lines Per Thread</h3><p>Limits the stack trace lines that would be recorded per thread (default: 30 lines):</p><pre class="wysiwyg-code-block"><code class="language-java java">CountlyConfig config = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.sdkInternalLimits.setMaxStackTraceLinesPerThread(10);</code></pre><h3 id="h_01HV0SQHSMTA47A743PTTGE6M2">Stack Trace Line Length</h3><p>Limits the characters that are allowed per stack trace line (default: 200 chars):</p><pre class="wysiwyg-code-block"><code class="language-java java">CountlyConfig config = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.sdkInternalLimits.setMaxStackTraceLineLength(100);</code></pre><h2 id="h_01HAVQDM5WX9QJWDJ4GM0CCHTB">Attribution</h2><p>This feature is available for the <a href="https://countly.com/enterprise" target="_blank" rel="noopener noreferrer">Countly Enterprise</a>, but currently server side support for this is limited.</p><p><span style="font-weight: 400;">To report install attribution, you would perform the following request:</span></p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().attribution().recordDirectAttribution("countly", "{'cid':'campaign_id', 'cuid':'campaign_user_id'}");</code></pre><p>
    <span style="font-weight: 400;">
      <in the="the" place="place" of="of" campaign_id="campaign_id" you="you" would="would" put="put" your="your" retrieved="retrieved" campaign="campaign" id="ID" and="and" in="in" campaign_user_id="campaign_user_id" user="user"></in>
    </span>
  </p><p><span style="font-weight: 400;">For information on how to get these install attribution values, we recommend looking into </span><a href="https://developer.android.com/reference/com/android/installreferrer/api/InstallReferrerClient" target="_blank" rel="noopener noreferrer"><span style="font-weight: 400;">"InstallReferrerClient".</span></a><span style="font-weight: 400;"></span></p><p><span style="font-weight: 400;">If you would want to record the advertising ID of the user, you would execute the following code with the retrieved value:</span></p><pre class="wysiwyg-code-block"><code class="language-java">Map&lt;String, String&gt; attributionValues = new HashMap&lt;&gt;();
attributionValues.put(AttributionIndirectKey.AdvertisingID, "valid_advertising_id_value");
Countly.sharedInstance().attribution().recordIndirectAttribution(attributionValues);</code></pre><p> </p><h2 id="h_01HAVQDM5W0N9ZJFASS6KMGPD2">Forcing HTTP POST</h2><p>If the data sent to the server is short enough, the SDK will use HTTP GET requests. To override that behavior so that HTTP POST requests are used in all cases, you will need to set "setHttpPostForced" flag as true in your init config.</p><pre class="wysiwyg-code-block"><code class="language-java java">// enable it at your init config
CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
config.setHttpPostForced(true);

// or set it to false
config.setHttpPostForced(false);
</code></pre><p>To check whether HTTP POST is forced:</p><pre class="wysiwyg-code-block"><code class="language-java java">boolean postForced = Countly.sharedInstance().requestQueue().isHttpPostForced();</code></pre><h2>Request Compression</h2><p>From version 26.8.1, the SDK can send request bodies gzip-compressed, so that devices upload less data. Compression is off by default. To turn it on:</p><pre class="wysiwyg-code-block"><code class="language-java java">config.enableRequestCompression();</code></pre><p>The SDK compresses requests only after the SDK behavior settings answer of your server says that the server accepts compressed requests. Countly 27.0.1 and later do. Older servers keep getting plain requests, so you can turn compression on before you upgrade your server. Because the permission comes with the SDK behavior settings, compression needs the settings updates to be on.</p><p>The SDK compresses only the bodies of HTTP POST requests from 1 KB to 1 MB, and only when the compressed body is smaller. It sends requests of 2,048 characters or more and crash reports with HTTP POST, or every request when you force HTTP POST. Requests that upload a profile picture are never compressed.</p><p>If the server, or a proxy in front of it, does not accept a compressed request, the SDK sends plain requests until the next SDK behavior settings answer allows compression again.</p><h2 id="h_01HAVQDM5W8GFBCZ3B8CFT5BHF">Custom HTTP Header Values</h2><p><span style="font-weight: 400;">In case you would like to add custom header key/value pairs to each request sent to the Countly server, you may make the following call:</span></p><pre class="wysiwyg-code-block"><code class="language-java java">HashMap&lt;String, String&gt; customHeaderValues = new HashMap&lt;&gt;();
customHeaderValues.put("foo", "bar");

config.addCustomNetworkRequestHeaders(customHeaderValues);
// or after init
Countly.sharedInstance().requestQueue().addCustomNetworkRequestHeaders(customHeaderValues)</code></pre><p><span style="font-weight: 400;">The provided values will override any previously stored value pairs. In case you would like to erase any previously stored pairs, provide </span><code><span style="font-weight: 400;">null</span></code><span style="font-weight: 400;">.</span></p><p>The SDK copies the headers given in the config during initialization, so later changes to that map are not picked up. To add or override headers after initialization, use <code>requestQueue().addCustomNetworkRequestHeaders</code>. It ignores a <code>null</code> or empty map, and it cannot remove a header.</p><h2 id="h_01GVJB16Q86TAX1AJ0QZZ5VR9N">Custom Metrics</h2><p>During some specific circumstances, like beginning a session or requesting remote config, the SDK is sending device metrics.</p><p>It is possible for you to either override the sent metrics (like the application version for some specific variant) or provide either your own custom metrics. If you are providing your own custom metrics, you would need your own custom plugin server-side which would interpret it appropriately. If there is no plugin to handle those custom values, they will be ignored. You can set these custom metrics while initializing the Countly SDK.</p><pre class="wysiwyg-code-block"><code class="language-java java">//provide custom metric values
CountlyConfig config = ... // configuration related to implementation

Map&lt;String, String&gt; metricOverride = new HashMap&lt;&gt;();
metricOverride.put("SomeKey", "123");
metricOverride.put("_app_version", "custom_version-123");

config.setMetricOverride(metricOverride);</code></pre><p>For more information on the specific metric keys used by Countly, check <a href="https://support.countly.com/hc/en-us/articles/9290669873305#h_01HABT18WWYQ2QYPZY3GHZBA9B" target="_self">here</a>.</p><p>To replace individual device metrics with your own values, provide a custom metric provider. Only the methods you override replace the SDK's values, and a method that returns <code>null</code> falls back to the SDK's own value:</p><pre class="wysiwyg-code-block"><code class="language-java java">config.setMetricProvider(new MetricProvider() {
  @Override
  public String getAppVersion(Context context) {
    return "1.2.3-custom";
  }
});</code></pre><h2 id="h_01HAVQDM5W9DMJ3Y6NXNCCVW0J">Log Listener</h2><p>Android SDK lets you handle its internal logs by allowing you to provide a callback to listen to its log output. This callback must be put inside the Countly config object with the help of the <code>setLogListener()</code> method. This callback should return two parameters: first, the String log message, and second, the log level enum. Using these two pieces of information, you should be able to do anything you see fit with these logs.</p><p>An example usage:</p><pre class="wysiwyg-code-block"><code class="language-java">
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
</code></pre><h2 id="h_01HAVQDM5W40D12YAEZ9SW29KK">Ignoring App Crawlers</h2><p><span style="font-weight: 400;">Sometimes server data might be polluted with app crawlers which are not real users, and you would like to ignore them. Starting from the 17.05 release, it's possible to ignore app crawlers by filtering on the app level. The current version does that, using device names. Internally, the Countly SDK has a list of crawler device names. If a device name matches one from that list, no information is sent to the server.</span></p><p><span style="font-weight: 400;">At the moment, that list has only one entry: "Calypso AppCrawler". In the future we might add more crawler device names if such are reported. If you have encountered a crawler that is not on that list, and you would like to ignore it, you may add it to your SDK list yourself by calling </span><code><span style="font-weight: 400;">addAppCrawlerName</span></code><span style="font-weight: 400;">.</span></p><p><span style="font-weight: 400;">Currently, the SDK ignores crawlers by default. If you would like to change this setting, use </span><code><span style="font-weight: 400;">ifShouldIgnoreCrawlers</span></code><span style="font-weight: 400;">. If you would like to check if the current device was detected as a crawler, use </span><code><span style="font-weight: 400;">isDeviceAppCrawler</span></code><span style="font-weight: 400;">. Detection is done in the init function, meaning you would have to add the crawler names before that and perform the check after.</span></p><pre class="wysiwyg-code-block"><code class="language-java java">CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);

//set that the sdk should ignore app crawlers
config.setShouldIgnoreAppCrawlers(true);

//set that the sdk should not ignore app crawlers
config.setShouldIgnoreAppCrawlers(false);

//add app crawler device names to ignore
config.setAppCrawlerNames(new String[] { "App Crawler" });

//returns true if this device is detected as a app crawler and false otherwise
Countly.sharedInstance().requestQueue().isDeviceAppCrawler();</code></pre><h2 id="h_01HAVQDM5WXRHGD4ETK4THSKXY">Interacting with the Internal Request Queue</h2><p>When recording events or user activities, requests are not always sent to the server immediately. They may be batched together for efficiency or delayed due to lack of network connectivity.</p><p>You can force the SDK to try to send the requests immediately:</p><pre class="wysiwyg-code-block"><code class="language-java">//Doing internally stored requests
Countly.sharedInstance().requestQueue().attemptToSendStoredRequests();</code></pre><p>This approach bypasses the SDK’s internal scheduling mechanisms and initiates an immediate attempt to send all queued requests.</p><p>In certain situations, you may need to delete all stored requests from the queue. This also deletes the recorded events that are not in a request yet, while started timed events are kept. To do so, invoke the following method:</p><pre class="wysiwyg-code-block"><code class="language-java">//Delete all stored requests and recorded events
Countly.sharedInstance().requestQueue().flushQueues();</code></pre><p>In some situations, the app key might change while the request queue still contains requests from the previous application. If that application has been deleted or the server URL has changed, these outdated requests will fail and block the queue from processing further.</p><p>You have two options to resolve this depending on your use case:</p><p>If you have migrated your application or server, overwrite all queued requests with the new app key. This preserves your data by redirecting existing requests to the correct application.</p><p>If you have changed your data model, want to start with a clean state, or do not want data from the old application to be imported, remove all requests that do not match the current app key.</p><pre class="language-java">// Overwrite the app key in all queued requests with the current app key
Countly.sharedInstance().requestQueue().overwriteAppKeys();

// Remove all queued requests that do not match the current app key
Countly.sharedInstance().requestQueue().eraseWrongAppKeyRequests();</pre><h2 id="h_01CHANGEURLAPPKEY001">Changing the Server URL and App Key</h2><p>After initialization, you can move the SDK to another server, or make it report to another app:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().requestQueue().changeServerUrl("https://your.new.server.ly");
Countly.sharedInstance().requestQueue().changeAppKey("NEW_APP_KEY");</code></pre><p>After a server URL change, every request goes to the new server, the queued ones included. A request that is already on its way finishes at the old server. The app key, the salt, and the custom headers stay the same, so the new server must know the app key. An invalid URL is ignored, and so is an "http" URL while certificate or public key pinning is configured.</p><p>Before an app key change, the SDK closes what belongs to the old app: it stops the running views, and it queues the recorded events, the pending user profile changes, and the end of the running session under the old app key. Then it begins a new session for the new app if one was running, and starts the views again. If you use <code>disableViewRestartForManualRecording()</code> without automatic view tracking, the views stay stopped.</p><p>Requests that are still in the queue keep the old app key, including the ones that the change queued to close the old app. <code>overwriteAppKeys()</code> moves all of them to the new app, and <code>eraseWrongAppKeyRequests()</code> drops all of them, as shown above. Call either one only when the old app does not need that data.</p><p>After either change, the SDK sends the push token and, while consent is required, the consent state again. It also fetches the SDK behavior settings from the new destination and, with automatic remote config triggers, downloads remote config again. An app key change clears the stored remote config values first, or marks them as cached when you use <code>enableRemoteConfigValueCaching()</code>. Both changes are kept in memory only: the next initialization uses the server URL and app key in the config.</p><h2 id="h_01JXEZGV0DRSK14XWH9YXWD2K9">Backoff Mechanism</h2><p>The SDK includes a backoff mechanism that temporarily pauses sending requests when the server is slow or unresponsive. This helps reduce server load and avoid unnecessary retries. It’s enabled by default but can be disabled if needed.</p><pre class="wysiwyg-code-block"><code class="language-java class">CountlyConfig config = (new CountlyConfig(appC, COUNTLY_APP_KEY, COUNTLY_SERVER_URL));
config.disableBackoffMechanism();
Countly.sharedInstance().init(config);</code></pre><p>For a detailed explanation of how the backoff mechanism works and when it triggers, see the <a href="https://support.countly.com/hc/en-us/articles/9290669873305#h_05JJ9EJ330VBFVZRZEWZYSZT30" target="_blank" rel="noopener noreferrer">full documentation here</a>.</p><h2 id="h_01HAVQDM5W7W375FCJET7Z57CW">Direct Request</h2><p><span style="font-weight: 400;">This feature allows you to create custom functionality or implement features that the SDK might be lacking at that moment.</span></p><p><span style="font-weight: 400;">This feature should not be used lightly as improper usage can lead to problems.</span></p><p><span style="font-weight: 400;">This exposes a call where you can provide custom key/value pairs with </span><code><span style="font-weight: 400;">Map&lt;String, String&gt;</span></code><span style="font-weight: 400;">. These will be added to a base request created by the SDK. The base parameters will have things like time-related fields, device ID, app key, checksums, etc. These base parameters are protected fields and can't be overridden.</span></p><p><span style="font-weight: 400;">If consent would be required then the SDK will make sure that any consent has been given. The SDK will not perform any additional consent checks. It is up to the developer to make sure that they have the right consent to record the information they are trying to record.</span></p><p><span style="font-weight: 400;">These key/value pairs should be of simple string or stringified JSON. The simplest way to pass a stringified JSON is to create a JSONObject/JSONArray and call the toString() function on it to convert it to a stringified JSON.</span><br> </p><pre class="wysiwyg-code-block"><code class="language-java java">Map&lt;String, String&gt; requestMap = new HashMap&lt;&gt;();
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
Countly.sharedInstance().requestQueue().addDirectRequest(requestMap);</code></pre><h2 id="h_01K5H0538Y22ATZBW4ECSZJZYB">Record Metrics</h2><p>Sends a manual metrics request, allowing users to define and send custom metric data and send metrics when needed.</p><pre class="wysiwyg-code-block"><code class="language-java java">Map&lt;String, String&gt; metricsOverride = new ConcurrentHashMap&lt;String, String&gt;();
metricsOverride.put("_app_version", "5.0");
metricsOverride.put("_os", "CustomOS");

Countly.sharedInstance().requestQueue().recordMetrics(metricsOverride);
// or
Countly.sharedInstance().requestQueue().recordMetrics(null);</code></pre><h3 id="h_01K5H0BQV4GBRVFFN8A0YBMS1H">Consent</h3><p>If consents are enabled, this function is controlled by 'metrics' consent. This consent does not affect any other metrics included in requests sent by the SDK.</p><h2 id="h_01HAVQDM5WCX9V0KET8KJG69WH">Explicit Storage Mode</h2><p>The Explicit Storage Mode is a feature that allows you to control the frequency of writes to your device's storage.</p><p>With this mode enabled, the Countly SDK's request and event queues will be stored only in memory and will not be automatically persisted to storage when changes occur. Instead, the host app must explicitly signal when the queues should be persisted to storage.</p><p>Please note that using this mode increases the risk of data loss and data duplication if persistence synchronization is not implemented correctly.</p><p>To enable Explicit Storage Mode during initialization, use the following configuration option:</p><pre class="wysiwyg-code-block"><code class="language-java">config.enableExplicitStorageMode();</code></pre><p>To write the memory queues to storage, use the following method:</p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().requestQueue().esWriteCachesToPersistence();</code></pre><p>If you want know if any writes were performed, you can also use the following variant. It allows you to set a callback that would inform you if anything was written to storage. If your memory cache state would be the same as your perisent storage state, no writes would be performed.</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().requestQueue().esWriteCachesToPersistence(new ExplicitStorageCallback() {
  @Override public void WriteToStorageFinished(boolean writeWasPerformed) {
    if (writeWasPerformed) {
      Log.d(Countly.TAG, "Memory cache ouf of sync with persistent storage. New state was written to storage.");
    } else {
      Log.d(Countly.TAG, "Memory cache matches persistent storage. No writes were performed.");
    }
  }
});</code></pre><p>Like mentioned before, inpropper usage can lead to data loss or data duplication.</p><p>Data loss can occur when you have recorded new data and there is no or slow connection to your server. If your app would crash or exit before the SDK is able to send that data or before you had the ability to call <code>esWriteCacheToStorage</code> , that information would be lost.</p><p>Data duplication can occur when you have recorded data and have called <code>esWriteCacheToStorage</code> before it is sent to your server. This would then persist the "full" queues to storage. After this point the data would have been successfully sent to your server, but then no call would be made to <code>esWriteCacheToStorage</code> before the app crashes or exits. During the next init of the SDK it would then load the persistent state from storage to memory and try sending those requests. When that would happen, the SDK would attempt to send requests that were already successfully sent to the server.</p><p>We recommend using Explicit Storage Mode only in scenarios where reducing the frequency of writes to storage is critical to the performance of your app. In other scenarios, we recommend using the default storage behavior provided by the Countly SDK.</p><h2 id="h_01HAVQDM5W6FJH42AFSGV7FZ2T">Server Configuration</h2><p>Server Configuration is enabled by default. Changes made on SDK Manager SDK Configuration on your server will affect SDK behavior directly.</p><p>In all cases, the configuration may not be applied during the app’s first run. If this is a security sensitive case for the situations, you can provide the server config to the SDK during initialization.</p><pre class="wysiwyg-code-block"><code class="language-java java">config.setSDKBehaviorSettings("json server config");</code></pre><p>If you want to disable automatic config updates from the server, you can prevent the SDK from making server configuration fetch requests. This is useful if you're trying to reduce network traffic or control request counts.</p><pre class="wysiwyg-code-block"><code class="language-java java">config.disableSDKBehaviorSettingsUpdates();</code></pre><p>Content triggers and request compression also depend on the SDK behavior settings answer, so they do not work while the updates are disabled.</p><p>When a setting is removed in SDK Manager, the SDK goes back to the value that you set with its <code>CountlyConfig</code> call, or to its default. A value given with <code>setSDKBehaviorSettings</code> is not used for this.</p><h3 id="h_01LOGGATHERING000001">Log Gathering</h3><p>The Countly Server can ask the SDK to send its own log lines, for example while you investigate an issue on a device. When it asks, the SDK uploads its log lines, even when logging is disabled in the config. While consent is required, each line waits for the consent of the feature it belongs to, or for both the "events" and the "users" consents when it belongs to no single feature.</p><div class="callout callout--info"><p>Gathered lines can contain whole requests and server replies, including the device ID and recorded data. Until the SDK knows whether the server asks for them, it holds its log lines in memory. Consider this in your privacy disclosures.</p></div><h3 id="h_01CONNECTIONTEST0001">Connection Test</h3><p>The Countly Server can also ask the SDK to run a connection test. The SDK then checks that it can reach every endpoint it uses and reports the results to the server. The report needs no consent and, like every request, carries the device ID.</p><p>Both features are started only by the SDK behavior settings, so neither runs when you disable the server configuration updates.</p><h2 id="h_01HEALTHCHECK000001">Health Check</h2><p>Once per initialization, the SDK sends a health check request to the Countly Server. It reports the SDK's error and warning counts, its log codes, the last failed request's status code and error, the backoff counts, and which SDK features the app uses. With the metrics consent, it also sends the device metrics. While consent is required, the calls of a feature are counted only with that feature's consent. To disable the health check:</p><pre class="wysiwyg-code-block"><code class="language-java java">config.disableHealthCheck();</code></pre><h2 id="h_01J719HZ10E9XGED23ZR74MWTA">Experimental Config</h2><p>The ConfigExperimental interface provides experimental configuration options for enabling advanced features like previous view name recording and visibility tracking. These features are currently in a testing phase and might change in future versions.</p><pre class="wysiwyg-code-block"><code class="language-java java">CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.experimental.enablePreviousNameRecording().enableVisibilityTracking();</code></pre><p>This class allows enabling two experimental features:</p><ul>
<li data-list-item-id="ed5ebfa655d5f89b0fbd5c6eb4246a200">Previous Name Recording</li>
<li data-list-item-id="ebd9e4c2ed378aeb22eefc292962f15ed">Visibility Tracking</li>
</ul><p>When you enable previous name recording, it will add previous view name to the view segmentations (cly_pvn) and previous event name to the event segmentations (cly_pen).</p><pre class="wysiwyg-code-block"><code class="language-java java">countlyConfig.experimental.enablePreviousNameRecording()</code></pre><p>When you enable visibility tracking, it will add a parameter (cly_v) to each recorded event's segmentation about the visibility of the app at the time of its recording.</p><pre class="wysiwyg-code-block"><code class="language-java java">countlyConfig.experimental.enableVisibilityTracking()</code></pre><h2 id="h_01HAVQDM5W9GE8E1C64J6SDFSA">A/B Testing Variant Information</h2><p>You can access all the A/B test variants for your Countly application within your mobile app. This information can be useful while testing your app with different variants. There are four calls you can use for downloading, accessing, and enrolling for your variants.</p><h3 id="h_01HAVQDM5WJ8CE1M91VEM19Q50">Downloading Test Variants</h3><p>You can download a map of all A/B testing parameters (keys) and variants associated with it:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().remoteConfig().testingDownloadVariantInformation(RCVariantCallback completionCallback)</code></pre><p>You can provide an RCVariantCallback (which is optional) to be called when the fetching process ends. Depending on the situation, this would return a RequestResult Enum (Success, NetworkIssue, or Error) as the first parameter and a String error as the second parameter if there was an error ("null" otherwise). A sample usage would be like this:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().remoteConfig().testingDownloadVariantInformation(new RCVariantCallback() {
  @Override
  public void callback(RequestResult result, String error) {
    if (result == RequestResult.Success) {
      // do sth after the success
    } else {
      // do sth after failure
    }
  }
});
</code></pre><h3 id="h_01HAVQDM5W9H55CWDRP16AQD8M">Accessing Fetched Test Variants</h3><p>When test variants are downloaded, they are saved to the memory. If the memory is erased, you must download the variants again. So a common flow is to use the fetched values right after fetching them. To access all fetched values, you can use:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().remoteConfig().testingGetAllVariants()</code></pre><p>This would return a Map&lt;String, String[]&gt; where a test's parameter is associated with all variants under that parameter. The parameter would be the key, and its value would be a String Array of variants. For example:</p><pre class="wysiwyg-code-block"><code class="language-java java">{
  "key_1" : ["variant_1", "variant_2"],
  "key_2" : ["variant_3"]
}
</code></pre><p>Or instead you can get the variants of a specific key:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().remoteConfig().testingGetVariantsForKey(String valueKey)</code></pre><p>This would only return a String Array (String[]) of variants for that specific key. If no variants were present for a key, it would return an empty array. A typical result would look like this:</p><pre class="wysiwyg-code-block"><code class="language-java java">["variant_1", "variant_2"]
</code></pre><h3 id="h_01HAVQDM5WZC2205HT23Z4Y14R">Enrolling For a Variant</h3><p>After fetching A/B testing parameters and variants from your server, next you would like to enroll the user to a specific variant. To do this, you can use the following method:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().remoteConfig().testingEnrollIntoVariant(String keyName, String variantName, RCVariantCallback completionCallback)</code></pre><p>Here the 'valueKey' would be the parameter of your A/B test, and 'variantName' is the variant you have fetched and selected to enroll for. The RCVariantCallback callback function is optional and works the same way as explained above in the Downloading Test Variants section.</p><h3 id="h_01ABEXPERIMENTINFO01">Accessing Experiment Information</h3><p>You can also download the information of all A/B testing experiments, such as their names, descriptions, and variants, and read it after the download finishes:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().remoteConfig().testingDownloadExperimentInformation(new RCVariantCallback() {
  @Override
  public void callback(RequestResult result, String error) {
    if (result == RequestResult.Success) {
      Map&lt;String, ExperimentInformation&gt; experiments = Countly.sharedInstance().remoteConfig().testingGetAllExperimentInfo();
    }
  }
});</code></pre><p>Each <code>ExperimentInformation</code> holds the experiment's ID, name, description, current variant, and variants. Like the calls above, these calls are meant for testing your A/B tests, not for production use.</p><h2 id="h_01HD3ZJYNBDW19BCE6NM12HM7T">Drop Old Requests</h2><p>If you are concerned about your app being used sparsely over a long time frame, old requests inside the request queue might not be important. If, for any reason, you don't want to get data older than a certain timeframe, you can configure the SDK to drop old requests:</p><pre class="wysiwyg-code-block"><code class="language-java java">config.setRequestDropAgeHours(10)</code></pre><p>By using the <code>setRequestDropAgeHours</code> method while configuring the SDK initialization options, you can set a timeframe (in hours) after which the requests would be removed from the request queue. For example, by setting this option to 10, the SDK would ensure that no request older than 10 hours would be sent to the server.</p><h2 id="h_01JCGHKHE44J6TCC0JTYB4HDCR">Extended Device ID Management</h2><p>In case your application authenticates users, you might want to change the ID to the one in your backend after he has logged in. This helps you identify a specific user with a specific ID on a device he logs in, and the same scenario can also be used in cases this user logs in using a different way (e.g another tablet, another mobile phone, or web). In this case, any data stored in your Countly server database associated with the current device ID will be transferred (merged) into user profile with device id you specified in the following method call:</p><div class="callout callout--warning"><p><strong>Performance risk.</strong> Changing device id with server merging results in huge load on server as it is rewriting all the user history. This should be done only once per user.</p></div><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().deviceId().changeWithMerge("new device ID")</code></pre><p>In other circumstances, you might want to track information about another separate user that starts using your app (changing apps account), or your app enters a state where you no longer can verify the identity of the current user (user logs out). In that case, you can change the current device ID to a new one without merging their data. You would call:</p><pre class="wysiwyg-code-block"><code class="language-java java">Countly.sharedInstance().deviceId().changeWithoutMerge("new device ID")</code></pre><p>Doing it this way, will not merge the previously acquired data with the new id.</p><p>Do note that every time you change your deviceId without a merge, it will be interpreted as a new user. Therefore implementing id management in a bad way could inflate the users count by quite a lot.</p><p>The worst would be to not merge device id on login and generate a new random ID on logout. This way, by repeatedly logging in and out one could generate an infinite amount of users.</p><p>So the recommendation is (depending on your apps use case) either to keep the same deviceId even if the user logs out or to have a predetermined deviceId for when the users on the specific device logs out. The first method would not inflate the user count, but not viable for single device, multiple users use case. The second would create a "multi-user" id for every device and possibly slightly inflate the user count.</p><h2 id="h_01KNNX468NXPBXY7ZC72JYT1J7">Setting the Initial Activity for Cross-Platform Frameworks</h2><p>The SDK includes a <code>CountlyInitProvider</code> ContentProvider that automatically registers activity lifecycle callbacks before <code>Application.onCreate()</code> runs. This ensures that the SDK captures the current foreground activity even when initialization happens after the activity has already started. This is a common scenario in cross-platform frameworks such as Flutter and React Native, and in single-activity apps with deferred initialization.</p><p>This is handled automatically and requires no additional setup. The provider is declared in the SDK's <code>AndroidManifest.xml</code> and is merged into your app via manifest merging.</p><p>If you are initializing the SDK from a cross-platform framework wrapper, you can also explicitly provide the current activity during initialization for additional reliability:</p><pre class="wysiwyg-code-block"><code class="language-java">CountlyConfig config = new CountlyConfig(context, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.setApplication(activity.getApplication());
config.setInitialActivity(activity);
Countly.sharedInstance().init(config);</code></pre><p>This ensures that SDK features requiring an activity reference, such as Content overlays and Feedback widgets, can display immediately after initialization without waiting for the next activity lifecycle event.</p><div class="callout callout--info"><p>For standard native Android apps that initialize from <code>Application.onCreate()</code>, calling <code>setInitialActivity</code> is not needed. The <code>CountlyInitProvider</code> handles initial activity tracking automatically.</p></div><div class="callout callout--warning">
<p>If you need to disable the automatic <code>CountlyInitProvider</code>, you can remove it via manifest merger in your app's <code>AndroidManifest.xml</code>:</p>
<pre class="wysiwyg-code-block"><code class="language-xml">&lt;provider
    android:name="ly.count.android.sdk.CountlyInitProvider"
    android:authorities="${applicationId}.countlyInitProvider"
    tools:node="remove" /&gt;</code></pre>
</div><h1 id="h_01HAVQDM5WK09GD0427C636XGW">FAQ</h1><h2 id="h_01HAVQDM5WG0QKAZZWKRMNWTB7">What Information is Collected by the SDK</h2><p>The following description mentions data that is collected by SDK's to perform their functions and implement the required features. Before any of it is sent to the server, it is stored locally. For further information please have a look to the <a href="https://support.countly.com/hc/en-us/articles/9290669873305#h_01HJ5MD0WB97PA9Z04NG2G0AKC">collected informations</a> for all SDKs.</p><h2 id="h_01HAVQDM5W8YY460M5PN3JEGX3">How can I build the Android SDK?</h2><p><span style="font-weight: 400;">If you need to customize our Android SDK to fit your needs, you may find it </span><a href="https://github.com/Countly/countly-sdk-android"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;"> among our Countly Github repositories as an Android Studio project. Modules included in the project are:</span></p><figure class="wysiwyg-table wysiwyg-table-align-left"><table>
<thead><tr>
<th style="text-align: center;">Module Name</th>
<th style="text-align: center;">Description</th>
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
<td>Module needed for <a href="#h_01HAVQDM5TFKEHBN5G8J9VSP37">Native C++ crash reporting</a>
</td>
</tr>
<tr>
<td><code>app-native</code></td>
<td>Sample app to test <code>sdk-native</code>
</td>
</tr>
</tbody>
</table></figure><p><span style="font-weight: 400;">Recently, Android Studio versions have a </span><a href="https://github.com/Countly/countly-sdk-android/issues/96#issuecomment-492327285"><span style="font-weight: 400;">bug</span></a><span style="font-weight: 400;"> which</span><span style="font-weight: 400;"> you may encounter when building your project in Studio. If you see a build error such as </span><code><span style="font-weight: 400;">SIMPLE: Error configuring</span></code><span style="font-weight: 400;">,</span><span style="font-weight: 400;"> please check your text view for the build Gradle output. If you see this error </span><code><span style="font-weight: 400;">CMake was unable to find a build program corresponding to "Ninja". CMAKE_MAKE_PROGRAM is not set</span></code><span style="font-weight: 400;">,</span><span style="font-weight: 400;"> then you need to make </span><code><span style="font-weight: 400;">ninja</span></code><span style="font-weight: 400;"> available in your </span><span style="font-weight: 400;">PATH</span><span style="font-weight: 400;">. If you are using </span><code><span style="font-weight: 400;">cmake</span></code><span style="font-weight: 400;"> embedded in Studio, </span><code><span style="font-weight: 400;">ninja</span></code><span style="font-weight: 400;"> may be found in the </span><code><span style="font-weight: 400;">&lt;sdk_location&gt;/cmake/&lt;cmake_version&gt;/bin</span></code><span style="font-weight: 400;"> directory.</span></p><p><span style="font-weight: 400;">There is a build step for the </span><code><span style="font-weight: 400;">sdk-native</span></code><span style="font-weight: 400;"> module which takes place outside of Studio. You may find the related code and build scripts in </span><code><span style="font-weight: 400;">sdk-native/src/cpp_precompilation</span></code><span style="font-weight: 400;">. We are working on building a breakpad library with an appropriate ndk version to integrate this step into your Studio build. Meanwhile, it seems OK to use the library files in </span><code><span style="font-weight: 400;">sdk-native/src/main/jniLibs/</span></code><span style="font-weight: 400;"> that are externally built.</span></p><h2 id="h_01HAVQDM5WD1VR3JFCV0XVAYC3">Which Operating Systems are Supported?</h2><p>Our Android SDK should be able support Android based operating systems without issues. It should also work without any major issues on devices that don't have Google services, for example, on Huawei devices which have the HarmonyOS operating system.</p><h2 id="h_01HAVQDM5WPQP6759SQ8WNGZK0">Is it Possible to Use Android SDK with Another Crash SDK?</h2><p>It should be fine to use Countly together with another crash SDK. If you would like to track caught exception, you would just pass them to both SDKs. When catching uncaught exceptions with both, there are some uncertainties. Although in Android there can be only one uncaught exception handler, you can save the previous handler and when receiving an uncaught exception, pass it also to the saved one. We can't be certain how other SDKs are implemented or if the OS would give enough time to propagate the exception through all handlers. Therefore, if you want to use Countly with another crash SDK, we advise to initialize Countly as the last one.</p><h2 id="h_01HAVQDM5WNWBZCSDAF2M3DMZ8">How Can I Tell Which Countly Android SDK Version I am Using?</h2><p>The Countly class has a public static string called <code>COUNTLY_SDK_VERSION_STRING</code> that contains the current SDK version. You can access it by calling <code>Countly.COUNTLY_SDK_VERSION_STRING</code>. It would return something similar to "20.11.10".</p>