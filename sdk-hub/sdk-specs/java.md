---
title: "Java"
id: 360037813891
url: https://support.countly.com/hc/en-us/articles/360037813891-Java
section: "SDK Specs"
edited_at: 2026-11-03T19:15:52Z
---

<p>This documentation is for the Countly Java SDK version 26.8.X. The SDK source code repository can be found <a href="https://github.com/Countly/countly-sdk-java" target="_blank" rel="noopener noreferrer">here.</a></p><p>The Countly Java SDK minimum supported target version is Java 8.</p><p>To examine the example integrations please have a look <a href="#h_01HNFH7ZFRE3CKRCTZE6EZWM86">here.</a></p><h1 id="h_01HABV0K6BZ251ANK02RZK3Z5H">Adding the SDK to the Project</h1><p>SDK is hosted on MavenCentral, more info can be found <a href="https://search.maven.org/artifact/ly.count.sdk/java" target="_self" rel="undefined">here</a> and <a href="https://search.maven.org/artifact/ly.count.sdk/core" target="_self">here</a>. To add it, you first have to add the MavenCentral repository. For Gradle you would do it something like this:</p><pre class="language-java">buildscript {
  repositories {
    mavenCentral()
  }
}</pre><p>The dependency can be added as:</p><pre class="language-java">dependencies {
  implementation "ly.count.sdk:java:26.8.0"
}</pre><p>Or as:</p><pre class="language-xml">&lt;dependency&gt;
  &lt;groupId&gt;ly.count.sdk&lt;/groupId&gt;
  &lt;artifactId&gt;java&lt;/artifactId&gt;
  &lt;version&gt;26.8.0&lt;/version&gt;
  &lt;type&gt;pom&lt;/type&gt;
&lt;/dependency&gt;</pre><h2 id="h_01K9JAVAUIARTIFACT000001">Adding the JavaFX UI</h2><p>The <code>ly.count.sdk:java</code> artifact contains the whole SDK and does not draw anything. If your application is a JavaFX desktop application and you want the SDK to show <a href="#h_01HAVQDM5VNQE1BKTPNSXMX3BM">Feedback Widgets</a> and <a href="#h_01K9JAVACONTENTZONE00001">Content</a> on screen, also add the separately published <code>ly.count.sdk:java-ui</code> artifact. It pulls the core artifact in as a dependency.</p><pre class="language-java">dependencies {
  implementation "ly.count.sdk:java-ui:26.8.0"
}</pre><p>Or as:</p><pre class="language-xml">&lt;dependency&gt;
  &lt;groupId&gt;ly.count.sdk&lt;/groupId&gt;
  &lt;artifactId&gt;java-ui&lt;/artifactId&gt;
  &lt;version&gt;26.8.0&lt;/version&gt;
&lt;/dependency&gt;</pre><div class="callout callout--info"><p>The core SDK runs on Java 8 and newer. The UI artifact requires Java 17 and JavaFX 20 or newer with the <code>javafx.controls</code> and <code>javafx.web</code> modules, because it needs JavaFX's public API for a transparent web view. A backend service or a console application never needs it.</p></div><h1 id="h_01HABV0K6CDY5FSWH5QBHTT79R">SDK Integration</h1><h2 id="h_01HABV0K6C4H1G71VV85BDXV91">Minimal Setup</h2><p>Before you can use any functionality, you have to initiate the SDK.</p><p>The shortest way to initiate the SDK is with this code snippet:</p><pre class="language-java">File targetFolder = new File("d:\\__COUNTLY\\java_test\\");

Config config = new Config("http://YOUR.SERVER.COM", "YOUR_APP_KEY", targetFolder)
  .setLoggingLevel(Config.LoggingLevel.DEBUG)
  .enableFeatures(Config.Feature.Events, Config.Feature.Sessions, Config.Feature.CrashReporting, Config.Feature.UserProfiles)
  .setDeviceIdStrategy(Config.DeviceIdStrategy.UUID);

Countly.instance().init(config);</pre><p>This code will initiate the SDK in test mode with logging enabled. Here you would also need to provide your application key and server URL. Please check <a href="https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#h_01HABSX9KX44C9SF48WRPQNCP3">here</a> for more information on how to acquire your application key (APP_KEY) and server URL.</p><div class="callout callout--info"><p>If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from <a href="https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#h_01HABSX9KXE6YKVETHDWPP8J3K" target="blank">here</a>.</p></div><h2 id="h_01HABV0K6C4TED33TF2K40S71H">SDK Data Storage</h2><p>Countly SDK stores serialized versions of the following classes: <code>InternalConfig</code>, <code>SessionImpl</code>, <code>EventQueue</code>, <code>RequestImpl</code>, <code>CrashImpl</code>, <code>UserImpl</code> <code>TimedEvents</code>. All those are stored in device memory, in binary form, in separate files with filenames prefixed with <code>[CLY]_</code>.</p><h2 id="h_01HABV0K6CHWK7XBEWV8ZM5SB7">SDK Notes</h2><h3 id="h_01HABV0K6C87QCRAFK9DD0PYT4">Test Mode</h3><p>To ensure correct SDK behavior, please use <code>Config.enableTestMode()</code> when your app is in development and testing. In test mode, Countly SDK raises <code>RuntimeException</code>s whenever is in an inconsistent state. Once you remove <code>Config.enableTestMode()</code> call from your initialization sequence, SDK stops raising any <code>Exception</code>s and switches to logging errors instead (if logging wasn't specifically turned off). Without having test mode on during development you may encounter some important issues with data consistency in production.</p><h1 id="h_01HD19HWGTN49PGHRQ8WPA2RA6">SDK Logging Mode</h1><p>The first thing you should do while integrating our SDK is enable logging. If logging is enabled, the Countly Java SDK will print out debug messages about its internal state and encountered problems. The SDK will print these debug messages to the console.</p><p>Set <code class="language-java">setLoggingLevel</code> on the config object to enable logging:</p><pre class="language-java">File targetFolder = new File("d:\\__COUNTLY\\java_test\\");

Config config = new Config("http://YOUR.SERVER.COM", "YOUR_APP_KEY", targetFolder)
  .setLoggingLevel(Config.LoggingLevel.DEBUG);</pre><p>This logging level would not influence the log listener. That will always receive all the printed logs event if the logging level is "OFF."</p><h2 id="h_01GVR02HH6X27TPH3MS6TE08AT">Log Listener</h2><p>To listen to the SDK's internal logs, you can call <code>setLogListener</code> on the <code>Config</code> Object. If set, SDK will forward its internal logs to this listener regardless of SDK's <code>loggingLevel</code> .</p><pre class="language-java">config.setLogListener((logMessage, logLevel) -&gt; {
  //print log
});</pre><h1 id="h_01HD1AJNNA11E9NMY0K0S5B3XN">Crash Reporting</h1><p>The Countly Java SDK has the ability to collect <a href="https://support.countly.com/hc/en-us/articles/4404213566105" target="_blank" rel="noopener noreferrer">crash reports</a>, which you may examine and resolve later on the server. The SDK can collect unhandled exceptions by default if the consent for crash reporting is given. You can reach all crash-related functionality from the returned interface on:</p><pre class="language-java">Countly.instance().crashes()</pre><h2 id="h_01HG0S0PNJB87NG192K43SP5CS">Automatic Crash Handling</h2><p>Automatic crash handling is enabled by default. To disable it call this method on the config object during initialization:</p><pre class="language-java">config.disableUnhandledCrashReporting();</pre><h2 id="h_01HD1AK4K4M40M1J7W0R50QGQM">Handled Exceptions</h2><p>You might catch an exception or similar error during your app’s runtime. To report them use the following method:</p><pre class="language-java">Countly.instance().crashes().recordHandledException(Throwable t);

// Or you can also add segment to be recorded with the error
Countly.instance().crashes().recordHandledException(Throwable t, Map&lt;String, Object&gt; segment);</pre><p>If you have handled an exception and it turns out to be fatal to your app, you may use this call:</p><pre class="language-java">Countly.instance().crashes().recordUnhandledException(Throwable t);

// Or you can also add segment to be recorded with the error
Countly.instance().crashes().recordUnhandledException(Throwable t, Map&lt;String, Object&gt; segment);</pre><h2 id="h_01HG0S5QWDC5WEQSV0W724XCG4">Crash Breadcrumbs</h2><p>Throughout your app you can leave crash breadcrumbs which would describe previous steps that were taken in your app before the crash. After a crash happens, they will be sent together with the crash report.</p><p>Following command adds crash breadcrumb:</p><pre class="language-java">Countly.instance().crashes().addCrashBreadcrumb(String record);</pre><p>The maximum breadcrumb limit is 100. To change the maximum limit use this method during initialization:</p><pre class="language-java">config.setMaxBreadcrumbCount(int maxBreadcrumbCount);</pre><h1 id="h_01HABV0K6C0FGCV0NJV59ZFJSC">Events</h1><p><a href="https://support.countly.com/hc/en-us/articles/4403721560857" target="_blank" rel="noopener noreferrer">Events</a> in Countly represent some meaningful event user performed in your application within a <code>Session</code>. Please avoid recording everything like all taps or clicks users performed. In case you do, it will be very hard to extract valuable information from generated analytics.</p><p>An <code>Event</code> object contains the following data types:</p><ul>
<li data-list-item-id="ea079dfe45aa159b02d6ff1a943e85159">
<code>name</code>, or event key. Required. A unique string that identifies the event.</li>
<li data-list-item-id="ee63fc3124e60b5ae4358418420127f1f">
<code>count</code> - number of times. Required, 1 by default. Like a number of goods added to the shopping basket.</li>
<li data-list-item-id="e4ed2acd9174d8f0c357a91b9c6261654">
<code>sum</code> - sum of something, amount. Optional. Like a total sum of the basket.</li>
<li data-list-item-id="e754cc75dfca99ff711f4614547fe589a">
<code>dur</code> - duration of the event. Optional. For example how much time users spent checking out.</li>
<li data-list-item-id="e615296b5ae5d029f3d22cf230c3f5ff5">
<code>segmentation</code> - some data associated with the event. Optional. It's a Map&lt;String, Object&gt; which can be filled with arbitrary data like {"category": "Pants", "size": "M"}. The valid data types for segmentation are: "String", "Integer", "Double", "Boolean", "Long" and "Float". All other types will be ignored.</li>
</ul><h2 id="h_01HABV0K6CDJHPP9HBQG26BZYR">Recording Events</h2><p>The standard way of recording events is through your <code>Countly</code> instance's <code>events</code> interface:</p><div><pre class="language-java">Map&lt;String, Object&gt; segmentation = new HashMap&lt;String, Object&gt;();
segmentation.put("Time Spent", 60);
segmentation.put("Retry Attempts", 60);

Countly.instance().events().recordEvent("purchase", segmentation, 2, 19.98, 35);</pre></div><p>The example above results in a new event being recorded in the current session. The event won't be sent to the server right away. Instead, Countly SDK will wait until one of the following happens:</p><ul>
<li data-list-item-id="ef90148b99a97f5d65d04085ef19fff36">
<code>Config.sendUpdateEachSeconds</code> seconds passed since begin or last update request in case of automatic session control.</li>
<li data-list-item-id="e85b12d113b39d559a63ad1f16234d4ce">
<code>Config.eventsBufferSize</code> events have been already recorded and not sent yet.</li>
<li data-list-item-id="edb3e098b12c54b397527fb322d16b9cd">
<code>Session.update()</code> have been called by the developer.</li>
<li data-list-item-id="e25a8d31902519f0770401be356f7edca">
<code>Session.end()</code> have been called by the developer or by Countly SDK in case of automatic session control.</li>
</ul><p>We have provided an example of recording a <strong>purchase</strong> event below. Here is a quick summary of the information with which each usage will provide us:</p><ul>
<li data-list-item-id="e43d05d20ecdda4fca7b6db1dc7455928">Usage 1: how many times the <strong>purchase</strong> event occurred.</li>
<li data-list-item-id="e6a3300623506dd6a181acbc6cc60bae6">Usage 2: how many times the <strong>purchase</strong> event occurred + the total amount of those purchases.</li>
<li data-list-item-id="e0a24ac53080f97aaa47166bb22f56601">Usage 3: how many times the <strong>purchase</strong> event occurred + from which countries and application versions those purchases were made.</li>
<li data-list-item-id="e6c43e92847b3e192e4c7933fe73f1a75">Usage 4: how many times the <strong>purchase</strong> event occurred + the total amount, both of which are also available, segmented into countries and application versions.</li>
<li data-list-item-id="e69726140af35714c090aa131ff5b9525">Usage 5: how many times the <strong>purchase</strong> event occurred + the total amount, both of which are also available, segmented into countries and application versions + the total duration of those events.</li>
</ul><p><strong>1. Event key and count</strong></p><pre class="language-java">Countly.instance().events().recordEvent("purchase", 1);</pre><p><strong>2. Event key, count, and sum</strong></p><pre class="language-java">Countly.instance().events().recordEvent("purchase", 1, 20.3);</pre><p><strong>3. Event key and count with segmentation(s)</strong></p><pre class="language-java">HashMap&lt;String, Object&gt; segmentation = new HashMap&lt;String, Object&gt;();
segmentation.put("country", "Germany");
segmentation.put("app_version", 1.0);

Countly.instance().events().recordEvent("purchase", segmentation, 1);</pre><p><strong>4. Event key, count, and sum with segmentation(s)</strong></p><pre class="language-java">HashMap&lt;String, Object&gt; segmentation = new HashMap&lt;String, Object&gt;();
segmentation.put("country", "Germany");
segmentation.put("app_version", 1.0);

Countly.instance().events().recordEvent("purchase", segmentation, 1, 34.5);
</pre><p><strong>5. Event key, count, sum, and duration with segmentation(s)</strong></p><pre class="language-java">HashMap&lt;String, Object&gt; segmentation = new HashMap&lt;String, Object&gt;();
segmentation.put("country", "Germany");
segmentation.put("app_version", 1.0);

Countly.instance().events().recordEvent("purchase", segmentation, 1, 34.5, 5.3);
</pre><p>Those are only a few examples of what you can do with events. You may extend those examples and use Country, app_version, game_level, time_of_day, and any other segmentation that will provide you with valuable insights.</p><h2 id="h_01HABV0K6CAY109S796CY5P6DZ">Timed Events</h2><p>There is also a special type of <code>Event</code> supported by Countly - timed events. Timed events help you to track long continuous interactions when keeping an <code>Event</code> instance is not very convenient.</p><p>The basic use case for timed events is following:</p><ul><li data-list-item-id="ee56585963de6867d6f4f67e951bfdd24">User starts playing a level "37" of your game, you call <code>Countly.instance().events().startEvent("LevelTime")</code> to start tracking how much time a user spends on this level. Also keep your segmentation values in a map like</li></ul><pre class="language-java">HashMap&lt;String, Object&gt; segmentation = new HashMap&lt;String, Object&gt;();
segmentation.put("level", 37);</pre><ul>
<li data-list-item-id="e4feb86a1cd6caca62fe26a640d9f52a0"><span data-preserver-spaces="true">Then, something happens when the user is at that level; for example, the user buys some coins. Along with the regular "Purchase" event, you decide you want to segment the "LevelTime" event with purchase information. While ending the event, you also pass the sum value as the purchase amount to the function call.</span></li>
<li data-list-item-id="e4ab4ede719c887f1894e4d4f2b3a464b">
<span data-preserver-spaces="true">Once the user stops playing, you need to stop this event and call:</span> <code>Countly.instance().events().endEvent("LevelTime",segmentation, 1, 9.99)</code>
</li>
<li data-list-item-id="ef0289797bc556d349a81aadcd785c17e">If you decide to cancel the event you can call: <code>Countly.instance().events().cancelEvent("LevelTime")</code>
</li>
</ul><p>Once this event is sent to the server, you'll see:</p><ul>
<li data-list-item-id="e290b8e76acadeab0e3f3e185587bbeb9">how much time users spend on each level (duration per <code>level</code> segmentation);</li>
<li data-list-item-id="e77be0812f407e8dcdd6041719ddaa128">which levels are generating the most revenue (sum per <code>level</code> segmentation);</li>
<li data-list-item-id="e784a54fde0a2cbac52dd67ad522e8ff9">which levels are not generating revenue at all since you don't show ad there (0 sums in <code>level</code> segmentation).</li>
</ul><p>With timed events, there is one thing to keep in mind: you have to end timed event for it to be recorded. Without <code>endEvent("LevelTime")</code> call, nothing will happen.</p><h1 id="h_01HABV0K6C1HY4JZZHKT5A83DD">Sessions</h1><p>Session tracking is a tool to track the specific time period that the end user is using the application. It is a timeframe with a start and end.</p><h2 id="h_01HABV0K6CR39VT9PG99M1M0WX">Manual Sessions</h2><p>Session tracking does not happen automatically. It has to be started. After that the elapsed session duration will be sent every 60 seconds.</p><p><code>Session</code> lifecycle methods include:</p><ul>
<li data-list-item-id="ea3e3a2ff2b67736464dcc4af7601a41f">
<code>session.begin()</code> must be called when you want to send begin session request to the server. This request contains all device metrics: device, model, carrier, etc.</li>
<li data-list-item-id="e714e575171d07d7ff5c0f33f3e3714dc">
<code>session.update()</code> can be called to send a session duration update to the server along with any events, user properties, and any other data types supported by Countly SDK. Called each Config.sendUpdateEachSeconds seconds automatically. It can also be called more often manually.</li>
<li data-list-item-id="e7faaf01e7590aa6d229f50e3bb15b7a3">
<code>session.end()</code> must be called to mark the end of the session. All the data recorded since the last <code>session.update()</code> or since <code>session.begin()</code> in case no updates have been sent yet, is sent in this request as well.</li>
</ul><h1 id="h_01HD1EJB1JHW9PJSSQDX0YC0TC">View Tracking</h1><p>You can track the views of your application with the Java SDK. With views feature, you can also create <a class="editor-rtfLink" href="https://support.countly.com/hc/en-us/articles/4444616740249" target="_blank" rel="noopener noreferrer">flows</a> to see view transitions. Public interface of the views can be accessed via:</p><pre class="language-java">Countly.instance().views()</pre><h2 id="h_01HD1F6YJJJCXHNG0FA0X8CAKJ"><span data-preserver-spaces="true">Manual View Reporting</span></h2><p>The SDK provides various ways to track views. You can have a single view at a given time or track multiple views according to your needs. Each view would have its own unique view ID which could be used for manipulating the view further.</p><h3 id="h_01HJ3JGGKS9E23WF0BY0XPT4MS">Auto Stopped Views</h3><p>An easy way to track views is with using the auto stopped views. These views would stop if another view starts. You can start an auto stopped view with or without segmentation like this:</p><pre class="language-java">// without segmentation, use view id for further manipulation of views
String viewID = Countly.instance().views().startAutoStoppedView("View Name");
  
// Or with segmentation
Map&lt;String, Object&gt; viewSegmentation = new HashMap&lt;&gt;();
viewSegmentation.put("Cats", 123);
viewSegmentation.put("Moons", 9.98d);
viewSegmentation.put("Moose", "Deer");

// use view id for further manipulation of views
String view2ID = Countly.instance().views().startAutoStoppedView("View Name", viewSegmentation);</pre><h3 id="h_01HJ3JP8GW4DF2JC5B8DM75XTF">Regular Views</h3><p>As opposed to the "auto stopped views", with regular views you can have multiple of them started at the same time, and then you can control them independently.</p><p>You can start a view that would not close when another view starts, like this:</p><pre class="language-java">Countly.instance().views().startView("View Name");</pre><p>While manually tracking views, you may add your custom segmentation to them like this:</p><pre class="language-java">Map&lt;String, Object&gt; viewSegmentation = new HashMap&lt;&gt;();
viewSegmentation.put("Cats", 123);
viewSegmentation.put("Moons", 9.98d);
viewSegmentation.put("Moose", "Deer");

Countly.instance().views().startView("View Name", viewSegmentation);</pre><p>These views would also return a string view ID when they are called.</p><h3 class="anchor-heading" id="h_01HHNY9513MGDDJMP3SDWV4KWW">Stopping Views</h3><p>You can stop a view with its name or its view ID. To stop it with its name:</p><pre class="language-java">Countly.instance().views().stopViewWithName("View Name");</pre><p>You can provide a segmentation while doing so:</p><pre class="language-java">Map&lt;String, Object&gt; viewSegmentation = new HashMap&lt;&gt;();
viewSegmentation.put("Cats", 123);
viewSegmentation.put("Moons", 9.98d);
viewSegmentation.put("Moose", "Deer");

Countly.instance().views().stopViewWithName("View Name", viewSegmentation);</pre><p>If there are multiple views with the same name then <code class="language-java">stopViewWithName</code> would close the one that has started first. These views would have different identifiers even though their names are same.</p><p>To stop a view with its view ID:</p><pre class="language-java">Countly.instance().views().stopViewWithID("View ID");</pre><p>You can provide a segmentation while doing so:</p><pre class="language-java">Map&lt;String, Object&gt; viewSegmentation = new HashMap&lt;&gt;();
viewSegmentation.put("Cats", 123);
viewSegmentation.put("Moons", 9.98d);
viewSegmentation.put("Moose", "Deer");

Countly.instance().views().stopViewWithID("View ID", viewSegmentation);</pre><p>You can also stop all running views at once with a segmentation:</p><pre class="language-java">Map&lt;String, Object&gt; viewSegmentation = new HashMap&lt;&gt;();
viewSegmentation.put("Cats", 123);
viewSegmentation.put("Moons", 9.98d);
viewSegmentation.put("Moose", "Deer");

Countly.instance().views().stopAllViews(viewSegmentation); // pass null if no segmentation</pre><h3 class="anchor-heading" id="h_01HHNYPKFGD5CC7SJECDWQ7EXB">Pausing and Resuming Views</h3><p>If you are starting multiple views at the same time it might be necessary for you to pause some views while others are still continuing. This can be achieved by using the unique identifier you get while starting a view.</p><p>To pause a view with its ID:</p><pre class="language-java">Countly.instance().views().pauseViewWithID("View ID");</pre><p>To resume a view with its ID:</p><pre class="language-java">Countly.instance().views().resumeViewWithID("View ID");</pre><h3 class="anchor-heading" id="h_01HHNZEE94N9FH6GYZTR4A1H0M">Adding Segmentation to Started Views</h3><p>You can add segmentation values to a view before it ends. This can be done as many times as desired and the final segmentation that will be send to the server would be the cumulative sum of all segmentations. However if a certain segmentation value for a specific key has been updated, the latest value will be used.</p><p>To add segmentation to a view using its view ID:</p><pre class="language-java">String viewID = Countly.instance().views().startView("View Name");
Map&lt;String, Object&gt; viewSegmentation = new HashMap&lt;&gt;();
viewSegmentation.put("Cats", 123);
viewSegmentation.put("Moons", 9.98d);
viewSegmentation.put("Moose", "Deer");

Countly.instance().views().addSegmentationToViewWithID(viewID, viewSegmentation);</pre><p>To add segmentation to a view using its name:</p><pre class="language-java">String viewName = "View Name";
Countly.instance().views().startView(viewName);
Map&lt;String, Object&gt; viewSegmentation = new HashMap&lt;&gt;();
viewSegmentation.put("Cats", 123);
viewSegmentation.put("Moons", 9.98d);
viewSegmentation.put("Moose", "Deer");

Countly.instance().views().addSegmentationToViewWithName(viewName, viewSegmentation);</pre><h1 id="h_01HABV0K6CCY07B2BS5JVW72QQ">Device ID Management</h1><p>A device ID is a unique identifier for your users. You may specify the device ID yourself or allow the SDK to generate it. When providing one yourself, keep in mind that it has to be unique for all users. Some potential sources for such an id may be the users username, email or some other internal ID used by your other systems.</p><h2 id="h_01HABV0K6C0RVYQ6JWPQ2EXR55">Retrieving Current Device ID</h2><p>You may want to see what device id and device id type Countly is assigning for the specific device. For that, you may use the following calls. Current device id types are 'DEVELOPER_SUPPLIED', 'SDK_GENERATED'.</p><pre class="language-java">Countly.instance().deviceId().getID() // will return String
Countly.instance().deviceId().getType() // will return DeviceIdType enum</pre><h2 id="h_01HABV0K6CZSJPRK4RYG23YH7F">Changing Device ID</h2><p>You can change the device ID of an user with setID method:</p><pre class="language-java">Countly.instance().deviceId().setID("newId");</pre><p>This method's effect on the server will be different according to the type of the current ID stored in the SDK at the time you call it:</p><ul>
<li data-list-item-id="e0e774aa39cc9204c5d0c8a7cb7f84a02">If current stored ID is <code>DeviceIdType.SDK_GENERATED</code> then in the server all the information recorded for that device ID will be merged to the new ID you provide and old user with the <code>DeviceIdType.SDK_GENERATED</code> ID will be erased.</li>
<li data-list-item-id="e63cff027f0d2b76bf90e052ba454a51c">If the current stored ID is <code>DeviceIdType.DEVELOPER_SUPPLIED</code> then in the server it will also create a new user with this new ID if it does not exist.</li>
</ul><div class="callout callout--info"><p>If you need a more complicated logic or using the SDK version 24.1.0 and below then you will need to use this method mentioned <a href="#h_01JCGJPB284JKKATCKB43SNF5Y">here</a> instead.</p></div><p>NOTE: The call will reject invalid device ID values. A valid value is not null and is not an empty string.</p><h2 id="h_01HD3QC31PBFGVZSRG6906NQGS">Device ID Generation</h2><p>When initializing Countly, If no custom ID is provided, the Countly Java SDK generates a unique device ID. The SDK uses a random UUID string for the device ID generation. For example, after you init the SDK without providing a custom id, this call will return something like this:</p><pre class="language-java">Countly.instance().deviceId().getID(); // CLY_1930183b-77b7-48ce-882a-87a14056c73e</pre><h1 id="h_01HFPBH065MSZER3S0X3J15Y3E">User Location</h1><p>You can track your users' location with Countly Java SDK. This information can then be used for various tasks in your Countly server, like creating cohorts or sending push notifications depending on the location. You can only provide these four parameters regarding a user's location:</p><ul>
<li data-list-item-id="ed044bbffbf0ebb9c07092f01c258a7c4">Country code in the two-letter, ISO standard, e.g. "en-US", "zh-CN"</li>
<li data-list-item-id="e3116e8826cff12f0fa87d9e95972a95c">City name (must be set together with the country code), e.g. "Reykjavik"</li>
<li data-list-item-id="e77707131ed75c772bfb46a0886947ffd">Latitude and longitude values, separated by a comma, e.g. "56.42345,123.45325"</li>
<li data-list-item-id="ea413fafa23d69c56072318365a095108">Your user’s IP address, e.g. "192.168.1.1"</li>
</ul><h2 id="h_01HFPBH065HDQ0E63Q5T3F3V70">Setting Location</h2><p>If you set the user location during SDK initialization it will be sent to the server during the start of the user session:</p><pre class="language-java">config.setLocation(countryCode, city, gpsCoordinates, ipAddress);</pre><p>As server side location calculations depends on the location info coming at the beginning of a user session, providing this info at init time is recommended.</p><p>If you get your users' location info after SDK initialization, you can still provide them with the following call:</p><pre class="language-java">//set user location
String countryCode = "us";
String city = "Houston";
String latitude = "29.634933";
String longitude = "-95.220255";
String ipAddress = null; // IP address must only be provided during init.

Countly.instance().location().setLocation(countryCode, city, latitude + "," + longitude, ipAddress);
</pre><p>Here you if you don't want to set specific fields, you should set them to null.</p><p>When these values are set, a separate request will be created to send them to the server and these values would be cached for location tracking later, so at the start of the next user session they would be used in server side calculations. </p><h2 id="h_01HFPBSR2PTZB0VKMBQK133MYA">Disabling Location</h2><p>To turn off location tracking during init, use this method. Otherwise the location tracking is enabled by default:</p><pre class="language-java">config.disableLocation();</pre><p>To turn off location tracking after init you can use this method:</p><pre class="language-java">Countly.instance().location().disableLocation();</pre><p>This action will erase the cached location data from the device and the server.</p><h1 id="h_01HE5J5B7V6DSCZWS0KMDV63WY">Remote Config</h1><p>Remote config allows you to modify the app by requesting key-value pairs from the Countly server. The returned values can be changed based on the users. For more details, please see the Remote Config <a href="https://support.count.ly/hc/en-us/articles/9895605514009-Remote-Config">documentation</a>. It is accessible through <code class="language-java">Countly.instance().remoteConfig()</code> interface. Remote config values are stored when downloaded unless they are deleted. Also, if values downloaded with full update, stored values are overwritten by newly downloaded values.;</p><h2 id="h_01HE5J5B7V469TP7BF10DRHXSR">Downloading values</h2><h3 id="h_01HE5J61AFXNSTEKVR62NR56X7">Automatic Remote Config Triggers</h3><p>Automatic remote config triggers are disabled by default so there is no need for disable action. If you enable it by <code class="language-java">enableRemoteConfigAutomaticTriggers</code>, the remote config values are going to be fully updated.</p><pre class="language-java">Config config = new Config(COUNTLY_SERVER_URL, COUNTLY_APP_KEY, sdkStorageRootDirectory);
config.enableRemoteConfigAutomaticTriggers();
...</pre><p>Remote configs are going to be downloaded from scratch in these triggers:</p><ul>
<li data-list-item-id="e9ed9ad668ee4531b7f85c667744c1bd1">Just after initialization of the Countly Java SDK</li>
<li data-list-item-id="e87d24caca408eb721d033b1cf7bfafee">After a device id change</li>
</ul><h3 id="h_01HE5JSPP4G9YCH8HY4QAZ7RE4">Manual Calls</h3><p>There are three ways to trigger remote config value download manually:</p><ul>
<li data-list-item-id="e105003e8b4aedee8fae303f1ffc935c9">Manually downloading all keys</li>
<li data-list-item-id="e73b8d42305c30286551eca3966eb88aa">Manually downloading specific keys</li>
<li data-list-item-id="e3c0b4961af1f04e1cf9b8db3b2f1f5a6">Manually downloading, omitting (everything except) keys.</li>
</ul><p>Each of these calls also has an optional RCDownloadCallback callback parameter which would be called when the download has finished.</p><p><code class="language-java">dowloadAllKeys</code> is the same as the automatic update - it replaces all stored values with the ones from the server (all locally stored values are deleted and replaced with new ones).</p><p>Or downloading values of only specific keys might be needed. To do so, calling <code class="language-java">downloadSpecificKeys</code> to download new values for the specific keys would update only those keys which are provided with a String array.</p><p>Or downloading values of only a few keys might not be needed. To do so, calling <code class="language-java">downloadOmittingKeys</code> would update all values except the provided keys. The keys are provided with a String array.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">All Keys</span> <span class="tabs-link">Include Keys</span> <span class="tabs-link">Omit Keys</span>
</div>
<div class="tab"><pre class="language-java">Countly.instance().remoteConfig().downloadAllKeys((requestResult, error, fullValueUpdate, downloadedValues) -&gt; {
  if(requestResult.equals(RequestResult.Success){
    //do sth
  }
});</pre></div>
<div class="tab is-hidden"><pre class="language-java">Countly.instance().remoteConfig().downloadSpecificKeys(String[] keysToInclude, (requestResult, error, fullValueUpdate, downloadedValues) -&gt; {
  if(requestResult.equals(RequestResult.Success){
    //do sth
  }
});</pre></div>
<div class="tab is-hidden"><pre class="language-java">Countly.instance().remoteConfig().downloadOmittingKeys(String[] keysToOmit, (requestResult, error, fullValueUpdate, downloadedValues) -&gt; {
  if(requestResult.equals(RequestResult.Success){
    //do sth
  }
});</pre></div>
</div><p>When making requests with an "keysToInclude" or "keysToOmit" array, if those arrays are empty or null, they will function the same as a <code class="language-java">dowloadAllKeys</code> request and will update all the values. This means it will also erase all keys not returned by the server.</p><h2 id="h_01HE7DEWNAQGDF1X2QGS367TJ4">Accessing Values</h2><p>There is two way to access remote config values. Either all values can be gathered, or a value can be obtained for a specific key.</p><pre class="language-java">//Which will return map of all stored remote config values
Map&lt;String,RCData&gt; allValues = Countly.instance().remoteConfig().getValues();
Object valueOfKey = allValues.get("key").value;</pre><p>RCData looks like this:</p><pre class="language-java">class RCData {
  //value that is downloaded from the server for that key
  Object value;
  //metadata about ownership of the value
  //it is false when device id changed but that key's value is not updated
  boolean isCurrentUsersData;
}</pre><p>Why value is in Object class? Because all data types supported by JSON can be a stored. For example it can be a JSONArray, JSONObject, Integer, Boolean, Float, String, Double, Long. So it is needed to cast to appropriate data type. If value is null then there is no value for that key found.</p><p>To get a value's of a specific key:</p><pre class="language-java">RCData data = Countly.instance().remoteConfig().getValue("key");
RCData data1 = Countly.instance().remoteConfig().getValue("key1");
RCData data2 = Countly.instance().remoteConfig().getValue("key2");
JSONObject json = (JSONObject) data.value;
JSONArray jArray = (JSONArray) data1.value;
Integer intValue = (Integer) data2.value;
</pre><h2 id="h_01HE7FERK1CT5SPCGQCTY041M7">Clearing Stored Values</h2><p>Clearing the remote config values might be needed at some case, so by this call you can clean the remote config values:</p><pre class="language-java">Countly.instance().remoteConfig().clearAll();</pre><h2 id="h_01HE7FM8E24B9GWXGN0MG709BN">Global Download Callbacks</h2><p>A callback function might be needed after remote config values downloaded. Remote config download callback functions can be registered during initialization of Countly or via remoteConfig interface.</p><pre class="language-java">//during initialization
Config config = new Config(COUNTLY_SERVER_URL, COUNTLY_APP_KEY, sdkStorageRootDirectory);
config.remoteConfigRegisterGlobalCallback(RCDownloadCallback callback);
...</pre><p>RCDownloadCallback is called when the remote config download request is finished, and it would have the following parameters:</p><ul>
<li data-list-item-id="edbbdbdedf76b17ea5cb08c6de30ed25e">
<code class="language-java">rResult</code>: RequestResult Enum (either Error, Success or NetworkIssue)</li>
<li data-list-item-id="e3ee4d4adbe594eb678e875affbd1fdb3">
<code class="language-java">error</code>: String (error message. "null" if there is no error)</li>
<li data-list-item-id="e9cf58992358e13afb0c6a9e057c81fac">
<code class="language-java">fullValueUpdate</code>: boolean ("true" - all values updated, "false" - a subset of values updated)</li>
<li data-list-item-id="e52a9e79231caf311d2bf818f855aa87d">
<code class="language-java">downloadedValues</code>: Map&lt;String, RCData&gt; (the whole downloaded remote config values from server)</li>
</ul><pre class="language-java">RCDownloadCallback {
  void callback(RequestResult rResult, String error, boolean fullValueUpdate, Map&lt;String, RCData&gt; downloadedValues);
}</pre><p>Via remoteConfig interface, already registered callback can be also removed</p><pre class="language-java">//register a download callback
Countly.instance().remoteConfig().registerDownloadCallback(RCDownloadCallback callback);

//remove already registered download callback
Countly.instance().remoteConfig().removeDownloadCallback(RCDownloadCallback callback);</pre><h2 id="h_01HE7H1PHM3HJ82YDSYJWQZKNH">A/B Testing</h2><p>User's participation in <a class="cv-until-26.01" href="https://support.countly.com/hc/en-us/articles/4416496362393">A/B</a> <a class="cv-since-27.0" href="https://support.countly.com/hc/en-us/articles/30510236105756">A/B</a> tests can be accessed from the Remote Config feature in multiple ways. Possible ways to enroll or remove your users for A/B tests are listed below.</p><h3 id="h_01HE7H4D2C4N6AZ55RTSKGTGXY">Enrollment on Download</h3><p>Enrollment to A/B tests can be done automatically when downloading remote config values. This can be enabled on the initialization of the Countly.</p><pre class="language-java">//during initialization
Config config = new Config(COUNTLY_SERVER_URL, COUNTLY_APP_KEY, sdkStorageRootDirectory);
config.enrollABOnRCDownload();
...</pre><h3 id="h_01HE7H4GRQCW16QGRYCT87CNJV">Enrollment on Access</h3><p>A/B tests can be enrolled while getting remote config values from storage. If there is no key exists functions does not enroll user to A/B tests:</p><pre class="language-java">//This call returns RCData, works same way with non-enrolling variant getValue 
Countly.instance().remoteConfig().getValueAndEnroll(String key); 
  
//This call returns Map&lt;String,RCData&gt;, works same way with non-enrolling variant getValues 
Countly.instance().remoteConfig().getAllValuesAndEnroll();</pre><h3 id="h_01HE7H4MM8SJG3K0RAXPW0QTV5">Enrollment on Action</h3><p>To enroll a user into the A/B tests for the given keys following method should be used:</p><pre class="language-java">Countly.instance().remoteConfig().enrollIntoABTestsForKeys(String[] keys);</pre><p>Keys array is the required parameter. If it is not given this function does nothing.</p><h3 id="h_01HE7H4RATY8ZTBVN7VJJNMA40">Exiting A/B Tests</h3><p>To remove users from A/B tests of certain keys, following function should be used:</p><pre class="language-java">Countly.instance().remoteConfig().exitABTestsForKeys(String[] keys);</pre><p>Keys array is the required parameter. If it is not given, user is going to be removed from all tests.</p><h1 id="01HD3Q7MES8WBFJXDP7CP6E5V2">User Feedback</h1><p><span style="font-weight: 400;">You can receive feedback from your users with NPS, Survey and Rating, Feedback Widgets.</span></p><p><span style="font-weight: 400;">The Rating Feedback Widget, allows users to rate using the 1 to 5 rating system as well as leave a text comment. Survey and NPS Feedback Widgets allow for even more textual feedback from users.</span></p><h2 id="h_01HAVQDM5VNQE1BKTPNSXMX3BM">Feedback Widgets</h2><div class="callout callout--info"><p>Feedback Widgets is a <a href="https://countly.com/enterprise" target="_blank" rel="noopener noreferrer">Countly Enterprise</a> plugin.</p></div><p>It is possible to display 3 kinds of feedback widgets: <a class="cv-until-26.01" href="https://support.count.ly/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-#h_01HAY62C2QB9K7CRDJ90DSDM0D" target="_blank" rel="noopener noreferrer">NPS</a> <a class="cv-since-27.0" href="https://support.countly.com/hc/en-us/articles/30537166942620" target="_blank" rel="noopener noreferrer">NPS</a>, <a class="cv-until-26.01" href="https://support.count.ly/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-#h_01HAY62C2Q965ZDAK31TJ6QDRY" target="_blank" rel="noopener noreferrer">Survey</a> <a class="cv-since-27.0" href="https://support.countly.com/hc/en-us/articles/30537166942620" target="_blank" rel="noopener noreferrer">Survey</a> and <a class="cv-until-26.01" href="https://support.count.ly/hc/en-us/articles/4652903481753-Feedback-Surveys-NPS-and-Ratings-#h_01HAY62C2R4S05V7WJC5DEVM0N" target="_blank" rel="noopener noreferrer">Rating</a> <a class="cv-since-27.0" href="https://support.countly.com/hc/en-us/articles/30535855337756" target="_blank" rel="noopener noreferrer">Rating</a>. All widgets have their generated URL to be shown in a webview and should be approached using the same methods.</p><p>For more detailed information about Feedback Widgets, you can refer to <a class="cv-until-26.01" href="https://support.countly.com/hc/en-us/articles/4652903481753-Feedback-Overview" target="_blank" rel="noopener noreferrer">here</a> <a class="cv-since-27.0" href="https://support.countly.com/hc/en-us/articles/30537166942620" target="_blank" rel="noopener noreferrer">here</a>.</p><div class="callout callout--warning"><p>Before any feedback widget can be shown, you need to create them in your Countly dashboard.</p></div><h3 id="h_01HD3PX5GQ390KDHFCH1FD6ER9">Getting Available Widgets</h3><p>After you have created widgets at your dashboard you can reach their related information as a list, corresponding to the current user's device ID, by providing a callback to the getAvailableFeedbackWidgets method, which returns the list as the first parameter and error as the second:</p><div><pre class="language-java">Countly.instance().feedback().getAvailableFeedbackWidgets((retrievedWidgets, error) -&gt; {
  // handle error
  // do something with the returned list here like pick a widget and then show that widget etc...
});</pre></div><p>The objects in the returned list would look like this:</p><pre class="language-java">class CountlyFeedbackWidget {
  public String widgetId;
  public FeedbackWidgetType type;
  public String name;
  public String[] tags;
}</pre><p>Here all the values are same with the values that can be seen at your Countly server like the widget ID, widget type, widget name and the tags you have passed while creating the widget. Tags can contain information that you would like to have in order to keep track of the widget you have created. Its usage is totally left to the developer.</p><p>Potential 'type' values are:</p><pre class="language-java">FeedbackWidgetType {survey, nps, rating}</pre><h3 id="h_01HD3PXZPF49C292RN6EHXF4DB">Presenting A Widget</h3><p>If your application is a JavaFX application and you have added the <code>ly.count.sdk:java-ui</code> artifact, the SDK can fetch the widget list, pick a widget and show it as a card in one call:</p><pre class="language-java">CountlyWebView.presentNPS(stage);
CountlyWebView.presentSurvey(stage, "onboarding");
CountlyWebView.presentRating(stage, "", () -&gt; System.out.println("dismissed"));</pre><p>The first parameter is the window the card belongs to. The second is a widget ID, a widget name or one of the widget's tags; leave it out, or pass an empty string, to show the first available widget of that type. The optional callback runs once when the card is gone, and also when no widget matched or the list could not be retrieved. These calls are safe from any thread.</p><p>To show a widget you picked from the list yourself:</p><pre class="language-java">Countly.instance().feedback().getAvailableFeedbackWidgets((retrievedWidgets, error) -&gt; {
  if (error != null || retrievedWidgets.isEmpty()) {
    return;
  }
  CountlyWebView.presentFeedbackWidget(stage, retrievedWidgets.get(0), () -&gt; System.out.println("closed"));
});</pre><p>The card takes the size the widget asks for and is anchored the way that widget type is anchored on the web: an NPS at the bottom centre, a survey at the side its appearance settings say, and a rating as a centred card. By default cards are laid out inside the application window and move with it; see <a href="#h_01K9JAVACONTENTDISPLAY01">Display Options</a> for the alternatives.</p><p>To show the widget in a web view of your own instead, construct its URL. Pass the size of the area you will show it in, so the widget can lay itself out against it:</p><pre class="language-java">String widgetUrl = Countly.instance().feedback().constructFeedbackWidgetUrl(chosenWidget, width, height);</pre><p>Your web view then has to react to the page's own signals: a navigation to <code>https://countly_action_event/</code> with <code>cly_widget_command=1</code> and <code>close=1</code> means the widget was closed, a link carrying <code>cly_x_int=1</code> should be opened in the system browser, and the page posts <code>resize_me</code> messages with the card size it needs. The <code>java-ui</code> artifact handles all of these for you.</p><h3 id="h_01HAVQDM5V90VKV6QA45CK8Z49">Manual Reporting</h3><p>There might be some cases where you might want to use the native UI or a custom UI you have created. At those times you would want to request all the information related to that widget and then report the result manually. You can see more information about manual reporting from <a href="https://support.count.ly/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HABT18WT0D08H8DR2BAD77T2" target="_blank" rel="noopener noreferrer">here</a>.</p><div class="callout callout--info"><p>For a sample integration, have a look at our <a href="https://github.com/Countly/countly-sdk-java/blob/master/app-java/src/main/java/ly/count/java/demo/Example.java" target="_blank" rel="noopener noreferrer">sample code</a> at our github repo.</p></div><h4 id="h_01HD3PHEFBGA26HTB82MS2ZE1W">Getting Feedback Widget Data</h4><p>Initial steps for manually reporting your widget results, first you would need to retrieve the available widget list with the <code>getAvailableFeedbackWidgets</code> method. After that you would have a list of possible <code>CountlyFeedbackWidget</code> objects. You would pick the widget you want to display and pass that widget object to the function below as the first parameter. Second parameter is a callback that would return the widget data as first parameter and the error as second:</p><div><pre class="language-java">Countly.instance().feedback().getFeedbackWidgetData(chosenWidget, (retrievedWidgetData, error) -&gt; {
  // handle data and error here
});</pre></div><p>Here the retrievedWidgetData would yield to a JSON Object with all of the information you would need to present the widget by yourself.</p><div class="callout callout--info"><p>For how this retrievedWidgetData would look like and in depth information on this topic please check our detailed article <a href="https://support.count.ly/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HABT18WT0D08H8DR2BAD77T2" target="_blank" rel="noopener noreferrer">here</a>.</p></div><h4 id="h_01HD3PPXTPFRV8246MBB7W1F47">Reporting Widget Result Manually</h4><p>After you have collected the required information from your users with the help of the <code>retrievedWidgetData</code> you have received, you would then package the responses into a Map&lt;String, Object&gt;, and then pass it (reportedResult) together with the widget object you picked from the retrieved widget list (widgetToReport) and the <code>retrievedWidgetData</code> to report the feedback result with the following call:</p><pre class="language-java">//this contains the reported results
Map&lt;String, Object&gt; reportedResult = new HashMap&lt;&gt;();

//
// You would fill out the results here. That step is not displayed in this sample check the detailed documentation linked above
//

//report the results to the SDK
Countly.instance().feedback().reportFeedbackWidgetManually(widgetToReport, retrievedWidgetData, reportedResult);
</pre><p>If the user would have closed the widget, you would report that by passing a "null" as the reportedResult.</p><h1 id="h_01K9JAVACONTENTZONE00001">Content Zone</h1><p>The Content Zone feature enhances user engagement by delivering various types of content blocks, such as in-app messaging or user engagement prompts, by utilizing Journeys. These content blocks are dynamically served from the Content Builder on the server, so users receive relevant and up-to-date information.</p><div class="callout callout--info"><p>For learning how you can use Journeys &amp; Content Builder to create In-App messages you can check <a href="https://support.countly.com/hc/en-us/articles/18995770340380" target="_blank" rel="noopener noreferrer">this</a> article.</p></div><p>Content is fetched by the core SDK and drawn by the <code>ly.count.sdk:java-ui</code> artifact (Java 17 and JavaFX 20 or newer, see <a href="#h_01K9JAVAUIARTIFACT000001">Adding the JavaFX UI</a>), or by a display of your own. Enable the feature when initializing the SDK:</p><pre class="language-java">Config config = new Config("http://YOUR.SERVER.COM", "YOUR_APP_KEY", targetFolder)
  .enableFeatures(Config.Feature.Sessions, Config.Feature.Events, Config.Feature.Content);

Countly.instance().init(config);</pre><p>Then, from your JavaFX application, enter the content zone:</p><pre class="language-java">CountlyWebView.enableContentZone();</pre><p>This call registers the JavaFX display, retrieves and shows any available content for the user, and regularly checks whether new content is available. Content is placed against the window your application is using and follows it if it is moved to another monitor. If your application has several windows, pass the one content should follow:</p><pre class="language-java">CountlyWebView.enableContentZone(myWindow);</pre><p>The events a content block records are sent to the server right away, so a Journey can react to them. Only one content block or feedback widget is on screen at a time.</p><p>If consent is required, this feature uses the <code>Config.Feature.Content</code> consent.</p><h2 id="h_01K9JAVACONTENTTUNING001">Fine Tuning Content</h2><p>Content checks happen every 30 seconds by default. The interval can be changed while initializing the SDK; values below 15 seconds are ignored:</p><pre class="language-java">config.content.setZoneTimerInterval(60); // in seconds</pre><p>If you need to trigger a Journey and display its content after a specific user action, you can use the method below to flush the event queue and check again right away:</p><pre class="language-java">Countly.instance().content().refreshContentZone();</pre><p>When you want to exit the content zone and stop the SDK from checking for available content, use this method. A content block that is already on screen stays there so the user can finish with it:</p><pre class="language-java">CountlyWebView.disableContentZone();</pre><p>While building content you can show one specific content block by its ID, bypassing the server's targeting:</p><pre class="language-java">Countly.instance().content().previewContent("CONTENT_ID");</pre><h2 id="h_01K9JAVACONTENTCALLBACK1">Content Callbacks</h2><p>To get informed when a user closes or completes a content block you can register a global content callback during SDK initialization:</p><pre class="language-java">config.content.setGlobalContentCallback(callback);</pre><pre class="language-java">interface ContentCallback {
  void onContentCallback(ContentStatus contentStatus, Map&lt;String, Object&gt; contentData);
}</pre><p>The <code>contentStatus</code> will indicate either <code>COMPLETED</code> or <code>CLOSED</code>, and <code>contentData</code> holds the parameters the content block sent along when it ended.</p><h2 id="h_01K9JAVACONTENTLINKS0001">Handling Links</h2><p>By default, a link in a content block or a Feedback Widget is opened in the system browser: through <code>java.awt.Desktop</code> on macOS and Windows, and on Linux through the desktop's own launchers (<code>xdg-open</code> and its relatives; set the <code>BROWSER</code> environment variable to force a particular browser). A link that also carries <code>&amp;close=1</code> closes the content block when it is opened.</p><p>If you would rather route links yourself, for example to send your own deep links straight to the correct screen, provide a handler during initialization. Return <code>true</code> when your application has handled the URL. Returning <code>false</code>, or not providing a handler, makes the SDK open the URL as usual. The handler is consulted for Feedback Widget links as well.</p><pre class="language-java">config.content.setContentUrlHandler(url -&gt; {
  if (url.startsWith("myapp://")) {
    navigateToScreen(url); // route the deep link inside your app
    return true;
  }
  return false; // let the SDK open the link
});</pre><h2 id="h_01K9JAVACONTENTDISPLAY01">Display Options</h2><p>By default, content blocks and feedback widget cards are laid out inside the application window, as borderless windows that belong to it and move with it. To lay them out over the work area of the screen the application is on instead, where they stay in place and on top when the application window moves, set this once before anything is shown:</p><pre class="language-java">CountlyWebView.setShowWidgetsWithinApp(false);</pre><p>Inside the application window, a content block that covers the whole window is clipped to rounded corners so it does not paint past the corners of your window. The default radius is 10 pixels; match it to your window, or pass <code>0</code> for square windows:</p><pre class="language-java">CountlyWebView.setOverlayCornerRadius(12);</pre><p>If a widget or a content block does not look the way it should, turn on page diagnostics to log what each page managed to load, including failed images and font loading status:</p><pre class="language-java">CountlyWebView.setWebViewDiagnosticsEnabled(true);</pre><h2 id="h_01K9JAVACONTENTCUSTOM001">Using Your Own Display</h2><p><code>CountlyWebView</code> is a convenience for JavaFX. To draw content with another toolkit, implement <code>ly.count.sdk.java.internal.ContentDisplay</code> and register it before entering the content zone:</p><pre class="language-java">Countly.instance().content().setContentDisplay(myDisplay);
Countly.instance().content().enterContentZone();</pre><pre class="language-java">interface ContentDisplay {
  // the width and height, in pixels, of the area content will be laid out on
  ContentScreen getScreen();
  // show the block; call onClosed exactly once when it is gone, also when it could not be shown
  void present(ContentData content, ContentCloseCallback onClosed);
}</pre><p>A display must call the <code>onClosed</code> callback it is handed exactly once, otherwise the content zone never resumes fetching. Events the content asks to record are handed to <code>Countly.instance().content().recordContentEvents(eventsJson)</code>.</p><h1 id="h_01HABV0K6C4TX8B97XNK8XWNVA">User Profiles</h1><p>For information about User Profiles, review <a href="http://resources.count.ly/docs/user-profiles">this documentation</a>. You can access user profiles via <code>Countly.instance().userProfile()</code>. </p><h2 id="h_01HD3M0EYQAERWFGMRVZXQ2RR1">Setting User Properties</h2><p>If a property is set as an empty string, it will be deleted from the user on server side.</p><h3 id="h_01HABV0K6CJE3JS8YYM8TNYV9A">Setting Custom Values</h3><p>To set custom properties, call setProperty(). To send modification operations, call the corresponding methods and ensure to call <code>Countly.instance().userProfile().save()</code> to send the configured user properties to the server after setting them:</p><pre class="language-java">Countly.instance().userProfile().setProperty("mostFavoritePet", "dog");
Countly.instance().userProfile().increment("phoneCalls"); // increments by 1
Countly.instance().userProfile().pushUnique("tags", "fan");
Countly.instance().userProfile().pushUnique("skill", "singer");
Countly.instance().userProfile().save();
</pre><h3 id="h_01HABV0K6CJR090QF0ZTKB1MNG">Setting Predefined Values</h3><p>The Countly Java SDK allows you to upload specific data related to a user to the Countly server. You may set the following predefined data for a particular user:</p><ul>
<li data-list-item-id="e0f7aa9d7da12fc9a8a3f9fc90ad613d3">
<strong>Name</strong>: Full name of the user.</li>
<li data-list-item-id="e27499ce75a0a3462a989a8cbc377d5e3">
<strong>Username</strong>: Username of the user.</li>
<li data-list-item-id="e71c345c76481fc660696a7946e863742">
<strong>Email</strong>: Email address of the user.</li>
<li data-list-item-id="e1940b67cfe105d30f8f718d53dcce1ee">
<strong>Organization</strong>: Organization the user is working in.</li>
<li data-list-item-id="e5977fcf39876cde915bf95edd18e0f6d">
<strong>Phone</strong>: Phone number.</li>
<li data-list-item-id="e654ab3972034872478da0d586a8fee95">
<strong>Picture</strong>: Picture path for the user’s profile.</li>
<li data-list-item-id="ed6164c3c6db352b1eb4b6f6da65260ba">
<strong>Gender</strong>: Gender of the user (use only single char like ‘M’ for Male and ‘F’ for Female).</li>
<li data-list-item-id="e539d7db279ec0c8f8619a0b79b215318">
<strong>BirthYear</strong>: Birth year of the user.</li>
</ul><p>The SDK allows you to upload user details using the methods listed below.</p><p>To set standard properties, call respective methods and ensure to call <code>Countly.instance().userProfile().save()</code> to send the configured user properties to the server after setting them:</p><pre class="language-java">Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.NAME, "Firstname Lastname");
Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.EMAIL, "test@test.com");
Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.USERNAME, "nickname");
Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.ORGANIZATION, "Tester");
Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.PHONE, "+123456789");
Countly.instance().userProfile().save();
</pre><h2 id="h_01HD3M6CQAF1H7T6SWVHW1AWS9">Setting User Picture</h2><p>You can either upload a profile picture by this call:</p><pre class="language-java">Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.PICTURE, BYTE_IMAGE)</pre><p>or you can provide a picture url or local file path to set (only JPG, JPEG files are supported by the Java SDK):</p><pre class="language-java">Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.PICTURE_PATH, String)</pre><h2 id="h_01HD3ME354FKRADNYDMRQWK7WE">User Property Modificators</h2><p>Here is the list of property modificators:</p><pre class="language-java">//set a custom property
Countly.instance().userProfile().setProperty("money", 1000);
//increment money by 50
Countly.instance().userProfile().increment("money", 50);
//multiply money with 2
Countly.instance().userProfile().multiply("money", 2);
//save maximum value
Countly.instance().userProfile().saveMax("score", 400);
//save minimum value
Countly.instance().userProfile().saveMin("time", 60);
//add property to array which can have unique values
Countly.instance().userProfile().pushUnique("currency", "dollar");
//add property to array which can be duplicate
Countly.instance().userProfile().push("currency", "dollar");
//remove value from array
Countly.instance().userProfile().pull("currency","dollar");
//set only a value
Countly.instance().userProfile().setOnce("bank","TestBank");
//save changes
Countly.instance().userProfile().save();</pre><h1 id="h_01HD1H1HNJVYBP0PNP0YSMFZY6">Security and Privacy</h1><h2 id="h_01HD1H1HNJM6EBH29WE8AJSF80">Parameter Tamper Protection</h2><p>You may set the optional <code>salt</code> to be used for calculating the checksum of requested data, which will be sent with each request, using the <code>checksum</code> field. You will need to set the same salt on the Countly server. If the salt on the Countly server is selected, all requests will be checked for the validity of the <code>checksum</code> field before being processed.</p><h2 id="h_01HAVQDM5VSW75AMVE99287SBX">SSL Certificate Pinning</h2><p>Public key and certificate pinning are techniques that improve communication security by eliminating the threat of <a href="https://en.wikipedia.org/wiki/Man-in-the-middle_attack">man-in-the-middle attack (MiM)</a> in SSL connections</p><p>When you supply a list of acceptable SSL certificates to Countly SDK with either<code>config.addPublicKeyPin(String)</code> or <code>config.addCertificatePin(String)</code>, it will ensure that connection is made with one of the public keys specified or one of the certificates specified, respectively. Using whole certificate pinning is somewhat safer, but using public key pinning is preferred since certificates can be rotated and do expire while public keys don't (assuming you don't change your CA).</p><p>Pinning is done during init through the Config object.</p><p>The provided public key or certificate should be in PEM-encoded format.</p><p>For more information on how to acquire the public key or the certificate, have a look <a href="https://support.count.ly/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HDNHXZ2Y30VG0D1TKCYPHJXT" target="_blank" rel="noopener noreferrer">here</a>.</p><p>Here is an example of public key pinning for an example server.</p><pre class="language-java">Config config = new Config(COUNTLY_SERVER_URL, COUNTLY_APP_KEY, sdkStorageRootDirectory)
  .addPublicKeyPin(
    "oIssIjsNsgkqhkiG9s0BAQEFAAsCAs8AMIIBCsgKCAQEtmTk89AsQboS+sMbVoOJ\n"
    + "cXsOz0TWJqNs9M00atZasr//WcNTQvmGps66hWqhYglPFH76CWlsq34aOsHXoHyS\n"
    + "zxuywsIWtp9s559bbCsPoEhL7bTZWMuu/SnJ0yOLAN3+yUxPurlFLg2TG2330+nx\n"
    + "v2n3ksuoLd/s6NXW2sUW3tpdDDgFRm3IDoTsWPG1/zVas/WNIRSNsCCoDH0seANz\n"
    + "sQIDsQAs\n")
  .addCertificatePin("MIIE6zCCA9OgAwIBAgISBOnD4DLsF/BN6DfX48OHnxJeMA0GCSqGSIb3DQEBCwUA\n"
    + "ihXZ0bqI3D3luTIsKb4ld3Fwzs9E1iajevTNNGrWWqq//1nDU0L5hqbOuoVqoWIJ\n"
    + "AQIBMIIBBAYKKwYBBAHWeQIEAgSB9QSB8gDwAHYAouK/1h7eLy8HoNZObTen3GVD\n"
    + "gPrHsflTEp2qE7kf5UGLlpbljJyyaNKLa6COi4TmHxUdc44mYglPWMd+FUp9PdZz\n"
    + "OkZ6BfFtZ8n+IQLS8u310cjEhGnCdV3c6ShkbeKL4xzphf9izDzTPMie22JIB+PM\n"
    + "/slMT7q5RS4Nkxh4w9Pp8aiQZrLsUDLLHF81+phEc/NSpaKJKt63eipTVNDssxNv\n"
    + "TxR++glpbKt+GjvR16B8ks8bssEyFrafSOefW2wrj6BIS+202VjLrv0pydMjiwDd\n"
    + "jYuULqgPlvynDMFMG+mB\n");
            
Countly.instance().init(config);</pre><p>In case you get a <code>CertificateException</code>, which means the certificate or public key for the reached server did not match any of the provided ones. Usually, it means that the certificate you provided is wrong.</p><p>In case you still have issues, have a look <a href="https://support.count.ly/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HDNJK8PAE5GEQWRFDS4KD6S6" target="_blank" rel="noopener noreferrer">here</a>.</p><h1 id="h_01HABV0K6DQMRJ4VJ3X328HXT5">Other Features and Notes</h1><h2 id="h_01HAXVT7C5C8C64NHXNVG0TS4W">SDK Config Parameters Explained</h2><p>These are the methods that lets you set values in your Countly config object:</p><ul>
<li data-list-item-id="eb34d0368b26567164c9e8a47be447ae2">
<strong>setUpdateSessionTimerDelay(int delay)</strong> - Sets the interval for the automatic session update calls. The delay can not be smaller than 1 sec.</li>
<li data-list-item-id="e60c17bd539f4060d88c60548d91b0de2">
<strong>setEventQueueSizeToSend()</strong> - Sets the threshold for event grouping.</li>
<li data-list-item-id="e2904cae9fd4f64cd41b090d77fdd7ab0">
<strong>setSdkPlatform(String platform)</strong> - Sets the SDK platform if it is used in multiple platforms. Default value is OS name.</li>
<li data-list-item-id="ec65720ad684402240a60a8e5aa04479c">
<strong>setRequiresConsent(boolean requiresConsent)</strong> - Enable GDPR compliance by disallowing SDK to record any data until corresponding consent calls are made. Default is false.</li>
<li data-list-item-id="ed68a04dac224ca5c4d4190815a934ee9"><div>
<strong>setMetricOverride(Map&lt;String, String&gt; metricOverride)</strong> - Mechanism for overriding metrics that are sent together with "begin session" requests and remote.</div></li>
<li data-list-item-id="e145ca890951b190ee124735115d3c579"><div>
<strong>setApplicationVersion(String version)</strong> - Change application version reported to Countly server.</div></li>
<li data-list-item-id="e8666ecf20874d0d37f00e9be39347881">
<strong>setApplicationName(String name) </strong>- Change application name reported to Countly server.</li>
<li data-list-item-id="ee7c3b3d5e53fe776220c167cf9d5a39f"><div>
<strong>setLoggingLevel(LoggingLevel loggingLevel)</strong> - Logging level for Countly SDK. Default is OFF.</div></li>
<li data-list-item-id="ef570d1878cbceee56fe130ddc1eaa936"><div>
<strong>enableParameterTamperingProtection(String salt)</strong> - Enable parameter tampering protection.</div></li>
<li data-list-item-id="e950b6874e8540c05fb3eaca29b5ad66e"><div>
<strong>setRequestQueueMaxSize(int requestQueueMaxSize)</strong> - In backend mode set the in memory request queue size. Default is 1000.</div></li>
<li data-list-item-id="e10a451ffd4b891b1bfd7be72e5923f45"><div>
<strong>enableForcedHTTPPost()</strong> - Force usage of POST method for all requests.</div></li>
<li data-list-item-id="edf794c7127504082228547753fb772cc"><div>
<strong>setCustomDeviceId(String customDeviceId) </strong>- Set device id to specific string and strategy to <code>DeviceIdStrategy.CUSTOM_ID</code>.</div></li>
<li data-list-item-id="ef6e00f4a544e84533f98d76a00862d0b"><div>
<strong>setLogListener(LogCallback logCallback)</strong> - Add a log callback that will duplicate all logs done by the SDK.</div></li>
<li data-list-item-id="ea03266bae86fd4710caa8b677bd3bdc5">
<strong>enrollABOnRCDownload()</strong> - Enables A/B tests enrollment when remote config keys downloaded</li>
<li data-list-item-id="e3adc061d7df2300dd687ccccee34ace9">
<strong>remoteConfigRegisterGlobalCallback(RCDownloadCallback callback)</strong> - Register a callback to be called when remote config values is downloaded</li>
<li data-list-item-id="ec331fe1b1204ec698526b2b30561dfb4">
<strong>enableRemoteConfigValueCaching()</strong> - Enable caching of remote config values</li>
<li data-list-item-id="e847b3c691579076636721fd32d5683ca">
<strong>enableRemoteConfigAutomaticTriggers()</strong> - Enable automatic download of remote config values on triggers</li>
<li data-list-item-id="e532491a8b07ef9f6fa3adda2fb9e2d48">
<strong>disableLocation() </strong>- Disable location tracking</li>
<li data-list-item-id="efc2610adf16072ca5dd1e56f57513a08">
<strong>setLocation(String countryCode, String city, String geoLocation, String ipAddress)</strong> - Set location parameters to be sent with session begin</li>
<li data-list-item-id="e206d478374f55cb1e944b04e8aae185c">
<strong>setMaxBreadcrumbCount(int maxBreadcrumbCount)</strong> - To change maximum limit of crash breadcrumb</li>
<li data-list-item-id="eaec47597f6aeda969cb0400e3edd59ac">
<strong>disableUnhandledCrashReporting()</strong> - To disable unhandled crash reporting</li>
<li data-list-item-id="e580be9d046be10af52fec4b7d1dc1f6a">
<strong>addCustomNetworkRequestHeaders(Map&lt;String, String&gt; customHeaderValues)</strong> - Adds custom header key/value pairs to each request.</li>
<li data-list-item-id="e28839178cc18738ae63ae0597ac02fbe">
<strong>disableAutoSendUserProperties()</strong> - Disable automatic sending of user properties on triggers: when an event recorded, during an internal tick, when a session call made.</li>
<li data-list-item-id="eba67425b6140a57aaddeaddef592db8e">
<strong>content.setZoneTimerInterval(int seconds)</strong> - How often the SDK checks for content while it is in a content zone. Default is 30 seconds, values below 15 are ignored.</li>
<li data-list-item-id="e77a1c004784e1b9c06ad57806fe8ee2d">
<strong>content.setGlobalContentCallback(ContentCallback callback)</strong> - Register a callback that is called when a content block is completed or closed.</li>
<li data-list-item-id="e147ab9dfc179e4e584c6d3ef9dd66bf9">
<strong>content.setContentUrlHandler(ContentUrlHandler handler)</strong> - Take over opening the links that content blocks and feedback widgets ask to open.</li>
</ul><h2 id="h_01HNFH7ZFRE3CKRCTZE6EZWM86">Example Integrations</h2><p><a href="https://github.com/Countly/countly-sdk-java/tree/master/app-java">app-java</a> module contains example use cases for the Countly Java SDK</p><p>- <a href="https://github.com/Countly/countly-sdk-java/blob/master/app-java/src/main/java/ly/count/java/demo/Example.java">Example</a> is a java application that covers most of the functionalities.</p><p>- <a href="https://github.com/Countly/countly-sdk-java/blob/master/app-java/src/main/java/ly/count/java/demo/BackendModeExample.java">BackendModeExample</a> is a java application of an example usage of the BackendMode</p><p><a href="https://github.com/Countly/countly-sdk-java/tree/staging/app-javafx">app-javafx</a> module contains example use cases for the Countly Java SDK with a GUI, showing feedback widgets and content through the <code>java-ui</code> artifact.</p><h2 id="h_01HD3J87NT4XC7YQ66JQ7HFTHF">SDK storage and Requests</h2><h3 id="h_01HAXVT7C5GTQ0D0HRCZ83J0VQ">Setting Event Queue Threshold</h3><p>Events get grouped together and are sent either every minute or after the unsent event count reaches a threshold. By default it is 10. If you would like to change this, call:</p><pre class="language-java">config.setEventQueueSizeToSend(6);</pre><h3 id="h_01HD3JE2GZ6PJDBWN1XWQ51JVV">Setting Maximum Request Queue Size</h3><p>The request queue is flushed when the session timer delay exceeds. If network or server are not reachable, If the number of requests in the queue reaches the setRequestQueueMaxSize limit, the oldest requests in the queue will be dropped, and the newest requests will take their place. by default request queue size is 1000. You can change this by:</p><pre class="language-java">config.setRequestQueueMaxSize(56);</pre><h2 id="h_01HD3JPGMZP46HZAJHZSPN59F2">Forcing HTTP POST</h2><p>You can force HTTP POST request for all requests by:</p><pre class="language-java">config.enableForcedHTTPPost();</pre><h2 id="h_01HAVQDM5W8GFBCZ3B8CFT5BHF">Custom HTTP Header Values</h2><p>If you want to include custom header key/value pairs in each network request sent to the Countly server, you can use the addCustomNetworkRequestHeaders method during configuration:</p><pre class="language-java">HashMap&lt;String, String&gt; customHeaderValues = new HashMap&lt;&gt;();
customHeaderValues.put("foo", "bar");

config.addCustomNetworkRequestHeaders(customHeaderValues);</pre><h2 id="h_01HAXVT7C5G91JJG8FSCXH3CJV">Custom Metrics</h2><div class="callout callout--warning"><p>This functionality is available since SDK version 22.09.1.</p></div><p>During some specific circumstances, like beginning a session or requesting remote config, the SDK is sending device metrics.</p><p>It is possible for you to either override the sent metrics (like the application version for some specific variant) or provide either your own custom metrics. If you are providing your own custom metrics, you would need your own custom plugin server-side which would interpret it appropriately. If there is no plugin to handle those custom values, they will be ignored.</p><div><pre class="language-java">Map&lt;String, String&gt; metricOverride = new HashMap&lt;&gt;();
metricOverride.put("SomeKey", "123");
metricOverride.put("_locale", "xx_yy");

Config config = new Config(COUNTLY_SERVER_URL, COUNTLY_APP_KEY, targetFolder)
  .setMetricOverride(metricOverride);

Countly.instance().init(config);</pre></div><p>For more information on the specific metric keys used by Countly, check <a href="https://support.count.ly/hc/en-us/articles/9290669873305#h_01HABT18WWYQ2QYPZY3GHZBA9B" target="_self">here</a>.</p><h2 id="h_01HABV0K6D57PGC01NJ1V3QYSB">Backend Mode</h2><p>The SDK provides a special mode to transfer data to your Countly Server, called 'Backend Mode'. This mode disables the regular API of the SDK and offers an alternative interface to record user data. This alternative approach would be useful when integrated in backend scenarios or when importing data into countly from a different source.</p><p>Data recorded with this mode is kept in memory queues and is not stored persistently. This means that any data, that was not yet sent to the server when the app is closed/killed, will be lost.</p><h3 id="h_01HABV0K6D46WXJ4FAWTKQF7HX">Enabling Backend Mode</h3><p>To enable Backend Mode you should create a config class and call <code class="language-java">enableBackendMode</code>on this object, and later you should pass it to the <code>init</code> method.</p><pre class="language-java">Config config = new Config("http://YOUR.SERVER.COM", "YOUR_APP_KEY", targetFolder)
  .enableBackendMode()
  .setRequestQueueMaxSize(500)
  .setLoggingLevel(Config.LoggingLevel.DEBUG);

Countly.instance().init(config);</pre><p>If the Backend Mode is enabled the SDK stores up to a maximum of 1000 requests by default. Then when this limit is exceeded the SDK will drop the oldest request from the queue in the memory. To change this request queue limit, call <code class="language-java">setRequestQueueMaxSize</code> on the <code class="language-java">Config</code>object before the SDK init.</p><h3 id="h_01HABV0K6DB0KK25C4P7GV0WVW">Recording Data</h3><p>In order to record data using the SDK, users are required to provide a device ID and may optionally include a timestamp, specified in milliseconds. It is important to note that the device ID is a mandatory field and cannot be set to null or omitted.</p><p>It is also worth noting that if a timestamp value is not provided or is less than 1, the SDK will automatically update the value to the current time, specified in milliseconds. This ensures that all recorded data is accurately timestamped and prevents data duplication.</p><h4 id="h_01HABV0K6DTND55NRZ3SEGS3JP">Recording an Event</h4><p><span data-preserver-spaces="true">You may record as many events as you want.</span></p><p><span data-preserver-spaces="true">There are a couple of values that can be set when recording an event.</span></p><ul>
<li data-list-item-id="e5495d94686d40ae750b402982d1216d1">
<span data-preserver-spaces="true"><strong>deviceID-</strong></span><span data-preserver-spaces="true"> Device id is mandatory, it can not be empty or null.</span>
</li>
<li data-list-item-id="e8816c1f5893ec823aad32d8430a131cc">
<span data-preserver-spaces="true"><strong>key-</strong></span><span data-preserver-spaces="true"> This is the main property which would be the identifier/name for that event. It is mandatory and it can not be empty or null.</span>
</li>
<li data-list-item-id="e17b793afa21967bade96e4bfc2dad863">
<span data-preserver-spaces="true"><strong>count -</strong></span><span data-preserver-spaces="true"> A whole positive numerical number value that marks how many times this event has happened. It is optional and if it is provided and its value is less than </span><span data-preserver-spaces="true"><strong>1</strong></span><span data-preserver-spaces="true">, SDK will automatically set it to </span><span data-preserver-spaces="true"><strong>1</strong></span><span data-preserver-spaces="true">.</span>
</li>
<li data-list-item-id="e57fff2931c1abf7c6bd33d44932f93a4">
<span data-preserver-spaces="true"><strong>sum -</strong></span><span data-preserver-spaces="true"> This value will be summed up across all events in the dashboard. It is optional you may set it <strong>null</strong>.</span>
</li>
<li data-list-item-id="e736b374e2a750bbe4c69f1c08b1cc7a7">
<span data-preserver-spaces="true"><strong>duration - </strong></span><span data-preserver-spaces="true">This value is used for recording and tracking the duration of events. Set it to </span><span data-preserver-spaces="true"><strong>0</strong></span><span data-preserver-spaces="true"> if you don't want to report any duration.</span>
</li>
<li data-list-item-id="eaaa7dc36becaeca788e27d32e3fdb939">
<span data-preserver-spaces="true"><strong>segmentation - </strong></span><span data-preserver-spaces="true">A map where you can provide custom data for your events to track additional information. It is not a mandatory field, so you may set it to </span><span data-preserver-spaces="true"><strong>null</strong></span><span data-preserver-spaces="true"> or </span><span data-preserver-spaces="true"><strong>empty</strong></span><span data-preserver-spaces="true">. It is a map that consists of key and value pairs. The accepted data types for the values are "String", "Integer", "Double", and "Boolean". All other types will be ignored.</span>
</li>
</ul><p>Example:</p><pre class="language-java">Map&lt;String, String&gt; segment = new HashMap&lt;String, String&gt;();
segment.put("Time Spent", "60");
segment.put("Retry Attempts", "60");

Countly.instance().backendM().recordEvent("device-id", "Event Key", 1, 10.5, 5, segment, 1646640780130L);
</pre><p><strong>Note: </strong>Device ID and 'key' both are mandatory. The event will not be recorded if any of these two parameters is null or empty.;</p><h4 id="h_01HABV0K6DRZ993XGKMFF29MGF">Recording a View</h4><p><span data-preserver-spaces="true">You may record views by providing the view details in segmentation with a timestamp.</span></p><p><span data-preserver-spaces="true">There are a couple of values that can be set when recording an event.</span></p><ul>
<li data-list-item-id="eb8d554f45a7625d1594c086e13273b16">
<span data-preserver-spaces="true"><strong>deviceID -</strong></span><span data-preserver-spaces="true"> Device id is mandatory, if it is null or empty data will not be recorded.</span>
</li>
<li data-list-item-id="e2963e9e37476c7a7252a6bcbace4d34d">
<span data-preserver-spaces="true"><strong>name -</strong></span><span data-preserver-spaces="true"> It is the name of the view and it must not be empty or null.</span>
</li>
<li data-list-item-id="ef7bf61fc74969e3485846adc81eab964">
<span data-preserver-spaces="true"><strong>segmentation - </strong></span><span data-preserver-spaces="true">A map where you can provide custom data for your view to track additional information. It is not a mandatory field, you may set it to </span><span data-preserver-spaces="true"><strong>null</strong></span><span data-preserver-spaces="true"> or leave it </span><span data-preserver-spaces="true"><strong>empty</strong></span><span data-preserver-spaces="true">. It is a map of key/value pairs and the accepted data types are "String", "Integer", "Double", and "Boolean". All other types will be ignored.</span>
</li>
<li data-list-item-id="e54bbdfee919803f75eef4924f2c13ba0">
<span data-preserver-spaces="true"><strong>timestamp -</strong></span><span data-preserver-spaces="true"> It is time in milliseconds. It is not mandatory, and you may set it to null.</span>
</li>
</ul><p>Example:</p><pre class="language-java">Map&lt;String, String&gt; segmentation = new HashMap&lt;String, String&gt;();
segmentation.put("visit", "1");
segmentation.put("segment", "Windows");
segmentation.put("start", "1");

Countly.instance().backendM().recordView("device-id", "SampleView", segmentation, 1646640780130L);
</pre><p><strong>Note: </strong>Device ID and 'name' both are mandatory. The view will not be recorded if any of these two parameters is null or empty.</p><h4 id="h_01HABV0K6D86BYQ81T2VGYZJKM">Recording a Crash</h4><p>To report exceptions provide the following detail:</p><ul>
<li data-list-item-id="eaaff44e34fa0a2301f0bc45faf434929">
<span data-preserver-spaces="true"><strong>deviceID -</strong></span><span data-preserver-spaces="true"> Device id is mandatory, and if it is null or not provided no data will be recorded.</span>
</li>
<li data-list-item-id="e57697a6f98fd473f18460786d9850339">
<strong>message -</strong> This is the main property which would be the identifier/name for that event. It should not be null or empty.</li>
<li data-list-item-id="eca5bf1cac571cb6b3ab2f32e95d3c6cb">
<strong>stacktrace -</strong> A string that describes the contents of the call stack. It <span data-preserver-spaces="true">is mandatory, and should not be null or empty.</span>
</li>
<li data-list-item-id="e8e06fe807780dca7d3b9c1b76b511c2f">
<span data-preserver-spaces="true"><strong>segmentation - </strong></span><span data-preserver-spaces="true">A map where you can provide custom data for your view to track additional information. It is not a mandatory field, so you may set it to </span><span data-preserver-spaces="true"><strong>null</strong></span><span data-preserver-spaces="true"> or leave it </span><span data-preserver-spaces="true"><strong>empty</strong></span><span data-preserver-spaces="true">. It is a map of key/value pairs and the accepted data types are "String", "Integer", "Double", and "Boolean". All other types will be ignored.</span>
</li>
<li data-list-item-id="e60c29ad6a87eca95c0e92ba4f724501d">
<strong>crashDetail - </strong><span data-preserver-spaces="true">It is not a mandatory field, so you may set it to </span><span data-preserver-spaces="true"><strong>null</strong></span><span data-preserver-spaces="true"> or leave it </span><span data-preserver-spaces="true"><strong>empty</strong></span><span data-preserver-spaces="true">. It is a map of key/value pairs. To know more about crash parameters, </span><a href="https://support.count.ly/hc/en-us/articles/360037753291-SDK-development-guide#01H821RTQ20M61EKN76EY6RJ84" target="_self"><span data-preserver-spaces="true">click here</span></a><span data-preserver-spaces="true">.</span><span data-preserver-spaces="true"></span>
</li>
<li data-list-item-id="e4df616f6e1eb92b1ecf25a531343babf">
<strong>timestamp -</strong> <span data-preserver-spaces="true">It is time in milliseconds. It is not mandatory, and you may set it to null.</span>
</li>
</ul><pre class="language-java">Map&lt;String, String&gt; segmentation = new HashMap&lt;String, String&gt;();
segmentation.put("login page", "authenticate request");

Map&lt;String, String&gt; crashDetails = new HashMap&lt;String, String&gt;();
crashDetails.put("_os", "Windows 11");
crashDetails.put("_os_version", "11.202");
crashDetails.put("_logs", "main page");

Countly.instance().backendM().recordException("device-id", "message", "stacktrace", segmentation, crashDetails, null);
</pre><p>You may also pass an instance of an exception instead of the message and the stack trace to record a crash.</p><p>For example:</p><pre class="language-java">Map&lt;String, String&gt; segmentation = new HashMap&lt;String, String&gt;();
segmentation.put("login page", "authenticate request");

Map&lt;String, String&gt; crashDetails = new HashMap&lt;String, String&gt;();
crashDetails.put("_os", "Windows 11");
crashDetails.put("_os_version", "11.202");
crashDetails.put("_logs", "main page");

try {
  int a = 10 / 0;
} catch(Exception e) {
  Countly.instance().backendM().recordException("device-id", e, segmentation, crashDetails, null);
}</pre><p><strong>Note: </strong>Throwable is a mandatory parameter, the crash will not be recorded if it is null.</p><h4 id="h_01HABV0K6DTQ7W3AVREGG1KVHP">Recording Sessions</h4><p>To start a session please provide the following details:</p><ul>
<li data-list-item-id="eea145370daa7f4951d2da3d527908626">
<span data-preserver-spaces="true"><strong>deviceID -</strong></span><span data-preserver-spaces="true"> Device id is mandatory, if it is null or empty data will not be recorded.</span>
</li>
<li data-list-item-id="edbc5815bd4cc88562035700fdbfa53d9">
<strong>metrics - </strong>It is a map that contains device and app information<span data-preserver-spaces="true"> as key-value pairs. </span>It can be null or empty and the accepted data type for the pairs is "String".</li>
<li data-list-item-id="efba1c45881eb2ca86e50dbd3d004ed58">
<strong>location - </strong><span data-preserver-spaces="true">It is not a mandatory field, so you may set it to </span><span data-preserver-spaces="true"><strong>null</strong></span><span data-preserver-spaces="true"> or leave it </span><span data-preserver-spaces="true"><strong>empty</strong></span><span data-preserver-spaces="true">. It is a map of key/value pairs and the accepted keys are "city", "country_code", "ip_address", and "location".</span>
</li>
<li data-list-item-id="edc0b39d7d79b173eeeecd36b9b1b8cb4">
<strong>timestamp -</strong> <span data-preserver-spaces="true">It is time in milliseconds. It is not mandatory, and you may set it to <strong>null</strong>.</span><span data-preserver-spaces="true"></span>
</li>
</ul><p>Example:</p><pre class="language-java">Map&lt;String, String&gt; metrics = new HashMap&lt;String, String&gt;();
metrics.put("_os", "Android");
metrics.put("_os_version", "10");
metrics.put("_app_version", "1.2");

Map&lt;String, String&gt; location = new HashMap&lt;String, String&gt;();
location.put("ip_address", "192.168.1.1");
location.put("city", "Lahore");
location.put("country_code", "PK");
location.put("location", "31.5204,74.3587");

Countly.instance().backendM().sessionBegin("device-id", metrics, location, 1646640780130L);
</pre><p><strong>Note:</strong> In above example '_os', '_os_version' and '_app_version' are predefined metrics keys. To know more about metrics, click <a href="https://support.count.ly/hc/en-us/articles/360037753291-SDK-development-guide#01H821RTQ2TZF21BH3ZSR8XHNW" target="_self">here.</a></p><p>To update or end a session please provide the following details:</p><ul>
<li data-list-item-id="ee77c9e2ab84c199335250e3ebb7b5a3f">
<span data-preserver-spaces="true"><strong>deviceID -</strong></span><span data-preserver-spaces="true"> Device id is mandatory, if it is null or empty no action will be taken.</span>
</li>
<li data-list-item-id="e63a4cfd89ba7a1b6a81223210e7cb045">
<strong>duration - </strong>It is the duration of a session, you may pass <strong>0</strong> if you don't want to submit a duration.</li>
<li data-list-item-id="e7becf90cd5d9c1d48c1d545f8b429fc0">
<strong>timestamp -</strong> <span data-preserver-spaces="true">It is time in milliseconds. It is not mandatory, and you may set it to <strong>null</strong>.</span>
</li>
</ul><p><span data-preserver-spaces="true">Session update:</span></p><pre class="language-java">double duration = 60;
Countly.instance().backendM().sessionUpdate("device-id", duration, null);
</pre><p>Session end:</p><pre class="language-java">double duration = 20;
Countly.instance().backendM().sessionEnd("device-id", duration, 1223456767L);
</pre><p><strong>Note:</strong> Java SDK automatically sets the duration to 0 if you have provided a value that is less than 0.</p><h4 id="h_01HABV0K6EF1ZF35KQD5VVSN6X">Recording User Properties</h4><p>If you want to record some user information the SDK lets you do so by passing data as user details and custom properties.</p><ul>
<li data-list-item-id="e5866faf33da654410fd249488441ccaf">
<span data-preserver-spaces="true"><strong>deviceID -</strong></span><span data-preserver-spaces="true"> Device id is mandatory, if it is null or empty no data will be recorded.</span>
</li>
<li data-list-item-id="ebe975cc64685def0c7572d267eaf069f">
<strong>userProperties -</strong> It is a map of key/value pairs and it should not be null or empty. The accepted data types as a value are "String", "Integer", "Double", and "Boolean". All other types will be ignored.</li>
<li data-list-item-id="eb25c7dd9e24d81666f626e629e0cfd4e">
<strong>timestamp -</strong> <span data-preserver-spaces="true">It is time in milliseconds. It is not mandatory, and you may set it to <strong>null</strong>.</span>
</li>
</ul><p>For example:</p><pre class="language-java">Map&lt;String, Object&gt; userDetail = new HashMap&lt;&gt;();
userDetail.put("name", "Full Name");
userDetail.put("username", "username1");
userDetail.put("email", "user@gmail.com");
userDetail.put("organization", "Countly");
userDetail.put("phone", "000-111-000");
userDetail.put("gender", "M");
userDetail.put("byear", "1991");

//custom detail
userDetail.put("hair", "black");
userDetail.put("height", 5.9);
userDetail.put("marks", "{$inc: 1}");

Countly.instance().backendM().recordUserProperties("device-id", userDetail, 0);
</pre><p>You may also perform certain manipulations to your custom property values, such as incrementing the current value on a server by a certain amount or storing an array of values under the same property.</p><p>For example:</p><pre class="language-java">Map&lt;String, Object&gt; operation = new HashMap&lt;&gt;();
userDetail.put("fav-colors", "{$push: black}");
userDetail.put("marks", "{$inc: 1}");

Countly.instance().backendM().recordUserProperties("device-id", userDetail, 0);
</pre><p>The keys for predefined modification operations are as follows:</p><div class="table-container">
<figure class="wysiwyg-table wysiwyg-table-align-left" style="width: 427px;"><table>
<thead><tr>
<th style="text-align: center; width: 86.0938px;">Key</th>
<th style="text-align: center; width: 333.906px;">Description</th>
</tr></thead>
<tbody>
<tr>
<td style="width: 78.0938px;">$inc</td>
<td style="width: 325.906px;">increment used value by 1</td>
</tr>
<tr>
<td style="width: 78.0938px;">$mul</td>
<td style="width: 325.906px;">multiply value by the provided value</td>
</tr>
<tr>
<td style="width: 78.0938px;">$min</td>
<td style="width: 325.906px;">minimum value</td>
</tr>
<tr>
<td style="width: 78.0938px;">$max</td>
<td style="width: 325.906px;">maximal value</td>
</tr>
<tr>
<td style="width: 78.0938px;">$setOnce</td>
<td style="width: 325.906px;">set value if it does not exist</td>
</tr>
<tr>
<td style="width: 78.0938px;">$pull</td>
<td style="width: 325.906px;">remove value from an array</td>
</tr>
<tr>
<td style="width: 78.0938px;">$push</td>
<td style="width: 325.906px;">insert value to an array</td>
</tr>
<tr>
<td style="width: 78.0938px;">$addToSet</td>
<td style="width: 325.906px;">insert value to an array of unique values</td>
</tr>
</tbody>
</table></figure><h4 id="h_01HABV0K6ECC7ZMFD74ME9HEWZ">Recording Direct Requests</h4>
<p>The SDK allows you to record direct requests to the server. To record a request you should provide the request data along with the device id and timestamp. Here are the details:</p>
<ul>
<li data-list-item-id="e49491851e51b90555b6a0a788a0b9f7f">
<span data-preserver-spaces="true"><strong>deviceID -</strong></span><span data-preserver-spaces="true"> Device id is mandatory, so if it is null or empty no data will be recorded.</span>
</li>
<li data-list-item-id="eb8fc0fab0abbc6a75875ab07d0e342f4">
<strong>requestData -</strong> It is a map of key/value pairs and it should not be null or empty. The accepted data type for the value is "String".</li>
<li data-list-item-id="eb7e89807a07118452ca9d32b7d137c5e">
<strong>timestamp -</strong> <span data-preserver-spaces="true">It is time in milliseconds. It is not mandatory, and you may set it to <strong>null</strong>.</span>
</li>
</ul>
<p>For example:</p>
<pre class="language-java">Map&lt;String, String&gt; requestData = new HashMap&lt;&gt;();
requestData.put("device_id", "device-id-2");
requestData.put("timestamp", "1646640780130");
requestData.put("key-name", "data");

Countly.instance().backendM().recordDirectRequest("device-id-1", requestData, 1646640780130L);
</pre>
<p><span data-preserver-spaces="true">Values in the 'requestData' map will override the base request's respective values. In the above example, 'timestamp' and 'device_id' will be overridden by their respective values in the base request.</span></p>
<p><span data-preserver-spaces="true"><strong>Note:</strong></span><span data-preserver-spaces="true"> 'sdk_name', 'sdk_version', and 'checksum256' are protected by default and their values will not be overridden by 'requestData'.</span><span data-preserver-spaces="true"></span></p>
<h3 id="h_01HABV0K6EKZG5YRJH47E2DY3Q">Getting the Request Queue Size</h3>
<p>In case you would like to get the size of the request queue, you can use:</p>
<pre class="language-java">int queueSize = Countly.instance().backendM().getQueueSize();</pre>
<p>It will return the number of requests in the memory request queue.</p>
<h2 id="h_01JCGJPB284JKKATCKB43SNF5Y">Extended Device ID Management</h2>
<p>The SDK allows you to change the Device ID at any point in time. You can use any of the following two methods to changing the Device ID, depending on your needs.</p>
<p class="anchor-heading"><strong>Changing Device ID with server merge</strong></p>
<p>In case your application authenticates users, you might want to change the ID to the one in your backend after he has logged in. This helps you identify a specific user with a specific ID on a device he logs in, and the same scenario can also be used in cases this user logs in using a different way. In this case, any data stored in your Countly server database associated with the current device ID will be transferred (merged) into the user profile with the device id you specified in the following method call:</p>
<pre class="language-java">Countly.instance().deviceId().changeWithMerge("New Device Id");</pre>
<p class="anchor-heading"><strong>Changing Device ID without server merge</strong></p>
<p>You might want to track information about another separate user that starts using your app (changing apps account), or your app enters a state where you no longer can verify the identity of the current user (user logs out). In that case, you can change the current device ID to a new one without merging their data. You would call:</p>
<pre class="language-java">Countly.instance().deviceId().changeWithoutMerge("New Device Id");</pre>
<p>Doing it this way, will not merge the previously acquired data with the new id.</p>
<p>Do note that every time you change your deviceId without a merge, it will be interpreted as a new user. Therefore implementing id management in a bad way could inflate the users count by quite a lot.</p>
<h1 id="h_01HD3EHQ4A3HMEJSF4YP4CBZ8P">FAQ</h1>
<h2 id="h_01HD3EJBRFM3FJ0F1P3K172TZV">Where Does the SDK Store the Data?</h2>
<p>The Countly Java SDK stores data in a directory/file structure. All SDK-related files are stored inside the directory given with <strong>sdkStorageRootDirectory</strong> parameter to the Config class during init. The SDK creates files for sessions, users, event queues, requests, crashes, and JSON storage to keep the device ID, migration version, etc.</p>
<h2 id="h_01HD3F2TTEZ5KF3H2MDYA7CF9B">What Information Is Collected by the SDK?</h2>
<p>The data that SDKs gather to carry out their tasks and implement the necessary functionalities is mentioned in <a href="https://support.count.ly/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HJ5MD0WB97PA9Z04NG2G0AKC">here</a>. It is saved locally before any of it is transferred to the server.</p>
</div>