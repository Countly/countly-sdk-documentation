---
title: "C++"
id: 4416163384857
url: https://support.countly.com/hc/en-us/articles/4416163384857-C
section: "SDK Specs"
edited_at: 2026-10-30T20:43:26Z
---

<p>This documentation is for the Countly CPP SDK version 26.8.X. The SDK source code repository can be found <a href="https://github.com/Countly/countly-sdk-cpp">here</a>.</p><p>Supported Platforms are Windows, GNU/Linux, and Mac OS X.</p><p>To examine the example integrations please have a look <a href="#h_01HPE3P3THK961D2W8ABCA4FCD">here</a>.</p><style>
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
  </style><h1 id="AddingTheSdkToTheProject">Adding the SDK to the Project</h1><p>Countly C++ SDK has been designed to work with very few dependencies in order to run on most platforms. To build this SDK, you need:</p><ul>
<li data-list-item-id="eb6b53af96613dea569f8699a6794e2a5">C++ compiler with C++14 support</li>
<li data-list-item-id="eb13caca6f9a3ff496eacde47b01c8a53">CMake 3.13 or newer</li>
<li data-list-item-id="e5c7e16d9adf8e91df34a25b09b675bac">OpenSSL and its headers (not needed when building with <code>COUNTLY_USE_CUSTOM_SHA256</code>)</li>
<li data-list-item-id="e6b379eb0ebfae9bff51883404f5f5413">libcurl and its headers on Linux and macOS (not needed when building with <code>COUNTLY_USE_CUSTOM_HTTP</code>). On Windows, the SDK uses the system's WinHTTP.</li>
</ul><p>First, clone the repository with its submodules:</p><pre class="wysiwyg-code-block"><code class="language-bash">git clone --recursive https://github.com/Countly/countly-sdk-cpp</code></pre><p>If submodules in your project are empty you can run this command at root of your project:</p><pre class="wysiwyg-code-block"><code class="language-bash">git submodule update --init --recursive</code></pre><p>If you want to use SQLite to store session data persistently, no separate build step is needed anymore: the SDK bundles the official SQLite amalgamation (currently 3.53.4) and compiles it into the library automatically when the <code>COUNTLY_USE_SQLITE</code> option is enabled. This also works on Windows.</p><div class="callout callout--info"><p>Upgrading from an SDK version before 26.8.0? The old <code>vendor/sqlite</code> submodule was removed. After pulling, run <code>git submodule deinit -f vendor/sqlite</code> once in existing clones. Existing database files remain fully compatible.</p></div><p>The cmake build flow is pretty straightforward:</p><pre class="wysiwyg-code-block"><code class="language-bash"># assuming we are on project root again
ccmake -B build . # this will launch a TUI, configure the build as you see fit
cd build
make</code></pre><p>In case you would also need to install the built library, check for more information <a href="#h_01HABV267WA5KC2F54SAK5YC1F" target="_self">here</a>.</p><p>Build with the options <code>COUNTLY_BUILD_TESTS</code> and <code>COUNTLY_BUILD_SAMPLE</code> <strong>ON</strong> to build executables to run the tests and the sample app. Also set <code>COUNTLY_USE_SQLITE</code> <strong>ON</strong> to use SQLite in your project.</p><p>When <code>COUNTLY_USE_SQLITE</code> is <strong>ON</strong>, the bundled SQLite amalgamation is compiled into the library by default. If you prefer linking the platform's SQLite instead (for example, to keep binaries smaller when a system SQLite is already present), additionally set <code>COUNTLY_USE_SYSTEM_SQLITE</code> <strong>ON</strong>. This requires the SQLite development files (e.g. <code>libsqlite3-dev</code>) and CMake 3.14 or newer.</p><pre class="wysiwyg-code-block"><code class="language-bash">cmake -DCOUNTLY_BUILD_SAMPLE=ON -DCOUNTLY_BUILD_TESTS=ON -DCOUNTLY_USE_SQLITE=ON -B build . # or do it interactively with ccmake
cd build
make
./countly-tests   # run unit tests
./countly-sample  # run sample app</code></pre><p>The SDK also bundles nlohmann/json, which is part of its public API. If your application already uses nlohmann/json, set <code>COUNTLY_USE_SYSTEM_JSON</code> <strong>ON</strong> so that the SDK is built against your copy (version 3.11 or newer, found with CMake's <code>find_package</code>) and both use the same version. If the SDK headers find a nlohmann/json older than 3.11 first on the include path, the build stops with an error that explains this.</p><p>To use the SDK from your own CMake project, add the SDK folder as a subdirectory and link the <code>countly::countly</code> target:</p><pre class="wysiwyg-code-block"><code class="language-plaintext">add_subdirectory(countly-sdk-cpp)
target_link_libraries(your_app PRIVATE countly::countly)</code></pre><p>The SDK can be built as a shared library (the default) or as a static library, by setting <code>BUILD_SHARED_LIBS</code> <strong>OFF</strong>.</p><h1 id="h_01HABV267SJ4AHSPDEWJDD8VPD">SDK Integration</h1><h2 id="h_01HABV267SPS8WYSZ7XR7DXVHS">Minimal Setup</h2><p>Before you can use any functionality, you have to initiate the SDK.</p><p>The shortest way to initiate the SDK is with this code snippet:</p><pre class="wysiwyg-code-block"><code class="language-cpp">cly::Countly&amp; countly = cly::Countly::getInstance();
countly.setDeviceID("test-device-id");
countly.start("YOUR_APP_KEY", "https://try.count.ly", 443, true);</code></pre><p>Here, you have to provide your appKey, and your Countly server URL. Please check <a href="https://support.countly.com/hc/en-us/articles/900000908046-Getting-started-with-SDKs#h_01HABSX9KX44C9SF48WRPQNCP3">here</a> for more information on how to acquire your application key (APP_KEY) and server URL. The server URL may end with a slash; the SDK removes it.</p><p>The third parameter with type<code>int</code> is a virtual port number and it is an optional parameter with a default value of <strong>0 </strong>(expected range is 0 to 65535).<br>The last <code>bool</code> parameter is also optional with the default value of <code>false</code>. When you set this value to <code>true</code> SDK automatically extends the session every 60 seconds.</p><div class="callout callout--info"><p>If you are in doubt about the correctness of your Countly SDK integration, you can learn more about methods to verify it from <a href="https://support.countly.com/hc/en-us/articles/21273428876700" target="_blank" rel="noopener noreferrer">here</a>.</p></div><h2 id="h_01HABV267SDXWCVYFV9RFGC08K">SDK Data Storage</h2><p>In its unconfigured state, the SDK stores everything in memory.</p><p>There is an alternative SDK configuration option where the SDK saves data persistently with SQLite. In that case you would provide a path and filename where the database would be located. If no path is set, or the database cannot be opened, the SDK logs this and keeps the data in memory. More information on that can be found <a href="#SettingUpSQLiteStorage">here</a>.</p><h2 id="h_01HABV267TYM01QYT4M4TJSY2J">SDK Notes</h2><p>To access the Countly Global Instance use the following code snippet:</p><pre class="wysiwyg-code-block"><code class="language-cpp">cly::Countly::getInstance()</code></pre><h1 id="multiple-sdk-instances">Multiple SDK Instances</h1><p>Several <code>Countly</code> instances can run in the same process, each with its own app key, server URL, queues, storage, and update thread. <code>getInstance()</code> without a name returns the default instance, and <code>getInstance("")</code> is the same as <code>getInstance()</code>.</p><pre class="wysiwyg-code-block"><code class="language-cpp">cly::Countly&amp; main = cly::Countly::getInstance();
cly::Countly&amp; second = cly::Countly::createInstance("second");
second.setDeviceID("device-id-2");
second.setDatabasePath("second_instance.db"); // each instance that stores data in SQLite needs its own path
second.start("SECOND_APP_KEY", "https://try.count.ly", 443, true);</code></pre><p>The following static methods manage named instances:</p><ul>
<li data-list-item-id="ebddbbc47b455bbec6b3ea13d4e7cca06">
<strong>getInstance(name)</strong> - returns the instance with the given name, creating it if it does not exist.</li>
<li data-list-item-id="e916f7e6005ae125f7a9af5ba6216c5d9">
<strong>createInstance(name)</strong> - creates a named instance and returns it.</li>
<li data-list-item-id="e2d32befc9e6c798014d5b8cd93cd633d">
<strong>findInstance(name)</strong> - returns a pointer to the named instance or <code>nullptr</code>; never creates one.</li>
<li data-list-item-id="e56409496a3a7cba3941b03886bdd1685">
<strong>hasInstance(name)</strong> - returns whether an instance with that name exists.</li>
<li data-list-item-id="e470a24597e70ba5329b2c56a1a8d5003">
<strong>destroyInstance(name)</strong> / <strong>destroyAllInstances()</strong> - destroy instances and release their resources.</li>
<li data-list-item-id="e780a06c3ca6cdbb654d571b86b140ded">
<strong>shutdownNetworking()</strong> - for hosts that load and unload the SDK without exiting the process: shuts down process-wide networking after all instances have been destroyed.</li>
</ul><div class="callout callout--warning"><p>When the SDK is built with SQLite, every instance that stores its data in SQLite must use its own database path. A second instance claiming a path that is already in use logs an error and does not initialize. An instance without a path keeps its data in memory.</p></div><h1 id="h_01HABV267SRYX26E90FHT1N4S3">SDK Logging</h1><p>The first thing you should do while integrating our SDK is to enable logging. If logging is enabled, then our SDK will print out debug messages about its internal state and about encountered problems.</p><p>Set <code>setLogger(logger_function)</code> on the <code>Countly</code> object to enable logging:</p><pre class="wysiwyg-code-block"><code class="language-cpp">void printLog(cly::LogLevel level, const string&amp; msg) {...}
...

void (*logger_function)(cly::LogLevel level, const std::string&amp; message);
logger_function = printLog;
cly::Countly::getInstance().setLogger(logger_function);
</code></pre><p>The <code>LogLevel</code> enum has the following values:</p><ul>
<li data-list-item-id="e2ba5d5a2630357b675a0f1784310a351">
<code>cly::LogLevel::DEBUG</code> - Detailed information for debugging.</li>
<li data-list-item-id="ed9a28febcb284c00054e3439cc5276cd">
<code>cly::LogLevel::INFO</code> - General information about SDK operations.</li>
<li data-list-item-id="ef6ede3dc882bf29d6ce0d2f561c09691">
<code>cly::LogLevel::WARNING</code> - Warnings about potential issues.</li>
<li data-list-item-id="ea930e7f21bf672c94c0d0da57cc1c6e4">
<code>cly::LogLevel::ERROR</code> - Error conditions.</li>
<li data-list-item-id="e7fae05ca9d887ae389fe753a2a033b1d">
<code>cly::LogLevel::FATAL</code> - Critical errors that prevent SDK operation.</li>
</ul><h1 id="h_01HABV267T02RKF3WAAXMPRWKS">Crash Reporting</h1><p>The Countly SDK for C++ can collect <a href="http://resources.count.ly/docs/introduction-to-crash-reporting-and-analytics">Crash Reports</a>, which you may examine and resolve later on the server.</p><p>In the SDK all crash-related functionalities can be browsed from the returned interface on:</p><pre class="wysiwyg-code-block"><code class="language-cpp">countly.crash()</code></pre><h2 id="h_01HABV267THWA65ATEK35S08XQ">Handled Exceptions</h2><p>You might catch an exception or similar error during your app’s runtime. You may also log these handled exceptions to monitor how and when they are happening. To log handled exceptions use the following code snippet:</p><pre class="wysiwyg-code-block"><code class="language-cpp">/*any additional info can be provided as a segmentation*/
std::map&lt;std::string, std::string&gt; segmentation = {
  {"platform", "ubuntu"},
  {"time", "60"},
};

/*should create the crashMetrics map*/
std::map&lt;std::string, std::string&gt; crashMetrics;

/*mandatory values*/
crashMetrics["_os"] = "Android"; /*your OS info*/
crashMetrics["_app_version"] = "1.22";

/*any optional info*/
crashMetrics["_cpu"] = "armv7"; 

countly.crash().recordException("title", "stackTrace", true, crashMetrics, segmentation);</code></pre><p><code>recordException</code> expects the parameters below:</p><ul>
<li data-list-item-id="e0724fd3f077b6d8392a807b4055506af">
<code>title</code> - a string that describes the exception.</li>
<li data-list-item-id="e0901e49ee663d8f02677d94d27cfbae9">
<code>stackTrace</code> - a string that describes the contents of the call stack.</li>
<li data-list-item-id="ea76389c04089ddddb3515a67566ceb0a">
<code>fatal</code> - set true if the error is fatal.</li>
<li data-list-item-id="e556bea4f1f3efe77561ff0afaaf62500">
<code>crashMetrics</code> - key/values contain device information e.g., app version, OS.</li>
<li data-list-item-id="e0d727597da04bad3c561aa3454c13e69">
<code>segments</code> - custom key/values to be reported.</li>
</ul><p><code>crashMetrics</code> is a map that contains the core information about the crash you want to capture and report. If it is not properly formed, your Countly server would not be able to recognize and interpret your crash report and you would not be able to observe the error from your server. There are two mandatory key-value pairs that you need to fill when forming the <code>crashMetrics</code> object. These are _os and_app_version keys. Any other keys are optional, so you can add more key-value pairs to form a detailed crash report from the available options shown below:</p><pre class="wysiwyg-code-block"><code class="language-cpp">std::map&lt;std::string, std::string&gt; crashMetrics;

/*mandatory values*/
crashMetrics["_os"] = "Android"; /*your OS info*/
crashMetrics["_app_version"] = "22.06.1"; /*your app version*/

/*optional values*/
crashMetrics["_os_version"] = "4.1";
crashMetrics["_manufacture"] = "Samsung"; /*may not be provided for ios or be constant, like Apple*/
crashMetrics["_device"] = "Galaxy S4"; /*model for Android, iPhone1,1 etc for iOS*/
crashMetrics["_resolution"] = "1900x1080"; /*screen resolution*/
crashMetrics["_cpu"] = "armv7"; /*type of cpu used on device (for ios will be based on device)*/
crashMetrics["_opengl"] = "2.1"; /*version of open gl supported*/
crashMetrics["_ram_current"] = "1024"; /*in megabytes*/
crashMetrics["_ram_total"] = "4096"; /*in megabytes*/
crashMetrics["_disk_current"] = "3000"; /*in megabytes*/
crashMetrics["_disk_total"] = "10240"; /*in megabytes*/
crashMetrics["_bat"] = "99"; /*battery level from 0 to 100*/
crashMetrics["_orientation"] = "portrait"; /*in which device was held, landscape, portrait, etc*/
crashMetrics["_root"] = "false"; /*true if device is rooted/jailbroken, false or not provided if not*/
crashMetrics["_online"] = "false"; /*true if device is connected to the internet (WiFi or 3G), false or not provided if not connected*/
crashMetrics["_muted"] = "false"; /*true if volume is off, device is in muted state*/
crashMetrics["_background"] = "false"; /*true if app was in background when it crashed*/
crashMetrics["_run"] = "2000"; /*running time since app start in seconds*/</code></pre><h2 id="h_01HABV267T8DQQ2Y43QYDS65D7">Crash Breadcrumbs</h2><p>Throughout your app, you can leave crash breadcrumbs. They are short string logs that would ideally describe the previous steps that were taken in your app before the crash. After a crash happens, they will be sent together with the crash report.</p><p>The following command adds a crash breadcrumb:</p><pre class="wysiwyg-code-block"><code class="language-cpp">countly.crash().addBreadcrumb("breadcrumb");</code></pre><p>The SDK stores a maximum of <strong>100</strong> breadcrumbs by default. When this limit is reached, the oldest breadcrumb is removed before adding a new one.</p><h1 id="h_01HABV267TYQ6567PAZ1D2BE81">Events</h1><p><span style="font-weight: 400;">An </span><a href="http://resources.count.ly/docs/custom-events"><span style="font-weight: 400;">event</span></a><span style="font-weight: 400;"> is any type of action that you can send to a Countly instance, e.g. purchases, changed settings, view enabled, and so on, letting you get valuable information about your application. </span></p><p>There are a couple of values that can be set when recording an event. The main one is the <strong>key</strong> property which would be the identifier/name for that event. For example, in case a user buys an item in your game, you can create an event with the key 'purchase' to inform this action on your Countly server.</p><p>Optionally there are also other properties that you might want to set:</p><ul>
<li data-list-item-id="e03e8b205562d7a14e5b2ac789395f4be">
<strong>count -</strong> a whole numerical value that marks how many times this event has happened. The default value for this is <strong>1</strong>.</li>
<li data-list-item-id="ea2f971a51c468c5da8aa376556687e15">
<strong>sum -</strong> This value would be summed across all events in the dashboard. For example, for in-app purchase events, it can be the sum of purchased items. Its default value is <strong>0</strong>.</li>
<li data-list-item-id="e066306ac375a254e252a44ef77e62a3b">
<strong>duration - </strong>For recording and tracking the duration of events. The default value is <strong>0</strong>.</li>
<li data-list-item-id="ead9b18afa3eb5e433dd9567813b72c66">
<strong>segments - </strong>A value where you can provide custom segmentation for your events to track additional information. It is a key and value map. The accepted data type for the value is <code><span style="font-weight: 400;">std::string</span></code><span style="font-weight: 400;">. </span>
</li>
</ul><h2 id="h_01HABV267TPQ8VSAJMP2P2HNCH">Recording Events</h2><p><span style="font-weight: 400;">Here are some examples below, showing how to record an event for a <strong>purchase</strong> with varying levels of complexity</span><span style="font-weight: 400;">: </span></p><ul>
<li data-list-item-id="e039f53fd37203b03a5e8e8e86f2893a3">Usage 1: Times the <strong>purchase</strong> event occurred.</li>
<li data-list-item-id="e504386749304c69735938d6517f2d38d">Usage 2: Times the <strong>purchase</strong> event occurred + the total amount of those purchases.</li>
<li data-list-item-id="e62b9bde311cb847532a71ddc7f92ed0f">Usage 3: Times the <strong>purchase</strong> event occurred + <span style="font-weight: 400;">origin of the purchase. </span>
</li>
<li data-list-item-id="e2932d908e5655010e46587254b82a1bd">Usage 4: Times the <strong>purchase</strong> event occurred + <span style="font-weight: 400;">the total amount + origin of the purchase. </span>
</li>
<li data-list-item-id="e642e5f9d29d06e7ae18ce0fb0de82058">Usage 5: Times the <strong>purchase</strong> event occurred + <span style="font-weight: 400;">the total amount + origin of the purchase + the total duration of those events. </span>
</li>
</ul><p><strong>1. Event key and count</strong></p><pre class="wysiwyg-code-block"><code class="language-cpp">cly::Countly::getInstance().RecordEvent("purchase", 1);</code></pre><p><strong>2. Event key, count, and sum</strong></p><pre class="wysiwyg-code-block"><code class="language-cpp">cly::Countly::getInstance().RecordEvent("purchase", 1, 0.99);</code></pre><p><strong>3. Event key and count with segmentation(s)</strong></p><pre class="wysiwyg-code-block"><code class="language-cpp">std::map&lt;std::string, std::string&gt; segmentation;
segmentation["country"] = "Germany";

cly::Countly::getInstance().RecordEvent("purchase", segmentation, 1);</code></pre><p><strong>4. Event key, count, and sum with segmentation(s)</strong></p><pre class="wysiwyg-code-block"><code class="language-cpp">std::map&lt;std::string, std::string&gt; segmentation;
segmentation["country"] = "Germany";

cly::Countly::getInstance().RecordEvent("purchase", segmentation, 1, 0.99);</code></pre><p><strong>5. Event key, count, sum, and duration with segmentation(s)</strong></p><pre class="wysiwyg-code-block"><code class="language-cpp">std::map&lt;std::string, std::string&gt; segmentation;
segmentation["country"] = "Germany";

cly::Countly::getInstance().RecordEvent("purchase", segmentation, 1, 0.99, 60.0);</code></pre><p><span style="font-weight: 400;">These are only a few examples of what you can do with Events. You may go beyond those examples and use country, app_version, game_level, time_of_day, or any other segmentation of your choice that will provide you with valuable insights. </span></p><h2 id="h_01HABV267V6N675J40PHGZZ55M">Timed Events</h2><p>It's possible to create timed events by defining a start and a stop moment.</p><pre class="wysiwyg-code-block"><code class="language-cpp">cly::Event event("Some event", 1);

//start some event
event.startTimer();
//wait some time

//end the timer and record event
event.stopTimer();

cly::Countly::getInstance().addEvent(event);</code></pre><p>You may also provide additional information e.g segmentation, count, and sum.</p><pre class="wysiwyg-code-block"><code class="language-cpp">//event with count and sum
cly::Event event("Some event", 1, 0.99);

//add segmentation to event
event.addSegmentation("country", "Germany");

...

cly::Countly::getInstance().addEvent(event);
</code></pre><h2 id="h_01HABV267VFLUSHEVENTS">Flushing Events</h2><p>If you would like to force send all queued events to the server immediately, you can use the <code>flushEvents</code> method. This will block until all events are sent or the timeout is reached.</p><pre class="wysiwyg-code-block"><code class="language-cpp">// Flush with default 30 second timeout
cly::Countly::getInstance().flushEvents();

// Flush with custom timeout
cly::Countly::getInstance().flushEvents(std::chrono::seconds(10));</code></pre><h1 id="h_01HABV267VFHP206YEJ9RMAEDQ">Sessions</h1><h2 id="h_01HABV267V3KME43J82YRC9XRZ">Automatic Sessions</h2><p>By default, the SDK handles the sessions automatically. After calling the <code>start(...)</code> method, the SDK starts the session tracking automatically and extends sessions after every 60 seconds. This value is configurable during and after initialization.<br>Example:</p><pre class="wysiwyg-code-block"><code class="language-cpp">cly::Countly::getInstance().setAutomaticSessionUpdateInterval(10);</code></pre><p>The SDK ends the current session whenever the user exits from the app.</p><h2 id="h_01KFJCNZFY7TY9VNXT0YD8FC9Y">Manual Sessions</h2><p>If you need a custom session logic then you can use manual session methods. First you need to enable manual session control:</p><pre class="wysiwyg-code-block"><code class="language-cpp">cly::Countly::getInstance().enableManualSessionControl();</code></pre><p>It needs to be called before SDK is initialized.</p><p>Afterwards it is up to implementer to set up session logic:</p><ul>
<li data-list-item-id="e279286d7edbebb9fa3a7a63e2b64d1d9">Begin session (Starts a session)</li>
<li data-list-item-id="ed224f872f180d4062a7d5279069260be">Update session duration (By default, you would call this every 60 seconds after beginning a session so that it is not closed server side. If you would want to increase that duration, you would have to increase the "Maximal Session Duration" in your server API configuration)</li>
<li data-list-item-id="e5503834bcea33df84b986c322b9d325c">End session (Ends and updates duration)</li>
</ul><p>You can use below functions to set up your session logic</p><pre class="wysiwyg-code-block"><code class="language-cpp">cly::Countly::getInstance().beginSession();
cly::Countly::getInstance().updateSession();
cly::Countly::getInstance().endSession();</code></pre><h1 id="h_01HABV267VGCPY51JCE4K88RWX">View Tracking</h1><h2 id="h_01HABV267VAEJ8ZGKASQJ600M0">Manual View Recording</h2><p>The Countly C++ SDK supports manual view (screen) tracking, with which, you can report which views a user has visited with the duration of that visit. To report a screen from your app to the Countly server, you can use the following method:</p><pre class="wysiwyg-code-block"><code class="language-cpp">std::string viewID = cly::Countly::getInstance().views().openView("Home Scene");</code></pre><p>While tracking views manually, you may add your custom segmentation to those views like this:</p><pre class="wysiwyg-code-block"><code class="language-cpp">std::map&lt;std::string, std::string&gt; segmentation = {
  {"cats", "123"},
  {"moons", "9.98"},
  {"Moose", "deer"},
};

std::string viewID = cly::Countly::getInstance().views().openView("Home Scene", segmentation);
</code></pre><p>When the screen closes you can report it to the server by using one of the following methods:</p><p><strong>1. Ending a view with a view ID:</strong></p><p>When you start recording a view by calling the <code>openView</code> method, it returns a view ID of type <code>std::string</code>. You can use this ID to close a view.</p><p>For example:</p><pre class="wysiwyg-code-block"><code class="language-cpp">std::string viewID = cly::Countly::getInstance().views().openView("Home Scene");
...
cly::Countly::getInstance().views().closeViewWithID(viewID);</code></pre><p><strong>2. Ending a view with a view name:</strong><br>You may close a view by its name using the following method:</p><pre class="wysiwyg-code-block"><code class="language-cpp">cly::Countly::getInstance().views().closeViewWithName("Home Scene");</code></pre><p>To review the resulting view data, go to the <code>Analytics &gt; Views</code> section in your Countly server. For more information on how to utilize view tracking data to its fullest potential, click <a href="http://resources.count.ly/docs/view-analytics">here</a>.</p><h1 id="h_01HABV267V29T7XAKPEGF4Z9RX">Device ID management</h1><p>A device ID is a unique identifier of your users. You have to specify the device ID yourself. When providing one you should keep in mind that it has to be unique for all users. Some potential sources for such an ID may be the user's username, email, or some other internal ID used within your other systems.</p><p>In the C++ SDK the device ID is not persistent and has to be provided every time you start the SDK:</p><pre class="wysiwyg-code-block"><code class="language-cpp">cly::Countly::getInstance().setDeviceID("UNIQUE_DEVICE_ID");</code></pre><h2 id="h_01HABV267VM3R87G2CHE26ZBND">Changing Device ID</h2><p>In case your application authenticates users, you might want to change the initial device ID of the user to another one in your backend after the user logs in. This helps you identify a specific user with a specific ID on a device the user logs in, and the same scenario can also be used in cases where same user logs in using a different device (e.g another tablet, another mobile phone, or web). If you employ this logic, any data stored in your Countly server database associated with the current device ID will be transferred (merged) into the user profile with the device ID you specified in the following method call:</p><pre class="wysiwyg-code-block"><code class="language-cpp">cly::Countly::getInstance().setDeviceID("new-device-id", true);</code></pre><p>If you integrate this method, there might be times where you might want to track information about another user that starts using your app from the same device (an account change), or your app enters a state where you no longer can verify the identity of the current user (user logs out). In those cases, you can change the current device ID to a new one without merging their data. You would call:</p><pre class="wysiwyg-code-block"><code class="language-cpp">cly::Countly::getInstance().setDeviceID("new-device-id", false);</code></pre><p>Doing it this , will prevent the previous user's data to merge with the new id.</p><p>If the second parameter <code>same_user</code> is set to <code>true</code>, the old device ID on the server will be replaced with the new one, and data associated with the old device ID will be merged automatically.</p><p>Otherwise, if <code>same_user</code> is set to <code>false</code>, the device will be counted as a new device on the server. Before switching, the SDK sends the events and user details that are still waiting for the previous device ID and, unless you use manual sessions, ends its session, so the previous user's data is not sent with the new user's session.</p><h1 id="h_01HABV267VY9R2SNRXE137RNM5">User Location</h1><p>While integrating this SDK into your application, you might want to track your user's location. You could use this information to learn more about your app’s user base. There are 4 fields that can be provided:</p><ul>
<li data-list-item-id="ecd26c3d4437cb000005e8544b5fcdcca">Country code (two-letter ISO standard).</li>
<li data-list-item-id="e1404160625d16a02d4cfcd9414e42fcc">City name (must be set together with the country code).</li>
<li data-list-item-id="edb9527588dcaea652cf42eba5d0aeabe">Latitude and longitude values, separated by a comma e.g. "56.42345,123.45325".</li>
<li data-list-item-id="e3ca227a9b502d141364ff8ad41848d70">Your user’s IP address.</li>
</ul><h2 id="h_01HABV267V9QHY3R2HHGAFXCCC">Setting Location</h2><p>During init, you may set location, and after the SDK initialization, this location info will be sent to the server at the start of the user session.</p><p>Example:</p><pre class="wysiwyg-code-block"><code class="language-cpp">string countryCode = "us";
string city = "Houston";
string latitude = "29.634933"; 
string longitude = "-95.220255"; 
string ipAddress = "192.168.0.1"; 

cly::Countly::getInstance().setLocation(countryCode, city, latitude + "," + longitude, ipAddress);
</code></pre><p>Note that the IP address would only be updated if it's set during the init process.</p><p>When these values are set after the SDK initialization, a separate request will be created to send them to the server. Except for the IP address, because Countly server can process an IP address only when starting a new session.</p><p>If you don't want to set specific fields, you should set them to empty.</p><h1 id="h_01HABV267VNJC6W50CSMZAGN5S">Remote Config</h1><p>Available in the Enterprise Edition, Remote Config allows you to modify how your app functions or looks by requesting key-value pairs from your Countly server. The returned values may be modified based on the user profile. For more details, please see the <a href="https://resources.count.ly/docs/remote-config">Remote Config documentation</a>.</p><h2 id="h_01HABV267VENABLERC">Enabling Remote Config</h2><p>Before using Remote Config, you need to enable it. Call <code>enableRemoteConfig()</code> before starting the SDK:</p><pre class="wysiwyg-code-block"><code class="language-cpp">cly::Countly::getInstance().enableRemoteConfig();
cly::Countly::getInstance().start("YOUR_APP_KEY", "https://try.count.ly", 443, true);</code></pre><h2 id="h_01HABV267VMB05S84GCJZRG6X8">Manual Remote Config</h2><p>To download Remote Config, call <code>updateRemoteConfig()</code>.</p><pre class="wysiwyg-code-block"><code class="language-cpp">cly::Countly::getInstance().updateRemoteConfig();</code></pre><p>If you only want to update specific keys, you can use:</p><pre class="wysiwyg-code-block"><code class="language-cpp">std::string keys[] = {"key1", "key2"};
cly::Countly::getInstance().updateRemoteConfigFor(keys, 2);</code></pre><p>Or if you want to update all keys except specific ones:</p><pre class="wysiwyg-code-block"><code class="language-cpp">std::string excludeKeys[] = {"key1", "key2"};
cly::Countly::getInstance().updateRemoteConfigExcept(excludeKeys, 2);</code></pre><h2 id="h_01HABV267VENMTF2DNKJPPMC9T">Accessing Remote Config Values</h2><p>To access the stored config, call <code>cly::Countly::getInstance().getRemoteConfigValue(const std::string&amp; key)</code>. It will return <code>null</code> if there isn't any config stored.</p><pre class="wysiwyg-code-block"><code class="language-cpp">cly::Countly::getInstance().getRemoteConfigValue("Key");</code></pre><p>It returns a value of the type <code>json</code>.</p><h1 id="h_01HABV267VBEGTN641MTTCYTP2">User profiles</h1><p>For information about User Profiles, review <a href="http://resources.count.ly/docs/user-profiles">this documentation</a>.</p><p>If a property is set as an empty string, it will be deleted from the user on the server side.</p><p>Call these methods after the SDK has started. Each call sends the given values to the server once.</p><h2 id="h_01HABV267VXMCSNAXPXD53Z8FK">Setting Predefined Values</h2><p>The Countly C++ SDK allows you to upload user specific data to your Countly server. You may set the data against predefined keys for a particular user.</p><p>The keys for predefined user data fields are as follows:</p><figure class="wysiwyg-table" style="width: 100%;"><table class="browser-table table--color-header">
<thead><tr>
<th>Key</th>
<th>Type</th>
<th>Description</th>
</tr></thead>
<tbody>
<tr>
<td>name</td>
<td>string</td>
<td>User's full name</td>
</tr>
<tr>
<td>username</td>
<td>string</td>
<td>User's nickname</td>
</tr>
<tr>
<td>email</td>
<td>string</td>
<td>User's email address</td>
</tr>
<tr>
<td>organization</td>
<td>string</td>
<td>User's organization name</td>
</tr>
<tr>
<td>phone</td>
<td>string</td>
<td>User's phone number</td>
</tr>
<tr>
<td>picture</td>
<td>string</td>
<td>URL to avatar or profile picture of the user</td>
</tr>
<tr>
<td>gender</td>
<td>string</td>
<td>User's gender as M for male and F for female</td>
</tr>
<tr>
<td>byear</td>
<td>string</td>
<td>User's year of birth as integer</td>
</tr>
</tbody>
</table></figure><p>The SDK allows you to upload user details using the methods listed below.</p><p>Example:</p><pre class="wysiwyg-code-block"><code class="language-cpp">std::map&lt;std::string, std::string&gt; userdetail = { 
  {"name", "Full name"}, 
  {"username", "username123"},
  {"email", "useremail@email.com"},
  {"phone", "222-222-222"},
  {"picture", "http://webresizer.com/images2/bird1_after.jpg"},
  {"gender", "M"},
  {"byear", "1991"},
  {"organization", "Organization"},
};
cly::Countly::getInstance().setUserDetails(userdetail);
</code></pre><h2 id="h_01HABV267W7SNCDY9FRE5FCJKJ">Setting Custom Values</h2><p>The SDK gives you the flexibility to send only the custom data to Countly servers, even when you don’t want to send other user-related data.</p><p>Example:</p><pre class="wysiwyg-code-block"><code class="language-cpp">std::map&lt;std::string, std::string&gt; userdetail = { 
  {"Height", "5.8"}, 
  {"Mole", "Lower Left Cheek"}
};

cly::Countly::getInstance().setCustomUserDetails(userdetail);
</code></pre><h2 id="h_01HABV267WSJFCCY9BTAJCDVCG">Setting User Picture</h2><p>The SDK allows you to set the user's picture URL along with other details using the methods listed below.</p><p>Example:</p><pre class="wysiwyg-code-block"><code class="language-cpp">std::map&lt;std::string, std::string&gt; userdetail = { 
  {"name", "Full name"}, 
  {"picture", "http://webresizer.com/images2/bird1_after.jpg"},
};

cly::Countly::getInstance().setUserDetails(userdetail);
</code></pre><h1 id="h_01HABV267WHKGYMQE1YP16C606">Security and Privacy</h1><h2 class="anchor-heading" id="parameter-tampering-protection">Parameter Tamper Protection</h2><p>You may set an optional <code>salt</code> to be used for calculating the checksum of requested data which will be sent with each request, using the <code>&amp;checksum</code> field. You will need to set the exact same <code>salt</code> on the Countly server. If the <code>salt</code> on the Countly server is set, all requests would be checked for the validity of the <code>&amp;checksum</code> the field before being processed.</p><pre class="wysiwyg-code-block"><code class="language-cpp">cly::Countly::getInstance().setSalt("salt");</code></pre><p>You can also manually calculate the checksum for request data using:</p><pre class="wysiwyg-code-block"><code class="language-cpp">std::string checksum = cly::Countly::getInstance().calculateChecksum("salt", "request_data");</code></pre><h2 id="software-bill-of-materials">Software Bill of Materials (SBOM)</h2><p>Starting with version 26.8.0, every SDK release on GitHub includes a CycloneDX SBOM (<code>countly-sdk-cpp-&lt;version&gt;.cdx.json</code>) with a signed attestation. Because the SDK is distributed as source and its dependency set varies with CMake options, the SBOM lists every component the SDK can pull in, and each component states which CMake option includes it. See the SECURITY.md file in the repository for details, or generate an SBOM for your own checkout with <code>python3 scripts/generate_sbom.py</code>.</p><h1 id="h_01HABV267WW07MSKNVAY9PE9HT">Other Features and Notes</h1><h2 id="h_01KD50R2E1H4NYNPP7RXYG388W">SDK Config Parameters Explained</h2><p>These are the methods that lets you configure the Countly SDK. They need to be called before SDK is initialized.</p><ul>
<li data-list-item-id="e0615b6ad21813c0e8de4e6803b3f7446">
<strong>disableAutoEventsOnUserProperties()</strong> - Disables sending events on user property calls.</li>
<li data-list-item-id="ed7b349b4ca741550ae7cca5e235472b9">
<strong>setUpdateInterval(size_t milliseconds)</strong> - By default SDK processes request queue and event queue in every 3 seconds. It can be configurable via this method.</li>
<li data-list-item-id="ef4d7a1412820e12b2be23b74ca6df77a">
<strong>alwaysUsePost(bool value)</strong> - Set to send all requests made to the Countly server using HTTP POST. By default it is HTTP GET.</li>
<li data-list-item-id="eb188ea7a83f3f3620b87c01474eda863">
<strong>setMaxRequestQueueSize(unsigned int requestQueueSize)</strong> - Sets the new maximum size for the request queue.</li>
<li data-list-item-id="e5bff6fa53237136b059546989246f5be">
<strong>setHTTPClient(HTTPClientFunction fun)</strong> - It is possible to provide custom HTTP client for the SDK.</li>
<li data-list-item-id="e18711599c7cba3633ba57a7e63096a3b">
<strong>enableImmediateRequestOnStop()</strong> - Enables the use of a condition variable in the update loop, allowing <code>stop()</code> and <code>setUpdateInterval()</code> to take effect immediately instead of waiting for the current sleep interval to expire. Disabled by default.</li>
<li data-list-item-id="ecdf05ef58dd1c9e66f4003f0df9dd5cd">
<strong>setMaxKeyLength / setMaxValueSize / setMaxSegmentationValues / setMaxBreadcrumbCount / setMaxStackTraceLinesPerThread / setMaxStackTraceLineLength</strong> - configure the SDK internal limits, see <a href="#internal-limits" target="_self">Internal Limits</a>.</li>
</ul><h2 id="internal-limits">Internal Limits</h2><p>To keep recorded data sane and consistent, the SDK enforces internal limits across events, views, crashes, and user properties. Keys and values longer than their limit are truncated, and segmentation maps larger than the allowed number of entries keep only that many entries. The defaults below can be overridden by server-side SDK Behavior Settings, or set during init with these methods (they need to be called before the SDK is initialized):</p><ul>
<li data-list-item-id="e440501c9fb111bd7a568bdd5efc0ce8e">
<strong>setMaxKeyLength(unsigned int)</strong> - maximum length of keys and view names. Default: 128.</li>
<li data-list-item-id="e5830656ad473f788431b6ff7166013bd">
<strong>setMaxValueSize(unsigned int)</strong> - maximum size of segmentation and user property values. Default: 256.</li>
<li data-list-item-id="ef53f320cc9535ff466ddd6120209a3a4">
<strong>setMaxSegmentationValues(unsigned int)</strong> - maximum number of segmentation entries per event. Default: 100.</li>
<li data-list-item-id="eb3b813b2bd6f90d022a291b9d8bf60e2">
<strong>setMaxBreadcrumbCount(unsigned int)</strong> - maximum number of stored crash breadcrumbs. Default: 100.</li>
<li data-list-item-id="e38d5f905b6ce5c5faa94f6254ebb15ad">
<strong>setMaxStackTraceLinesPerThread(unsigned int)</strong> - maximum stack trace lines kept per thread. Default: 30.</li>
<li data-list-item-id="e1fa12123dba5b81135b7c49992262b78">
<strong>setMaxStackTraceLineLength(unsigned int)</strong> - maximum length of each stack trace line. Default: 200.</li>
</ul><h2 id="h_01M5H58F98Q8YMG4D8A7XSW8HW">Request Timeouts</h2><p>The SDK's own HTTP client gives up on a request that the server does not answer in time, and tries it again later, so a server that stops answering does not hold back the requests that follow. On Linux and macOS (libcurl), connecting may take up to 10 seconds and the whole request up to 30 seconds. On Windows (WinHTTP), each step of a request, such as resolving the server name, connecting, sending and receiving, may take up to 10 seconds. A custom HTTP client sets its own timeouts.</p><h2 id="h_01HABV267WCUSTOMHTTP">Custom HTTP Client</h2><p>It is possible to provide a custom HTTP client for the SDK. This is useful when you need to handle networking in a specific way for your platform or when you are using the <code>COUNTLY_USE_CUSTOM_HTTP</code> build option.</p><p>Your custom HTTP client function must match the <code>HTTPClientFunction</code> signature and return an <code>HTTPResponse</code> struct:</p><pre class="wysiwyg-code-block"><code class="language-cpp">// HTTPResponse structure
struct HTTPResponse {
  bool success;
  nlohmann::json data;
};

// Custom HTTP client function
cly::HTTPResponse myHTTPClient(bool is_post, const std::string&amp; url, const std::string&amp; data) {
  cly::HTTPResponse response;
  response.success = false;

  // Implement your HTTP logic here
  // 'is_post' indicates whether to use POST or GET
  // 'url' is the full URL to send the request to
  // 'data' is the request payload

  // On success, set response.success = true
  // and parse the server response into response.data

  return response;
}

// Set the custom HTTP client before starting the SDK
cly::Countly::getInstance().setHTTPClient(myHTTPClient);</code></pre><p>The custom HTTP client needs to be set before the SDK is initialized.</p><h2 id="h_01HABV267WSBSBEHAVIOR">SDK Behavior Settings</h2><p>The SDK periodically fetches behavior settings from the server to adjust its internal configuration. If you want to disable these periodic updates, you can call the following method before SDK initialization:</p><pre class="wysiwyg-code-block"><code class="language-cpp">cly::Countly::getInstance().disableSDKBehaviorSettingsUpdates();</code></pre><p>Alternatively, you can provide SDK behavior settings manually in JSON format before SDK initialization:</p><pre class="wysiwyg-code-block"><code class="language-cpp">std::string settings = "{\"your_settings_json\": \"value\"}";
cly::Countly::getInstance().setSDKBehaviorSettings(settings);</code></pre><p>Both methods need to be called before the SDK is initialized.</p><h2 id="h_01KFJG55F98IMMEDIATESTOPONREQ">Immediate Request On Stop</h2><p>By default, the SDK's internal update loop uses a polling-based sleep mechanism. This means that when you call <code>stop()</code> or <code>setUpdateInterval()</code>, the change does not take effect until the current sleep interval expires (default is 3 seconds).</p><p>If you enable <code>enableImmediateRequestOnStop()</code>, the update loop switches to using a condition variable instead of polling. This allows <code>stop()</code> and <code>setUpdateInterval()</code> to wake the update loop immediately, so changes take effect without waiting for the current interval to finish.</p><p>This method must be called before the SDK is initialized:</p><pre class="wysiwyg-code-block"><code class="language-cpp">cly::Countly&amp; countly = cly::Countly::getInstance();
countly.enableImmediateRequestOnStop();
countly.start("YOUR_APP_KEY", "https://try.count.ly", 443, true);</code></pre><p>When this feature is enabled:</p><ul>
<li data-list-item-id="e81e383ded6ba465f1e74e84936a1d1fd">Calling <code>stop()</code> will immediately wake the update loop and shut down the SDK without waiting for the remaining sleep duration.</li>
<li data-list-item-id="eaf7d6c59acd57d056495154e0bff8faf">Calling <code>setUpdateInterval()</code> will immediately wake the update loop so the new interval is applied right away.</li>
</ul><p>This feature is disabled by default. When disabled, the SDK uses the standard sleep-based approach where <code>stop()</code> and <code>setUpdateInterval()</code> wait for the current interval to expire before taking effect.</p><h2 id="h_01KFJG55F98GTCDQP8AQHY784J">Check Queue Sizes</h2><p>SDK exposes some functions to observe queue sizes:</p><pre class="wysiwyg-code-block"><code class="language-cpp">checkEQSize() // returns event queue size
checkRQSize() // returns request queue size</code></pre><h2 id="h_01HPE3P3THK961D2W8ABCA4FCD">Example Integrations</h2><p><a href="https://github.com/Countly/countly-sdk-cpp/blob/master/examples/example_integration.cpp">example_integration.cpp</a> covers basic functionalities.</p><p><a href="https://github.com/Countly/countly-sdk-cpp/tree/staging/examples/qt_demo">qt_demo</a> a Qt6 desktop application for manually testing all features of the Countly C++ SDK, including SDK Behavior Settings (SBS) and a standalone Feedback Widgets flow.</p><h2 id="h_01HABV267W7SSP0J6GP8Z5N6QW">Setting Event Queue Threshold</h2><p>Before or after SDK starts, you can set a threshold for the number of events that the system can record internally (on memory or persistently) before they are all sent to the request queue.<br>Example:</p><pre class="wysiwyg-code-block"><code class="language-cpp">cly::Countly::getInstance().setEventsToRQThreshold(10);</code></pre><p>When the threshold is reached, the SDK batches all the events in the event queue and sends them to the request queue to be sent to the server in a single request. The default value is set to 100, but you can change it to any whole number between 1 to 10000.</p><h2 id="h_01HABV267WGP04RZTZGTJ8D0QF">Setting Request Queue Processing Batch Size</h2><p>Before or after SDK starts, you can set a threshold for the number of requests the request queue can try sending to the server in one go. If this threshold is high and there are an increased number of requests in the queue, it can prevent the application from closing until it sends all requests to the server. To prevent this from happening, the SDK stops this process whenever the threshold is reached (100 by default) and starts again at the next iteration of the update loop.<br>Example:</p><pre class="wysiwyg-code-block"><code class="language-cpp">cly::Countly::getInstance().setMaxRQProcessingBatchSize(10);</code></pre><h2 id="SettingUpSQLiteStorage">Setting Up SQLite Storage</h2><p>In case you need persistent storage, you must build the SDK with the <code>COUNTLY_USE_SQLITE</code> option, as explained <a href="#AddingTheSdkToTheProject">here</a>. The SDK bundles the official SQLite amalgamation (currently 3.53.4) and compiles it in automatically, on all supported platforms including Windows; set <code>COUNTLY_USE_SYSTEM_SQLITE</code> <strong>ON</strong> to link the platform's SQLite instead.</p><p>You would also need to provide a path before initialization where the database file could be stored.</p><pre class="wysiwyg-code-block"><code class="language-cpp">cly::Countly::getInstance().setDatabasePath("databaseFileName.db");</code></pre><p><code>SetPath</code> does the same and still works.</p><p>If no path is set before initialization, the SDK logs a warning and keeps events and requests in memory, where they are lost when the app closes. If the database file cannot be opened, for example because the folder does not exist or is not writable, the SDK logs an error and also keeps the data in memory.</p><p><code>setDatabasePath</code> is also available when the SDK is built without SQLite. In that case, it logs a warning and the path is ignored, so the same application code works with both builds. Your application does not need to define <code>COUNTLY_USE_SQLITE</code> itself.</p><p>Building your SDK with SQLite would enable event and request queues to be stored persistently in your device. SDK would also try to rebuild the database file, repacking it into a minimal amount of disk space (SQLite Vacuum) every initialization.</p><div class="callout callout--warning"><p>When several SDK instances run in one process, each instance that stores data in SQLite must use its own database path.</p></div><h2 id="h_01HWABRGA5S8N9CJHT286D29M8">Custom Metrics</h2><p>User metrics information is sent to the server with every 'begin session' request and when requesting remote config. It's possible to override this information and provide custom metrics. For such cases, the SetMetrics() method can be used before starting the SDK. User metrics that are provided by SetMetrics() method are, _os, _os_version, _device, _resolution, _carrier, and _app_version respectively. For further information about these parameters, please refer to <a href="https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-concepts#h_01HABT18WWYQ2QYPZY3GHZBA9B" target="_blank" rel="noopener noreferrer">here</a>.</p><p>The example usage of SetMetrics() would be like this:</p><pre class="wysiwyg-code-block"><code class="language-cpp">Countly &amp;ct = Countly::getInstance();
// OS, OS version, device, resolution, carrier, app version
ct.SetMetrics("Windows 10", "10.22", "Lenovo", "800x600", "Carrier", "1.0");
ct.start(_appKey, _serverUrl, 443, true);</code></pre><h2 id="h_01HABV267W87SHN2G1EW78J3PZ">Setting Custom SHA-256</h2><p>C++ SDK allows users to set a custom SHA-256 method for calculating the checksum of request data.</p><p>To use the custom SHA-256 feature follow the following steps:</p><p>1. Build the Countly C++ SDK executable with the <code>COUNTLY_USE_CUSTOM_SHA256</code> option.</p><pre class="wysiwyg-code-block"><code class="language-bash">cmake -DCOUNTLY_USE_SQLITE=1 -DCOUNTLY_USE_CUSTOM_SHA256=1 -B build</code></pre><p>2. Set custom SHA-256 method <code>setSha256</code></p><p>For example:</p><pre class="wysiwyg-code-block"><code class="language-cpp">std::string customChecksumCalculator(const std::string&amp; data) {
  ...
  return result;
} 


cly::Countly&amp; countly = cly::Countly::getInstance();

countly.setSalt("salt");
countly.setSha256(customChecksumCalculator);
</code></pre><h2 id="h_01HABV267WA5KC2F54SAK5YC1F">Installing the SDK on the System</h2><p>In some cases your project might need the Countly SDK installed on the system. Build the SDK and run the <code>install</code> target, which copies the library, its headers and its CMake package files to the install directory.</p><p>For example:</p><pre class="wysiwyg-code-block"><code class="language-bash"># configure the SDK build
cmake -DCMAKE_INSTALL_PREFIX:PATH=/usr/local -DBUILD_SHARED_LIBS=OFF -B build .

# build the SDK
cmake --build build

# install the SDK on the system
cmake --build build --target install</code></pre><ul>
<li data-list-item-id="e9987c347ec8bebcd25b347eec647ead6">
<code>CMAKE_INSTALL_PREFIX</code><br>The directory the SDK is installed into. It defaults to <code>/usr/local</code> on Linux and macOS and <code>C:/Program Files</code> on Windows.</li>
<li data-list-item-id="eee98aff00e49c90aebdc1e63810d65d7">
<code>BUILD_SHARED_LIBS</code><br>Builds a shared library when <strong>ON</strong> (the default) and a static library when <strong>OFF</strong>.</li>
</ul><p>A CMake project then finds the installed SDK and links it with:</p><pre class="wysiwyg-code-block"><code class="language-plaintext">find_package(countly CONFIG REQUIRED)
target_link_libraries(your_app PRIVATE countly::countly)</code></pre><p>This brings in the SDK's headers and the libraries it depends on. If the SDK is not installed in a standard location, pass the install directory to your project with <code>-DCMAKE_PREFIX_PATH=&lt;install directory&gt;</code>.</p><p>Projects that do not use CMake and link the static library on Linux or macOS must also link the libraries that the SDK uses:</p><pre class="wysiwyg-code-block"><code class="language-bash">-lcountly -lcurl -lssl -lcrypto -lpthread</code></pre><p>Add <code>-lsqlite3</code> when the SDK was built with <code>COUNTLY_USE_SYSTEM_SQLITE</code>.</p><h1 id="h_01HABV267WSRPGK67E7KS6FQBP">FAQ</h1><h2 id="h_01HABV267WA3ACJG13NB9RBXCQ">What Information is Collected by the SDK</h2><p>There are some data that is collected by SDK to perform their functions and implement the required features. Before any of it is sent to the server, it is stored locally. <a href="https://support.countly.com/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HJ5MD0WB97PA9Z04NG2G0AKC">Here</a> is the collected data for the SDK.</p>