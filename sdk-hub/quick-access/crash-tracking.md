---
title: "Crash Tracking"
id: 21694463321756
url: https://support.countly.com/hc/en-us/articles/21694463321756-Crash-Tracking
section: "Quick Access"
edited_at: 2026-11-30T08:57:09Z
---

<div class="callout callout--info"><p>This integration guide includes selected snippets from the SDK spec documentation. For more detail, always check the spec documentation of your specific SDK.</p></div><p>You can send information about errors and crashes you experience in you application to your Countly server to investigate them later.</p><p>To understand how you can leverage Crashes in your dashboard, check the guide below:</p><div class="card-grid">
    <a href="https://support.countly.com/hc/en-us/articles/4404213566105" class="card-link" target="_blank" rel="noopener noreferrer">
      <div class="card">
        <div class="card-icon">
          <em class="fa-solid fa-person-falling-burst"></em>
        </div>
        <p class="card-text">Crashes &amp; Errors</p>
      </div>
    </a>
  </div><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Web</span> <span class="tabs-link">Android</span> <span class="tabs-link">iOS</span> <span class="tabs-link">Swift</span> <span class="tabs-link">Node</span> <span class="tabs-link">Flutter</span> <span class="tabs-link">HarmonyOS</span> <span class="tabs-link">React Native</span> <span class="tabs-link">Windows</span> <span class="tabs-link">Unity</span> <span class="tabs-link">Java</span> <span class="tabs-link">C++</span> <span class="tabs-link">GTM</span> <span class="tabs-link">API Call</span>
</div>
<div class="tab"></div>
<div class="tab is-hidden"></div>
<div class="tab is-hidden"></div>
<div class="tab is-hidden"></div>
<div class="tab is-hidden"></div>
<div class="tab is-hidden"></div>
<div class="tab is-hidden"></div>
<div class="tab is-hidden"></div>
<div class="tab is-hidden"></div>
<div class="tab is-hidden"></div>
<div class="tab is-hidden"></div>
<div class="tab is-hidden"></div>
<div class="tab is-hidden"></div>
<div class="tab is-hidden"></div>
<div class="tab is-hidden"></div>
</div><hr><h2 id="h_01K2M9ZBP8MCX3V8BK15G040MY">Handled Error Reporting</h2><p>These are anticipated errors handled within your application without causing any crashes (non fatal).</p><div class="automated-tab-item-generated-0"><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">try{
  ...
}
catch(ex){
  Countly.q.push(['log_error', ex, {"custom key":"custom value"}]);
}</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">try{
  ...
}
catch(ex){
  Countly.log_error(ex, {"custom key":"custom value"});
}</code></pre></div>
</div></div><div class="automated-tab-item-generated-1"><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().crashes().recordHandledException(Exception exception);</code></pre></div><div class="automated-tab-item-generated-2"><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-objectivec">NSException* myException = [NSException exceptionWithName:@"MyException" reason:@"MyReason" userInfo:@{@"custom key":@"custom value"}];

[Countly.sharedInstance recordException:myException];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift">let myException : NSException = NSException.init(name:NSExceptionName(rawValue: "MyException"), reason:"MyReason", userInfo:["custom key":"custom value"])

Countly.sharedInstance().record(myException)</code></pre></div>
</div></div><div class="automated-tab-item-generated-3"><pre class="wysiwyg-code-block"><code class="language-swift">let exception = NSException(name: NSExceptionName("MyException"), reason: "MyReason", userInfo: ["custom key": "custom value"])
Countly.shared.crashes.recordException(exception)</code></pre></div><div class="automated-tab-item-generated-4"><pre class="wysiwyg-code-block"><code class="language-javascript">try{
  ...
}
catch(ex){
  Countly.log_error(ex);
}</code></pre></div><div class="automated-tab-item-generated-5"><pre class="wysiwyg-code-block"><code class="language-java">Countly.logException(String exception, bool nonfatal, [Map&lt;String, Object&gt; segmentation])</code></pre></div><div class="automated-tab-item-generated-6"><pre class="wysiwyg-code-block"><code class="language-typescript">try {
  ...
} catch (e) {
  await Countly.sharedInstance().crashes.recordHandledException(e as Error, { 'custom key': 'custom value' });
}</code></pre></div><div class="automated-tab-item-generated-7"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.logException(stack, nonfatal, customSegments);</code></pre></div><div class="automated-tab-item-generated-8"><pre class="wysiwyg-code-block"><code class="language-csharp">Dictionary&lt;string, string&gt; customInfo = new Dictionary&lt;string, string&gt;{
  { "custom key", "custom value" }
};

try {
  ...
} catch (Exception ex) {
  Countly.RecordException(ex.Message, ex.StackTrace, customInfo, false);
}</code></pre></div><div class="automated-tab-item-generated-9"><pre class="wysiwyg-code-block"><code class="language-csharp">await Countly.Instance.CrashReports.SendCrashReportAsync(ex.Message, ex.StackTrace, null, false); </code></pre></div><div class="automated-tab-item-generated-10"><pre class="wysiwyg-code-block"><code class="language-java">Countly.instance().crashes().recordHandledException(Throwable t, Map&lt;String, Object&gt; segment);</code></pre></div><div class="automated-tab-item-generated-11"><pre class="wysiwyg-code-block"><code class="language-cpp">std::map&lt;std::string, std::string&gt; segmentation = {
  {"custom key", "custom value"},
};

std::map&lt;std::string, std::any="std::any"&gt; crashMetrics;

/*mandatory values*/
crashMetrics["_os"] = "Android"; # your OS info
crashMetrics["_app_version"] = "1.22";

/*any optional info*/
crashMetrics["_cpu"] = "armv7"; 

/*If you somehow can capture unhandled errors set third param to false*/
countly.crash().recordException("title", "stackTrace", true, crashMetrics, segmentation);</code></pre></div><p class="automated-tab-item-generated-12">Not supported.</p><div class="automated-tab-item-generated-13">
<pre class="wysiwyg-code-block"><code class="language-bash">curl --request POST \
  --url 'https://YOUR_SERVER/i?app_key=APP_KEY&amp;device_id=DEVICE_ID' \
  --header 'Accept: application/json' \
  --header 'Content-Type: application/json' \
  --data '{
    "crash": {
      "_os": "Android",
      "_os_version": "4.1",
      "_manufacture": "Samsung",
      "_device": "Galaxy S4",
      "_resolution": "1900x1080",
      "_app_version": "2.1",
      "_cpu": "armv7",
      "_opengl": "2.1",

      "_ram_current": 1024,
      "_ram_total": 4096,
      "_disk_current": 3000,
      "_disk_total": 10240,
      "_bat": 99,
      "_orientation": "portrait",

      "_root": false,
      "_online": true,
      "_muted": false,
      "_background": false,

      "_name": "Null Pointer exception",
      "_error": "Some error stack here",
      "_nonfatal": true,
      "_logs": "logs provided here",
      "_run": 180,

      "_custom": {
        "facebook_sdk": "3.5",
        "admob": "6.5"
      }
    }
  }'
</code></pre>
<p>You should expect the response to be:</p>
<pre class="wysiwyg-code-block"><code class="language-bash"># 200
{
  "result": "Success"
}
  </code></pre>
</div><h2 id="h_01K2M9ZBP8MTA93ZYEDS59N5VY">Unhandled Error Reporting</h2><p class="automated-tab-item-generated-0 automated-tab-item-generated-1 automated-tab-item-generated-2 automated-tab-item-generated-3 automated-tab-item-generated-4 automated-tab-item-generated-5 automated-tab-item-generated-6 automated-tab-item-generated-7 automated-tab-item-generated-9 automated-tab-item-generated-10 automated-tab-item-generated-12">These are unexpected errors which stem can from your application, operating system or even hardware. These will usually result in a crash (fatal) unless they are handled with an intermediary mechanism (like a framework). These are collected automatically by SDK (if possible) after you enable the feature.</p><div class="automated-tab-item-generated-0"><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.q.push(['track_errors', {"custom key": "custom value"}])</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_errors({"custom key": "custom value"})</code></pre></div>
</div></div><div class="automated-tab-item-generated-1"><pre class="wysiwyg-code-block"><code class="language-java">config.crashes.enableCrashReporting();</code></pre></div><p class="automated-tab-item-generated-1">You can use Android SDK alongside another crash SDK. For handled errors, simply pass them to both. For unhandled errors, Android only allows one handler, though handlers can be chained. Since there's no guarantee the OS will allow enough time for all handlers to process, initialize Countly last.</p><div class="automated-tab-item-generated-2"><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-objectivec">config.features = @[CLYCrashReporting];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift">config.features = [CLYCrashReporting]</code></pre></div>
</div></div><div class="automated-tab-item-generated-3"><pre class="wysiwyg-code-block"><code class="language-swift">config.features = [.crashReporting]</code></pre></div><div class="callout callout--warning automated-tab-item-generated-1 automated-tab-item-generated-2 automated-tab-item-generated-3"><p><strong>Out of Memory (OOM) Crashes:</strong> Terminations due to low memory cannot be considered regular exceptions in iOS or Android, so it is not possible to catch and report them through standard crash handling.</p></div><div class="automated-tab-item-generated-4"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.track_errors()</code></pre></div><div class="automated-tab-item-generated-5"><pre class="wysiwyg-code-block"><code class="language-java">config.enableCrashReporting()</code></pre></div><div class="automated-tab-item-generated-6">
<pre class="wysiwyg-code-block"><code class="language-typescript">config.crashes.enableCrashReporting();</code></pre>
<p>Enabling crash reporting also installs the unhandled exception listener automatically.</p>
</div><div class="automated-tab-item-generated-7"><pre class="wysiwyg-code-block"><code class="language-javascript">config.enableCrashReporting();</code></pre></div><p class="automated-tab-item-generated-8">Not supported.</p><div class="automated-tab-item-generated-9 automated-tab-item-generated-10"><p>Enabled by default. Can be disabled via:</p></div><pre class="automated-tab-item-generated-9 wysiwyg-code-block"><code class="language-java">config.DisableAutomaticCrashReporting();</code></pre><pre class="automated-tab-item-generated-10 wysiwyg-code-block"><code class="language-java">config.disableUnhandledCrashReporting();</code></pre><p class="automated-tab-item-generated-11">Not supported.</p><div class="automated-tab-item-generated-12">
<p>Unhandled error tracking can be enabled from initialization template:</p>
<p><img src="https://support.countly.com/hc/article_attachments/21737915872796" width="500" height="500"></p>
</div><div class="automated-tab-item-generated-13">
<p>Same with handled errors but to report an error as unhandled, set the <code>_nonfatal</code> parameter to <code>false</code>. </p>
<pre class="wysiwyg-code-block"><code class="language-bash">curl --request POST \
  --url 'https://YOUR_SERVER/i?app_key=APP_KEY&amp;device_id=DEVICE_ID' \
  --header 'Accept: application/json' \
  --header 'Content-Type: application/json' \
  --data '{
    "crash": {
      ...
      "_nonfatal": true,
      ...
    }
  }'
</code></pre>
<p>You should expect the response to be:</p>
<pre class="wysiwyg-code-block"><code class="language-bash"># 200
{
  "result": "Success"
}
  </code></pre>
</div><p class="automated-tab-item-generated-0 automated-tab-item-generated-1 automated-tab-item-generated-2 automated-tab-item-generated-3 automated-tab-item-generated-4 automated-tab-item-generated-5 automated-tab-item-generated-6 automated-tab-item-generated-7 automated-tab-item-generated-8 automated-tab-item-generated-9 automated-tab-item-generated-10 automated-tab-item-generated-11 automated-tab-item-generated-12">If you want to learn more about the feature integration and settings, have a look at the SDK documentation below:</p><div class="automated-tab-item-generated-0">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037441932#h_01HABTQ4378NGJPGEYQX8X1CWZ" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-js"></em>
          </div>
          <p class="card-text">Crash Reporting</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-1">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037754031#h_01HAVQDM5SSRZASQPBFV5YG0QV" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-android"></em>
          </div>
          <p class="card-text">Crash Reporting</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-2">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RNQ5ESJGQW3FFQBDHV" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M 15 3 C 8.3845336 3 3 8.3845336 3 15 L 3 35 C 3 41.615466 8.3845336 47 15 47 L 35 47 C 41.615466 47 47 41.615466 47 35 L 47 15 C 47 8.3845336 41.615466 3 35 3 L 15 3 z M 15 5 L 35 5 C 40.534534 5 45 9.465466 45 15 L 45 35 C 45 40.534534 40.534534 45 35 45 L 15 45 C 9.4654664 45 5 40.534534 5 35 L 5 15 C 5 9.4654664 9.4654664 5 15 5 z M 11.615234 18.066406 C 10.912234 18.066406 10.394531 18.567563 10.394531 19.226562 C 10.394531 19.876563 10.912234 20.376953 11.615234 20.376953 C 12.318234 20.376953 12.837891 19.876562 12.837891 19.226562 C 12.837891 18.567562 12.318234 18.066406 11.615234 18.066406 z M 22.037109 18.636719 C 18.398109 18.636719 16.113281 21.18525 16.113281 25.28125 C 16.113281 29.36825 18.354109 31.933594 22.037109 31.933594 C 25.711109 31.933594 27.943359 29.35925 27.943359 25.28125 C 27.943359 21.19425 25.693109 18.637719 22.037109 18.636719 z M 34.966797 18.636719 C 32.198797 18.636719 30.351562 20.139437 30.351562 22.398438 C 30.351562 24.261437 31.397406 25.37025 33.691406 25.90625 L 35.326172 26.302734 C 37.005172 26.697734 37.744141 27.277141 37.744141 28.244141 C 37.744141 29.369141 36.583953 30.185547 35.001953 30.185547 C 33.306858 30.185547 32.128927 29.421639 31.960938 28.21875 L 30.007812 28.21875 C 30.148813 30.48675 32.037609 31.935547 34.849609 31.935547 C 37.855609 31.935547 39.736328 30.416234 39.736328 27.990234 C 39.736328 26.083234 38.6645 25.027875 36.0625 24.421875 L 34.666016 24.078125 C 33.014016 23.691125 32.345703 23.172578 32.345703 22.267578 C 32.345703 21.124578 33.383453 20.378906 34.939453 20.378906 C 36.416453 20.378906 37.434141 21.106391 37.619141 22.275391 L 39.535156 22.275391 C 39.421156 20.139391 37.541797 18.636719 34.966797 18.636719 z M 22.037109 20.472656 C 24.446109 20.472656 25.931641 22.33725 25.931641 25.28125 C 25.931641 28.20725 24.445109 30.097656 22.037109 30.097656 C 19.603109 30.097656 18.126953 28.20825 18.126953 25.28125 C 18.126953 22.33725 19.646109 20.473656 22.037109 20.472656 z M 10.675781 22.056641 L 10.675781 31.626953 L 12.556641 31.626953 L 12.556641 22.056641 L 10.675781 22.056641 z"></path></svg>
          </div>
          <p class="card-text">Crash Reporting</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-3">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNDMRMXZJ6W45SP4JQ42" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-swift"></em>
          </div>
          <p class="card-text">Crash Reporting</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-4">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037442892#h_01HABTSEDF3VWA2BT8QJQH6NJ7" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-node-js"></em>
          </div>
          <p class="card-text">Crash Reporting</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-5">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ5G76N9W9XM7JACE5B" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M 27 3 A 1.0001 1.0001 0 0 0 26.292969 3.2929688 L 5.2929688 24.292969 A 1.0001 1.0001 0 0 0 5.2929688 25.707031 L 11.292969 31.707031 A 1.0001 1.0001 0 0 0 12.707031 31.707031 L 39.707031 4.7070312 A 1.0001 1.0001 0 0 0 39 3 L 27 3 z M 27.414062 5 L 36.585938 5 L 12 29.585938 L 7.4140625 25 L 27.414062 5 z M 28 22 A 1.0001 1.0001 0 0 0 27.292969 22.292969 L 15.292969 34.292969 A 1.0001 1.0001 0 0 0 15.292969 35.707031 L 21.292969 41.707031 L 27.292969 47.707031 A 1.0001 1.0001 0 0 0 28 48 L 40 48 A 1.0001 1.0001 0 0 0 40.707031 46.292969 L 29.414062 35 L 40.707031 23.707031 A 1.0001 1.0001 0 0 0 40 22 L 28 22 z M 28.414062 24 L 37.585938 24 L 22 39.585938 L 17.414062 35 L 28.414062 24 z M 28 36.414062 L 37.585938 46 L 28.414062 46 L 23.414062 41 L 28 36.414062 z"></path></svg>
          </div>
          <p class="card-text">Crash Reporting</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-6">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/27089854037276#h_01HND_CRASH" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 129.17021 129.38348" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" fill-rule="evenodd" d="M 27.970238,0 H 101.199972 A 27.970238,27.970238 0 0 1 129.17021,27.970238 V 101.413242 A 27.970238,27.970238 0 0 1 101.199972,129.38348 H 27.970238 A 27.970238,27.970238 0 0 1 0,101.413242 V 27.970238 A 27.970238,27.970238 0 0 1 27.970238,0 Z M 31.65583,29.59777 h 5.66207 v 11.60196 h 12.62432 v -11.60196 h 5.66207 v 29.04547 h -5.66207 v -12.25103 h -12.62432 v 12.25103 h -5.66207 z M 70.87079,29.59777 h 5.57819 l 9.18513,15.37462 h 0.33553 l 9.18514,-15.37462 h 5.62013 v 29.04547 h -5.62013 v -14.31991 l 0.33553,-4.86795 h -0.33553 l -7.63331,13.02178 h -3.39724 l -7.67525,-13.02178 h -0.33553 l 0.33553,4.86795 v 14.31991 h -5.57819 z M 86.24355,100.37847 q -1.97246,0 -3.77339,-0.52736 -1.80094,-0.52736 -3.30171,-1.58209 -1.50077,-1.05472 -2.61565,-2.55567 -1.11485,-1.54152 -1.75804,-3.56984 l 5.44566,-2.02831 q 0.60032,2.19058 2.1011,3.65097 1.50077,1.41982 3.94489,1.41982 0.90047,0 1.71518,-0.20284 0.85759,-0.24339 1.50077,-0.64906 0.68608,-0.44623 1.072,-1.09529 0.3859,-0.64906 0.3859,-1.50095 0,-0.81133 -0.30015,-1.46039 -0.30015,-0.64906 -1.02911,-1.21699 -0.68606,-0.56792 -1.84381,-1.09529 -1.11485,-0.52736 -2.78716,-1.09529 l -1.88667,-0.64906 q -1.24352,-0.40566 -2.5299,-1.09529 -1.24349,-0.68962 -2.2726,-1.66321 -1.0291,-0.9736 -1.71517,-2.27172 -0.6432,-1.33869 -0.6432,-3.0019 0,-1.70379 0.68608,-3.16418 0.72894,-1.50095 2.01532,-2.59624 1.32928,-1.13585 3.13019,-1.74435 1.84382,-0.64906 4.07354,-0.64906 2.31549,0 3.98778,0.60849 1.71518,0.56793 2.87292,1.50096 1.20062,0.89246 1.92957,1.98775 0.72895,1.09529 1.07198,2.06888 l -5.10264,2.02831 q -0.42879,-1.21699 -1.58653,-2.19058 -1.11487,-0.97359 -3.08732,-0.97359 -1.8867,0 -3.13019,0.85189 -1.2435,0.81133 -1.2435,2.15002 0,1.29812 1.20063,2.23114 1.20062,0.89246 3.81627,1.74435 l 1.92956,0.6085 q 1.84381,0.60849 3.34459,1.41982 1.54365,0.77076 2.61564,1.86605 1.11486,1.09529 1.67228,2.51511 0.60032,1.37925 0.60032,3.20474 0,2.27171 -0.98622,3.93493 -0.94335,1.62265 -2.44413,2.67737 -1.50078,1.05473 -3.38746,1.58209 -1.88671,0.52736 -3.68762,0.52736 z M 43.64597,100.37847 q -3.16459,0 -5.89404,-1.17642 -2.68989,-1.17642 -4.66775,-3.20474 -1.97788,-2.06888 -3.12503,-4.82739 -1.10761,-2.79907 -1.10761,-5.96324 0,-3.16418 1.10761,-5.92268 1.14715,-2.79908 3.12503,-4.82739 1.97786,-2.06888 4.66775,-3.24531 2.72945,-1.17642 5.89404,-1.17642 3.16457,0 5.85447,1.17642 2.72946,1.17643 4.70732,3.24531 1.97787,2.02831 3.08547,4.82739 1.14716,2.7585 1.14716,5.92268 0,3.16417 -1.14716,5.96324 -1.1076,2.75851 -3.08547,4.82739 -1.97786,2.02832 -4.70732,3.20474 -2.6899,1.17642 -5.85447,1.17642 z m 0,-5.19248 q 1.97786,0 3.67883,-0.7302 1.74051,-0.73019 3.00634,-2.02831 1.3054,-1.29812 2.01743,-3.12361 0.75158,-1.86605 0.75158,-4.09719 0,-2.23115 -0.75158,-4.05663 -0.71203,-1.86605 -2.01743,-3.16418 -1.26583,-1.29812 -3.00634,-2.02831 -1.70097,-0.73019 -3.67883,-0.73019 -1.97787,0 -3.71839,0.73019 -1.70096,0.73019 -3.00635,2.02831 -1.26583,1.29813 -2.01742,3.16418 -0.71204,1.82548 -0.71204,4.05663 0,2.23114 0.71204,4.09719 0.75159,1.82549 2.01742,3.12361 1.30539,1.29812 3.00635,2.02831 1.74052,0.7302 3.71839,0.7302 z M 32.86755,103.12624 h 21.247927 v 4.9444861 h -21.247927 z"></path></svg>
          </div>
          <p class="card-text">Crash Reporting</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-7">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037813231#h_01HAVQNJQQ54VGN5SK3J9YZYCN" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-react"></em>
          </div>
          <p class="card-text">Crash Reporting</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-8">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037754691#h_01HABTXQF82Z61FH639NC5FGSV" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-windows"></em>
          </div>
          <p class="card-text">Crash Reporting</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-9">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037813851#h_01HABTZ31464JJFMECCZEH8F4C" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-unity"></em>
          </div>
          <p class="card-text">Crash Reporting</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-10">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037813891#h_01HD1AJNNA11E9NMY0K0S5B3XN" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-java"></em>
          </div>
          <p class="card-text">Crash Reporting</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-11">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/4416163384857#h_01HABV267T02RKF3WAAXMPRWKS" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M 25 2 C 24.285156 2 23.574219 2.179688 22.933594 2.539063 L 6.089844 12.003906 C 4.808594 12.726563 4 14.074219 4 15.535156 L 4 34.464844 C 4 35.929688 4.808594 37.277344 6.089844 38 L 22.933594 47.460938 C 24.214844 48.183594 25.785156 48.183594 27.066406 47.460938 L 43.910156 38 C 45.195313 37.277344 46 35.925781 46 34.464844 L 46 15.535156 C 46 14.074219 45.191406 12.726563 43.910156 12.003906 L 27.066406 2.539063 C 26.425781 2.179688 25.714844 2 25 2 Z M 25 4 C 25.375 4 25.753906 4.09375 26.089844 4.28125 L 42.933594 13.746094 C 43.601563 14.125 44 14.804688 44 15.535156 L 44 24 L 42 24 L 42 22 L 40 22 L 40 24 L 38 24 L 38 26 L 40 26 L 40 28 L 42 28 L 42 26 L 44 26 L 44 34.464844 C 44 35.195313 43.601563 35.875 42.929688 36.253906 L 26.089844 45.71875 C 25.417969 46.09375 24.582031 46.09375 23.910156 45.71875 L 7.070313 36.253906 C 6.398438 35.875 6 35.199219 6 34.464844 L 6 15.535156 C 6 14.804688 6.398438 14.125 7.070313 13.746094 L 23.910156 4.28125 C 24.246094 4.09375 24.625 4 25 4 Z M 25 12 C 17.839844 12 12 17.839844 12 25 C 12 32.160156 17.839844 38 25 38 C 29.089844 38 32.886719 36.09375 35.339844 32.863281 L 36.023438 31.960938 L 29.96875 28.453125 L 29.421875 29.046875 C 28.292969 30.28125 26.691406 31 25 31 C 21.683594 31 19 28.316406 19 25 C 19 21.683594 21.683594 19 25 19 C 26.691406 19 28.292969 19.71875 29.421875 20.953125 L 29.96875 21.546875 L 36.023438 18.039063 L 35.339844 17.136719 C 32.886719 13.90625 29.089844 12 25 12 Z M 33 22 L 33 24 L 31 24 L 31 26 L 33 26 L 33 28 L 35 28 L 35 26 L 37 26 L 37 24 L 35 24 L 35 22 Z"></path></svg>
          </div>
          <p class="card-text">Crash Reporting</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-12">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/26404933988121#h_01HHNRWK1D3WCXZW2H3WQKGX42" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 48 48" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M44.945,21.453L26.547,3.055c-1.404-1.404-3.689-1.404-5.094,0L3.055,21.453 c-1.404,1.404-1.404,3.689,0,5.094l18.398,18.398c0.702,0.702,1.625,1.053,2.547,1.053s1.845-0.351,2.547-1.053l18.398-18.398 C46.349,25.143,46.349,22.857,44.945,21.453z M24,29l-5-5l5-5l5,5L24,29z"></path></svg>
          </div>
          <p class="card-text">Crash Reporting</p>
        </div>
      </a>
    </div>
  </div><p>To turn the stack traces you collect into readable code locations, check the guide below:</p><div class="card-grid">
    <a href="https://support.countly.com/hc/en-us/articles/21316747100953#h_01HBP8F7FPH163ZP0BP3E7YGYG" class="card-link" target="_blank" rel="noopener noreferrer">
      <div class="card">
        <div class="card-icon">
          <em class="fa-solid fa-magnifying-glass"></em>
        </div>
        <p class="card-text">Uploading the Symbol File</p>
      </div>
    </a>
  </div><style>
    /* Cards: keep the theme's look and the whole-card click target if the editor moves the link inside the card */
    .card-grid > .card { flex: 1 1 calc(50% - 16px); max-width: calc(50% - 16px); box-sizing: border-box; position: relative; }
    .card-grid.three-cols > .card { flex: 1 1 calc(33.333% - 16px); max-width: calc(33.333% - 16px); }
    .card-icon a, .card-icon a:hover, .card-icon a:focus { color: inherit; text-decoration: none; }
    .card-text a, .card-text a:hover, .card-text a:focus { color: var(--color-text-primary, #333); text-decoration: none; }
    .card-text a::after { content: ""; position: absolute; top: 0; right: 0; bottom: 0; left: 0; }
    @media (max-width: 768px) {
      .card-grid > .card { flex: 1 1 100%; max-width: 100%; }
    }
  </style>