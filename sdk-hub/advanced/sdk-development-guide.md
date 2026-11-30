---
title: "SDK Development Guide"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-09T10:30:07Z
---

<p>Would you like to develop a new SDK for Countly? Then this guide is for you. Before starting, bear in mind that there are a lot of SDKs that Countly has already developed. Please check whether the SDK you are going to develop is not already available.</p><h1 id="h_01CONVENTIONS">Conventions</h1><p>These rules apply to every method and feature in this guide. The feature sections state only what differs from them.</p><ul>
<li data-list-item-id="eb242e083a3cbb8b0e926ad7f89e1550e">
<strong>Method descriptions</strong> - each method shows its signature, then its valid values when they need more than the rules below, then its logic. A config method is an option of the config object (see Init Configuration); an instance method is a call on an initialized SDK. Function and argument names are examples (see General SDK Structure Overview).</li>
<li data-list-item-id="e6cc72dc4a31849b4eb9154ac851705f8">
<strong>Required values</strong> - the main value of a call must be valid: a key, name, ID or URL is a non-null, non-empty string, and the exception, callback, list or map that a method records, sets or registers is not null. A call with an invalid required value is ignored with a warning; a method that returns a value then returns null, or the platform's empty value. No public method throws. The server URL and the app key are the exception: a missing or invalid one is an error, because the SDK can't work without it (see Log Levels).</li>
<li data-list-item-id="e0ad01ce3a82d34697c83f2c42f51e051">
<strong>Optional values</strong> - other parameters, such as segmentation maps and callbacks passed to a call, may be null, which means "not given". In a list of keys or names, an invalid item is ignored with a warning, and the other items are used.</li>
<li data-list-item-id="e0785250b203c0605394d706ad237c5bd">
<strong>Segmentation values</strong> - segmentation and similar maps accept strings, numbers, booleans and arrays of those. Other value types are removed with a warning. The internal limits apply (see SDK Internal Limits).</li>
<li data-list-item-id="e4ac5cd5235c41ad3bee55b078757228e">
<strong>Consent</strong> - while consent is required, a feature's calls need that feature's consent, named in its Consent part. Without it, a call is ignored with a log, and a callback it was given gets an error.</li>
<li data-list-item-id="eda6c999814af269ceefc1245236f3216">
<strong>Offline mode</strong> - data recorded in offline mode is queued under a placeholder device ID and sent when offline mode ends. Calls that need an answer from the server, such as downloads, content and feedback widgets, don't run, and a callback they were given gets an error. Methods that differ say so (see Device ID Management).</li>
<li data-list-item-id="e4e64c40d51feba67a3a37c60f33a9b76">
<strong>Before init and after halt</strong> - calls follow the rule for calls before init (see Initialization in General SDK Structure Overview).</li>
<li data-list-item-id="e49b022f4b0a2eb539909b9abf8ab7cf5">
<strong>Bridge SDKs</strong> - an SDK that wraps a native SDK offers the same calls and passes them on (see Bridge SDKs in SDK Specifics).</li>
<li data-list-item-id="ee3ac6d9b99aa693c207ecc7ea83567dd">
<strong>Request examples</strong> - every request is a POST with its parameters in the body (see Using GET or POST). The curl examples show only the request's own parameters: each request also carries the base request parameters (see Making Requests) and, when a salt is set, the checksum. curl sends <code>--data</code> as an "application/x-www-form-urlencoded" POST by itself.</li>
</ul><h1 id="01H821RTQ1G58MJXF4JFX5HVF5">Integration</h1><h2 id="01H821RTQ15HRMMKHQY49NFYV8">Initialization</h2><p>To start making requests to the server, the SDK needs 3 things: the URL of the server where it will make requests, the app key of the app it reports to, and a device ID that identifies this device or user. The server URL and the app key must be given by the developer. The device ID may be given by the developer; if it is not, the SDK generates one.</p><p>A problem in this setup must never stop the app. When a required value is missing or invalid, the SDK logs an error and does not start: it does not throw. Every later call to the SDK is then ignored with a warning log, and the app keeps working without analytics.</p><p><strong>Server URL</strong> - The SDK needs to let the developer specify the URL of the server where their Countly instance is installed. This URL is used for all requests. The SDK must validate the server URL during init:</p><ul>
<li data-list-item-id="e028129ee13d89683fd93d9c7345e2fc9">The URL must be non-null, non-empty, and a valid absolute URL with an "http" or "https" scheme. Otherwise the SDK logs an error and does not start.</li>
<li data-list-item-id="e19a12705c70ee917609082480689a6d0">Trailing "/" characters must be removed automatically, with a warning log, so that endpoint paths such as "/i" and "/o/sdk" can be appended safely.</li>
<li data-list-item-id="e866d0edd951409cfa48c26d3cf374b4f">If certificate or public key pinning is enabled, the URL must use "https". A URL with "http" is then treated as invalid: the SDK logs an error that explains why and does not start.</li>
</ul><p><strong>App Key</strong> - The app key must be provided by the developer. It identifies the dashboard application that the data belongs to. The app is created on the Countly server, and after creation the server shows its app key. The same app key is used for the same app on different platforms. The app key must be non-null and non-empty, and it must not be a placeholder from the integration snippet or code generator output, such as "YOUR_APP_KEY", because data sent with it is lost. Otherwise the SDK logs an error and does not start.</p><p><strong>Device ID</strong> - A device ID is required to uniquely identify a device or user. The developer may provide one in the config, for example their own user ID. If the developer does not provide one, the SDK must generate a random identifier (a UUID is recommended) and store it persistently, so that the same device keeps the same ID across app starts. Do not use advertising identifiers or hardware identifiers as the default device ID: they need user permission or are restricted by app store and privacy rules on most platforms, and they can be reset or shared across apps. A device ID stored by an earlier run takes precedence over the one given in the config, unless the developer asks to clear the stored ID. The SDK can also start without a real ID in offline mode. All these cases are described in <a href="#h_01GYC4S9JM2F2WDDFSBEF2TBJ0" target="_self">Device ID Management</a>, and the exact init behavior is in its <a href="#h_01GYC5WK7X17JTDEJEWMYFTYSA" target="_self">init rule</a>.</p><p><strong>Platform-specific fields</strong> - Some platforms need more than these 3 values, for example the application context on Android. If a required platform field is missing, the SDK logs an error and does not start.</p><h2 id="01H821RTQ1NM9W4N116BKF3FAW">Init Configuration</h2><p>The SDK takes a config (configuration) object at init. Every initial setting, including the tweakables such as queue sizes and thresholds, is set through it, rather than with calls made before init. Feature options can be grouped in sub-config objects, for example <code>CountlyConfig.crashes</code>, <code>CountlyConfig.views</code>, <code>CountlyConfig.apm</code>, <code>CountlyConfig.content</code> and <code>CountlyConfig.sdkInternalLimits</code>.</p><p>The SDK reads the config object once, during init. Changing the config object after init must have no effect; values the SDK keeps (for example custom headers) should be copied at init. If a value must be changeable while the SDK runs, provide a separate runtime method for it.</p><p>Values in the config object are not always final. The server can override several of them through <a href="#h_01JRT094QEGTG0BXBN2MTT82D7" target="_self">SDK Behavior Settings</a>, with this order of precedence: SDK default &lt; value set by the developer in the config &lt; behavior settings given by the developer in the config &lt; behavior settings received from the server and stored. The options below name the behavior setting key that can override them, where there is one.</p><p><strong>Invalid values</strong> - a config value of the wrong type, or outside an option's valid range, is ignored with a warning, and the option keeps the value it had: the default, unless it was set before. The SDK never raises, lowers or cuts a value to make it fit. Values from SDK Behavior Settings are checked the same way, but an invalid server value counts as missing: the developer's value, or the default, applies, not the previous server value (see SDK Behavior Settings). The SDK internal limits follow the same rules (see SDK Internal Limits).</p><p>For more information about the values that can be sent to the server, see the API reference below:</p><div class="card-grid"><div class="card">
<div class="card-icon"><a href="https://api.count.ly/api/core/bulk/ingestion" target="_blank" rel="noopener noreferrer"><em class="fa-solid fa-code"></em></a></div>
<p class="card-text"><a class="card-link" href="https://api.count.ly/api/core/bulk/ingestion" target="_blank" rel="noopener noreferrer">API Reference</a></p>
</div></div><h3 id="h_01INIT_CONFIG_NETWORKING">Networking Configuration</h3><p>The following config options control how the SDK communicates with the server. All requests are sent as POST (see "Using GET or POST" in SDK Storage and Requests), so there is no option to choose the HTTP method. The request drop age, the failed-request cool-down and the salt are in the table below.</p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.addCustomNetworkRequestHeaders(headers: Map&lt;String, String&gt;)</code></pre><p><strong>Logic:</strong> Adds custom HTTP header key/value pairs to every request sent to the server. Useful for authentication or for routing through proxies. The SDK copies the map during init, so changing the map afterwards has no effect. To change headers while the SDK runs (for example to rotate a token), expose a runtime method such as requestQueue().addCustomNetworkRequestHeaders(headers).</p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.enablePublicKeyPinning(certificates: String[])</code></pre><p><strong>Logic:</strong> Enables SSL public key pinning. The SDK will only accept a server connection if the public key of the server's SSL certificate matches the public key of one of the provided certificates. Each certificate is the base64 text between "-----BEGIN CERTIFICATE-----" and "-----END CERTIFICATE-----", without line breaks. The server URL must use "https" (see Initialization). On platforms where certificates are usually bundled with the app as files, the SDK may take the file names instead (for example DER files ending in .der, .cer or .crt).</p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.enableCertificatePinning(certificates: String[])</code></pre><p><strong>Logic:</strong> Enables SSL certificate pinning. The SDK will only accept a server connection if the server's full certificate matches one of the provided certificates. The certificate format and the "https" rule are the same as for public key pinning. Public key pinning is usually preferred, because it keeps working when the certificate is renewed with the same key.</p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.setRequestTimeoutDuration(timeout: int)</code></pre><p><strong>Logic:</strong> Sets the network request timeout in seconds, at least 1. Default is 30 seconds. Where the platform's HTTP client has separate connect and read timeouts, apply the value to both.</p><h3 id="h_01INIT_CONFIG_TWEAKABLES">SDK Tweakables</h3><p>The following config options control the SDK's timer and storage writes. The queue sizes and other thresholds are in the table below.</p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.setUpdateSessionTimerDelay(delay: int)</code></pre><p><strong>Logic:</strong> Sets the interval in seconds of the SDK's update timer. On each tick the SDK</p><ul>
<li data-list-item-id="e56eaf3314dcba98f15510b4a85fb2e70">sends a session update (session_duration) when automatic session tracking is on,</li>
<li data-list-item-id="e007e6f4c86471c7857b585aed4e41409">saves pending user profile changes,</li>
<li data-list-item-id="e2ab0055aca99080d7dfaa227c840ad0d">moves the queued events into a request,</li>
<li data-list-item-id="e11240a5cc5e0ae8d3a26885951e8ef9b">tries to send the stored requests (unless a failed-request cool-down or a backoff pause is running),</li>
<li data-list-item-id="e0771153e611eb175b67109e5d05ac8fc">persists the health check counters.</li>
</ul><p>At least 1. Default is 60 seconds; on watchOS, where apps run only briefly, 20 seconds. Server override: SDK Behavior Settings key "sui".</p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.enableExplicitStorageMode()</code></pre><p><strong>Logic:</strong> By default the SDK writes the request queue and the event queue to persistent storage on every change. This option stops those automatic writes: the queues are kept in memory and are written only when the developer gives the explicit write signal through a runtime method such as requestQueue().esWriteCachesToPersistence(). If the signal is not given at the right time, data can be lost (app killed before the write) or sent twice. Offer it only on platforms where storage writes are expensive enough to need it.</p><h3 id="h_01INIT_CONFIG_WEBVIEW">Web View UI</h3><p>Some features show server-made pages in a web view: content, feedback widgets and the legacy rating widget. These options control those web views.</p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.disableWebView()</code></pre><p><strong>Logic:</strong> Turns off every web view the SDK would create or show. Web views are allowed by default.</p><ul>
<li data-list-item-id="ed7eedfd7634f3a1277a132114ce46721">Content: the SDK doesn't enter the content zone. enterContentZone, refreshContentZone and previewContent are ignored with a warning, and the "ecz" behavior setting has no effect</li>
<li data-list-item-id="ea79bcbd5b865fe1deb81cdd32afb4b2f">Feedback widgets: presentFeedbackWidget, presentNPS, presentSurvey and presentRating show nothing, and onFinished gets an error. Getting the widget list, getting widget data and reporting a widget manually keep working, so the app can still show widgets in its own UI</li>
<li data-list-item-id="e7ce19037a72afe38730604429ae6b82c">Legacy rating widgets (presentRatingWidgetWithID) are not shown. The native star rating dialog is not a web view and keeps working</li>
<li data-list-item-id="e13b85ea28265934fd534868e748de41c">Meant for apps that don't use these features and want no web view code to run, for example to pass a security review</li>
<li data-list-item-id="ed910a1c26b8a3ba00dfbf3b4b94cacb3">A build that leaves out the web view code (the "-nw" builds, see SDK Metadata) behaves as if this option were set</li>
</ul><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.setWebviewDisplayOption(option: WebViewDisplayOption)</code></pre><p><strong>Logic:</strong> Chooses how content and feedback widgets are placed on the screen: IMMERSIVE (the default, full screen) or SAFE_AREA (inside the device's safe area). See "Display Behavior" in Content Zone.</p><h3 id="h_01INIT_CONFIG_OTHER">Options Described With Their Features</h3><p>These config options are described in the sections of their features. The table lists them so that the config object covers them all.</p><figure class="wysiwyg-table" style="width: 100%;"><table class="browser-table table--color-header options-table">
<thead><tr>
<th>Option</th>
<th>Purpose</th>
<th>Default</th>
<th>Server key</th>
<th>Described in</th>
</tr></thead>
<tbody>
<tr>
<td><code>setRequestDropAgeHours(hours: int)</code></td>
<td>Drops stored requests older than this many hours</td>
<td>0 (off)</td>
<td>dort</td>
<td><a href="#h_01REQUEST_DROP_AGE" target="_self">Request Drop by Age</a></td>
</tr>
<tr>
<td><code>setFailedRequestCooldown(seconds: int)</code></td>
<td>Wait after a failed request before it is tried again</td>
<td>60 seconds</td>
<td>-</td>
<td><a href="#h_01FAILED_REQUESTS" target="_self">Failed Requests</a></td>
</tr>
<tr>
<td><code>setParameterTamperingProtectionSalt(salt: String)</code></td>
<td>Adds the "checksum256" to every request</td>
<td>no salt</td>
<td>-</td>
<td><a href="#01H821RTQ7RN8GPAY3305Q19XS" target="_self">Parameter Tampering</a></td>
</tr>
<tr>
<td><code>setEventQueueSizeToSend(threshold: int)</code></td>
<td>Number of events that makes a request</td>
<td>100</td>
<td>eqs</td>
<td><a href="#01H821RTQ2GJ97A0QH0FE86ZBM" target="_self">Event Queue</a></td>
</tr>
<tr>
<td><code>setMaxRequestQueueSize(size: int)</code></td>
<td>Most requests the queue keeps</td>
<td>1000</td>
<td>rqs</td>
<td><a href="#01H821RTQ2CA0ARFHWBSS89BZH" target="_self">Queue Size Limit</a></td>
</tr>
<tr>
<td><code>disableGradualRequestCleaner()</code></td>
<td>Trims an overfull queue in one step</td>
<td>gradual trimming</td>
<td>-</td>
<td><a href="#01H821RTQ2CA0ARFHWBSS89BZH" target="_self">Queue Size Limit</a></td>
</tr>
<tr>
<td><code>enableManualSessionControl()</code></td>
<td>The app begins, updates and ends sessions</td>
<td>automatic sessions</td>
<td>ast</td>
<td><a href="#01H821RTQ2PBMNS9Y0ASD9A6E7" target="_self">Sessions</a></td>
</tr>
<tr>
<td><code>enableManualSessionControlHybridMode()</code></td>
<td>Manual begin and end, automatic updates</td>
<td>off</td>
<td>-</td>
<td><a href="#01H821RTQ2PBMNS9Y0ASD9A6E7" target="_self">Sessions</a></td>
</tr>
<tr>
<td><code>disableBackoffMechanism()</code></td>
<td>No pause when the server answers slowly</td>
<td>backoff on</td>
<td>bom</td>
<td><a href="#h_01JXJ9Z1GHM8QBQ1KE9BAVYVHJ" target="_self">Backoff Mechanism</a></td>
</tr>
<tr>
<td><p id="h_01INIT_CONFIG_CONSENT"><code>setRequiresConsent(required: boolean)</code></p></td>
<td>Features work only after their consent is given</td>
<td>false</td>
<td>cr</td>
<td><a href="#01H821RTQ72HHY8E4AD9NCYE8E" target="_self">User Consent</a></td>
</tr>
<tr>
<td>
<code>setConsentEnabled(featureNames: String[])</code>, <code>giveAllConsents()</code>
</td>
<td>Consent given at init</td>
<td>none</td>
<td>-</td>
<td><a href="#01H821RTQ72HHY8E4AD9NCYE8E" target="_self">User Consent</a></td>
</tr>
<tr>
<td><p id="h_01INIT_CONFIG_LOCATION"><code>setLocation(countryCode, city, gpsCoordinates, ipAddress)</code></p></td>
<td>Location values used from init on</td>
<td>none</td>
<td>lt</td>
<td><a href="#01H821RTQ54ZMXGFNVRVMWY99P" target="_self">Recording Location</a></td>
</tr>
<tr>
<td><code>disableLocation()</code></td>
<td>Starts with location tracking off</td>
<td>location on</td>
<td>lt</td>
<td><a href="#01H821RTQ54ZMXGFNVRVMWY99P" target="_self">Recording Location</a></td>
</tr>
<tr>
<td><p id="h_01INIT_CONFIG_METRICS"><code>setMetricOverride(metricOverride: Map&lt;String, String&gt;)</code></p></td>
<td>Replaces device metrics the SDK collects</td>
<td>none</td>
<td>-</td>
<td><a href="#01H821RTQ2TZF21BH3ZSR8XHNW" target="_self">Device Metrics</a></td>
</tr>
<tr>
<td><p id="h_01INIT_CONFIG_USER_PROPERTIES"><code>setUserProperties(userProperties: Map&lt;String, Object&gt;)</code></p></td>
<td>User properties saved at the end of init</td>
<td>none</td>
<td>-</td>
<td><a href="#01H821RTQ6JDWE5B09F33H03WY" target="_self">User Profiles</a></td>
</tr>
<tr>
<td>
<code>setDeviceId</code>, <code>enableOfflineMode</code>, <code>enableClearStoredDeviceId</code>
</td>
<td>Device ID at init</td>
<td>generated ID</td>
<td>-</td>
<td><a href="#h_01GYC4S9JM2F2WDDFSBEF2TBJ0" target="_self">Device ID Management</a></td>
</tr>
<tr>
<td>
<code>setLoggingEnabled</code>, <code>setLogListener</code>, <code>disableSDKLoggingInProduction</code>
</td>
<td>Console logs, log listener, logs in production builds</td>
<td>off</td>
<td>-</td>
<td><a href="#01H821RTQ1QTT7ZCDHN207MS9W" target="_self">Logging / Debug Mode</a></td>
</tr>
<tr>
<td>
<code>sdkInternalLimits</code>: <code>setMaxKeyLength</code>, <code>setMaxValueSize</code>, <code>setMaxValueSizePicture</code>, <code>setMaxSegmentationValues</code>, <code>setMaxBreadcrumbCount</code>, <code>setMaxStackTraceLinesPerThread</code>, <code>setMaxStackTraceLineLength</code>
</td>
<td>Size limits of recorded data</td>
<td>see section</td>
<td>lkl, lvs, lsv, lbc, ltlpt, ltl</td>
<td><a href="#01H821RTQ7AZ6J858BHP4883ZC" target="_self">SDK Internal Limits</a></td>
</tr>
<tr>
<td>
<code>setSDKBehaviorSettings</code>, <code>disableSDKBehaviorSettingsUpdates</code>
</td>
<td>Settings used until the server answers; no fetches</td>
<td>-</td>
<td>-</td>
<td><a href="#h_01JRT094QEGTG0BXBN2MTT82D7" target="_self">SDK Behavior Settings</a></td>
</tr>
<tr>
<td><code>disableHealthCheck()</code></td>
<td>No health check request</td>
<td>health check on</td>
<td>-</td>
<td><a href="#h_01HEALTH_CHECK" target="_self">Health Checks</a></td>
</tr>
<tr>
<td>
<code>setDirectAttribution</code>, <code>setIndirectAttribution</code>
</td>
<td>Attribution recorded at the end of init</td>
<td>none</td>
<td>-</td>
<td><a href="#01H821RTQ7QP861SSC3JS3V236" target="_self">Attribution</a></td>
</tr>
<tr>
<td>
<code>setShouldIgnoreAppCrawlers</code>, <code>setAppCrawlerNames</code> (app SDKs)</td>
<td>Creates no data on known app crawlers</td>
<td>off</td>
<td>-</td>
<td><a href="#h_01BOT_DETECTION" target="_self">Bot/Crawler Detection</a></td>
</tr>
<tr>
<td>Sub-configs: crashes, views, content, push, heatmaps, remote config, star rating, experimental, APM</td>
<td>Feature options</td>
<td>-</td>
<td>-</td>
<td>Exposed Methods of each feature</td>
</tr>
</tbody>
</table></figure><h2 id="01H821RTQ1QTT7ZCDHN207MS9W">Logging / Debug Mode</h2><p>The SDK should have a logging flag in the init config (for example <code>setLoggingEnabled(true)</code>). It is off by default. If it is enabled, the SDK prints its logs to the console. If it is not enabled, no logs are printed to the console.</p><p>This flag functions independently of the log listener and of log gathering (both described below). The table shows where a log line goes:</p><style>
    .browser-table { width: 100% !important; table-layout: fixed; border-collapse: collapse; border: none !important; }
    .browser-table th { text-align: center; border: none !important; font-size: 14px !important; padding: 12px; background: #23ad6a; color: #ffffff; }
    .browser-table th + th { border-left: 1px solid #ddd !important; }
    .browser-table td { text-align: center; border: 1px solid #ddd !important; padding: 10px; font-size: 14px; }
  </style><figure class="wysiwyg-table" style="width: 100%;"><table class="browser-table table--color-header">
<thead><tr>
<th></th>
<th>Log printed to console</th>
<th>Log printed to listener</th>
</tr></thead>
<tbody>
<tr>
<td>Nothing set</td>
<td>No</td>
<td>No</td>
</tr>
<tr>
<td>Only flag set</td>
<td>Yes</td>
<td>No</td>
</tr>
<tr>
<td>Only listener set</td>
<td>No</td>
<td>Yes</td>
</tr>
<tr>
<td>Flag and listener set</td>
<td>Yes</td>
<td>Yes</td>
</tr>
</tbody>
</table></figure><p>Other rules for the flag:</p><ul>
<li data-list-item-id="ef5dec94bb1d141941be08bf957fc7395">
<strong>Production builds</strong> - console logs of a published app can be read by other apps or by anyone with the device, and they slow the app down. Where the platform can tell a debug build from a production (release) build, the SDK offers a switch in the init config, for example <code>disableSDKLoggingInProduction()</code>, that keeps console logs off in production builds even when the flag is on. The switch is off by default, so without it the flag alone decides. Browser and server SDKs, which have no such build types, don't offer it. The switch doesn't affect the log listener or log gathering.</li>
<li data-list-item-id="e5ae5b6b817d0dc6cb7f53804921c54a3">
<strong>Health check counts</strong> - every error and warning log must be counted for the <a href="#h_01HEALTH_CHECK" target="_self">health check</a>, whether or not the line is printed anywhere. Counts made before the health check module is ready must be kept and added to it, not lost.</li>
<li data-list-item-id="ee5ffdcbd56c8d9ce2ab7a19dec4f9b77">
<strong>No wasted work</strong> - when nothing wants a log line (no console, no listener, no gathering for that level), the SDK should not build the message string at all.</li>
</ul><h3 id="01H822TC8FN7N2AHT7C6TJKR95">Log Messages</h3><p>No two places should have the same log message. All messages should be unique: knowing the log message and the SDK version, it should be unambiguous which line printed that message.<br>To help with that, the log messages could include the internal "module" or "section" name from where they were called. If the function called is part of the public API of the SDK, the log should include the function name.</p><pre class="language-plaintext"><code class="language-plaintext">[ModuleName] functionName, Some message</code></pre><p>If there is a message tag/group mechanism on the platform, the tag name "Countly" should be used. If there is no tag/group mechanism available, the name "Countly" should be added to each message.</p><pre class="language-plaintext"><code class="language-plaintext">[Countly] [ModuleName] functionName, Some message</code></pre><p>All calls that can be called by developers should produce a log message to indicate what is being called.</p><p>The goal is to have good enough log coverage so that it's easy to understand what was happening with the SDK and how it was used when an SDK integrator provides their logs.</p><p>Logs must not contain secrets that the integrator would not want to share: do not print the parameter tampering salt or the values of custom request headers (they often carry tokens). When the SDK runs several instances, each line should show which instance printed it, for example by adding the instance name or the app key to the line.</p><h3 id="01H821RTQ1T2MJ9CRTCBM50ADE">Log Levels</h3><p>When implementing logs, the SDK should follow these levels:</p><ul>
<li data-list-item-id="e47f08b2ef855012584055ce48b6a151a">
<strong>Error</strong> - this is an issue that needs attention right now. E.g.:<ul>
<li data-list-item-id="ec36e6f779cf506a519359897ce58857e">try-catch block errors</li>
<li data-list-item-id="e2b09acf43f4ccce3faa1c0c0c4a2e793">missing `url` or `app_key`</li>
</ul>
</li>
<li data-list-item-id="ea91f915c6ea2a47d569dcc545222c6a4">
<strong>Warning</strong> - this is something that is potentially an issue. E.g.:<ul>
<li data-list-item-id="e7fab0797882e2418de2c8be7555aa897">deprecated methods</li>
<li data-list-item-id="e0aea638c21b847d4168970c54f9275aa">wrong parameters provided</li>
<li data-list-item-id="e1378a88f46b241dd5a3500fad05453ea">SDK is not initialized yet</li>
</ul>
</li>
<li data-list-item-id="e360ec9933b705521b5ef304484ea95c2">
<strong>Info</strong> - informs about the usual working of the SDK. E.g.:<ul>
<li data-list-item-id="e4993e44304246269519695fe64f4582f">public method calls</li>
<li data-list-item-id="e9f4f913b45347d3e3c664839af1e5464">provided init config options</li>
<li data-list-item-id="ed6e9d7953a230713fc96fa6a83ddd5fa">initializations of modules</li>
</ul>
</li>
<li data-list-item-id="e4c05b4cc8622e950803c0f98f617d12a">
<strong>Debug</strong> - this should contain logs from the internal workings of the SDK. E.g.:<ul>
<li data-list-item-id="efc4792612d4604da9fa8913683c2c478">request success response</li>
<li data-list-item-id="e852b9052209bae8311b7eb67ad57c38d">failed request</li>
<li data-list-item-id="e2a3c5de1f5d5320747e9e8c03656d2f4">unique inner function checks</li>
</ul>
</li>
<li data-list-item-id="e19adb1a76d32be849b111e9315174367">
<strong>Verbose</strong> - this should give an even deeper look into the SDK's inner working (noisy). E.g.:<ul><li data-list-item-id="ef370778e797b41c55f3496bd220f0d37">No consent given</li></ul>
</li>
</ul><p>By using log levels "info" and above, it should be clear what the developer was doing with the SDK and in what order the calls were made. "Debug" and above should give a good enough look into the SDK's internal state and a good overview of its configuration.</p><p>The SDK may offer a minimum log level in the init config, so that lower levels are not printed or passed to the listener. If it does, the default should be Debug, so that only the noisy Verbose lines are left out and the call order and configuration stay visible.</p><p>Platforms that don't have explicit log levels should print the level manually at the start of the log, in square brackets. Any of these variants is fine, as long as it's consistent within the SDK:</p><ul>
<li data-list-item-id="e94d1a8320d2d0232450dd803fa1a00dd">[ERROR], [WARNING], [INFO], [DEBUG], [VERBOSE]</li>
<li data-list-item-id="e87bd543ba4b9c535ac1ae42848868b50">[Error], [Warning], [Info], [Debug], [Verbose]</li>
<li data-list-item-id="ef67236f727c52e6918cefe7b00296f17">[error], [warning], [info], [debug], [verbose]</li>
</ul><p>If there are the same number of log levels available but with different names, the closest ones available for the platform should be picked.</p><p>If there are fewer than 5 log levels available, multiple levels should be printed in the same platform level, and the appropriate tag in square brackets should be printed at the start.</p><p>For example, if there are only 3 levels "error", "info" and "debug", then "Error" and "Warning" would be printed in the "error" channel, and "Debug" and "Verbose" would be printed in the "debug" channel.</p><pre class="language-plaintext"><code class="language-plaintext">E: [Error] [Countly] [ModuleName] functionName, Countly issue bla bla
E: [Warning] [Countly] [ModuleName] functionName, You are trying to use this feature in a deprecated way</code></pre><p>Depending on the function call, the function parameters should also be printed, enclosed in square brackets. For example, event keys or simple numerical values.</p><pre class="language-plaintext"><code class="language-plaintext">I: [Info] [Countly] [ModuleEvent] recordEvent, event is being recorded key: [Login], count: [2], segmentation: [{"isLoggedIn":true, "name":"Something"}]</code></pre><p>For functions which receive a callback, a bool is enough to indicate whether a callback was provided.</p><h3 id="01H821RTQ1ZGEREGB01N0H966G">Log Listener</h3><p>Sometimes an integrated SDK does not behave as expected in a release build that is used by clients. In those cases it would be valuable to see the inner workings of the SDK, but the SDK logs can't be accessed. It is also not recommended to print those logs in a published app, as they might leak private info to other apps on the same device.</p><p>This is why the log listener feature exists. During init, the developer can set up a log listener, for example a callback (<code>setLogListener</code>). If such a listener is set, logs are passed to it, even when the logging flag is off. For every log, the listener receives 2 values: first the message string, and then the log level of that message, so that it can be used as an indication of the message's importance. Because the level is passed separately, the message should not need a level prefix.</p><p>The listener runs inside the SDK's own code paths:</p><ul>
<li data-list-item-id="e41c4aae64ae62b7a800a2157f7f7d55b">A listener that throws must not break the SDK. Wrap each call and report the failure to the console only.</li>
<li data-list-item-id="e34aebebc253d8483c6cc933be11ce56f">The listener may be called from any thread, sometimes while the SDK holds an internal lock. Document that it should return quickly and must not call back into the SDK.</li>
</ul><h3 id="h_01SDK_LOG_GATHERING">Log Gathering</h3><p>Log gathering lets a Countly server operator collect an SDK's logs from a specific user's device, for support and debugging, without asking the integrator for a new build. It is off until the server asks for it, and it works independently of the logging flag and the listener.</p><ul>
<li data-list-item-id="e898a67d2ef94ae0c5fcad9d907550c62">
<strong>Turning it on</strong> - the server sends the top-level key "lg" in the <a href="#h_01JRT094QEGTG0BXBN2MTT82D7" target="_self">SDK Behavior Settings</a> response, next to "c", "v" and "t": <code>{"e": enabled, "i": gather ID, "l": levels, "b": batch size}</code>. "l" is a string of level letters from "ewidv" (error, warning, info, debug, verbose). "b" is the number of lines per upload: default 100, minimum 10, maximum 500. When "e" is true but there is no gather ID, the SDK must not gather, because the server rejects batches without one.</li>
<li data-list-item-id="e2a1d81bf920419c25f3b65ef0298b663">
<strong>Only a live answer decides</strong> - "lg" is read from the answer of a fetch and never stored, so stored or provided behavior settings never turn gathering on. The server sends "lg" only while a gather is running for that user, always with "e" true; it doesn't send "e" false. A live answer without a usable "lg" therefore means "no gather": the SDK stops gathering, as it does for "e" false.</li>
<li data-list-item-id="e496fe33580d3c1343875af9a69ee769a">
<strong>Stopping</strong> - when a gather stops, the SDK sends the lines it still holds once, under that gather's ID; the server still accepts this last batch for a short while after the operator stopped the gather. When "lg" brings a different gather ID, the lines held for the previous gather are dropped, because the server would reject them. A failed fetch leaves a running gather as it is.</li>
<li data-list-item-id="eaaf1238df47d34bf076e2a4a3da5c03e">
<strong>Before the first answer</strong> - until the first live answer arrives, nothing is decided. The SDK may keep the lines of this period provisionally, at every level, so that a gather started for this user also shows how the SDK started. If the answer turns gathering on, the SDK keeps the provisional lines of the requested levels. If the answer has no "lg", if the fetch fails, or if no fetch will be made in this run (behavior settings updates disabled, offline mode), it discards them.</li>
<li data-list-item-id="e715dc286881e80678da12fc71413cc2a">
<strong>Collecting</strong> - the SDK keeps a copy of each log line of a requested level in memory, without the level prefix. Lines longer than 4,096 characters are cut. The buffer holds at most 500 lines, the largest batch the server may ask for. It also needs a character limit, for example 128 KB, because a single line can be 4,096 characters long. When the characters held come close to that limit, the SDK sends what it holds as a smaller batch. Lines that don't fit are dropped and counted.</li>
<li data-list-item-id="ec0f116bd994b7953d28a2327f9a4689f">
<strong>Uploading</strong> - when a batch is full, the SDK queues a request with the parameter <code>sdk_logs={"i": gather ID, "d": dropped line count, "l": [{"t": timestamp in ms, "l": level letter, "m": message}, ...]}</code>. The server accepts the batch only if the gather ID matches the gather that is running for that user.</li>
<li data-list-item-id="e75d1957a5f3dd819941d867ae06d9c65">
<strong>No loops</strong> - log lines that the SDK writes while building or sending a log upload must not be gathered, otherwise every upload would create the next one.</li>
<li data-list-item-id="ed1358500ba90f0e16bc96612a2b788da">
<strong>Consent and privacy</strong> - while consent is required, a gathered line about a feature must not be uploaded until consent for that feature is given; until then it is held separately. A line that belongs to no feature needs both the "events" and the "users" consent. When the device ID changes without merge, the SDK first sends the lines it holds under the old device ID and then stops gathering; the answer of a fetch that was already on its way when the ID changed belongs to the previous user, and its "lg" is ignored. A change with merge keeps the gather, because the server moves it to the merged user. When the SDK is halted, gathering pauses until the next start. These rules keep one user's logs out of another user's profile.</li>
</ul><h1 id="01H821RTQ18DVPGH41Y03VD7G4">SDK Storage and Requests</h1><h2 id="01H821RTQ1ZMTGHAF6MHDX41MD">Making Requests</h2><p>The Countly server is an HTTP-based REST API server. The SDK sends all recorded data to the <strong>/i</strong> endpoint, with two required parameters: <strong>app_key</strong> and <strong>device_id</strong>. Requests that read something from the server (remote config, A/B testing, feedback widgets, SDK Behavior Settings, content) go to other endpoints, mainly <strong>/o/sdk</strong>; see <a href="#h_01IMMEDIATE_REQUESTS" target="_self">Immediate Requests</a>.</p><p>Other optional parameters need to be provided based on what the request should do. All the parameters that the /i endpoint accepts are listed in the API reference:</p><div class="card-grid"><div class="card">
<div class="card-icon"><a href="https://api.count.ly/api/core/bulk/ingestion" target="_blank" rel="noopener noreferrer"><em class="fa-solid fa-gear"></em></a></div>
<p class="card-text"><a class="card-link" href="https://api.count.ly/api/core/bulk/ingestion" target="_blank" rel="noopener noreferrer">API Reference</a></p>
</div></div><p>Some parameters should be added to all requests, even though the server does not require them. Together with the required parameters, they form the base request, and every request sent to the server is built from it. The parameters of the base request are:</p><ul>
<li data-list-item-id="e5b38c7e0b38c02c4874b4a0d5c24aef3">"app_key" - the application key of the Countly app (shown on the dashboard)</li>
<li data-list-item-id="e02ce24ee40e5dd91bf3e9f55c59dc5ca">"device_id" - the current device ID</li>
<li data-list-item-id="e8f3a051e640b41a04eb71e290375f302">"timestamp", "hour", "dow" and "tz" - when the data was recorded: the time in milliseconds, the local hour, the local day of the week and the offset from UTC (see <a href="#01H821RTQ28RTWMDKM06XPTM50" target="_self">Recording Time of Data</a>)</li>
<li data-list-item-id="ea60c1012edc065ab1a4563780dd77151">"sdk_version" - the SDK's version (see <a href="#01H821RTQ1KQ1PR0XHNZXCWCYD" target="_self">SDK Metadata</a>)</li>
<li data-list-item-id="ed7197ead398f68adab4b5dedf2923a87">"sdk_name" - the SDK's name</li>
<li data-list-item-id="ebeee0592ebc21733b3a98fe1bcaf66cb">"av" - the application's version string (the overridden value if the developer set one with setMetricOverride)</li>
<li data-list-item-id="ed6e81e9955a2ba6d5c59361d04c2741a">"t" - the device ID type: 0 - provided by the developer, 1 - generated by the SDK, 2 - offline mode (temporary ID), 3 - taken from the page URL (browser SDKs). The value 0 makes the server mark the user as known (identified), which is what the dashboard counts as identified users.</li>
<li data-list-item-id="e30623a9fdebb04cc802fdf245d68ef62">"rr" - the number of requests waiting in the request queue, not counting this one. It is added when the request is sent, not when it is created: a queued request carries the number of requests behind it, an immediate request the number of requests in the queue at that moment. The server keeps the latest value per user, so that SDK Manager can show how many requests are waiting on devices.</li>
</ul><p>Two parameters are added only at send time: "rr" and, when a salt is set, "checksum256". Because "rr" changes while the request waits, the checksum must be computed after "rr" is added (see <a href="#h_01CHECKSUM256_ALGORITHM" target="_self">Parameter Tampering (checksum256) Algorithm</a>).</p><div class="callout callout--info">
<h3 class="callout__title" id="01H821RTQ1M9DQRPT8FJ9TTBFK">Encoding URI Components</h3>
<p>SDKs must percent-encode (UTF-8) every parameter value before adding it to the request. JSON values such as "events", "metrics", "segmentation" and "user_details" are first serialized to a string and then encoded. Without encoding, an "&amp;", "=", "+", "#" or "?" inside a value would split or cut the request.</p>
</div><h3 id="h_01IMMEDIATE_REQUESTS">Immediate Requests</h3><p>Not every request goes through the request queue. Requests whose answer the app is waiting for are sent immediately and are not stored: fetching remote config values, A/B testing variants and experiment information, enrolling into a variant for testing (testingEnrollIntoVariant), getting the feedback widget list and widget data, fetching SDK Behavior Settings, fetching content, and the health check. For these requests:</p><ul>
<li data-list-item-id="e4ed422e2324e8ef85d0663b4333094e8">They are built from the full base request described above, like queued requests, and follow the same checksum rule.</li>
<li data-list-item-id="ee655620e0e3369a334675205d793e6f1">An answer counts only with a 2xx status. What else makes an answer valid is described with each feature.</li>
<li data-list-item-id="e4d2464b4ec36da2f0615bb0dd7ab7c08">They are not stored or retried. If one fails, the SDK reports the failure to the feature (and to the developer's callback, if there is one) and drops it.</li>
<li data-list-item-id="e028d18307fd5896c2e2bc6cf63ebc452">They are not affected by the <a href="#h_01JXJ9Z1GHM8QBQ1KE9BAVYVHJ" target="_self">backoff mechanism</a> or by the failed-request cool-down of the queue.</li>
<li data-list-item-id="e96550d8d7962e50234eb1a92d667b73e">They must not be sent while offline mode is on, because the server would create a user for the placeholder ID.</li>
<li data-list-item-id="e0a522342db88b8b6de2c235e376f2e15">They need the consent of their feature. The SDK Behavior Settings fetch and the health check need none (see <a href="#01H821RTQ72HHY8E4AD9NCYE8E" target="_self">User Consent</a>).</li>
<li data-list-item-id="e1d724a46153c1dab88dfc2aae6a44118">They are not sent while the server's SDK Behavior Settings turn networking off. The behavior settings fetch is the one exception: it still goes out, because otherwise the server could never turn networking back on.</li>
</ul><p>A crash report must never be lost. The SDK stores it in the request queue; because the app may terminate right after a crash, an SDK may first try to send the report immediately and queue it only if that attempt fails.</p><h3 id="01H821RTQ1D25TAE687RNRS3NR">Using GET or POST</h3><p>Every request is sent as an HTTP POST, with the parameters in the request body, encoded as "application/x-www-form-urlencoded". File uploads (the user profile picture) are sent as "multipart/form-data".</p><p>The SDK never puts the request data into the URL; only the endpoint path is there (for example <code>https://example.count.ly/i</code>). This avoids the URL length limits of servers and proxies, and keeps the data, which can include personal data such as email addresses, out of their access logs.</p><p>This applies to every request the SDK sends to the Countly server, queued or immediate, with one exception: the page and file probes of a connection test use GET, because they check what a web view loads (see Connection Test). Pages and files that a web view loads, such as feedback widget and content pages and their images, are not SDK requests: the web view loads them the way a browser does.</p><h3 id="01H821RTQ1KQ1PR0XHNZXCWCYD">SDK Metadata</h3><p>The SDK should send the following metadata with every request.</p><ul><li data-list-item-id="e9d6f137e0592ee4392955055eae7ea19">SDK name:</li></ul><p>Query String Key: <code>sdk_name</code> Query String Value: <code>[language]-[origin]-[platform]</code>, lowercase words separated by hyphens. Example: <code>&amp;sdk_name=objc-native-ios</code></p><p>The origin is "native" for an SDK written for its platform, or the name of the bridge, for example <code>java-native-android</code>, <code>dart-flutterb-android</code> (Flutter bridge) or <code>js-rnb-ios</code> (React Native bridge). The name must be unique among Countly SDKs.</p><p>A bridge SDK sets the name and version of the native SDK it wraps to its own, so that the server sees the bridge and the bridge's version.</p><ul><li data-list-item-id="e9eceeb38d79a1a98b70c18c58e561da1">SDK version:</li></ul><p>Query String Key: <code>sdk_version</code> Query String Value: SDK version as string Example: <code>&amp;sdk_version=26.8.0</code></p><p>The SDK version decodes to [year].[month].[patch]. The year and month are those of the SDK major release the version belongs to, independent of the server's version: for example 26.8 for the major release planned for August 2026. The first release of a major is [year].[month].0, and every later release before the next major increases the patch number: 26.8.1, 26.8.2. The year and month stay the same even if the release ships a few months after the planned month.</p><p>No zero is added before the month when it is lower than 10: 26.8.0, not 26.08.0.</p><p>A build that leaves out a feature is published with a suffix on its package version, for example "-np" (no push notifications) or "-nw" (no WebView UI). It still sends the plain version number in <code>sdk_version</code>, and appends the suffix to <code>sdk_name</code> instead, for example <code>java-native-android-nw</code> or <code>js-rnb-android-np</code>.</p><h2 id="01H821RTQ2YX94108QAANP2R8J">Storage</h2><p>Some things in the SDK are stored persistently, so that they survive app restarts and updates: the request queue, the event queue, the device ID and its type, and feature data (see <a href="#01H821RTQ20F1BWE1KPCXYJZ5A" target="_self">Other Storage</a>). They are stored in the platform's private app storage.</p><p>Persistent values are segmented by SDK instance: each named instance (see <a href="#h_01SDK_MULTI_INSTANCE" target="_self">Multi-Instance Support</a>) keeps its own storage, keyed by its name, and the shared instance uses the SDK's base storage. Two instances in one process must never read each other's data, even when they use the same app key.</p><p>Stored requests keep the app key they were created with. If the developer changes the app key, requests already in the queue still go to the old app, unless the developer rewrites or removes them with the <a href="#h_01OTHER_QUEUE_OPS" target="_self">queue operations</a>.</p><h2 id="01H821RTQ2YD4C2V3AD4RKRJXA">Request Queue</h2><p>In some cases, users might be offline and unable to make requests to the server. In other cases, the server may be down or in maintenance and unable to accept requests. In both cases, the SDK should queue and persistently store requests made to the Countly server, and it should wait for a successful response from the server before removing a request from the queue.</p><p>Requests must be sent in the order they were created, so the order of the queue must be preserved.</p><p>The flow of a request is:</p><ol>
<li data-list-item-id="e0be1dfbb41794eee0c448e28222b7e5c">Initiating request - for example a session call, a batch of events, or user details.</li>
<li data-list-item-id="e33cdb0412d1e27fb66dc5554db1be2a8">Creating a payload - take the base request parameters (with the current time) and the parameters of the feature, and build the payload of the HTTP request.</li>
<li data-list-item-id="ed076738d3a2310f01e371609e9e10669">The payload is inserted at the end of the queue (First In, First Out).</li>
<li data-list-item-id="e43664d719179aed59106215fd7fcb70e">All updates to the queue are stored persistently. Depending on the environment, the storage can be used directly as the queue.</li>
<li data-list-item-id="eb9a76e1333ff4e0a7a8c66ea8c10be56">On another thread, a request processor takes the first request in the queue:<ul>
<li data-list-item-id="e16905e0c01ec83931d4e2362ed154588">It stops, without sending anything, while offline mode is on or while the server's SDK Behavior Settings turn networking off.</li>
<li data-list-item-id="e6f758366e2e587d5d7ac69ab98637cfe">It removes the request without sending it if the request is older than the drop age (see <a href="#h_01REQUEST_DROP_AGE" target="_self">Request Drop by Age</a>), and moves on to the next request.</li>
<li data-list-item-id="e07df2baf902a37b96dc6da1548a4b66a">It removes internal tags (see <a href="#h_01NEW_ENDPOINT" target="_self">Custom Endpoint Override</a>), adds "rr", applies the checksum if a salt is set, and sends the request as POST.</li>
<li data-list-item-id="e5e64c368e919deeaae06930d5571b822">If the request is successful (defined below), it is removed from the queue, the backoff check runs, and the next request is processed.</li>
<li data-list-item-id="e31240a3397fd5041fd5450e0d5d04fc6">If the request failed, it stays first in the queue, and the processor waits for the cool-down before trying it again (see <a href="#h_01FAILED_REQUESTS" target="_self">Failed Requests</a>).</li>
</ul>
</li>
</ol><div class="img-container"><img src="https://count.ly/images/guide/PPNhED7RiGZC0StuDYBd_SDK%20queue%20flow.png"></div><p>A request might fail for several reasons. A request counts as successfully delivered only if all of the following are true:</p><ol>
<li data-list-item-id="e73acfd43d6a96013bf113635cdd1beeb">The HTTP response code was successful (any 2xx code, 200 &lt;= x &lt; 300).</li>
<li data-list-item-id="ef03e623134f2f82fcbcad1254e6c1e09">The response body is a JSON object.</li>
<li data-list-item-id="ec5dea0dcd6a01807dcc34de0168b2cee">That JSON object contains the field "result" (there can be other fields).</li>
</ol><p>When a request is sent to a Countly server, it responds with a JSON object that has a property named "result". Usually that value is "Success". There may be scenarios where a different "result" value is returned or where additional fields are added.</p><p>If all of these are true, the request was delivered to the server and can be removed from the queue.</p><h3 id="h_01FAILED_REQUESTS">Failed Requests</h3><p>A failed request stays first in the queue, and nothing behind it is sent, so the order is kept. All of these count as failures: network errors and timeouts, any status code outside 2xx (4xx included), and a body that is not a JSON object with "result". In every case the request is kept; the SDK never deletes a request because of the server's answer.</p><p>After a failure, the SDK waits a fixed cool-down (<code>setFailedRequestCooldown</code>, at least 1 second, 60 seconds by default) and then tries the same request again. Requests queued during the cool-down and update timer ticks do not trigger an earlier attempt. When the server answers, but slowly, the <a href="#h_01JXJ9Z1GHM8QBQ1KE9BAVYVHJ" target="_self">backoff mechanism</a> applies instead.</p><p>Because rejected requests are kept, a request that the server will never accept blocks every request behind it, until the queue size limit or the drop age removes it. The most common cause is a wrong app key or a wrong salt: in both cases the server answers 400 "App does not exist". Because the checksum is computed when a request is sent, fixing the salt in an app update lets the waiting requests through. The SDK reports the failed status code and error in its <a href="#h_01HEALTH_CHECK" target="_self">health check</a>, where they can be seen in SDK Manager.</p><h3 id="01H821RTQ2CA0ARFHWBSS89BZH">Queue Size Limit</h3><p>The queue size must be limited, so that it doesn't overflow, and so that syncing up won't take too long if the server has been down for a long time. The limit is a number of stored requests, and the developer must be able to change it in the SDK config (<code>setMaxRequestQueueSize</code>, at least 1). The server can override it with the SDK Behavior Settings key "rqs".</p><p>When a new request arrives and the queue is full, the SDK first removes the requests that are older than the drop age (if one is set). If the queue is still full, it removes the oldest requests: by default at most 100 of the overflow, plus one to make room for the new request. A queue that is far over its limit, for example after the server lowered "rqs", therefore shrinks step by step with each new request, instead of losing a large backlog in one go while it is still being sent. With <code>disableGradualRequestCleaner()</code>, the SDK removes the whole overflow at once. The default limit is <strong>1,000 requests</strong>.</p><h3 id="h_01REQUEST_DROP_AGE">Request Drop by Age</h3><p>SDKs should support dropping requests that are older than a configurable age in hours (<code>setRequestDropAgeHours</code>, 0 or more; 0, the default, turns it off). The request's "timestamp" is compared with the current time when the request is about to be sent and when the queue is full. A request without a timestamp is kept. The server can set the age with the SDK Behavior Settings key "dort".</p><h3 id="h_01REQUEST_STORAGE_FORMAT">Request Queue Storage Format</h3><p>The storage format is platform-specific but must meet these requirements:</p><ul>
<li data-list-item-id="e5967ed98c2972031f1b59bcabeb6208c">Each stored request contains everything needed to send it later, including the values captured when it was created (app key, device ID, time parameters). It can be stored as a serialized query string or as an object of parameters.</li>
<li data-list-item-id="ebf9341e5ce5fe49498486b3570bdc0c2">The storage must survive app restarts and app updates, and a write must not leave a half-written queue behind (write a new copy and replace the old one, or use a database).</li>
<li data-list-item-id="ef21562c6770d80a54ebe9cbdf2825550">Use the platform's private app storage, for example SharedPreferences or a database on Android, a file in the app's private directory on iOS, and localStorage in a browser.</li>
<li data-list-item-id="ea3c295c84b74cbee33924aa2c41de5a5">A browser SDK keeps the requests of a tab in that tab's sessionStorage while the page is open and sending works, and moves them to localStorage when they cannot be sent for now (for example in offline mode) and when the page is being left, so that another tab or the next page load can send them.</li>
<li data-list-item-id="e72f44d57ab6ae3eb95e1e080051360f0">A browser SDK lets the developer choose where it stores its data, or not to store it at all (see <a href="#h_01PLATFORM_BROWSER_STORAGE" target="_self">Storage Modes</a>).</li>
<li data-list-item-id="e28ec1e7edbc5fc2c04a3aa2dd05c5fe6">Storage is segmented by SDK instance (see <a href="#01H821RTQ2YX94108QAANP2R8J" target="_self">Storage</a>).</li>
</ul><h3 id="h_01CHECKSUM256_ALGORITHM">Parameter Tampering (checksum256) Algorithm</h3><pre class="language-plaintext"><code class="language-plaintext">// Algorithm: SHA-256(request_body + salt)
// The salt is a shared secret, set both in the SDK config and in the app's settings on the server

1. Build the full request body exactly as it will be sent, including the
   send-time parameter "rr" (e.g., "app_key=xxx&amp;device_id=yyy&amp;...&amp;rr=0")
2. Append the salt directly: requestBody + salt
3. Compute the SHA-256 hash of the combined string
4. Convert it to a hex string
5. Append "&amp;checksum256={hex_hash}" to the body as the last parameter

// File uploads (multipart/form-data):
- Build the request data string from the form fields, URL-decode it, hash it
  together with the salt, and send the result as the form field "checksum256"

// How the server checks it:
- Only when a salt is set for the app on the server.
- It removes "&amp;checksum256={value}" from the received body, hashes what is
  left together with the salt, and compares the result without regard to
  letter case. Any parameter order and either hex case are accepted, as long
  as the hash covers exactly the body that was sent.
- A wrong or missing checksum is answered with 400 "App does not exist",
  the same answer as for an unknown app key (see Failed Requests).

// If no salt is configured in the SDK, no checksum is appended.
// New SDKs use checksum256 only. The server still accepts the older SHA-1
// "checksum" parameter for old SDKs.</code></pre><h3 id="h_01BOT_DETECTION">Bot/Crawler Detection</h3><p>Analytics data from bots and automated test devices should never reach the server. The SDK detects them before it records anything and then creates no data at all, instead of recording the data and dropping it later.</p><ul>
<li data-list-item-id="eed5942be4c2df082b078c777aa37f0df">
<strong>Browser SDKs</strong> - must check the user agent (and the user agent client hints, where available) against a maintained list of known bots and crawlers, for example Googlebot, bingbot, Baiduspider, HeadlessChrome and Lighthouse. The check is on by default, and the developer can turn it off (<code>ignore_bots</code>). A detected bot is treated as an ignored visitor: no requests are created (see <a href="#h_01PLATFORM_BROWSER_IGNORE" target="_self">Ignoring Visitors</a>). Page loads that the browser only prerenders are ignored as well, because the user may never see the page (<code>ignore_prefetch</code>, on by default).</li>
<li data-list-item-id="e8f362ff0152fc6fcd42ab6593f59c954">
<strong>App SDKs</strong> - may offer an opt-in check of the device name against a list of known app crawlers (<code>setShouldIgnoreAppCrawlers</code>, <code>setAppCrawlerNames</code>), for example "Calypso AppCrawler". It is off by default.</li>
</ul><h3 id="h_01NEW_ENDPOINT">Custom Endpoint Override</h3><p>Most requests to endpoints other than <code>/i</code> are <a href="#h_01IMMEDIATE_REQUESTS" target="_self">immediate requests</a> and never enter the queue. When a queued request must go to another endpoint, the SDK embeds the internal tag <code>&amp;new_end_point=</code> with the path in the stored request data. The request processor removes this tag before sending and uses its value as the endpoint.</p><p>Other internal tags, for example <code>&amp;callback_id=</code> that links a queued request to a callback, are handled the same way. All internal tags must be removed before the checksum is computed and the request is sent.</p><h2 id="01H821RTQ2GJ97A0QH0FE86ZBM">Event Queue</h2><p>Similarly to the request queue, each SDK should also have an event queue. It combines multiple events into one request (the "events" parameter, a JSON array) to decrease the total number of requests.</p><p>This queue is also FIFO, and it is written to persistent storage on every change, so that recorded events survive the app being closed or killed before they are sent. Only <code>enableExplicitStorageMode</code> turns these writes off.</p><p>Events are moved from the event queue into a request:</p><ul>
<li data-list-item-id="e525a9c64c109be65b8e37ffcbd2f4df3">when the queue reaches the threshold set with <code>setEventQueueSizeToSend</code> (at least 1, 100 by default; server key "eqs"),</li>
<li data-list-item-id="ee0cdf54bf2fb6009474fa3334936e88d">on every tick of the update timer (60 seconds by default), and when the app goes to the background,</li>
<li data-list-item-id="e7ac4ab00d5387e20aa0104adbe386468">before a request that must come after them is queued: ending a session, sending user details, and changing the device ID. Otherwise the server would process the events after, for example, the session they belong to has ended, or under the wrong user.</li>
</ul><p>A browser SDK, where a page can be closed at any moment, moves pending events into a request on a short internal heartbeat (about every 500 milliseconds), putting at most <code>setEventQueueSizeToSend</code> events into one request.</p><p>The event queue holds at most 1,000 events: when it reaches 1,000, the events are moved into a request, also when setEventQueueSizeToSend is higher. No event is dropped.</p><h2 id="01H821RTQ20F1BWE1KPCXYJZ5A">Other Storage</h2><p>Some other features also need to store things persistently, each in its own format. For example:</p><ul>
<li data-list-item-id="edd19dd711a370c82c293a66987a9465a">the device ID and its type,</li>
<li data-list-item-id="e34d65f985967d8d49f5b2793bb7b70b1">the stored SDK Behavior Settings,</li>
<li data-list-item-id="e88a38b2ae6958642ec750f8d9e818fd0">remote config values,</li>
<li data-list-item-id="eb48193feb4284b15cafe90f54df1e2b3">health check counters,</li>
<li data-list-item-id="e421e077fd8e17d480308d0bc00a652cb">star rating state.</li>
</ul><p>They follow the same segmentation rule as the queues.</p><h2 id="01H821RTQ28RTWMDKM06XPTM50">Recording Time of Data</h2><p>To properly report and process data, especially queued data, the SDK must provide the time when the data was recorded. It provides 4 parameters with each request:</p><ul>
<li data-list-item-id="e40e4420e0281bc659563b44161d32bd6">
<strong>timestamp</strong>: 13-digit UTC millisecond unique timestamp of the moment of action</li>
<li data-list-item-id="eab703e6b4c2f9b15977a020eb3291294">
<strong>hour</strong>: Current user local hour (0 - 23)</li>
<li data-list-item-id="eadb70507cf332e7e55aaf9c82b60288c">
<strong>dow</strong>: Current user local day of the week (0 - Sunday, 1 - Monday, ... 6 - Saturday)</li>
<li data-list-item-id="ebda48fe1f009071871cea73022007e52">
<strong>tz</strong>: Current user time zone offset in minutes, including daylight saving time (120 for UTC+02, -300 for UTC-05)</li>
</ul><p>As multiple events may be combined in a single request, each event object also gets its own "timestamp", "hour" and "dow", taken when the event was recorded. Events do not carry "tz"; the request's value is used.</p><p>These values are set when the data is recorded and must not change while the request waits in the queue or when it is retried.</p><p>The millisecond timestamp should be unique: if events are reported in the same millisecond, the SDK should increase the timestamp in the order in which the events were reported. The pseudo-code for the unique millisecond timestamp could look as follows:</p><pre class="language-plaintext"><code class="language-plaintext">//variable to hold last used timestamp
lastMsTs = 0;

function getUniqueMsTimestamp(){
  //get current timestamp in miliseconds
  ts = getMsTimestamp();

  //if last used timestamp is equal or greater
  if(lastMsTs &gt;= ts){
    //increase last used
    lastMsTs++;
  }
  else{
    //store current timestamp as last used
    lastMsTs = ts;
  }
  //return timestamp
  return lastMsTs;
}</code></pre><p>The timestamp is always in milliseconds: the request drop age and the backoff age check compare it with the current time in milliseconds.</p><h1 id="01H821RTQ2JRCPX43EYJ7PABWB">General SDK Structure Overview</h1><p>Depending on the SDK's environment and language, a different set of features can be supported. Some features work on any platform, whereas others are platform-specific. For example, a desktop app may not provide telecom operator information.</p><p>Note that function and argument names in this guide are only examples. Follow your platform's, environment's and language's best practices when creating and naming functions and variables.</p><p>Core features are the minimal set of features that every SDK must support. These features are platform-independent:</p><ul>
<li data-list-item-id="e7719fdc2183c8d81d8dcb165e8a282eb">
<a href="#h_01GYC4S9JM2F2WDDFSBEF2TBJ0" target="_self">Device ID management</a>, including offline mode</li>
<li data-list-item-id="e67a880ff0440411794b558af46ab4ed9">
<a href="#01H821RTQ2PBMNS9Y0ASD9A6E7" target="_self">Sessions</a> (automatic and manual)</li>
<li data-list-item-id="ed37df0556046dcecb6f052e690cdf8de">
<a href="#01H821RTQ2JN3F965RM2VT8A2G" target="_self">Events</a>, including timed events</li>
<li data-list-item-id="eab75a97262e13b5f39e4420d2d0358b7"><a href="#01H821RTQ3A76M4SDM49BZPAYH" target="_self">Views</a></li>
<li data-list-item-id="edd1fe382d5d471a6bd91cb78077fb90b"><a href="#01H821RTQ20M61EKN76EY6RJ84" target="_self">Crash reporting</a></li>
<li data-list-item-id="e2c346d2fae807e885aa35a89dd238012"><a href="#01H821RTQ6JDWE5B09F33H03WY" target="_self">User profiles</a></li>
<li data-list-item-id="ed1f3bfdd1d7b017528db6a3fcb796a88"><a href="#01H821RTQ72HHY8E4AD9NCYE8E" target="_self">User consent</a></li>
<li data-list-item-id="e25b16d62f1a18587b6f604d275a9d221"><a href="#01H821RTQ54ZMXGFNVRVMWY99P" target="_self">Location</a></li>
<li data-list-item-id="e781743f44c51ef64c4e96df6a32a3b9e"><a href="#01H821RTQ5EJN3V9GAP9FE6BK6" target="_self">Remote config and A/B testing</a></li>
<li data-list-item-id="e856cf6e2760064eccda6ddb2ff12d830"><a href="#h_01JRT094QEGTG0BXBN2MTT82D7" target="_self">SDK Behavior Settings</a></li>
<li data-list-item-id="e99c6a9bfe783c09df63109ae3cf25032"><a href="#h_01HEALTH_CHECK" target="_self">Health checks</a></li>
<li data-list-item-id="e1ec6d178b3f60e21edb1653aa8db0b6e"><a href="#h_01JXJ9Z1GHM8QBQ1KE9BAVYVHJ" target="_self">Backoff mechanism</a></li>
<li data-list-item-id="ea5f84cedc8a65357415f9085c134d101"><a href="#01H821RTQ7RN8GPAY3305Q19XS" target="_self">Parameter tampering protection</a></li>
<li data-list-item-id="e789d70422fd1a52b6704b954a07254dc"><a href="#01H821RTQ7AZ6J858BHP4883ZC" target="_self">SDK internal limits</a></li>
<li data-list-item-id="e0a7023a63bb4aa1d87a388eddcb073e9"><a href="#01H821RTQ1QTT7ZCDHN207MS9W" target="_self">Logging</a></li>
</ul><p>The following features are required where the platform allows them:</p><ul>
<li data-list-item-id="e87df6c0b2cc1dbddfb6cdec740ed0d4e"><a href="#01H821RTQ4N0QMR49CM619Z3ZE" target="_self">Push notifications</a></li>
<li data-list-item-id="e8143b5d919d4609abd1c4bb945c2a366">
<a href="#01H821RTQ689TVKC3WBTZ610X7" target="_self">Feedback widgets</a> (NPS, surveys, rating)</li>
<li data-list-item-id="e90a80e309fae9625d659f106e5bed6b7"><a href="#h_01CONTENT_BUILDER" target="_self">Content zone</a></li>
<li data-list-item-id="ea753b67f7536487366fbab67f3cece4b">
<a href="#01H821RTQ5R9W3JXKNXAFAMQJT" target="_self">Heatmaps and scroll tracking</a> (web)</li>
<li data-list-item-id="e4e95c214ed4665318912f6c5403676a3"><a href="#01H821RTQ7QP861SSC3JS3V236" target="_self">Attribution</a></li>
<li data-list-item-id="edf983d731eb5037942cae23d20e2fd79">
<a href="#h_01BACKEND_MODE" target="_self">Backend mode</a> (server SDKs)</li>
</ul><p><a href="#01H821RTQ60H46MJ0HFB6WB60D" target="_self">Application Performance Monitoring (APM)</a> is dropped: it is not required, and new SDKs don't implement it.</p><h2 id="01H821RTQ2D8GVP71K49AQ5KB3">Initialization</h2><p>The SDK provides a shared (default) instance, for example <code>Countly.sharedInstance()</code>, which is enough for most apps. Before the SDK can work, the developer initializes it once with a config object that holds at least the server URL and the app key, and optionally a device ID; if no device ID is given, the SDK generates one. See Initialization and Init Configuration under Integration.</p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig config = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
config.setDeviceId("user-123"); // optional
Countly.sharedInstance().init(config);
</code></pre><ul>
<li data-list-item-id="ea5ea4740669c23bc566e7f8630413de7">
<strong>Init is called once.</strong> A second call is ignored with a warning log and does not change the settings.</li>
<li data-list-item-id="e546c07d00fed2ef477519360ad1d83c5">
<strong>Calls made before init.</strong> In a browser, the SDK script usually loads asynchronously, so page code may call the SDK before it is initialized. A browser SDK therefore keeps the calls made before init in a queue (for example a <code>Countly.q</code> array) and runs them in order after init. Other SDKs ignore a call made before init, with a warning log.</li>
<li data-list-item-id="e1157d6b581160b347e50a935469fa50e">
<strong>No crash because of a missing init.</strong> A public method must never throw because the SDK is not initialized. A method that returns a feature interface (for example <code>events()</code>) never returns null: it returns an object whose calls are ignored with a warning, so that chained calls such as <code>Countly.sharedInstance().events().recordEvent("purchase")</code> do not crash the app.</li>
</ul><h2 id="h_01SDK_MULTI_INSTANCE">Multi-Instance Support</h2><p>An SDK may support running several independent instances at the same time, for example when an app reports to its own Countly app and to a partner's Countly app. This is optional. If an SDK supports it, these rules apply:</p><ul>
<li data-list-item-id="e19757c8e30e35c37829e3621a0f35647">Each additional instance has a developer-given name, and that name is its only identity. The config plays no part in it, so two instances may use the same app key or the same server. The shared instance has no name and is always available.</li>
<li data-list-item-id="e58df239152c0b817d9a0c57650e88426">Each instance has its own config, device ID, session state, consent state, request and event queues, and persistent storage, separated by the instance name. Instances must not share state or interfere with each other.</li>
<li data-list-item-id="e6d753c61e165c814138837b1cca2f025">Creating an instance with a name that is already in use returns the existing instance, with a warning log; it does not replace it.</li>
<li data-list-item-id="e2a87bc2351ad5dbfb2a9904763356108">Lifecycle callbacks (foreground and background) are forwarded to all active instances.</li>
<li data-list-item-id="ef58c8629c0e9369dc37fc249768788a1">Each instance can be initialized, <a href="#h_01SDK_HALT" target="_self">halted</a> and destroyed independently. Halting or destroying one instance does not affect the others or the shared instance.</li>
</ul><p>A typical multi-instance pattern:</p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig partnerConfig = new CountlyConfig(partnerServerUrl, partnerAppKey);
Countly partner = Countly.instance("partner");
partner.init(partnerConfig);

// Each instance tracks independently
Countly.sharedInstance().events().recordEvent("event_a");
partner.events().recordEvent("event_b");</code></pre><h2 id="h_01SDK_MODULAR_ARCH">Modular Architecture</h2><p>The SDK should be structured as a collection of independent modules, each responsible for a single feature (sessions, events, views, crashes, etc.). Modules should communicate through a well-defined internal interface rather than directly referencing each other.</p><p>Each module should:</p><ul>
<li data-list-item-id="e619b17dbc660f15bd34d9570f5dcb267">Have a clear lifecycle, with hooks for: init finished, halt, app going to the foreground and the background, consent change, device ID change (with and without merge), and SDK Behavior Settings change</li>
<li data-list-item-id="ed4fce4c637b64798f9a474c52823a852">Keep its state per SDK instance, with no static or global state, so that multiple instances work</li>
<li data-list-item-id="ecc8111d5860e169f061b401a936ff9be">Be independently testable</li>
<li data-list-item-id="e75a123f03f3b321cd3f16965334ec42a">Only activate when its required consent is granted</li>
<li data-list-item-id="e69f83e47ff2c3d5b6d4bab02d82ed7cf">React to cross-cutting events (device ID change, consent change, SDK Behavior Settings change) through a shared notification mechanism</li>
</ul><h2 id="h_01SDK_THREAD_SAFETY">Thread Safety</h2><p>All public API methods must be thread-safe. The SDK should handle being called from any thread without causing race conditions or crashes. Internal state (queues, maps, counters) should be protected using the platform's appropriate concurrency primitives (synchronized blocks, locks, serial queues, etc.).</p><ul>
<li data-list-item-id="efaf7ad2ff736a7e6ed89356e468cd33d">Public methods return quickly. Network operations and disk I/O are performed off the main/UI thread.</li>
<li data-list-item-id="e046dcedd7aabe8807057a89146bd8c20">Callbacks to the developer are delivered on the main/UI thread where the platform convention expects it, and the documentation states which thread a callback runs on.</li>
<li data-list-item-id="e54675d9dd7b8869ae687054d0377c0ee">The SDK does not hold its internal locks while it calls developer code (callbacks and listeners), so that a callback that calls back into the SDK cannot cause a deadlock.</li>
<li data-list-item-id="e9d92987447ef9301af9c2b6a1803cc61">An unexpected error inside the SDK must not crash the app: public methods catch it and log it.</li>
</ul><h2 id="h_01SDK_TESTING">Testing Requirements</h2><p>Code coverage is measured in CI on every pull request and reported with it. A pull request that lowers the coverage fails. Every new feature and every bug fix comes with tests that cover it; a bug fix comes with a test that fails without the fix.</p><p>Test suites should cover:</p><ul>
<li data-list-item-id="e116b979f2ed0d5989fb9fbca32bf7bf4">
<strong>Unit tests</strong> for each module in isolation (mocked dependencies)</li>
<li data-list-item-id="eb3ffd74ee0c1a3b09b279ae5c547ccfd">
<strong>Integration tests</strong> for cross-module interactions (e.g., consent change affecting sessions and views)</li>
<li data-list-item-id="ef48bb285e63ef857ad66dde58dad1c0f">
<strong>Request validation tests</strong> verifying the correct parameters are sent for each feature</li>
<li data-list-item-id="e1156346ef90192f66799840622652483">
<strong>Edge case tests</strong> for invalid inputs, out-of-order calls, and boundary conditions</li>
<li data-list-item-id="e07e52c657a43f2994eb1103810710b4a">
<strong>Concurrency tests</strong> to verify thread safety of public APIs</li>
<li data-list-item-id="ec743712828ede55d8284e88394bdf304">
<strong>Storage tests</strong> to verify persistence and recovery across SDK restarts</li>
</ul><p>Tests are automated and run in CI on every pull request. Coverage reports are kept, so that coverage can be tracked over time.</p><h2 id="h_01SDK_HALT">Halt (Testing Only)</h2><p>Tests often need a clean SDK: one test ends, and the next one initializes the SDK again with another config. For this, the SDK offers a halt call that returns an instance to the state it had before init. It exists for tests only. It throws away data that was not sent yet, so a released app must never call it.</p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.halt()</code></pre><p><strong>Logic:</strong> Returns the instance to the state before init.</p><ul>
<li data-list-item-id="eba878e1ab5d9bdfde58115760301026d">Logs a warning that the call is meant for testing</li>
<li data-list-item-id="e12fa459c151eaabd6bb2a7f604c0e15e">Sends nothing: no end_session, no view end events, no pending events or user profile changes. Whatever was not sent is lost</li>
<li data-list-item-id="e045d754c5104bfa5543cdb397d4d1021">Stops every timer and running task of the SDK: the update timer, the behavior settings timer, the content zone timer, a backoff pause, a running connection test (its report is dropped) and log gathering (paused until the next start, see Log Gathering)</li>
<li data-list-item-id="ed587e3af3c7d20ae4decb8c1e0b5cdf4">A request that is already on its way finishes, but its answer is ignored</li>
<li data-list-item-id="ef0c250f01a81359816872d8af1386d25">Deletes everything the instance has stored: the request and event queues, the device ID and its type, the stored behavior settings, remote config values, health check counters, push and star rating state, and anything else the features keep</li>
<li data-list-item-id="ee19401c00e97c00b6e642fcfa5f3d45c">Clears the in-memory state: consent, timed events, running views, location values, global segmentations, registered callbacks</li>
<li data-list-item-id="e384d8d3147d56dd195ce7f1a7374f9f2">Calls made after halt are handled like calls before init (see Initialization)</li>
<li data-list-item-id="ec926e1ae2f0e88640438ce124db36088">In an SDK with several instances, it halts only the instance it is called on, and deletes only that instance's storage</li>
</ul><h1 id="01H821RTQ20M61EKN76EY6RJ84">Crash Reporting</h1><h2 id="h_01CRASH_EXPOSED_METHODS">Exposed Methods</h2><p><strong>Config Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.crashes.enableCrashReporting()
CountlyConfig.crashes.setCustomCrashSegmentation(crashSegment: Map&lt;String, Object&gt;)
CountlyConfig.crashes.setGlobalCrashFilterCallback(callback: GlobalCrashFilterCallback)
CountlyConfig.crashes.enableRecordAllThreadsWithCrash()</code></pre><p><strong>Instance Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.addCrashBreadcrumb(record: String)
CountlyInstance.clearCrashBreadcrumbs()
CountlyInstance.recordHandledException(exception: Error/Exception)
CountlyInstance.recordHandledException(exception: Error/Exception, customSegmentation: Map&lt;String, Object&gt;)
CountlyInstance.recordUnhandledException(exception: Error/Exception)
CountlyInstance.recordUnhandledException(exception: Error/Exception, customSegmentation: Map&lt;String, Object&gt;)</code></pre><h2 id="h_01CRASH_IMPL_DETAILS">Implementation Details</h2><p>For config method <strong>enableCrashReporting</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.crashes.enableCrashReporting()</code></pre><p><strong>Logic:</strong> Enables automatic capture of unhandled crashes. It is off by default. When enabled, the SDK installs the platform's handler for unhandled errors, once per process:</p><ul>
<li data-list-item-id="e677493375521dab5fe2c649aa599da5e">It keeps a reference to the handler that was installed before it. After recording the crash, it always calls that handler, or the platform's default behavior, so that crash tools installed earlier keep working and the app ends the way it would without Countly.</li>
<li data-list-item-id="e8893d83ae05737f7bb4b2d695f6e4a2a">It writes the crash report to storage synchronously before handing over, because the process ends right after.</li>
<li data-list-item-id="eed9f87168bc2e43f59edac8c442168ae">Every error the handler catches is recorded as unhandled ("_nonfatal": false), also in bridge SDKs that catch errors of their own layer (for example JavaScript or Dart errors).</li>
<li data-list-item-id="e0462b4090da28e7287eb2e1318cd092a">If several SDK instances have crash reporting enabled, the one handler records the crash in each of them.</li>
</ul><p><strong>Server override:</strong> SDK Behavior Settings key "acr" turns automatic capture off and on again. Key "crt" turns off all crash recording, handled and unhandled.</p><p>For config method <strong>setCustomCrashSegmentation</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.crashes.setCustomCrashSegmentation(crashSegment: Map&lt;String, Object&gt;)</code></pre><p><strong>Logic:</strong> Sets global crash segmentation, which is added to every recorded crash (handled and unhandled) under "_custom". Internal limits (maxSegmentationValues, maxKeyLength, maxValueSize) are applied. When a record call also provides segmentation, both are merged, and the call's values win for keys that exist in both.</p><p>For config method <strong>setGlobalCrashFilterCallback</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.crashes.setGlobalCrashFilterCallback(callback: GlobalCrashFilterCallback)</code></pre><p><strong>Logic:</strong> Registers a callback that is called for each crash before it is sent to the server. The callback receives a CrashData object, can change it in place, and returns true to drop the crash. See Crash Filtering.</p><p>The callback's signature is <strong>GlobalCrashFilterCallback</strong>:</p><pre class="language-plaintext"><code class="language-plaintext">GlobalCrashFilterCallback {
  boolean filterCrash(CrashData crash)
}

// Parameters
- crash, CrashData object containing all crash-related data, changed in place
// Return value
- true: the crash should NOT be sent to the server (drop it)
- false: the crash should be sent to the server</code></pre><p>For config method <strong>enableRecordAllThreadsWithCrash</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.crashes.enableRecordAllThreadsWithCrash()</code></pre><p><strong>Logic:</strong> Enables recording of all threads with crash reports, where the platform can read the stack traces of other threads. When enabled, the SDK appends the stack traces of all running threads, not just the crashing thread.</p><p><strong>Internal Limits Applied</strong></p><ul>
<li data-list-item-id="eacd5a63b576dbc696bf3757689d9b2a4">maxStackTraceThreadCount (default: 50) caps the number of threads recorded</li>
<li data-list-item-id="e550345431df2db79373ae6fd880e9b6b">maxStackTraceLinesPerThread (default: 30) caps lines per thread</li>
<li data-list-item-id="ebfae09c44eea0fe3014e929510912b47">maxStackTraceLineLength (default: 200) caps individual line length</li>
</ul><p>For instance method <strong>addCrashBreadcrumb</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.addCrashBreadcrumb(record: String)</code></pre><p><strong>Logic:</strong> Adds a breadcrumb, a short log line that is sent together with the next crash report.</p><ul>
<li data-list-item-id="e0cd73a6babe7e7c42ecbfe071f7114b9">Breadcrumbs are kept in memory, in the order they were added. When "maxBreadcrumbCount" (default: 100) is reached, the oldest one is removed.</li>
<li data-list-item-id="e8b73503c487aae5837da3532ea3f21f3">Each breadcrumb is cut to "maxValueSize" (default: 256) characters.</li>
<li data-list-item-id="ec70c1a9a45327bcef04ba93fe9aaf6e6">When a crash is processed (sent, or dropped by the filter), its breadcrumbs are joined with new line symbols into "_logs", and the list is cleared, so the next crash report starts with a fresh trail.</li>
<li data-list-item-id="eb0f62500a62b0e9ff96b5cafabdf2e72">Removing the "crashes" consent clears the list.</li>
<li data-list-item-id="e651431d573aa7a30405907e0459cd75c">For crashes that end the process before a report can be queued (native crashes), see Native Crashes.</li>
</ul><p>For instance method <strong>clearCrashBreadcrumbs</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.clearCrashBreadcrumbs()</code></pre><p><strong>Logic:</strong> Removes all breadcrumbs recorded so far, so that the next crash report starts with an empty trail.</p><ul>
<li data-list-item-id="ef9574881d0d09e5e9ce2a378db3653fb">Useful when the app moves on to an unrelated part, for example after a logout, where the earlier trail would only mislead</li>
<li data-list-item-id="e4467d1de40b06ca9f94584bdb589ab4f">Also clears the copy a native crash reporter keeps (see Native Crashes)</li>
<li data-list-item-id="e0606f292c5e2b9583b80409bee3377ca">Does nothing when there are no breadcrumbs</li>
<li data-list-item-id="e51b3923aaec36d1670a432a7688f87a5">Counted in the health check's method usage as "crashes" / "clear"</li>
</ul><p>For instance method <strong>recordHandledException</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.recordHandledException(exception: Error/Exception)
CountlyInstance.recordHandledException(exception: Error/Exception, customSegmentation: Map&lt;String, Object&gt;)</code></pre><p><strong>Logic:</strong> Records a handled (non-fatal) exception/error. The "_nonfatal" property is set to true.</p><ol>
<li data-list-item-id="e508327f681474e6a0427fec03cd756c5">The stack trace is taken from the error and limited: at most maxStackTraceLinesPerThread lines per thread, each line at most maxStackTraceLineLength characters, and at most 20,000 characters in total.</li>
<li data-list-item-id="e2a8c404ba46d0629ebdf0cbb7245b9b0">If recordAllThreadsWithCrash is enabled, the other threads' stack traces are appended, with the same limits.</li>
<li data-list-item-id="e828ef54105689211fdf0a001cd778a1c">Custom segmentation, if provided, is merged with global crash segmentation (custom overrides global), and internal limits are applied to the result.</li>
<li data-list-item-id="ee30d6c1d5e9cb1ad581422a8533a1074">A CrashData object is created with: stack trace, combined segmentation, breadcrumbs, crash metrics, fatal flag, and, where the platform's error provides them, name and description.</li>
<li data-list-item-id="e8b6e9ff31f1e1236c64cbf572c8bc77d">The crash is passed to the crash filter callback, if one is registered. If it returns true, the crash is dropped.</li>
<li data-list-item-id="e9efefaf91e8ce0134c1fae582a201896">The "_ob" metric is calculated, internal limits are applied again, and unsupported data types are removed (see Crash Filtering).</li>
<li data-list-item-id="eae5be67480c2fbd0febc8bf6691dc7de">The crash report is serialized to JSON and added to the request queue, and the breadcrumb list is cleared.</li>
</ol><p>Nothing is recorded while the SDK Behavior Settings key "crt" turns crash recording off.</p><p>For instance method <strong>recordUnhandledException</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.recordUnhandledException(exception: Error/Exception)
CountlyInstance.recordUnhandledException(exception: Error/Exception, customSegmentation: Map&lt;String, Object&gt;)</code></pre><p><strong>Logic:</strong> Records an unhandled (fatal) exception/error. The "_nonfatal" property is set to false.</p><ul>
<li data-list-item-id="ea53f75f01b26ec70acd40432593d7716">The same crash preparation flow as recordHandledException applies.</li>
<li data-list-item-id="e88eefe0223d275eb7f0faec1b7fd53a3">The automatic handler (enableCrashReporting) uses this flow. Developers use this method for errors they catch at the top level themselves, for example in a framework's global error hook.</li>
<li data-list-item-id="efc9521339c04e53096a6234d3e84a75c">The crash report is written to storage synchronously, because the process usually ends right after.</li>
</ul><p>Nothing is recorded while the SDK Behavior Settings key "crt" turns crash recording off.</p><h2 id="h_01CRASH_GENERAL_INFO">General Information</h2><p>Crash reports are shown on the dashboard under the Crashes section. A crash that is not sent is not displayed there. The parameters a crash report can carry are described here:</p><div class="card-grid">
<div class="card">
<div class="card-icon"><a href="https://api.count.ly/api/core/bulk/ingestion" target="_blank" rel="noopener noreferrer"><em class="fa-solid fa-code"></em></a></div>
<p class="card-text"><a class="card-link" href="https://api.count.ly/api/core/bulk/ingestion" target="_blank" rel="noopener noreferrer">API Reference</a></p>
</div>
<div class="card">
<div class="card-icon"><a href="https://support.countly.com/hc/en-us/articles/9290669873305#h_01HJ5V4WX0XFP7FC8ETDC3B96M" target="_blank" rel="noopener noreferrer"><em class="fa-solid fa-car-burst"></em></a></div>
<p class="card-text"><a class="card-link" href="https://support.countly.com/hc/en-us/articles/9290669873305#h_01HJ5V4WX0XFP7FC8ETDC3B96M" target="_blank" rel="noopener noreferrer">Crash Metrics And Data</a></p>
</div>
</div><p>The server accepts a crash report only if it contains "_error", "_app_version" and "_os". All other fields are optional, but the SDK should collect as much information about the device as possible, so that each crash is easier to identify. The server keeps only the fields listed below; any other key in the crash object is ignored.</p><p>A browser SDK sends the browser's user agent with the crash request (<code>metrics={"_ua": ...}</code>). The server then fills in "_os", "_os_version", "_device" and "_browser" from it, so the browser SDK does not need to send them.</p><p><strong>Crash Fields</strong> - The following fields should be collected and sent in the crash report where available:</p><pre class="language-plaintext"><code class="language-plaintext">// Core crash fields
_error        - stack trace string (required)
_nonfatal     - boolean (true = handled, false = unhandled/fatal)
_logs         - breadcrumbs joined with new lines
_custom       - crash segmentation (key/value pairs)
_run          - app run duration in seconds
_background   - whether the app was in the background when the crash occurred
_name         - crash title, for example the error's message; if it is not
                sent, the server uses the first line of _error
_type         - the error's type or class
_ob           - which fields the crash filter changed (see Crash Filtering)

// Device metrics (collected automatically)
_os           - operating system name (required)
_os_version   - OS version
_app_version  - application version (required)
_device       - device model name
_manufacture  - device manufacturer (spelled without the final r, unlike
                the device metric _manufacturer)
_resolution   - screen resolution
_cpu          - CPU info
_opengl       - OpenGL/WebGL version
_root         - whether the device is rooted/jailbroken
_ram_total    - total RAM in MB
_ram_current  - used RAM in MB at crash time
_disk_total   - total disk space in MB
_disk_current - used disk space in MB at crash time
_bat          - battery level (0 - 100)
_orientation  - device orientation at crash time
_online       - network connectivity status
_muted        - whether the device is muted
_signal       - whether the device has cell signal (not in airplane mode)
_view         - current view or page name at crash time
_cvid         - current view ID at crash time, the same value as "cvid" on
                events, so that the crash can be linked to its view (see View
                Tracking). Servers that don't store it yet ignore it

// Platform-specific fields
_native_cpp       - boolean, true when _error holds a native crash dump (minidump)
_binary_images    - binary image addresses/UUIDs for symbolication (Apple platforms)
_build_uuid       - app build UUID (Apple platforms)
_executable_name  - executable binary name (Apple platforms)
_architecture     - CPU architecture (Apple platforms)
_app_build        - app build number, separate from _app_version
_plcrash          - true for reports created by PLCrashReporter (Apple platforms)
_javascript       - true for JavaScript SDKs (browser, Node.js)</code></pre><p>For automatically captured errors, the <strong>_nonfatal</strong> property is false; for errors the developer reports as handled, it is true. Custom key/values can be reported with crash reports as segments, both globally (setCustomCrashSegmentation) and per recorded error.</p><h2 id="h_01CRASH_NATIVE">Native Crashes</h2><p>Where the app can contain native (C/C++) code, the SDK should also capture native crashes (signals such as SIGSEGV), usually through a native crash reporter, for example Breakpad on Android or PLCrashReporter on Apple platforms. A native crash ends the process immediately, so the report is saved at crash time and sent at the next start:</p><ul>
<li data-list-item-id="eed4618799993cf5a107155fa1f7422c0">
<strong>At crash time</strong> - the native handler saves the crash report (for example a minidump) in the app's private storage. The breadcrumbs that exist at that moment are saved in the same crash report (for example in the native crash reporter's custom data), not in a separate file.</li>
<li data-list-item-id="e36fd3089e586fcf6cbac60934b5c6f01">
<strong>At the next start</strong> - the SDK reads every saved report. If the "crashes" consent is given, it builds a crash report from it ("_nonfatal": false, the breadcrumbs from the report in "_logs"; for a minidump, the base64-encoded dump in "_error" and "_native_cpp": true), passes it through the crash filter, queues it, and deletes the file. Without the consent, the file is deleted without sending.</li>
<li data-list-item-id="e675f3fd5b060c6dac7787e64feef3b2a">
<strong>No limits on dumps</strong> - internal limits and stack trace limits are never applied to a native crash dump or to a native crash reporter's report, also not after the filter. A cut dump cannot be read, so the server cannot symbolicate the crash.</li>
<li data-list-item-id="ef64ee53dc56e5098ae2ab16b0f5226fa">
<strong>No values from the new session</strong> - fields that describe the moment of the crash ("_ram_current", "_disk_current", "_bat", "_run", "_orientation", "_online", "_muted", "_background", "_view", "_cvid") are left out when the report is built at the next start, because the SDK would otherwise report the new session's values.</li>
</ul><h2 id="h_01KMJHPNCW076XTRXECPM6Z4H4">Networking and Params</h2><p>The crash report is a JSON object with the fields above ("_custom" is a nested object). It is sent in the "crash" parameter, together with the base request parameters, to the <strong>"/i"</strong> endpoint, through the <strong>request queue</strong>.</p><pre class="language-plaintext"><code class="language-plaintext">curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'crash={"_os":"Android","_os_version":"14","_manufacture":"Samsung","_device":"Galaxy S24","_resolution":"1080x2340","_app_version":"2.1","_cpu":"arm64-v8a","_opengl":"3.2","_ram_current":3072,"_ram_total":8192,"_disk_current":64000,"_disk_total":131072,"_bat":99,"_orientation":"portrait","_root":false,"_online":true,"_muted":false,"_background":false,"_name":"Null Pointer exception","_error":"Some error stack here","_nonfatal":true,"_logs":"logs provided here","_run":180,"_ob":0,"_custom":{"facebook_sdk":"3.5","admob":"6.5"}}'</code></pre><h2 id="h_01KMJHPNCWP0FHNGE3JKZZ98VQ">Storage</h2><p>There is no separate crash storage. A crash report becomes a request in the request queue, which is stored persistently like any other request. A fatal crash is written to storage synchronously, before the SDK hands over to the previous handler.</p><p>Native crash reports are saved at crash time and queued at the next start (see <a href="#h_01CRASH_NATIVE" target="_self">Native Crashes</a>).</p><h2 id="h_01CRASH_CONSENT">Consent</h2><p>The feature depends on the "crashes" consent. Without it, the SDK records no crashes and keeps no breadcrumbs or global crash segmentation, and a saved native crash report found at the next start is deleted without being sent. When the consent is removed, the breadcrumb list is cleared.</p><h2 id="h_01HVK6Q069F0FMF81J1TEDGBJB">Crash Filtering</h2><p>There must be a way to filter and edit the crash report before it is sent to the server: the callback registered at init with setGlobalCrashFilterCallback (see its description above). It receives a "CrashData" object containing all crash-related data, changes it in place, and returns true if the crash must be dropped.</p><p>If the callback throws an error, the SDK logs it and drops the crash, because the filter may exist to remove personal data from the report.</p><p>The crash data object must contain:</p><ul>
<li data-list-item-id="ece3b92bb7af257c3112d671a1a1e540d">Stack trace string, with lines joined with new line symbols</li>
<li data-list-item-id="e86631e14ec6edf79fdb3dc20d9e6488d">List of breadcrumbs</li>
<li data-list-item-id="e92eeef60b6d01f5afca8c23fc5bdd586">Crash metrics</li>
<li data-list-item-id="e7ce81a8929f8021e88f8d8a2109c8744">Crash segmentation</li>
<li data-list-item-id="e30f5608ba4bb9b7366eda53f3abd9e2e">Whether or not the crash is unhandled (fatal)</li>
<li data-list-item-id="e8cea5a66b02b13a97e94cc7c032c4efe">Where the platform's error provides them: the crash <strong>name</strong>, which is the error's type and is sent as "_type", and the crash <strong>description</strong>, which is the error's message and is sent as "_name"</li>
</ul><p>Mind the two meanings of "name". The CrashData field <strong>name</strong> holds the error's type and goes to the server as "_type". The server's "_name" field, the crash title, comes from the CrashData field <strong>description</strong>. The "_ob" bits below follow the CrashData field names: a filter that changes the crash title changes the description, bit 64.</p><p>While preparing "CrashData", SDK internal limits are applied to the <strong>stack trace</strong>, <strong>crash segmentation</strong>, and <strong>breadcrumbs</strong>.</p><p>All of those attributes can be modified. "CrashData" must provide setters and getters to achieve that. Setters must not accept invalid values like null or undefined.</p><p>The SDK must also report to the server which fields the callback changed. To do that, it computes a checksum (for example SHA-256) of each field before and after the callback, and sets one bit per changed field in the integer "_ob" metric:</p><ul>
<li data-list-item-id="e3c1160172a3b0c0cb71b57d26cd0bbbe">01000000 for description -&gt; "_ob" metric will be 64</li>
<li data-list-item-id="e66cce2a1870e5d3d535b347b55eda491">00100000 for name -&gt; "_ob" metric will be 32</li>
<li data-list-item-id="e9b8a5db030f2d5df7b3b5c00e2c99b31">00010000 for stack trace -&gt; "_ob" metric will be 16</li>
<li data-list-item-id="e91c4252e6070c276b0ea1196b389554c">00001000 for crash segmentation -&gt; "_ob" metric will be 8</li>
<li data-list-item-id="e5d32f8ca43fa032cb53227b5dc8b3675">00000100 for breadcrumbs -&gt; "_ob" metric will be 4</li>
<li data-list-item-id="e9acd02c3335b5c2e83abccf67b341527">00000010 for crash metrics -&gt; "_ob" metric will be 2</li>
<li data-list-item-id="eec1127dee339ae55ac94fa00333f70a6">00000001 for unhandled -&gt; "_ob" metric will be 1</li>
</ul><p>For example, if crash segmentation, unhandled, and stack trace are changed, the "_ob" metric must be 25. An SDK whose crash data has no name and description uses only the five lower bits.</p><p>After the crash filtering is completed, SDK internal limits must be applied again to the <strong>stack trace</strong>, <strong>crash segmentation</strong>, and <strong>breadcrumbs</strong> (never to a native crash dump, see Native Crashes). Unsupported data types must also be removed from crash segmentation and crash metrics.</p><p>The "_ob" metric calculation must not be affected by these limit changes. It must only indicate whether the developer modified a field.</p><p>The "_ob" metric is added to the crash metrics and sent to the server.</p><h1 id="01H821RTQ2JN3F965RM2VT8A2G">Events</h1><h2 id="h_01EVENTS_EXPOSED_METHODS">Exposed Methods</h2><p><strong>Instance Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.recordEvent(key: String)
CountlyInstance.recordEvent(key: String, count: int)
CountlyInstance.recordEvent(key: String, count: int, sum: double)
CountlyInstance.recordEvent(key: String, segmentation: Map&lt;String, Object&gt;)
CountlyInstance.recordEvent(key: String, segmentation: Map&lt;String, Object&gt;, count: int)
CountlyInstance.recordEvent(key: String, segmentation: Map&lt;String, Object&gt;, count: int, sum: double)
CountlyInstance.recordEvent(key: String, segmentation: Map&lt;String, Object&gt;, count: int, sum: double, dur: double)
CountlyInstance.recordPastEvent(key: String, segmentation: Map&lt;String, Object&gt;, count: int, sum: double, dur: double, timestamp: long)
CountlyInstance.startEvent(key: String)
CountlyInstance.cancelEvent(key: String)
CountlyInstance.endEvent(key: String)
CountlyInstance.endEvent(key: String, segmentation: Map&lt;String, Object&gt;, count: int, sum: double)</code></pre><h2 id="h_01EVENTS_IMPL_DETAILS">Implementation Details</h2><p>For instance method <strong>recordEvent</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.recordEvent(key: String, segmentation: Map&lt;String, Object&gt;, count: int, sum: double, dur: double)</code></pre><p><strong>Valid values</strong></p><ul>
<li data-list-item-id="eae732fa853de668003e39354974bb278">count is an integer, defaults to 1; values below 1 are ignored with a warning, and the default 1 is used</li>
<li data-list-item-id="e1ae898de4ca3b1bf3c10072691ae8191">sum defaults to 0 and may be negative (for example a refund)</li>
<li data-list-item-id="edbea2bfba7ffbb1ed455a5f46157a8d6">dur is in seconds, defaults to 0; negative values are ignored with a warning, and the default 0 is used</li>
</ul><p><strong>Logic:</strong> Records an event with the given parameters.</p><ul>
<li data-list-item-id="e6eb6f599c70d6eed3f215d6b54768f7b">A unique event ID ("id") is generated for each event (see General Information).</li>
<li data-list-item-id="e8456eff9fe1f38d6f7fef0049af4b59b">Before recording, any pending user profile changes are saved, so that the profile request is queued before the event.</li>
<li data-list-item-id="e05ec624d311179ad8fb4e5d0771ddf72">For custom (developer-provided) events:<ul>
<li data-list-item-id="e29280c82462f79a9356b8f7320604607">The SDK Behavior Settings can turn custom event tracking off ("cet") and filter events and segmentation with blacklists and whitelists ("eb", "ew", "sb", "sw", "esb", "esw"). A filtered event is not recorded, and filtered segmentation keys are removed.</li>
<li data-list-item-id="e089491e6a460d0b824b5b433a9164ecf">The event key is truncated by the "maxKeyLength" internal limit.</li>
<li data-list-item-id="eed4553da99efb1ac7891378d65001602">Segmentation keys are truncated by "maxKeyLength", string values by "maxValueSize", and the number of entries is limited by "maxSegmentationValues" (the first entries are kept).</li>
<li data-list-item-id="ee3c934f283854c183d53c04ede6266b1">"peid" is set to the ID of the previous custom event (an empty string for the first one), and this event becomes the previous custom event. Internal events neither get a "peid" nor move this chain.</li>
<li data-list-item-id="eba43b96e2e9a67f952b8b60db72fe643">Needs the "events" consent.</li>
</ul>
</li>
<li data-list-item-id="e04fb9f5a56ebd5db498b618f35814e5a">Internal events ("[CLY]_" keys) need the consent of their own feature, not the "events" consent (see Internal Events). The behavior settings filters and "cet" are not applied to them. The internal limits don't cut the SDK's own keys and values in them, but the values the developer gives do follow the limits, for example a view name, view segmentation or a feedback answer (see SDK Internal Limits). A "[CLY]_" key that is not a known internal event is treated as a custom event.</li>
<li data-list-item-id="e4cc029b853d3a29fab75da472812a558">"cvid" (current view ID) is added to every event except the view event; the view event gets "pvid" (previous view ID) instead.</li>
<li data-list-item-id="e28f83dca0c4f65f30ed3a9a7456fb23e">Experimental: if visibility tracking is enabled, "cly_v" is added to the segmentation (1 = foreground, 0 = background). If previous name recording is enabled, "cly_pen" (previous event name) and "cly_cvn" (current view name) are added to custom events, and "cly_pvn" (previous view name) to view events. See Experimental.</li>
<li data-list-item-id="e1c366f0570e513680c56fb1c76afebd0">The event is added to the event queue with: key, count, sum, dur, segmentation, timestamp, hour, dow, id, and cvid, pvid or peid. See Event Queue in SDK Storage and Requests.</li>
<li data-list-item-id="e1ac10d2a9b990401683966c05dfb1316">The internal events listed under Immediate Flush Events (see General Information) are sent right away: after recording one, the event queue is moved into a request.</li>
</ul><p>For instance method <strong>recordPastEvent</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.recordPastEvent(key: String, segmentation: Map&lt;String, Object&gt;, count: int, sum: double, dur: double, timestamp: long)</code></pre><p><strong>Valid values</strong></p><ul>
<li data-list-item-id="e567c5b31bb385d994a833fd2c28ed8c6">timestamp is the moment the event happened, in milliseconds since the epoch. A timestamp of 0 or less is ignored with a warning, and the event is recorded at the current time</li>
<li data-list-item-id="ed895eb6b1411311fee80abcea99e6eee">The other values are the same as for recordEvent</li>
</ul><p><strong>Logic:</strong> Records an event that happened earlier. It is for apps that keep their own record of what happened, for example while they were offline or before the SDK was started, and hand it over later.</p><ul>
<li data-list-item-id="e382edf1f5e6925be42b4bb054f1b4ddc">The event gets the given timestamp, used as given, and the hour and day of week of that moment in the device's time zone. The request that carries it still has its own time parameters (see Recording Time of Data)</li>
<li data-list-item-id="e3cdc3ce03f4ba961c6e54be5c53b29c3">Otherwise it is recorded like recordEvent: validation, limits, filters, consent, "peid" and "cvid". These IDs link the event to the state at the time of the call, not to the time it happened</li>
<li data-list-item-id="eb51cecdb122a9cdccfbe2db26fae7c3c">It goes to the end of the event queue like any other event; the queue is not sorted by time</li>
<li data-list-item-id="eb028c9bb2972458a0a6bec031ead2001">Optional: not every SDK needs it. Offer it where apps may collect activity themselves and report it later. An SDK whose apps record everything as it happens can leave it out</li>
</ul><p>For instance method <strong>startEvent</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.startEvent(key: String)</code></pre><p><strong>Logic:</strong> Starts a timed event. The event key and the start time are stored.</p><ul>
<li data-list-item-id="e8ee3680418c688beb500a308d25a3116">If a timed event with the same key is already running, the call is ignored and a warning is logged.</li>
<li data-list-item-id="e920847be01a20fa14c5d8b079dd45899">The timed event runs until endEvent or cancelEvent is called for the same key.</li>
<li data-list-item-id="ee5a6f0c3bc75d9a98c8f75654e8a36e9">Timed events are kept in memory only; running timed events are lost when the app is closed.</li>
<li data-list-item-id="e0ba18e774bcec43b09e1e1bbef391748">All running timed events are cleared when the device ID changes without merge, when the "events" consent is removed, and when the SDK is halted. They are kept when the device ID changes with merge.</li>
</ul><p>For instance method <strong>endEvent</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.endEvent(key: String, segmentation: Map&lt;String, Object&gt;, count: int, sum: double)</code></pre><p><strong>Valid values</strong></p><ul>
<li data-list-item-id="eb6ec1b333db69445af843f86b6abb7ca">count defaults to 1</li>
<li data-list-item-id="e72ae7e8844823b3e149976532db20334">sum defaults to 0</li>
</ul><p><strong>Logic:</strong> Ends a previously started timed event and records it.</p><ul>
<li data-list-item-id="e5e9d4f6004efbc3920df9285ee35377e">If no timed event with the given key is running, the call is ignored and a warning is logged.</li>
<li data-list-item-id="e2164dad70e9a93f958dba57b7278ca98">The duration ("dur") is the time in seconds between the start and this call.</li>
<li data-list-item-id="ebdf5992189b61822b75f27ccf6d400e1">The event is recorded at the moment endEvent is called: its timestamp, hour and day of week are those of the end, like any event recorded at that moment. It is then in the right order after the events recorded while it was running.</li>
<li data-list-item-id="e3799ef75f8eb3455f57de6cef498c4a8">Otherwise it is recorded like recordEvent (validation, limits, peid).</li>
</ul><p>For instance method <strong>cancelEvent</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.cancelEvent(key: String)</code></pre><p><strong>Logic:</strong> Cancels a previously started timed event without recording it.</p><ul>
<li data-list-item-id="e1335b5ffb6468669c631cc86890fe574">If no timed event with the given key is running, the call is ignored and a warning is logged.</li>
<li data-list-item-id="ee1d74372b2ca6f76f092aad7f5e6e659">The timed event entry is removed from the timed events map.</li>
</ul><h2 id="h_01EVENTS_GENERAL_INFO">General Information</h2><p>Events are the basic Countly data reporting tool that conveys something has happened in the app. Common examples are: someone clicked a button, performed a specific action, etc.</p><p>Events can be grouped under two categories:</p><ul>
<li data-list-item-id="ee4b4f906e1e3b64c49e23640f31c5609">Internal Events</li>
<li data-list-item-id="ef59e80775011ad8f75fef5e953f90efe">Developer provided Events (custom events)</li>
</ul><p>Internal Events have a <strong>[CLY]_</strong> prefix in their <strong>key</strong> and are used for providing a <strong>specific</strong> kind of information (a feature) to the server. For example, the Views feature is reported as an internal Event and is displayed in its own section on the server (Analytics &gt; Page Views).</p><p>Developer provided Events can be about any kind of information (<strong>non specific</strong>). All developer provided Events are displayed in an aggregate section (Events &gt; All Events).</p><p>An Event has the following properties:</p><ul>
<li data-list-item-id="e8934047038c69139dd295a1730e0215c">key - Mandatory, non empty string</li>
<li data-list-item-id="e93584c2c06d3a84c55ccfee60fb4a69e">count - Mandatory, integer, minimum 1, defaults to 1</li>
<li data-list-item-id="e1207e76b55b3b32bd2da5644a48d4b2b">sum - Optional, number, can be negative</li>
<li data-list-item-id="e570b77c7176b16386fc7e771ccc6a846">dur - Optional, number of seconds, minimum 0</li>
<li data-list-item-id="ed8a7da2fc8ad7a5e507348dee2dfbdaa">segmentation - Optional, object with key-value pairs</li>
<li data-list-item-id="e42881f47e12683009d513721cb7e3341">timestamp, hour, dow - Mandatory, the time when the event was recorded (see <a href="#01H821RTQ28RTWMDKM06XPTM50" target="_self">Recording Time of Data</a>)</li>
<li data-list-item-id="ec8135fd32d5e09994077225c6e24bd50">id - Mandatory, unique event ID, generated internally</li>
<li data-list-item-id="ed1856bd1f3fcff264910953d42a2f427">pvid - Mandatory for the view internal event only, previous view ID, tracked internally</li>
<li data-list-item-id="e603ad515963a4eb9d1f879b934e0ee0e">cvid - Mandatory for all events except the view internal event, current view ID, tracked internally</li>
<li data-list-item-id="e86a719611248393674860b14aa008464">peid - Mandatory for custom events only, the ID of the previous custom event (empty for the first one), tracked internally</li>
<li data-list-item-id="e6bebab449f30e750a1249a7bd9c940cd">cly_v - Mandatory if <strong>enableVisibilityTracking</strong> is called, added to <strong>segmentation</strong>, indicates whether the app is in the foreground or background; not added to the view internal end events; tracked internally</li>
<li data-list-item-id="ea1613de47cd5b67295b7a89db5425892">cly_pen - Mandatory if <strong>enablePreviousNameRecording</strong> is called, added to <strong>segmentation</strong>, previous event name, only added to custom events, tracked internally</li>
<li data-list-item-id="e88021cebd8db2c91a663cc5cd7256cfb">cly_pvn - Mandatory if <strong>enablePreviousNameRecording</strong> is called, added to <strong>segmentation</strong>, previous view name, only added to view internal events, tracked internally</li>
<li data-list-item-id="eb6ff4bff983f9eab574d8355bed81aff">cly_cvn - Mandatory if <strong>enablePreviousNameRecording</strong> is called, added to <strong>segmentation</strong>, current view name, only added to custom events, tracked internally</li>
</ul><p><strong>Event ID Generation:</strong> Each event gets a unique ID, for example 6 bytes from a secure random generator, base64-encoded, followed by the millisecond timestamp. The server stores it with the event and uses "id", "cvid", "pvid" and "peid" to link events to each other and to views.</p><p>More on Event formatting and information about the feature can be found in the documents below:</p><div class="card-grid">
<div class="card">
<div class="card-icon"><a href="https://api.count.ly/api/core/bulk/ingestion" target="_blank" rel="noopener noreferrer"><em class="fa-solid fa-code"></em></a></div>
<p class="card-text"><a class="card-link" href="https://api.count.ly/api/core/bulk/ingestion" target="_blank" rel="noopener noreferrer">API Reference</a></p>
</div>
<div class="card">
<div class="card-icon"><a href="https://support.countly.com/hc/en-us/articles/4403721560857" target="_blank" rel="noopener noreferrer"><em class="fa-solid fa-person-skiing-nordic"></em></a></div>
<p class="card-text"><a class="card-link" href="https://support.countly.com/hc/en-us/articles/4403721560857" target="_blank" rel="noopener noreferrer">Events</a></p>
</div>
</div><p>Here are some examples:</p><p><strong>User logged into the game:</strong></p><pre class="language-plaintext"><code class="language-plaintext">{ key: 'login', count: 1 }</code></pre><p><strong>User completed a level in the game with a score of 500:</strong></p><pre class="language-plaintext"><code class="language-plaintext">{ key: 'level_completed', count: 1, segmentation: { level: 2, score: 500 } }</code></pre><p><strong>User purchased something in the app worth 2.99 on the main screen:</strong></p><pre class="language-plaintext"><code class="language-plaintext">{ key: 'purchase', count: 1, sum: 2.99, dur: 30, segmentation: { screen: 'main' } }</code></pre><p>Your SDK should provide methods to cover these combinations, either by default values or by function parameter overloading, as the recordEvent forms under Exposed Methods show.</p><p><strong>Event Queue Threshold:</strong> events are combined into one request when the queue reaches the threshold (<code>setEventQueueSizeToSend</code>, 100 by default, server key <code>eqs</code>), or on a browser SDK's short heartbeat; see <a href="#01H821RTQ2GJ97A0QH0FE86ZBM" target="_self">Event Queue</a>.</p><p><strong>Immediate Flush Events:</strong> Certain internal events bypass the queue threshold and trigger an immediate flush: NPS events (<code>[CLY]_nps</code>), Survey events (<code>[CLY]_survey</code>), Rating events (<code>[CLY]_star_rating</code>), and Push action events (<code>[CLY]_push_action</code>). They report that a feedback widget was answered or closed, or that a notification was tapped. Sending them at once lets the server stop offering a widget the user has answered, and keeps a tap that is followed by the app closing. Other internal events do NOT trigger an immediate flush.</p><h2 id="h_01KMJHPNCWBZ6FGQCNH3REJN9N">Networking and Params</h2><p>Event request structure is:</p><pre class="language-plaintext"><code class="language-plaintext">events : json array containing event objects
event object: {
    "key": "EVENT_NAME",
    "count": EVENT_COUNT,
    "sum": EVENT_SUM,
    "dur": EVENT_DUR,
    "segmentation": EVENT_SEGMENTATION,
    "timestamp": EVENT_TIMESTAMP,
    "hour": HOUR,
    "dow": DoW,
    "id": EVENT_ID,
    "cvid": CURRENT_VIEW_ID,    // or "pvid" for the view event
    "peid": PREVIOUS_EVENT_ID   // custom events only
}</code></pre><p>Event requests are sent to the <strong>"/i"</strong> endpoint, through the <strong>request queue</strong>.</p><pre class="language-plaintext"><code class="language-plaintext">curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'events=[{"key":"purchase","count":1,"sum":2.99,"dur":30,"segmentation":{"screen":"main"},"timestamp":1761638400000,"hour":10,"dow":2,"id":"T0QxZ2kq1761638400000","cvid":"view-123","peid":""}]'</code></pre><h2 id="h_01KMJHPNCW4B7AHYXA0PKQATAN">Storage</h2><p>Events have their own queue, the <a href="#01H821RTQ2GJ97A0QH0FE86ZBM" target="_self">event queue</a>. It is written to persistent storage on every change, so that recorded events survive the app being closed before they are sent. When the threshold is reached, the events are moved into a request in the request queue.</p><p>Running timed events are kept in memory only (see Timed Events).</p><h2 id="h_01EVENTS_CONSENT">Consent</h2><p>Custom events and timed events depend on the "events" consent. Internal events depend on the consent of their own feature instead (see Internal Events).</p><h2 id="01H821RTQ2TT1GSM7YTBEN4F21">Internal Events</h2><p>The call for recording events should support recording Countly internal events. If consent is required, the ability to record them is governed only by their respective feature consents; it is in no way influenced by the "events" consent. If consent for a feature is given and "recordEvent" is used to record that feature's internal event, it is recorded even if no "events" consent is given. If consent for a feature is not given and "recordEvent" is used to record its internal event, it is not recorded even if "events" consent is given. If no consent is required, they are recorded as well.</p><p>At the current moment there are the following internal events and their respective required consent:</p><ul>
<li data-list-item-id="eb99906df3d3e2f43e2786198f1fc9b82">
<strong>[CLY]_nps</strong> - "feedback" consent</li>
<li data-list-item-id="e4e4496a035e34f9084734182d9b22d2c">
<strong>[CLY]_survey</strong> - "feedback" consent</li>
<li data-list-item-id="eb77f798e7506f2b2742bbf26b3dd9e5f">
<strong>[CLY]_star_rating</strong> - "star-rating" or "feedback" consent</li>
<li data-list-item-id="ed72bb137757bcfdd36cdd6060d4ae55a">
<strong>[CLY]_view</strong> - "views" consent</li>
<li data-list-item-id="e9bf2617f828a2fb75804fb7077816810">
<strong>[CLY]_orientation</strong> - "users" consent</li>
<li data-list-item-id="e2f1c542d8bd032831f6ea652bfb23ba2">
<strong>[CLY]_push_action</strong> - "push" consent</li>
<li data-list-item-id="eeef22bbb03ed686419994e0944155ef5">
<strong>[CLY]_action</strong> - "clicks" or "scrolls" consent</li>
<li data-list-item-id="e78c7de6d217a362fef36050c50696785">
<strong>[CLY]_content_shown</strong> and <strong>[CLY]_content_interacted</strong> - "content" consent; a content page records them (see Content Zone)</li>
</ul><p>A "[CLY]_" key that is not in this list is treated as a custom event: it needs the "events" consent.</p><p>Browser SDKs also record <code>linkClick</code> events themselves (see <a href="#h_01PLATFORM_BROWSER_LINKS" target="_self">Link Tracking</a>). Their key has no "[CLY]_" prefix, so the server shows them with the custom events, but they need the "clicks" consent instead of "events".</p><p>Example 1:</p><ol>
<li data-list-item-id="e4ce2dacb91d83a0c3230f24f0c27b19a">"events" consent is given, but "views" consent is not given</li>
<li data-list-item-id="e16c6d675ae68d556fad9dd646d343756">dev calls "recordEvent('[CLY]_view')"</li>
<li data-list-item-id="ec78223ced7c4f2807e613d49f3b11173">event is not recorded</li>
</ol><p>Example 2:</p><ol>
<li data-list-item-id="ef909d0e310e0a91ad6aa65a94be1b656">"events" consent is given, and "views" consent is also given</li>
<li data-list-item-id="e1ab2626e538fc1418e180677e63ec7f8">dev calls "recordEvent('[CLY]_view')"</li>
<li data-list-item-id="e4b759a27f43239c3c0bb288dba595c86">event is recorded</li>
</ol><p>Example 3:</p><ol>
<li data-list-item-id="ee08a251a59fa0e6902ca3c8f1c4382f6">"events" consent is not given, but "views" consent is given</li>
<li data-list-item-id="ed1dffdb0da2cfdabee965e10d8dafb72">dev calls "recordEvent('[CLY]_view')"</li>
<li data-list-item-id="ef63e6665435defa8b9f94fc764d3b0d5">event is recorded</li>
</ol><h2 id="01H821RTQ26ND225EPAXZPHS8B">Timed Events</h2><p>Time can be reported with the <strong>dur</strong> property of an event. It is good practice to let the developer measure periods with the SDK API: startEvent, endEvent and cancelEvent, described under Implementation Details.</p><p>If possible, the SDK may provide a way to start multiple timed events with the same key, such as returning an event instance from the start method and calling the end method on that instance. Otherwise a key has at most one running timed event, as those methods describe.</p><h1 id="01H821RTQ2TZF21BH3ZSR8XHNW">Device Metrics</h1><h2 id="h_01KMJHPNCWQ993J643V3VP9BYW">Exposed Methods</h2><p><strong>Config Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.setMetricOverride(metricOverride: Map&lt;String, String&gt;)</code></pre><p><strong>Instance Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.recordMetrics(metricOverride: Map&lt;String, String&gt;)</code></pre><h2 id="h_01KMJHPNCWSZTESZ3N0459AGVD">Implementation Details</h2><p>For config method <strong>setMetricOverride</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.setMetricOverride(metricOverride: Map&lt;String, String&gt;)</code></pre><p><strong>Valid values</strong></p><ul>
<li data-list-item-id="eb8f26fc5009dadc6a9cc7b2f4ff7e259">A null or empty map is ignored with a warning.</li>
<li data-list-item-id="ebb8d9678f63339355fa27ced27418569">Null or empty keys and values are skipped with a warning.</li>
</ul><p><strong>Logic:</strong> Every time the SDK builds metrics, it first collects the device's own values and then applies these overrides: an override replaces the collected value with the same key.</p><ul>
<li data-list-item-id="e1feacd2857b387d4d1f1037a6cbd37f0">An override of "_app_version" also changes the "av" parameter of every request.</li>
<li data-list-item-id="ed0bd1938bae2dc5e709fa3505c0c6ff1">The server keeps only the metric keys listed in General Information, so an override with any other key is not stored.</li>
<li data-list-item-id="ef58c82cffafaf4ebfdbc05604fe37457">The overrides are kept in memory for the life of the SDK instance.</li>
</ul><p>For instance method <strong>recordMetrics</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.recordMetrics(metricOverride: Map&lt;String, String&gt;)</code></pre><p><strong>Valid values:</strong> metricOverride is nullable; null or empty keys and values are skipped with a warning</p><p><strong>Logic:</strong> Sends the device metrics without starting a session, so that the user's profile and the metric reports are updated.</p><ol>
<li data-list-item-id="e1d48b4bead20185fc0bd39f00dd3ee21">The SDK collects the device metrics.</li>
<li data-list-item-id="ef29734b0a64a17608c7e65d168758324">It applies the overrides from the config, then the overrides given to this call.</li>
<li data-list-item-id="e3152fb8487124a8ba8891c4cfc1cc2eb">It queues a request with the base request parameters and a "metrics" parameter holding the result.</li>
</ol><h2 id="h_01KMJHPNCWRZMP8KERV0ENB55Q">General Information</h2><p>Metrics describe the device and the app: the operating system, the device model, the app version, the screen, the language, and so on. The server shows them in its technology reports (platforms, devices, app versions, resolutions, densities, carriers, languages, sources, browsers) and keeps the latest values in the user's profile.</p><p>Metrics are sent:</p><ul>
<li data-list-item-id="e4a8aff7a76d1afa83ed4cb6868589c43">with <code>begin_session=1</code>, on every session start;</li>
<li data-list-item-id="e31cd8b9e26505c541b6575d4e7c82c15">with remote config fetch requests, so that the server can choose values by device;</li>
<li data-list-item-id="e8c336dfdc7eb46dcc957a2709819e46f">with the health check, which carries only <code>_app_version</code>;</li>
<li data-list-item-id="eb462396ae0e92d693cce15bf3db0a9ef">with <code>recordMetrics</code>.</li>
</ul><p>Metrics added to a request need the "metrics" consent, in addition to the consent of the feature that sends the request (see Consent below).</p><p>A browser SDK also adds <code>metrics</code> with only <code>_ua</code> to every request. The server derives the operating system, the browser and the device from it.</p><p>The SDK collects metrics fresh every time it builds them; it does not keep the values from init, so that changes such as a new locale are picked up. It should collect as many metrics as the platform allows, and the developer can override them (<code>setMetricOverride</code>). Possible metrics are listed in the documents below:</p><div class="card-grid">
<div class="card">
<div class="card-icon"><a href="https://api.count.ly/api/core/bulk/ingestion" target="_blank" rel="noopener noreferrer"><em class="fa-solid fa-code"></em></a></div>
<p class="card-text"><a class="card-link" href="https://api.count.ly/api/core/bulk/ingestion" target="_blank" rel="noopener noreferrer">API Reference</a></p>
</div>
<div class="card">
<div class="card-icon"><a href="https://support.countly.com/hc/en-us/articles/9290669873305#h_01HJ5PA5GMQSE8ATC3FJ6VAGP3" target="_blank" rel="noopener noreferrer"><em class="fa-solid fa-microchip"></em></a></div>
<p class="card-text"><a class="card-link" href="https://support.countly.com/hc/en-us/articles/9290669873305#h_01HJ5PA5GMQSE8ATC3FJ6VAGP3" target="_blank" rel="noopener noreferrer">Metrics Collected By Us</a></p>
</div>
</div><p><strong>Complete Device Metrics List:</strong> The server keeps only these keys; any other key in "metrics" is ignored.</p><pre class="language-plaintext"><code class="language-plaintext">_os              - operating system name, one of the names listed below
_os_version      - OS version only, without the OS name (e.g., "14", "17.4")
_device          - device model name (e.g., "Pixel 8", "iPhone15,2")
_device_type     - device form factor: "mobile", "tablet", "desktop", "smarttv", "wearable"
_manufacturer    - device manufacturer (e.g., "Samsung"), where available
_resolution      - screen resolution in pixels, "WIDTHxHEIGHT" (e.g., "1080x2340")
_density         - screen density in the platform's own format (e.g., "XHDPI" on
                   Android, "@2x" on Apple platforms, the devicePixelRatio such as
                   1.25 in browsers)
_locale          - device language and region (e.g., "en_US"; the server also accepts "en-US")
_app_version     - application version (the same value as the "av" parameter)
_carrier         - mobile carrier name; left out when the platform cannot provide it
                   (for example "--" on iOS 16.4 and later)
_store           - the store or source the app was installed from, where available
_has_hinge       - whether the device is foldable, where available
_browser         - browser name (browser SDKs)
_browser_version - browser version (browser SDKs)
_ua              - user agent string (browser SDKs)</code></pre><p>All SDKs must identify the same platform with the same string, so the <strong>_os</strong> metric must be one of these names. The server matches them without regard to case and uses them to keep each platform's OS versions apart; an unknown name mixes the OS versions of different platforms in the reports. The version goes into <strong>_os_version</strong>, not into the name ("Windows" and "10", not "Windows 10").</p><ul>
<li data-list-item-id="ebc3ea0455f3bb21a9aa57d7e530f1eaa">
<strong>Android</strong> - for Android</li>
<li data-list-item-id="e93597417cb7ed5603c8e5b944dee9e33">
<strong>iOS</strong> - for iOS and iPadOS</li>
<li data-list-item-id="e9e05afde633f74404150b727c338397d">
<strong>macOS</strong> - for macOS</li>
<li data-list-item-id="ef628f19ac00f13a3a15afb0ae173a4e7">
<strong>tvOS</strong> - for Apple TV</li>
<li data-list-item-id="e38f4b3e5dd0c20c6fa5b584279065c05">
<strong>watchOS</strong> - for Apple Watch</li>
<li data-list-item-id="ed0c1927601a86ab6d3d39f139c41541d">
<strong>visionOS</strong> - for Apple Vision Pro</li>
<li data-list-item-id="e968cb79affd9f5c24da1f2c757587a78">
<strong>HarmonyOS</strong> - for HarmonyOS</li>
<li data-list-item-id="ec786b8864671f2f791befd85c64d293d">
<strong>Windows</strong> - for Windows</li>
<li data-list-item-id="e31e6d9adf12221662f40ccaf4cb3bb9a">
<strong>Windows Phone</strong> - for Windows Phone</li>
<li data-list-item-id="e5491a4828739133d62fc93599d9b01bb">
<strong>Linux</strong> - for Linux</li>
<li data-list-item-id="e4c8e06dbbf961850719213a4222b296d">
<strong>Unix</strong> - for Unix</li>
<li data-list-item-id="e331271d21f956e25d50a31195a8dfae7">
<strong>webOS</strong> - for webOS</li>
<li data-list-item-id="e9e30c763c7aba0a79fe5cbc61f0ff5ba">
<strong>Tizen</strong> - for Tizen</li>
<li data-list-item-id="e85dd544492912c5610f57fc9b82fa46c">
<strong>Roku</strong> - for Roku</li>
<li data-list-item-id="e7e82cda744475fc1c5d621f965e38b54">
<strong>Amazon Fire TV</strong> - for Amazon Fire TV</li>
<li data-list-item-id="e3229eeebb8e0638444507096c05776ab">
<strong>BlackBerry</strong> - for BlackBerry</li>
<li data-list-item-id="e41405cc77f2c7554b37644f27b7b4841">
<strong>Symbian</strong> - for Symbian</li>
<li data-list-item-id="e29d5113a5b596c753300a1325fcccf1b">
<strong>BeOS</strong> - for BeOS</li>
<li data-list-item-id="e6cfa1fa1eaecefef5dcf1408f859a1f1">
<strong>QNX</strong> - for QNX</li>
<li data-list-item-id="e22d342b40470eaf7fbff1f63d1d4270c">
<strong>os/2</strong> - for OS/2</li>
<li data-list-item-id="ec9bf359a3f7fe30bdc29896caea57cbc">
<strong>Open BSD</strong> - for Open BSD</li>
<li data-list-item-id="eeb7e12346e2add2b3a778d39bb921efe">
<strong>Sun OS</strong> - for Sun OS</li>
<li data-list-item-id="e8cdf0c0f82361fbc64ee49961172e9c0">
<strong>Unity Editor</strong> - for the Unity editor</li>
<li data-list-item-id="e123b0a948a9d2630345b607d17101607">
<strong>SearchBot</strong> - for SearchBots</li>
<li data-list-item-id="e23e6a98e8d274f409084f33612399167">
<strong>Unknown</strong> - if the operating system is unknown</li>
</ul><h2 id="h_01KMJHPNCW5MN0ST1D8M4D04FX">Networking and Params</h2><p>A manual metrics request is formed like:</p><pre class="language-plaintext"><code class="language-plaintext">metrics : metrics formed like json object</code></pre><p>Metrics requests are sent to the <strong>"/i"</strong> endpoint, through the <strong>request queue</strong>.</p><pre class="language-plaintext"><code class="language-plaintext">curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'metrics={"_os":"Android","_os_version":"14","_device":"Pixel 8","_device_type":"mobile","_manufacturer":"Google","_resolution":"1080x2400","_density":"XHDPI","_locale":"en_US","_app_version":"2.1","_carrier":"Vodafone","_has_hinge":"false"}'

# and if you are sending with begin session add following parameter
# --data 'begin_session=1'</code></pre><h2 id="h_01KMJHPNCWMC3Z6AEAVP2PK4BG">Storage</h2><p>Metrics are not stored. They are collected from the device every time they are needed. Only the metric overrides provided in the config are kept in memory.</p><h2 id="h_01KMJHPNCWVMSWRM56MY23A8YB">Consent</h2><p>Metrics need the "metrics" consent wherever they are sent, in addition to the consent of the feature that sends them:</p><ul>
<li data-list-item-id="e2c712506f1e07e6d81c55f3c572eba73">A session start carries metrics only with both the "sessions" and the "metrics" consent. With "sessions" alone, the begin_session request is sent without metrics.</li>
<li data-list-item-id="e87d4a2947a956c32a65056e36efb46f9">A remote config fetch carries metrics only with the "metrics" consent; the fetch itself needs "remote-config".</li>
<li data-list-item-id="ecea1d3381c2b625a594f4a54905037a6">The health check carries <code>_app_version</code> only with the "metrics" consent; the health check itself needs no consent.</li>
<li data-list-item-id="eab2cd9c6ad5a28d5134638de79fcf9d5">Manual metrics (<code>recordMetrics</code>) need the "metrics" consent.</li>
</ul><p>The <code>_ua</code> that a browser SDK adds to every request needs no consent, because the browser sends the same user agent in the header of every request anyway.</p><h1 id="01H821RTQ2PBMNS9Y0ASD9A6E7">Sessions</h1><h2 id="h_01SESSION_EXPOSED_METHODS">Exposed Methods</h2><p><strong>Config Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.enableManualSessionControl()
CountlyConfig.enableManualSessionControlHybridMode()
CountlyConfig.setUpdateSessionTimerDelay(delay: int)</code></pre><p><strong>Instance Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.beginSession()
CountlyInstance.updateSession()
CountlyInstance.endSession()</code></pre><h2 id="h_01SESSION_IMPL_DETAILS">Implementation Details</h2><p>For config method <strong>enableManualSessionControl</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.enableManualSessionControl()</code></pre><p><strong>Logic:</strong> Enables manual session control. When enabled, the SDK does not automatically handle beginning, updating, and ending sessions. The developer must call beginSession, updateSession, and endSession manually. Server override: the SDK Behavior Settings key "ast" can turn automatic session tracking on (and off). While it is on, the manual session methods are ignored with a warning.</p><p>For config method <strong>enableManualSessionControlHybridMode</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.enableManualSessionControlHybridMode()</code></pre><p><strong>Logic:</strong> Enables hybrid manual session control mode. Optional: an SDK may leave it out. In this mode:</p><ul>
<li data-list-item-id="e73d666126358f620fbfbd802b4cf3f6d">The developer must manually call beginSession and endSession</li>
<li data-list-item-id="e40ef0be802b0ac5edffee4fde96740a9">Session updates are sent automatically by the SDK, on the update timer</li>
<li data-list-item-id="eb442938897b80abb28839584c57bc715">This only works when manual session control is also enabled</li>
<li data-list-item-id="e013a466a0a9b94ba804a434d3d55a61f">Calls to updateSession are ignored with a warning in hybrid mode</li>
</ul><p>For instance methods <strong>beginSession / updateSession / endSession</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.beginSession()
CountlyInstance.updateSession()
CountlyInstance.endSession()</code></pre><p><strong>Logic:</strong> These methods only work when manual session control is enabled. If automatic session tracking is active, the calls are ignored with a warning.</p><p><code>beginSession</code></p><ul>
<li data-list-item-id="e487e7af424cc681e6ac274f74e6020e3">Requires the "sessions" consent, and session tracking allowed by the SDK Behavior Settings (key "st")</li>
<li data-list-item-id="e70aec4a6069c8ce15e927e5d5e28cf00">If a session is already running, the call is ignored with a warning, and the invalid call is counted in the health check (log code w760)</li>
<li data-list-item-id="e4a9b46c2d9609d52df0bba67e35224a4">Saves any pending user profile changes first</li>
<li data-list-item-id="e67fb234b5fe2823bd07dddda300e0b81">Sends a begin_session request that includes the metrics (with the "metrics" consent, see Device Metrics) and the location data (if set)</li>
<li data-list-item-id="e3f02851ff785639ca2179b30b2517cde">If orientation tracking is enabled, records the current orientation</li>
<li data-list-item-id="e43ef34c157f0f04b3533313fb6ee548b">Starts measuring the session duration</li>
</ul><p><code>updateSession</code></p><ul>
<li data-list-item-id="ee658f25703920ed2fc17e4543ca1104b">Requires the "sessions" consent, and session tracking allowed by "st"</li>
<li data-list-item-id="ee6c1f99b93941f3f3cf8e2e1af0150ca">If no session is running, the call is ignored with a warning and counted in the health check (log code w760). The server would otherwise start a new session from it.</li>
<li data-list-item-id="e337836482be350c866d4ebda7571c158">Saves any pending user profile changes, then sends session_duration with the seconds elapsed since the last session request</li>
<li data-list-item-id="eb188711cbfa09f72fbe0037f78b50475">Ignored in hybrid mode (the SDK sends the updates itself)</li>
</ul><p><code>endSession</code></p><ul>
<li data-list-item-id="e439bcb8b2a58d299de9e058feba2a982">Requires the "sessions" consent. A session that is running when the server turns session tracking off ("st") still ends normally.</li>
<li data-list-item-id="ee6709cc632bd41a4e7e62a6695fc5b39">If no session is running, the call is ignored with a warning and counted in the health check (log code w760). The server would otherwise start a new session from it.</li>
<li data-list-item-id="ed113d79f8a8b03ad6450c58c49daf9f0">Moves pending events into a request and saves pending user profile changes first, so that they are recorded inside the session</li>
<li data-list-item-id="ef788a668cbfa87c8ce649df168ee9279">Sends an end_session request with the seconds elapsed since the last session request</li>
<li data-list-item-id="e792f42dfb1ecb8c86d5ca4d097c060ff">Resets the "first view" state of view tracking</li>
</ul><h2 id="h_01SESSION_GENERAL_INFO">General Information</h2><p>For SDKs to track user sessions, there are 3 kinds of calls:</p><ul>
<li data-list-item-id="e5fec04fadbfd08f4449df690e50e209f">begin_session - indicates that a session was just started or the app came to the foreground</li>
<li data-list-item-id="ea6700c4b098c5bf5a8dc4eb88c990679">end_session - indicates that the session ended or the app went to the background</li>
<li data-list-item-id="eead5d69d7b6ccaac7e97e9d4862e3d07">session_duration (update) - indicates that the session is still continuing and records the elapsed time since the last update or begin_session call</li>
</ul><p>SDK sessions can be managed in 2 ways:</p><ul>
<li data-list-item-id="e7fd8b074ac643c23af95d8c47a233431">automatically by the SDK - session requests are sent according to the app lifecycle, together with automatic session update requests after periodic timeframes (60 seconds by default). This is the default in app SDKs and browser SDKs.</li>
<li data-list-item-id="e23344ef4f2d42193a63d4998668cba61">manually by the developer - session requests are triggered by the developer, including the periodic update requests. SDKs without an app lifecycle (server-side and command line SDKs) offer only manual sessions.</li>
</ul><p>The SDK measures the session duration with a monotonic clock where the platform has one, so that changes of the device's clock do not distort it. It reports whole seconds and carries the fraction of a second that was not reported over to the next session request.</p><h2 id="h_01KMJHPNCWRF5ZB6JHE2XPCQT6">Networking and Params</h2><p>Here is the API documentation for sessions:</p><div class="card-grid"><div class="card">
<div class="card-icon"><a href="https://api.count.ly/api/core/bulk/ingestion" target="_blank" rel="noopener noreferrer"><em class="fa-solid fa-code"></em></a></div>
<p class="card-text"><a class="card-link" href="https://api.count.ly/api/core/bulk/ingestion" target="_blank" rel="noopener noreferrer">API Reference</a></p>
</div></div><p id="01H821RTQ2GGYNVHKPW17BBMW4"><strong>Starting a Session</strong></p><p>The SDK sends the <strong>begin_session=1</strong> param. The same request also contains the metrics parameter (with the "metrics" consent) and, if set, the location parameters.</p><pre class="language-plaintext"><code class="language-plaintext">curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'begin_session=1' \
  --data 'metrics={...}'</code></pre><p id="01H821RTQ37TYR08W9RYQWN3KQ"><strong>Session Update</strong></p><p>On every tick of the update timer (60 seconds by default), the session is extended by sending the <strong>session_duration</strong> param with the number of seconds that passed since the previous session request (begin_session or session_duration, whichever was last). It might look something like:</p><pre class="language-plaintext"><code class="language-plaintext">curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'session_duration=60'</code></pre><p id="01H821RTQ3MYH265462NQMHNBT"><strong>Ending a Session</strong></p><p>The SDK sends the <strong>end_session=1</strong> param, including the <strong>session_duration</strong> parameter with how many seconds passed since the last session request (begin_session or session_duration, whichever was last). It might look something like this:</p><pre class="language-plaintext"><code class="language-plaintext">curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'end_session=1' \
  --data 'session_duration=60'</code></pre><p>How the server treats these requests:</p><ul>
<li data-list-item-id="e59aa5277bd043eb9364b786fd721cdd7">It caps each session_duration value at its configured limit (24 hours by default) and turns a negative value into 30 seconds.</li>
<li data-list-item-id="eedf8d86d87df853ea4fd36e9762a2481">A session_duration or end_session that arrives while the server has no running session for the user starts a new session. That is why the SDK must never send them without a running session.</li>
<li data-list-item-id="ee4e65d9c47541625f48a9ad021739271">A begin_session that arrives while the previous session is still open closes that session first.</li>
</ul><p id="01H821RTQ3T4K0EMQWE7D4JWEZ">Here are a few example requests generated by different session lengths:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">2 min 30 second session</span> <span class="tabs-link">30 second session</span>
</div>
<div class="tab"><pre class="language-plaintext"><code class="language-plaintext">begin_session=1&amp;metrics={...} // first begin session request
session_duration=60 // first update session request
session_duration=60 // second update session request
end_session=1&amp;session_duration=30 // end session request</code></pre></div>
<div class="tab is-hidden"><pre class="language-plaintext"><code class="language-plaintext">begin_session=1&amp;metrics={...} // first begin session request
end_session=1&amp;session_duration=30 // end session request</code></pre></div>
</div><h2 id="h_01KMJHPNCWE2AAY119XZMJ0FKH">Storage</h2><p>Sessions are not stored directly. Their requests are added to the request queue like any other request. A session that was still running when the app was killed is not ended by the SDK; the server closes it when the next begin_session arrives.</p><h2 id="h_01SESSION_CONSENT">Consent</h2><p>The feature depends on the "sessions" consent. When the consent is removed, the SDK ends the running session right away. When the consent is given while the app is in the foreground and automatic session tracking is active, the SDK begins a session.</p><h2 id="01H821RTQ2DTYYJPMQ33PBQ6PG">Automatic Session Tracking</h2><p>Automatic session tracking is the <strong>default behavior</strong> in app SDKs and browser SDKs. The SDK manages the full session lifecycle (begin, periodic updates, and end) without any explicit calls from the developer. Sessions are tied to the platform's app lifecycle.</p><h3 id="h_01KMJHPNCWSN082ADMH6FWGMNN">How It Works</h3><p>For apps that have a visual component (not command line or server-side tracking), the SDK tracks sessions while the app is visible and in the foreground:</p><ul>
<li data-list-item-id="ecd11af85849e5b853869cba8259b0434">
<strong>Session begins</strong> when the app enters the foreground (first visible screen)</li>
<li data-list-item-id="e028a96706de39707341d35ab5a07510d">
<strong>Session updates</strong> are sent periodically (every 60 seconds by default) while the app remains in the foreground</li>
<li data-list-item-id="ed0a2d1d263e015db474ad5e5b8919348">
<strong>Session ends</strong> when the app goes to the background (no visible screens remain)</li>
</ul><p>Returning to the foreground after being in the background starts a <strong>new session</strong> (subject to the <a href="#01H821RTQ3ZVV6YVP2FHVE6DKE" target="_self">session cooldown</a> on the server).</p><h3 id="h_01KMJHPNCW1J13S7JW3QVK919X">Lifecycle Integration</h3><p>The SDK must integrate with the platform's app lifecycle to trigger session events correctly. Regardless of platform, the core principles are:</p><ul>
<li data-list-item-id="efdef9282daebaae06650614d4d1ccb3e">Hook into the platform's lifecycle observers to detect foreground/background transitions.</li>
<li data-list-item-id="e7c29f347409991099a6bec7e2d4c56af">On platforms where multiple visual components have independent lifecycles, maintain an <strong>internal counter</strong> to track active components. A <code>begin_session</code> is sent only on the 0 &gt; 1 transition, and an <code>end_session</code> only on 1 &gt; 0. Intermediate transitions must NOT trigger session events.</li>
<li data-list-item-id="e92e197fd34a210a886f67b94d232fff3">Where possible, register lifecycle callbacks automatically during initialization. Otherwise, the developer must forward lifecycle events to the SDK manually.</li>
<li data-list-item-id="e281b8d0779b027d6c6628f36a59f7c48">While a session is active, send periodic <code>session_duration</code> updates every <strong>60 seconds</strong> (configurable, minimum 1 second). Updates report the elapsed seconds since the last session request.</li>
</ul><h3 id="h_01KMJHPNCWPD79S0NMH9CHTB62">Precautions</h3><ul>
<li data-list-item-id="e8339fae8d574fa221781bd1471fd346a">Component recreation events (e.g., screen rotation) should NOT trigger session begin/end; the internal counter handles this correctly.</li>
<li data-list-item-id="e0a16667e80f1d8fc6a6cd4b53ab7d67b">If the SDK is initialized while the app is already in the foreground, it detects this and sends <code>begin_session</code> immediately.</li>
<li data-list-item-id="e00f859fded0e4e2671408188735bbad4">Unbalanced lifecycle calls (counter going negative) are ignored with an error log.</li>
<li data-list-item-id="ec4b6220a9c0f41a36262f61fe8944171">Consent withdrawal mid-session ends the session immediately. Consent granted while in the foreground begins one automatically.</li>
<li data-list-item-id="e924ee5c5efd04efab26d993a43c975d1">Changing the device ID without merge ends the running session under the old device ID and begins a new one under the new device ID, if the consent allows it: while consent is required, the change removes all consent, and the new session waits until the app gives the "sessions" consent again. With merge, the session continues.</li>
<li data-list-item-id="e10cad57e7ebad8caa699a8cfcb592a1f">The SDK Behavior Settings key "ast" can turn automatic session tracking off and on, overriding the developer's choice. When the key "st" turns session tracking off, no new session begins; a session that is already running still ends normally.</li>
</ul><h3 id="h_01SESSION_BROWSER">Browser SDKs</h3><p>A browser has no app lifecycle in the same sense, and a visit usually spans several page loads. A browser SDK therefore follows these rules:</p><ul>
<li data-list-item-id="e48f6532188dedad88801f253af2c069c">Automatic session tracking starts at init, like in apps. A developer who wants to control sessions (for example in a single-page app) enables manual session control.</li>
<li data-list-item-id="e3f5f706916ad05c12f316d2e290798a0">A session continues across page loads of the same site. The SDK keeps the session in storage (a session cookie) for a configurable time after the last activity, 30 minutes by default. Leaving a page sends only the elapsed duration, not end_session. If the next page loads within that time, the session continues; otherwise the next page load begins a new session, and the server closes the previous one when that begin_session arrives.</li>
<li data-list-item-id="e0f1875a8a0b39ba5fd30e9e60f2854e4">Session time is counted only while the page is visible and focused, and while the user has been active within a configurable time (20 minutes by default). Mouse, keyboard, scroll or click input resumes the counting.</li>
<li data-list-item-id="e75e4dc210cc7caaf69c828835b38a7cb">Ending a session explicitly, for example on logout, sends a real end_session.</li>
</ul><h2 id="01H821RTQ23WZFKH76EXFHN456">Manual Session Tracking</h2><p>With <strong>enableManualSessionControl</strong>, the app makes the session calls itself (see Implementation Details). SDKs without an app lifecycle (server-side and command line SDKs) provide only this mode.</p><h3 id="h_01KMJHPNCWQTMWYQNZ3V0M0Y1R">Enabling Manual Mode</h3><p>In manual mode, the SDK sends no session request by itself and doesn't react to app lifecycle events (foreground and background) for sessions: lifecycle callbacks and app state observers trigger no session requests.</p><h3 id="h_01KMJHPNCW9KHSCE0KXA9TXYR9">Hybrid Mode</h3><p>Hybrid mode (<strong>enableManualSessionControlHybridMode</strong>) is optional. It suits apps that need explicit control over when sessions start and end, but don't want to send the periodic updates themselves.</p><h3 id="h_01KMJHPNCWV61WKP6P83QR85Z7">Precautions</h3><p>In pure manual mode (non-hybrid), the app sends the periodic <code>updateSession()</code> calls itself. The recommended interval is 60 seconds, matching the automatic mode default. If the app forgets, the session time between the last update and the end is reported only at the end. Out-of-order calls and the first view reset are described with beginSession, updateSession and endSession above.</p><h2 id="01H821RTQ3ZVV6YVP2FHVE6DKE">Session Cooldown</h2><p>In some cases, it is difficult to know for sure if a session has ended, such as with web analytics when a user is leaving the page, and whether they will visit another page or not. This is why the server has a small <em>cooldown</em> time of 15 seconds. If the end_session request is sent and then the begin_session request is sent within 15 seconds, it is counted as the same session, and the session duration extends this session instead of being applied to a new one.</p><p>This makes it easier to call the end_session on each page unload without worrying about starting a new session if the user visits another page.</p><p>If you don't need this behavior, pass the <strong>ignore_cooldown=true</strong> parameter with all the session requests, and the server will not extend the session. Rather, it will always count it as a new session.</p><p>The 15-second cooldown is a default value and may be configured on the server, so don't rely on it being 15 seconds.</p><h1 id="h_01CONTENT_BUILDER">Content Zone</h1><p>Content is server-driven, HTML-based content (made with the dashboard's content builder) that the SDK fetches periodically and displays as an overlay on top of the application. The feature is for SDKs that can show a web view: mobile, desktop and browser SDKs.</p><h2 id="h_01CONTENT_BUILDER_EM">Exposed Methods</h2><p><strong>Config Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.content.setGlobalContentCallback(callback: ContentCallback)
CountlyConfig.content.setZoneTimerInterval(zoneTimerIntervalSeconds: int)
CountlyConfig.content.setContentUrlHandler(handler: ContentUrlHandler)
CountlyConfig.content.setAllowedLinkSchemes(schemes: String[])
CountlyConfig.content.enableReloadOnStall()
CountlyConfig.content.setReloadOnStallTimeout(milliseconds: int)
CountlyConfig.content.disableZoom()
CountlyConfig.content.disableRotation()</code></pre><p><strong>Instance Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.enterContentZone()
CountlyInstance.exitContentZone()
CountlyInstance.refreshContentZone()
CountlyInstance.previewContent(contentId: String)
CountlyInstance.setGlobalContentSegmentation(segmentation: Map&lt;String, Object&gt;)</code></pre><h2 id="h_01CONTENT_BUILDER_ID">Implementation Details</h2><p>For config method <strong>setGlobalContentCallback</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.content.setGlobalContentCallback(callback: ContentCallback)</code></pre><p><strong>Logic:</strong> Registers a global callback to be notified about content lifecycle events. The callback is called when a content is completed or closed by the user.</p><p>The callback's signature is <strong>ContentCallback</strong>:</p><pre class="language-plaintext"><code class="language-plaintext">ContentCallback {
  void onContentCallback(ContentStatus contentStatus, Map&lt;String, Object&gt; contentData)
}

// Parameters
- contentStatus, one of the values: COMPLETED, CLOSED
  - COMPLETED: the user completed the content interaction
  - CLOSED: the user dismissed/closed the content
- contentData, associated data for the content event</code></pre><p>For config method <strong>setZoneTimerInterval</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.content.setZoneTimerInterval(zoneTimerIntervalSeconds: int)</code></pre><p><strong>Valid values:</strong> At least 15 seconds. Default is 30 seconds</p><p><strong>Logic:</strong> Sets the interval for automatic content fetch requests while in a content zone. The SDK periodically checks the server for new content at this interval. Server override: SDK Behavior Settings key "czi".</p><p>For config method <strong>setContentUrlHandler</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.content.setContentUrlHandler(handler: ContentUrlHandler)</code></pre><p><strong>Logic:</strong> Registers a handler that is called when content (or a feedback widget) opens a link. The handler receives the URL and returns true if the app handled it, for example by routing its own deep link to the right screen. If it returns false, or no handler is set, the SDK opens the link itself (see Links).</p><p>For config method <strong>setAllowedLinkSchemes</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.content.setAllowedLinkSchemes(schemes: String[])</code></pre><p><strong>Logic:</strong> Sets the URI schemes that links from content and feedback widgets may open, matched without regard to case, for example ["https", "myapp"]. When the list is empty (the default), any scheme except the dangerous ones is allowed (see Links).</p><p>For config methods <strong>enableReloadOnStall</strong> and <strong>setReloadOnStallTimeout</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.content.enableReloadOnStall()
CountlyConfig.content.setReloadOnStallTimeout(milliseconds: int)</code></pre><p><strong>Valid values:</strong> milliseconds: a whole number of at least 1, default 1000 (1 second)</p><p><strong>Logic:</strong> Off by default. When on, a content page that has not appeared within the stall timeout is reloaded instead of being left to wait. A reload reuses the warm connection and the files that already arrived, which recovers loads that fail because a server or CDN drops a burst of parallel connections.</p><ul>
<li data-list-item-id="e35deb8648153bada6cc1022d05f2cf79">A critical file (JavaScript, CSS or an image, see Display Behavior) that fails to load is retried at most 2 times before the content is closed</li>
<li data-list-item-id="e2f0df88d1d923d7baa412ac8a7abaa8b">The content must still appear within 60 seconds of the web view being created, or it is closed. Reloads don't restart this limit</li>
<li data-list-item-id="ec09a04a38b1e9c012df2829eb63ac133">setReloadOnStallTimeout is used only together with enableReloadOnStall</li>
</ul><p>For config method <strong>disableZoom</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.content.disableZoom()</code></pre><p><strong>Logic:</strong> Stops the user from zooming the content web view (pinch and double tap). The page's own width and initial scale stay as the page sets them. Zoom is allowed by default.</p><p>For config method <strong>disableRotation</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.content.disableRotation()</code></pre><p><strong>Logic:</strong> Places content with the portrait layout ("p" of the server's "geo") whatever the device orientation is, and doesn't place it again when the device rotates. By default content follows the device orientation. Feedback widgets are not affected.</p><p>For instance method <strong>enterContentZone</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.enterContentZone()</code></pre><p><strong>Logic:</strong> Enables content fetching and updates for the user.</p><ul>
<li data-list-item-id="ed335c8fe8b95c5b6b9fda35ab136bb92">If the app turned off the SDK's web views (disableWebView, see Init Configuration), the call is omitted with a warning</li>
<li data-list-item-id="ef03435598bad42df540597c53906aeb5">If the SDK is already in the content zone, the call is omitted</li>
<li data-list-item-id="e95903bda7746dc4a3862de4517dd31c0">Starts a periodic timer that fetches content from the server at the configured interval</li>
<li data-list-item-id="e9a7fd5c5c4076b00c8a597c7b9d4a63e">On the first call right after the SDK is initialized, the first fetch waits 4 seconds, to let the app finish loading</li>
<li data-list-item-id="e5d4c9e75ca0fc303685cc1e528ebd6dd">When content is received, it is displayed as an overlay on the current screen that is always on top</li>
<li data-list-item-id="e03f497411133902fb07f9b8b2f618dfb">After content is closed, the SDK waits 2 intervals before the next fetch</li>
</ul><p>For instance method <strong>exitContentZone</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.exitContentZone()</code></pre><p><strong>Logic:</strong> Disables content fetching and updates for the user.</p><ul>
<li data-list-item-id="e8822220ead896d824fca2483a6450709">Stops the periodic content fetch timer</li>
<li data-list-item-id="eccbdb0b5e8ce1ecce1bf6c785967ec5e">Removes and destroys any currently displayed content overlay</li>
<li data-list-item-id="e4e3116decc2599f430c8b8d8ccf3de1d">Resets the content zone state</li>
</ul><p>For instance method <strong>refreshContentZone</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.refreshContentZone()</code></pre><p><strong>Logic:</strong> Triggers a manual refresh of the content zone.</p><ul>
<li data-list-item-id="e032129921afe6d15ab8590f59406fcd2">If the "rcz" (refresh content zone) SDK Behavior Setting is disabled, the call is omitted</li>
<li data-list-item-id="e4965b9c461e3194b18c47f89011245a9">If content is already being displayed, the call is omitted</li>
<li data-list-item-id="ec0572935b3e30e2651ea3d85646b5b7b">Sends the stored requests first, so that the server knows the latest events, then re-enters the content zone</li>
</ul><p>For instance method <strong>previewContent</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.previewContent(contentId: String)</code></pre><p><strong>Valid values:</strong> contentId: the 24-character hexadecimal ID of the content</p><p><strong>Logic:</strong> Previews a specific content by its ID without starting periodic updates.</p><ul>
<li data-list-item-id="e7256b0a19dbbf1d47ac03feed42f187a">Performs a one-time fetch for the given content ID</li>
<li data-list-item-id="e0dac886ac365eeb1a82ba1eb353ef13a">The content_id and preview=true parameters are added to the request</li>
<li data-list-item-id="eb6d36b2ea84b4244f0df52abfe69917f">If content is already being displayed, the call is omitted</li>
<li data-list-item-id="ecdadb7d13678efc1ee8c69731550165e">Needs server version 26.01.8 or later; older servers ignore the preview parameters and answer as for a normal fetch</li>
</ul><p>For instance method <strong>setGlobalContentSegmentation</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.setGlobalContentSegmentation(segmentation: Map&lt;String, Object&gt;)</code></pre><p><strong>Valid values:</strong> segmentation is nullable; null clears it</p><p><strong>Logic:</strong> Sets segmentation that is added to what content and feedback widgets record:</p><ul>
<li data-list-item-id="e5a4d33718b69ffd7b1a414f59e6ad7bf">every event recorded by content</li>
<li data-list-item-id="e280502144757690c0eeb183cc729750a">feedback widgets: the SDK passes it to the widget page in the "sg" field of the widget URL's custom parameter, so that the page adds it to the answers it records, and adds it to the "closed" events and manual results it records itself (see User Feedback)</li>
</ul><p>The event's own segmentation keys win, and internal limits apply, so the global keys are the first to be dropped when the limit is reached.</p><h2 id="h_01CONTENT_BUILDER_SBS">Server Settings</h2><p>The server can control the content zone through the <a href="#h_01JRT094QEGTG0BXBN2MTT82D7" target="_self">SDK Behavior Settings</a>:</p><ul>
<li data-list-item-id="e143904ad0e509f29537e419ebacb8810">
<strong>"ecz"</strong> (enter content zone) - when on, the SDK enters the content zone by itself, at init or when the setting arrives, and again after leaving offline mode. When turned off, the SDK exits the content zone.</li>
<li data-list-item-id="e27bedd20710c6dd589012ba0769849db">
<strong>"czi"</strong> - the zone timer interval in seconds.</li>
<li data-list-item-id="ec6660ca4335bf671a02bbe10e7ca7c2a">
<strong>"rcz"</strong> - whether refreshContentZone works.</li>
<li data-list-item-id="ec0fe3d4c00c13e00a0a699b16473a888">
<strong>"jte"</strong> and <strong>"jtv"</strong> (journey trigger events and views) - when one of the listed custom events or views is recorded, the SDK sends the event queue right away and refreshes the content zone, so that content triggered by a journey can appear without waiting for the timer.</li>
</ul><h2 id="h_01CONTENT_BUILDER_NAP">Networking and Params</h2><p>Content fetch requests consist of the base request parameters and the following parameters:</p><pre class="language-plaintext"><code class="language-plaintext">resolution: JSON object with portrait and landscape screen dimensions
  {
    "p": {"w": portraitWidth, "h": portraitHeight},
    "l": {"w": landscapeWidth, "h": landscapeHeight}
  }
  Dimensions are in dp (density-independent pixels)
la: device language code (e.g., "en", "de")
content_id: (optional) specific content ID for preview
preview: (optional) "true" when previewing specific content</code></pre><p>The server also accepts <code>resolution</code> in the long form (<code>{"portrait": {"width", "height"}, "landscape": {...}}</code>) and answers a malformed one with 400 "Invalid resolution format". It takes the platform from the user's profile and ignores any other parameter (for example <code>method</code>, <code>category</code> or <code>dt</code>).</p><p>Content fetch requests are sent to the "<strong>/o/sdk/content</strong>" endpoint.</p><p>Content fetch requests are <strong>directly</strong> sent to the server; they are not added to the request queue (see <a href="#h_01IMMEDIATE_REQUESTS" target="_self">Immediate Requests</a>).</p><pre class="language-plaintext"><code class="language-plaintext"># Common way to fetch content
curl --request POST \
  --url 'https://YOUR_SERVER/o/sdk/content' \
  --data 'resolution={"p":{"w":360,"h":640},"l":{"w":640,"h":360}}' \
  --data 'la=en'

# Preview specific content
curl --request POST \
  --url 'https://YOUR_SERVER/o/sdk/content' \
  --data 'resolution={"p":{"w":360,"h":640},"l":{"w":640,"h":360}}' \
  --data 'la=en' \
  --data 'content_id=0123456789abcdef01234567' \
  --data 'preview=true'</code></pre><p>Response would look like this:</p><pre class="language-plaintext"><code class="language-plaintext">{
  "html": "&lt;URL of content&gt;",
  "geo": {
    "p": {
      "x": 0,
      "y": 0,
      "w": 360,
      "h": 640
    },
    "l": {
      "x": 0,
      "y": 0,
      "w": 640,
      "h": 360
    }
  }
}</code></pre><p>The response contains "html" (the URL of the content to display) and "geo" (placement coordinates for portrait "p" and landscape "l" orientations). Coordinates x, y, w, h are in dp and must be converted to pixels using the screen density. The response is valid only if both "geo" and "html" are present; other fields can be ignored.</p><p>When there is no content to show, the server answers with HTTP 200 and a "result" message instead, for example <code>{"result": "No content block found!"}</code>. The SDK logs it, shows nothing, and keeps the timer running.</p><h2 id="h_01CONTENT_BUILDER_CONSENT">Consent</h2><p>The feature depends on the "content" consent.</p><p>If consent is revoked, the content zone is exited and any displayed content is removed.</p><h2 id="h_01CONTENT_BUILDER_DISPLAY">Display Behavior</h2><p>Content is displayed as a web view (or iframe) overlay on top of the current screen. If the app turned off the SDK's web views (<code>disableWebView</code>, see <a href="#h_01INIT_CONFIG_WEBVIEW" target="_self">Web View UI</a>), no content is shown. The overlay supports two display modes, set with <code>CountlyConfig.setWebviewDisplayOption</code>, which applies to feedback widgets as well:</p><ul>
<li data-list-item-id="eb26059035ae55dcb7bfab176e0c085a0">
<strong>IMMERSIVE</strong> (default) - Full screen content using total device dimensions</li>
<li data-list-item-id="e34c294a624bb6ffcda65ffb4967e851f">
<strong>SAFE_AREA</strong> - Content respects device safe area insets (notch, status bar, etc.)</li>
</ul><p>The overlay handles orientation changes by keeping separate portrait and landscape configurations. It must always be on top of all views, and it stays on top when the app changes screens.</p><p>The overlay has a mechanism to wait until the web view or iframe is fully loaded, including its critical files (JavaScript, CSS and images: js, css, png, jpg, jpeg and webp). If one of them fails to load, an SSL error occurs, or 60 seconds pass while waiting for the content URL or its resources, the content is closed and content fetching continues. With <code>enableReloadOnStall</code>, the SDK reloads a load that stalls instead, which can recover loads that fail because the server dropped the first burst of connections (see the config method above). While waiting for content to load, the SDK must not block the UI: the underlying app keeps working.</p><p>Content is not shown while a feedback widget is displayed.</p><h2 id="h_01CONTENT_BUILDER_LINKS">Links</h2><p>When content asks to open a link:</p><ul>
<li data-list-item-id="ecd6978d76d03d61a3925f50e8db166bf">If the app registered a URL handler (<code>setContentUrlHandler</code>), it gets the link first. If it returns true, the SDK does nothing else.</li>
<li data-list-item-id="ef2882c768b7083e891fec1bf1d455c0e">Otherwise the SDK opens the link in the device browser, or a new tab in browsers.</li>
<li data-list-item-id="e48503bf298e88ec615e15411c63a4d3c">Links with dangerous schemes are never opened: "file", "content", "javascript", "jar", "zip", "intent" and "data". If the app set allowed schemes (<code>setAllowedLinkSchemes</code>), only those are opened.</li>
</ul><h2 id="h_01CONTENT_BUILDER_COMM">Content Communication Protocol</h2><p>Content displayed in the overlay (web view or iframe) communicates with the SDK in both directions. This allows server-driven content to trigger SDK actions and receive layout updates from the host environment.</p><h3 id="h_01KMN2Z7J9GHP2A68X320GVQ1P">Messages FROM Content TO SDK</h3><p>The content sends messages to the SDK to trigger actions. Each message is an object with one or more of the following fields:</p><pre class="language-plaintext"><code class="language-plaintext">// Close the content overlay
{
  "close": 1
}

// Open a URL in the device browser or a new tab
{
  "link": "https://example.com"
}

// Record one or more analytics events
{
  "event": [
    { "key": "eventName1", ... },
    { "key": "eventName2", ... }
  ]
}

// Resize the content overlay to new dimensions (overrides server geo)
{
  "resize_me": {
    "p": { "x": 0, "y": 0, "w": 360, "h": 400 },
    "l": { "x": 0, "y": 0, "w": 640, "h": 300 }
  }
}</code></pre><p>Fields may be combined in a single message. Events in the "event" field are recorded with the global content segmentation (see setGlobalContentSegmentation): [CLY]_content_shown and [CLY]_content_interacted are internal events of the content feature and need the "content" consent (see Internal Events in Events); any other key is recorded as a custom event. The SDK processes all present fields. Coordinates in <code>resize_me</code> follow the same dp-based format as the server <code>geo</code> response. If "close" is received together with other actions, the other actions are done first, and close takes effect last.</p><p>How messages travel depends on the platform:</p><ul>
<li data-list-item-id="e804b33aa7f3f2ff9236b87f402b3347a">
<strong>App SDKs</strong> - the content navigates to a URL whose query string contains <code>cly_x_action_event=1</code>, the action (<code>action=event</code>, <code>link</code> or <code>resize_me</code>) with its fields, and <code>close=1</code> to close. The SDK intercepts this navigation in the web view it created and does not load the URL.</li>
<li data-list-item-id="e45994b902d69c17d651ba22880613c7b">
<strong>Browser SDKs</strong> - the content sends the message object with <code>postMessage</code>.</li>
</ul><h3 id="h_01KMN2Z7JANCREK7S1DKRJ5T6W">Messages FROM SDK TO Content</h3><p>The SDK notifies content of environment changes so it can adapt its layout:</p><pre class="language-plaintext"><code class="language-plaintext">// Sent when the viewport or device orientation changes
{
  "type": "resize",
  "width": currentViewportWidth,
  "height": currentViewportHeight
}</code></pre><p>Resize messages are debounced (typically ~200ms) to avoid flooding the content on rapid orientation changes.</p><h3 id="h_01KMN2Z7JA2EVSG83XX9TGCZ3P">Origin Validation</h3><p>A browser SDK validates the origin of incoming messages against a configurable allow-list. The base SDK server URL is always included in the list. Additional origins can be added at initialization time. Messages from unlisted origins are silently ignored.</p><p>An app SDK accepts messages only from the content web view it created itself.</p><h2 id="h_01CONTENT_BUILDER_PARAMS_PLATFORM">Platform-Specific Request Parameters</h2><p>In addition to the common parameters listed under Networking and Params, browser SDKs include these fields in content fetch requests:</p><pre class="language-plaintext"><code class="language-plaintext">cly_ws: 1                          // Identifies request as a browser SDK content request
cly_origin: window.location.origin // The origin of the page loading content</code></pre><h2 id="h_01CONTENT_BUILDER_DEVICEID">Device ID Change</h2><p>On a device ID change without merge, the content zone is exited and any displayed content is removed. With merge, the content zone continues. After leaving offline mode, the SDK enters the content zone again if the server's "ecz" setting is on.</p><h1 id="01H821RTQ3A76M4SDM49BZPAYH">View Tracking</h1><h2 id="h_01VIEWS_EXPOSED_METHODS">Exposed Methods</h2><p><strong>Config Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.views.enableAutomaticViewTracking()
CountlyConfig.views.enableAutomaticViewShortNames()
CountlyConfig.views.setAutomaticViewTrackingExclusions(exclusions: List)
CountlyConfig.views.setGlobalViewSegmentation(segmentation: Map&lt;String, Object&gt;)
CountlyConfig.views.setTrackOrientationChanges(enabled: boolean)
CountlyConfig.views.disableViewRestartForManualRecording()</code></pre><p><strong>Instance Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">String CountlyInstance.startAutoStoppedView(viewName: String)
String CountlyInstance.startAutoStoppedView(viewName: String, viewSegmentation: Map&lt;String, Object&gt;)
String CountlyInstance.startView(viewName: String)
String CountlyInstance.startView(viewName: String, viewSegmentation: Map&lt;String, Object&gt;)
CountlyInstance.stopViewWithName(viewName: String)
CountlyInstance.stopViewWithName(viewName: String, viewSegmentation: Map&lt;String, Object&gt;)
CountlyInstance.stopViewWithID(viewID: String)
CountlyInstance.stopViewWithID(viewID: String, viewSegmentation: Map&lt;String, Object&gt;)
CountlyInstance.pauseViewWithID(viewID: String)
CountlyInstance.resumeViewWithID(viewID: String)
CountlyInstance.stopAllViews(viewSegmentation: Map&lt;String, Object&gt;)
CountlyInstance.addSegmentationToViewWithID(viewID: String, viewSegmentation: Map&lt;String, Object&gt;)
CountlyInstance.addSegmentationToViewWithName(viewName: String, viewSegmentation: Map&lt;String, Object&gt;)
CountlyInstance.setGlobalViewSegmentation(segmentation: Map&lt;String, Object&gt;)
CountlyInstance.updateGlobalViewSegmentation(segmentation: Map&lt;String, Object&gt;)</code></pre><h2 id="h_01VIEWS_IMPL_DETAILS">Implementation Details</h2><p>For config method <strong>enableAutomaticViewTracking</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.views.enableAutomaticViewTracking()</code></pre><p><strong>Logic:</strong> Enables automatic view tracking during SDK initialization.</p><ul>
<li data-list-item-id="effdbd5a5122c8f84e5c65f6ed660d8e8">When enabled, the SDK hooks into the platform's lifecycle to detect screen/view changes</li>
<li data-list-item-id="e8cc6d9264cb7769503bdb5d2dd2cb877">Each screen transition automatically starts an auto-stopped view using the screen's identifier (e.g., Activity class name on Android, ViewController name on iOS)</li>
<li data-list-item-id="e93495bd5308d1f867671aa3dc8e46049">The previous auto-stopped view is automatically stopped when a new screen appears</li>
<li data-list-item-id="e995453ebad12d9646720e8aa21210686">Automatic views use global view segmentation if set</li>
<li data-list-item-id="e589598e3a573a3be5936927c6cf89c8b">While automatic view tracking is active, manual view calls (start, stop, pause, resume) are ignored with a warning, so that the two do not record the same screen</li>
</ul><p>Server override: SDK Behavior Settings key "avt" turns automatic view tracking on and off; key "vt" turns all view tracking off.</p><p>For config method <strong>enableAutomaticViewShortNames</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.views.enableAutomaticViewShortNames()</code></pre><p><strong>Logic:</strong> When automatic view tracking is enabled, this option controls the view name format.</p><ul>
<li data-list-item-id="ea73c5d4b798c33556c06078cce78aef7">When enabled: uses the short/simple class name (e.g., "MainActivity")</li>
<li data-list-item-id="eb761106e0090b73200c596cd556841db">When disabled (default): uses the full qualified name (e.g., "com.example.MainActivity")</li>
<li data-list-item-id="ebf9b840921c416b123d6713681b97cb8">Only affects automatically tracked views, not manually started views</li>
</ul><p>For config method <strong>setAutomaticViewTrackingExclusions</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.views.setAutomaticViewTrackingExclusions(exclusions: List)</code></pre><p><strong>Logic:</strong> Excludes specific screens/views from automatic view tracking.</p><ul>
<li data-list-item-id="ed3f00e28aba1606613330614b8e24c97">Excluded screens will not trigger automatic view start/stop events</li>
<li data-list-item-id="e75a35842b2d76f9389175c6ecb7848ff">Only applies when automatic view tracking is enabled</li>
<li data-list-item-id="ec5e104d593fbd6fa6e851bcb908635bb">Useful for splash screens, loading screens, or internal framework screens</li>
</ul><p>For config method <strong>setTrackOrientationChanges</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.views.setTrackOrientationChanges(enabled: boolean)</code></pre><p><strong>Logic:</strong> Enables or disables orientation change tracking. Default is true.</p><ul>
<li data-list-item-id="e138fd3c0115895997a68b4f8703cbe1b">When enabled, orientation changes are tracked as "[CLY]_orientation" events</li>
<li data-list-item-id="ee90155aec89edcc6d2368b0785328121">Requires "users" consent (not "views" consent)</li>
<li data-list-item-id="e9446a576476491dbdbe53f7633ad8e0a">The initial orientation is reported on session begin</li>
</ul><p>For config method <strong>disableViewRestartForManualRecording</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.views.disableViewRestartForManualRecording()</code></pre><p><strong>Logic:</strong> Prevents manually recorded views from restarting on foreground transitions.</p><ul>
<li data-list-item-id="e08ae503cda9f88aa6d295c83d027bc9f">By default, all views (including manual) restart when the app returns to foreground</li>
<li data-list-item-id="e138593a461e28273678a9d9721c9f39e">When this is enabled, only automatically tracked views restart on foreground</li>
<li data-list-item-id="e99df4fb7b1116431bef08d1b7d9c50db">Manual views that were stopped on background will NOT be restarted</li>
</ul><p>For instance method <strong>startAutoStoppedView</strong></p><pre class="language-plaintext"><code class="language-plaintext">String CountlyInstance.startAutoStoppedView(viewName: String, viewSegmentation: Map&lt;String, Object&gt;)</code></pre><p><strong>Valid values:</strong> An invalid viewName makes the call return null</p><p><strong>Logic:</strong> Starts a view that will be automatically stopped when a new view starts (auto-stopped view).</p><ul>
<li data-list-item-id="efd7a2c152319b6b9639a68a7f40f3285">Only one auto-stopped view can be active at a time</li>
<li data-list-item-id="e0b2537f3e8d33c806a2690dbb1522093">When a new auto-stopped view starts, the previously active auto-stopped view is stopped</li>
<li data-list-item-id="ef8e855fbd5dd7049e0a455699f0ec3cf">Returns a unique view ID string</li>
<li data-list-item-id="ec9d934a030f91a27dafbe3c8500cf98c">Records a view start event (see View Structure), with the global view segmentation and the call's own segmentation merged in</li>
<li data-list-item-id="e69d8cfdf7c25cd4a0d3bf706d684752e">Requires view tracking allowed by the SDK Behavior Settings ("vt")</li>
</ul><p>For instance method <strong>startView</strong></p><pre class="language-plaintext"><code class="language-plaintext">String CountlyInstance.startView(viewName: String, viewSegmentation: Map&lt;String, Object&gt;)</code></pre><p><strong>Valid values:</strong> An invalid viewName makes the call return null</p><p><strong>Logic:</strong> Starts a manually managed view. Multiple manual views can be active simultaneously.</p><ul>
<li data-list-item-id="ed6348821223ae1751920ace000271000">Manual views are NOT auto-stopped when a new view starts</li>
<li data-list-item-id="eea9b5b88d2a51a496e683c8381cdff8c">They must be explicitly stopped using stopViewWithID or stopViewWithName</li>
<li data-list-item-id="eef064f11fac1def39fe8abee8e0634ec">Returns a unique view ID string</li>
<li data-list-item-id="ef1121e5c6feec11114a5a259e9487485">Records a view start event (see View Structure), with the global view segmentation and the call's own segmentation merged in</li>
<li data-list-item-id="e7f87953c70267a7b9c92f14182d2ccbe">Requires view tracking allowed by the SDK Behavior Settings ("vt")</li>
</ul><p>For instance method <strong>stopViewWithName</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.stopViewWithName(viewName: String, viewSegmentation: Map&lt;String, Object&gt;)</code></pre><p><strong>Logic:</strong> Stops a view by its name. If multiple views share the same name, the last one started is stopped.</p><ul>
<li data-list-item-id="ea11497ec32ec300510f2fcc3537fa377">Otherwise works like stopViewWithID</li>
<li data-list-item-id="e660460ca69fe98d9cb95dd3a174e4222">If no view with that name exists, the call is ignored and a warning is logged</li>
</ul><p>For instance method <strong>stopViewWithID</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.stopViewWithID(viewID: String, viewSegmentation: Map&lt;String, Object&gt;)</code></pre><p><strong>Logic:</strong> Stops a view by its view ID (returned from startView/startAutoStoppedView).</p><ul>
<li data-list-item-id="e61028d3f8207b5e5a7759b7776e9e08c">The ID returned by the start call keeps working for the whole life of the view, also after the view was started again on returning to the foreground</li>
<li data-list-item-id="e36934bf8b8c8ab415de760819d53e321">Duration is calculated in seconds since the view was started or last resumed</li>
<li data-list-item-id="e559cb0337a3859a2ffc0a8752ca22516">If the view is paused, its time was already reported when it was paused, so the end event carries a duration of 0</li>
<li data-list-item-id="ec625507a19b58e3e77315b342202915f">A "[CLY]_view" event is recorded with the calculated duration and no "visit" key (end event)</li>
<li data-list-item-id="eba9dbea853d0860a25d0cf2230044287">Custom segmentation is merged with global view segmentation for the end event</li>
<li data-list-item-id="e0de1af469d8a52f06cf663f77d309c98">The view entry is removed from the active views map</li>
<li data-list-item-id="e300c4064805a407fd9a3a795e1e9ba3e">If no view with that ID exists, the call is ignored and a warning is logged</li>
<li data-list-item-id="eb4a849b2ec1aad39017164d79b66b80a">Requires view tracking allowed by the SDK Behavior Settings ("vt")</li>
</ul><p>For instance method <strong>pauseViewWithID</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.pauseViewWithID(viewID: String)</code></pre><p><strong>Logic:</strong> Pauses a running view.</p><ul>
<li data-list-item-id="e94ee9465a8a2fa0d3649c3a804c7aebc">Reports the time so far with a view end event (duration, no "visit" key)</li>
<li data-list-item-id="e834404e44d1a913f60c3ac24f1338598">Stops counting time; the view stays in the active views map</li>
<li data-list-item-id="e992179f80c5412a9eff7a6311f3fe41c">If the view is already paused or does not exist, the call is ignored with a warning</li>
</ul><p>For instance method <strong>resumeViewWithID</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.resumeViewWithID(viewID: String)</code></pre><p><strong>Logic:</strong> Resumes a previously paused view.</p><ul>
<li data-list-item-id="ecdd9ba1731807ef0f64bd56d7b853cd2">Starts counting time again; no new start event is recorded</li>
<li data-list-item-id="e7e8c9762f790168e24d21d8b0bcfedc1">If the view is not paused or does not exist, the call is ignored with a warning</li>
</ul><p>For instance method <strong>stopAllViews</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.stopAllViews(viewSegmentation: Map&lt;String, Object&gt;)</code></pre><p><strong>Logic:</strong> Stops all currently running views, both auto-stopped and manually managed.</p><ul>
<li data-list-item-id="e8483df5dcfee52592b7b7d235d66ac3b">Each view's duration is calculated individually</li>
<li data-list-item-id="e99b870f579d7e6b29ee02fd9fdbafd7e">The provided segmentation is added to each stopped view</li>
</ul><p>For instance method <strong>addSegmentationToViewWithID</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.addSegmentationToViewWithID(viewID: String, viewSegmentation: Map&lt;String, Object&gt;)</code></pre><p><strong>Logic:</strong> Adds or updates segmentation to an active view identified by its view ID.</p><ul>
<li data-list-item-id="ea1cdaf8c7f1553b0cd226839e8f270c9">The segmentation is merged with the view's existing segmentation in memory</li>
<li data-list-item-id="e6a61161fb753611b857e5fbbc8179f0f">It will be included when the view is stopped</li>
<li data-list-item-id="e1db6cb21e9105cd888a0389b287e7417">If no view with that ID exists, the call is ignored with a warning</li>
</ul><p>For instance method <strong>addSegmentationToViewWithName</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.addSegmentationToViewWithName(viewName: String, viewSegmentation: Map&lt;String, Object&gt;)</code></pre><p><strong>Logic:</strong> Adds or updates segmentation to an active view identified by its name.</p><ul>
<li data-list-item-id="ef84784ab579fe41686559b5f02597287">If multiple views share the same name, it updates the last one started</li>
<li data-list-item-id="ef761034731be92eccb7b21be7419ab79">The segmentation is merged with the view's existing segmentation in memory</li>
<li data-list-item-id="e9c111df7051596bfb75f335a355cb936">If no view with that name exists, the call is ignored with a warning</li>
</ul><p>For instance method <strong>setGlobalViewSegmentation</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.setGlobalViewSegmentation(segmentation: Map&lt;String, Object&gt;)</code></pre><p><strong>Logic:</strong> Replaces the global view segmentation entirely.</p><ul>
<li data-list-item-id="e0bf706849c5670e0b0634cab9538d4ec">Global segmentation is automatically added to all view events</li>
<li data-list-item-id="e131dc89759a79ae18c99792efc61b10d">Overwrites any previously set global view segmentation</li>
</ul><p>For instance method <strong>updateGlobalViewSegmentation</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.updateGlobalViewSegmentation(segmentation: Map&lt;String, Object&gt;)</code></pre><p><strong>Logic:</strong> Merges the provided segmentation with the existing global view segmentation.</p><ul>
<li data-list-item-id="e1772e452f550a7d823dc927737caa2c8">New keys are added, existing keys are updated with new values</li>
<li data-list-item-id="e712c0b19aa65d6bfcb6c70e22ab64736">Keys not in the provided map remain unchanged</li>
</ul><h2 id="h_01VIEWS_GENERAL_INFO">General Information</h2><p>Reporting views allows you to analyze which views/screens/pages were visited by the app user and how long they spent on each. If it is possible to automatically determine when a user visits a specific view on your platform, the SDK should provide an option to automatically track views. Manual view tracking, with the view IDs described above, must also be available.</p><p><strong>View ID Tracking (pvid/cvid):</strong> The SDK maintains a <code>currentViewID</code> and <code>previousViewID</code> internally. When a new view starts, the current view ID becomes the previous view ID. View events include a <code>pvid</code> (previous view ID) field. Non-view events (custom events and the other internal events) include a <code>cvid</code> (current view ID) field to track which view the event occurred in, and crash reports carry the same value as <code>_cvid</code> (see Crash Reporting).</p><p><strong>First View Flag:</strong> The <code>"start": "1"</code> segmentation key is only set on the first view recorded in a session, and only if a session is currently running. This flag is reset when a session ends, so that the next session marks its own first view.</p><h2 id="h_01VIEWS_NETWORKING">Networking and Params</h2><p>View data is sent as events through the standard event pipeline. Views use the internal event key <code>[CLY]_view</code> and are included in regular event requests to the <strong>"/i"</strong> endpoint. No separate view-specific requests are made.</p><div class="card-grid"><div class="card">
<div class="card-icon"><a href="https://api.count.ly/api/core/bulk/ingestion" target="_blank" rel="noopener noreferrer"><em class="fa-solid fa-code"></em></a></div>
<p class="card-text"><a class="card-link" href="https://api.count.ly/api/core/bulk/ingestion" target="_blank" rel="noopener noreferrer">API Reference</a></p>
</div></div><p>The start and end events of a view (see View Structure for their fields and samples) go into the "events" parameter like any other event.</p><h2 id="h_01VIEWS_STORAGE">Storage</h2><p>Active views are held in memory (not persisted to disk). If the app is terminated unexpectedly, any in-progress view durations are lost. Global view segmentation provided via configuration is stored in memory for the lifetime of the SDK instance.</p><h2 id="h_01VIEWS_CONSENT">Consent</h2><p>The feature depends on "views" consent. Orientation tracking requires <strong>"users"</strong> consent, not "views" consent. If "views" consent is removed while views are running, all active views are stopped immediately.</p><h2 id="h_01VIEWS_BG_FG">Background/Foreground View Management</h2><p>When the app goes to the background, all running views are stopped with their accumulated duration and marked to start again (<code>willStartAgain</code>). When the app returns to the foreground, these views start again as new views with their original segmentation: a new start event with <code>"visit": "1"</code> is recorded, so each return to the app counts as a new visit of the view. The view IDs the developer holds keep working: the SDK maps them to the restarted views.</p><p>A config option <code>disableViewRestartForManualRecording</code> can be used to prevent the automatic restart of manually recorded views on foreground transitions.</p><h2 id="h_01VIEWS_DEVICEID">Device ID Change</h2><p>When the device ID changes without merge, for example when one user logs out and another logs in, the running views belong to the previous user:</p><ul>
<li data-list-item-id="e78de5417ec66af04f2e428dbed41b3a4">Before the ID changes, the SDK stops every running view, automatic and manual, and records their end events with the time so far. These end events go out under the old device ID, together with the other pending events.</li>
<li data-list-item-id="e3cf1ecb397d122901c6a1752dcf1ec9f">After the change, with automatic view tracking, the SDK starts a new view for the screen that is shown, under the new device ID, as long as the "views" consent allows it. While consent is required, the change removes all consent, so this view starts once the app gives the "views" consent again.</li>
<li data-list-item-id="e081573b9feacd73e20535a2281fa6f4e">Manual views are not started again: the app starts the views it needs for the new user. The view IDs the app held for the stopped views no longer work, and calls with them are ignored with a warning.</li>
<li data-list-item-id="e42d0e2a82b8ca2aada982190ed934548">Entering offline mode at runtime counts as a change without merge (see <a href="#h_01GYC4S9JM2F2WDDFSBEF2TBJ0" target="_self">Device ID Management</a>).</li>
<li data-list-item-id="e03b263e0920b3831ca2134bb726707d7">With merge, the user stays the same, so the running views continue.</li>
</ul><h2 id="h_01VIEWS_ORIENTATION">Orientation Tracking</h2><p>Orientation changes are tracked as a SEPARATE internal event with key <code>[CLY]_orientation</code>, NOT as part of view events. The event has a segmentation of <code>"mode": "portrait"</code> or <code>"mode": "landscape"</code>. Orientation tracking is on by default and requires <strong>"users"</strong> consent, not "views" consent. The initial orientation is sent on session begin.</p><h2 id="01H821RTQ3WPFFJBM5CP953JA6">View Structure</h2><p>View information is packaged into events. There are 2 kinds of view events:</p><ul>
<li data-list-item-id="ec61b48d3ae4f9f79e2bf639b75af57a1">A <strong>start event</strong> to indicate a view was entered</li>
<li data-list-item-id="eb8cc971809caae51ccc9befb77bc8847">An <strong>end event</strong> to report the duration and indicate the view was exited (also sent when a view is paused)</li>
</ul><p>All view events use the event key <code>[CLY]_view</code> and are sent with a <code>"count"</code> of <code>1</code>.</p><p><strong>Start event segmentation keys:</strong></p><ul>
<li data-list-item-id="e2fec68cf4a61e6de9c354088fa8508b2">
<code>"name"</code> - view name (e.g., "HomeScreen"). Truncated by maxKeyLength.</li>
<li data-list-item-id="e8f4efe2e954757c62f8f64a87cfe83f4">
<code>"segment"</code> - platform name, the same value as the "_os" metric (e.g., "Android", "iOS"); browser SDKs may leave it out, because the server fills it in from the browser's user agent</li>
<li data-list-item-id="ea3ea9b138aff2aa7df430dea48b3fbbb">
<code>"view"</code> and <code>"domain"</code> - browser SDKs only: the page URL path and the host name</li>
<li data-list-item-id="e6798b1caf44f1ba076313f043d9b165e">
<code>"visit"</code> - always set to <code>"1"</code> on view start</li>
<li data-list-item-id="ee364df26e497e6c635521bc96ede170f">
<code>"start"</code> - set to <code>"1"</code> only for the first view in a session (requires a running session; the flag resets when the session ends)</li>
</ul><p><strong>End event fields:</strong></p><ul>
<li data-list-item-id="e90ed6172653a6a05c688ddd4abf4b20a">
<code>"dur"</code> - view duration in seconds (event-level field, not segmentation)</li>
<li data-list-item-id="e3e2ef9dbbb09364cbce4a1dc3bcecf63">
<code>"name"</code> - same view name as the start event</li>
<li data-list-item-id="eb4aee5b4d8150f397074d8c1df2bd076">No <code>"visit"</code> or <code>"start"</code> keys on end events</li>
</ul><p><strong>View ID:</strong> Each view is assigned a unique ID set as the event-level <code>"id"</code> field (not a segmentation key). The same ID links the start and end events for a given view. The ID format is platform-dependent (typically base64-encoded random bytes + timestamp).</p><p><strong>Reserved segmentation keys</strong> (cannot be overridden by custom segmentation): <code>"name"</code>, <code>"visit"</code>, <code>"start"</code>, <code>"segment"</code>, <code>"bounce"</code>, <code>"exit"</code>, <code>"view"</code>, <code>"domain"</code>, <code>"dur"</code>.</p><p>A sample event for reporting the first view:</p><pre class="language-plaintext"><code class="language-plaintext">events=[
    {
        "key": "[CLY]_view",
        "id": "AbCdEf1234567890",
        "count": 1,
        "pvid": "",
        "segmentation": {
            "name": "HomeScreen",
            "segment": "Android",
            "visit": "1",
            "start": "1"
        }
    }
]</code></pre><p>Sample event for reporting this view's duration:</p><pre class="language-plaintext"><code class="language-plaintext">events=[
    {
        "key": "[CLY]_view",
        "id": "AbCdEf1234567890",
        "count": 1,
        "dur": 30,
        "pvid": "",
        "segmentation": {
            "name": "HomeScreen",
            "segment": "Android"
        }
    }
]</code></pre><h2 id="01H821RTQ35WBYP7P6KZKQSXJF">View Manual Reporting</h2><p>The following outline shows the state a view implementation keeps and how the main calls use it. It follows the methods described above.</p><pre class="language-plaintext"><code class="language-plaintext">class ViewData {
    String id;             // returned to the developer, links start and end events
    String name;
    Map segmentation;      // the view's own segmentation, re-applied on restart
    long startSeconds;     // 0 while the view is paused
    boolean autoStopped;   // true for views started with startAutoStoppedView
    boolean willStartAgain; // set when the app goes to the background
}

Map&lt;String, ViewData&gt; views;         // active views by ID
Map&lt;String, String&gt; restartedIds;    // ID the developer holds -&gt; current ID
String currentViewId = "", previousViewId = "";
boolean firstViewInSession = true;      // reset when a session ends

String startView(String name, Map segmentation, boolean autoStopped) {
    if (autoStopped) stopTheRunningAutoStoppedView();  // only one at a time
    ViewData vd = new ViewData(newUniqueId(), name, segmentation, nowSeconds(), autoStopped);
    views.put(vd.id, vd);
    previousViewId = currentViewId;
    currentViewId = vd.id;
    // start event: name, segment, visit = "1", start = "1" only for the first view of a running session
    recordViewStartEvent(vd, firstViewInSession &amp;&amp; sessionIsRunning());
    firstViewInSession = false;
    return vd.id;
}

void stopViewWithID(String id, Map segmentation) {
    ViewData vd = views.get(resolve(id));    // resolve follows restartedIds
    if (vd == null) { warn("no view with this ID"); return; }
    long dur = vd.startSeconds == 0 ? 0 : nowSeconds() - vd.startSeconds;
    recordViewEndEvent(vd, segmentation, dur);  // no visit, no start
    views.remove(vd.id);
}

void pauseViewWithID(String id) {
    ViewData vd = views.get(resolve(id));
    if (vd == null || vd.startSeconds == 0) { warn("not running"); return; }
    recordViewEndEvent(vd, null, nowSeconds() - vd.startSeconds);
    vd.startSeconds = 0;
}

void resumeViewWithID(String id) {
    ViewData vd = views.get(resolve(id));
    if (vd == null || vd.startSeconds != 0) { warn("not paused"); return; }
    vd.startSeconds = nowSeconds();
}

void onAppBackground() {
    for (ViewData vd : views.values()) {
        vd.willStartAgain = true;
        recordViewEndEvent(vd, null, vd.startSeconds == 0 ? 0 : nowSeconds() - vd.startSeconds);
    }
}

void onAppForeground() {
    for (ViewData vd : viewsMarkedToStartAgain()) {
        String newId = startView(vd.name, vd.segmentation, vd.autoStopped);
        restartedIds.put(vd.id, newId);    // the old ID keeps working
        views.remove(vd.id);
    }
}</code></pre><p>Additionally, if your platform supports actions on views, such as clicks and scrolls, you may report them as well, with the <code>[CLY]_action</code> internal event (see <a href="#01H821RTQ5R9W3JXKNXAFAMQJT" target="_self">Heatmaps</a>).</p><h1 id="h_01GYC4S9JM2F2WDDFSBEF2TBJ0">Device ID Management</h1><h2 id="h_01DEVICEID_EXPOSED_METHODS">Exposed Methods</h2><p><strong>Config Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.setDeviceId(deviceId: String)
CountlyConfig.enableOfflineMode()
CountlyConfig.enableClearStoredDeviceId()</code></pre><p><strong>Instance Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.setID(deviceId: String)
String CountlyInstance.getID()
DeviceIdType CountlyInstance.getType()
CountlyInstance.enableOfflineMode()
CountlyInstance.disableOfflineMode(deviceId: String)</code></pre><p><strong>Advanced Instance Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.changeWithoutMerge(deviceId: String)
CountlyInstance.changeWithMerge(deviceId: String)</code></pre><h2 id="h_01DEVICEID_IMPL_DETAILS">Implementation Details</h2><p>For config method <strong>setDeviceId</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.setDeviceId(deviceId: String)</code></pre><p><strong>Logic:</strong> Sets the device ID to use during SDK initialization.</p><ul>
<li data-list-item-id="ef0e6f3ad5c53dfb673bed0526c9b8419">If a valid string is provided, the SDK uses it as a DEVELOPER_SUPPLIED device ID</li>
<li data-list-item-id="ebbfadcc50335e81c98fab2a48d7e0334">If null is provided, the SDK generates an SDK_GENERATED UUID</li>
<li data-list-item-id="e3f4a68d405b831252eb1ed8be29f9149">This only takes effect during init. If a stored device ID already exists (from a previous run), the stored value takes precedence unless the "clear stored device ID" flag is set</li>
<li data-list-item-id="e8e5964c1c18e8299f34f71270ae92c2d">Has no effect if called after SDK initialization</li>
</ul><p>For config method <strong>enableOfflineMode</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.enableOfflineMode()</code></pre><p><strong>Logic:</strong> Starts the SDK in offline mode (see Offline Mode below).</p><ul><li data-list-item-id="e19365f325493816e3bb1f8f283de70a1">If a device ID is also provided via setDeviceId, the provided ID takes precedence and offline mode is not entered</li></ul><p>For config method <strong>enableClearStoredDeviceId</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.enableClearStoredDeviceId()</code></pre><p><strong>Logic:</strong> Instructs the SDK to clear the persisted device ID during initialization.</p><ol>
<li data-list-item-id="e2847d1ac6fce6b8f44348dad7072b348">If a real device ID is stored, the SDK first moves the pending events into a request under that stored ID, so that the previous user's data stays with the previous user. (Requests that are already queued carry their own ID.) If a push token was sent for that ID, it also sends an empty token under it (see Push Notifications).</li>
<li data-list-item-id="eda455ce8075205406d8a82781758ad5b">It clears the stored device ID, its type, any cached generated ID (so that a new one is generated) and the session data.</li>
<li data-list-item-id="ef0d3b339d8e07fb3d60eb47c4e04172d">It resolves the device ID as on a first init: the ID given in the config, offline mode, or a newly generated ID (see Device ID State Management During Init).</li>
<li data-list-item-id="e2486dfdd76f7cb29c38eff0b9c9d0e09">Data held in offline mode has no real device ID yet; it is sent under the newly resolved ID.</li>
<li data-list-item-id="ecec348926faffd5319cc17b34fc70457">Meant for testing and forced user resets. Leaving it enabled in a released app creates a new user on every app start.</li>
</ol><p>For instance method <strong>setID</strong></p><p>This is the recommended method for changing the device ID at runtime. It automatically determines whether to merge or not based on the current device ID type, so most developers do not need to think about merge semantics.</p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.setID(deviceId: String)</code></pre><p><strong>Logic:</strong> Sets the device ID, automatically selecting the correct behavior:</p><ul>
<li data-list-item-id="e54f747350a9c54db2097a27f0abeb8ee">If the current device ID type is DEVELOPER_SUPPLIED or URL_PROVIDED: changes without merge (treats it as a user switch, ends the session, clears consent, starts fresh)</li>
<li data-list-item-id="e9ca4585688474d923d674f93e4894e88">If the current device ID type is SDK_GENERATED: changes with merge (associates the anonymous profile with the known user)</li>
<li data-list-item-id="e9bc2506a4210ac605ae2bea6c9072de5">If the current device ID type is TEMPORARY_ID (offline mode): leaves offline mode with the new ID</li>
<li data-list-item-id="ecfae56c64ba3786c7a3c99c0fa9ab612">If the provided ID is the same as the current ID, the call is ignored with a debug log, not a warning: apps often set the same ID at every start</li>
</ul><p>For advanced instance method <strong>changeWithoutMerge</strong></p><p>Advanced; most integrations should use setID() instead. Use this only when you explicitly need to force a non-merge device ID change regardless of the current device ID type.</p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.changeWithoutMerge(deviceId: String)</code></pre><p><strong>Logic:</strong> Changes the current device ID to the provided one without server-side merge.</p><ul>
<li data-list-item-id="e7a262b6fde55289b0a133bc9e8a71c89">If the provided ID is the same as the current ID, the call is ignored with a debug log</li>
<li data-list-item-id="e70a8d63c9ebc16c3bbdc5136a03a758f">In offline mode, the call only leaves offline mode with the new ID (see enableOfflineMode); nothing else is reset</li>
<li data-list-item-id="e791eabdfa67aa6cc0cab46b1b08fc946">Otherwise, in this order:<ol>
<li data-list-item-id="e9eea515a46d355e7bde89281fc1c060d">Stops all running views and records their end events (see View Tracking), moves pending events into a request and saves pending user profile changes, so that they are recorded under the old ID. If a push token was sent for the old ID, sends an empty token under it (see Push Notifications)</li>
<li data-list-item-id="e2a6483c2d05d532f86fceccd62ee9ecf">Ends the running session (automatic session tracking)</li>
<li data-list-item-id="ec15450b38f4ed4f585596d2fb910b9b3">Removes all consent WITHOUT sending consent-removal requests to the server (the change source is "device ID changed without merge"), so that the new user starts with a clean consent state. The features run only the reactions that change state on the device; reactions that would send something are skipped, because what the old user needed went out in step 1 (see "Silent Consent Removal" in User Consent)</li>
<li data-list-item-id="ea1e160bf7feb42b9ac36348f95cd022d">Changes the device ID (type DEVELOPER_SUPPLIED) and stores it</li>
<li data-list-item-id="e3eefb8b2739b93f9fef3f53a37f4bf89">Clears remote config values (or marks them as cached if caching is enabled), the content zone state and all started timed events</li>
<li data-list-item-id="e366d70fcd23d1e1cd009f92694f9354c">Begins a new session with the new device ID, if one was running and the consent allows it. While consent is required, step 3 removed the "sessions" consent, so the session begins once the app gives it again</li>
<li data-list-item-id="e743dfd023d2c43d6b39ba6dd71458fc5">Fetches the SDK Behavior Settings, triggers the automatic remote config download (if enabled and the consent allows it), starts a view for the current screen with automatic view tracking (see View Tracking), and notifies all modules of the change (the push module then sends the token for the new user, once consent and permission allow it)</li>
</ol>
</li>
<li data-list-item-id="eb8513ddba1b8dfbe691b5a3503920c91">Does NOT send an old_device_id parameter (no merge on the server)</li>
</ul><p>For advanced instance method <strong>changeWithMerge</strong></p><p>Advanced; most integrations should use setID() instead. Use this only when you explicitly need to force a merge regardless of the current device ID type.</p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.changeWithMerge(deviceId: String)</code></pre><p><strong>Logic:</strong> Changes the current device ID to the provided one with server-side merge.</p><ul>
<li data-list-item-id="ec16c73fd63acdf56263aacb655f9ad04">If the provided ID is the same as the current ID, the call is ignored with a debug log</li>
<li data-list-item-id="e604314d2b434bea7ab80e60f8924471a">In offline mode, the call only leaves offline mode with the new ID; no merge request is sent</li>
<li data-list-item-id="ed84b32c4032066f23b639eb9e87afc64">Otherwise:<ul>
<li data-list-item-id="ee03f9fade9793d5b1020558f2b643b6b">Changes the device ID (type DEVELOPER_SUPPLIED) and stores it</li>
<li data-list-item-id="e04f98801677b3c72757deae26ed7c1c5">Sends a request with "device_id=&lt;new&gt;" and "old_device_id=&lt;old&gt;", which tells the server to merge the old user profile into the new one</li>
<li data-list-item-id="ea4998c6aaefa8f84330eba1b20a8e449">Does NOT end/restart the session (the session continues with the new ID)</li>
<li data-list-item-id="eaff8459fe52394d258b5655a987c0021">Does NOT remove consent (the consent state is preserved)</li>
<li data-list-item-id="e590d0fb8e95f66aaf47142ea5ff3fb1a">Does NOT stop running views or clear started timed events</li>
<li data-list-item-id="e1b6e4f10e995476e3b2e572fabde68cd">Deletes the stored remote config values, or marks them as cached with value caching (see Remote Config)</li>
<li data-list-item-id="ef588b1ff382534497df85e84c211fada">Once the merge request has been sent, fetches the SDK Behavior Settings and triggers the automatic remote config download (if enabled). Neither may go out before the merge request: the server would create the new user first, and the merge would then join two users instead of moving one</li>
<li data-list-item-id="ea3a436c5e8d0b1d25ce449cc53934600">Notifies all modules of the change</li>
</ul>
</li>
</ul><p>For instance method <strong>getID</strong></p><pre class="language-plaintext"><code class="language-plaintext">String CountlyInstance.getID()</code></pre><p><strong>Logic:</strong> Returns the current device ID used by the SDK.</p><p>For instance method <strong>getType</strong></p><pre class="language-plaintext"><code class="language-plaintext">DeviceIdType CountlyInstance.getType()</code></pre><p><strong>Logic:</strong> Returns the type of the current device ID. Possible values: DEVELOPER_SUPPLIED, SDK_GENERATED, TEMPORARY_ID (offline mode), URL_PROVIDED (browser SDKs)</p><p>For instance method <strong>enableOfflineMode</strong></p><p>Enters offline mode at runtime, for example when the user logs out.</p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.enableOfflineMode()</code></pre><p><strong>Logic:</strong> Puts the SDK into offline mode (see Offline Mode below).</p><ul><li data-list-item-id="e2edd0d48f5ff40af4989a73674f1e23e">It works like changeWithoutMerge to the placeholder ID: pending data is recorded under the current ID, the session ends and consent is removed</li></ul><p>For instance method <strong>disableOfflineMode</strong></p><p>Leaves offline mode. The device ID is optional.</p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.disableOfflineMode(deviceId: String)</code></pre><p><strong>Logic:</strong> Leaves offline mode and sends the queued requests.</p><ul>
<li data-list-item-id="e205c910a419a25f060b60dd67553af73">Ignored with a warning when the SDK is not in offline mode.</li>
<li data-list-item-id="ed8af6d8d1e102efa619749d7929641b9">With a device ID: works like setID in offline mode, and the ID gets the type DEVELOPER_SUPPLIED.</li>
<li data-list-item-id="ef6b8f7f3f99976eb969e3ea89ba6a04e">Without a device ID (null or empty): the SDK returns to the device ID it had before it entered offline mode, with that ID's type. If offline mode started at init and there is no earlier ID, the SDK generates one (SDK_GENERATED).</li>
<li data-list-item-id="ecd40ce8376750700b5d41b1227ef1fa5">Either way, the placeholder and its type are replaced with that ID and its type in all queued requests, and they are sent. No merge request is sent.</li>
<li data-list-item-id="e009a90173b750d1e8dead8f9498f3617">Consent that was removed when offline mode began at runtime is not given back. While consent is required, the app gives it again.</li>
<li data-list-item-id="e12b91fed4a7b51776b1d0b5a9de9a737">The push token is sent for the ID now in use (see Push Notifications).</li>
</ul><h2 id="h_01DEVICEID_GENERAL_INFO">General Information</h2><p>During the first SDK initialization, the SDK must acquire a device ID. It is a string value that identifies the user.</p><p>The device ID is either generated by the SDK or provided by the integrator as part of the init configuration. The standard generation algorithm is UUID v4. If on a specific platform there are multiple ways a device ID could be generated, it should be possible to specify which method should be used. A browser SDK also accepts a device ID from the page URL (the <code>cly_device_id</code> query parameter), so that a user can be followed from one site or app to another; its type is URL_PROVIDED.</p><p>Which of them is used at init is decided by the rule in Device ID State Management During Init.</p><p>Whatever value is acquired, it must be stored persistently. If another value was already acquired before, that one is used, unless the <code>enableClearStoredDeviceId</code> config flag is set (see above).</p><p>When acquiring a device ID, the SDK takes note of its source (its type), and sends it with every request in the "t" parameter (see Making Requests).</p><h2 id="h_01GYC5WK7X17JTDEJEWMYFTYSA">Device ID State Management During Init</h2><p>At init, the SDK decides the device ID with one rule:</p><ol>
<li data-list-item-id="e048bb4a091cbc457304505f90e6d2f61">If a real device ID is stored from an earlier run, the SDK uses it, unless the "clear stored device ID" flag is set.</li>
<li data-list-item-id="ead476ff0adf3eec73c6b34ba47480ae2">Otherwise it takes the first of these that is available: the ID from the page URL (browser SDKs, type URL_PROVIDED), the ID the developer gave in the config, offline mode (enabled in the config, or still active from the previous run unless the clear flag is set), and finally a newly generated ID.</li>
</ol><p>When the SDK takes an ID while offline mode was active from the previous run, it leaves offline mode, and the requests queued under the placeholder get that ID and its type. The rule covers every combination of a stored ID, an ID in the config, offline mode in the config, an ID in the page URL and the clear flag.</p><h2 id="01H821RTQ48YFVRR5TMTJTZ3R0">Changing Device ID</h2><p>In addition to initialization, developers may need to change the device ID while the app is running. For example, when an end-user signs out and another end-user signs in. The SDK must provide a way to change the device ID at any point while the app is running.</p><p>This change can be done with or without a server-side merge. If the new and current device ID are exactly the same, the SDK must ignore the call. If an invalid value (empty or null) is provided, the request is ignored with a warning. In offline mode, any change to a real ID only leaves offline mode.</p><h3 id="01H821RTQ4XQDC3C24T8G7AAZX">Without Merging</h3><p>Replaces the internally used device ID with the new one and uses it for all new requests, persistently storing it for further sessions. Steps:</p><ol>
<li data-list-item-id="e94ca8ea5cf5796597820ec875d75ec39">Stop the running views, add currently recorded, but not queued, events to the request queue, and save pending user profile changes</li>
<li data-list-item-id="ebe97ae0e2037db10cbdc895df3b08e2c">End the current session</li>
<li data-list-item-id="ed2408d6f267635de0a36f8037dac7658">Remove all consent, without sending consent requests</li>
<li data-list-item-id="e0e4e17a3a4d6a9d4045b2c79186ef700">Change the device ID and store it persistently</li>
<li data-list-item-id="e800c2b1947c5bb6213c7b7b495535582">Clear remote config values, the content zone state and all started timed events</li>
<li data-list-item-id="e2157750d11f24a9acbfe0ff5de4fac20">Begin a new session with the new device ID, if the consent allows it</li>
<li data-list-item-id="eb7b5d69729bdaf1fd0eaa014d27895e1">Fetch the SDK Behavior Settings, download remote config when automatic triggers are on, and start a view for the current screen when automatic view tracking is on</li>
</ol><h3 id="01H821RTQ4RPFFQJ9YFTNCNNQ1">With Merging</h3><p>Allows changing a device ID to an internal user ID while merging server-side data from the unauthenticated session. Steps:</p><ol>
<li data-list-item-id="efcace66c69a953068f872215d93ae40b">Temporarily keep the current device ID</li>
<li data-list-item-id="ec456b01fad05eeeb6e9ad061d45db3ea">Change the device ID and store it persistently</li>
<li data-list-item-id="edeeeb0829f6636349bdfffa38765387e">Use the old_device_id API with the old device ID to merge the data on the server</li>
<li data-list-item-id="e1719d5c367fa232fb35a562a4627cf08">Clear remote config values (or mark them as cached when caching is enabled)</li>
<li data-list-item-id="e1857b8d751cf9916ac8dc793402c0256">After the merge request has been sent, fetch the SDK Behavior Settings and, when automatic triggers are on, download remote config</li>
<li data-list-item-id="e00c53597c44db987c30ab03b92bf40a9">No need to end/restart the current session, stop the running views or clear started timed events</li>
</ol><h2 id="01H821RTQ4Z7ZBN3SE64VW17GM">Retrieving the Current Device ID and Type</h2><p>There should be a call that returns the currently used device ID (e.g., "getID()") and another that returns the current device ID type (e.g., "getType()").</p><p>There are 4 device ID types, sent in the "t" request parameter with the values in brackets:</p><ul>
<li data-list-item-id="e5237f0d10a057a55c9e4e1d86af44d6b">DEVELOPER_SUPPLIED (0) - provided by the developer, either during init or by changing the device ID after init</li>
<li data-list-item-id="e3dd476fbb1ee47cd334f078b73cf071a">SDK_GENERATED (1) - generated by the SDK</li>
<li data-list-item-id="e7b911fee7d7603eab4aad90007f979f6">TEMPORARY_ID (2) - the SDK is in offline mode</li>
<li data-list-item-id="e45341a2d10d9708fc08aa01b05727f99">URL_PROVIDED (3) - taken from the page URL (browser SDKs)</li>
</ul><h2 id="01H821RTQ4RSS9KH1YZHVSFRMJ">Offline Mode</h2><p>In offline mode, the SDK records all data locally but sends nothing to the server until a real device ID is provided. It is useful when the app can't know the user yet, for example before login, and doesn't want an anonymous profile to be created for that time. The SDK enters it with the config option or the instance method enableOfflineMode.</p><ul>
<li data-list-item-id="e668132ba4619f5ea2159dc126b6a1cfb">Requests created in offline mode use the placeholder device ID "CLYTemporaryDeviceID" and the device ID type TEMPORARY_ID. They are queued but not sent.</li>
<li data-list-item-id="e32b2daf4b6419b906431c924411a0fc1">Calls that need the server's answer don't run: feedback widgets, remote config downloads, and entering or refreshing the content zone. SDK Behavior Settings fetches and health checks are not sent.</li>
<li data-list-item-id="e511ad27b0ed80126d39c53e579b887d7">The SDK leaves offline mode when a real device ID is provided (setID, changeWithoutMerge or changeWithMerge) or when disableOfflineMode is called. It replaces the placeholder with the real ID in all queued requests (it finds <code>&amp;device_id=&lt;placeholder&gt;</code> and replaces it with <code>&amp;device_id=&lt;realId&gt;</code>, and replaces the device ID type <code>&amp;t=2</code> with the type of the real ID), and they are sent. No merge request is sent, because the server never saw the placeholder.</li>
<li data-list-item-id="e0c11f68202b7017a8e6fd66aa9fe2281">At every init, when the SDK is not in offline mode, it replaces the placeholder and its type (t=2) with the current device ID and its type in any queued request still carrying them, so that such requests can never block the queue.</li>
</ul><p>Offline mode always records under the placeholder. It is not a way to pause sending while keeping the current device ID.</p><h2 id="h_01DEVICEID_STORAGE">Storage</h2><p>The device ID and its type must be stored persistently using the platform's preferred storage mechanism (e.g., SharedPreferences, UserDefaults, localStorage). In offline mode, the SDK also keeps the device ID and type it had before offline mode, for disableOfflineMode(). On each subsequent initialization, the stored device ID takes precedence over any config-provided value (unless the "clear stored device ID" flag is set).</p><h2 id="h_01DEVICEID_CONSENT">Consent</h2><p>Device ID management itself does not require a specific consent feature group. However, changing the device ID without merge removes all granted consent without sending consent-removal requests to the server. This ensures the new user profile starts with a clean consent state. On this silent removal the features run only their reactions that change state on the device, and skip the ones that would send something (see <a href="#h_01CONSENT_SILENT" target="_self">Silent Consent Removal</a>). Changing the device ID with merge preserves the current consent state.</p><h1 id="01H821RTQ4N0QMR49CM619Z3ZE">Push Notifications</h1><h2 id="h_01PUSH_EXPOSED_METHODS">Exposed Methods</h2><p><strong>Config Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.push.setMessagingProvider(provider: MessagingProvider)
CountlyConfig.push.setTestMode(mode: PushTestMode)
CountlyConfig.push.setSendPushTokenAlways(enabled: boolean)
CountlyConfig.push.disableAutomaticDisplay()
CountlyConfig.push.setNotificationActionHandler(handler: PushActionHandler)
CountlyConfig.push.setAllowedLinkSchemes(schemes: String[])
CountlyConfig.push.setAllowedIntentTargets(allowList: List&lt;String&gt;)</code></pre><p><strong>Instance Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.askForNotificationPermission()
CountlyInstance.askForNotificationPermission(options, completionHandler)
CountlyInstance.onTokenRefresh(token: String, provider: MessagingProvider)
CountlyInstance.recordPushNotificationToken()
CountlyInstance.clearPushNotificationToken()
CountlyInstance.recordActionForNotification(payload, buttonIndex: Int)</code></pre><p>A method that has no meaning on a platform is left out there: <strong>setMessagingProvider</strong> exists only where the platform has more than one push service (Android), <strong>setTestMode</strong> only where tokens come from Apple's push service, <strong>setAllowedIntentTargets</strong> only where a tap starts an app component through an intent (Android), and <strong>onTokenRefresh</strong> only where the app, not the SDK, receives the token.</p><h2 id="h_01PUSH_IMPL_DETAILS">Implementation Details</h2><p>For config method <strong>setMessagingProvider</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.push.setMessagingProvider(provider: MessagingProvider)</code></pre><p><strong>Valid values:</strong> provider: FCM (Firebase Cloud Messaging) or HMS (Huawei Push Kit)</p><p><strong>Logic:</strong> Chooses the push service the token comes from, on platforms with more than one.</p><ul>
<li data-list-item-id="e462ecfa2ddc7e299a920b2fd34a30d65">When it is not set, the SDK uses the first service it finds in the app: FCM, then HMS</li>
<li data-list-item-id="ebbc64f72631b4cdaed45f0797dc107c8">When the chosen service is not in the app but the other one is, the SDK uses the other one. When neither is, push is not started and an error is logged</li>
<li data-list-item-id="e19774cbc8475d99bdc891c791280f7d0">The service decides how the token is sent ("token_provider", see Networking and Params) and the platform value of action events ("a" for FCM, "h" for HMS)</li>
<li data-list-item-id="e6766d3d1843799c1fbde61035e61db94">The SDK stores the service, so that a message that arrives before init can be handled</li>
</ul><p>For config method <strong>setTestMode</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.push.setTestMode(mode: PushTestMode)</code></pre><p><strong>Valid values:</strong> mode: PRODUCTION (0, default), DEVELOPMENT (1) or TEST_DISTRIBUTION (2)</p><p><strong>Logic:</strong> Tells the server which environment of Apple's push service (APNs) the token belongs to. Only SDKs that send APNs tokens (iOS, iPadOS, macOS, visionOS) offer it.</p><ul>
<li data-list-item-id="e64c7af2eacbc32c88a8d7d836a07eef6">PRODUCTION (0): App Store builds. The server sends through the production gateway</li>
<li data-list-item-id="ed16bb693d3b7beedd5fa87bf049ad743">DEVELOPMENT (1): builds signed with a development profile, such as debug builds run from Xcode. The server sends through the sandbox gateway</li>
<li data-list-item-id="eb5ef4817122105ea69284e92a6e2a83a">TEST_DISTRIBUTION (2): TestFlight and ad hoc builds. The server sends through the production gateway, but keeps these tokens apart from App Store ones</li>
<li data-list-item-id="e421c879bcf017e25d62a41646a7a429c">Sent as "test_mode" with every APNs token, including 0. The server ignores an APNs token that comes without it</li>
<li data-list-item-id="edd366a9e7bb478812a97f3a2dff1a661">The other push services have a single environment. The SDK does not send "test_mode" for them, and the server would ignore it</li>
</ul><p>For config method <strong>setSendPushTokenAlways</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.push.setSendPushTokenAlways(enabled: boolean)</code></pre><p><strong>Logic:</strong> By default the SDK sends the token only while the user allows the app to show notifications (see Token Lifecycle). When enabled, the SDK sends the token without that permission, so that silent pushes (background data, nothing shown) can reach the app.</p><ul>
<li data-list-item-id="e511ba4d8e080f5c39856712157c34cb3">Default is false</li>
<li data-list-item-id="e9c96a00543f74fb8c0dea9cadf26b1c6">A device that cannot show notifications still counts as "sent" in visible campaigns. Enable it only for apps that rely on silent pushes</li>
<li data-list-item-id="efd0a18bf3765aa99ec7b768e89440d99">Browser SDKs don't offer it: a browser cannot subscribe without permission</li>
</ul><p>For config method <strong>disableAutomaticDisplay</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.push.disableAutomaticDisplay()</code></pre><p><strong>Logic:</strong> Stops the SDK from showing Countly messages that arrive while the app is in the foreground, so that the app can present them in its own way.</p><ul>
<li data-list-item-id="e52fba93943d605291829079ec9fe59ba">Messages that arrive while the app is in the background are shown as usual</li>
<li data-list-item-id="ed4c31fc01fef5193028dbec0e1094455">Taps on system notifications are still recorded by the SDK</li>
<li data-list-item-id="e3515963013e5f31ccb1a117b9b8de7cc">The app records taps on its own presentation with recordActionForNotification; otherwise those clicks are missing from the campaign results</li>
<li data-list-item-id="eb6dbbf220b7acb598af549e739421ca2">Not needed where the app itself decides, for every message, whether to call the SDK's display helper (for example from its messaging service)</li>
</ul><p>For config method <strong>setNotificationActionHandler</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.push.setNotificationActionHandler(handler: PushActionHandler)</code></pre><p><strong>Logic:</strong> Lets the app handle the link of a tapped notification itself, for example to route its own deep link to the right screen.</p><ul>
<li data-list-item-id="ef99ea21c13e84e2b4f6357c42a9ec191">The handler gets the link of the tapped part, the body ("c.l") or the button ("c.b"), and the message</li>
<li data-list-item-id="e817b6dcf40ba0932d9effa30caa6d885">If it returns true, the SDK opens nothing. If it returns false, throws, or no handler is set, the SDK opens the link (see Action and URL Handling)</li>
<li data-list-item-id="e40046baabefeb96ad9644dbfc419c816">The action event is recorded before the handler is called, whatever the handler returns</li>
<li data-list-item-id="eda7e7902ad7539a2493c968f8bebe526">It is called for every tap the SDK handles: on system notifications and on the SDK's own in-app presentation alike</li>
<li data-list-item-id="ee6a036ade323b9bfb4af1b1f8a159958">Browser SDKs don't offer it: links are opened by the service worker, where page code does not run (see Browser SDKs)</li>
</ul><p>For config method <strong>setAllowedLinkSchemes</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.push.setAllowedLinkSchemes(schemes: String[])</code></pre><p><strong>Logic:</strong> Sets the URI schemes that notification links may open, matched without regard to case, for example ["https", "myapp"].</p><ul>
<li data-list-item-id="e3c49c8efc5a64a8a41b1b767a2e2841c">When the list is empty (the default), any scheme except the dangerous ones is allowed: "file", "content", "javascript", "jar", "zip", "intent" and "data". Web links and the app's own deep links keep working</li>
<li data-list-item-id="ebab7b2ebe060f212b4b4f76ec9d81e07">A refused link is not opened and is logged as a warning. The action event is still recorded</li>
<li data-list-item-id="efc95a65d8ee8bbbb0a2e4765f0cd129b">Browser SDKs open only http and https links and don't offer this setting</li>
</ul><p>For config method <strong>setAllowedIntentTargets</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.push.setAllowedIntentTargets(allowList: List&lt;String&gt;)</code></pre><p><strong>Logic:</strong> For platforms where a notification tap starts an app component through an intent (Android). Lists the components, by fully qualified class name, that a notification may start.</p><ul>
<li data-list-item-id="e322a20b7468a09e54a3884eb50b23362">Even without a list, the SDK starts only components of the app's own package</li>
<li data-list-item-id="e6e2487be8d3fa65e63ed615338c378f1">With a list, the target's class must also be in it, even when it belongs to the app's own package</li>
<li data-list-item-id="e4271753b764c14c8c827e516a49d498d">A tap whose target is refused opens nothing and is logged as a warning</li>
<li data-list-item-id="e1cbb6c84a129c7eb2030e42578b9767e">Protects against a crafted payload that tries to open another app's screen, or a screen of this app that is not meant to be opened from outside</li>
</ul><p>For instance method <strong>askForNotificationPermission</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.askForNotificationPermission()
CountlyInstance.askForNotificationPermission(options, completionHandler)</code></pre><p><strong>Logic:</strong> Shows the platform's dialog that asks the user to allow notifications. Every SDK for a platform with such a runtime permission offers it.</p><ul>
<li data-list-item-id="e3213f1ead423639f1b6e5d7ef820f01e">The first form asks for alerts, sounds and badges. The second chooses the types, where the platform supports this, and reports the answer (granted, error) to the completion handler</li>
<li data-list-item-id="eea9f278081a8a224a9e51c178276a242">When permission is granted, the SDK sends the token (see Token Lifecycle)</li>
<li data-list-item-id="e83abc34a5c7fee1b533a39ca879fa2e9">The platform shows its dialog only once. When the user has already answered, the call reports that answer without a dialog</li>
<li data-list-item-id="eff93d27cfb6b002d00981c9ef3bb667c">Browser SDKs must call it from a user gesture, such as a click. Browsers refuse permission prompts that are not</li>
</ul><p>For instance method <strong>onTokenRefresh</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.onTokenRefresh(token: String, provider: MessagingProvider)</code></pre><p><strong>Logic:</strong> Hands a new or refreshed token to the SDK, on platforms where the app receives it: from the messaging service's new-token callback, and from the token request the app makes at every start.</p><ul>
<li data-list-item-id="e517fbad612b39d5c99bf538d9bca9811">The SDK sends it as described in Token Lifecycle</li>
<li data-list-item-id="e9a1cf051b0d44eb63e62d5c4ef7d0dc1">The same token and provider within 60 seconds are ignored, so that a token reported from two places at start is sent once</li>
</ul><p>For instance method <strong>recordPushNotificationToken / clearPushNotificationToken</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.recordPushNotificationToken()
CountlyInstance.clearPushNotificationToken()</code></pre><p><strong>Logic</strong></p><p><code>recordPushNotificationToken</code></p><ul>
<li data-list-item-id="e3833f14a46b8f34eed06a8a08a2ffac0">Sends the current token again for the current device ID, after the usual checks (consent, permission)</li>
<li data-list-item-id="ed66ca59cb2863c895560bcb5fd443ad1">Normally not needed: the SDK sends the token itself at every start, after a device ID change, and after the server URL or the app key changes (see Changing the Server URL and Changing the App Key)</li>
</ul><p><code>clearPushNotificationToken</code></p><ul>
<li data-list-item-id="edd5ee7f1c43055c9fb2e43187fd1c426">Sends an empty token for the current device ID, so that the server stops sending pushes to this device for this user (see Networking and Params)</li>
<li data-list-item-id="e4e9b7a0bc55d69dd88c48671b1b78ef5">It is a one-off: the token is sent again at the next start while consent and permission allow it. To stop pushes for good, the app removes the "push" consent (see Consent)</li>
<li data-list-item-id="e3f65a1e23a1f40228c03d10c5431fa6d">Browser SDKs: the matching call also unsubscribes the browser and remembers the opt-out (see Browser SDKs)</li>
</ul><p>For instance method <strong>recordActionForNotification</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.recordActionForNotification(payload, buttonIndex: Int)</code></pre><p><strong>Logic:</strong> Records the action event for a Countly message that the app presented itself.</p><ul>
<li data-list-item-id="e659bc8a5cae6bb6acdef61deea271e47">buttonIndex: 0 for the body, 1 for the first button, 2 for the second</li>
<li data-list-item-id="ec6acc84421cc4f4ae024401ed2bf51e9">The message ID is read from the payload ("c.i"). A payload without it is ignored with a warning</li>
<li data-list-item-id="e0878a5c62fd4dab291312abbf223244e">Records the same event that the SDK records for its own notifications (see Actioned Events)</li>
</ul><h2 id="h_01PUSH_GENERAL_INFO">General Information</h2><p>Push notifications reach a device through the push service of its platform. The SDK gets the device's token from that service, registers it on the Countly server, shows the Countly messages that arrive (where the platform leaves this to the app) and records the user's taps. SDKs for platforms without a push service, such as desktop and server SDKs, don't offer this feature.</p><p>The push services, and how the server tells them apart:</p><figure class="wysiwyg-table" style="width: 100%;"><table class="browser-table table--color-header">
<thead><tr>
<th>Push service</th>
<th>Platforms</th>
<th>Platform key</th>
<th>Token parameters</th>
</tr></thead>
<tbody>
<tr>
<td>Firebase Cloud Messaging (FCM)</td>
<td>Android</td>
<td>a</td>
<td>
<code>android_token</code>, <code>token_provider=FCM</code>
</td>
</tr>
<tr>
<td>Huawei Push Kit (HMS)</td>
<td>Android, on devices without Google services</td>
<td>h</td>
<td>
<code>android_token</code>, <code>token_provider=HMS</code>
</td>
</tr>
<tr>
<td>Apple Push Notification service (APNs)</td>
<td>iOS, iPadOS, macOS, visionOS</td>
<td>i</td>
<td>
<code>ios_token</code>, <code>test_mode</code>
</td>
</tr>
<tr>
<td>Web Push, with VAPID keys</td>
<td>Browsers</td>
<td>w</td>
<td>
<code>web_token</code>, <code>token_provider=WEB</code>
</td>
</tr>
</tbody>
</table></figure><p>The general flow is:</p><ol>
<li data-list-item-id="eab72e5966c1827578e94cb3ea8f89ded">Ask the user for permission to show notifications, where the platform requires it.</li>
<li data-list-item-id="e507346a55413b76c674f4b78f5e51e0c">Get a token from the push service.</li>
<li data-list-item-id="e05967d51c843ab638c54c453b929292f">Send the token to the server, when consent and permission allow it (see Token Lifecycle).</li>
<li data-list-item-id="efed0a4ab427501d4eda011d4fe3dca63">When a Countly message arrives, show it, unless it is a silent push. Leave other providers' messages alone (see Displaying Notifications).</li>
<li data-list-item-id="ebf76bd844e673062e2384fe16606e84d">When the user taps the notification or one of its buttons, record a <code>[CLY]_push_action</code> event and open the link.</li>
</ol><h2 id="h_01PUSH_PAYLOAD">Push Notification Payload Structure</h2><p>Every Countly message has a Countly part, under the key <code>"c"</code>. Its fields are:</p><pre class="language-plaintext"><code class="language-plaintext">"i"  - message ID, a 24-character hexadecimal string. Always present; used for
       action events
"l"  - link to open when the body is tapped
"b"  - buttons, at most 2, in display order. Each one has:
       "t" - button title
       "l" - button link
"m"  - media URL (image) on FCM, HMS and Web Push
"a"  - media URL on APNs (an image, GIF, audio or video attachment)
"e"  - user properties that the campaign asked to include ("Send User Data")
"li" - large icon on FCM and HMS: an image URL, or the name of an image bundled
       in the app
"ck" - collapse key on FCM and HMS (see Displaying Notifications)</code></pre><p>The layout differs per push service, because each service has its own message format:</p><ul>
<li data-list-item-id="eda265efac051143ffbe29f72ac814703">
<strong>FCM and HMS</strong> - a data-only message: one flat map of strings. The Countly fields are top-level keys with a "c." prefix ("c.i", "c.l", "c.m"), and "c.b" holds the buttons array as a JSON string. User properties are "c.e.&lt;name&gt;" keys. "title", "message", "sound" and "badge" (a number written as a string) are top-level keys too. The system shows nothing by itself; the SDK displays the message.</li>
<li data-list-item-id="e76944a9b6e0c54e1aea15845cf02b158">
<strong>APNs</strong> - the title and text are in <code>aps.alert</code> (<code>title</code>, <code>body</code> and <code>subtitle</code>), next to <code>aps.sound</code> and <code>aps.badge</code>. The Countly part is a nested <code>c</code> object. <code>aps.mutable-content</code> is 1 when the message has media or buttons, so that the SDK's notification service extension can add them.</li>
<li data-list-item-id="e915d39db220713a388921d6decf76d29">
<strong>Web Push</strong> - one JSON object, with <code>title</code>, <code>message</code>, <code>icon</code>, <code>tag</code> (the collapse key) and <code>requireInteraction</code> at the top, and the Countly part as a nested <code>c</code> object.</li>
</ul><p>Custom data that the campaign adds ("Send JSON") arrives as more keys: at the top level on APNs and Web Push, and as flattened string keys on FCM and HMS. The SDK passes it to the app unchanged.</p><p>A Countly message without a title and a text is a <strong>silent push</strong>. On APNs it has <code>aps.content-available</code> set to 1 and no <code>aps.alert</code>. A message without <code>c.i</code> is not a Countly message.</p><p>FCM and HMS example:</p><pre class="language-plaintext"><code class="language-plaintext">{
  "data": {
    "c.i": "598e7e0f4d8c000001000001",
    "title": "Your title",
    "message": "Your message",
    "sound": "default",
    "badge": "1",
    "c.l": "https://example.com",
    "c.m": "https://example.com/image.jpg",
    "c.b": "[{\"t\":\"Accept\",\"l\":\"https://example.com/accept\"},{\"t\":\"Decline\",\"l\":\"https://example.com/decline\"}]"
  }
}</code></pre><p>APNs example:</p><pre class="language-plaintext"><code class="language-plaintext">{
  "aps": {
    "alert": { "title": "Your title", "body": "Your message" },
    "sound": "default",
    "badge": 1,
    "mutable-content": 1
  },
  "c": {
    "i": "598e7e0f4d8c000001000001",
    "l": "https://example.com",
    "a": "https://example.com/image.jpg",
    "b": [
      { "t": "Accept", "l": "https://example.com/accept" },
      { "t": "Decline", "l": "https://example.com/decline" }
    ]
  }
}</code></pre><p>Web Push example:</p><pre class="language-plaintext"><code class="language-plaintext">{
  "title": "Your title",
  "message": "Your message",
  "icon": "https://example.com/icon.png",
  "c": {
    "i": "598e7e0f4d8c000001000001",
    "l": "https://example.com",
    "m": "https://example.com/image.jpg",
    "b": [
      { "t": "Accept", "l": "https://example.com/accept" },
      { "t": "Decline", "l": "https://example.com/decline" }
    ]
  }
}</code></pre><h2 id="h_01PUSH_DISPLAY">Displaying Notifications</h2><p>Who shows a notification depends on the push service. APNs messages are shown by the system; the SDK's notification service extension adds the media and buttons first. FCM and HMS messages are data-only, so the SDK builds and shows the notification, called from the app's messaging service. Web Push messages are shown by the SDK's service worker.</p><p>Rules for the SDK's part:</p><ul>
<li data-list-item-id="e2e6500a7522155892496ed4ca138e29d">
<strong>Other providers' messages</strong> - a message without <code>c.i</code> belongs to the app or to another push provider. The SDK leaves it alone: it does not show it, record it or change it.</li>
<li data-list-item-id="e5f4ac730d2dae65a9e73da8eb54b04b9">
<strong>Silent pushes</strong> - a Countly message without a title and a text is not shown. It is handed to the app, which may act on its data.</li>
<li data-list-item-id="e9aca9b63017670ffe5edc8be712d04fd">
<strong>Consent</strong> - without "push" consent, Countly messages are not shown. The SDK keeps the consent state in storage that it can read before init, so that it can decide even when the message itself started the app.</li>
<li data-list-item-id="eacf62354ef059b389f31444bc85c5d6b">
<strong>Content</strong> - the notification shows the title and the text; the media as a large picture (see Rich Push / Media Attachments); the buttons, at most 2, in payload order; the sound, where the platform lets the SDK choose it ("default" means the system's default sound, any other value names a sound bundled in the app); the badge number, where the platform shows one; and the large icon (<code>c.li</code> on FCM and HMS, <code>icon</code> on Web Push), where the platform has one. On Web Push, <code>requireInteraction</code> asks the browser to keep the notification on screen until the user acts on it.</li>
<li data-list-item-id="ebccf3868460aba7becc050dadff60045">
<strong>Replacing</strong> - a newer message replaces the notification of an older one only when both have the same collapse key: <code>c.ck</code> on FCM and HMS, which the SDK uses as the notification's tag, and <code>tag</code> on Web Push. APNs does this by itself, as the server sends the key in the <code>apns-collapse-id</code> header. Without a collapse key, every delivery is shown on its own, even when a recurring campaign sends the same message ID again. A message whose display was delayed, for example by a media download, does not replace a newer message with the same key that is already shown.</li>
<li data-list-item-id="e51edfa0302728a93d14b39889e27dc36">
<strong>Foreground</strong> - a message that arrives while the app is in the foreground is shown too: as a system notification, or as an in-app dialog with the same title, text, media and buttons, where the SDK chooses that. The app can turn this off (<strong>disableAutomaticDisplay</strong>) and present the message itself.</li>
<li data-list-item-id="efad9fec7cc5ab01caa0e4133538fad4d">
<strong>Button sets</strong> - where buttons must be registered with the system before a notification can use them (APNs notification categories), the SDK registers a set for each message and adds it to the sets the app has registered. It never removes the app's own sets.</li>
</ul><h2 id="h_01PUSH_ACTIONED_EVENTS">Actioned Events</h2><p>When the user taps the body of a Countly notification, or one of its buttons, the SDK records an internal event with the key <code>[CLY]_push_action</code> and a count of 1. The server ignores the event when the count is anything else.</p><p><strong>Event segmentation:</strong></p><ul>
<li data-list-item-id="e39b532c1a12aa828eb5dc729e7d8aedd">
<code>"i"</code> - the message ID from <code>c.i</code>: the 24-character hexadecimal string. The server ignores the event without it.</li>
<li data-list-item-id="ec78cb7d97708c77d1ab1b22599a0e323">
<code>"b"</code> - the tapped part, as a number: <code>0</code> for the body, <code>1</code> for the first button, <code>2</code> for the second.</li>
<li data-list-item-id="e4634ed67e089c3e1b50c0d54898a6a6e">
<p><code>"p"</code> - the platform key of the push service that delivered the message:</p>
<ul>
<li data-list-item-id="e6530fdc91d70444970784645cb52bb64">
<code>"a"</code> - FCM</li>
<li data-list-item-id="ec75736e49604957a8fb4374ad9a462b0">
<code>"h"</code> - HMS</li>
<li data-list-item-id="ef52ce21f0f4c2948d5b1045a46ce0b2d">
<code>"i"</code> - APNs, on every Apple platform, macOS and visionOS included</li>
<li data-list-item-id="e1d24307cb94b0640edc010c08f251404">
<code>"w"</code> - Web Push</li>
</ul>
<p>The server counts clicks per platform with this key. With any other value, the click is counted only in the campaign's total.</p>
</li>
</ul><p>Rules for recording:</p><ul>
<li data-list-item-id="e73e3c73b4d10585bfe25cc7a5cb244f2">Each tap is recorded once, before anything is opened. It is also recorded when the link is refused, or when the app's handler takes the link over.</li>
<li data-list-item-id="ee49247621eedf4d95de4179e58ffce33">Receiving a notification and dismissing it are not actions.</li>
<li data-list-item-id="e4969aa440f19bacb66298808414e4573">A tap that happens before the SDK is initialized (because the tap started the app) is stored, with its time, and recorded at init. Every such tap is kept, not only the last one.</li>
<li data-list-item-id="e93381dfcd9a33cd488372e3d87c0519b">Recording requires "push" consent. A stored tap is recorded only if the consent is given at that time.</li>
</ul><h2 id="h_01PUSH_ACTION_HANDLING">Action and URL Handling</h2><p>A tap on the body opens <code>c.l</code>. A tap on a button opens the link of that button in <code>c.b</code> (button 1 is the first entry). For every tap, the SDK:</p><ol>
<li data-list-item-id="e41c6da5a0c8a697686c5d17036ec8e66">Records the action event (see Actioned Events).</li>
<li data-list-item-id="e838c96394aef4a728652ff110f47868d">Removes the tapped notification from the notification list, also after a button tap; many systems remove a notification by themselves only when its body is tapped.</li>
<li data-list-item-id="e5b33e7259de7d189b342e8ac99740a91">Passes the link to the app's handler, if one is set (<strong>setNotificationActionHandler</strong>). If the handler returns true, the SDK stops here.</li>
<li data-list-item-id="efa142102643446d6a89f7fe6114d5b81">Refuses links with a dangerous scheme (<strong>setAllowedLinkSchemes</strong>) and, where taps start components through intents, targets that are not allowed (<strong>setAllowedIntentTargets</strong>).</li>
<li data-list-item-id="e491b233579a478495206153b65c76b72">Opens the link with the platform's standard mechanism: web links in the browser, the app's own deep links in the app. Without a link, the SDK brings the app to the foreground (browsers: an open page of the site, or the site in a new window).</li>
</ol><p>The SDK passes the message data along only to a screen of the app itself. Another app that the link opens never receives it.</p><h2 id="h_01PUSH_RICH_MEDIA">Rich Push / Media Attachments</h2><p>When a message has a media URL (<code>c.m</code> on FCM, HMS and Web Push, <code>c.a</code> on APNs), the notification shows it:</p><ul>
<li data-list-item-id="e43a29f9cada7aadc8f8bea7c29b54dd4">
<strong>FCM and HMS</strong> - the SDK downloads the image and shows it as the notification's large picture. The download uses a 15-second connect and read timeout and up to 3 attempts. A large image is scaled down before it is shown (for example to 1,024 pixels on the longest side), so that decoding it cannot run out of memory on older devices.</li>
<li data-list-item-id="e86912324343b67e086506c11f260fd8e">
<strong>APNs</strong> - the SDK's notification service extension downloads the file and attaches it. The system gives the extension about 30 seconds; the SDK delivers the notification before that time runs out, without the media if necessary.</li>
<li data-list-item-id="ec28aba7c134e14d86aaa5cb60032e0d9">
<strong>Web Push</strong> - the service worker passes the URL to the browser as the notification's image, and the browser downloads it.</li>
</ul><p>If the media cannot be downloaded or decoded, the notification is still shown, without it. The large icon (<code>c.li</code>) follows the same rules.</p><h2 id="h_01PUSH_TOKEN_LIFECYCLE">Token Lifecycle</h2><p>The SDK sends the token (see Networking and Params) when all of these hold:</p><ul>
<li data-list-item-id="e1009b150d7428db58c0219669d6d6f9c">"push" consent is given;</li>
<li data-list-item-id="e67e2813489896cc2334709acdf46450b">the user allows the app to show notifications, unless <strong>setSendPushTokenAlways</strong> is enabled;</li>
<li data-list-item-id="ea3a73034fd9ac380917c0e6282ed4c8a">the SDK has a token.</li>
</ul><p>It sends it:</p><ul>
<li data-list-item-id="ee7ee6a2aadabd67ed17b459b90a51df0">at every start of the app, and at every new session in browsers. The server ignores a token it already has for the user, and sending it again repairs a token the server has dropped;</li>
<li data-list-item-id="e7584d7decce0e9c0ae3a8c61e3ab204b">when the push service gives a new token;</li>
<li data-list-item-id="eac7e3803d220a130dff25befd820b047">when the user grants the permission;</li>
<li data-list-item-id="ef7ff46cae842649f017e33ccc182cbbc">when "push" consent is given;</li>
<li data-list-item-id="e102096f046e2fd4c0584c2cbcecd7245">right after a device ID change without merge, for the new user;</li>
<li data-list-item-id="e3ddbdfe92b6a4f71dd39e0465da1125b">right after the server URL or the app key changes, because the new server or app doesn't have it.</li>
</ul><p>It sends an empty token, which takes the token away from the user on the server:</p><ul>
<li data-list-item-id="ead32762eb0e874f92ae691760bb3e5c8">when "push" consent is removed (see Consent);</li>
<li data-list-item-id="ed75b9daf22e427d49d95f84099d48e26">when the user took the permission back in the system settings. The SDK notices this at the next start (browsers: the next page load) and clears the token once;</li>
<li data-list-item-id="e39a108584b8bcb9352d1eabeabcdcf16">before a device ID change without merge, under the leaving user's device ID;</li>
<li data-list-item-id="ec4efbebfcb00d5a72ce9d6ebe6d722ec">when the app calls <strong>clearPushNotificationToken</strong>.</li>
</ul><p>Device ID changes:</p><ul>
<li data-list-item-id="e3908b1d6e95bf6a89cc580bc28594deb">
<strong>With merge</strong> - the SDK sends nothing. The server moves the token to the new device ID together with the rest of the profile.</li>
<li data-list-item-id="eecab69472b19e150e89fcf9637b8a7c4">
<strong>Without merge</strong>, and when the stored device ID is cleared at init - before switching, the SDK sends an empty token under the leaving user's device ID. After switching, it sends the token for the new user, once that user's consent and permission allow it. The consent removal that comes with the change does not clear the token a second time.</li>
<li data-list-item-id="ee33bd84c94e99f61968a8dfa8bf5f4e0">
<strong>Offline mode</strong> - entering it at runtime counts as a change without merge. When the SDK leaves offline mode, a queued token request gets the real device ID like every other queued request (see Device ID Management).</li>
</ul><h2 id="h_01PUSH_NETWORKING">Networking and Params</h2><p>The token is sent to the server in a <strong>token request</strong> to the <strong>"/i"</strong> endpoint, separate from the session requests. The token request goes into the request queue right away, like any other request, without a timer: the queue sends requests one at a time and in order, so the server has handled the begin_session request before it gets the token. A timer would lose the token when the app closes before the timer fires.</p><div class="card-grid"><div class="card">
<div class="card-icon"><a href="https://api.count.ly/api/core/bulk/ingestion" target="_blank" rel="noopener noreferrer"><em class="fa-solid fa-code"></em></a></div>
<p class="card-text"><a class="card-link" href="https://api.count.ly/api/core/bulk/ingestion" target="_blank" rel="noopener noreferrer">API Reference</a></p>
</div></div><p><strong>Token Request</strong></p><p>An FCM token:</p><pre class="language-plaintext"><code class="language-plaintext">curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'token_session=1' \
  --data 'android_token=PUSH_TOKEN' \
  --data 'token_provider=FCM'</code></pre><p>An APNs token:</p><pre class="language-plaintext"><code class="language-plaintext">curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'token_session=1' \
  --data 'ios_token=APNS_TOKEN_IN_HEX' \
  --data 'test_mode=0'</code></pre><p><strong>Token request parameters:</strong></p><ul>
<li data-list-item-id="e6ef7966b3eaf77633cca297c978fb55e">
<code>token_session=1</code> - marks the request as a token request.</li>
<li data-list-item-id="eb205943f7a46144e9026169708147811">FCM - <code>android_token</code> with the token, and <code>token_provider=FCM</code>.</li>
<li data-list-item-id="e8400dbc3e1ec85a342af707c65ee84ae">HMS - <code>android_token</code> with the token, and <code>token_provider=HMS</code>.</li>
<li data-list-item-id="e1bf52498995b56a3c9ce74d3fe417e62">APNs - <code>ios_token</code> with the token as lowercase hexadecimal text, and <code>test_mode</code>: <code>0</code>, <code>1</code> or <code>2</code>, always present (see setTestMode).</li>
<li data-list-item-id="e74bb82ced2ed37c04d6035c637273843">Web Push - <code>web_token</code> with the browser's push subscription as a JSON string, and <code>token_provider=WEB</code>.</li>
</ul><p>No other push parameters are needed. A <code>locale</code> parameter, for example, is not read here; the user's language comes from the metrics sent with the session.</p><p><strong>Clearing a token:</strong> To take the token away from the user, the SDK sends the same request with an empty token value (<code>android_token=</code>, <code>ios_token=</code> together with its <code>test_mode</code>, or <code>web_token=</code>), keeping <code>token_provider</code>. Servers from 26.10 on remove the stored token. Older servers ignore an empty token; there, the token goes away only when the push service reports it as invalid on a later send, or when another user registers the same token. The SDK sends an empty value, never a placeholder word such as <code>BLACKLISTED</code>: the server treats that word as empty for FCM, HMS and Web Push tokens, but not for APNs.</p><h2 id="h_01PUSH_BROWSER">Browser SDKs</h2><p>Browser SDKs use Web Push, and a service worker of the SDK does the work that the system and the messaging service do on apps:</p><ul>
<li data-list-item-id="ec71ed6d47610bb116837ff6da8dffa92">
<strong>Setup</strong> - the site serves the SDK's service worker file (by default <code>/countly_sw.js</code>) over HTTPS, and the SDK is given the VAPID public key from the app's push settings on the server. The site can also import the worker into its own worker. The worker ignores pushes and clicks without a Countly message ID, so that other providers keep working.</li>
<li data-list-item-id="e6f7f664f379a658060d53292cadce7ad">
<strong>Permission</strong> - <strong>askForNotificationPermission</strong> must run from a user gesture. It subscribes the browser with the VAPID key and sends the subscription as the token. On later page loads, when permission is already granted, the SDK checks the subscription without asking and registers it for the current user, once per session.</li>
<li data-list-item-id="e6e13873cc06b45029db34f4a23cd1585">
<strong>Opt-out</strong> - <strong>clearPushNotificationToken</strong> (the "disable" call) also unsubscribes the browser and remembers the opt-out, because the browser keeps the permission and the next page would otherwise subscribe again. Only a new permission request lifts it. Removing the "push" consent unsubscribes and clears the token too, but is not remembered as an opt-out.</li>
<li data-list-item-id="e10f649dc74e46eb4bb3ffe2187c814d0">
<strong>Visible pushes only</strong> - browsers require every push to show a notification, so silent pushes are not possible.</li>
<li data-list-item-id="e7976a60f8bb44f90a6afe8ff7df84125">
<strong>Taps</strong> - the worker opens only http and https links. It hands the tap to an open page of the site, which records the action and sends it at once, because the page usually navigates away. When no page is open, the worker keeps the tap in its own persistent storage and records it itself, or hands it to the next page that loads. Each tap is recorded once.</li>
<li data-list-item-id="eeed58e60c97b3ed42714d20f0c512659">
<strong>Listener</strong> - instead of an action handler, browser SDKs offer a listener that is told when a Countly notification is received, clicked or closed. It cannot stop the navigation. "Closed" is best effort, because many browsers and systems don't report dismissals.</li>
<li data-list-item-id="e2413e5044d18b190ed88ecd289ed1e0e">
<strong>Subscription changes</strong> - when the browser replaces the subscription, the worker tells the page, and the SDK registers the new one.</li>
</ul><h2 id="h_01PUSH_STORAGE">Storage</h2><p>The SDK stores, persistently:</p><ul>
<li data-list-item-id="ea9ee036c1fdb91ce16040866821beee8">the push service in use, and the last token it sent together with the device ID it was sent for. The SDK uses them to ignore the same token reported twice within 60 seconds and to clear the token for a leaving user. They never stop the send at every start, which repairs a token the server has dropped;</li>
<li data-list-item-id="eba95a0c181c25ceda11fe42d65fb5a01">whether the user allowed notifications at the last check, so that it can notice when the permission is taken back;</li>
<li data-list-item-id="edf3ee2bca1d63c2c90d189b3dd70d857">the "push" consent state, readable before init, so that a message that starts the app can be handled;</li>
<li data-list-item-id="eec8c2d5e262681f0bc349d3154bf0012">taps that happened before init, with their time, until they are recorded;</li>
<li data-list-item-id="ea32e8431180a99f9e00074e89e18bcd6">in browser SDKs: the subscription's endpoint, the VAPID key and worker scope it was made with, and the opt-out flag. The worker keeps the taps that wait to be recorded in its own storage (IndexedDB).</li>
</ul><h2 id="h_01PUSH_CONSENT">Consent</h2><p>The feature depends on the "push" consent. Asking for permission, sending the token, showing Countly messages and recording taps all require it. SDKs without push still treat a <code>[CLY]_push_action</code> event recorded through them as part of the "push" feature.</p><ul>
<li data-list-item-id="e5f1a41a9826473af130083234557ddcd">
<strong>Consent given</strong> - the SDK gets the token and sends it, if the permission allows it.</li>
<li data-list-item-id="efc3899b2ff7e5e3304bb8ad5f1aecb2c">
<strong>Consent removed</strong> - the SDK sends an empty token (see Clearing a token) and stops showing Countly messages. It clears the token itself because servers from 26.01 on do not remove it when the consent changes; servers up to 25.03 also remove it through the consent change. It does not unregister the app from the push service: that registration (APNs, FCM, HMS) is shared with the app's other push providers. Browser SDKs unsubscribe the subscription that they made, which is Countly's own.</li>
</ul><h1 id="01H821RTQ54ZMXGFNVRVMWY99P">Recording Location</h1><h2 id="h_01JBXS3NT6PCW066JQMKP7706E"><span class="wysiwyg-font-size-x-large">Exposed Methods</span></h2><p id="h_01JBXS3RF5Y42D1CVQWRH29F5D"><strong>Config Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.setLocation(countryCode, city, gpsCoordinates, ipAddress)
CountlyConfig.disableLocation()</code></pre><p id="h_01JBXS3WH145H8APDN41QP6MCX"><strong>Instance Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.setLocation(countryCode, city, gpsCoordinates, ipAddress)
CountlyInstance.disableLocation()</code></pre><h2 id="h_01JBXS7XFB86RGGCVWHH4S7FW9"><span class="wysiwyg-font-size-x-large">Implementation Details</span></h2><p>For config method <strong>setLocation</strong>:</p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.setLocation(countryCode, city, gpsCoordinates, ipAddress)</code></pre><p><strong>Valid values:</strong> The same as for the instance method setLocation.</p><p><strong>Logic:</strong> Gives the location values to use from init on.</p><ul>
<li data-list-item-id="ed8384ec93a4e1c345be3f5a92e48d887">The SDK keeps them in memory and uses them only while "location" consent is given: at init if consent is given then, otherwise as soon as it is given (see Consent). Without consent they are never sent</li>
<li data-list-item-id="ed562f4ea2f8bccd5293b2980aaf2311b">When used, they are handled like an instance setLocation call: they go with the next begin_session, or in a separate location request when no begin_session will be sent (see Sending Location)</li>
<li data-list-item-id="e7c1f0774d2c765a5aee637c115a745c2">Ignored when disableLocation is also set in the config</li>
<li data-list-item-id="e807ba29838e8d27234d541c3d80645ed">Warns if city and country code are not given together</li>
</ul><p>For config method <strong>disableLocation</strong>:</p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.disableLocation()</code></pre><p><strong>Logic:</strong> Starts the SDK with location turned off, as if the instance method disableLocation were called during init.</p><ul>
<li data-list-item-id="e1800ae614f2c0d914453936ec12ba242">Takes precedence over location values given in the config</li>
<li data-list-item-id="e8ff90fbe40b7aa5bfe5de2f94c885623">Applies whether or not "location" consent is given</li>
<li data-list-item-id="e7f55652acd639ac743b9ea95805ad016">An instance setLocation call with at least one value turns location back on</li>
<li data-list-item-id="e16eaf18948310e375f1f8bcc5ba7f642">The server's "lt" setting takes precedence over it while the SDK Behavior Settings contain that key (see Server Setting)</li>
</ul><p>For instance method <strong>setLocation</strong>:</p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.setLocation(countryCode, city, gpsCoordinates, ipAddress)</code></pre><p><strong>Valid values</strong></p><ul>
<li data-list-item-id="e37a50ee08bbd2737685a0341bb80401a">All four are nullable. Null or empty means "not given". At least one value should be given.</li>
<li data-list-item-id="e19e4fea949a7d34120a8630288477e9b">countryCode: ISO 3166-1 alpha-2 code in uppercase, for example "US" or "DE"</li>
<li data-list-item-id="eee6973d3962a8530141790d30fc81578">city: city name, for example "Berlin"</li>
<li data-list-item-id="e3348a5300a736e07947e1b9f059aa133">gpsCoordinates: latitude and longitude in decimal degrees, separated by a comma, for example "52.52001,13.40495"</li>
<li data-list-item-id="e8f59756194251839d0d8acc6637d7876">ipAddress: an IPv4 or IPv6 address, for example "203.0.113.7"</li>
<li data-list-item-id="ee2afa9615b6aa8918acade9680044592">Values that don't fit these forms are logged as a warning and not used.</li>
</ul><p><strong>Logic:</strong> Replaces the stored location values with the given ones. A value that is not given clears the stored one.</p><ul>
<li data-list-item-id="ee26d6a8ca17b5844c8e7081510f14aa3">Ignored with a log while the server's "Allow Location Tracking" setting is off (see Server Setting)</li>
<li data-list-item-id="ee840a26f4add3022cfddce86992f3dd5">A call with at least one value turns location back on, if the app turned it off with disableLocation</li>
<li data-list-item-id="e964367792203e779bd37a73b89e94411">A call without any value only clears the stored values. To stop location tracking, the app calls disableLocation</li>
<li data-list-item-id="e66103bf51814db46fd66126023130cb2">Warns if city and country code are not given together: the server can place a city only together with its country</li>
<li data-list-item-id="ecf44db577716d7cf4787f929b42dea8b">The values are sent as described in Sending Location: with the next begin_session if one is still to come, otherwise in a separate location request right away</li>
</ul><p>For instance method <strong>disableLocation</strong>:</p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.disableLocation()</code></pre><p><strong>Logic:</strong> Turns location off until setLocation is called with a value.</p><ul>
<li data-list-item-id="e0efe8f2dca47467c4ce573f6717e0557">Applies whether or not "location" consent is given, so that a later consent does not turn location back on</li>
<li data-list-item-id="e6e351ea3f878165a63b4b0134135e699">Clears all stored location values (country code, city, coordinates and IP address)</li>
<li data-list-item-id="e0f4cb2b3a7c594953a1e8e6b8e8d9a22">Sends a location erase request (location=) right away, and every following begin_session carries location= as well (see Sending Location)</li>
<li data-list-item-id="e21d54f62428ae49b311c959e09ca2c09">While the server's SDK Behavior Settings contain "lt", the server's value takes precedence (see Server Setting). With "lt" true, location stays on and no erase request is sent; the stored values are still cleared. The app's choice is kept and applies once the settings no longer contain "lt"</li>
<li data-list-item-id="ee29421c1038e5794b4069334ab71f277">The off state is kept in memory only. After a restart, the app calls it again, or uses the config method</li>
</ul><h2 id="h_01LOCATION_GENERAL_INFO">General Information</h2><p>SDKs should be able to send location information to the server. This information can include:</p><ul>
<li data-list-item-id="e3964cf38cd7cbf15493536360f186283">Country code</li>
<li data-list-item-id="e808beb9eb23b316d2c0b7918eaefe6dc">City name</li>
<li data-list-item-id="e01f729fadbdc2ebcb00f8e0cf16a405c">Latitude and longitude values</li>
<li data-list-item-id="ef0c912d918c09a16c3a7bf37118e29da">IP address</li>
</ul><style>
    .tab-text-content { border: 1px solid #d8dcde; padding: 20px; border-radius: 6px; background: #fff; }
    .wysiwyg-code-block { background: #fff; padding: 15px; border-radius: 4px; border: 1px solid #d8dcde; font-family: monospace; white-space: pre; }
    .browser-table { width: 100% !important; table-layout: fixed; border-collapse: collapse; border: none !important; }
    .browser-table th { text-align: center; border: none !important; font-size: 14px !important; padding: 12px; background: #23ad6a; color: #ffffff; }
    .browser-table td { text-align: center; border: 1px solid #ddd !important; padding: 10px; font-size: 14px; }
  </style><div class="card-grid three-cols">
<div class="card">
<div class="card-icon">
<a href="https://support.countly.com/hc/en-us/articles/4431589003545#h_01HAWAJ8QP38V2Q54RKAG9WRHN" target="_blank" rel="noopener noreferrer"><em class="fa-solid fa-earth"></em></a> <a href="https://support.countly.com/hc/en-us/articles/30226692878364" target="_blank" rel="noopener noreferrer"><em class="fa-solid fa-earth"></em></a>
</div>
<p class="card-text"><a class="card-link cv-until-26.01" href="https://support.countly.com/hc/en-us/articles/4431589003545#h_01HAWAJ8QP38V2Q54RKAG9WRHN" target="_blank" rel="noopener noreferrer">Product</a> <a class="card-link cv-since-27.0" href="https://support.countly.com/hc/en-us/articles/30226692878364" target="_blank" rel="noopener noreferrer">Product</a></p>
</div>
<div class="card">
<div class="card-icon"><a href="https://support.countly.com/hc/en-us/articles/4404570865433#h_01HCD3STXGT4RFT3MM4PF3XCCN" target="_blank" rel="noopener noreferrer"><em class="fa-solid fa-arrows-to-circle"></em></a></div>
<p class="card-text"><a class="card-link" href="https://support.countly.com/hc/en-us/articles/4404570865433#h_01HCD3STXGT4RFT3MM4PF3XCCN" target="_blank" rel="noopener noreferrer">Other Uses</a></p>
</div>
<div class="card">
<div class="card-icon"><a href="https://support.countly.com/hc/en-us/articles/4403281285913#h_01HBPA9VW7HRTFJSMHZBA0X9X4" target="_blank" rel="noopener noreferrer"><em class="fa-solid fa-boxes-stacked"></em></a></div>
<p class="card-text"><a class="card-link" href="https://support.countly.com/hc/en-us/articles/4403281285913#h_01HBPA9VW7HRTFJSMHZBA0X9X4" target="_blank" rel="noopener noreferrer">Server Logic</a></p>
</div>
</div><p>What the server does with these values:</p><ul>
<li data-list-item-id="e6b9897ba32942aad16458e060676ae77">
<strong>Country code and city</strong> - stored on the user's profile as the user's country and city, from any request that carries them.</li>
<li data-list-item-id="eb92e6ea3095e2fc3f815cbee0bb23679">
<strong>Coordinates</strong> - stored on the profile; the server also works out the country and city from them, where those are not given.</li>
<li data-list-item-id="e72ab8bb89e9154c324f0c5456a803a2b">
<strong>IP address</strong> - used only with a <strong>begin_session</strong> request that carries no other location values, to work out the country and city. Without it, the server uses the IP address the request came from. Giving an IP address is useful when requests do not come from the user's own device, for example through a proxy or from a backend.</li>
<li data-list-item-id="e3ae3207e184fb60d0274127d430bf060">
<strong>Nothing</strong> - a <strong>begin_session</strong> request without any location parameter lets the server work out the country and city from the request's IP address.</li>
<li data-list-item-id="edae475811e1286068dddb7c4ccbc8000">
<strong>The empty location</strong> (<code>location=</code>) - on a <strong>begin_session</strong> request, the server records the country and city as "Unknown", removes stored coordinates, and does not look up the IP address. This is how the SDK keeps a user's location off.</li>
</ul><p>Location is <strong>on</strong> while "location" consent is given and location tracking is allowed. Whether it is allowed is decided by the server's "Allow Location Tracking" setting (<code>lt</code>) while the SDK Behavior Settings contain it, and otherwise by the app: <strong>disableLocation</strong> turns it off, and <strong>setLocation</strong> with a value turns it back on. Otherwise location is <strong>off</strong>.</p><h3 id="h_01LOCATION_SENDING">Sending Location</h3><p>Every <strong>begin_session</strong> request carries the location:</p><ul>
<li data-list-item-id="e0b5b6025a776e12c87b9dd522b4e427f">while location is on, all stored values that are not empty;</li>
<li data-list-item-id="ea04f80e9266bb57a3a91ff0d91f773e7">while location is off, the empty location (<code>location=</code>).</li>
</ul><p>The SDK sends a separate <strong>location request</strong> with the stored values when setLocation is called, or stored values become usable because consent was given, and either:</p><ul>
<li data-list-item-id="e5fb01fb674ed8df7967038f1c267f47e">the begin_session of the current session was already sent, or</li>
<li data-list-item-id="e3656578fed624596008364756d5dafac">no begin_session will be sent: "sessions" consent is not given, or the server turned session tracking off.</li>
</ul><p>Otherwise, the values wait for the next begin_session. A separate location request leaves out the IP address, because the server uses it only with begin_session; the stored IP address goes with the next begin_session.</p><p>The SDK sends a separate <strong>location erase request</strong> (<code>location=</code>):</p><ul>
<li data-list-item-id="eab8591f55f48f24e5171ed50bd17d7d4">when the app calls disableLocation, unless the server's settings contain <code>lt</code> true;</li>
<li data-list-item-id="e9373177e8f4ba0cbc1abc53b7f0bd2fc">when "location" consent is removed;</li>
<li data-list-item-id="efecc05651ae16b3292def417b357e775">when the server turns "Allow Location Tracking" off;</li>
<li data-list-item-id="e6080623c3cd5e4b997fa6f0b391cad7e">when the server's settings no longer contain <code>lt</code> true while the app has turned location off;</li>
<li data-list-item-id="e19739a44c1a93471a87d722a1e61deca">at the end of init, when location is off and no begin_session will be sent. While consent is required and not given, this request goes out without any consent. That may change (see User Consent).</li>
</ul><p><strong>Open issue:</strong> the server applies the empty location only on a begin_session request and ignores a separate location erase request. A location that was already recorded therefore stays on the user's profile until a begin_session carries <code>location=</code>. The server is to be changed to honor the separate erase request, possibly with a dedicated parameter that means "location is off on the SDK side". This section needs an update once that change is decided.</p><h3 id="h_01LOCATION_SBS">Server Setting</h3><p>The SDK Behavior Settings key <code>lt</code> ("Allow Location Tracking" in the dashboard) takes precedence over the app's own choice in both directions, like every other behavior setting:</p><ul>
<li data-list-item-id="e54fa295415a83bef9d2a9cf0e5be1c1d">When the settings contain <code>lt</code> false, location tracking is off. When it turns off, the SDK clears the stored values and sends a location erase request. While it is off, setLocation calls are ignored, and every begin_session carries the empty location, so the server records no location at all, not even from the IP address.</li>
<li data-list-item-id="e9746f03e7c003891d2f32b9683a48ce9">When the settings contain <code>lt</code> true, location tracking is on, also when the app turned it off with disableLocation: the next begin_session lets the server work out the location from the IP address, and setLocation calls are accepted. Cleared values are not restored.</li>
<li data-list-item-id="e6dfba8dcd25d0d4540f45455a784f4cd">When the settings don't contain <code>lt</code>, the app's own choice applies: disableLocation turns location off, and setLocation with a value turns it back on. The app does not need to call setLocation to end an off state that came from the server.</li>
<li data-list-item-id="e756807154a232ccaeef147913a583068">Consent applies on top of the setting: without "location" consent, location stays off whatever the server sends.</li>
</ul><h3 id="h_01JC2J9JAAJ42RNRKSZXWGFHSH"><span class="wysiwyg-font-size-large">Networking and Params</span></h3><p>Four location parameters can be sent to the server:</p><pre class="language-plaintext"><code class="language-plaintext">country_code : country code, in the two-letter ISO 3166-1 alpha-2 standard, in uppercase
city         : city name
location     : latitude and longitude in decimal degrees, separated by a comma, e.g. "52.52001,13.40495"
ip_address   : IP address</code></pre><p>Location requests are sent to the <strong>"/i"</strong> endpoint, through the <strong>request queue</strong>.</p><p>Empty values are left out. The only empty parameter that is sent is the empty location (<code>location=</code>), which turns location off.</p><p>The server stores the country code as it is sent, and its IP lookups produce uppercase codes, so a lowercase "us" would show up as a different country than "US".</p><pre class="language-plaintext"><code class="language-plaintext"># begin_session with location
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'begin_session=1' \
  --data 'country_code=DE' \
  --data 'city=Berlin' \
  --data 'location=52.52001,13.40495' \
  --data 'ip_address=203.0.113.7'

# Separate location request (no IP address)
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'country_code=DE' \
  --data 'city=Berlin' \
  --data 'location=52.52001,13.40495'

# Location erase request
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'location='</code></pre><h3 id="h_01JBXS49HVS4NHYNS3ZYBVK0QH"><span class="wysiwyg-font-size-large">Storage</span></h3><p>Location values and the off state set by disableLocation are kept in memory only, never in persistent storage. The methods above describe how values are replaced and how config values wait for consent.</p><h3 id="h_01JBXVYT8VS83Y1XN8HBXHGNFG"><span class="wysiwyg-font-size-large">Consent</span></h3><p>The feature depends on the "location" consent. The "sessions" consent also affects it, because it decides whether begin_session requests are sent.</p><ul>
<li data-list-item-id="e8f0e43c56af6202a1f340c2a93460de8">
<strong>Consent given</strong> - stored values (for example from the config) become usable: they go with the next begin_session, or in a separate location request (see Sending Location). If the app turned location off with disableLocation, it stays off.</li>
<li data-list-item-id="ebd4fe88faa8d5d80c50f34821ee32497">
<strong>Consent removed</strong> - the SDK clears the stored values and sends a location erase request. Every following begin_session carries the empty location until consent is given again.</li>
</ul><h2 id="h_01HH0D7S3TEVYNXWE8S5C1NNXZ"><span class="wysiwyg-font-size-x-large">Test scenarios</span></h2><p>Some sample situations for handling location. Unless stated otherwise, all consents are given and sessions are tracked automatically.</p><p><strong>1) Dev Sets Location Sometime After Init</strong><br>init without location<br>begin_session (no location parameters; the server works out the location from the IP address)<br>setLocation(gps) (location request with gps)<br>end_session<br>begin_session (with location - gps)<br>end_session<br>begin_session (with location - gps)<br>end_session</p><p><strong>2) Dev Sets Location During Init and a Separate Call</strong><br>init with location (city, country)<br>begin_session (with location - city, country)<br>setLocation(gps) (location request with gps; city and country are cleared)<br>end_session<br>begin_session (with location - gps)<br>end_session</p><p><strong>3) Dev Sets Location Before the First begin_session</strong><br>init with location (city, country)<br>setLocation(gps, ipAddress) (no request, as begin_session is still to come)<br>begin_session (with location - gps, ipAddress)<br>setLocation(city, country, gps2) (location request with city, country, gps2)<br>end_session<br>begin_session (with location - city, country, gps2)<br>end_session</p><p><strong>4) No Sessions Consent</strong><br>init with location (city, country, ipAddress), only "location" consent given<br>end of init (location request with city, country; no IP address)<br>setLocation(gps) (location request with gps)</p><p><strong>5) Consent Given After Init</strong><br>init with location (city, country), consent required, no consent given yet<br>end of init (location erase request, as location is off and no begin_session will be sent)<br>"location" and "sessions" consent given<br>begin_session (with location - city, country)</p><p><strong>6) Dev Disables Location Before Consent</strong><br>init without location, consent required, no consent given yet<br>end of init (location erase request, as location is off and no begin_session will be sent)<br>disableLocation() (location erase request)<br>"location" and "sessions" consent given<br>begin_session (with location=, as location stays off)<br>setLocation(city, country) (location request with city, country)<br>end_session<br>begin_session (with location - city, country)<br>end_session</p><p><strong>7) Server Turns Location Tracking Off</strong><br>init with location (city, country)<br>begin_session (with location - city, country)<br>"Allow Location Tracking" turned off (location erase request; stored values cleared)<br>setLocation(gps) (ignored)<br>end_session<br>begin_session (with location=)<br>"Allow Location Tracking" turned on<br>end_session<br>begin_session (no location parameters; the server works out the location from the IP address)<br>end_session</p><p><strong>8) Server Turns Location Tracking On While the App Turned It Off</strong><br>init with disableLocation in the config<br>begin_session (with location=)<br>behavior settings with "Allow Location Tracking" on (<code>lt</code> true) arrive<br>end_session<br>begin_session (no location parameters; the server works out the location from the IP address)<br>behavior settings without <code>lt</code> arrive (the app's disableLocation applies again: location erase request)<br>end_session<br>begin_session (with location=)<br>end_session</p><h1 id="01H821RTQ5R9W3JXKNXAFAMQJT">Heatmaps</h1><div class="callout callout--info"><p>Heatmaps is a browser-only feature: browser SDKs implement it, app and server SDKs don't.</p></div><h2 id="h_01HEATMAPS_EXPOSED_METHODS">Exposed Methods</h2><p><strong>Config Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.heatmaps.enableClickTracking()
CountlyConfig.heatmaps.enableScrollTracking()
CountlyConfig.heatmaps.setHeatmapWhitelist(domains: List&lt;String&gt;)</code></pre><p><strong>Instance Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.trackClicks(parent?: Element)
CountlyInstance.trackScrolls(parent?: Element)</code></pre><h2 id="h_01HEATMAPS_IMPL_DETAILS">Implementation Details</h2><p>For config method <strong>enableClickTracking</strong> and instance method <strong>trackClicks</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.heatmaps.enableClickTracking()
CountlyInstance.trackClicks(parent?: Element)</code></pre><p><strong>Valid values:</strong> parent: the element whose clicks are tracked. Optional; the whole document when not given.</p><p><strong>Logic:</strong> Starts recording clicks for heatmaps, from init (config) or from the call on (instance).</p><ul>
<li data-list-item-id="e9d96c7975bccd1090c3f6a9153539325">Listens to clicks on the parent element, or on the whole document</li>
<li data-list-item-id="e4ce2a56079d532576c4c7639c04276b6">Records each click as a "[CLY]_action" internal event with type "click" (see Tracking Clicks)</li>
<li data-list-item-id="e2ebe7d51a4cc3922d747c49adc265d8a">After a recorded click, further clicks are ignored for 1 second, to limit traffic</li>
<li data-list-item-id="e514864d03ed72a26b72ef3f17485f542">A click is recorded only if "clicks" consent is given at that moment</li>
<li data-list-item-id="e026ffaefe996977f540ab78d1082d9cc">Calling it again for the same element does not add a second listener</li>
</ul><p>For config method <strong>enableScrollTracking</strong> and instance method <strong>trackScrolls</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.heatmaps.enableScrollTracking()
CountlyInstance.trackScrolls(parent?: Element)</code></pre><p><strong>Valid values:</strong> parent: the element whose scrolling is tracked. Optional; the window when not given.</p><p><strong>Logic:</strong> Starts recording how far down users scroll each page.</p><ul>
<li data-list-item-id="eea9bf3efd31109955826128eb54c9568">Keeps in memory the lowest point of the page the user has seen during the current view, updated on every scroll</li>
<li data-list-item-id="effda9629b54a4ceed431f3c81a0c9b7f">Records it once per view, as a "[CLY]_action" internal event with type "scroll" (see Tracking Scrolls), when the next view starts and when the page is left</li>
<li data-list-item-id="e65fbf6a51102aa3d933669d7189fa040">Starts again from the top of the page for every new view</li>
<li data-list-item-id="ef164010cd6bf2849ff5a6db96fd8f962">The event is recorded only if "scrolls" consent is given at that moment</li>
</ul><p>For config method <strong>setHeatmapWhitelist</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.heatmaps.setHeatmapWhitelist(domains: List&lt;String&gt;)</code></pre><p><strong>Valid values:</strong> List of dashboard addresses: scheme and host, with the port if there is one, for example "https://countly.example.com".</p><p><strong>Logic:</strong> Lists the Countly dashboard addresses that may load the heatmap overlay into the site (see Heatmap Overlay).</p><ul>
<li data-list-item-id="ed743b2c3cf90055160019f23d6311461">The server URL given to the SDK is always allowed</li>
<li data-list-item-id="e188b4199a886711b7f86cdbbf4c09a58">A trailing slash on an entry is ignored. Otherwise an address must match exactly</li>
<li data-list-item-id="e19434be7320ec39ae75b5188766e1c1e">Needed when the dashboard runs on a different address than the server URL the SDK sends its data to</li>
<li data-list-item-id="e2dd00eb28622135e08d22dbf1fcc6517">Prevents a crafted link from loading a script from another address into the site (XSS)</li>
</ul><h2 id="h_01HEATMAPS_GENERAL_INFO">General Information</h2><p>Heatmaps is a plugin for browser SDKs that can display the amalgamation of click and the scroll behavior of the users by attaching an overlay on the website that the Countly has integrated. Click and scroll behavior information is provided by the SDK and recorded as an event, internally, then sent into the event queue, <strong>if click or scroll tracking is enabled</strong>.</p><p>Automatic click and scroll tracking can be enabled during init or after init:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="language-plaintext"><code class="language-plaintext">Countly.q.push(['track_scrolls']);
Countly.q.push(['track_clicks']);</code></pre></div>
<div class="tab is-hidden"><pre class="language-plaintext"><code class="language-plaintext">Countly.track_scrolls();
Countly.track_clicks();</code></pre></div>
</div><p><strong>Heatmap Overlay:</strong> A user goes to the Heatmaps section of the dashboard and clicks a view from the list. The dashboard then opens the website in a new window and passes it a message in the window's name: <code>cly:</code> followed by a JSON object. The SDK reads it at init. It also accepts the same JSON after <code>#cly:</code> in the URL's hash. The JSON contains:</p><ul>
<li data-list-item-id="e4be616d444b127664ca14d85d848580f">
<code>app_key</code> - the app the heatmap belongs to. It must be the SDK's own app key.</li>
<li data-list-item-id="e495548792bbef7d7a666a8b02d672771">
<code>token</code> - a short-lived read token that the overlay uses to load the heatmap data.</li>
<li data-list-item-id="e943e3f304985962d038a3d4e82c149d4">
<code>purpose</code> - <code>"heatmap"</code>.</li>
<li data-list-item-id="e88c3b83615ec7477b235ac3f13f6d255">
<code>url</code> - the address of the dashboard that opened the window. The overlay script is loaded from there.</li>
<li data-list-item-id="e0f8c53d5c47db62db5a2fbcc473a3db4">
<code>period</code>, <code>currentMap</code> and <code>showHeatMap</code> - the dashboard's choices (the date range, and click or scroll map), read by the overlay itself.</li>
</ul><p>When the app key matches, the token and purpose are present, and <code>url</code> is allowed (see XSS Prevention), the SDK:</p><ol>
<li data-list-item-id="eacff81292141337abd2054e7aebad2a7">stores the token, for the overlay's data requests;</li>
<li data-list-item-id="e01f13877ad86395fa6a50e297f64842a">stops tracking for this visit, because a dashboard user looking at a heatmap is not real usage of the site;</li>
<li data-list-item-id="e9cf7bbe634b7ca88f125aa90d7077456">shows a loading indicator and loads the overlay script from <code>url</code> + <code>/views/heatmap.js</code>.</li>
</ol><p><strong>XSS Prevention:</strong> To prevent XSS attempts, the SDK should provide an option to the developer to give a list of trustable domains (a whitelist) for which the SDK would load the provided scripts from and would reject to load scripts from domains outside this list. By default the Countly server URL is included in this list. The list should be provided by the user during init, under the 'heatmap_whitelist' flag as an array of strings.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="language-plaintext"><code class="language-plaintext">Countly.app_key = "YOUR_APP_KEY";
Countly.url = "https://try.count.ly";
Countly.heatmap_whitelist = ["https://you.domain1.com", "https://you.domain2.com"];
</code></pre></div>
<div class="tab is-hidden"><pre class="language-plaintext"><code class="language-plaintext">Countly.init({
    app_key:"YOUR_APP_KEY",
    url: "https://try.count.ly",
    heatmap_whitelist: ["https://you.domain1.com", "https://you.domain2.com"]
});</code></pre></div>
</div><p><strong>What the Server Needs:</strong></p><ul>
<li data-list-item-id="e3c86e8188a46cb8123b747bca5923c73">The server reads heatmap data from Drill, so "Record view actions in Drill" must be on (it is by default).</li>
<li data-list-item-id="e6c78cbbf652e2464fa5868569d8c14b0">Scroll points are matched to a page by the event's <code>view</code>. Clicks are matched by the user's last recorded view, which is the name of the last view event. So click heatmaps also need view tracking, with the page path as the view name (the default in browsers), and the event's <code>view</code> must be that same path.</li>
<li data-list-item-id="e4b8121a9872c9965bc59a1dcfd4e682c">The event's <code>width</code> decides which screen size (resolution) a point is shown for.</li>
<li data-list-item-id="ea1b352379626f75a45aee02fd3ecc406">The server adds the platform to each event itself; the SDK does not send it.</li>
</ul><h2 id="01H821RTQ5AF7MR50N4HJJHRRF">Tracking Clicks</h2><p>A sample click event:</p><pre class="language-plaintext"><code class="language-plaintext">{
  "key":"[CLY]_action",
  "count":1,
  "segmentation":{
    "type":"click",
    "x":120,
    "y":2200,
    "width":1920,
    "height":5400,
    "view":"/pricing",
    "domain":"www.example.com"
  }
}</code></pre><ul>
<li data-list-item-id="e896c56c459a1bd9b6501cb5c3972a331">
<code>x</code>, <code>y</code> - where the click happened, measured from the top-left corner of the whole page, including the part scrolled out of sight, in CSS pixels.</li>
<li data-list-item-id="ee2035147e3ad515a44b5086c15581f71">
<code>width</code>, <code>height</code> - the size of the whole page, not of the window.</li>
<li data-list-item-id="e787eae86b1e0c566ed6d7c168c66cb82">
<code>view</code> - the page path, for example <code>/pricing</code>. The app may change how it is built (for single-page sites, for example), but it must be the same value the overlay asks for.</li>
<li data-list-item-id="e6ffcfde4f3863b9119119959bcc241df">
<code>domain</code> - the site's host name, sent while domain tracking is on (the default), so that sites on several domains can be told apart.</li>
</ul><h2 id="01H821RTQ5JNSJJKK1B8DX3WJ4">Tracking Scrolls</h2><p>A sample scroll event:</p><pre class="language-plaintext"><code class="language-plaintext">{
  "key":"[CLY]_action",
  "count":1,
  "segmentation":{
    "type":"scroll",
    "y":3100,
    "width":1920,
    "height":5400,
    "view":"/pricing",
    "domain":"www.example.com"
  }
}</code></pre><p><code>y</code> is the lowest point of the page the user has seen during the view: the largest scroll offset so far plus the height of the visible area. There is no <code>x</code> value. <code>width</code>, <code>height</code>, <code>view</code> and <code>domain</code> mean the same as for clicks.</p><p>To catch the moment the page is left, the SDK listens to the event that browsers fire reliably when a page is hidden or closed (<code>pagehide</code>). <code>beforeunload</code> alone is often not fired on phones.</p><h2 id="h_01HEATMAPS_NETWORKING">Networking and Params</h2><p>Heatmap data is sent as events through the standard event pipeline. Both click and scroll events use the internal event key <code>[CLY]_action</code> and are included in regular event requests to the <strong>"/i"</strong> endpoint. No separate heatmap-specific requests are made.</p><p>Their fields are shown under Tracking Clicks and Tracking Scrolls.</p><h2 id="h_01HEATMAPS_STORAGE">Storage</h2><p>Heatmap data is not stored persistently. Click events are recorded and added to the event queue immediately. The lowest point seen is held in memory per view, and added to the event queue on view change or when the page is left. The overlay's token is stored, so that the overlay's requests can use it.</p><h2 id="01H821RTQ5FPAQS3EGH55622S9">Consent</h2><p>Click tracking requires "clicks" consent. Scroll tracking requires "scrolls" consent. If consents are enabled, user actions should only be collected if the respective consent is provided, otherwise they should be ignored.</p><h1 id="01H821RTQ5EJN3V9GAP9FE6BK6">Remote Config</h1><p>A/B testing and Remote Config are different features, but their SDK-related integration is interlinked.</p><p>The SDK's core utility for Remote Config and A/B testing is fetching some values from the server. Only the server decides which values to serve.</p><h2 id="h_01JC374GVGQ2G5XGKDGATX3NE0">Remote Config</h2><div class="card-grid"><div class="card">
<div class="card-icon"><a href="https://support.countly.com/hc/en-us/articles/9895605514009" target="_blank" rel="noopener noreferrer"><em class="fa-solid fa-house-laptop"></em></a></div>
<p class="card-text"><a class="card-link" href="https://support.countly.com/hc/en-us/articles/9895605514009" target="_blank" rel="noopener noreferrer">Product Information</a></p>
</div></div><h3 id="h_01JC3775J4KWS2R6NXM2YN3GHY">Exposed Methods</h3><p><strong>Config Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.enableRemoteConfigAutomaticTriggers()
CountlyConfig.enableRemoteConfigValueCaching()
CountlyConfig.remoteConfigRegisterGlobalCallback(callback: RCDownloadCallback)</code></pre><p><strong>Instance Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.downloadOmittingKeys(keysToOmit: Array&lt;String&gt;, callback: RCDownloadCallback)
CountlyInstance.downloadSpecificKeys(keysToInclude: Array&lt;String&gt;, callback: RCDownloadCallback)
CountlyInstance.downloadAllKeys(callback: RCDownloadCallback)
Map&lt;String, RCData&gt; CountlyInstance.getValues()
RCData CountlyInstance.getValue(key: String)
CountlyInstance.registerDownloadCallback(callback: RCDownloadCallback)
CountlyInstance.removeDownloadCallback(callback: RCDownloadCallback)
CountlyInstance.clearAll()</code></pre><h3 id="h_01JC39FGVSK8R4RHW2XC71GRWF">Implementation Details</h3><p>For config method <strong>enableRemoteConfigAutomaticTriggers</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.enableRemoteConfigAutomaticTriggers()</code></pre><p><strong>Logic:</strong> Lets the SDK download all values (a full download) by itself, in these situations:</p><ul>
<li data-list-item-id="edb541426e8a24246c9744a9eab684d7f">At the end of init, unless the SDK is in offline mode</li>
<li data-list-item-id="ec1ae16ada00a4e091314fb7dd8d091d7">When "remote-config" consent is given after init</li>
<li data-list-item-id="e6a301fa1ba364acf15c0a054def7cc25">After a device ID change, with or without merge. After a change with merge, the download waits until the merge request has been sent (see General Information)</li>
<li data-list-item-id="e3b196aedf2e1b3b9a8d7bcdd13510890">When the SDK leaves offline mode</li>
<li data-list-item-id="ec308c0a4309fa963ac94f46dca8724cb">After a successful testingEnrollIntoVariant call</li>
</ul><p>Each of these downloads requires "remote-config" consent. The registered callbacks are notified, as for any download.</p><p>For config method <strong>enableRemoteConfigValueCaching</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.enableRemoteConfigValueCaching()</code></pre><p><strong>Logic:</strong> Keeps the previous values readable when they stop being the current user's.</p><ul>
<li data-list-item-id="e80f545891f1157e2095dbfc88fcb7f7b">Without caching, the stored values are deleted after a device ID change and after a successful testingEnrollIntoVariant call</li>
<li data-list-item-id="ee10a37e85067e8da8189b293cffadfe6">With caching, they are kept and marked as cached: their isCurrentUsersData is false, so the app can tell that they may belong to the previous user</li>
<li data-list-item-id="e55768a6e4f33ead0cd2f7474d7a3523f">The next full download replaces all stored values, cached ones included. A partial download replaces only the keys it returns</li>
</ul><p>For config method <strong>remoteConfigRegisterGlobalCallback</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.remoteConfigRegisterGlobalCallback(callback: RCDownloadCallback)</code></pre><p><strong>Logic:</strong> Registers a callback at init that is notified about every download, including the automatic ones.</p><ul>
<li data-list-item-id="e50977a6c06c26681ae4bc7b3d290854e">If any error is encountered while downloading, the error is returned</li>
<li data-list-item-id="e91682e8b108d280fd0f1c9933a914a91">On a successful download, downloaded values are returned</li>
</ul><p>The callback's signature is RCDownloadCallback. And its callback method is</p><pre class="language-plaintext"><code class="language-plaintext">RCDownloadCallback {
  void callback(RequestResult requestResult, String error, boolean fullValueUpdate, Map&lt;String, RCData&gt; downloadedValues)
}</code></pre><p><strong>Parameters</strong></p><ul>
<li data-list-item-id="ecb032af5ab044b26dae3e6f4a805108d">requestResult: Success; NetworkIssue when the server could not be reached; Error for everything else, including a download that could not start</li>
<li data-list-item-id="eef1196a1a1c974c3ecc428985a2e1821">error, error message. If it is null, it means there is no error</li>
<li data-list-item-id="e4eb3cada6293f0521334e18cbf3090ff">fullValueUpdate, "true" - all values updated, "false" - a subset of values updated</li>
<li data-list-item-id="ed9a01023dacceb724ffa5e83cccc2801">downloadedValues, the values this download returned (the delta), not the whole stored set</li>
</ul><ul><li data-list-item-id="ea77e705be091577e635cc57e72e775a0">RCData will be mentioned in the Storage section.</li></ul><p>For instance method <strong>downloadAllKeys</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.downloadAllKeys(callback: RCDownloadCallback)</code></pre><p><strong>Logic:</strong> Downloads all values (a full download).</p><ul>
<li data-list-item-id="e29d42088fb3d55272d16557b493688d0">The download does not start, and the callbacks (the given one and the registered ones) get Error with a message, when:<ul>
<li data-list-item-id="e3ee68eb0aa7f02b52adc7c60da155cc4">"remote-config" consent is not given</li>
<li data-list-item-id="e64cc51e631c5cc1dfd9e932a81e4789c">the device ID is not known yet</li>
<li data-list-item-id="ef736361e43912dcd889cbd3ee416b969">the SDK is in offline mode, or the request queue still holds requests with the offline placeholder ID</li>
<li data-list-item-id="e81651b66266e6d41bba68cf23ac41f93">the server's SDK Behavior Settings turned networking off</li>
</ul>
</li>
<li data-list-item-id="e9633856f122a1d1bbc0469c28d0814da">The request is sent right away, not through the request queue (see Networking and Params). When the server can't be reached, the callbacks get NetworkIssue</li>
<li data-list-item-id="ea99d9080f1286517985d3acf964cdcdd">On success, the downloaded set replaces all stored values, and every value is marked as current (isCurrentUsersData true). The callbacks get Success, with fullValueUpdate true and the downloaded values</li>
<li data-list-item-id="e763d72b211c70ef2839115be0775b424">If the device ID changed while the download was running, the answer is discarded and the callbacks get Error, because the values belong to the previous user</li>
</ul><p>For instance methods <strong>downloadSpecificKeys</strong> and <strong>downloadOmittingKeys</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.downloadSpecificKeys(keysToInclude: Array&lt;String&gt;, callback: RCDownloadCallback)
CountlyInstance.downloadOmittingKeys(keysToOmit: Array&lt;String&gt;, callback: RCDownloadCallback)</code></pre><p><strong>Logic:</strong> Partial downloads.</p><ul>
<li data-list-item-id="e2310ce81e8349249d25b6b8fcc98550a">downloadSpecificKeys asks only for the given keys. downloadOmittingKeys asks for all keys except the given ones</li>
<li data-list-item-id="ed107d8362dc420a62d1fa990f7a8a8a7">When no valid key is left, the call behaves like downloadAllKeys</li>
<li data-list-item-id="e85d2a95ad8b064cd95b871020c7bdef8">The same checks and callbacks as for downloadAllKeys apply, with fullValueUpdate false</li>
<li data-list-item-id="e0e385b03e62cb08009c33760320ff1ef">On success, only the returned keys are replaced. Other stored values, and requested keys that the server did not return, stay as they are</li>
</ul><p>For instance methods <strong>getValues</strong> and <strong>getValue</strong></p><pre class="language-plaintext"><code class="language-plaintext">Map&lt;String, RCData&gt; CountlyInstance.getValues()
RCData CountlyInstance.getValue(key: String)</code></pre><p><strong>Logic:</strong> Read the stored values. No request is made.</p><ul>
<li data-list-item-id="e30c3feeda1bf1ec26fcf94ab2796d5d0">getValues returns all stored values, cached ones included</li>
<li data-list-item-id="e1a5e2d0fe34303ecc0768d2cac012a1e">getValue returns the stored value of the key. When the key is not stored, it returns an RCData whose value is null (isCurrentUsersData true)</li>
<li data-list-item-id="e52c82824b44c43591d3b44edf840fc82">A value can be of any JSON type: string, number, boolean, object or array</li>
</ul><p>For instance method <strong>registerDownloadCallback</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.registerDownloadCallback(callback: RCDownloadCallback)</code></pre><p><strong>Logic:</strong> This will add the given callback to the internal callback list</p><p>For instance method <strong>removeDownloadCallback</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.removeDownloadCallback(callback: RCDownloadCallback)</code></pre><p><strong>Logic:</strong> This will remove given callback from the internal callback list</p><p>For instance method <strong>clearAll</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.clearAll()</code></pre><p><strong>Logic:</strong> Deletes all stored values, cached ones included. Caching is not considered.</p><h3 id="h_01RC_GENERAL_INFO">General Information</h3><p>Remote Config allows app developers to change the behavior and appearance of their applications at any time by creating or updating custom key-value pairs on the Countly Server. The SDK fetches these values and stores them locally for the developer to use.</p><p>A full download (downloadAllKeys and the automatic downloads) replaces all stored values; a partial download (downloadSpecificKeys, downloadOmittingKeys) replaces only the keys it returns, as the methods above describe. Remote config values are fetched via direct requests to the server (not through the request queue). This is because the developer typically needs the response immediately to configure the app's behavior.</p><p><strong>Device ID changes:</strong> after a device ID change, with or without merge, the stored values belong to the previous user. The SDK deletes them, or with value caching marks them as cached. With automatic triggers, a full download for the new ID follows. After a change with merge, that download waits until the merge request has been sent: any request for an ID the server has not seen yet creates that user, and the merge request would then merge two users instead of moving one.</p><p><strong>Offline mode:</strong> no download runs while the SDK is in offline mode, or while the request queue still holds requests with the offline placeholder ID, because the values would be for the wrong user.</p><h3 id="h_01JCD7PS7J57JCR69A9CDTY7F9">Networking and Params</h3><p>The remote config fetch request has these parameters:</p><pre class="language-plaintext"><code class="language-plaintext">method    : always "rc"
keys      : JSON array of the keys to fetch (downloadSpecificKeys)
omit_keys : JSON array of the keys to leave out (downloadOmittingKeys)
metrics   : the device metrics, added only if "metrics" consent is given
            (see Device Metrics)
oi        : "1" to also enroll the user in the A/B tests of the returned keys,
            only when enrollABonRCDownload is set (see A/B Testing)</code></pre><p>The <strong>method</strong> parameter is always sent. <strong>keys</strong> and <strong>omit_keys</strong> are optional, and a request carries at most one of them. The older <code>method=fetch_remote_config</code> request is not used, because the server always enrolls the user in A/B tests on it.</p><p>Remote config fetch requests are sent to the <strong>"/o/sdk"</strong> endpoint (NOT /i).</p><pre class="language-plaintext"><code class="language-plaintext"># Download specific keys
curl --request POST \
  --url 'https://YOUR_SERVER/o/sdk' \
  --data 'method=rc' \
  --data 'keys=["url", "limit"]' \
  --data 'metrics={...}'  # if metrics consent is given

# Download all keys
curl --request POST \
  --url 'https://YOUR_SERVER/o/sdk' \
  --data 'method=rc' \
  --data 'metrics={...}'  # if metrics consent is given</code></pre><p>The response is a JSON object of keys and their values. A value can be of any JSON type:</p><pre class="language-plaintext"><code class="language-plaintext">{
  "url": "https://example.com",
  "limit": 20,
  "colors": { "button": "#f77a22" }
}</code></pre><h3 id="h_01JCD7QBDDJ36X6TRZZNNEAB80">Storage</h3><p>Remote config values are stored persistently, in any key-value structure, for example this JSON:</p><pre class="language-plaintext"><code class="language-plaintext">{
  "key": {
    "v": "value",
    "c": 0
  }
}</code></pre><p><strong>c</strong> parameter indicates cache. When a remote config value is cached, c value must be 0. 1 means it is fresh, new value.</p><p>RCData object contains two fields:</p><pre class="language-plaintext"><code class="language-plaintext">value: any type
isCurrentUsersData: boolean</code></pre><p><strong>isCurrentUsersData</strong> is false for a cached value, which may belong to a previous user (see enableRemoteConfigValueCaching), and true for a value downloaded for the current user.</p><h3 id="h_01JCD7QN4C8JCD0GYHPF4XAXPM">Consent</h3><p>The feature depends on "remote-config" consent, and "metrics" consent decides whether the metrics are added to the fetch request (see Device Metrics).</p><ul>
<li data-list-item-id="ec9e5d72a52563b11a933e32b6cb62477">If consent is given after init, and automatic triggers are enabled, all values are downloaded.</li>
<li data-list-item-id="e8023c590ceccdb2a082ca43683728f73">If consent is revoked, the stored values stay as they are, but no new download runs.</li>
</ul><h2 id="h_01JCDT069MW1MNJDDRWGWZBRWT">A/B Testing</h2><p>Users can participate in A/B tests. The server assigns every user a variant of each running test, and every remote config download already returns the assigned variant's values. <strong>Enrolling</strong> is what makes a user count in the test's results. Enrolling is off by default, so that the results compare users who actually used the tested value: the app enrolls users when it uses the value (getValueAndEnroll, enrollIntoABTestsForKeys), or turns on enrolling with every download (enrollABonRCDownload).</p><div class="card-grid"><div class="card">
<div class="card-icon">
<a href="https://support.countly.com/hc/en-us/articles/4416496362393" target="_blank" rel="noopener noreferrer"><em class="fa-solid fa-flask"></em></a> <a href="https://support.countly.com/hc/en-us/articles/30510236105756" target="_blank" rel="noopener noreferrer"><em class="fa-solid fa-flask"></em></a>
</div>
<p class="card-text"><a class="card-link cv-until-26.01" href="https://support.countly.com/hc/en-us/articles/4416496362393" target="_blank" rel="noopener noreferrer">Product Documentation</a> <a class="card-link cv-since-27.0" href="https://support.countly.com/hc/en-us/articles/30510236105756" target="_blank" rel="noopener noreferrer">Product Documentation</a></p>
</div></div><h3 id="h_01JCDT069MHCV9J7DAJVES43TT">Exposed Methods</h3><p><strong>Config Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.enrollABonRCDownload()</code></pre><p><strong>Instance Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">Map&lt;String, RCData&gt; CountlyInstance.getAllValuesAndEnroll()
RCData CountlyInstance.getValueAndEnroll(key: String)
CountlyInstance.enrollIntoABTestsForKeys(keys: Array&lt;String&gt;)
CountlyInstance.exitABTestsForKeys(keys: Array&lt;String&gt;)
Map&lt;String, String[]&gt; CountlyInstance.testingGetAllVariants()
Map&lt;String, ExperimentInformation&gt; CountlyInstance.testingGetAllExperimentInfo()
String[] CountlyInstance.testingGetVariantsForKey(key: String)
CountlyInstance.testingDownloadVariantInformation(completionCallback: RCVariantCallback)
CountlyInstance.testingDownloadExperimentInformation(completionCallback: RCVariantCallback)
CountlyInstance.testingEnrollIntoVariant(keyName: String, variantName: String, completionCallback: RCVariantCallback)</code></pre><h3 id="h_01JCDT069ME05YAEQEE24S86TM">Implementation Details</h3><p>For config method <strong>enrollABonRCDownload</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.enrollABonRCDownload()</code></pre><p><strong>Logic:</strong> Off by default. When set, every remote config download also enrolls the user in the A/B tests of the keys it returns, by adding oi=1 to the fetch request.</p><ul>
<li data-list-item-id="eb7dd5eeb6e47d495b31fa3c67e5877f7">Without it, the SDK leaves oi out (or sends 0), and downloads enroll nobody</li>
<li data-list-item-id="e286f3bb7df1a5a524bed14a279789369">Meant for apps where everyone who downloads the values also sees the tested change. Otherwise the app enrolls users when they use a value, with getValueAndEnroll or enrollIntoABTestsForKeys</li>
</ul><p>For instance method <strong>getAllValuesAndEnroll</strong></p><pre class="language-plaintext"><code class="language-plaintext">Map&lt;String, RCData&gt; CountlyInstance.getAllValuesAndEnroll()</code></pre><p><strong>Logic:</strong> Returns all stored values, like getValues, and enrolls the user for all their keys with enrollIntoABTestsForKeys. When no value is stored, nothing is enrolled.</p><p>For instance method <strong>getValueAndEnroll</strong></p><pre class="language-plaintext"><code class="language-plaintext">RCData CountlyInstance.getValueAndEnroll(key: String)</code></pre><p><strong>Logic:</strong> Returns the stored value of the key, like getValue. If a value exists, it also enrolls the user for that key with enrollIntoABTestsForKeys.</p><p>For instance method <strong>enrollIntoABTestsForKeys</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.enrollIntoABTestsForKeys(keys: Array&lt;String&gt;)</code></pre><p><strong>Logic:</strong> Enrolls the user in the A/B tests of the given keys.</p><ul>
<li data-list-item-id="e9e37f0eb0d7d62200ddb9d4abead143e">Requires the "remote-config" consent</li>
<li data-list-item-id="e8c3b423c7e5c7895faea27ec502503a3">If no valid key is given, the call is omitted with a warning</li>
<li data-list-item-id="e0df21100ac08f1b780a7610a6071e9a8">Omitted when the SDK is in offline mode, the request queue still holds requests with the offline placeholder ID, or the device ID is not known</li>
<li data-list-item-id="e7636891152601db855953509bedcb575">The enroll request goes through the request queue (to "/o/sdk", see Networking and Params), so that it is not lost while the device is offline. No callback</li>
</ul><p>For instance method <strong>exitABTestsForKeys</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.exitABTestsForKeys(keys: Array&lt;String&gt;)</code></pre><p><strong>Logic:</strong> Removes the user from the A/B tests of the given keys.</p><ul>
<li data-list-item-id="e5c7ac77bce927124bebb7d3c7fd2358c">If keys are null or empty, the user is removed from all A/B tests</li>
<li data-list-item-id="e0669bdbf78c5db7dca31eb2b5f4f1135">The same consent, offline mode and device ID checks as for enrollIntoABTestsForKeys apply</li>
<li data-list-item-id="e40656e1f58ca233748bb8047ac03cbbd">The exit request goes through the request queue (to "/i"). No callback</li>
</ul><p>For instance method <strong>testingGetAllVariants</strong></p><pre class="language-plaintext"><code class="language-plaintext">Map&lt;String, String[]&gt; CountlyInstance.testingGetAllVariants()</code></pre><p><strong>Logic:</strong> Before using this function, variants must be downloaded. This function will return all variants.</p><p>For instance method <strong>testingGetAllExperimentInfo</strong></p><pre class="language-plaintext"><code class="language-plaintext">Map&lt;String, ExperimentInformation&gt; CountlyInstance.testingGetAllExperimentInfo()</code></pre><p><strong>Logic:</strong> Before using this function, experiment information must be downloaded. This function will return all experiment information.</p><p>ExperimentInformation will be mentioned in the Storage section.</p><p>For instance method <strong>testingGetVariantsForKey</strong></p><pre class="language-plaintext"><code class="language-plaintext">String[] CountlyInstance.testingGetVariantsForKey(key: String)</code></pre><p><strong>Logic:</strong> Before using this function, variants must be downloaded. This function will return the variants for the given key.</p><ul><li data-list-item-id="ea66f3d7f30b981f325d2c4a9c1a8b0aa">If no variants found for the specified key, null is returned.</li></ul><p>For instance method <strong>testingDownloadVariantInformation</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.testingDownloadVariantInformation(completionCallback: RCVariantCallback)</code></pre><p><strong>Logic:</strong> Downloads the variants of all running A/B tests.</p><ul>
<li data-list-item-id="e4826df6d1604cd469eb27f6b7e6fcd71">If the SDK is in offline mode, the request queue still holds requests with the offline placeholder ID, or the device ID is not known, the call is omitted and the callback gets Error</li>
<li data-list-item-id="e10324e07de3f0c2f30a240821ae8322f">The request is sent right away, not through the request queue. When the server can't be reached, the callback gets NetworkIssue</li>
<li data-list-item-id="eb83a825184fcbd34c468d0862fb7e989">On success, the downloaded variants replace all stored variants, and the callback gets Success</li>
</ul><p>The completionCallback's signature is RCVariantCallback. And its callback method is</p><pre class="language-plaintext"><code class="language-plaintext">RCVariantCallback {
  void callback(RequestResult requestResult, String error)
}</code></pre><p><strong>Parameters</strong></p><ul>
<li data-list-item-id="eb0662d474e6dc631c8af08c2b26cbae0">requestResult, one of the values Success, NetworkIssue, Error indicates result of the download</li>
<li data-list-item-id="ea94a89cd92772d8602d1dee27a44fb43">error, error message. If it is null, it means there is no error</li>
</ul><p>For instance method <strong>testingDownloadExperimentInformation</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.testingDownloadExperimentInformation(completionCallback: RCVariantCallback)</code></pre><p><strong>Logic:</strong> Downloads information about all running A/B tests (experiments), including the user's current variant in each.</p><ul>
<li data-list-item-id="e5fbf6cf5b3ed6cdb14026eb749ffef94">The same checks, request handling and callback results as for testingDownloadVariantInformation apply</li>
<li data-list-item-id="e5c4a3ad3b923dfa2124ad66c612b42a6">On success, the downloaded experiments replace all stored experiment information</li>
</ul><p>For instance method <strong>testingEnrollIntoVariant</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.testingEnrollIntoVariant(keyName: String, variantName: String, completionCallback: RCVariantCallback)</code></pre><p><strong>Logic:</strong> Puts the user into the given variant of the A/B test of the given key, for testing.</p><ul>
<li data-list-item-id="e572ae4ce2c156e50728c8a3803bd3514">The same checks as for testingDownloadVariantInformation apply</li>
<li data-list-item-id="e620682bb53260f7177087509ea2723c5">The request is sent right away, not through the request queue</li>
<li data-list-item-id="ed53167fcf6dc73a5eb11bb4497ade3ef">The enrollment succeeded when the server answers {"result": "Success"}. Any other answer gives the callback Error</li>
<li data-list-item-id="e5cc1dac800a738a50cec7fb2d260470e">On success, the stored remote config values no longer match the user's variant: they are deleted, or marked as cached with value caching. With automatic triggers, all values are downloaded again. The callback gets Success</li>
</ul><h3 id="h_01JCDT069M3VGXFQTBBR9XDPR0">Networking and Params</h3><p>If the configuration enrollABonRCDownload is set, the SDK adds a parameter to the remote config fetch request: <code>oi=1</code></p><pre class="language-plaintext"><code class="language-plaintext"># a remote config fetch request that also enrolls the user
curl --request POST \
  --url 'https://YOUR_SERVER/o/sdk' \
  --data 'method=rc' \
  --data ...other remote config fetch request params if any \
  --data 'oi=1'</code></pre><p>Enrolling in the A/B tests of some keys, sent through the request queue to <strong>"/o/sdk"</strong>:</p><pre class="language-plaintext"><code class="language-plaintext"># an enroll request
curl --request POST \
  --url 'https://YOUR_SERVER/o/sdk' \
  --data 'method=ab' \
  --data 'keys=["key1", "key2"]'</code></pre><p>Exiting the A/B tests of some keys, sent through the request queue to <strong>"/i"</strong>. Without <code>keys</code>, the user leaves all tests:</p><pre class="language-plaintext"><code class="language-plaintext"># an exit request
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'method=ab_opt_out' \
  --data 'keys=["key1"]'</code></pre><p>Here is a request that fetches all variants, sent directly to <strong>"/o/sdk"</strong>. It has no parameter other than method:</p><pre class="language-plaintext"><code class="language-plaintext"># a variants fetch request
curl --request POST \
  --url 'https://YOUR_SERVER/o/sdk' \
  --data 'method=ab_fetch_variants'</code></pre><p>And the response would look like this:</p><pre class="language-plaintext"><code class="language-plaintext">{
  "key1": [
    {
      "name": "variant1",
      "value": "value1"
    },
    {
      "name": "variant2",
      "value": "value2"
    }
  ],
  "key2": [
    {
      "name": "variant1",
      "value": "value1"
    }
  ]
}</code></pre><p>Here is a request that fetches all experiment information, sent directly to <strong>"/o/sdk"</strong>. It has no parameter other than method:</p><pre class="language-plaintext"><code class="language-plaintext"># an experiment information fetch request
curl --request POST \
  --url 'https://YOUR_SERVER/o/sdk' \
  --data 'method=ab_fetch_experiments'</code></pre><p>And the response would look like this, this will return a json array:</p><pre class="language-plaintext"><code class="language-plaintext">[
  {
    "id": "experiment_id_1",
    "name": "Experiment Name 1",
    "description": "Description for Experiment 1",
    "currentVariant": "variant_A",
    "variants": {
      "variant_A": {
        "property_key_1": "property_value_1",
        "property_key_2": "property_value_2"
      },
      "variant_B": {
        "property_key_1": "property_value_3",
        "property_key_2": "property_value_4"
      }
    }
  },
  {
    "id": "experiment_id_2",
    "name": "Experiment Name 2",
    "description": "Description for Experiment 2",
    "currentVariant": "variant_B",
    "variants": {
      "variant_A": {
        "property_key_1": "property_value_5",
        "property_key_2": "property_value_6"
      },
      "variant_B": {
        "property_key_1": "property_value_7",
        "property_key_2": "property_value_8"
      }
    }
  }
]</code></pre><p>Here is a request that enrolls the user into a variant, sent directly to <strong>"/i"</strong>:</p><pre class="language-plaintext"><code class="language-plaintext"># an enrolling into a variant request
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'method=ab_enroll_variant' \
  --data 'key=keyName' \
  --data 'variant=variantName'</code></pre><p>A successful enrollment is answered with:</p><pre class="language-plaintext"><code class="language-plaintext">{
  "result": "Success"
}</code></pre><h3 id="h_01JCDT069MRV9XMBV28T1W74H8">Storage</h3><p>AB Testing is not stored persistently. Variants and experiment information are stored in memory in a key-value pair structure like Map.</p><p>Variants are stored in a string and string array structured map where key is remote config key name and value is variants name that is specified for that remote config key.</p><pre class="language-plaintext"><code class="language-plaintext">// Key-value structure
key1: [variant1, variant2]
key2: [variant3, variant4]</code></pre><p>Experiment information is stored in a string and ExperimentInformation structured map where key is experiment id and value is ExperimentInformation structure:</p><pre class="language-plaintext"><code class="language-plaintext">ExperimentInformation:
  experimentID: id of the experiment, string
  experimentName: name of the experiment, string
  experimentDescription: description of the experiment, string
  currentVariant: the user's variant in that experiment, string (null when the
    user is not enrolled)
  variants: the experiment's variants, keyed by variant name. Each one maps the
    remote config keys that the variant sets to their values</code></pre><h3 id="h_01JCDT069M1ZTGCJP0WRJA6KHR">Consent</h3><p>The feature depends on "remote-config" consent.</p><p>If consent is revoked, in memory values are not cleared.</p><h1 id="01H821RTQ689TVKC3WBTZ610X7">User Feedback</h1><p>The User Feedback feature provides three feedback widget types, NPS (Net Promoter Score), Survey, and Rating. Widgets are created on the Countly Dashboard and presented to users via WebView or custom UI.</p><p>"Rating" is used in two senses in this guide. The <strong>Rating feedback widget</strong> described in this section is one of the three widget types; it needs the "feedback" consent. The <strong>legacy rating widget</strong> APIs (recordRatingWidgetWithID, presentRatingWidgetWithID) and the native star rating dialog are older APIs, documented under the Star Rating section in Legacy Features; they need the "star-rating" consent. Both record <code>[CLY]_star_rating</code> events.</p><h2 id="h_01USERFEEDBACK_EXPOSED_METHODS">Exposed Methods</h2><p><strong>Instance Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.getAvailableFeedbackWidgets(callback: RetrieveFeedbackWidgets)
CountlyInstance.presentFeedbackWidget(widgetInfo: CountlyFeedbackWidget, callback: FeedbackCallback)
CountlyInstance.getFeedbackWidgetData(widgetInfo: CountlyFeedbackWidget, callback: RetrieveFeedbackWidgetData)
CountlyInstance.reportFeedbackWidgetManually(widgetInfo: CountlyFeedbackWidget, widgetData: JSONObject, widgetResult: Map&lt;String, Object&gt;)
CountlyInstance.presentNPS()
CountlyInstance.presentNPS(nameIDorTag: String)
CountlyInstance.presentNPS(nameIDorTag: String, callback: FeedbackCallback)
CountlyInstance.presentSurvey()
CountlyInstance.presentSurvey(nameIDorTag: String)
CountlyInstance.presentSurvey(nameIDorTag: String, callback: FeedbackCallback)
CountlyInstance.presentRating()
CountlyInstance.presentRating(nameIDorTag: String)
CountlyInstance.presentRating(nameIDorTag: String, callback: FeedbackCallback)</code></pre><h2 id="h_01USERFEEDBACK_IMPL_DETAILS">Implementation Details</h2><p>For instance method <strong>getAvailableFeedbackWidgets</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.getAvailableFeedbackWidgets(callback: RetrieveFeedbackWidgets)</code></pre><p><strong>Logic:</strong> Sends an immediate (non-queued) request to /o/sdk, with method=feedback and the base request parameters in the body. The server answers with the widgets this user may see now (see General Information). Parses the JSON response "result" array into a list of CountlyFeedbackWidget objects. Each object maps: _id → widgetId, type → type, name → name, tg → tags[], wv → widgetVersion. widgetVersion is null when "wv" is missing or null. Entries without an ID, or with a type other than nps, survey or rating, are dropped with a log. Returns the list and null error on success, or empty list and error string on failure. The callback is called in every case.</p><p>For instance method <strong>presentFeedbackWidget</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.presentFeedbackWidget(widgetInfo: CountlyFeedbackWidget, callback: FeedbackCallback)</code></pre><p><strong>Preconditions</strong></p><ul><li data-list-item-id="eaa01e6cd134f4b8072f81e07d0f0a39e">The app has not turned off the SDK's web views (disableWebView, see Init Configuration); otherwise the widget is not shown, and onFinished gets an error.</li></ul><p><strong>Logic:</strong> Constructs a WebView URL using the widget type, ID, and SDK params (see Constructing WebView URL). For widgets WITHOUT wv (widget version):</p><ul><li data-list-item-id="e44c29cc048017d2df67dd22dd3b0463e">Display in a legacy dialog with a native close button provided by the SDK.</li></ul><p>For widgets WITH wv:</p><ul>
<li data-list-item-id="e137f5b7d27b6a24f018226000980dd9e">Display in a fullscreen/transparent overlay where the webview handles its own close button.</li>
<li data-list-item-id="ec0f40babeaf5fff92bad491d7184d549">Not shown while content from the content zone is on screen; onFinished gets an error instead.</li>
</ul><p>The WebView starts invisible; once the page loads, it becomes visible and interactive (see Page Load Handling). The widget page records the user's answers itself. The SDK records only the "closed" event (see Report widget result), when the user closes the widget with the SDK's close button or the page's own close button, and only if the widget was shown: a widget that failed to load was not closed by the user, and a "closed" event can hide a widget from that user for good. Callback:</p><ul>
<li data-list-item-id="e3355c8e89d549f23cd22c1965c8157a6">onFinished(null) once the widget is shown; onFinished(error) if it could not be shown</li>
<li data-list-item-id="ea3f1eb7e9c7616e3076c543fb848fdcf">onClosed() when the widget is closed</li>
</ul><p>For instance method <strong>getFeedbackWidgetData</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.getFeedbackWidgetData(widgetInfo: CountlyFeedbackWidget, callback: RetrieveFeedbackWidgetData)</code></pre><p><strong>Logic:</strong> Sends an immediate (non-queued) POST request to /o/surveys/{type}/widget, with the base request parameters (see SDK Storage and Requests) and widget_id, shown=1, app_version and platform in the body, like every other request. The "shown=1" parameter causes the server to count this as a widget impression, so the app calls it only when it is about to show the widget in its own UI. Parses the response and returns it as a JSON object via the callback. Returns null data and error string on failure.</p><p>For instance method <strong>reportFeedbackWidgetManually</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.reportFeedbackWidgetManually(widgetInfo: CountlyFeedbackWidget, widgetData: JSONObject, widgetResult: Map&lt;String, Object&gt;)</code></pre><p><strong>Logic:</strong> If widgetResult is null:</p><ul><li data-list-item-id="e0839af1eb7cf66cee4a84ffb01a7cc3f">Record a "closed" event: add "closed":"1" to the segmentation.</li></ul><p>If widgetResult is not null:</p><ul><li data-list-item-id="ebe0104cc4e6c484d419bc379b8335952">Merge the contents of widgetResult into the event segmentation. Entries with a null or empty key, or a null value, are dropped with a warning.</li></ul><p>Event key is determined by widget type:</p><ul>
<li data-list-item-id="e45a5cfc61a702ad7017cfac3d7e1a371">NPS: "[CLY]_nps"</li>
<li data-list-item-id="e82c9cb043a3397b4ab86727e1200da9c">Survey: "[CLY]_survey"</li>
<li data-list-item-id="e8d79ab005297c16e4782f7d58862b22b">Rating: "[CLY]_star_rating"</li>
</ul><p>Base segmentation always includes: platform, app_version, widget_id.</p><p><strong>Validation</strong></p><ul>
<li data-list-item-id="e092bf0baae5261e90923e64047321d44">NPS: "rating" is required, and must be a whole number from 0 to 10.</li>
<li data-list-item-id="e4c380ff3404c6ca43980e78115979b91">Rating: "rating" is required, and must be a whole number from 1 to 5.</li>
<li data-list-item-id="ea8ab3b438ef385293bab683cc3620414">A result with a missing rating, a rating that is not a whole number, or a rating out of range is not recorded; the SDK logs a warning.</li>
<li data-list-item-id="eb50ab240a215ba54394e32c617519217">String values are truncated to the maxValueSize limit.</li>
<li data-list-item-id="e061f3761dd422c8385ce6284f9eb1121">If widgetData is given and its ID or type does not match widgetInfo, a warning is logged.</li>
</ul><p><strong>Post-record</strong></p><ul>
<li data-list-item-id="ed2500126274408bac7a71b186afafd2f">After adding the event to the event queue, force-flush the queue immediately (combine into a request even if the event count is under the threshold).</li>
<li data-list-item-id="e90d6f96b22b2168b54556529429c7f5b">This ensures the widget result reaches the server promptly, so that the server stops offering the widget to this user.</li>
</ul><p>For more information about manual feedback reporting, see the documentation below:</p><div class="card-grid"><div class="card">
<div class="card-icon"><a href="https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts#h_01HABT18WTFWFNKVPJJ6G6DEM4" target="_blank" rel="noopener noreferrer"><em class="fa-solid fa-feed"></em></a></div>
<p class="card-text"><a class="card-link" href="https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts#h_01HABT18WTFWFNKVPJJ6G6DEM4" target="_blank" rel="noopener noreferrer">Manual Feedbacks</a></p>
</div></div><p>For instance method <strong>presentNPS / presentSurvey / presentRating</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.presentNPS()
CountlyInstance.presentNPS(nameIDorTag: String)
CountlyInstance.presentNPS(nameIDorTag: String, callback: FeedbackCallback)
// presentSurvey and presentRating follow the same overload pattern.</code></pre><p><strong>Logic</strong></p><ol>
<li data-list-item-id="ee0439ffb13820ea340793ee9a3bb3c36">Calls getAvailableFeedbackWidgets to fetch the current widget list.</li>
<li data-list-item-id="efa58125ce7eaa1e2fa1bfa714d0fad78">Filters the list by the target type (nps, survey, or rating).</li>
<li data-list-item-id="e8ffb798a6d5a29d4bc71dfb98d24ca57">If nameIDorTag is provided and non-empty:<ul><li data-list-item-id="e67daa7bf37a396a337ee2a6fb68a4a13">A widget whose ID matches wins, then a widget whose name matches, then the first widget that has it as a tag.</li></ul>
</li>
<li data-list-item-id="e61215a6f5df4f5e65d3e6866a48ab86f">If nameIDorTag is empty or not provided:<ul><li data-list-item-id="eef3df8ef0addcf07248fdfe7d0e3a63b">Selects the first widget of the matching type.</li></ul>
</li>
<li data-list-item-id="ea96b34124e1c2faf5878bbe5b34e934f">Calls presentFeedbackWidget with the matched widget and the provided callback.</li>
<li data-list-item-id="ed70c750144f50ba00c7092e52670c4b7">If the list can't be fetched, or no widget matches, nothing is shown and onFinished gets an error message. A given nameIDorTag that matches nothing never falls back to another widget.</li>
</ol><h2 id="h_01USERFEEDBACK_GENERAL_INFO">General Information</h2><p>Three feedback widget types are supported:</p><ul>
<li data-list-item-id="ea65c3d860c49dce9c861b77eb0aa37b5">
<strong>NPS (Net Promoter Score):</strong> A 0-to-10 scale question with optional follow-up.</li>
<li data-list-item-id="ecc4bcd0bddf3f6f55259bedc55b12e1a">
<strong>Survey:</strong> A multi-question form supporting various answer formats (multiple-choice, textbox, rating scales).</li>
<li data-list-item-id="e774260e2224f020a4b59a704b30683a6">
<strong>Rating:</strong> A 1-to-5 star rating with optional comment and email fields.</li>
</ul><p>The widget list is made for the current user. The server leaves out widgets whose targeting (cohort) does not include the user, and widgets the user has already answered, or closed if the widget is shown until closed. That is why the SDK sends the "closed" event and manual results right away.</p><p>Callback interfaces used throughout this feature:</p><ul>
<li data-list-item-id="e143a98f2567511a8f4a38084d022a91f">
<strong>RetrieveFeedbackWidgets</strong> — returns a list of CountlyFeedbackWidget objects and an error string.</li>
<li data-list-item-id="e37bb897b491b7e9be7f192e9f56dec7b">
<strong>RetrieveFeedbackWidgetData</strong> — returns a JSON object containing widget data and an error string.</li>
<li data-list-item-id="e00f06579daf86d7a8de86c06b9944e3c">
<strong>FeedbackCallback</strong> — provides onFinished(String error) and onClosed() (see presentFeedbackWidget).</li>
</ul><p>Feedback widgets can be used through three methods:</p><ul>
<li data-list-item-id="eacc8f1237a329657860d4b7afcbfccd2">
<strong>Automatic (server-rendered WebView):</strong> The SDK constructs a URL and displays the widget in a WebView. The server renders the widget UI, and the widget page sends the user's answers to the server itself.</li>
<li data-list-item-id="ed6b0004c94f637c6bb9b1f085b78a395">
<strong>Manual (custom UI + reportManually):</strong> The developer builds a custom UI using widget data and reports results via reportFeedbackWidgetManually.</li>
<li data-list-item-id="ef2e87a564ffc588dc139b076cb6efeca">
<strong>Custom WebView URL:</strong> The SDK constructs the widget URL, and the developer displays it in their own WebView.</li>
</ul><p>All feedback widget operations are blocked in offline mode: getting the widget list or the widget data gives the callback an error (with an empty list or no data), presenting a widget shows nothing and its callback gets an error, and a manual report is ignored with a warning.</p><p><strong>Browser SDKs:</strong> the widget is shown in an iframe inside the page instead of a native web view:</p><ul>
<li data-list-item-id="eb8583dbbff17c6523ad0d466330afedf">Where and when it appears follows the widget's settings from the list: its position, and for surveys the show policy (after page load, after a delay, when the visitor is about to leave, or after scrolling halfway down). A rating widget can also show a sticker on the page that opens it.</li>
<li data-list-item-id="e1dea42430533628c0cdf13bd0b2b7877">The widget page and the SDK talk through <code>postMessage</code> instead of intercepted URLs. The page sends <code>close</code> and <code>resize_me</code> messages, as content does (see Content Zone). The SDK passes the page's origin in the widget URL (<code>origin</code>) so that the widget knows where to send them, and accepts messages only from the widget's own iframe.</li>
<li data-list-item-id="ef07dd57dc44bef61d5e36a8e73ce3612">The SDK adds the visitor's window size to the <code>custom</code> parameter (<code>width</code>, <code>height</code>).</li>
</ul><h2 id="h_01USERFEEDBACK_WEBVIEW_PROTOCOL">WebView Communication Protocol</h2><p>When displaying feedback widgets via a WebView, the SDK and the widget page communicate through a URL interception mechanism. The widget page triggers navigation to special URLs that the SDK intercepts via the WebView client’s URL loading callback.</p><p>The base communication URL is:</p><pre class="language-plaintext"><code class="language-plaintext">https://countly_action_event</code></pre><p>All communication URLs from the widget start with this base. The SDK should intercept any URL starting with this prefix, URL-decode it, parse the query parameters, and handle the appropriate action. There are two main command types:</p><h4 id="h_01KJW68WFYGHF950F065PJCQ8B">1. Widget Command (close)</h4><p>Used when the widget’s own close button is pressed (for versioned widgets with <code>xb=1</code>).</p><pre class="language-plaintext"><code class="language-plaintext">https://countly_action_event/?cly_widget_command=1&amp;close=1</code></pre><p>When this URL is intercepted, the SDK should:</p><ul>
<li data-list-item-id="e7470f6b361249bd3b776078801be830e">Close/dismiss the WebView</li>
<li data-list-item-id="eb28c0492d91b991a9e6d11a49af9210e">Record a cancel event for the widget (event key <code>[CLY]_nps</code>, <code>[CLY]_survey</code>, or <code>[CLY]_star_rating</code> depending on widget type, with <code>"closed":"1"</code> in segmentation), and send it right away</li>
<li data-list-item-id="ebdeeb9e527e5004d4ff92b84e7f29a51">Notify the developer callback (<code>onClosed</code>)</li>
</ul><h4 id="h_01KJW68WFYJYQ739R2HYH6P9X9">2. Action Event Commands</h4><p>Used for link navigation.</p><pre class="language-plaintext"><code class="language-plaintext">https://countly_action_event/?cly_x_action_event=1&amp;action=[ACTION_TYPE]&amp;...&amp;close=1</code></pre><p>The <code>action</code> parameter determines the action type. The <code>close=1</code> parameter, when present, indicates the WebView should be dismissed after handling the action.</p><p><strong>action=link</strong> - Open external URL</p><pre class="language-plaintext"><code class="language-plaintext">https://countly_action_event/?cly_x_action_event=1&amp;action=link&amp;link=[URL]</code></pre><p>The SDK opens the provided URL with the same link rules as content (see Content Zone): the app's URL handler gets it first, links with dangerous schemes are never opened, and if the app set allowed schemes, only those are opened. Otherwise the URL opens in the system browser / default handler.</p><h4 id="h_01KJW68WFYJ2262PYAEJQ16TQ9">3. External Link Interception</h4><p>In addition to the action=link command above, there is a separate mechanism for external links. Any URL that the WebView tries to navigate to that ends with the query parameter <code>cly_x_int=1</code> should be intercepted and opened in the system browser application instead of loading within the WebView. This applies to any URL regardless of whether it starts with the communication base URL. For example:</p><pre class="language-plaintext"><code class="language-plaintext">https://example.com/some-page?cly_x_int=1</code></pre><p>When the SDK detects a URL ending with <code>cly_x_int=1</code> in the WebView’s URL loading callback, it opens the full URL outside the WebView, following the same link rules, and prevents the WebView from navigating to it.</p><h4 id="h_01KJW68WFYGS82GFP6E65C8DNN">4. Page Load Handling</h4><p>The WebView should start as invisible and non-interactive (not touchable, not focusable). After the page is fully loaded (check <code>document.readyState === ‘complete’</code> or listen for window load event), the SDK should:</p><ul><li data-list-item-id="ee869c646043b26840cd3b671b7d7b26a">Make the WebView visible and interactive, in the dialog or the full-screen overlay that presentFeedbackWidget describes</li></ul><p>If page loading takes 60 seconds or more, it should be treated as a failure and the WebView should be closed. Critical resource loading errors (js, css, png, jpg, jpeg, webp) or SSL errors should also trigger a failure close. A failure close calls onFinished with an error, and records no "closed" event.</p><p>Once the widget is shown, there is no time limit: the user may take as long as needed to answer.</p><h2 id="h_01USERFEEDBACK_WEBVIEW_URL">Constructing WebView URL</h2><p>Constructing a WebView URL requires a CountlyFeedbackWidget object. Using the widget type and ID, the URL is constructed as follows:</p><pre class="language-plaintext"><code class="language-plaintext">// for NPS
/feedback/nps?widget_id=[widgetID]&amp;device_id=[deviceID]&amp;app_key=[appKey]&amp;sdk_version=[sdkVersion]&amp;sdk_name=[sdkName]&amp;app_version=[appVersion]&amp;platform=[platform]&amp;custom=[customJSON]

// for Survey
/feedback/survey?widget_id=[widgetID]&amp;device_id=[deviceID]&amp;app_key=[appKey]&amp;sdk_version=[sdkVersion]&amp;sdk_name=[sdkName]&amp;app_version=[appVersion]&amp;platform=[platform]&amp;custom=[customJSON]

// for Rating
/feedback/rating?widget_id=[widgetID]&amp;device_id=[deviceID]&amp;app_key=[appKey]&amp;sdk_version=[sdkVersion]&amp;sdk_name=[sdkName]&amp;app_version=[appVersion]&amp;platform=[platform]&amp;custom=[customJSON]</code></pre><p>All of these parameters are required. The widget page sends the user's answers with them, so a missing <code>app_version</code> or <code>platform</code> files the answers under a wrong or unknown version or platform.</p><p>The SDK also adds <code>th</code> with the device's appearance (light or dark mode), so that the widget page can match it.</p><p>The custom parameter is a JSON object that controls widget behavior. It always contains <code>{"tc":1}</code> to indicate support for terms and conditions. For widgets that have a <code>wv</code> (widget version) value, the following additional flags are added:</p><ul>
<li data-list-item-id="ed2cc7702384579f80608d1e13558636b">
<code>xb</code> — set to 1. Indicates the webview handles its own close button, communicated back via the WebView Communication Protocol.</li>
<li data-list-item-id="e80b94165bc9ea1eeaad0f0f73ce1fd8c">
<code>rw</code> — set to 1. Indicates the webview will utilize fullscreen mode.</li>
</ul><p>If the app set global content segmentation (see Content Zone), the SDK adds it to the custom parameter as <code>sg</code>, so that the widget page includes it in the answers it records. The SDK also adds it to the "closed" event and manual results it records itself.</p><pre class="language-plaintext"><code class="language-plaintext">For a widget without a version: {"tc":1}
For a widget with a version: {"tc":1, "xb":1, "rw": 1}
With global content segmentation: {"tc":1, "xb":1, "rw": 1, "sg": {"campaign": "spring"}}</code></pre><p>Even if parameter tamper protection is enabled, this URL does not use the checksum param. The widget page sends the answers to endpoints that do not check it.</p><h2 id="h_01USERFEEDBACK_CONSENT">Consent</h2><p>Feedback widget operations, the Rating feedback widget included, require "feedback" consent.</p><p>When "feedback" consent is removed while a widget is on screen, the SDK closes the widget right away. It records no "closed" event, because the consent is gone, and calls <code>onClosed()</code>, so that the app is not left waiting. The same happens when a device ID change without merge removes the consent (see User Consent).</p><p>The legacy rating widget APIs and the native star rating dialog require "star-rating" consent (see the Star Rating section under Legacy Features).</p><h2 id="h_01USERFEEDBACK_NETWORKING">Networking and Params</h2><p><strong>1. Fetch widget list</strong></p><p>Immediate request (not queued). Returns the list of available feedback widgets for the current device ID.</p><pre class="language-plaintext"><code class="language-plaintext">curl --request POST \
  --url 'https://YOUR_SERVER/o/sdk' \
  --data 'method=feedback'</code></pre><p>The response:</p><pre class="language-plaintext"><code class="language-plaintext">{
  "result": [
    { "_id": "614871419f030e44be07d82f", "type": "nps", "name": "Checkout NPS", "tg": ["checkout"], "wv": "1" },
    { "_id": "600e9e0b563e89201631633e", "type": "survey", "name": "Onboarding", "tg": [], "wv": null }
  ]
}</code></pre><p><strong>2. Fetch widget data</strong></p><p>Immediate POST request (not queued). The shown=1 parameter causes the server to count this as a widget impression.</p><pre class="language-plaintext"><code class="language-plaintext"># type is one of: nps, survey, rating
curl --request POST \
  --url 'https://YOUR_SERVER/o/surveys/{type}/widget' \
  --data 'widget_id=WIDGET_ID' \
  --data 'shown=1' \
  --data 'app_version=APP_VERSION' \
  --data 'platform=PLATFORM'</code></pre><p><strong>3. Widget WebView URL</strong></p><p>Not a network request per se — this URL is loaded in a WebView to display the widget.</p><pre class="language-plaintext"><code class="language-plaintext">https://YOUR_SERVER/feedback/{nps|survey|rating}?widget_id=WIDGET_ID&amp;device_id=DEVICE_ID&amp;app_key=APP_KEY&amp;sdk_version=SDK_VERSION&amp;sdk_name=SDK_NAME&amp;app_version=APP_VERSION&amp;platform=PLATFORM&amp;custom={"tc":1}&amp;th=dark</code></pre><p><strong>4. Report widget result</strong></p><p>Reported as an event via the standard /i endpoint. The event key depends on the widget type: [CLY]_nps, [CLY]_survey, or [CLY]_star_rating. The event is force-flushed from the queue immediately. <code>rating</code> is sent as a number, because the server adds NPS ratings into the score totals.</p><pre class="language-plaintext"><code class="language-plaintext">curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data-urlencode 'events=[{"key":"[CLY]_nps","count":1,"segmentation":{"widget_id":"WID","platform":"PLATFORM","app_version":"VERSION","rating":8,"comment":"Great"}}]'</code></pre><h2 id="h_01USERFEEDBACK_STORAGE">Storage</h2><p>Feedback widget lists and data are NOT cached. They are fetched fresh from the server every time getAvailableFeedbackWidgets or getFeedbackWidgetData is called. There is no persistent storage for feedback widget state.</p><p>Legacy star rating preferences are persisted separately (see the Star Rating section under Legacy Features).</p><h1 id="01H821RTQ6JDWE5B09F33H03WY">User Profiles</h1><h2 id="h_01USERPROFILE_EXPOSED_METHODS">Exposed Methods</h2><p><strong>Instance Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.setProperty(key: String, value: Object)
CountlyInstance.setProperties(data: Map&lt;String, Object&gt;)
CountlyInstance.increment(key: String)
CountlyInstance.incrementBy(key: String, value: Number)
CountlyInstance.multiply(key: String, value: Number)
CountlyInstance.saveMax(key: String, value: Number)
CountlyInstance.saveMin(key: String, value: Number)
CountlyInstance.setOnce(key: String, value: String)
CountlyInstance.push(key: String, value: String)
CountlyInstance.pushUnique(key: String, value: String)
CountlyInstance.pull(key: String, value: String)
CountlyInstance.save()
CountlyInstance.clear()</code></pre><h2 id="h_01USERPROFILE_GENERAL_INFO">General Information</h2><p>User Profiles allows attaching identity and behavioral data to a device ID. Both predefined standard fields and arbitrary custom properties are supported. All changes are batched in memory and sent to the server explicitly via save(), or automatically (see save).</p><p>All fields are optional. If a null value is provided for any property, the SDK ignores it and logs a warning. Setting a property to an empty string signals deletion: the SDK sends a JSON null for that key so the server removes it (the server also accepts an empty string).</p><p>Custom properties support MongoDB-style modifier operations (increment, multiply, array push/pull, etc.) that are applied server-side. Repeated calls of the same modifier on the same key are combined locally and sent together on save() (see Combining Changes).</p><p><strong>Order with events:</strong> the server stores every event together with the profile values the user had at that moment. So before an event is recorded, the SDK saves the pending profile changes, and before a profile request is queued, the SDK moves the events recorded so far into a request. Each event then reaches the server after the profile changes made before it, and before the ones made after it.</p><p><strong>Combining Changes:</strong> until save, the SDK combines the changes of each key:</p><ul>
<li data-list-item-id="e255e6d4a6eee5d8a7f76c8416f0e7f33">A new value set for a key replaces the pending one.</li>
<li data-list-item-id="e08484ec00a236d231cdaa08d2aa86daf">The same modifier called again on the same key is combined: increments add up, multiplications multiply, saveMax keeps the highest value and saveMin the lowest, setOnce keeps the first value, and push, pushUnique and pull collect all values in call order.</li>
<li data-list-item-id="edc7265a51ca0c138c0282d3df2e18ebb">A different change for a key that already has a pending one (another modifier, or a new value) makes the SDK save the pending changes first, then queue the new one. Both are applied in call order; the server can't apply two different modifiers to the same property in one request.</li>
</ul><p><strong>What the server keeps:</strong> the server stores at most 20 custom properties per user by default (its "Maximum number of custom properties" setting). A new custom property beyond that is dropped; existing ones can still be updated. An array property keeps the latest 50 values by default.</p><h2 id="h_01USERPROFILE_IMPL_DETAILS">Implementation Details</h2><p>For instance method <strong>setProperty</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.setProperty(key: String, value: Object)</code></pre><p><strong>Valid values:</strong> value: String, Number, Boolean, or null (null is ignored with a warning; empty string signals deletion)</p><p><strong>Logic:</strong> Queues a single property change. Delegates to setProperties() internally. Predefined keys are stored at the top level; all other keys are stored under "custom".</p><p>For instance method <strong>setProperties</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.setProperties(data: Map&lt;String, Object&gt;)</code></pre><p><strong>Valid values:</strong> Values: String, Number, Boolean, or null/empty string (see logic)</p><p><strong>Predefined keys</strong></p><ul>
<li data-list-item-id="ed698b5de11c0b00ddbaaee6ebf245aeb">"name" - full name (String)</li>
<li data-list-item-id="e7a761d394636b275905dc9e6d3935b98">"username" - username/handle (String)</li>
<li data-list-item-id="e1ad756611ff8552fa6a957d1e581c225">"email" - email address (String)</li>
<li data-list-item-id="e729ebc4b8e99529bb62aa57f38f38317">"organization" - company or org name (String)</li>
<li data-list-item-id="e98e39fa85135003b86a5417bfb8fe541">"phone" - phone number (String)</li>
<li data-list-item-id="e922bf0f5f4d843944094b211b30572f0">"picture" - URL to profile picture (String, limit: maxValueSizePicture, 4096 chars by default)</li>
<li data-list-item-id="e557f263677725c5925214d21000a8b00">"picturePath" - path to a local image file (PNG, GIF or JPEG), uploaded with the request instead of a URL (limit: maxValueSizePicture)</li>
<li data-list-item-id="e9ac9243ab2416f8596eb75fe2c8fcfd0">"gender" - gender (String, e.g. "M", "F")</li>
<li data-list-item-id="e55e3a401ffa5a54a7c18891ad9630d91">"byear" - birth year (Integer; other values are ignored with a warning)</li>
</ul><p><strong>Logic:</strong> Queues multiple property changes in a single call.</p><ul>
<li data-list-item-id="e9d98f52b16d66557da94689ed3207b8f">Predefined string values are truncated to the maxValueSize limit (256 chars by default), except "picture" and "picturePath", which use the maxValueSizePicture limit (4096 chars by default, see SDK Internal Limits)</li>
<li data-list-item-id="efc85c19cbdb38a09f394a4c28bafbdb4">Null values are ignored with a warning</li>
<li data-list-item-id="e9515b9eb5689b7c8eb2a7282afc07e4f">Empty string value sends JSON null for that key, deleting the property on the server</li>
<li data-list-item-id="e38bd52fe9b0ee859140a9435f0d7af4d">Custom property keys are truncated to maxKeyLength, and string values to maxValueSize</li>
<li data-list-item-id="e0db9d8c6c8c0d8585b935afd3f1b3b17">Custom properties are stored under a nested "custom" JSON object</li>
<li data-list-item-id="e7bf32bba8eb693a8985c41ffedef670c">Custom property keys are checked against the upb/upw filter lists before queuing</li>
<li data-list-item-id="ede4e3b65c7d7fdadc9664cdaa309a3e0">Changes are combined with the pending ones (see Combining Changes) and are NOT sent until save() is called (or triggered automatically)</li>
</ul><p>For instance method <strong>increment</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.increment(key: String)</code></pre><p><strong>Logic:</strong> Increments the numeric value of a custom property by 1. Wire modifier: $inc with value 1. Pending increments of the same key add up.</p><p>For instance method <strong>incrementBy</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.incrementBy(key: String, value: Number)</code></pre><p><strong>Valid values:</strong> value is numeric (integer or double)</p><p><strong>Logic:</strong> Increments the numeric value of a custom property by the given amount. Wire modifier: $inc with the given value. Pending increments of the same key add up.</p><p>For instance method <strong>multiply</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.multiply(key: String, value: Number)</code></pre><p><strong>Valid values:</strong> value is numeric (integer or double)</p><p><strong>Logic:</strong> Multiplies the numeric value of a custom property by the given amount. Wire modifier: $mul. Pending multiplications of the same key multiply together.</p><p>For instance methods <strong>saveMax / saveMin</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.saveMax(key: String, value: Number)
CountlyInstance.saveMin(key: String, value: Number)</code></pre><p><strong>Logic:</strong> Saves the value only if it is greater (saveMax) or less (saveMin) than the current server-side value. Useful for tracking high scores or minimums. Wire modifiers: $max / $min. Of the pending calls for the same key, the highest (saveMax) or lowest (saveMin) value is sent.</p><p>For instance method <strong>setOnce</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.setOnce(key: String, value: String)</code></pre><p><strong>Logic:</strong> Sets the value only if the property does not already exist on the server. Has no effect if the property is already set. Wire modifier: $setOnce. Of the pending calls for the same key, the first value is kept.</p><p>For instance method <strong>push</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.push(key: String, value: String)</code></pre><p><strong>Logic:</strong> Appends a value to an array property, allowing duplicates. Multiple push calls on the same key before save() accumulate into an array. Wire modifier: $push</p><p>For instance method <strong>pushUnique</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.pushUnique(key: String, value: String)</code></pre><p><strong>Logic:</strong> Appends a value to an array property only if it is not already present (set semantics). Multiple pushUnique calls on the same key before save() accumulate into an array. Wire modifier: $addToSet</p><p>For instance method <strong>pull</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.pull(key: String, value: String)</code></pre><p><strong>Logic:</strong> Removes all occurrences of a value from an array property. Multiple pull calls on the same key before save() accumulate into an array. Wire modifier: $pull</p><p>For instance method <strong>save</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.save()</code></pre><p><strong>Logic:</strong> Sends all pending user property changes to the server.</p><ul>
<li data-list-item-id="ee6385211ae535ead92c2e36941cbca40">First moves the recorded events into a request (see Order with events)</li>
<li data-list-item-id="ea659fe6db41b51d5c449deb2d99156f5">Serializes predefined and custom properties into a JSON object sent as "user_details"</li>
<li data-list-item-id="ed0ef3d1ab26bb3b13c01465b48ce9c76">Custom modifiers are nested under the "custom" key, as an object per property that holds the modifier and its value (see Networking and Params)</li>
<li data-list-item-id="e467b9ce6f86ec1e64d4149b4fdf46e5d">After queuing, the pending changes are cleared</li>
<li data-list-item-id="e2f934fc796428d80dfeb2ab756525cd9">Requires "users" consent; without it, the pending changes are discarded</li>
<li data-list-item-id="ea8b5027bc51c5a95f643f940f5ef8755">Does nothing when there are no pending changes</li>
</ul><p>The SDK also saves automatically:</p><ul>
<li data-list-item-id="e1b57961b5b1f427de9f9aaabe266ff24">before an event is recorded</li>
<li data-list-item-id="e50a57a5a8c1c6607fb3ac120aa6db51c">before the begin_session, session update and end_session requests</li>
<li data-list-item-id="e7d664e8bbae8629d90cae85dd492eb5c">on every tick of the update timer (setUpdateSessionTimerDelay, see Init Configuration)</li>
<li data-list-item-id="e62e6630fe0a7ede2362abfd4c46a0ed2">before a device ID change, so that the changes stay with the previous ID</li>
<li data-list-item-id="eb6a194b36e612c47756a5acfa42eb886">when the pending changes reach the "upcl" limit (see SDK Behavior Settings)</li>
<li data-list-item-id="e772fd4efb43703324af850ad9619f90d">at the end of init, when the config gave user properties</li>
</ul><p>For instance method <strong>clear</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.clear()</code></pre><p><strong>Logic:</strong> Discards all queued user property changes without sending them. Does not affect properties already persisted on the server.</p><p>Internal limits:</p><pre class="language-plaintext"><code class="language-plaintext">Custom property key length:   truncated to maxKeyLength (default 128 chars)
Custom property value length: truncated to maxValueSize (default 256 chars)
  Exception: "picture" URL and "picturePath" use maxValueSizePicture (default 4096 chars)
  instead of maxValueSize
User property cache limit:    number of pending user property changes that
  triggers an automatic save (default 100, configurable via server setting "upcl")</code></pre><p>SDK Behavior Settings:</p><pre class="language-plaintext"><code class="language-plaintext">upb (user property blacklist) — String array, default: empty
  Custom property keys in this list are silently dropped before queuing.
  An empty list is ignored. If both are non-empty, upb takes precedence.

upw (user property whitelist) — String array, default: empty
  Only custom property keys in this list are accepted; all others are silently dropped.
  Has no effect while a non-empty upb is set.

upcl (user property cache limit) — Integer, default: 100
  When the pending user property changes reach this number, the SDK saves them
  automatically. Pending changes are never dropped because of this limit.</code></pre><h2 id="h_01USERPROFILE_CONSENT">Consent</h2><p>The feature depends on "users" consent. Without it, user property calls are ignored, and pending changes are not sent.</p><p>Orientation change tracking also requires "users" consent. If consent is revoked, orientation events stop being recorded.</p><h2 id="h_01USERPROFILE_NAP">Networking and Params</h2><p>User profile data is sent as a single user_details parameter containing a JSON object. The request is added to the standard request queue and sent to the /i endpoint.</p><pre class="language-plaintext"><code class="language-plaintext">user_details: JSON object containing predefined fields and a nested "custom" object

Example (decoded):
{
  "name": "Jane Doe",
  "email": "jane@example.com",
  "byear": 1990,
  "phone": null,
  "custom": {
    "level": 5,
    "nickname": null,
    "score": { "$inc": 10 },
    "badges": { "$push": ["gold", "silver"] },
    "tags": { "$addToSet": ["beta"] },
    "old_tags": { "$pull": ["alpha"] },
    "first_login": { "$setOnce": "2026-10-29" }
  }
}</code></pre><pre class="language-plaintext"><code class="language-plaintext">curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'user_details={"name":"Jane Doe","email":"jane@example.com","custom":{"level":5,"score":{"$inc":10}}}'</code></pre><p>Modifier operations ($inc, $mul, $max, $min, $setOnce, $push, $addToSet, $pull) are nested under the custom key per property: each modified property maps to an object that holds one modifier and its value, for example <code>"score": {"$inc": 10}</code>. Array modifiers ($push, $addToSet, $pull) send their accumulated values as arrays.</p><p>A null value (or an empty string) deletes the property: "phone" and "nickname" in the example above.</p><p>A local picture (picturePath) is uploaded as a file in the same request (multipart/form-data). The server accepts PNG, GIF and JPEG images and stores them as the user's picture.</p><h1 id="01H821RTQ60H46MJ0HFB6WB60D">Application Performance Monitoring</h1><div class="callout callout--warning"><p>APM is dropped. New SDKs don't implement it. SDKs that already have it keep their current implementation, which the documentation below describes, without new features.</p></div><h2 id="h_01APM_EXPOSED_METHODS">Exposed Methods</h2><p><strong>Config Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.apm.enableAppStartTimeTracking()
CountlyConfig.apm.enableForegroundBackgroundTracking()
CountlyConfig.apm.enableManualAppLoadedTrigger()
CountlyConfig.apm.setAppStartTimestampOverride(timestamp: long)</code></pre><p><strong>Instance Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.startTrace(traceKey: String)
CountlyInstance.endTrace(traceKey: String, customMetrics: Map&lt;String, Integer&gt;)
CountlyInstance.cancelTrace(traceKey: String)
CountlyInstance.cancelAllTraces()
CountlyInstance.recordNetworkTrace(networkTraceKey: String, responseCode: int, requestPayloadSize: int, responsePayloadSize: int, requestStartTimestampMs: long, requestEndTimestampMs: long)
CountlyInstance.startNetworkRequest(networkTraceKey: String, uniqueId: String)
CountlyInstance.endNetworkRequest(networkTraceKey: String, uniqueId: String, responseCode: int, requestPayloadSize: int, responsePayloadSize: int)
CountlyInstance.setAppIsLoaded()
CountlyInstance.triggerForeground()
CountlyInstance.triggerBackground()</code></pre><h2 id="h_01APM_IMPL_DETAILS">Implementation Details</h2><p>For config methods <strong>enableAppStartTimeTracking</strong>, <strong>enableManualAppLoadedTrigger</strong> and <strong>setAppStartTimestampOverride</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.apm.enableAppStartTimeTracking()
CountlyConfig.apm.enableManualAppLoadedTrigger()
CountlyConfig.apm.setAppStartTimestampOverride(timestamp: long)</code></pre><p><strong>Logic:</strong> enableAppStartTimeTracking records an "app_start" device trace: the time from the app's start to the moment the app has finished loading.</p><ul>
<li data-list-item-id="e43697df9c38ca326b67723e28678e496">The start is the moment the SDK's code was first loaded in the app's process, or the timestamp given with setAppStartTimestampOverride (ms since epoch), for apps that know an earlier start</li>
<li data-list-item-id="ec6bd6e1e611529246540c1abe9398ce1">The end is the moment the first screen is shown, or, with enableManualAppLoadedTrigger, the setAppIsLoaded call</li>
<li data-list-item-id="e03720e707886d917ddac19dd9c35aa4e">Recorded once per app start</li>
</ul><p>For config method <strong>enableForegroundBackgroundTracking</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.apm.enableForegroundBackgroundTracking()</code></pre><p><strong>Logic:</strong> Records how long the app stays in the foreground and in the background, as "app_in_foreground" and "app_in_background" device traces, one each time the app moves between the two states.</p><p>For instance method <strong>startTrace</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.startTrace(traceKey: String)</code></pre><p><strong>Logic:</strong> Starts a custom trace. The trace key and start timestamp are stored.</p><ul><li data-list-item-id="ea3d6d2d53dd0e719ff545ee70bf9d26c">If a trace with the same key is already running, the call is ignored and warned.</li></ul><p>For instance method <strong>endTrace</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.endTrace(traceKey: String, customMetrics: Map&lt;String, Integer&gt;)</code></pre><p><strong>Logic:</strong> Ends a previously started custom trace and records it.</p><ul>
<li data-list-item-id="e0d7842cabfa7b3ca6be752fabffd8ef0">Duration is calculated in ms from start to end timestamp</li>
<li data-list-item-id="e6d497cd930a389d065193d60376b4f43">Trace key is truncated by maxKeyLength, then validated:<ul>
<li data-list-item-id="ea8ceea2cd85d814e1b4f19cfdfb3cdd6">Max 2048 chars (truncated if longer). With the default maxKeyLength of 128, the 128 limit applies first</li>
<li data-list-item-id="ed539d295f5953f7aeb27011dd10f7715">Keys starting with '$' are warned (removed server-side)</li>
</ul>
</li>
<li data-list-item-id="e654fbfe60012da836041e81fa8d3c159">Custom metric key validation:<ul>
<li data-list-item-id="ed65c4557d638b27c1feb0f2d507030b5">Max 32 chars per key (entries with longer keys are removed)</li>
<li data-list-item-id="e5ecf6b2c470b7ae16ec6db7d85f89968">Keys starting with '$' are warned</li>
<li data-list-item-id="ed99401c38c4fb9aadcb874c36cdb08f5">Keys containing '.' are warned (dots removed server-side)</li>
<li data-list-item-id="ea46298503f1e3790af4a0b550a89eb56">Null/empty keys or null values are removed</li>
<li data-list-item-id="e1dd301062c68233c8bb601007bcb961d">Must match pattern /^[a-zA-Z][a-zA-Z0-9_]*$/ server-side</li>
</ul>
</li>
<li data-list-item-id="e0c74802ff0277e7492bf90256b89bbf2">Reserved metric keys (response_time, response_payload_size, response_code, request_payload_size, duration, slow_rendering_frames, frozen_frames) are removed from custom metrics if provided</li>
<li data-list-item-id="eb567cf1cb2637157c788337da25a8060">Custom metrics are subject to maxKeyLength and maxSegmentationValues limits</li>
<li data-list-item-id="ef86e2da191d91e14da0e5a61a565394d">An end call for a trace that is not running is ignored with a warning</li>
</ul><p>For instance method <strong>recordNetworkTrace</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.recordNetworkTrace(networkTraceKey: String, responseCode: int,
  requestPayloadSize: int, responsePayloadSize: int,
  requestStartTimestampMs: long, requestEndTimestampMs: long)</code></pre><p><strong>Logic and validation</strong></p><ul>
<li data-list-item-id="ef8c7dfa87f0c5c91d6a51a60c160694b">responseCode must be between 100 and 599 inclusive; invalid values are set to 0</li>
<li data-list-item-id="ee822433fc7e76eb423a9c5b57b5fc913">requestPayloadSize and responsePayloadSize must be &gt;= 0; negative values are set to 0</li>
<li data-list-item-id="e48f2447aeba797d880e8804aab259af5">If startTimestamp &gt; endTimestamp, the values are swapped</li>
<li data-list-item-id="e0d3328566d9e09d96ab29f4778e6c06a">Trace key is truncated by maxKeyLength, then validated (max 2048 chars)</li>
<li data-list-item-id="efea3459183a41c74a2947301d5f13291">The trace is added to the request queue right away (see Networking and Params)</li>
</ul><p>For instance method <strong>cancelTrace</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.cancelTrace(traceKey: String)</code></pre><p><strong>Logic:</strong> Cancels a previously started custom trace without recording it.</p><p>For instance method <strong>cancelAllTraces</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.cancelAllTraces()</code></pre><p><strong>Logic:</strong> Cancels all currently running custom traces without recording them.</p><p>For instance method <strong>startNetworkRequest / endNetworkRequest</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.startNetworkRequest(networkTraceKey: String, uniqueId: String)
CountlyInstance.endNetworkRequest(networkTraceKey: String, uniqueId: String,
  responseCode: int, requestPayloadSize: int, responsePayloadSize: int)</code></pre><p><strong>Logic:</strong> Alternative to recordNetworkTrace for tracking network requests in two steps.</p><ul>
<li data-list-item-id="e75f69e27fc1a40caa2b46605f83671fc">Internally the trace is stored with a composite key: "traceKey|uniqueId"</li>
<li data-list-item-id="e3e57b86a1c32428ce27b25b9bbb92bfa">This allows tracking multiple concurrent requests to the same endpoint</li>
<li data-list-item-id="e9313e0cedae2ee919a1f6b0aa5355616">startNetworkRequest stores the start timestamp</li>
<li data-list-item-id="ec36bfd77a28933c15bc2ee15c53faf29">endNetworkRequest retrieves the start timestamp, calculates duration, then calls the same recordNetworkTrace logic (with all its validation)</li>
<li data-list-item-id="e281e8c9fe98fcb6c522107ffb4296c59">Same validation rules as recordNetworkTrace apply to the end call</li>
</ul><p>For instance method <strong>setAppIsLoaded</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.setAppIsLoaded()</code></pre><p><strong>Logic:</strong> Manually triggers the moment when the app has finished loading. Only functional when enableManualAppLoadedTrigger is set in config. Records the "app_start" trace, from the app's start (see enableAppStartTimeTracking) to this call.</p><p>For instance methods <strong>triggerForeground / triggerBackground</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.triggerForeground()
CountlyInstance.triggerBackground()</code></pre><p><strong>Logic:</strong> Manually reports that the app has entered the foreground or background. Used for platforms where app lifecycle detection is not automatic. Records foreground/background duration for performance monitoring.</p><h2 id="h_01APM_GENERAL_INFO">General Information</h2><p>Countly server supports multiple metrics for performance monitoring. They are divided into 3 groups:</p><ul>
<li data-list-item-id="ecc22a6e0a1418ec78272214d46de2bff">
<strong>Custom traces</strong> — used to measure the performance of some running task. At the basic level, this function is similar to timed events. The default metric that gets tracked is the "duration" of the event. There should be a "startTrace" and "endTrace" call, which start and end the tracking. When ending the tracking, the developer has the option of providing additional metrics. Those metrics are String and Integer/Numeric pairs.</li>
<li data-list-item-id="e34f628f18a5a4f59b9cb27aa18b4b764">
<strong>Network request traces</strong> — used to track network request performance including response time, payload sizes, and response codes. Can be recorded in one shot via recordNetworkTrace or in two steps via startNetworkRequest / endNetworkRequest.</li>
<li data-list-item-id="e21434f987bbc439be627c475050577ec">
<strong>Device traces</strong> — used to track device-level performance metrics such as app start time and foreground/background duration.</li>
</ul><p>In some of the exposed functionality, developers can provide the metric key for identifying the tracked thing. There are some requirements that the key must meet. Those requirements will be enforced on the API endpoint, and if the key will be deemed invalid, the trace will be dropped. Therefore it's important to catch invalid keys and warn about them on the SDK side.</p><p>The key rules and limits (the 32-character metric keys, the 2,048-character trace keys, the "$" and "." warnings, the reserved metric keys and the internal limits) are listed with endTrace and recordNetworkTrace above.</p><h2 id="h_01APM_NETWORKING">Networking and Params</h2><p>APM requests are sent to the "/i" endpoint. There is no batching functionality for APM requests, every APM data point or trace is put in the request queue immediately after it is acquired. That means after a network request finishes, after a custom trace ends, and each time the device transitions between foreground and background.</p><p>APM data is combined into a single JSON object and set on the "apm" param. APM requests should be sent through the request queue. The JSON is built with a JSON serializer, so that a trace key with quotes or backslashes still gives valid JSON. <code>stz</code> and <code>etz</code> are the start and end timestamps in milliseconds since epoch. Custom traces and app start, foreground and background traces have the type "device"; network traces have the type "network".</p><pre class="language-plaintext"><code class="language-plaintext">curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'apm={"type":"device","name":"app_start","apm_metrics":{"duration":3200},"stz":1584698900000,"etz":1584698903200}'</code></pre><p>Sample custom trace request:</p><pre class="language-plaintext"><code class="language-plaintext">curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'apm={"type":"device","name":"forLoopProfiling_1","apm_metrics":{"duration":10,"memory":200},"stz":1584698900000,"etz":1584698900010}'</code></pre><p>Sample network trace request:</p><pre class="language-plaintext"><code class="language-plaintext">curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'apm={"type":"network","name":"/count.ly/about","apm_metrics":{"response_time":1330,"response_payload_size":120,"response_code":300,"request_payload_size":70},"stz":1584698900000,"etz":1584698901330}'</code></pre><p>Sample foreground trace request:</p><pre class="language-plaintext"><code class="language-plaintext">curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'apm={"type":"device","name":"app_in_foreground","apm_metrics":{"duration":15000},"stz":1584698900000,"etz":1584698915000}'</code></pre><h2 id="h_01APM_STORAGE">Storage</h2><p>APM data is not stored persistently beyond the standard request queue. Once a trace ends or a network request completes, the APM payload is formed immediately and added to the request queue as a regular queued request. No separate APM-specific persistence layer is used. In-progress custom traces (started but not yet ended) are held in memory only and are lost if the SDK is shut down before endTrace is called.</p><h2 id="h_01KMN2Z7JB42R3MYQCE8D892QT">Consent</h2><p>The feature depends on "apm" consent. When it is removed, all running custom traces and network requests (started with startNetworkRequest) are cancelled without being recorded.</p><h1 id="01H821RTQ72HHY8E4AD9NCYE8E">User Consent</h1><h2 id="h_01CONSENT_EXPOSED_METHODS">Exposed Methods</h2><p><strong>Config Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.setRequiresConsent(shouldRequireConsent: boolean)
CountlyConfig.setConsentEnabled(featureNames: String[])
CountlyConfig.giveAllConsents()</code></pre><p><strong>Instance Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.giveConsent(featureNames: String[])
CountlyInstance.removeConsent(featureNames: String[])
CountlyInstance.giveConsentAll()
CountlyInstance.removeConsentAll()
boolean CountlyInstance.getConsent(featureName: String)
CountlyInstance.setConsent(featureNames: String[], isConsentGiven: boolean)
CountlyInstance.createFeatureGroup(groupName: String, features: String[])
CountlyInstance.setConsentFeatureGroup(groupName: String, isConsentGiven: boolean)
CountlyInstance.checkAllConsent()</code></pre><h2 id="h_01CONSENT_IMPL_DETAILS">Implementation Details</h2><p>The valid feature names are listed under Exposing Available Features for Consent.</p><p>An SDK offers the names of the features it has: "clicks", "scrolls" and "forms" exist only in browser SDKs, and an SDK without heatmaps, push or APM leaves those names out (see Exposing Available Features for Consent). A name the SDK does not know is ignored with a warning.</p><p>For config method <strong>setRequiresConsent</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.setRequiresConsent(shouldRequireConsent: boolean)</code></pre><p><strong>Logic:</strong> Enables consent enforcement for the SDK.</p><ul>
<li data-list-item-id="e29d98bee02b2dffa8f592aaee7c31272">When true: all features are initialized to consent=false and will not function until explicit consent is given</li>
<li data-list-item-id="e10e89a205f57624370b934ca7eec3ca9">When false (default): all getConsent() calls return true silently and the SDK operates without consent checks</li>
<li data-list-item-id="e9255f0fef90708310fcfae7fdb266a5f">The server can turn the requirement on or off with the SDK Behavior Settings key "cr" (see General Information)</li>
</ul><p>For config methods <strong>setConsentEnabled</strong> and <strong>giveAllConsents</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.setConsentEnabled(featureNames: String[])
CountlyConfig.giveAllConsents()</code></pre><p><strong>Valid values:</strong> featureNames must contain valid feature name strings (see list above)</p><p><strong>Logic:</strong> Provides initial consent during SDK initialization: for the listed features, or for every feature (giveAllConsents).</p><ul>
<li data-list-item-id="ea587950b4c1aeb557152010b7de990af">Only has an effect when consent is required</li>
<li data-list-item-id="e56d18b1d223dc6324fc83e6ee14141f5">Features not listed start with consent=false</li>
<li data-list-item-id="ec116befdcfe3c81b2a5901a48571a2b0">The resulting consent state is sent to the server once, at the end of init (see Networking and Params)</li>
</ul><p>For instance method <strong>giveConsent</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.giveConsent(featureNames: String[])</code></pre><p><strong>Valid values:</strong> featureNames must contain valid feature name strings; groups are also accepted</p><p><strong>Logic:</strong> Gives consent for one or more features.</p><ul>
<li data-list-item-id="e868b0dd609da0cb8ee0f556e50702a00">Accepts a single feature name, an array, or variable arguments</li>
<li data-list-item-id="e8d8c0b0f7344566f2457b0457045fb13">Ignored with a log when consent is not required. Consent given while the requirement is off is not remembered</li>
<li data-list-item-id="e0936a49a0661d5ecc37f3f0fe5117525">Unknown feature names are ignored with a warning</li>
<li data-list-item-id="ea57d682d380714c69cfdec0c47edd602">If consent is already given for a feature, the call is ignored for that feature</li>
<li data-list-item-id="e6d67695fd367eed4b2972ceec78d040b">The SDK immediately begins collecting data for the consented features, and the features react (see Feature reactions in General Information)</li>
<li data-list-item-id="eaadd50eb026870dafbbccff618a33853">If anything changed, a consent update request is queued to notify the server</li>
</ul><p>For instance method <strong>removeConsent</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.removeConsent(featureNames: String[])</code></pre><p><strong>Valid values:</strong> featureNames must contain valid feature name strings; groups are also accepted</p><p><strong>Logic:</strong> Removes consent for one or more features.</p><ul>
<li data-list-item-id="e1842b5ce66d5db78f8d3dbc33d56a4cf">Accepts the same parameter options as giveConsent, and is ignored in the same cases</li>
<li data-list-item-id="e3379d3a65caa5243202362753a8e10a6">If consent was not given for a feature, the call is ignored for that feature</li>
<li data-list-item-id="e3f8dbe5e4ae620460e523b1858d62e1d">The SDK immediately stops collecting data for the affected features, and the features react (see Feature reactions in General Information)</li>
<li data-list-item-id="ea89dfdc4b2d76afbf7ead3e750867556">Data collected while consent was given and already queued is still sent; removing consent only stops new collection</li>
<li data-list-item-id="ec3bb0be71f1d4dd25e387b41fb66c0ea">If anything changed, a consent update request is queued to notify the server</li>
</ul><p>For instance methods <strong>giveConsentAll / removeConsentAll</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.giveConsentAll()
CountlyInstance.removeConsentAll()</code></pre><p><strong>Logic:</strong> Convenience methods that give or remove consent for all known features at once.</p><p>For instance method <strong>getConsent</strong></p><pre class="language-plaintext"><code class="language-plaintext">boolean CountlyInstance.getConsent(featureName: String)</code></pre><p><strong>Logic:</strong> Returns the current consent status for a single feature.</p><ul>
<li data-list-item-id="e3cedaea5d5004ebe573ece903fd5b2fc">Returns true if consent is given, false if not</li>
<li data-list-item-id="e3b7e87c564022c04a7f902eea2a6026d">Returns true unconditionally if requiresConsent is false</li>
<li data-list-item-id="ed6c14209b70b5f819a9dd57eaa1ae52e">For a feature group name, returns true only if ALL underlying features have consent</li>
</ul><p>For instance method <strong>setConsent</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.setConsent(featureNames: String[], isConsentGiven: boolean)</code></pre><p><strong>Logic:</strong> Convenience method combining giveConsent and removeConsent.</p><ul><li data-list-item-id="e04287d94da1d016ca64d1f0c7e8c83d9">Calls giveConsent if isConsentGiven is true, removeConsent if false</li></ul><p>For instance methods <strong>createFeatureGroup / setConsentFeatureGroup</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.createFeatureGroup(groupName: String, features: String[])
CountlyInstance.setConsentFeatureGroup(groupName: String, isConsentGiven: boolean)</code></pre><p><strong>Logic:</strong> createFeatureGroup stores a named mapping from groupName to a list of feature names. setConsentFeatureGroup calls giveConsent or removeConsent for all features in the group.</p><p>For instance method <strong>checkAllConsent</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.checkAllConsent()</code></pre><p><strong>Logic:</strong> Logs whether consent is required, and the consent state of every feature. A debugging aid; it changes nothing.</p><p>Two-phase consent notification:</p><pre class="language-plaintext"><code class="language-plaintext">- consentWillChange() is called BEFORE consent values are updated
- onConsentChanged() is called AFTER consent values are updated
This ordering is critical for modules that must stop activity before consent is removed
(e.g. Views must stop tracking before consent is set to false).</code></pre><p>SDK Behavior Settings:</p><pre class="language-plaintext"><code class="language-plaintext">cr (consent required) — Boolean
  When the server sends cr=true, the SDK requires consent as if
  setRequiresConsent(true) had been configured locally. When it sends cr=false,
  the SDK lifts the requirement, even if the app set it: every getConsent() call
  returns true. When cr is removed from the settings, the developer's own value
  applies again.
  The change takes effect immediately: turning the requirement on acts like
  removing consent for every feature that has none, and lifting it acts like
  giving consent for every feature.</code></pre><p>Device ID change without merge: see Silent Consent Removal below. The SDK tells the modules that the change comes from the device ID change, for example with ConsentChangeSource.DeviceIDChangedNotMerged.</p><h2 id="h_01CONSENT_GENERAL_INFO">General Information</h2><p>GDPR compatibility is about dividing the SDK functionality into different features and allowing SDK integrators to ask for consent when using these features. Once consent has been given, the SDK may only send newly collected (after consent is given) data to the server.</p><p>The user may change their mind during the app run and opt-out of some features. The SDK must be able to enable or disable features at runtime accordingly.</p><p>Consent management in the SDK is done in 2 steps:</p><ul>
<li data-list-item-id="e06613be1d0f965a8304dcbec69877bef">consent has to first be required in the app — otherwise the SDK works as if all consent is given</li>
<li data-list-item-id="e1deb164d753a7a1a0bca7183af7fae58">if consent is required, it has to explicitly be given for each targeted feature</li>
</ul><p>The config object accepts an initial set of consents at startup. After init, consent can be given or removed at any time using the instance methods. The SDK does not persistently store consent state — the host application is responsible for persisting user choices and re-providing them on each SDK initialization.</p><p>Feature grouping allows existing features to be collected into named groups so that consent can be given or removed for the entire group at once:</p><pre class="language-plaintext"><code class="language-plaintext">Countly.createFeatureGroup("activity", ["sessions", "events", "views"]);
Countly.setConsentFeatureGroup("activity", true); // gives consent for all three</code></pre><p><strong>Feature reactions:</strong> when consent changes, each feature reacts as its own section describes:</p><ul>
<li data-list-item-id="ea6e8c4e8a62cfeae0cf0afa422d76f09">
<strong>sessions</strong> - given while the app is in the foreground with automatic session tracking: a session begins. Removed: the running session ends.</li>
<li data-list-item-id="e6b3713cc40d0753ce292a07012e65fe6">
<strong>events</strong> - removed: running timed events are cleared.</li>
<li data-list-item-id="e85a864a60f9dcc0351320ebec9f79a7a">
<strong>views</strong> - removed: all active views are stopped.</li>
<li data-list-item-id="e18b7dfca6467f9c0d6192e341570b099">
<strong>location</strong> - given: stored location values are sent. Removed: stored values are cleared and a location erase request is sent.</li>
<li data-list-item-id="ee5e98e48188b468857749d4221165c74">
<strong>crashes</strong> - removed: the breadcrumbs are cleared.</li>
<li data-list-item-id="ebd6140e4a0c8be4b9343c4386b2aae0b">
<strong>users</strong> - removed: pending profile changes are not sent.</li>
<li data-list-item-id="ecd6a311c6fb3032e8b3d032cec187a92">
<strong>push</strong> - given: the token is obtained and sent, if permission allows. Removed: an empty token is sent and Countly messages are no longer shown.</li>
<li data-list-item-id="e3eefb51f4872102a589a52e79a1f2fb3">
<strong>remote-config</strong> - given: values are downloaded, if automatic triggers are on. Removed: stored values stay.</li>
<li data-list-item-id="e69e45304cb7d06ea5b0148521634769e">
<strong>content</strong> - removed: the content zone is exited and displayed content is removed.</li>
<li data-list-item-id="ef6204dadc3ae9af483e31a32a9e63b19">
<strong>feedback</strong> - removed: a widget on screen is closed, without a "closed" event (see User Feedback).</li>
<li data-list-item-id="e4a5defdb5c71438de9d3b8c72864a5bf">
<strong>metrics</strong> - removed: metrics are no longer added to requests (see Device Metrics).</li>
<li data-list-item-id="e7b4f38e08b17ab16d6bb0fb5603340c8">
<strong>apm</strong> - removed: running traces are cancelled.</li>
</ul><p>Common integration flow when requiresConsent = true:</p><ol>
<li data-list-item-id="e3a5e91fd17f8e3475b07d3b224c6a394">Set requiresConsent = true in config — the SDK starts but collects nothing. It still sends a few requests that need no consent: the consent state, the health check, the SDK Behavior Settings fetch, a connection test report when the server arms one, and a location erase request at the end of init. The location erase request may change (see Recording Location).</li>
<li data-list-item-id="e45d598833ce1f37383c66f43a9ae2bb2">Show your consent UI; persist the user's choices in your app storage.</li>
<li data-list-item-id="e7dd9c3d7d85b64177eb1ceac263c4810">Call giveConsent(featureNames) for the approved features — the SDK activates those features and notifies the server.</li>
<li data-list-item-id="eccb80aa878551efb479500d3aedfdc15">On every subsequent app launch, re-provide consent from your stored choices.</li>
<li data-list-item-id="e9c4c056ace85e1abc5cecac7c82782d8">If the user later opts out, call removeConsent(featureNames) — the SDK stops those features and notifies the server.</li>
</ol><h2 id="h_01CONSENT_SILENT">Silent Consent Removal</h2><p>A device ID change without merge removes all consent silently: no consent request goes out (see Device ID Management). Everything the previous user needed was already sent under the old device ID before the switch. So on this removal, the features run only the reactions that change state on the device, and skip the ones that would send something:</p><ul>
<li data-list-item-id="eb06fc79c4f42aa31ef1ec7b6dc4db4d5">
<strong>Run:</strong> timed events are cleared; the breadcrumbs are cleared; stored location values are cleared; a content or feedback widget on screen is closed; running traces are cancelled; Countly push messages are not shown until the "push" consent is given again.</li>
<li data-list-item-id="ed8d6f204354d55320537ca848d1950e2">
<strong>Already done before the switch:</strong> the running views were stopped, the session was ended, and pending events and profile changes were sent under the old device ID.</li>
<li data-list-item-id="e46ea906caeb4631bb18c7ce98421ba73">
<strong>Skipped:</strong> the consent request, the location erase request, and the empty push token, which was sent under the old device ID before the switch.</li>
</ul><p>After the switch, each feature starts working for the new user once the app gives its consent again.</p><h2 id="01H821RTQ7K4X2AC3391381E95">Exposing Available Features for Consent</h2><p>The SDK should expose all the features it supports for consent in the form of a method, static properties, or constant strings. The developer may check which features are available during development or when creating a consent form UI.</p><p>Developers shouldn't have to write the consent feature strings themselves. They should be provided either as constants or even as enums thereby eliminating the need for strings.</p><p>The following are the currently available features. Their names are sent with hyphens, not in camelCase: "star-rating", not "starRating", and "remote-config", not "remoteConfig".</p><ul>
<li data-list-item-id="ebf652e1dc04eaf6c877531d512bd0d00">
<code>sessions</code> - tracking when, how often, and how long users use your app/website</li>
<li data-list-item-id="e890b59dd4e0c07e959a3d58e1f75d985">
<code>events</code> - allow events to be sent to the server (doesn't apply to other features using event mechanisms)</li>
<li data-list-item-id="ead59b68c1a875b2b742a428411302392">
<code>location</code> - allows location information to be sent. If consent has not been given, the SDK should force send an empty location upon begin_session to prevent the server from determining location via IP addresses</li>
<li data-list-item-id="e7b5986be6f5c9573d334a8bf8a58f56e">
<code>views</code> - allow tracking of which views/pages a user visits</li>
<li data-list-item-id="e84aa747753ac52df2361f152508f8efc">
<code>scrolls</code> - allow user scrolls for scroll heatmap to be tracked (browser SDKs)</li>
<li data-list-item-id="e60d8c6a4407381ced1c616b4e5352d57">
<code>clicks</code> - allow user clicks for heatmaps as well as link clicks to be tracked (browser SDKs)</li>
<li data-list-item-id="e4cdb9c1a738b2489889af86130f5a9d2">
<code>forms</code> - allow user's form submissions to be tracked (browser SDKs)</li>
<li data-list-item-id="e51eefd5f985c58a5c66deb9fb6c82317">
<code>crashes</code> - allow crashes, exceptions, and errors to be tracked</li>
<li data-list-item-id="e86912f8c9cc8ff03c0503f6b8f8de19e">
<code>attribution</code> - allows the campaign from which a user came to be tracked</li>
<li data-list-item-id="ed36456ac48b5a84e7886836ffb2eac04">
<code>users</code> - allow collecting/providing user information, including custom properties</li>
<li data-list-item-id="e21d147fd88ab2397da9391990eb2dc44">
<code>push</code> - allows push notifications</li>
<li data-list-item-id="e5bb72d200f848d17e17250d5f591ec0a">
<code>star-rating</code> - allows their rating and feedback to be sent</li>
<li data-list-item-id="e23894351152ac4043f0d73303962d183">
<code>apm</code> - allows usage of application performance monitoring features</li>
<li data-list-item-id="e96338a37059de6a751432e83459edb1d">
<code>remote-config</code> - allows downloading of remote configs from the server</li>
<li data-list-item-id="e320814a731f2e0b9b2f282cc660afe46">
<code>feedback</code> - allows showing things like surveys and NPS</li>
<li data-list-item-id="e8f620332067e9f4d869787ec232d1a95">
<code>content</code> - allows server-driven content (Content Zone) to be fetched and displayed</li>
<li data-list-item-id="ee2b47a83fbb23c5d631d7a4ee78f89c6">
<code>metrics</code> - allows device and environment metrics to be sent, both on their own (recordMetrics) and inside other requests: session start, remote config fetch and health check (see Device Metrics)</li>
</ul><p>Note that the available features may change depending on the platform.</p><h2 id="h_01CONSENT_NETWORKING">Networking and Params</h2><p>Consent change requests are sent to the standard request endpoint using the common request parameters. They are added to the request queue and processed asynchronously — they are not sent directly like content fetch requests.</p><p>The consent state is sent as a single consent parameter containing a JSON object with the full current state of all features — not just the changed ones. Every update is a complete snapshot. Both giving and removing consent can be expressed in a single request.</p><pre class="language-plaintext"><code class="language-plaintext">consent: JSON object — full current state of all features
  Example (decoded): {"sessions":true,"events":true,"views":false,"crashes":true,...}
  All features the SDK has are included as keys with boolean values.</code></pre><p>Consent changes are sent to the standard /i endpoint.</p><pre class="language-plaintext"><code class="language-plaintext"># Consent given for sessions and events, removed for views
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'consent={"sessions":true,"events":true,"views":false,...}'</code></pre><p>The request is sent:</p><ul>
<li data-list-item-id="ef45bd8d0507e3ef7486ea96f6cf9216d">once at the end of init, when consent is required, so that the server knows the starting state;</li>
<li data-list-item-id="eba6af6c19e8a9088357694fcb66d8acf">after every consent change made by the app;</li>
<li data-list-item-id="e70d36c1c2aea97d91b8bcd9970440837">after the server URL or the app key changes, while consent is required, because the new server or app doesn't know the state yet (see Changing the Server URL and Changing the App Key).</li>
</ul><p>No consent request is sent while consent is not required, and none for the removal that comes with a device ID change without merge (see Silent Consent Removal).</p><p>An SDK may combine consent changes made within about one second into one request, as long as that request carries the final state.</p><p>The server keeps the consent state on the user's profile and records every change as a <code>[CLY]_consent</code> event, showing which features were given and which were removed.</p><h2 id="h_01CONSENT_STORAGE">Storage</h2><p>Consent state is not persisted by the SDK across sessions. The host application is responsible for storing the user's consent choices and calling the appropriate consent methods on every SDK initialization.</p><p>The SDK only holds consent state in memory during the current session. State is reset when:</p><ul>
<li data-list-item-id="ecbf41ec95ba57de3c5d273342619cd88">The app restarts and consent is not re-provided</li>
<li data-list-item-id="e91802caa3f2cf65c3f9541568047f081">Device ID changes without merge, all consents are cleared</li>
</ul><p>Exception: Push notification consent may be persisted by the platform's push module (where supported), so that a notification arriving while the app is not running can be handled (see Push Notifications). This is platform-specific and should not be relied upon for other features.</p><h1 id="01H821RTQ7SM8P0181NDD3MSZV">Security and Privacy</h1><h2 id="01H821RTQ7RN8GPAY3305Q19XS">Parameter Tampering</h2><p>This is one of the preventive measures of Countly. If someone in the middle intercepts the request, it would be possible to change the data in the request and make another request with other data to the server or simply make random requests to the server through the retrieved <code>app_key</code>.</p><p>To prevent this from happening, the SDK should provide the option to send a checksum alongside the request data. To do so, it should be possible for the developer to provide some random string as SALT to the SDK as parameters or configuration options, for example <code>CountlyConfig.setParameterTamperingProtectionSalt(salt: String)</code>. The same salt is set in the app's settings on the server.</p><p>If this SALT is provided, right before making the request, the SDK should take all the payload it is about to send (the query string encoded body of the POST request, including the app_key and device_id) and make a sha256 hash of this data with the SALT appended, and append the hash as <code>checksum256={hash}</code>.</p><pre class="language-plaintext"><code class="language-plaintext">if(salt){
  data += "&amp;checksum256=" + sha256Hash(data + salt);
}</code></pre><p>If SALT is not provided, the SDK should make ordinary requests without any checksums.</p><p>Rules for the checksum:</p><ul>
<li data-list-item-id="e954875336c53f1cbf449f91bf9d0bc11">
<strong>Every request</strong> the SDK sends to the server carries it: requests to <code>/i</code>, and the read requests to <code>/o/sdk</code> and similar endpoints (remote config, feedback widget list, content, SDK Behavior Settings). Pages that the SDK opens in a web view (feedback widgets, content) don't carry it; their endpoints don't check it.</li>
<li data-list-item-id="e9965e87fbeaa51f77a6b4eafce660795">
<strong>Last step:</strong> the checksum is computed after every other parameter is final, including <code>rr</code>, over exactly the string that is sent, and <code>checksum256</code> is added as the last parameter. Changing anything after that, even re-encoding a value, makes the checksum fail.</li>
<li data-list-item-id="e508a512f56879ab9c9b297f61ae4e322">
<strong>Format:</strong> the SHA-256 hash as hexadecimal text. The server compares it without regard to case.</li>
<li data-list-item-id="e787fcd2f8733014b6518760e326d683d">
<strong>Multipart requests</strong> (requests that upload a file, such as a profile picture): the hash is computed over the text fields joined as <code>key=value</code> pairs with <code>&amp;</code>, in the order they are sent, with the values not URL-encoded. The checksum is sent as one more text field, <code>checksum256</code>. The server rebuilds the same string from the fields it receives.</li>
<li data-list-item-id="e8eed5173435faf52ff3c7676b36993b6">
<strong>The salt itself</strong> is never sent and never written to the logs (see Logging).</li>
</ul><p>What the server does: if the app has a salt, the server checks every request. A request without a checksum, or with one that doesn't match, is rejected with HTTP 400 and the message "App does not exist", the same answer as for an unknown app key, so that the answer does not reveal whether an app key is valid. The SDK treats it like any other rejected request (see SDK Storage and Requests), so a wrong salt holds back every request until it is fixed. If the app has no salt, the checksum is ignored.</p><p>The server also still accepts an older SHA-1 checksum in a <code>checksum</code> parameter. New SDKs use only <code>checksum256</code>.</p><h2 id="h_01SECURITY_OTHER">Other Measures</h2><p>Other security and privacy rules are described with the features they belong to:</p><ul>
<li data-list-item-id="ebef9b74726812091518188f394bf599c">
<strong>Transport</strong> - apps in production use an HTTPS server URL. Certificate pinning, where offered, needs one; pinning with an HTTP URL counts as an invalid URL (see Init Configuration).</li>
<li data-list-item-id="ee8a76ad44ace4aef752cdf47c13091e2">
<strong>Logs</strong> - the salt, the values of custom request headers and other secrets never appear in log lines, and the app can keep console logs off in production builds (see Logging).</li>
<li data-list-item-id="e1d0673bd869a73bf4c2737b8f708e2e0">
<strong>Web views</strong> - an app that doesn't use content or feedback widgets can turn off every web view the SDK would show (see Web View UI in Init Configuration).</li>
<li data-list-item-id="ea86a21a732ec39e3543645c2b4eaa749">
<strong>Consent</strong> - with consent required, a feature collects nothing until its consent is given (see User Consent).</li>
<li data-list-item-id="e9a9fe8778fa6fbef8f53291f45da4c45">
<strong>Location</strong> - without location consent, or with location turned off, sessions carry the empty location, so that the server does not work out a location from the IP address (see Recording Location).</li>
<li data-list-item-id="e07a4a4b3ee591ab62dee19a412bd8a52">
<strong>Links from the server</strong> - links in push notifications, content and feedback widgets never open dangerous schemes such as "file", "javascript" or "intent", and the app can restrict them further (see Push Notifications and Content Zone).</li>
<li data-list-item-id="e50bdecbcca66eacac966910050ec43af">
<strong>Scripts from the dashboard</strong> - browser SDKs load the heatmap overlay only from allowed dashboard addresses (see Heatmaps).</li>
</ul><h1 id="01H821RTQ7GNGHSMJGP10YQXWZ">Other Features</h1><h2 id="01H821RTQ7QP861SSC3JS3V236">Attribution</h2><p>Attribution allows attributing installs from specific campaigns.</p><p>There are 2 forms of attribution: directAttribution and indirectAttribution.</p><p>There should be a way to provide them during init and there should be a way to provide them after init. Values given in the config are recorded at the end of init.</p><p>These values are sent in a separate request, which goes into the request queue right away.</p><p>This requires "attribution" consent; without it, the calls are ignored.</p><p>What the server does with them: the server's attribution feature (campaigns created in the dashboard) counts the install for the campaign, stores the campaign on the user's profile, and sends the campaign's postbacks to ad networks. A user is attributed once; later attributions are ignored unless the server allows reassigning campaigns, which it always does for web apps.</p><h3 id="h_01ATTRIBUTION_EXPOSED_METHODS">Exposed Methods</h3><p><strong>Config Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.setDirectAttribution(campaignType: String, campaignData: String)</code></pre><p><strong>Instance Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.recordDirectAttribution(campaignType: String, campaignData: String)</code></pre><h3 id="01H821RTQ74RBDQVEDWMWWV9Z8">Direct Attribution</h3><p>With this the dev is able to provide 2 String values: "Campaign type" and "Campaign data". The "type" determines for what purpose the attribution data is provided. Depending on the type, the expected data will differ, but usually that will be a string representation of a json object.</p><p>There is one type: "countly". That type expects the data to look like following: '{"cid":"[PROVIDED_CAMPAIGN_ID]", "cuid":"[PROVIDED_CAMPAIGN_USER_ID]"}'. The inserted values would be retrieved from install attribution, for example from the install referrer of the store.</p><p>The call to record it is recordDirectAttribution (see Exposed Methods); browser SDKs take the campaign ID and the click ID instead (see below).</p><p>If the provided type is "countly", the data string is a stringified JSON object that has 2 values: "cid", the Campaign ID, and "cuid", the Campaign user ID (the ID of the user's click on the campaign link).</p><ul>
<li data-list-item-id="eaef5404a748d4a2f433022ffe45639d5">An empty type or data, data that is not valid JSON, or a type other than "countly" produces a warning, and nothing is sent.</li>
<li data-list-item-id="e46775a0fe5e3b6ca762180e9a67c26a7">The "Campaign ID" value is mandatory. If it has no valid value, the call is ignored with a warning.</li>
<li data-list-item-id="e12f33456d8ba516615750f7de4a091ad">The "Campaign user ID" value is optional and if it is missing or invalid, only the "Campaign ID" value should be sent.</li>
</ul><p>The param for the campaign ID should be added as:</p><pre class="language-plaintext"><code class="language-plaintext">"&amp;campaign_id=[PROVIDED_CAMPAIGN_ID]"</code></pre><p>The param for the campaign user ID should be added as:</p><pre class="language-plaintext"><code class="language-plaintext">"&amp;campaign_user=[PROVIDED_CAMPAIGN_USER_ID]"</code></pre><p>The server records the install only for a campaign that exists in the app. When a campaign user ID is sent, it must be the ID of a click the server recorded for that campaign; with an unknown one, the server records nothing. The campaign ID <code>cly_organic</code> records an organic install.</p><p>The type "_special_test" is reserved for internal tests: its data is sent, URL-encoded, in an <code>attribution_data</code> parameter, which the server does not store. New SDKs don't need to offer it.</p><p><strong>Browser SDKs:</strong> a campaign link sends the visitor to the website with <code>cly_id</code> (the campaign ID) and <code>cly_uid</code> (the click ID) in the page URL. The SDK stores both when the page loads. Its direct attribution call takes the campaign ID and the click ID as arguments, uses the stored values when they are not given, and falls back to <code>cly_organic</code> when there is no campaign at all. The site calls it at the moment of the conversion, for example after a sign-up.</p><h3 id="01H821RTQ7Z09FDXQE62YBGFVC">Indirect Attribution</h3><p>With this the dev is able to provide a map/dictionary of String to String values. This allows multiple values to be provided.</p><p>Common values that would be provided here would be IDFA (for iOS) and AdvertisingId (for Android).</p><p>Each usable value will have a predefined key that has to be used. IDFA will need to be provided with the "idfa" key and Advertising ID will need to be provided with the "adid" key. These keys have to be provided by the SDK as "constant" variables or some other convenient way where the developer is not setting the final key manually.</p><p>The pseudo code for recording indirect attribution would look something like this:</p><pre class="language-plaintext"><code class="language-plaintext">Map&lt;String, String&gt; attributionValues = new HashMap&lt;&gt;();
attributionValues.put(AttributionIndirectKey.AdvertisingID, getAdvertisingID());
Countly.recordIndirectAttribution(attributionValues);</code></pre><p>The map/dictionary with valid key-value pairs will then be transformed into a JSON object, which is set to the "aid" param and queued right away.</p><p>Each key-value pair should be validated. If the key or value is either null, undefined or empty string, that key-value pair should be removed from the map/dictionary and a warning is logged.</p><p>It should not be validated if the provided keys are part of our officially supported ones ("idfa" and "adid" at the time of writing). Just that the keys and their values are legitimate values.</p><p>If no valid pair is left after the validation, the call is ignored with a warning.</p><p>The call to record this value should be named something similar to "recordIndirectAttribution".</p><p>The server stores each value on the user's profile in lowercase, together with its MD5 and SHA-1 hashes, so that ad networks can match their own IDs to the user.</p><p>Browser SDKs don't offer indirect attribution, as browsers have no advertising IDs.</p><p>The param in the request would look something like:</p><pre class="language-plaintext"><code class="language-plaintext">&amp;aid={"adid":[PROVIDED_ATTRIBUTION_ID], "idfa":[PROVIDED_IDFA_VALUE]}</code></pre><p>Or:</p><pre class="language-plaintext"><code class="language-plaintext">&amp;aid={"adid":[PROVIDED_ATTRIBUTION_ID]}</code></pre><p>Or:</p><pre class="language-plaintext"><code class="language-plaintext">&amp;aid={"idfa":[PROVIDED_IDFA_VALUE]}</code></pre><p>Or:</p><pre class="language-plaintext"><code class="language-plaintext">&amp;aid={"rndid":[SOME_OTHER_ID_VALUE]}</code></pre><h2 id="01H821RTQ7AZ6J858BHP4883ZC">SDK Internal Limits</h2><p>The SDK limits the size of the data it records, so that a mistake in an app cannot produce oversized requests. The developer can change each limit in the config, for example <code>CountlyConfig.sdkInternalLimits.setMaxKeyLength(value: int)</code>, and the server can override it with the SDK Behavior Settings key named next to it.</p><p>The SDK should have the following limits:</p><ul><li id="eaa32ff8ce4fc39002d053dc517ff879c" data-list-item-id="e3fce00fed0792b49ddd8fd74c5fe0d4c">"<strong>maxKeyLength</strong>" - 128 chars (server key "lkl")</li></ul><p>Limits the maximum size of all string keys.<br>"Keys" include:<br>- event names<br>- view names<br>- custom trace key name (APM)<br>- network trace key name (APM)<br>- custom metric key (APM)<br>- segmentation key (for all features)<br>- custom user property<br>- custom user property keys that are used for property modifiers (mul, push, pull, set, increment, etc)</p><ul><li id="e9fcb4fb211d84d261e221a22baa0c4e4" data-list-item-id="eaabafe907571381e26243e08120c14c1">"<strong>maxValueSize</strong>" - 256 chars (server key "lvs")</li></ul><p>Limits the size of all values in our key-value pairs.<br>"Value" fields include:<br>- segmentation value in case of strings (for all features)<br>- custom user property string value<br>- user profile named key (username, email, etc) string values. Except the "picture" and "picturePath" fields, which have their own limit, "maxValueSizePicture" (see below)<br>- custom user property modifier string values. For example, for modifiers like "push," "pull," "setOnce", etc.<br>- breadcrumb text<br>- manual feedback widget reporting fields (reported as an event)<br>- rating widget response (reported as an event)</p><ul><li id="h_01LIMITS_PICTURE" data-list-item-id="ef81752bd371f120024098d0c12665577">"<strong>maxValueSizePicture</strong>" - 4096 chars (no server key)</li></ul><p>Limits the user profile's "picture" URL and "picturePath" values, which are often longer than other values. The developer can change it with <code>setMaxValueSizePicture</code>; the server can't override it.</p><ul><li id="ed7677a97cd8e093bd63d0ec4e3ac4cc7" data-list-item-id="e04b44025e3ea789ca6e6c328061a0cb2">"<strong>maxSegmentationValues</strong>" - 100 developer-supplied entries (server key "lsv")</li></ul><p>Max amount of custom (dev-provided) segmentation in:</p><p>- Event segmentation</p><p>- View segmentation</p><p>- Global view segmentation</p><p>- Custom (Global) crash segmentation</p><p>- Crash segmentation</p><p>- Custom APM Metrics</p><p>- Custom user properties sent in one profile update</p><p>When there are more entries, the SDK keeps entries up to the limit and drops the rest with a warning that names the dropped keys. Where the platform's map type keeps the order in which the entries were added, the first ones are kept.</p><ul><li id="eb3de2f744895e9cb5d73f255b4ed8f31" data-list-item-id="e3228bda9a9f75a89041962d08c9c87ea">"<strong>maxBreadcrumbCount</strong>" - 100 entries (server key "lbc")</li></ul><p>Maximum amount of breadcrumbs that can be recorded before the oldest one is deleted</p><ul><li id="e95a5d0eb6bd7c81071735352a80384f4" data-list-item-id="eaf8b4cd1623749dfa19449fa142d0b5e">"<strong>maxStackTraceLinesPerThread</strong>" - default value of 30 (server key "ltlpt")</li></ul><p>limits how many stack trace lines would be recorded per thread</p><ul><li id="ec84580a50a08acfda17c7e05291bc3b1" data-list-item-id="e7aa6a2008487faf6a3b4c1bd8feeb02b">"<strong>maxStackTraceLineLength</strong>" - default value of 200 (server key "ltl")</li></ul><p>limits how many characters are allowed per stack trace line. This also limits the crash message length.</p><p>Besides these 2 crash limits, there is an internal one that can't be changed: "maxStackTraceThreadCount", at most 50 recorded threads, as a sanity check. Where a stack trace comes as one string, the SDK splits it into lines and applies the limits to each, so a report has at most 50 × 30 = 1,500 lines. The whole stack trace is also capped at 20,000 characters (see Crash Reporting).</p><p>No limits are applied to native crash reports, such as PLCrashReporter reports on iOS and native (NDK) crash dumps on Android.</p><p>Rules for all limits:</p><ul>
<li data-list-item-id="e96b93b458c2849e8a642c7582895dae3">
<strong>Invalid values</strong> - a value below 1 is ignored with a warning. From the config, the default stays; from the server, it counts as a missing setting, so the developer's value (or the default) applies (see SDK Behavior Settings). It is never raised to 1 or used as given.</li>
<li data-list-item-id="e294a3c4ffa5e581a75710618142324c8">
<strong>Cutting</strong> - a string over its limit is cut to the limit, and a warning is logged. Values that are not strings (numbers, booleans) are not changed.</li>
<li data-list-item-id="e6b8c1fd0e2d13364459ff032c0619f36">
<strong>Order</strong> - limits are applied when the data is recorded, before it is queued. A limit changed later by the server applies to data recorded from then on.</li>
<li data-list-item-id="efac123b4a93416e246162780c7dd3a8e">
<strong>Internal data</strong> - the SDK's own keys and values (for example "[CLY]_" event keys and the reserved segmentation of internal events) are not cut, so that the server can read them.</li>
</ul><h2 id="h_01JXJ9Z1GHM8QBQ1KE9BAVYVHJ">Backoff Mechanism</h2><p>The SDK uses a backoff mechanism to pause sending queued requests for a while when the server answers slowly, so that a struggling server gets time to recover instead of receiving more load.</p><div class="card-grid"><div class="card">
<div class="card-icon"><a href="https://support.countly.com/hc/en-us/articles/9290669873305#h_05JJ9EJ330VBFVZRZEWZYSZT30" target="_blank" rel="noopener noreferrer"><em class="fa-solid fa-code"></em></a></div>
<p class="card-text"><a class="card-link" href="https://support.countly.com/hc/en-us/articles/9290669873305#h_05JJ9EJ330VBFVZRZEWZYSZT30" target="_blank" rel="noopener noreferrer">Feature Documentation</a></p>
</div></div><h3 id="h_01JXJ9Z1GHM8QBQ1KE9BAVYVHJ_em">Exposed Methods</h3><p><strong>Config Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.disableBackoffMechanism()</code></pre><h3 id="h_01JXJ9Z1GHM8QBQ1KE9BAVYVHJ_id">Implementation Details</h3><p>The backoff mechanism should be applied where the SDK sends the request queue.</p><p>It is checked after every request that succeeded, once that request has been removed from the queue. It uses a 3-stage check to determine whether to initiate backoff:</p><ol>
<li data-list-item-id="e32713183392453f1f414641384246591">
<strong>Response Time Check</strong>: the time from sending the request until its whole response arrived is greater than or equal to the accepted timeout (default: 10 seconds). This is the full round trip, including the time the server takes to answer, not only the time to open the connection.</li>
<li data-list-item-id="e181b83725b93e4f156357764ed1c53c1">
<strong>Queue Load Check</strong>: the number of requests still in the queue is less than or equal to the accepted share of the maximum request queue size (default: 50%). A fuller queue means the SDK is behind, so it keeps sending.</li>
<li data-list-item-id="ecefdc8031c3ff4ce9c82dc1e7cb431ba">
<strong>Request Age Check</strong>: the request that just succeeded was created no longer ago than the accepted request age (default: 24 hours), measured from its <code>timestamp</code> parameter, which is in milliseconds. An older request means the SDK is catching up on a backlog, so it keeps sending.</li>
</ol><p>If all conditions are met, the SDK enters backoff mode and pauses sending queued requests for a defined duration (default: 60 seconds). After that duration, the SDK starts sending the queue again right away.</p><p>The current request is still processed and removed from the queue, since a response was received.</p><p>While the pause lasts:</p><ul>
<li data-list-item-id="ecf63d59508db0cb556b737a07ddd7d4b">The SDK keeps recording. Events and other data are still recorded and queued; only sending waits.</li>
<li data-list-item-id="e3c9985d304530bda4fd17ea69ec2e376">Calls that ask the SDK to send the stored requests also wait for the pause to end. Server SDKs are the exception: a call that waits until the queue is sent, used before the process ends, sends right away, so that shutting down is not delayed.</li>
<li data-list-item-id="e579089aed38fe640021ebe9cf8d9f792">The pause is kept only in memory. When the app or the process starts again, sending starts normally.</li>
</ul><p><strong>Note</strong>: Immediate requests are not subject to the Backoff Mechanism. These are the requests the SDK sends directly instead of through the queue, for example remote config downloads, feedback widget lists, content, and the SDK Behavior Settings fetch.</p><p>The backoff mechanism only reacts to slow answers that succeeded. A failed request (a network error, or an answer that is not a success) follows the retry cool-down described in SDK Storage and Requests. It doesn't start a backoff and isn't counted as one.</p><p>These parameters are configurable via the SDK Behavior settings for the Backoff Mechanism:</p><ul>
<li data-list-item-id="e5a38982a3a354c5f139b261a29586e86">
<code>bom</code>: Enable/disable the backoff mechanism (default: true)</li>
<li data-list-item-id="e09cf7ee0026e7f027c8341de3b02d006">
<code>bom_at</code>: Accepted timeout in seconds (default: 10)</li>
<li data-list-item-id="ea124b3fd64838ce5caf3cec252340166">
<code>bom_rqp</code>: Accepted request queue percentage, as a fraction above 0 and at most 1 (default: 0.5). The dashboard shows it as a percentage, for example 50%, and the server sends it as a fraction.</li>
<li data-list-item-id="ee091314d517bc788d952779f05c18791">
<code>bom_ra</code>: Accepted request age in hours (default: 24)</li>
<li data-list-item-id="e1d274c10f4f997926a27e749dfb1a982">
<code>bom_d</code>: Backoff duration in seconds (default: 60)</li>
</ul><p><code>bom_at</code>, <code>bom_ra</code> and <code>bom_d</code> are whole numbers of at least 1. A value that is out of range or of the wrong type is ignored with a warning, as if the server had not sent it (see SDK Behavior Settings). In the dashboard, operators can pick a preset (Default, Aggressive, Relaxed) or set the values one by one.</p><p><strong>The developer's choice and the server's setting:</strong> <code>disableBackoffMechanism()</code> turns the mechanism off from the start of init, before any server settings have arrived. When the server's settings contain <code>bom</code>, that value wins in both directions: <code>true</code> turns the mechanism on even if the developer turned it off, and <code>false</code> turns it off. When the server's settings don't contain <code>bom</code>, the developer's choice applies.</p><div class="card-grid"><div class="card">
<div class="card-icon"><a href="https://support.countly.com/hc/en-us/articles/9290669873305#h_05JJ9EJ330VBFVZRZEWZYSZT30" target="_blank" rel="noopener noreferrer"><em class="fa-solid fa-users-gear"></em></a></div>
<p class="card-text"><a class="card-link" href="https://support.countly.com/hc/en-us/articles/9290669873305#h_05JJ9EJ330VBFVZRZEWZYSZT30" target="_blank" rel="noopener noreferrer">SDK Behavior Settings</a></p>
</div></div><p>To observe SDK health and how the backoff mechanism is doing, two health check parameters are sent for the backoff mechanism:</p><ul>
<li data-list-item-id="e5fac5dff78aa6cfb8cb98ba63f9a3d0f">
<code>bom</code>: how many times a backoff started (each time is one pause)</li>
<li data-list-item-id="edfd0892743c311dc7a0d7d515c28e50c">
<code>cbom</code>: the longest series of backoffs that followed each other, with no request in between that was answered in time</li>
</ul><p>Both counters are kept across restarts. Once a health check has been delivered, the amount it reported is subtracted from <code>bom</code>, and <code>cbom</code> goes back to 0 if it still holds the reported value. Backoffs counted while the health check was on its way are kept for the next one. For more information about SDK Health Checks see <a href="#h_01HEALTH_CHECK">here</a>.</p><p>For config method <strong>disableBackoffMechanism</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.disableBackoffMechanism()</code></pre><p><strong>Logic:</strong> Disables the backoff mechanism</p><ul>
<li data-list-item-id="e8d0c9af3ef15dc82c5e32e616d552d82">After disabling, the mechanism must not work, unless the server's SDK Behavior Settings turn it on with "bom".</li>
<li data-list-item-id="e84ef8486b199a27346063eb1ed1f8203">It applies from the start of init, also before any server settings have been received.</li>
</ul><h2 id="h_01JRT094QEGTG0BXBN2MTT82D7">SDK Behavior Settings</h2><p>SDK Behavior Settings provide a way for the server to configure the SDK. An operator sets them in the SDK Manager of the dashboard. They decide which features are allowed to work, which internal limits are used, how much data is batched and how often it is sent, and which events and user properties are filtered out.</p><div class="card-grid"><div class="card">
<div class="card-icon"><a href="https://support.countly.com/hc/en-us/articles/30459276723353#h_01HZ7RDSRQ1B93E997YXZMNN9Q" target="_blank" rel="noopener noreferrer"><em class="fa-solid fa-gear"></em></a></div>
<p class="card-text"><a class="card-link" href="https://support.countly.com/hc/en-us/articles/30459276723353#h_01HZ7RDSRQ1B93E997YXZMNN9Q" target="_blank" rel="noopener noreferrer">Product Documentation</a></p>
</div></div><h3 id="h_01JRT094QEGTG0BXBN2MTT82D7_em">Exposed Methods</h3><p id="h_01JRT094QEGTG0BXBN2MTT82D7_em_cm"><strong>Config Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.setSDKBehaviorSettings(sdkBehaviorSettings: String)
CountlyConfig.disableSDKBehaviorSettingsUpdates()</code></pre><h3 id="h_01JRT094QEGTG0BXBN2MTT82D7_id">Implementation Details</h3><p>During init, the SDK applies the behavior settings it already has. At the end of init, it fetches the current settings from the server, stores the answer persistently and reconfigures itself.</p><p>The settings come in layers, and each layer overrides the ones before it:</p><pre class="language-plaintext"><code class="language-plaintext">SDK's Default &lt; Developer's Config &lt; Provided Behavior Settings &lt; Stored Behavior Settings</code></pre><p>SBS = SDK Behavior Settings</p><ul>
<li data-list-item-id="e596d522b0f120efd298953f6561bb9ea">
<strong>Stored behavior settings</strong> are the last valid answer from the server.</li>
<li data-list-item-id="e18d6608a642ee3595982dc2e3e9033be">
<strong>Provided behavior settings</strong> (setSDKBehaviorSettings) stand in for a server answer while nothing is stored, for example on the first launch without internet access. Once the server has answered, they are no longer used.</li>
<li data-list-item-id="ee261fc6a5cafe1993e9510d5c492ccca">A setting that is in the answer replaces the developer's value for it, whether that turns something on or off, or raises or lowers a value.</li>
<li data-list-item-id="e8f9ad32ec25c1cb2871a6516ea905e2a">A setting that is not in the answer, or whose value is invalid, falls back to the developer's config, and without one, to the SDK's default.</li>
</ul><style>
    .browser-table { width: 100% !important; table-layout: fixed; border-collapse: collapse; border: none !important; }
    .browser-table th { text-align: center; border: none !important; font-size: 14px !important; padding: 12px; background: #23ad6a; color: #ffffff; }
    .browser-table th + th { border-left: 1px solid #ddd !important; }
    .browser-table td { text-align: center; border: 1px solid #ddd !important; padding: 10px; font-size: 14px; }
  </style><figure class="wysiwyg-table" style="width: 100%;"><table class="browser-table table--color-header">
<thead><tr>
<th colspan="3"><strong>Init Time Status</strong></th>
<th rowspan="1"><strong>Initial Behavior</strong></th>
</tr></thead>
<tbody>
<tr>
<td>Stored SBS</td>
<td>Provided SBS</td>
<td>Offline Mode</td>
<td></td>
</tr>
<tr>
<td>●</td>
<td></td>
<td></td>
<td>Uses Stored SBS</td>
</tr>
<tr>
<td>●</td>
<td>●</td>
<td></td>
<td>Uses Stored SBS</td>
</tr>
<tr>
<td>●</td>
<td></td>
<td>●</td>
<td>Uses Stored SBS</td>
</tr>
<tr>
<td>●</td>
<td>●</td>
<td>●</td>
<td>Uses Stored SBS</td>
</tr>
<tr>
<td></td>
<td>●</td>
<td></td>
<td>Uses Provided SBS</td>
</tr>
<tr>
<td></td>
<td>●</td>
<td>●</td>
<td>Uses Provided SBS</td>
</tr>
<tr>
<td></td>
<td></td>
<td>●</td>
<td>Uses Developer's Config</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>Uses Developer's Config</td>
</tr>
</tbody>
</table></figure><p>After this initial behavior, the SDK fetches the SDK Behavior Settings again to be up to date and stores the answer. If that request fails or the answer is invalid, it keeps using what it has.</p><p><strong>When the SDK fetches the settings:</strong></p><ul>
<li data-list-item-id="e089f4aa8d7274a974c9ca71995b4c38c">at the end of init;</li>
<li data-list-item-id="e7da88decd40cc9c212072461b674db68">every <code>scui</code> hours while the SDK runs (default: 4 hours). When <code>scui</code> changes, the timer restarts with the new interval;</li>
<li data-list-item-id="ebddbd5b73cf31da48033fab3def748d4">when the app comes back to the foreground and <code>scui</code> hours have passed since the last fetch;</li>
<li data-list-item-id="eab832ddf3fcc037d01578ed76012f323">when the SDK leaves offline mode;</li>
<li data-list-item-id="ed24ecf1cd154395960b7b67ebdebf3d4">after a device ID change, because an answer can carry parts meant for one user (see Networking and Params). After a change without merge, right away. After a change with merge, once the merge request has been sent, because the fetch would otherwise create the new user on the server first (see Remote Config);</li>
<li data-list-item-id="eeaa10839ea6bd70ed83e65fc901845b5">after the server URL or the app key changes (see Changing the Server URL and Changing the App Key).</li>
</ul><p>While offline mode is on (see Device ID Management), the SDK doesn't fetch the settings. The settings themselves never stop the fetch: it still goes out when <code>networking</code> or <code>tracking</code> is off, because otherwise the server could never turn them back on. It is the only request that ignores the networking setting (see Immediate Requests).</p><p><strong>Applying an answer:</strong></p><ul>
<li data-list-item-id="e1e5af2a49e0e3fc64d4dcb36d9067f49">Each valid answer replaces the stored one completely; it is never merged with it. An answer with an empty <code>c</code> is valid and means that the operator set nothing, so every setting goes back to the developer's config or the default.</li>
<li data-list-item-id="e1c2656cd89f17dec8b9ef312dc8d86fd">A value of the wrong type, or outside the valid values in the table under Storage, is ignored with a warning, as if the key were missing.</li>
<li data-list-item-id="efeeabde10a8434599e87bacf98ead075">Keys the SDK doesn't know are ignored, so that a newer server can add settings.</li>
<li data-list-item-id="e3ae74f22a019ebaca6fe35912b99c86e">Changes apply to data recorded from then on. Data that is already queued is not changed.</li>
</ul><p>After fetching the settings, the module must notify dependent components to allow them to reconfigure themselves with the updated settings. The notification mechanism can be implemented as a single function or a callback, allowing features to handle updates themselves. The exact approach depends on SDK design and platform constraints.</p><p>When a setting changes while the SDK runs:</p><ul>
<li data-list-item-id="e043e1111edc251c533e5aaf19510f68c">
<code>tracking</code> off: the SDK records nothing new. Requests already in the queue are still sent.</li>
<li data-list-item-id="ec73866dd9203b7480f1c7f2c229448f6">
<code>networking</code> off: the SDK sends nothing except the behavior settings fetch. It keeps recording and queuing, and sends the queue once networking is back on.</li>
<li data-list-item-id="ea7c8c8d665dc652257d9786a643bf531">
<code>st</code> off: a running session ends normally, and no new session begins (see Sessions).</li>
<li data-list-item-id="eca721d94d9788955cdc9522b832ab065">
<code>ast</code>, <code>avt</code>, <code>acr</code>: automatic session tracking, automatic view tracking and automatic crash reporting start or stop as if the developer had configured them that way. With <code>ast</code> off, sessions follow the app's own session calls.</li>
<li data-list-item-id="ed82df88f77542453bc9334a9619017cb">
<code>cr</code>: the consent requirement turns on or off, which acts like removing or giving consent (see User Consent).</li>
<li data-list-item-id="eadfad51384519a0f5ec8e364fc33cb98">
<code>lt</code> off: location tracking stops, and sessions carry an empty location. <code>lt</code> on: location tracking works, also when the app turned it off with disableLocation. Without the key, the app's own choice applies (see Recording Location).</li>
<li data-list-item-id="e3d5ffc7fbb66c24b2870482140306824">
<code>scui</code>: the fetch timer restarts with the new interval.</li>
<li data-list-item-id="e075d5a220e5b57a04c24b678fffef38a">Limits, queue sizes and intervals: they apply to data recorded from then on (see SDK Internal Limits, SDK Storage and Requests, Content Zone and Backoff Mechanism).</li>
</ul><p>For config method <strong>setSDKBehaviorSettings</strong>:</p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.setSDKBehaviorSettings(sdkBehaviorSettings: String)</code></pre><p><strong>Valid values</strong></p><ul>
<li data-list-item-id="ea454fc185a4b7f7b8025e50e48c25f6d">A JSON object in the same format as the server's answer (see Networking and Params), for example an answer copied from the server: <code>{"v":2,"t":1742459739383,"c":{"tracking":true,"lkl":64}}</code>
</li>
<li data-list-item-id="e4b64ca5062513b03da90d53efe5d0cdb">An empty or invalid value is ignored with a warning, and init continues.</li>
</ul><p><strong>Logic:</strong> In some cases, the behavior settings may not be applied on the app's first run, or the app might temporarily lack internet connectivity. Therefore, providing the behavior settings through a dedicated configuration function becomes necessary.</p><ul>
<li data-list-item-id="e6066eb8c3186413ab560a1f31a5b4437">They are used only while no answer from the server is stored, and they are checked like a server answer.</li>
<li data-list-item-id="ea9639084234b85286fb6b076dab7c145">After the SDK behavior settings are supplied, they are among the first components processed during SDK initialization. Relevant parts of the system are notified of any changes before the rest of the initialization continues.</li>
</ul><p>For config method <strong>disableSDKBehaviorSettingsUpdates</strong>:</p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.disableSDKBehaviorSettingsUpdates()</code></pre><p><strong>Logic:</strong> By default, SDKs fetch the behavior settings from the server. However, in some cases, network traffic may increase due to unintended factors. This configuration method disables behavior settings requests to help mitigate such issues.</p><ul><li data-list-item-id="e7a0df84edc75594059d6878d1f67b14e">After SDK behavior settings updates are disabled, only the fetch requests stop.</li></ul><p>The SDK still reads the stored behavior settings and the provided behavior settings.</p><p>The feature exposes an internal interface, for example ConfigurationProvider, through which the other components read the settings in effect: one getter per key of the settings table under Storage, typed like its values (for example <code>Boolean getNetworkingEnabled()</code> for "networking", <code>Integer getRequestQueueSize()</code> for "rqs", <code>Double getBOMRQPercentage()</code> for "bom_rqp"). The filters are read as one FilterList per category (eb/ew, upb/upw, sb/sw, esb/esw), and the journey triggers as sets of names (jte, jtv). Getters that only the feature itself uses may stay internal.</p><p>Listing Filters are key-value pairs that use either a blacklist or whitelist approach. Blacklist means the listed values are blocked, whitelist means only the listed values are allowed. An empty list is ignored, as if it were missing. If a category has both a non-empty blacklist and a non-empty whitelist, the blacklist applies.</p><p>The filters apply only to the app's own data: custom events, their segmentation, and custom user properties. The SDK's internal events (event keys starting with "[CLY]_") and the named user properties (such as name, email or picture) are never filtered. Names are matched exactly, including their case.</p><p>The FilterList structure contains:</p><pre class="language-plaintext"><code class="language-plaintext">FilterList {
  filterList: the set/map of filter values
  isWhitelist: boolean - false for blacklist, true for whitelist
}</code></pre><p>Event Segmentation Filters (esb/esw) are structured as a JSON object where each key is an event name and each value is a JSON array of segmentation keys to filter for that specific event.</p><p>Journey Trigger Events (jte) is a JSON array of event keys that trigger a content zone refresh when recorded. Only custom events are affected by this. When one of these events is recorded, the SDK sends the queued events right away and, once they have been delivered, asks for content. If no content is shown, it asks again, up to 3 tries in total, 1 second apart.</p><p>Journey Trigger Views (jtv) is a JSON array of view names. When the SDK records a view event ("[CLY]_view") whose name is in the list, it does the same as for a journey trigger event.</p><p>Filter Application Logic:</p><pre class="language-plaintext"><code class="language-plaintext">Event filter (eb/ew):
- Applied before recording any custom event. If the event name is filtered out, the event is dropped entirely.
- Whitelist: event is allowed only if its name is in the list
- Blacklist: event is blocked if its name is in the list
- Empty filter list = no filtering (everything allowed)

User property filter (upb/upw):
- Applied before recording any custom user property, including property modifiers. If the property key is filtered out, it is not sent.
- Same whitelist/blacklist logic as event filter

Segmentation filter (sb/sw):
- Applied to the segmentation of every custom event before recording. Filtered keys are removed from segmentation.
- Whitelist: only keys in the list are kept
- Blacklist: keys in the list are removed
- Empty filter list = no filtering

Event segmentation filter (esb/esw):
- Applied per-event. Each event name maps to a set of segmentation keys to filter.
- If no rule exists for a specific event name, all segmentation is allowed for that event.
- Same whitelist/blacklist logic as segmentation filter</code></pre><h3 id="h_01JRT094QEGTG0BXBN2MTT82D7_id_nap">Networking and Params</h3><p>Behavior settings fetch request has 1 parameter of its own:</p><pre class="language-plaintext"><code class="language-plaintext">method: this is always "sc"</code></pre><p>method parameter is always sent with behavior settings fetch request. The request also carries the common parameters, such as app_key, device_id, sdk_name and sdk_version (see SDK Storage and Requests), and the checksum when a salt is set (see Security and Privacy).</p><p>Behavior settings fetch request is sent to the "/o/sdk" endpoint.</p><p>Behavior settings fetch requests are directly sent to the server, they will not be added to the request queue, and the backoff mechanism doesn't hold them back.</p><pre class="language-plaintext"><code class="language-plaintext"># Common way to send
curl --request POST \
  --url 'https://YOUR_SERVER/o/sdk' \
  --data 'method=sc'</code></pre><p>Response would look like this:</p><pre class="language-plaintext"><code class="language-plaintext">{
  "v": 2,
  "t": 1742459739383,
  "c": {
    "tracking": false,
    "networking": false,
    // ...
  }
}</code></pre><p>Which are:</p><p>v - schema version<br>t - timestamp of the answer<br>c - config object (key value pairs)</p><p>A valid answer is a JSON object with a numeric <code>v</code>, a numeric <code>t</code> and an object <code>c</code>, which may be empty. The SDK doesn't depend on the value of <code>v</code>.</p><p>The answer can carry other top-level keys that belong to other features, for example <code>lg</code> (see <a href="#h_01SDK_LOG_GATHERING" target="_self">Log Gathering</a>) or <code>ct</code> (see <a href="#h_01CONNECTION_TEST" target="_self">Connection Test</a>). Such keys are meant for the current user only: they are read from a live answer and never stored. An SDK that doesn't support them ignores them, and it never rejects an answer because of an extra top-level key.</p><h3 id="h_01JRT094QEGTG0BXBN2MTT82D7_id_s">Storage</h3><p>The newly fetched answer replaces the stored one as long as it is valid. Values are stored in their original format, as received in the answer. The stored answer belongs to the SDK instance, like the rest of its storage.</p><p>Here is the full list of settings, with their defaults and valid values:</p><style>
    .browser-table { width: 100% !important; table-layout: fixed; border-collapse: collapse; border: none !important; }
    .browser-table th { text-align: center; border: none !important; font-size: 14px !important; padding: 12px; background: #23ad6a; color: #ffffff; }
    .browser-table th + th { border-left: 1px solid #ddd !important; }
    .browser-table td { text-align: center; border: 1px solid #ddd !important; padding: 10px; font-size: 14px; }
  </style><figure class="wysiwyg-table" style="width: 100%;"><table class="browser-table table--color-header">
<thead><tr>
<th><strong>Feature Name</strong></th>
<th><strong>Key</strong></th>
<th><strong>Default Val</strong></th>
<th><strong>Valid Values</strong></th>
</tr></thead>
<tbody>
<tr>
<td>Allow all tracking</td>
<td>tracking</td>
<td>TRUE</td>
<td>true or false</td>
</tr>
<tr>
<td>Allow sending requests</td>
<td>networking</td>
<td>TRUE</td>
<td>true or false</td>
</tr>
<tr>
<td>Request queue size</td>
<td>rqs</td>
<td>1000 requests</td>
<td>whole number, at least 1</td>
</tr>
<tr>
<td>Event queue size (or batch)</td>
<td>eqs</td>
<td>100 events</td>
<td>whole number, at least 1</td>
</tr>
<tr>
<td>Session update interval</td>
<td>sui</td>
<td>60 seconds</td>
<td>whole number, at least 1</td>
</tr>
<tr>
<td>Allow session tracking</td>
<td>st</td>
<td>TRUE</td>
<td>true or false</td>
</tr>
<tr>
<td>Automatic session tracking</td>
<td>ast</td>
<td>TRUE</td>
<td>true or false</td>
</tr>
<tr>
<td>Allow crash tracking</td>
<td>crt</td>
<td>TRUE</td>
<td>true or false</td>
</tr>
<tr>
<td>Automatic crash reporting</td>
<td>acr</td>
<td>FALSE</td>
<td>true or false</td>
</tr>
<tr>
<td>Allow location tracking</td>
<td>lt</td>
<td>TRUE</td>
<td>true or false</td>
</tr>
<tr>
<td>Allow view tracking</td>
<td>vt</td>
<td>TRUE</td>
<td>true or false</td>
</tr>
<tr>
<td>Automatic view tracking</td>
<td>avt</td>
<td>FALSE</td>
<td>true or false</td>
</tr>
<tr>
<td>Key length limit</td>
<td>lkl</td>
<td>128 chars</td>
<td>whole number, at least 1</td>
</tr>
<tr>
<td>Value size limit</td>
<td>lvs</td>
<td>256 chars</td>
<td>whole number, at least 1</td>
</tr>
<tr>
<td>Segmentation values count limit</td>
<td>lsv</td>
<td>100 key/values</td>
<td>whole number, at least 1</td>
</tr>
<tr>
<td>Breadcrumb count limit</td>
<td>lbc</td>
<td>100 breadcrumbs</td>
<td>whole number, at least 1</td>
</tr>
<tr>
<td>Stack trace line count limit</td>
<td>ltlpt</td>
<td>30 lines</td>
<td>whole number, at least 1</td>
</tr>
<tr>
<td>Stack trace line length limit</td>
<td>ltl</td>
<td>200 chars</td>
<td>whole number, at least 1</td>
</tr>
<tr>
<td>Allow custom event tracking</td>
<td>cet</td>
<td>TRUE</td>
<td>true or false</td>
</tr>
<tr>
<td>Enter Content Zone after init</td>
<td>ecz</td>
<td>FALSE</td>
<td>true or false</td>
</tr>
<tr>
<td>Content Zone request interval</td>
<td>czi</td>
<td>30 seconds</td>
<td>whole number, at least 15</td>
</tr>
<tr>
<td>Consent required</td>
<td>cr</td>
<td>FALSE</td>
<td>true or false</td>
</tr>
<tr>
<td>Server config update interval</td>
<td>scui</td>
<td>4 hours</td>
<td>whole number, at least 1</td>
</tr>
<tr>
<td>Allow Refresh Content Zone</td>
<td>rcz</td>
<td>TRUE</td>
<td>true or false</td>
</tr>
<tr>
<td>Drop old request time</td>
<td>dort</td>
<td>0 (disabled)</td>
<td>whole number of hours, 0 or more</td>
</tr>
<tr>
<td>Backoff mechanism enabled</td>
<td>bom</td>
<td>TRUE</td>
<td>true or false</td>
</tr>
<tr>
<td>Backoff mechanism accepted timeout</td>
<td>bom_at</td>
<td>10 seconds</td>
<td>whole number, at least 1</td>
</tr>
<tr>
<td>Backoff mechanism request queue %</td>
<td>bom_rqp</td>
<td>0.5</td>
<td>above 0 and at most 1</td>
</tr>
<tr>
<td>Backoff mechanism request age</td>
<td>bom_ra</td>
<td>24 hours</td>
<td>whole number, at least 1</td>
</tr>
<tr>
<td>Backoff mechanism duration</td>
<td>bom_d</td>
<td>60 seconds</td>
<td>whole number, at least 1</td>
</tr>
<tr>
<td>User property cache limit</td>
<td>upcl</td>
<td>100</td>
<td>whole number, at least 1</td>
</tr>
<tr>
<td>Event blacklist</td>
<td>eb</td>
<td>[] (empty)</td>
<td>JSON array of event names</td>
</tr>
<tr>
<td>Event whitelist</td>
<td>ew</td>
<td>[] (empty)</td>
<td>JSON array of event names</td>
</tr>
<tr>
<td>User property blacklist</td>
<td>upb</td>
<td>[] (empty)</td>
<td>JSON array of property keys</td>
</tr>
<tr>
<td>User property whitelist</td>
<td>upw</td>
<td>[] (empty)</td>
<td>JSON array of property keys</td>
</tr>
<tr>
<td>Segmentation blacklist</td>
<td>sb</td>
<td>[] (empty)</td>
<td>JSON array of segmentation keys</td>
</tr>
<tr>
<td>Segmentation whitelist</td>
<td>sw</td>
<td>[] (empty)</td>
<td>JSON array of segmentation keys</td>
</tr>
<tr>
<td>Event segmentation blacklist</td>
<td>esb</td>
<td>{} (empty)</td>
<td>JSON object: event name to JSON array of segmentation keys</td>
</tr>
<tr>
<td>Event segmentation whitelist</td>
<td>esw</td>
<td>{} (empty)</td>
<td>JSON object: event name to JSON array of segmentation keys</td>
</tr>
<tr>
<td>Journey trigger events</td>
<td>jte</td>
<td>[] (empty)</td>
<td>JSON array of event names</td>
</tr>
<tr>
<td>Journey trigger views</td>
<td>jtv</td>
<td>[] (empty)</td>
<td>JSON array of view names</td>
</tr>
</tbody>
</table></figure><p>The defaults of <code>ast</code>, <code>avt</code> and <code>acr</code> are the SDK's own defaults: automatic sessions on, automatic views and automatic crash reporting off. When the developer configured them differently, the developer's config applies until the server sends the key.</p><h3 id="h_01JRT094QEGTG0BXBN2MTT82D7_id_c">Consent</h3><p>This feature does not need any consent. The SDK fetches and applies the settings even while consent is required and none is given.</p><h2 id="h_01HEALTH_CHECK">Health Checks</h2><p>The SDK Health Monitoring feature automatically tracks internal SDK health indicators and reports them to the server once per SDK initialization (in browser SDKs, once per visit). This gives server-side visibility into whether the SDK is operating correctly: whether requests are succeeding, whether the backoff mechanism is being triggered excessively, whether any internal warnings or errors have occurred since the last successful report, how the app and the SDK call the SDK's features (method usage), and which known problems occurred (log codes).</p><p>The health check tracking, serialization, deserialization, and request logic should be contained within an independent, self-contained module that can be easily tested in isolation.</p><h3 id="h_01HEALTH_CHECK_EXPOSED_METHODS">Exposed Methods</h3><p><strong>Config Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.disableHealthCheck()</code></pre><p>There are no instance methods for this feature. Health monitoring is fully automatic and does not expose any runtime API to the developer.</p><h3 id="h_01HEALTH_CHECK_IMPL_DETAILS">Implementation Details</h3><p>For config method <strong>disableHealthCheck</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.disableHealthCheck()</code></pre><p><strong>Logic:</strong> Disables the SDK health check feature entirely.</p><ul>
<li data-list-item-id="e99aba77a41c3150e45583dffdcddeec4">No health check request will be sent during SDK initialization.</li>
<li data-list-item-id="e90b43380be936fe899490d0e72678904">The internal health counter object is still created and counters still accumulate, but no report is sent to the server.</li>
<li data-list-item-id="e33366d66e0d75455e976e22dc0019e5a">This is a permanent setting for the lifetime of the SDK instance.</li>
</ul><p>For internal behavior <strong>sendHealthCheck</strong></p><p>Triggered automatically after SDK init completes (initFinished lifecycle hook). Browser SDKs send it once per visit instead, see General Information.</p><p><strong>Logic:</strong> Sends a single immediate (out-of-queue) health check request to the /i endpoint.</p><ul>
<li data-list-item-id="ec4fbfc1553e9da9ab6c0269de712f624">Aborted if health check is disabled via config.</li>
<li data-list-item-id="e30fafa80a7ca6337e53092606c0e719f">Aborted if offline mode is active. It is then sent when the SDK leaves offline mode.</li>
<li data-list-item-id="e2c5f83f5c2558fa0579e536ff989ff1a">Aborted if networking is disabled by the SDK Behavior Settings. The counters wait for the next SDK initialization.</li>
<li data-list-item-id="eecef8b49867caa070427e3c929eeddcc">Aborted if a health check has already been sent in this SDK lifecycle.</li>
<li data-list-item-id="e4a3f80b7a78b94901e02c97d2859b86f">Marks the health check as sent (one-shot flag).</li>
<li data-list-item-id="e7c1b0a36b592e8a00409ea7a0bc14b64">Prepares device metrics containing only the app version (with metric override support), only while the "metrics" consent allows it (see Device Metrics).</li>
<li data-list-item-id="ea73a02f1358197f88152da956eef474d">Prepares the request data: the base request parameters (see Making Requests) and the metrics.</li>
<li data-list-item-id="e84ee4d4e6eaf27bf15c45e0fcab4ad58">Takes a snapshot of the health counters and keeps it until the request completes.</li>
<li data-list-item-id="e4ca1124abd3a0eef9616a983399e4e18">Appends the serialized snapshot as the &amp;hc param.</li>
<li data-list-item-id="e4b716110a830d8adebb2f2bda58d8034">Creates a connection processor and reads the current networking-enabled state.</li>
<li data-list-item-id="ea59567c293aabce20063f7548ee23dcf">Sends the request via the immediate request mechanism (not the request queue).</li>
<li data-list-item-id="ef1b7643eb75665007dd15e727f79e881">On a successful answer, by the same rule as for queued requests (a 2xx status and a JSON object with a "result" key):<ul><li data-list-item-id="eb5f1f817c66614a5acf0920c62f3f8fc">The reported amounts are taken away from the counters (clearSentValues(snapshot)). What was counted while the request was on the way stays for the next health check.</li></ul>
</li>
<li data-list-item-id="e04ccbec279203af1ad678e2a721aa3a6">On a network failure, no answer, a status outside 2xx, or an answer without "result". A 400 "App does not exist", the answer to a wrong app key or salt, is a failure too, so the counters that show the problem are kept:<ul>
<li data-list-item-id="ec92e28e440038db3062f9efd9ff31345">Counters are retained in memory and storage.</li>
<li data-list-item-id="e3084811939aaa6b8bbba2471a3e16db1">They will be re-sent on the next SDK initialization.</li>
</ul>
</li>
</ul><p>For internal behavior <strong>counter accumulation</strong></p><p>The health check module should expose the following methods for tracking. These are called by other SDK modules during normal operation:</p><p><code>logWarning()</code></p><ul>
<li data-list-item-id="e3095b09a134360f5ef5d73149ba483fc">Increments the warning log counter ("wl") by 1.</li>
<li data-list-item-id="eb2a7398d5da8692ee6651ab3cb6ec317">Called whenever the SDK emits an internal warning-level log entry, whether or not logging is enabled. Entries logged before the module exists are counted once it does.</li>
</ul><p><code>logError()</code></p><ul>
<li data-list-item-id="e390d575fd569cc388122328052e4003c">Increments the error log counter ("el") by 1.</li>
<li data-list-item-id="e0f1b671a4ba21a4d91f3134aa004c24e">Called whenever the SDK emits an internal error-level log entry, whether or not logging is enabled. Entries logged before the module exists are counted once it does.</li>
</ul><p><code>logFailedNetworkRequest(statusCode: integer, errorResponse: string)</code></p><ul>
<li data-list-item-id="e360fdaa12cc8fd4c60f56a0ab683e66f">Called when the server answers a request from the request queue with a failure. A request that fails without an answer, such as without a connection, changes nothing.</li>
<li data-list-item-id="eb48932b1aa857f3fdcf3db6a0e467199">Records the HTTP status code of a failed request ("sc").<ul><li data-list-item-id="e4a652c42695d4a4b1de425dbc567e561">Status code must be &gt; 0 and &lt; 1000.</li></ul>
</li>
<li data-list-item-id="ef577b7021700a8a869878a78f28ed26e">Records the error response body ("em") as plain text, truncated to 1000 characters if longer.</li>
<li data-list-item-id="e595c18bb670f667d141c6b8ce6209538">Only the most recent failed request is stored; previous values are overwritten.</li>
</ul><p><code>logBackoffRequest()</code></p><ul>
<li data-list-item-id="e100eaa1580f0c9fb5455723ebec84b78">Increments the backoff counter ("bom") by 1: one more pause.</li>
<li data-list-item-id="e1f087bf78b5eec5bef7705d5d9538a6c">Increments a temporary consecutive backoff run counter by 1, then raises "cbom" to the run counter when the run counter is higher. "cbom" is therefore always up to date, and nothing else has to end a run to update it.</li>
<li data-list-item-id="ebf8f4cff72b1037faec1f350c13da6f6">Records log code w320, and also w321 when the run counter was above 0 before this backoff.</li>
<li data-list-item-id="ebfd171ef986e2f41903c99f04ed9117a">The run counter is kept in memory only, like the backoff pause: a restart ends the run.</li>
<li data-list-item-id="e763f1e4e7d3f652f2609debfac325c79">Called when a request is backed off, excluding immediate requests.</li>
</ul><p><code>logConsecutiveBackoffRequest()</code></p><ul>
<li data-list-item-id="e83d34ec5fca6646355b5fa4d197e8914">Resets the temporary consecutive backoff run counter to 0, which ends the run.</li>
<li data-list-item-id="e84fccaa75f0a40e0034fa39675fd4d73">Called when a request completes without backing off. Excludes immediate requests.</li>
<li data-list-item-id="e16372e23987eb05477b03a777c6cedb6">Only a request answered in time ends a run; saving the state does not (see saveState).</li>
</ul><p><code>recordUsage(area: string, method: string)</code></p><ul>
<li data-list-item-id="eab5ef62401fd2e58b30ede19bab8774f">Adds 1 to the method usage count ("fu") of the method in its feature area.</li>
<li data-list-item-id="edaa54bcabbd0ab2b2260a0222985fcad">Ignored when the area or the method is empty, and while crash handling stops recording (see crash handling).</li>
<li data-list-item-id="e07f6c034b0cdab85200f00efeef6d6a5">A count stops growing at 65535 until it is reported.</li>
<li data-list-item-id="e4ef4e2423e20634b01367511b597b316">Called at the public entry point of every method listed under method usage.</li>
<li data-list-item-id="e85683c662b02ca10083917aec1f08f23">Ignored while consent is required and the feature of the area has no consent, see Consent.</li>
</ul><p><code>recordLogCode(code: string, area?: string)</code></p><ul>
<li data-list-item-id="e1812e74eac0ea68b784e51ea6d563487">Adds 1 to the count of the log code ("lc").</li>
<li data-list-item-id="e7a5427a583f6c7f856bbf3370cd8790c">Ignored when the code is empty, and while crash handling stops recording.</li>
<li data-list-item-id="e0ec8df03c3eee7ebdbad752ff1b37981">A code that a public method of a feature area records passes that area, and is then ignored while the area's feature has no consent, like recordUsage.</li>
<li data-list-item-id="eb9b03b0ed2d025e5ab5fd37e8bb47123">A count stops growing at 65535 until it is reported.</li>
<li data-list-item-id="e922b641e2be93f4160fbb4e6a8074b07">Called next to the log line of the condition, see log codes.</li>
</ul><p>For internal behavior <strong>method usage</strong></p><p>What the app and the SDK call, per feature area. Counted at the public entry point of the method, before server configuration or any other check that may end up ignoring the call, but only while the feature of the area has consent.</p><p><strong>Keys:</strong> <code>"fu": { "&lt;area&gt;": { "&lt;method&gt;[:a][:d]": &lt;count&gt; } }</code></p><ul>
<li data-list-item-id="e28f8dbb44a7d1da398cd7dd2381d4d2b">Area and method names use letters, digits and "_", 1 to 40 characters. The server drops any other key.</li>
<li data-list-item-id="e8721be7f35d199831136fbb9227efaf6">":a" marks a call the SDK made by itself, for example for automatic session or view tracking. A call the app made carries no modifier.</li>
<li data-list-item-id="ee03b7833723e9c0feaf95d0491e988df">":d" marks a call of a deprecated method. The method part is then the deprecated method's own name, for example "views" / "recordView:d", so the dashboard can name the call to replace.</li>
<li data-list-item-id="e03a5b16befc32d9d1985011d8ee0a5f9">When both apply, they are written in this order: ":a:d".</li>
</ul><p><strong>Areas and methods</strong></p><figure class="wysiwyg-table" style="width: 100%;"><table class="browser-table table--color-header">
<thead><tr>
<th>Area</th>
<th>Method</th>
<th>What is counted</th>
</tr></thead>
<tbody>
<tr>
<td>sessions</td>
<td>begin, update, end</td>
<td>the manual session calls of the app</td>
</tr>
<tr>
<td>sessions</td>
<td>begin:a, update:a, end:a</td>
<td>the sessions the SDK begins, updates and ends by itself: automatic session tracking, the update timer of the hybrid mode, SDK behavior settings turning automatic sessions on or off</td>
</tr>
<tr>
<td>events</td>
<td>record</td>
<td>every recordEvent call of the app, once, whichever convenience form it uses. Not counted for the events the SDK records itself (reserved events, content events) and not for the event an ended timed event records</td>
</tr>
<tr>
<td>events</td>
<td>start, end, cancel</td>
<td>startEvent, endEvent, cancelEvent</td>
</tr>
<tr>
<td>views</td>
<td>start</td>
<td>startView</td>
</tr>
<tr>
<td>views</td>
<td>startAuto</td>
<td>startAutoStoppedView</td>
</tr>
<tr>
<td>views</td>
<td>stop</td>
<td>stopViewWithName, stopViewWithID</td>
</tr>
<tr>
<td>views</td>
<td>stopAll</td>
<td>stopAllViews</td>
</tr>
<tr>
<td>views</td>
<td>pause, resume</td>
<td>pauseViewWithID, resumeViewWithID</td>
</tr>
<tr>
<td>views</td>
<td>start:a</td>
<td>a view automatic view tracking starts</td>
</tr>
<tr>
<td>crashes</td>
<td>record</td>
<td>every manual exception or error record call</td>
</tr>
<tr>
<td>crashes</td>
<td>log</td>
<td>a breadcrumb the app records</td>
</tr>
<tr>
<td>crashes</td>
<td>clear</td>
<td>clearing the breadcrumbs</td>
</tr>
<tr>
<td>crashes</td>
<td>record:a</td>
<td>an automatically detected crash the SDK reports, see crash handling</td>
</tr>
</tbody>
</table></figure><p><strong>Rules</strong></p><ul>
<li data-list-item-id="e4bfec9c55c26605440d642eae25ccc7a">Only the methods listed here are counted, under the names used here in every SDK. A new area or method is added to this list before an SDK sends it.</li>
<li data-list-item-id="e68db5b15f92b2d15a9e7671218044da1">The server pairs the calls that open something with the calls that close it: events start with end and cancel, views start with stop and stopAll, sessions begin with end. Count every closing call the SDK offers, otherwise the dashboard reports work that was started and never ended.</li>
<li data-list-item-id="e2264f39c8bf0d25dd0e2725cdb8262e2">Count a call once, where the app or the SDK enters the feature. A public method that calls another public method internally counts only the one that was called.</li>
</ul><p>For internal behavior <strong>log codes</strong></p><p>Known problems, counted where the SDK detects them, next to the log line that reports them.</p><p><strong>Keys:</strong> <code>"lc": { "&lt;code&gt;": &lt;count&gt; }</code></p><ul>
<li data-list-item-id="ef9010fd9c7e35f6904ca558a6e66ff2f">A code is a level letter ("e" error, "w" warning) and three digits, for example "w740". The letter is the level of the log line the condition writes (see Log Levels). The number means the same condition in every SDK. The hundreds group the topic: 1xx init and configuration, 2xx data limits, 3xx network and requests, 4xx consent, 5xx storage, 6xx device ID, 7xx feature misuse, 9xx internal.</li>
<li data-list-item-id="ef84407cf19444f00c7bb69dd539a985e">Only a condition that writes a warning or an error, and that a running SDK can report, has a code. Two kinds have none: conditions that stop the SDK from starting, such as a missing or invalid server URL or app key at init, because an SDK that did not start sends no health check; and failed requests, which the health check reports in "sc" and "em".</li>
<li data-list-item-id="e86122f1b57ee7a7b67401423c6a059de">Record a code once per occurrence. A drop of several requests or events at once counts each of them.</li>
<li data-list-item-id="ea893d96583f7809b326f7228c4230289">Record only the codes listed below. A new condition gets a new number here first. A number is never reused for another condition once a released SDK has sent it.</li>
<li data-list-item-id="e766ad4cdc021322aed7ba911ee79767a">A code can carry a detail suffix that names where it fired: "-", an area letter and the two digit position of the method in the area's list, for example "w202-v01" for a value truncated in startView. The lists only ever grow at the end:<ul>
<li data-list-item-id="e8010eabb80e392a3576a7ec4337903a5">"s" sessions: 01 begin, 02 update, 03 end</li>
<li data-list-item-id="e86b9068e8e6e632339e36dd26e85d487">"e" events: 01 record, 02 start, 03 end, 04 cancel</li>
<li data-list-item-id="ec58af5504c9f05c9b180c86ecf63d33c">"v" views: 01 start, 02 startAuto, 03 stop, 04 stopAll, 05 pause, 06 resume</li>
<li data-list-item-id="ec04930ce34c6c0f20c7f29121754cbd7">"c" crashes: 01 record, 02 log, 03 clear</li>
</ul>
</li>
</ul><p><strong>Codes</strong></p><figure class="wysiwyg-table" style="width: 100%;"><table class="browser-table table--color-header">
<thead><tr>
<th>Code</th>
<th>Record when</th>
</tr></thead>
<tbody>
<tr>
<td>w101</td>
<td>a public method is called before the SDK is initialized, and the call is ignored (browser SDKs queue such calls instead, so they record nothing)</td>
</tr>
<tr>
<td>e102</td>
<td>changeServerUrl gets a missing or invalid URL, and the change is ignored. With certificate pinning configured, an "http" URL is invalid too</td>
</tr>
<tr>
<td>e103</td>
<td>changeAppKey gets a missing or invalid app key, and the change is ignored</td>
</tr>
<tr>
<td>w110</td>
<td>init is called again after the SDK was started, and the call is ignored</td>
</tr>
<tr>
<td>w120</td>
<td>a deprecated config option or method is used</td>
</tr>
<tr>
<td>w121</td>
<td>a config option or a server setting has an invalid value, which is ignored</td>
</tr>
<tr>
<td>e130</td>
<td>push is enabled, but none of the push services the platform supports (for example FCM or HMS) is in the app, so push does not start</td>
</tr>
<tr>
<td>w201</td>
<td>a key is longer than the key length limit and is cut</td>
</tr>
<tr>
<td>w202</td>
<td>a value is longer than its length limit and is cut</td>
</tr>
<tr>
<td>w203</td>
<td>a map has more entries than its limit, and the extra entries are dropped</td>
</tr>
<tr>
<td>w205</td>
<td>an error text or a stack trace is longer than its limit and is cut</td>
</tr>
<tr>
<td>w206</td>
<td>a segmentation value has an unsupported type and is removed</td>
</tr>
<tr>
<td>w310</td>
<td>the request queue is full, and the oldest requests are dropped</td>
</tr>
<tr>
<td>w320</td>
<td>a backoff starts, because the server answered slowly</td>
</tr>
<tr>
<td>w321</td>
<td>a backoff starts while a run of backoffs is going on, with no request answered in time since the previous one. Counted in addition to w320</td>
</tr>
<tr>
<td>w330</td>
<td>a request is dropped because it is older than the drop age</td>
</tr>
<tr>
<td>w402</td>
<td>a consent call names no feature, or a feature the SDK does not know, and the call or that name is ignored</td>
</tr>
<tr>
<td>e501</td>
<td>storage is unavailable, or a write fails</td>
</tr>
<tr>
<td>w502</td>
<td>a storage fallback is used, for example cookies in a browser</td>
</tr>
<tr>
<td>e503</td>
<td>stored data can not be read and is reset, for example a stored health check state that is not valid JSON</td>
</tr>
<tr>
<td>w504</td>
<td>a crash report file can not be read, written or deleted</td>
</tr>
<tr>
<td>w505</td>
<td>the SDK Behavior Settings turn tracking off, so a call that would record data is ignored</td>
</tr>
<tr>
<td>w601</td>
<td>a device ID call gets a missing or invalid ID, and the call is ignored</td>
</tr>
<tr>
<td>w700</td>
<td>a call is ignored, or a value in it is not used, because a value is missing or invalid, in a case without a code of its own</td>
</tr>
<tr>
<td>w701</td>
<td>an event is recorded with a missing or empty key</td>
</tr>
<tr>
<td>w710</td>
<td>a view is started with a missing or empty name</td>
</tr>
<tr>
<td>w720</td>
<td>endEvent is called for a key that is not running</td>
</tr>
<tr>
<td>w721</td>
<td>cancelEvent is called for a key that is not running</td>
</tr>
<tr>
<td>w722</td>
<td>startEvent is called for a key that is already running</td>
</tr>
<tr>
<td>w730</td>
<td>a view that does not exist is stopped, paused, resumed or segmented, for example with a view ID from before a device ID change</td>
</tr>
<tr>
<td>w731</td>
<td>a paused view is paused again, or a view that is not paused is resumed</td>
</tr>
<tr>
<td>w740</td>
<td>a manual session or view call is ignored because the SDK tracks it automatically, for example updateSession in hybrid mode</td>
</tr>
<tr>
<td>w750</td>
<td>an event's count is below 1, its duration is negative, or its timestamp is 0 or less, so that value is ignored and its default is used</td>
</tr>
<tr>
<td>w760</td>
<td>a manual session call is out of order and ignored: beginSession while a session is running, or updateSession or endSession without one</td>
</tr>
<tr>
<td>e901</td>
<td>an unexpected internal error is caught in a public method</td>
</tr>
</tbody>
</table></figure><p>For internal behavior <strong>crash handling</strong></p><p>Reporting an automatically detected crash can run inside a signal handler, where queuing work, taking locks or allocating memory can deadlock the dying app.</p><p><strong>Logic</strong></p><ul>
<li data-list-item-id="e64cd9142317dd2bc9dd12d0ac6471737">As soon as the crash handler starts reporting an automatically detected crash, recordUsage and recordLogCode do nothing, so the code the crash report runs (truncating its segmentation, queuing the report) never calls into the health check module. Lift this when crash reporting is started again and on halt, since an app can survive a reported crash through a handler of its own.</li>
<li data-list-item-id="efd33cd979e0f7e56ff420aa6655b7e09">The crash itself is counted without the health check module: as a plain number kept with the data the crash report persists anyway (the request queue on iOS), written by the save the crash report makes. On the next start the health check module adds that number to "crashes" / "record:a" and sets it back to 0, see initialization.</li>
<li data-list-item-id="ed9ce5c6f2dbbd4b49d28e1bc83e46766">A crash report a separate crash library captured and the SDK processes on the next start (for example PLCrashReporter) is counted with recordUsage("crashes", "record:a") when it is sent.</li>
</ul><p>For internal behavior <strong>saveState / clearSentValues / clearAndSave</strong></p><p><code>saveState()</code></p><ul>
<li data-list-item-id="e815287e59452ef86deea50fe05ea1859">Leaves the current backoff run going: "cbom" already holds the longest run (see logBackoffRequest), so a save at any moment, on the update timer too, can not shorten it.</li>
<li data-list-item-id="e8d9d2c777bfa0e0e6fa4389d7759b97e">Serializes all current counter values to a JSON object, the method usage ("MU") and log code ("LC") counts included.</li>
<li data-list-item-id="ed2fb626978c4385a171df017fb1f463c">Persists the JSON string to the platform key-value store.</li>
<li data-list-item-id="e5bbf3bcbb8516e9b47a715b1cba6ce04">Called on platform-specific app lifecycle events (e.g. activity stop, update timer, session end) to survive process death.</li>
</ul><p><code>clearSentValues(snapshot)</code></p><ul>
<li data-list-item-id="e93daa43a021be419ab9873c033e3b75b">Called after a successful health check server acknowledgement, with the snapshot the request was built from.</li>
<li data-list-item-id="e8c51505e46d9718d0e36261cb1eb2fd2">Takes the reported amount away from "el", "wl", "bom", every method usage count and every log code count. A count that reaches 0 is removed.</li>
<li data-list-item-id="e284ddef6600f60af04ae85c25e10d1a5">Sets "sc" and "em" back to -1 and "" only while they still hold the reported values, so a request that failed after the snapshot is kept.</li>
<li data-list-item-id="e25b1c77a9f416fab4b8570e89d9e4a18">Sets "cbom" back to 0 only while it still holds the reported value.</li>
<li data-list-item-id="e7ff1de0e979376f9c1dd70c05798eed2">Persists the remaining counters.</li>
</ul><p><code>clearAndSave()</code></p><ul>
<li data-list-item-id="e09da47e941a0f808bac1214a3b496d54">Resets all in-memory counter values to their defaults:<ul>
<li data-list-item-id="e3277e5213689e399e15409141f676462">countLogWarning = 0</li>
<li data-list-item-id="e5e8a7bf0802721f3c82dbd2e20b16158">countLogError = 0</li>
<li data-list-item-id="e3e4b0967d40e80fd0551138cb3be3bfe">statusCode = -1</li>
<li data-list-item-id="ecda84268adb91297008c7e9cbbe6686f">errorMessage = ""</li>
<li data-list-item-id="e26af72a11feca883b28ff99197e07461">countBackoffRequest = 0</li>
<li data-list-item-id="eb2e2cf16fcc0f9c50156a02a76ca9a0e">consecutiveBackoffRequest = 0</li>
<li data-list-item-id="e76b821baa7e8da47a879ead29c785baf">consecutiveBackoffRequestCounter = 0</li>
<li data-list-item-id="e7727835691eb00cf9ebdc3d0d53950d0">method usage and log code counts emptied</li>
</ul>
</li>
<li data-list-item-id="e413567e78bba650b9434c03b70e54c3b">Clears the persisted storage entry (sets it to an empty string).</li>
<li data-list-item-id="e5f086f5d841feece9d5927b55a940d83">Called when the stored state is malformed, see initialization.</li>
</ul><p>For internal behavior <strong>initialization and state recovery</strong></p><p>On construction, the health counter reads the persisted state from storage.</p><p><strong>Logic</strong></p><ul>
<li data-list-item-id="e1f7dc701614354de9e82108940e23aec">Reads the stored JSON string from the platform key-value store.</li>
<li data-list-item-id="e18523cc7a78c32b9459330ef4c32804a">If the string is null or empty, counters start at zero defaults.</li>
<li data-list-item-id="ec2322e34d5b8d2a0361debe5e15f897e">If the string is valid JSON, each counter is restored from the stored values using safe fallback defaults (0 for numbers, -1 for status code, "" for error message). The stored method usage and log code counts are added to what was counted before the stored state could be read. An entry of the wrong type is skipped.</li>
<li data-list-item-id="eb0e87c198eef7fb39cd19c8749a88b60">Adds the automatically detected crashes the previous run counted (see crash handling) to "crashes" / "record:a" and sets that number back to 0.</li>
<li data-list-item-id="e2059c84fc0468b794ba31cc33c6e7855">If the stored string is malformed (JSON parse failure), counters are reset to zero defaults and the stored state is cleared via clearAndSave().</li>
</ul><h3 id="h_01HEALTH_CHECK_GENERAL_INFO">General Information</h3><p>Health monitoring is on by default, and the developer can turn the request off with <code>disableHealthCheck()</code>. sendHealthCheck above describes when the request is sent and when it is skipped: once per SDK initialization, right after init, as an immediate request.</p><p><strong>Browser SDKs:</strong> the SDK starts again on every page load, so a browser SDK sends the health check once per visit instead: when it begins a new session. When the SDK doesn't track sessions, the health check is sent once per page load.</p><p>The tracking switch of the SDK Behavior Settings doesn't stop the health check, because it is a diagnostic, not tracking. Only the networking switch stops it.</p><p>The feature tracks the following indicators since the last successful health check submission:</p><ul>
<li data-list-item-id="e8944f52896f4339e87f640c12dbd3091">Number of SDK-internal warning log entries</li>
<li data-list-item-id="eaa3c9011f36fc4933c9e900fd7ba727c">Number of SDK-internal error log entries</li>
<li data-list-item-id="e56d00e915b287f33a4c882eaf1325554">HTTP status code of the last failed network request</li>
<li data-list-item-id="ecc028141b542dd66280532d4457d583b">Error message body of the last failed network request (capped at 1000 characters)</li>
<li data-list-item-id="e89f3c8ae277fcee9952d700abbe0f2fd">Number of backoffs: how many times the SDK paused sending because the server answered slowly</li>
<li data-list-item-id="ee19477ca859ddab73bbf782cc278beab">Longest run of backoffs in a row: the most backoffs that followed each other with no request in between that was answered in time</li>
<li data-list-item-id="e0cb4824f21b0fb4a4d3757e255be6382">How often each method of the session, event, view and crash features was called, by the app or by the SDK itself (method usage)</li>
<li data-list-item-id="e20a7a3df56cb619073ceb97db7f4df2e">How often each known problem occurred, as a log code shared by every SDK (log codes)</li>
</ul><p>The health check module must not log at warning or error level, and neither may anything it calls: warning and error logs are counted by the module itself through <code>logWarning()</code> and <code>logError()</code>, so such a log would count itself, or enter the module again while it is being created.</p><h3 id="h_01HEALTH_CHECK_CONSENT">Consent</h3><p>The SDK Health Monitoring feature does not require a consent of its own. It is an internal SDK diagnostic mechanism and does not track personally identifiable information, and the health check is sent whatever the consent state. Method usage and log codes are counts of SDK calls and conditions only: they never carry event keys, view names, segmentation, values or any other data the app passes.</p><p>Knowing which methods an app calls is still tracking information, so method usage follows the consent of each feature. While consent is required, a call of a feature whose consent is not given is not counted, and neither is a log code that the call records. Each area follows the consent of the same name: <code>sessions</code>, <code>events</code>, <code>views</code> and <code>crashes</code>. Counting of an area starts when its consent is given and stops when it is withdrawn; what was counted before a withdrawal is still reported. Without required consent, every call is counted.</p><h3 id="h_01HEALTH_CHECK_NETWORKING">Networking and Params</h3><p>The health check is an immediate request to the <code>/i</code> endpoint. Besides the base request parameters, it carries the <code>&amp;metrics</code> param with only the app version (the overridden value when the developer set one, and only with the "metrics" consent, see Device Metrics), and the <code>&amp;hc</code> param with the serialized health counters.</p><pre class="language-plaintext"><code class="language-plaintext">curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'metrics={"_app_version":"1.0.0"}' \
  --data 'hc={"el":5,"wl":12,"sc":503,"em":"Service Unavailable","bom":3,"cbom":2,"fu":{"sessions":{"begin:a":1,"update:a":4},"views":{"start":4,"stop":4}},"lc":{"w740":2}}'</code></pre><p>The <code>&amp;hc</code> param is a URL-encoded JSON object containing the health counters:</p><pre class="language-plaintext"><code class="language-plaintext">&amp;hc={
  "el":   &lt;number&gt;,   // error log count since last successful health check
  "wl":   &lt;number&gt;,   // warning log count since last successful health check
  "sc":   &lt;number&gt;,   // HTTP status code of last failed network request (-1 if none)
  "em":   &lt;string&gt;,   // error message of last failed network request, as plain text ("" if none)
  "bom":  &lt;number&gt;,   // number of backoffs (pauses) since last successful health check
  "cbom": &lt;number&gt;,   // maximum consecutive backoff request count observed
  "fu":   &lt;object&gt;,   // method usage { "&lt;area&gt;": { "&lt;method&gt;": &lt;number&gt; } }, {} if none
  "lc":   &lt;object&gt;    // log codes { "&lt;code&gt;": &lt;number&gt; }, {} if none
}</code></pre><p><code>fu</code> and <code>lc</code> are sent with every health check of an SDK version that supports them, as <code>{}</code> when nothing was counted. Their presence tells the server that the SDK reports them, so an empty list can be shown as nothing to address instead of not reported.</p><p>What the server does: it keeps the latest health check on the user's profile and uses the health checks for the health view of the SDK Manager. Like any request, a health check also updates the user's last activity time and app version on the server.</p><h3 id="h_01HEALTH_CHECK_STORAGE">Storage</h3><p>Health check counters are persisted to the platform's key-value store under the key <code>HEALTH_CHECK</code>. The stored value is a JSON string containing the current counter snapshot.</p><p>The persisted JSON schema is:</p><pre class="language-plaintext"><code class="language-plaintext">{
  "LErr":   &lt;number&gt;,   // error log count
  "LWar":   &lt;number&gt;,   // warning log count
  "RStatC": &lt;number&gt;,   // HTTP status code of last failed request (-1 default)
  "REMsg":  &lt;string&gt;,   // error message of last failed request ("" default)
  "BReq":   &lt;number&gt;,   // number of backoffs (pauses)
  "CBReq":  &lt;number&gt;,   // maximum consecutive backoff count
  "MU":     &lt;object&gt;,   // method usage counts, same shape as "fu"
  "LC":     &lt;object&gt;    // log code counts, same shape as "lc"
}</code></pre><p>The state is not written after every change, only on app lifecycle events: the update timer, the end of a session, and any platform signal that the app is about to be closed or killed (for example activity stop on Android). It is reduced by what a successful health check reported. If the stored state is missing or empty on SDK startup, counters start at zero defaults. If the stored state is malformed (JSON parse failure), counters are reset to zero defaults and the stored state is cleared. The count of automatically detected crashes is not part of this state: it is written with the data the crash report persists, see crash handling.</p><h2 id="h_01CONNECTION_TEST">Connection Test</h2><p>A connection test lets a Countly operator check which parts of the Countly server one user's device can reach. Firewalls, proxies, content blockers and CDN rules sometimes block single paths, so that sessions arrive while feedback widgets or content never load. The operator arms the test for a user in the dashboard; the SDK on that user's device runs it once and reports what it found. Like the health check, it is a diagnostic: it needs no consent, and its probes carry no app data.</p><h3 id="h_01CONNECTION_TEST_ARMING">Arming</h3><ul>
<li data-list-item-id="e92bbf511a60f877891c3c8b59a0e8914">The operator arms a test for one user. The server keeps it armed for 1 hour, and while it is armed, it adds the top-level key <code>ct</code> to that user's SDK Behavior Settings answers, next to "c", "v" and "t".</li>
<li data-list-item-id="e078f9ea6eed9034fdf7b3205f4ae10bc">The SDK reads "ct" only from a live answer and never stores it (see <a href="#h_01JRT094QEGTG0BXBN2MTT82D7" target="_self">SDK Behavior Settings</a>). A value of 1, or true, arms the test; 0, false, an empty value or a missing key don't.</li>
<li data-list-item-id="e02465f9e8b2fcdd41d4985441788194e">Each delivery runs the test at most once. While a test is running, another delivery is ignored.</li>
</ul><h3 id="h_01CONNECTION_TEST_WHEN">When the Test Runs</h3><ul>
<li data-list-item-id="e29f96f25cd06328e8bf3bef4e87ed260">Right after the behavior settings answer that delivered "ct", on a background thread. It never blocks the app.</li>
<li data-list-item-id="e516b7f37f63ea9511071f3b5d64133c3">Not while the server's settings turn networking or tracking off: the probes would go around the operator's own switch, and the report could not be queued.</li>
<li data-list-item-id="ed387ce15f2ce564a8d8ecca7fa32baea">Not while the app is in the background, where network requests stall. The SDK waits until the app is in the foreground. If the app goes to the background during the test, the SDK drops the results and runs the test again once the app is back.</li>
<li data-list-item-id="eaccc3cb6414d6d06156b9f1acece227d">For the user it was armed for: the report goes out under the device ID and type that the delivering fetch used. If that user was merged into another one since, the SDK drops the test, because under the merged ID the server rejects the report, and under the old ID it would create that user again.</li>
<li data-list-item-id="ef1c7738727359f8c5f3c291b0d9f030f">Not in offline mode, where no behavior settings are fetched, and not in backend mode.</li>
<li data-list-item-id="ec5d67499c6f57dc0fc316ae6f7dc3bb7">Halting the SDK drops a running test and its report.</li>
</ul><h3 id="h_01CONNECTION_TEST_PROBES">Probes</h3><p>The test checks a fixed list of rows, in this order. Each row stands for a feature and lists the paths that feature uses:</p><pre class="language-plaintext"><code class="language-plaintext">Row               Paths                                                 2xx required
core              /o/ping                                               yes
core-write        /i                                                    no
sc                no probe: the behavior settings fetch that delivered "ct"
rc                /o/sdk with method=rc                                 no
ab                /o/sdk with method=ab_fetch_variants                  no
feedback          /o/sdk with method=feedback                           no
feedback-widget   /o/surveys/nps/widget, /o/surveys/survey/widget,      no
                  /o/feedback/widget
feedback-submit   /i/feedback/inputs                                    no
content           /o/sdk/content                                        no
feedback-page     /feedback/nps, /feedback/survey, /feedback/rating     no
feedback-assets   /surveys/images/ct-probe.png,                         yes
                  /star-rating/images/ct-probe.png
content-page      /_external/content/                                   no</code></pre><p>How a probe is sent:</p><ul>
<li data-list-item-id="ee04aac1233c2479019a7dcb0f2d4a9c0">
<strong>API rows</strong> (core to content) are POST requests, like the SDK's own requests (see Using GET or POST). They carry no app data: only the method parameter where the row names one, and <code>ct=1</code>. Without an app key and device ID, the server answers without doing any work, and a 4xx answer shows that the request reached Countly.</li>
<li data-list-item-id="e030f39fde3050ed79e209c4a4ef05e52">
<strong>Page and file rows</strong> (feedback-page, feedback-assets, content-page) are GET requests, because they check what a web view loads, and a web view loads pages and files with GET.</li>
<li data-list-item-id="e282f3aa55b52338351baca47f7262a3b">Every probe goes to the server URL in use, with the SDK's custom headers and its certificate or public key pinning, like the SDK's own requests. The SDK doesn't use a cache or cookies for probes and doesn't follow redirects.</li>
<li data-list-item-id="e52b586fa646383f8aaec2fde0d039d74">A probe waits at most 10 seconds. The whole test may take the number of probes times 10 seconds, plus 30 seconds. Rows that were not reached in that time are reported as not run.</li>
</ul><p>How a probe is graded:</p><ul>
<li data-list-item-id="e0916150835bf948ff562d0c6d63397db">No answer: not reached, with the reason "timeout" or "transport error".</li>
<li data-list-item-id="e22987d4a2ba95b586200b8c56f93d791">A 2xx status: reached.</li>
<li data-list-item-id="e08143315f75b5994bf540bbff7ad869b">A 3xx status: not reached, with the reason "redirected". Redirects are not followed, so that a captive portal or a login page is not taken for the server.</li>
<li data-list-item-id="e7e833a980fa16669cd682c70b59a6984">A 4xx status other than 403: reached, because Countly itself answered, except in rows that require a 2xx status.</li>
<li data-list-item-id="e7e6d134decfb20a430f7ef7963d88328">Any other status: not reached, with the reason "HTTP" and the status, for example "HTTP 403".</li>
</ul><p>A row is reached only when all its paths are. It reports the status and reason of its first failing path (otherwise the status of its first path), the latency summed over its paths, and the number of paths when there is more than one. The "sc" row reports the fetch that delivered "ct": reached, status 200, and the fetch's full round trip as its latency.</p><p><strong>Browser SDKs:</strong> the paths of the page and file rows send no CORS headers, so a browser can't read their answers. The SDK first tries a normal request, then an opaque one ("no-cors"). An opaque answer counts as reached, with the reason "opaque", to show that its status could not be read. Where the environment can't make these requests, the row is reported as skipped: <code>{"f": "content-page", "sk": "unsupported"}</code>.</p><h3 id="h_01CONNECTION_TEST_REPORT">Report</h3><p>When the test is done, the SDK queues one request to <code>/i</code> with the base request parameters and the <code>ct_results</code> parameter. It goes through the request queue, so that it is not lost when the device goes offline.</p><pre class="language-plaintext"><code class="language-plaintext">ct_results={
  "ts": 1762300000000,                       // when the report was made, in ms
  "sdk": {"name": "java-native-android", "version": "26.8.0"},
  "results": [
    {"f": "core", "ok": true, "st": 200, "ms": 84},
    {"f": "sc", "ok": true, "st": 200, "ms": 130},
    {"f": "feedback-widget", "ok": false, "st": 403, "ms": 210, "e": "HTTP 403", "n": 3},
    {"f": "content-page", "sk": "unsupported"}
  ]
}

f  - row name          ok - reached or not       st - HTTP status, 0 when none
ms - latency in ms     e  - reason, when there is one
n  - number of paths, when more than one         sk - why the row was skipped</code></pre><ul>
<li data-list-item-id="edd088b6883e64aab09dbf03ad5d708ff">A report has at most 32 rows and 8 KB of text, and a reason has at most 256 characters.</li>
<li data-list-item-id="e104d4ad27081ef40fbe0d20ea5f8362a">When the report is too long, the SDK first drops the reasons, except "opaque", which is not a detail but tells how certain the row is. Then it drops rows from the end.</li>
<li data-list-item-id="effe13aa0e0cc7f98ebc7426f7a076d63">The server accepts the report while the user's test is armed and for 2 hours after it expired, stores it for the operator, and ends the test.</li>
</ul><p>SDKs that wrap a native SDK leave the test to the native SDK.</p><h2 id="01H821RTQ8PWHE34M7R8RFAT3S">Changing the Server URL</h2><p>This feature adds the ability to change the server URL after the SDK is initialised, for example when an app moves to another server.</p><p>The call should be named something similar to "changeServerUrl".</p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.changeServerUrl(serverUrl: String)</code></pre><p><strong>Valid values</strong></p><ul>
<li data-list-item-id="ea78b5051bd4b2ef215d58b0810dd6246">The same as the server URL in the config: a non-empty, valid absolute URL with an "http" or "https" scheme (see Initialization). Trailing "/" characters are removed.</li>
<li data-list-item-id="e4662897246a717eb8b889df3a091d1ea">With certificate pinning configured, the URL must use "https".</li>
</ul><p><strong>Logic</strong></p><ul>
<li data-list-item-id="e032c7fbd0a1e7b331d76a0bcabc31ff6">An invalid URL is ignored with an error log, and the current URL stays.</li>
<li data-list-item-id="e11b0fd65c8f30b6e6b20900a977be311">A valid URL overwrites the current URL in memory. It is not stored: the next init uses the URL from the config again.</li>
</ul><p>After the URL is changed, all previously saved events and requests should be sent to the new URL. The request queue keeps no URL of its own: each queued request goes to the server URL that is in use when it is sent. A request that is already on its way when the URL changes finishes at the old URL; if it fails, its retry goes to the new URL.</p><p>Everything else that talks to the server also uses the new URL from then on: immediate requests (remote config, feedback widget lists, content, the SDK Behavior Settings fetch and the health check) and the web views the SDK opens after the change (feedback widgets and content).</p><p>The other settings stay as they are: the app key, the salt and custom request headers. The new server must know the app key.</p><p>Right after a valid change, the SDK catches the new server up, because a different server knows nothing that was sent before:</p><ul>
<li data-list-item-id="e82296c07d62f3d29891ae04094f33e9f">it sends the push token again, if it would send the token at all (see Push Notifications);</li>
<li data-list-item-id="e38e6d8151e5cd0df55355f93853682a2">it sends the current consent state, while consent is required (see User Consent);</li>
<li data-list-item-id="e246c606756def40286858a532123940c">it fetches the SDK Behavior Settings from the new server; until the answer arrives, the stored settings stay in use;</li>
<li data-list-item-id="e64d8f34245fd61686e7087ad8fa85d1c">if the app downloads remote config automatically, it downloads remote config from the new server.</li>
</ul><p>If the new URL points to the same server, for example under a new domain, this only repeats values the server already has. In offline mode, the fetches are skipped as usual, and the queued requests wait until offline mode ends.</p><h2 id="h_01OTHER_APP_KEY">Changing the App Key</h2><p>Some apps need to report to another Countly app while they run, for example a white-label app that learns at login which customer it belongs to. The SDK can offer a call for this, named something similar to "changeAppKey".</p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.changeAppKey(appKey: String)</code></pre><p><strong>Valid values</strong></p><ul><li data-list-item-id="ecc07840fa5ab0be53164b74e2a60b8c4">The same as the app key in the config: non-empty, and not a placeholder such as "YOUR_APP_KEY" (see Initialization).</li></ul><p><strong>Logic</strong></p><ul>
<li data-list-item-id="ea46dcce72ed4070e96b1bc6aef23d9da">An invalid app key is ignored with an error log, and the current key stays.</li>
<li data-list-item-id="e4f341497f63ec5ffd509aa1c6f254995">A key that is the same as the current one is ignored.</li>
<li data-list-item-id="eb1f8bde7170017c871fe2b33cf306ede">Before switching, the SDK closes what belongs to the old app: it stops the running views, moves pending events into a request, saves pending user profile changes and ends the running session. These requests carry the old app key.</li>
<li data-list-item-id="e16c4beb4f0f4953c401520d233372112">Then it switches: new requests, immediate requests and the web views the SDK opens after the change use the new key. The key is kept in memory only: the next init uses the key from the config again.</li>
<li data-list-item-id="ebd8139fa071d4a36b875893eb5bcf35f">After switching, it begins a session for the new app if one was running, and automatic view tracking starts a view for the current screen.</li>
<li data-list-item-id="e42b5f504252c0f3cb6e0409ac59379de">The device ID, consent, the server URL, the salt, custom request headers and running timed events stay as they are.</li>
</ul><p>Requests that are already in the queue keep the app key they were created with, so they still go to the old app (see Storage in SDK Storage and Requests). The app decides with the <a href="#h_01OTHER_QUEUE_OPS" target="_self">queue operations</a> whether they go to the new app instead (replaceAllAppKeysInQueueWithCurrentAppKey) or are dropped (removeDifferentAppKeysFromQueue).</p><p>Right after a valid change, the SDK catches the new app up, as it does after a server URL change, because the new app knows nothing that was sent before:</p><ul>
<li data-list-item-id="e2d5f60d660eadb43ba26a4745a524c3a">it sends the push token again, if it would send the token at all (see Push Notifications);</li>
<li data-list-item-id="e0ba00915a1ad4c969321e300824e128c">it sends the current consent state, while consent is required (see User Consent);</li>
<li data-list-item-id="ee22da62b0189a5b5aecd4db7568c1fb0">it fetches the new app's SDK Behavior Settings; until the answer arrives, the stored settings stay in use;</li>
<li data-list-item-id="e76f34ff1c677af33a48e14ae7ffdccc4">it deletes the stored remote config values, which belong to the old app, or marks them as cached with value caching, and downloads the new app's values if the app downloads remote config automatically.</li>
</ul><p>In offline mode, the fetches are skipped as usual, and the queued requests wait until offline mode ends.</p><h2 id="h_01OTHER_QUEUE_OPS">Queue Operations</h2><p>The SDK should provide queue management methods for advanced use cases. They work on what the SDK has stored but not sent yet: the event queue (events not yet packed into a request) and the request queue.</p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.flushQueues()</code></pre><p><strong>Logic:</strong> Clears both the request queue and event queue. All pending data is discarded. Started timed events are not affected.</p><ul>
<li data-list-item-id="e626f64850ccc69541a6db06b76a4ccbd">Data that is not queued yet is not affected either: running views, pending user profile changes and the health check counters.</li>
<li data-list-item-id="ea750972e30477caa2d04769ca337a54c">A request that is already on its way is not stopped.</li>
</ul><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.attemptToSendStoredRequests()</code></pre><p><strong>Logic:</strong> Packs the events in the event queue into a request and starts sending the request queue right away, without waiting for the next timer tick.</p><ul><li data-list-item-id="ea421c17525206c3d36977a88f7447693">During a backoff pause, sending waits as usual (see Backoff Mechanism). In offline mode, nothing is sent.</li></ul><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.replaceAllAppKeysInQueueWithCurrentAppKey()</code></pre><p><strong>Logic:</strong> Replaces the app key in all queued requests with the current app key. Useful when the app key changes and old requests should be associated with the new app.</p><ul><li data-list-item-id="ebaf8a55e4a42c24d189c5f8df1cdac24">The checksum is computed when a request is sent (see Security and Privacy), so the changed requests stay valid.</li></ul><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.removeDifferentAppKeysFromQueue()</code></pre><p><strong>Logic:</strong> Removes all queued requests whose app key differs from the current app key. Useful for cleaning up after an app key change.</p><p>An app key changes, for example, when a new version of the app is configured with another app key, or when the app calls changeAppKey (see <a href="#h_01OTHER_APP_KEY" target="_self">Changing the App Key</a>): requests stored before the change still carry the old key. The app decides with these two methods whether that data goes to the new app or is dropped.</p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.addDirectRequest(requestParameters: Map&lt;String, String&gt;)</code></pre><p><strong>Logic:</strong> Adds a custom request directly to the queue using given key-value pairs. If consent is required and no consents are given, the call is ignored.</p><ul>
<li data-list-item-id="e6774ddea6e273ed26a50cbc0730e78c6">The SDK adds its common parameters and "dr=1", which marks the request as a direct request.</li>
<li data-list-item-id="ed632389e64f313c54480f0ca67d18ccd">Keys the SDK sets itself are reserved and removed with a warning: app_key, device_id, t, timestamp, hour, dow, tz, sdk_name, sdk_version, av, old_device_id, rr, dr, checksum and checksum256. Otherwise the request would carry such a key twice.</li>
<li data-list-item-id="e07475db36505ee073ca10ba6d071ea23">An empty map, or one that is empty after the reserved keys are removed, is ignored with a warning.</li>
<li data-list-item-id="ea17f042024be34c1139b6d89baed0ddc">The values are sent as given: the SDK's internal limits don't apply to them.</li>
<li data-list-item-id="e888f957df048ac97277189484b60b2e8">While the tracking switch of the SDK Behavior Settings is off, the call is ignored, like any other recording.</li>
</ul><p>A direct request always belongs to the current device and app. Sending data for other devices or apps is what Backend Mode is for.</p><h2 id="h_01OTHER_OFFLINE_MODE">Offline Mode</h2><p>Offline mode is described under Device ID Management, in <a href="#01H821RTQ4RSS9KH1YZHVSFRMJ">Offline Mode</a>. The SDK records under a placeholder device ID and sends nothing until it leaves offline mode. It enters offline mode with <code>enableOfflineMode()</code>, and leaves it with <code>disableOfflineMode()</code>, <code>setID()</code> or one of the device ID change methods.</p><h2 id="01H821RTQ8VNSA06563GDH4XKC">Markdown Linting</h2><p>To keep the Markdown files of every SDK (README, CHANGELOG and other documents) formatted the same way, SDK repositories check them with "markdownlint". Every SDK repository has the same ".markdownlint.json" at its root.</p><h3 id="01H821RTQ8ZRB2WX665K2M5CCY">Installation</h3><p>You can add the markdownlint command line tool to your project with npm:</p><p><code>npm install markdownlint-cli --save-dev</code></p><p>The package named "markdownlint" alone is the library behind the tool. It has no command, so the script under Usage doesn't run with it.</p><p>Another way is the markdownlint extension for Visual Studio Code, which reads the same config file.</p><h3 id="01H821RTQ8S380YYHHCXXAJ548">Rules</h3><p>Markdownlint has multiple rules that can be turned on, off or configured in a file called ".markdownlint.json". This file must be created at the root of the project with the following content. The comments only explain the rules: remove them in the real file, or name the file ".markdownlint.jsonc".</p><pre class="language-plaintext"><code class="language-plaintext">{
    "MD001": true, /*Heading levels should increase one at a time*/
    "MD003": true, /*Use only one heading style in a document*/
    "MD004": true, /*Only one unordered list style should be used*/
    "MD005": true, /*List items should have same indentation at same level*/
    "MD007": { "indent": 2 }, /*Indent level as space*/
    "MD009": false, /*No white space at the end*/
    "MD010": false, /*No hard tab indentation*/
    "MD011": true, /*link syntax should not be reversed like (a)[a.com]*/
    "MD012": { "maximum": 1 }, /*No more than 1 blank line*/
    "MD013": { "line_length": 300 }, /*Max line length*/
    "MD014": false, /*Dollar sign should not be used consecutively for shell commands*/
    "MD018": true, /*There should be a space after heading hash*/
    "MD019": true, /*There should not be multiple spaces after heading hash*/
    "MD020": true, /*Closed atx style heading should have 1 space inside hashes*/
    "MD021": true, /*Closed atx style heading should not have multiple spaces inside hashes*/
    "MD022": false, /*Before and after a heading should be a blank line*/
    "MD023": true, /*Heading should not be indented*/
    "MD024": true, /*No duplicate sibling headings*/
    "MD025": true, /*Only one h1*/
    "MD026": true, /*No punctuation at the end of a heading except '?'*/
    "MD027": true, /*No more than 1 space after blockquote symbol*/
    "MD028": true, /*No separation of blockquotes with a blank line*/
    "MD029": true, /*Ordered list numbers should count up from 0 or 1, or all be 1*/
    "MD030": true, /*Only one space between the list marker and text*/
    "MD031": true, /*Before and after a fenced code block should be a blank line*/
    "MD032": false, /*Before and after a list should be a blank line*/
    "MD033": false, /*No raw HTML*/
    "MD034": false, /*URL should be surrounded with brackets*/
    "MD035": true, /*No inconsistent horizontal rules; ---, *** */
    "MD036": true, /*No emphasis instead of heading*/
    "MD037": true, /*No space between emphasis marker and the text*/
    "MD038": true, /*No space between backtick and text*/
    "MD039": true, /*No space inside link text*/
    "MD040": true, /*Fenced code blocks should have a language declared*/
    "MD041": false, /*First line in a file should be h1*/
    "MD042": true, /*No empty links*/
    "MD043": false, /*Declare a heading structure*/
    "MD044": true, /*Proper names should have the correct capitalization*/
    "MD045": true, /*Images should have alt text*/
    "MD046": true, /*Use indent or code fence alone*/
    "MD047": true, /*Files should end with a single newline character*/
    "MD048": true, /*Code fence style should be uniform*/
    "MD049": true, /*Emphasis style should be consistent*/
    "MD050": true, /*Strong style should be consistent*/
    "MD051": true, /*Link fragments should correspond to a heading*/
    "MD052": true, /*Reference links and images should use a label that is defined*/
    "MD053": true /*Link and image reference definitions should be needed*/
}
</code></pre><p>MD002 and MD006, which older versions of this config listed, no longer exist in markdownlint: MD041 (first line should be a top-level heading) and MD007 (list indentation) replaced them, and the tool ignores the old names.</p><p>To exclude certain files from being analyzed, you can create a ".markdownlintignore" at the project root. It uses the same patterns as ".gitignore", and lines starting with "#" are comments:</p><pre class="language-plaintext"><code class="language-plaintext"># exclude the node_modules folder
/node_modules/
</code></pre><h3 id="01H821RTQ8Y1HXSY2HDDK8AGD1">Usage</h3><p>Then you can add the following text to your npm scripts in your package.json file:</p><p><code>"lintMD": "markdownlint **/*.md --fix"</code></p><p>This way you can use the markdown linter with the following code at your project root:</p><p><code>npm run lintMD</code></p><p>The "--fix" option corrects what it can by itself and lists the rest.</p><p>Instead, if you have only installed the VS Code extension, you can right click on your markdown file and press 'Format Document'. Or, if you want to automatically format when saving or pasting into a Markdown document, configure Visual Studio Code's editor.formatOnSave or editor.formatOnPaste settings like so:</p><p><code>"[markdown]": { "editor.formatOnSave": true, "editor.formatOnPaste": true },</code></p><h2 id="h_01BACKEND_MODE">Backend Mode</h2><p>Backend mode is a special SDK operating mode designed for server-to-server (backend) usage. It allows a single SDK instance to record data on behalf of multiple applications and multiple devices simultaneously. It is meant for server-side tracking: a backend service records analytics on behalf of its users, where no real device context exists. SDKs that run on servers offer it; app and browser SDKs don't.</p><p>Backend mode is not a tool for importing historical data from another system. Data import is a different use case with its own requirements, such as sending large batches, and is not covered here.</p><p>When backend mode is enabled, the SDK disables most client-oriented features (automatic session tracking, location, consent management, device ID changes, view recording, crash breadcrumbs, etc.) and instead exposes a dedicated interface where every call requires an explicit <code>device_id</code> and optionally a separate <code>app_key</code>.</p><div class="callout callout--warning"><p>Backend mode and normal (client) mode are mutually exclusive. When backend mode is enabled, all standard SDK calls (events, sessions, views, crashes, location, consent, device ID changes) become no-ops and return immediately. Only the methods exposed through the Backend Mode interface are functional.</p></div><p>The backend mode interface can be extended with additional functions as needed. If a use case requires recording data that is not covered by the current set of methods (e.g. feedback, remote config, or custom endpoints), new methods can be added following the same pattern: accept an explicit <code>device_id</code>, optional <code>app_key</code> and <code>timestamp</code>, build the appropriate request, and add it to the request queue or event pool.</p><h3 id="h_01BACKEND_MODE_EXPOSED_METHODS">Exposed Methods</h3><p><strong>Config Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.enableBackendMode()
CountlyConfig.setMaxRequestQueueSize(maxSize: int)
CountlyConfig.setEventQueueSizeToSend(threshold: int)
CountlyConfig.setBackendModeAppEQSizeToSend(appEQSize: int)
CountlyConfig.setBackendModeServerEQSizeToSend(serverEQSize: int)</code></pre><p><strong>Instance Methods (accessed via BackendMode interface)</strong></p><pre class="language-plaintext"><code class="language-plaintext">BackendMode.RecordEvent(deviceId: String, eventKey: String, segmentations: Map, count: int, sum: double, duration: long, appKey: String, timestamp: long)
BackendMode.RecordUserProperties(deviceId: String, userProperties: Map&lt;String, Object&gt;, appKey: String, timestamp: long)
BackendMode.RecordException(deviceId: String, error: String, stackTrace: String, breadcrumbs: List&lt;String&gt;, customInfo: Map&lt;String, Object&gt;, metrics: Map&lt;String, String&gt;, unhandled: boolean, appKey: String, timestamp: long)
BackendMode.BeginSession(deviceId: String, appKey: String, metrics: Map&lt;String, String&gt;, location: Map&lt;String, String&gt;, timestamp: long)
BackendMode.UpdateSession(deviceId: String, duration: int, appKey: String, timestamp: long)
BackendMode.EndSession(deviceId: String, duration: int, appKey: String, timestamp: long)
BackendMode.StartView(deviceId: String, name: String, segmentations: Map, segment: String, appKey: String, firstView: boolean, timestamp: long)
BackendMode.StopView(deviceId: String, name: String, duration: long, segmentations: Map, segment: String, appKey: String, timestamp: long)
BackendMode.ChangeDeviceIdWithMerge(newDeviceId: String, oldDeviceId: String, appKey: String, timestamp: long)
BackendMode.RecordDirectRequest(deviceId: String, parameters: Map&lt;String, String&gt;, appKey: String, timestamp: long)</code></pre><p>Every BackendMode method takes the device ID it records for (deviceId, or newDeviceId and oldDeviceId for a merge), which is required and must be a non-empty string. appKey is optional and defaults to the app key given at init; timestamp is optional and defaults to the current time, in milliseconds since the epoch. A call without a required value is ignored with a warning.</p><h3 id="h_01BACKEND_MODE_IMPL_DETAILS">Implementation Details</h3><p>For config method <strong>enableBackendMode</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.enableBackendMode()</code></pre><p><strong>Logic:</strong> Enables backend mode for the SDK instance.</p><ul>
<li data-list-item-id="e02e56dac9b2b5728e52e2abaf788a40d">When enabled, the SDK skips loading persisted events, sessions, exceptions, and user details from storage during initialization.</li>
<li data-list-item-id="ecba21cbff7e450648acaf33d9679d8f9">A dedicated BackendMode module is created after init completes.</li>
<li data-list-item-id="ee7efca3b9bafdbea60fbfb40d221ef35">The update timer is started (used to periodically flush the event pool).</li>
<li data-list-item-id="e21fb73663f52c59bdf24dad335995124">All standard client-side feature calls become no-ops.</li>
<li data-list-item-id="e9f97e0e769e66e42fe406088ebfcb515">The SDK fetches no SDK Behavior Settings and sends no health check: backend mode can send for many app keys, while those features belong to one app.</li>
<li data-list-item-id="e8b4886af02aafc014f429224f5e59d50">The internal limits apply to the recorded data as in normal mode (see SDK Internal Limits).</li>
</ul><p>For config method <strong>setMaxRequestQueueSize</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.setMaxRequestQueueSize(maxSize: int)</code></pre><p><strong>Valid values:</strong> maxSize must be a positive integer. Default is 1000.</p><p><strong>Logic:</strong> Sets the maximum number of requests the request queue can hold. When the queue is full, the oldest request is dropped (FIFO eviction) to make room for the new one. This prevents unbounded memory growth in long-running backend processes.</p><p>For config method <strong>setEventQueueSizeToSend</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.setEventQueueSizeToSend(threshold: int)</code></pre><p><strong>Valid values:</strong> threshold must be a positive integer. Default is 10.</p><p><strong>Logic:</strong> Sets the per-device event queue threshold. When the number of events for a specific device ID reaches this threshold, the events are automatically flushed into a request and added to the request queue. Why it differs from normal mode (one queue, default 100): in backend mode the SDK keeps a separate event queue for every device and app key, and a request can only carry the events of one device. A backend records for many devices at once, so most devices have only a few events at a time; with a threshold of 100 they would wait in memory until the timer fires, and they are lost if the process ends (see Storage). A smaller threshold sends them sooner. The SDK Behavior Settings key "eqs" doesn't apply, because backend mode fetches no behavior settings.</p><p>For config method <strong>setBackendModeAppEQSizeToSend</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.setBackendModeAppEQSizeToSend(appEQSize: int)</code></pre><p><strong>Valid values:</strong> appEQSize must be a positive integer. Default is 1000.</p><p><strong>Logic:</strong> Sets the per-app-key event queue size limit. When the total number of events across all device IDs for a single app key reaches this limit, all events for that app key are flushed into requests.</p><p>For config method <strong>setBackendModeServerEQSizeToSend</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.setBackendModeServerEQSizeToSend(serverEQSize: int)</code></pre><p><strong>Valid values:</strong> serverEQSize must be a positive integer. Default is 10000.</p><p><strong>Logic:</strong> Sets the global (server-wide) event queue size limit. When the total number of events across all app keys and all device IDs reaches this limit, all events across every app key are flushed into requests.</p><p>For instance method <strong>RecordEvent</strong></p><pre class="language-plaintext"><code class="language-plaintext">BackendMode.RecordEvent(deviceId: String, eventKey: String, segmentations: Map, count: int, sum: double, duration: long, appKey: String, timestamp: long)</code></pre><p><strong>Valid values</strong></p><ul>
<li data-list-item-id="e2cc6b4ab137bd2d8753beba271186eab">eventKey: required, must not be null or empty</li>
<li data-list-item-id="e14bd1a2789f077ff9f92edf2bda8d29a">count: defaults to 1; values below 1 are ignored with a warning, and the default 1 is used (as in Events)</li>
<li data-list-item-id="e5a035c00f8087edf09e265be2ec1a78f">sum: optional, defaults to null</li>
<li data-list-item-id="e1ad4dad405118a22c8839b24f7ed938b">duration: optional, defaults to null</li>
<li data-list-item-id="ed73233ad5eee473f8ca1cf89c38be845">segmentations: optional key-value pairs, values must be bool, int, long, string, double, or float; unlike the general rule (see Conventions), backend mode accepts no arrays</li>
</ul><p><strong>Logic:</strong> Adds the event to the internal event pool, keyed by device ID and app key. The event is not immediately sent; it is batched and flushed when:</p><ul>
<li data-list-item-id="e72d6dea136bfaf1b9b0a01b1ff829ae0">The per-device event threshold is reached</li>
<li data-list-item-id="e8720011003fe3ebfff95a01337113797">The per-app event limit is reached</li>
<li data-list-item-id="e4f4a3455590ef2811e10d148f2b0cb6b">The global event limit is reached</li>
<li data-list-item-id="eada868aca64193d01fbec4abc6171280">The periodic timer fires (dumps all buffered events)</li>
</ul><p>For instance method <strong>BeginSession</strong></p><pre class="language-plaintext"><code class="language-plaintext">BackendMode.BeginSession(deviceId: String, appKey: String, metrics: Map&lt;String, String&gt;, location: Map&lt;String, String&gt;, timestamp: long)</code></pre><p><strong>Valid values</strong></p><ul>
<li data-list-item-id="e3b4aa16183f637a3e619d10285439d95">metrics: optional device metrics; if null, internal SDK metrics are used</li>
<li data-list-item-id="ef4152748e529ae16b57d51fc807a7e07">location: optional location parameters (country_code, city, location, ip_address)</li>
</ul><p><strong>Logic:</strong> Creates a begin_session request with &amp;begin_session=1 and the provided or default metrics. If location data is provided, it is added as additional parameters. The request is immediately added to the request queue and an upload is triggered.</p><p>For instance method <strong>UpdateSession</strong></p><pre class="language-plaintext"><code class="language-plaintext">BackendMode.UpdateSession(deviceId: String, duration: int, appKey: String, timestamp: long)</code></pre><p><strong>Valid values:</strong> duration: required, a whole number of seconds, at least 1; smaller values are rejected with a log</p><p><strong>Logic:</strong> Creates a session update request with &amp;session_duration=[duration]. Used to signal that the session is still active. The caller is responsible for sending periodic updates (e.g. every 60 seconds).</p><p>For instance method <strong>EndSession</strong></p><pre class="language-plaintext"><code class="language-plaintext">BackendMode.EndSession(deviceId: String, duration: int, appKey: String, timestamp: long)</code></pre><p><strong>Valid values:</strong> duration: optional, the session duration in seconds, not negative</p><p><strong>Logic:</strong> Creates an end_session request with &amp;end_session=1 and &amp;session_duration=[duration].</p><p>For instance method <strong>RecordUserProperties</strong></p><pre class="language-plaintext"><code class="language-plaintext">BackendMode.RecordUserProperties(deviceId: String, userProperties: Map&lt;String, Object&gt;, appKey: String, timestamp: long)</code></pre><p><strong>Valid values:</strong> userProperties: required, must not be null or empty</p><p><strong>Logic:</strong> Separates properties into predefined keys (name, username, email, organization, phone, gender, byear, picture) and custom keys. Custom keys are placed under a "custom" sub-object. Values must be valid data types (bool, int, long, string, double, float); invalid types are removed with a warning. String values that start with '{' are parsed as JSON objects to support user property modifiers (e.g. $inc, $push). The result is URL-encoded JSON set as the &amp;user_details parameter.</p><p>For instance method <strong>RecordException</strong></p><pre class="language-plaintext"><code class="language-plaintext">BackendMode.RecordException(deviceId: String, error: String, stackTrace: String, breadcrumbs: List&lt;String&gt;, customInfo: Map&lt;String, Object&gt;, metrics: Map&lt;String, String&gt;, unhandled: boolean, appKey: String, timestamp: long)</code></pre><p><strong>Valid values</strong></p><ul>
<li data-list-item-id="e4eff6b72c5b734742a05017cd15bc00e">error: required, must not be null or empty (used as _name in crash data)</li>
<li data-list-item-id="e1633289e41408872d6c12fd691b4bfa0">stackTrace: required, must not be null or empty (used as _error in crash data)</li>
<li data-list-item-id="e3a8947c1c9623be8ad8f0800e4fb3d84">breadcrumbs: optional, joined with newlines (used as _logs)</li>
<li data-list-item-id="e58ecf7bbb83db3d80d47accb97f5a2e7">customInfo: optional key-value pairs (used as _custom), invalid data types are removed</li>
<li data-list-item-id="ecb62b1a99eb7115c7dd86654d8cb25d2">metrics: required, and must contain _os and _app_version. The server accepts a crash only with _error, _app_version and _os (see Crash Reporting). Only predefined crash metric keys are accepted: _os, _os_version, _ram_total, _ram_current, _disk_total, _disk_current, _online, _muted, _resolution, _app_version, _manufacture, _device, _orientation, _run</li>
<li data-list-item-id="ead7e9dccd82689ea8a052ad316ca714a">unhandled: defaults to false; when true, _nonfatal is set to false</li>
</ul><p><strong>Logic:</strong> Builds a crash JSON object and sends it as the &amp;crash parameter. The request is immediately added to the queue and an upload is triggered.</p><p>For instance method <strong>StartView</strong></p><pre class="language-plaintext"><code class="language-plaintext">BackendMode.StartView(deviceId: String, name: String, segmentations: Map, segment: String, appKey: String, firstView: boolean, timestamp: long)</code></pre><p><strong>Valid values</strong></p><ul>
<li data-list-item-id="e198fb2079a14cc8c1b887bfdaf0047bc">name: required, the view name</li>
<li data-list-item-id="ed6872224518d8ac3e025ba02ec480a19">segment: platform or domain identifier; defaults to a platform-specific value if empty</li>
<li data-list-item-id="e9716bcb66a8e62a2f8b95da360e0ab22">firstView: if true, adds a "start":"1" segmentation entry</li>
<li data-list-item-id="e2349234d140c83c123a3c1f700b245d1">segmentations: optional additional segmentation</li>
</ul><p><strong>Logic:</strong> Records a [CLY]_view event with "visit":"1" in the segmentation. The "name" and "segment" values are added to segmentation automatically. If firstView is true, "start":"1" is also added. The event is batched through the event pool (same batching as RecordEvent).</p><p>For instance method <strong>StopView</strong></p><pre class="language-plaintext"><code class="language-plaintext">BackendMode.StopView(deviceId: String, name: String, duration: long, segmentations: Map, segment: String, appKey: String, timestamp: long)</code></pre><p><strong>Valid values</strong></p><ul>
<li data-list-item-id="ee909c50f1c00f25fb86e5e7f5548dfe0">name: required</li>
<li data-list-item-id="e60ea024e69058d5bb43b904db34f5030">duration: required, must not be negative</li>
<li data-list-item-id="eb92ae0c747f239e2953051c7ad311258">segment: platform or domain identifier</li>
<li data-list-item-id="ebb218270abf77bdc89a8cd40fa4ac1f6">segmentations: optional</li>
</ul><p><strong>Logic:</strong> Records a [CLY]_view event with the given duration. Unlike StartView, "visit" is not added and "start" is not added. The duration is passed as the event duration parameter.</p><p>For instance method <strong>ChangeDeviceIdWithMerge</strong></p><pre class="language-plaintext"><code class="language-plaintext">BackendMode.ChangeDeviceIdWithMerge(newDeviceId: String, oldDeviceId: String, appKey: String, timestamp: long)</code></pre><p><strong>Valid values</strong></p><ul>
<li data-list-item-id="ec3eb3392cefc095ec58f6f7943ec6c17">newDeviceId: required, must not be null or empty</li>
<li data-list-item-id="e596808002293c9536e26744a6fb43d19">oldDeviceId: required, must not be null or empty</li>
<li data-list-item-id="ee5ecc7443306bd4b7e80cabafa36c5b6">newDeviceId must not equal oldDeviceId</li>
</ul><p><strong>Logic:</strong> Sends a request with &amp;old_device_id=[oldDeviceId] using newDeviceId as the device_id. The server will merge data from the old device ID into the new one.</p><p>For instance method <strong>RecordDirectRequest</strong></p><pre class="language-plaintext"><code class="language-plaintext">BackendMode.RecordDirectRequest(deviceId: String, parameters: Map&lt;String, String&gt;, appKey: String, timestamp: long)</code></pre><p><strong>Valid values:</strong> parameters: required, must not be null or empty</p><p><strong>Logic:</strong> Sends a raw request with the provided key-value pairs added as request parameters, plus &amp;dr=1 to mark it as a direct request. This is a catch-all method for sending arbitrary data to the server that is not covered by other backend mode methods. Keys the SDK sets itself are reserved and removed with a warning, as for addDirectRequest (see Queue Operations).</p><h3 id="h_01BACKEND_MODE_GENERAL_INFO">General Information</h3><p>Backend mode is intended for server-side integrations where the SDK runs without a real device context. A typical use case is a backend service that collects analytics data on behalf of many users/devices and forwards it to the Countly server, for example the server of a web shop that records purchases as they happen.</p><p>Key behavioral differences from normal mode:</p><ul>
<li data-list-item-id="ec5506e69f8022a6b6539b7ebfdba6d0b">No automatic device ID generation. Every call must provide an explicit <code>device_id</code>.</li>
<li data-list-item-id="e46505f409b81549eb331afdf1252eb3a">No automatic session management. Sessions must be manually started, updated, and ended via the backend mode interface.</li>
<li data-list-item-id="e8abd602124bbacc18f7402cda3deb6c4">Multi-app support. Each call can optionally specify an <code>app_key</code> that differs from the one provided during initialization. If omitted, the init-time app key is used.</li>
<li data-list-item-id="ef9e379677445a2e72932e19feb4cedf1">No persistent storage. Events, sessions, exceptions, and user details are not written to disk. Request queue overflow is handled by dropping the oldest request (FIFO eviction).</li>
<li data-list-item-id="e17f252db441715ed6d1b7c049427f05c">Consent is ignored. Since backend mode is server-side, feature consent checks are bypassed.</li>
<li data-list-item-id="e12f4f12cbd61ba549b6f119707d18c49">The internal limits apply as in normal mode.</li>
<li data-list-item-id="e0a055ba9da60d2f1732e4c8899041c7e">No SDK Behavior Settings and no health check.</li>
<li data-list-item-id="e7947dc8b7daa0faa6ce4ec75491d4778">Standard client-side calls (RecordEvent, RecordView, SessionBegin, SetLocation, ChangeDeviceId, SetConsent, AddCrashBreadCrumb, etc.) become no-ops and log a warning.</li>
</ul><h3 id="h_01BACKEND_MODE_NETWORKING">Networking and Params</h3><p>All backend mode requests are sent to the <code>/i</code> endpoint. Every request includes a base set of parameters regardless of the specific method:</p><pre class="language-plaintext"><code class="language-plaintext">curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'app_key=APP_KEY_OF_THE_CALL' \
  --data 'device_id=DEVICE_ID_OF_THE_CALL' \
  --data 't=0' \
  --data 'timestamp=TIME_OF_THE_CALL_MS' \
  --data 'hour=HOUR' \
  --data 'dow=DAY_OF_WEEK' \
  --data 'tz=TIMEZONE_OFFSET' \
  --data 'sdk_name=SDK_NAME' \
  --data 'sdk_version=SDK_VERSION' \
  --data 'av=APP_VERSION'</code></pre><p>The <code>&amp;t=0</code> parameter is always included in backend mode requests. It is the device ID type "developer supplied", because every backend mode call provides its device ID; the server then counts these users as identified. With a salt, each request carries the checksum like any other request (see Security and Privacy). Requests go through the in-memory request queue and are sent one at a time.</p><p>Feature-specific parameters are appended to this base. For example, an event request adds:</p><pre class="language-plaintext"><code class="language-plaintext"># on top of the base parameters above
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'events=[{"key":"purchase","count":1,"sum":2.99,"timestamp":1761638400000,"hour":10,"dow":2}]'</code></pre><p>Session requests append session-specific params:</p><pre class="language-plaintext"><code class="language-plaintext">// Begin session
&amp;begin_session=1&amp;metrics=URL_ENCODED_JSON

// Update session
&amp;session_duration=SECONDS

// End session
&amp;end_session=1&amp;session_duration=SECONDS</code></pre><p>User properties are sent as:</p><pre class="language-plaintext"><code class="language-plaintext">&amp;user_details=URL_ENCODED_JSON</code></pre><p>Crash data is sent as:</p><pre class="language-plaintext"><code class="language-plaintext">&amp;crash=URL_ENCODED_JSON</code></pre><p>Device ID merge requests include:</p><pre class="language-plaintext"><code class="language-plaintext">&amp;old_device_id=URL_ENCODED_OLD_ID</code></pre><p>Direct requests include:</p><pre class="language-plaintext"><code class="language-plaintext">&amp;dr=1&amp;custom_param1=value1&amp;custom_param2=value2</code></pre><h3 id="h_01BACKEND_MODE_EVENT_POOL">Event Batching</h3><p>In backend mode, events are not sent individually. They are accumulated in a multi-level event pool organized by app key and device ID. Three thresholds control when events are flushed into requests:</p><ul>
<li data-list-item-id="ef67ab18b2151563b81a6cf843a345556">
<strong>Per-device threshold</strong> (default 10): When the event count for a specific device ID within an app key reaches this limit, those events are flushed.</li>
<li data-list-item-id="e212c72b6faf2461386d3c3a593b0ae2a">
<strong>Per-app threshold</strong> (default 1000): When the total event count across all device IDs for a single app key reaches this limit, all events for that app key are flushed.</li>
<li data-list-item-id="e2ff6c80d31ae73bee547029c0e4680ca">
<strong>Global threshold</strong> (default 10000): When the total event count across all app keys and device IDs reaches this limit, all events are flushed.</li>
</ul><p>Additionally, the SDK's update timer triggers a full dump of all buffered events regardless of thresholds.</p><h3 id="h_01BACKEND_MODE_STORAGE">Storage</h3><p>Backend mode disables persistent storage entirely. Events, sessions, exceptions, user details, and the request queue are held only in memory:</p><ul>
<li data-list-item-id="e255217c71c4a80305cbac8de3502f47e">Events are not saved to disk. They exist in the in-memory event pool until flushed into requests.</li>
<li data-list-item-id="e8d232ab8681d634f2319a94dde1596f1">The request queue is not persisted. If the process terminates before requests are sent, queued data is lost.</li>
<li data-list-item-id="eeea0b90fefecd2f90feff0a7f095ee84">User details changes are not written to storage.</li>
<li data-list-item-id="e689808c338e8ec74c29feda1fb001ea7">Session state is not persisted. Session files are not loaded during init and not saved during operation.</li>
</ul><p>This design is intentional: backend mode is expected to run in server environments where disk I/O for analytics state is unnecessary and where the process lifecycle is managed externally. The app therefore gives the SDK time to send the queue before the process ends; whatever is still in memory then is lost.</p><h1 id="h_01PLATFORM_SPECIFICS">Platform Specifics</h1><p>Most platform rules live with the feature they belong to. This section holds the platform features that have no feature section of their own, and points to the platform rules that are described elsewhere.</p><p>Platform rules elsewhere in this guide:</p><ul>
<li data-list-item-id="e9c9e8e2613f0af13697e81009b46c355">
<strong>App SDKs</strong> - app lifecycle and automatic sessions (Sessions), automatic views (View Tracking), native crashes (Crash Reporting), web view UI (Init Configuration), console logs in production builds (Logging), app crawlers (Bot/Crawler Detection), notification display, intent targets and notification service extensions (Push Notifications).</li>
<li data-list-item-id="ebdf5bb194d5fe2b213999052c7ae47f8">
<strong>Server SDKs</strong> - manual sessions only (Sessions), sending the queue before the process ends (Backoff Mechanism), and Backend Mode.</li>
<li data-list-item-id="ebcb567f9a3260f1f17f5f51a1bb9d74e">
<strong>Browser SDKs</strong> - calls before init (General SDK Structure Overview), request storage across tabs (SDK Storage and Requests), bots and prerendered pages (Bot/Crawler Detection), sessions across page loads (Sessions), the device ID from the page URL (Device ID Management), Web Push through a service worker (Push Notifications), messages from content and widgets through postMessage (Content Zone, User Feedback), and Heatmaps.</li>
</ul><h2 id="h_01PLATFORM_BROWSER">Browser SDKs</h2><h3 id="h_01PLATFORM_BROWSER_LINKS">Link Tracking</h3><p>Link tracking shows which links visitors click, for example to see how many leave the site through a partner link.</p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.trackLinks(parent?: Element)</code></pre><p><strong>Valid values:</strong> parent: the element whose links are tracked. Optional; the whole document when not given.</p><p><strong>Logic:</strong> Records a "linkClick" event when the visitor clicks a link.</p><ul>
<li data-list-item-id="e665c9820a9baa152c90b08898d30f72c">Listens to clicks on the parent element, or on the whole document, and finds the closest link (an "a" element) around the clicked element. Clicks outside links are ignored</li>
<li data-list-item-id="e791b116a52779660dcfc8ca381d0aefa">Segmentation: "href" (the link's address), "text" (its visible text), "id" (its element ID) and "view" (the page, the same value a view of that page gets as its name, see View Tracking). Internal limits apply to them</li>
<li data-list-item-id="e001612815bc5487dd6866e4bf0265e75">Needs the "clicks" consent at the moment of the click, not the "events" consent</li>
<li data-list-item-id="e97a27c57da8027e319cc550b3d88ca76">The key has no "[CLY]_" prefix, so the server shows the event with the app's custom events, and the behavior settings filters for custom events apply to it</li>
<li data-list-item-id="e522d74ff6eb462628ed7c11b4b9f32ee">The event queue is stored on every change, so a click that leaves the site before the next heartbeat is sent with the next page load of the site</li>
</ul><h3 id="h_01PLATFORM_BROWSER_FORMS">Form Tracking</h3><p>A browser SDK can record form submissions, and it can fill the user profile from the forms visitors submit.</p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.trackForms(parent?: Element, trackHidden?: boolean)
CountlyInstance.collectFromForms(parent?: Element, useCustom?: boolean)</code></pre><p><strong>trackForms</strong> - records a "formSubmit" event when a form inside the parent element (or the whole document) is submitted:</p><ul>
<li data-list-item-id="e82015fa5d791f65d9bb833534f9ffae6">Segmentation: the form's "id", "name", "action" and "method", and one "input:&lt;name&gt;" key per field with the field's value (several values are joined with ", "). Internal limits apply to them</li>
<li data-list-item-id="e2867a86a862182d0cce0281d0b6d0d3b">Hidden fields are recorded only with trackHidden. Password fields, and fields marked to be ignored (the class cly_user_ignore, on the field or on an element around it), are never read</li>
<li data-list-item-id="effe404c47ce0d2372ce775932feaf5cf">Needs the "forms" consent at the moment of the submission, not the "events" consent</li>
<li data-list-item-id="eae4704f9dafd921c710db892fdbe5197">The key has no "[CLY]_" prefix, so the server shows the event with the custom events, and the behavior settings filters for custom events apply to it</li>
</ul><p><strong>collectFromForms</strong> - fills user profile fields from a submitted form:</p><ul>
<li data-list-item-id="e54c5242ceec672f821be9ddf490df16e">It recognizes the email, username, phone and organization fields by their type, name, ID or label, and takes a field with the class cly_user_&lt;key&gt; as that profile key</li>
<li data-list-item-id="ed981c809b6391c54e233e2b5ea2f39d6">Password fields and fields marked to be ignored are never read</li>
<li data-list-item-id="e9737fd11055daefbcbf04e148bab3d40">The values are saved as user profile changes (see User Profiles); with useCustom, as custom properties</li>
<li data-list-item-id="ef7208057fd6a2d17e5a9f949d18311fa">Needs the "users" consent</li>
</ul><h3 id="h_01PLATFORM_BROWSER_IGNORE">Ignoring Visitors</h3><p>Some visits should create no data at all. A browser SDK decides this at init, before it records anything, and then creates no requests for the whole page load:</p><ul>
<li data-list-item-id="e4c59fa05366cbb3e54e6e74039cc3d0a">
<strong>Bots and crawlers</strong> - detected from the user agent (see Bot/Crawler Detection). On by default (<code>ignore_bots</code>).</li>
<li data-list-item-id="e1212bccdea8018b09ea5303a8dbaff34">
<strong>Prerendered pages</strong> - pages the browser prepares in advance, which the visitor may never see. On by default (<code>ignore_prefetch</code>).</li>
<li data-list-item-id="ef825a13916e5ecbc7b20b8396cc57964">
<strong>Visitors the site excludes</strong> - the developer can mark the current visitor as ignored in the init config (<code>ignore_visitor</code>), for example for the site's own staff or for test traffic.</li>
</ul><p>Letting a visitor opt out of tracking is done with consent (see User Consent), not with a separate opt-out switch: consent gives the visitor a choice per feature, and the server learns the state.</p><h3 id="h_01PLATFORM_BROWSER_STORAGE">Storage Modes</h3><p>A browser offers several places to keep data, and some sites can't or won't use all of them. A browser SDK lets the developer choose in the init config where it keeps its data: the request and event queues, the device ID, the stored behavior settings and the other feature data.</p><ul>
<li data-list-item-id="e968543e878e7b4d72893eefebc1c0118">
<strong>default</strong> - localStorage, and cookies where localStorage is not available.</li>
<li data-list-item-id="e2ec5304d0667e98ba4268d7be051176d">
<strong>localstorage</strong> - localStorage only. Where it is not available, nothing is stored.</li>
<li data-list-item-id="e83ab9a226dae9b505453087e465442c3">
<strong>cookie</strong> - cookies only. They are kept for 30 days.</li>
<li data-list-item-id="e980b5656c4818919a15afc5bfb634e5d">
<strong>none</strong> - nothing is stored, and the SDK works in memory only. A device ID that the developer doesn't provide is generated again on every page load, and requests that were not sent before the page is left are lost.</li>
<li data-list-item-id="eae0f28b8e3f4f958dccc545fc8cf9c80">
<strong>A storage object</strong> - the developer passes an object with getItem, setItem and removeItem, for environments without browser storage or with their own storage rules.</li>
</ul><p>Rules for all modes:</p><ul>
<li data-list-item-id="e38a12f2dec2df6a95b9b0fc27a98bd6e">Every key starts with the app key, and with the developer's namespace when one is set, so that several Countly setups on one site don't read each other's data.</li>
<li data-list-item-id="e3bb15e65ab50147a4d9ff1fb4dad9f2d">When the chosen storage fails, the SDK logs it, counts it in the health check (log code w502 when it falls back to cookies, e501 when a write fails), and keeps working in memory.</li>
<li data-list-item-id="e1512c60509c1e57e4214535e55298d90">The mode is read once, at init.</li>
</ul><h1 id="h_01SDK_SPECIFICS">SDK Specifics</h1><p>Some rules apply to one SDK, or to one kind of SDK, because of its language or the way it is delivered. They are collected here.</p><h2 id="h_01SDK_SPECIFICS_CPP">C++ SDK</h2><p>The C++ SDK runs on many systems, from desktops to embedded devices, and can't assume that a network library or a cryptography library is available. It can therefore be built without them, and the app supplies the missing piece through a hook.</p><h3 id="h_01SDK_SPECIFICS_CPP_HTTP">App-Supplied HTTP Client</h3><pre class="language-plaintext"><code class="language-plaintext">Countly::setHTTPClient(client: HTTPClientFunction)</code></pre><pre class="language-plaintext"><code class="language-plaintext">HTTPClientFunction: (usePost: bool, path: String, data: String) -&gt; HTTPResponse
HTTPResponse:       { success: bool, data: JSON }</code></pre><p><strong>Logic:</strong> Lets the app send the SDK's requests with its own HTTP client.</p><ul>
<li data-list-item-id="e5b2a326ca546e9e288311bdf09b12193">In a build without the SDK's own HTTP client (COUNTLY_USE_CUSTOM_HTTP), the app must set it. Without it, no request can be sent: every attempt fails with an error log, and the requests stay in the queue</li>
<li data-list-item-id="ea4a405ed7a0f27d78d39cb7fca9c80eb">In other builds it is optional. When set, it replaces the built-in client (libcurl, or WinHTTP on Windows)</li>
<li data-list-item-id="e80b511d15a6311ce2d63d946637f42da">The SDK passes the endpoint path ("/i", "/o/sdk"), the encoded request data, and whether to send it as POST, which is always true (see Using GET or POST). The client sends the data to the server URL plus the path, as the body of a POST with "application/x-www-form-urlencoded", and applies the timeouts, proxy and certificate rules the app needs</li>
<li data-list-item-id="e174db13002e6d7884a5625973bd2a490">The client returns success true only for a 2xx status, with the parsed JSON body in data. The SDK applies its usual checks on top, for example the "result" field of a queued request</li>
<li data-list-item-id="e342968a4709c42bf2ba64217570f3846">The SDK calls it from its own thread. It must not call back into the SDK</li>
</ul><h3 id="h_01SDK_SPECIFICS_CPP_SHA256">App-Supplied SHA-256</h3><pre class="language-plaintext"><code class="language-plaintext">Countly::setSha256(hash: SHA256Function)</code></pre><pre class="language-plaintext"><code class="language-plaintext">SHA256Function: (input: String) -&gt; String</code></pre><p><strong>Logic:</strong> Lets the app compute the SHA-256 hash that parameter tampering protection needs (see Security and Privacy).</p><ul>
<li data-list-item-id="e938eb7dc830836d4a87c39a1b37a1d3a">In a build without the SDK's own cryptography (COUNTLY_USE_CUSTOM_SHA256, for example a build without OpenSSL), the app must set it when a salt is used. Without it, the SDK logs an error and can't compute the checksum, so the server rejects the requests</li>
<li data-list-item-id="e6eb467b8ceb604286935d195f17a5056">The function returns the hash of the whole input as hexadecimal text, 64 characters long</li>
<li data-list-item-id="e5c11ee52baa04624ebaa55e193cf78ff">In other builds, the SDK uses its own implementation and doesn't call it</li>
</ul><h2 id="h_01SDK_SPECIFICS_BRIDGE">Bridge SDKs</h2><p>A bridge SDK (Flutter, React Native and similar) wraps the native SDKs of the platforms it runs on. Its rules are spread through this guide; in short:</p><ul>
<li data-list-item-id="e4f4cc1a457f9fd89591c276927a74f6a">It sends its own name and version instead of the native SDK's (see SDK Metadata).</li>
<li data-list-item-id="e75b29c6f2ec200b999654ad7a24c3252">It passes every config option and call it offers on to the native SDK, which does the work: queues, storage, sessions, behavior settings, health checks and the connection test. The bridge doesn't keep a second copy of them.</li>
<li data-list-item-id="e6bec572bbb178531e5cf485ac20a8c16">It offers the calls that act on the whole SDK and passes them on too: disableHealthCheck, changeServerUrl, changeAppKey, the queue operations, the experimental options and halt.</li>
<li data-list-item-id="eba000f43f23f4343acad3e357c625f23">Errors of its own language, for example Dart or JavaScript errors, are recorded as crashes through the native SDK, and those it catches as unhandled get "_nonfatal" false (see Crash Reporting).</li>
<li data-list-item-id="e5062658f2de57404111eb65053bcc791">Callbacks from the native SDK reach the app in the bridge's own environment, on the thread its platform expects (see Thread Safety).</li>
</ul><h1 id="01H821RTQ83FE200Z8NARD5GCJ">Experimental</h1><p>This section describes features that are under development and in a prototype phase. They are turned on through the experimental part of the config, and their names and the data they record can still change.</p><h2 id="h_01EXPERIMENTAL_VISIBILITY">Visibility Tracking</h2><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.experimental.enableVisibilityTracking()</code></pre><p><strong>Logic:</strong> Enables visibility tracking for events and views. When enabled, the SDK tracks whether the app is in the foreground or background at the time an event or view is created, and records this as part of the data.</p><ul>
<li data-list-item-id="eb804025cb1244b1fa03327beadc676a5">Every event the SDK records gets "cly_v" in its segmentation: 1 when the app is in the foreground, 0 when it is in the background. Anything but the background counts as foreground, for example an app under a system dialog.</li>
<li data-list-item-id="e0cc256db0387775892a17eb0d2b5600e">A view gets it in the event sent when the view starts. The event sent when a view ends doesn't get it.</li>
<li data-list-item-id="e8dc14b788cac62195a4eaafe41203089">Browser SDKs use the visibility of the page: 1 while the page is visible.</li>
<li data-list-item-id="ee3e0020968464965ba627b1a3054449c">The key is added after the segmentation filters and the internal limits, so neither removes it.</li>
</ul><h2 id="h_01EXPERIMENTAL_PREVNAME">Previous Name Recording</h2><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.experimental.enablePreviousNameRecording()</code></pre><p><strong>Logic:</strong> Enables recording of the previous view name for view events and the current view name for custom events. This adds contextual navigation information to the recorded data.</p><ul>
<li data-list-item-id="eab1f232f62811d3d95863e94f9619649">View events get "cly_pvn": the name of the view shown before this one.</li>
<li data-list-item-id="edbd1448ed7974f9b51b6bc8ce204e867">Custom events get "cly_cvn": the name of the view shown when the event is recorded, and "cly_pen": the key of the previous custom event.</li>
<li data-list-item-id="e729bf500fed3019d85dc8b36f790da5b">A value that doesn't exist yet, such as the previous view of the first view, is sent as an empty string.</li>
<li data-list-item-id="e1ea40142cf74dd3c30794e84085e9bee">The SDK's own events other than views (keys starting with "[CLY]_") don't get these keys, and they don't count as the previous event.</li>
<li data-list-item-id="ef58075a1ba77e432510fd7ef17f37df6">The keys are added after the segmentation filters and the internal limits.</li>
</ul><p>The server stores these keys as ordinary segmentation.</p><h1 id="01H821RTQ8E32MD3GHXYVV4WCZ">Legacy Features</h1><p>This section keeps earlier APIs for the SDKs that still offer them. New SDKs implement the current APIs instead: User Feedback for ratings, and Remote Config.</p><h2 id="h_01LEGACY_STAR_RATING">Star Rating (Legacy)</h2><p>The legacy star rating and rating widget APIs predate the unified feedback widget system. They are retained for backward compatibility but new integrations should prefer the feedback widget API in the User Feedback section.</p><h3 id="h_01LEGACY_STAR_RATING_EXPOSED">Exposed Methods</h3><p><strong>Config Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyConfig.setStarRatingSessionLimit(limit: int)
CountlyConfig.setStarRatingCallback(callback: StarRatingCallback)
CountlyConfig.setStarRatingTextTitle(title: String)
CountlyConfig.setStarRatingTextMessage(message: String)
CountlyConfig.setStarRatingTextDismiss(text: String)
CountlyConfig.setIfStarRatingDialogIsCancellable(isCancellable: boolean)
CountlyConfig.setIfStarRatingShownAutomatically(isShown: boolean)
CountlyConfig.setStarRatingDisableAskingForEachAppVersion(isDisabled: boolean)</code></pre><p><strong>Instance Methods</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.recordRatingWidgetWithID(widgetId: String, rating: int, email: String, comment: String, userCanBeContacted: boolean)
CountlyInstance.presentRatingWidgetWithID(widgetId: String, closeButtonText: String, callback: FeedbackRatingCallback)
CountlyInstance.showStarRating(callback: StarRatingCallback)</code></pre><h3 id="h_01LEGACY_STAR_RATING_GENERAL">General Information</h3><p>The legacy star rating is a native 1-to-5 dialog that can be shown manually via <code>showStarRating</code> or automatically when the session count reaches a configured threshold (<code>setStarRatingSessionLimit</code>, 5 sessions by default). The threshold is tracked per app version by default (configurable to once per app lifetime via <code>setStarRatingDisableAskingForEachAppVersion</code>).</p><p>The legacy rating widget methods (<code>recordRatingWidgetWithID</code>, <code>presentRatingWidgetWithID</code>) interact with server-created rating widgets using the older <code>/o/feedback/widget</code> API. The <code>presentRatingWidgetWithID</code> method checks device type targeting (phone/tablet/desktop) before display.</p><h3 id="h_01LEGACY_STAR_RATING_IMPL">Implementation Details</h3><p>For instance method <strong>recordRatingWidgetWithID</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.recordRatingWidgetWithID(widgetId: String, rating: int, email: String, comment: String, userCanBeContacted: boolean)</code></pre><p><strong>Validation</strong></p><ul>
<li data-list-item-id="edf90e4991644db26faa31b0879e8ca50">widgetId must be a non-empty string (reject otherwise).</li>
<li data-list-item-id="ec3bcbfde8bfed23891ae0b89719555b5">rating must be a whole number from 1 to 5; otherwise the call is ignored with a warning. The SDK never moves a rating into the range.</li>
</ul><p><strong>Logic:</strong> Records an event with key "[CLY]_star_rating" and the following segmentation:</p><ul>
<li data-list-item-id="e44f62476135be0bdcc1017b10e6c5090">widget_id: provided widget ID</li>
<li data-list-item-id="e13819ce0f04987f854bfb1f282c28d8a">rating: the given rating</li>
<li data-list-item-id="e74ee2e4a755e7b9ec30a73ca407ec9fc">contactMe: userCanBeContacted value</li>
<li data-list-item-id="ead1a9b10ce10bd7617471753bb3db84f">email: provided email</li>
<li data-list-item-id="e67f8369d6dd181677e8b45c19db13aff">comment: provided comment</li>
<li data-list-item-id="e63280ba06c95538d9f2852eda84b527a">platform: current SDK platform</li>
<li data-list-item-id="e22da6ff5b8a8cf31fda31b426ec4e972">app_version: current app version</li>
</ul><p>For instance method <strong>presentRatingWidgetWithID</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.presentRatingWidgetWithID(widgetId: String, closeButtonText: String, callback: FeedbackRatingCallback)</code></pre><p><strong>Logic</strong></p><ol>
<li data-list-item-id="e58da90c09d765a6b896c0f87bf1fcb58">Fetches the widget configuration from /o/feedback/widget, with widget_id and the base request parameters in the body.</li>
<li data-list-item-id="ee020b31e061f60ed4f694f0dfc0f47de">Checks the widget's device type targeting (phone, tablet, desktop) against the current device. If the current device type is not in the target list, the widget is not shown.</li>
<li data-list-item-id="e4d013a58cf6f58249218694a3c3e70c8">If targeting passes, displays the widget in a WebView with the provided closeButtonText for the native close button.</li>
<li data-list-item-id="e459e2d8b32d8479d57582f6e12653c56">Calls the callback on completion or error.</li>
</ol><p>For instance method <strong>showStarRating</strong></p><pre class="language-plaintext"><code class="language-plaintext">CountlyInstance.showStarRating(callback: StarRatingCallback)</code></pre><p><strong>Logic:</strong> Displays a native 1-to-5 star rating dialog. The dialog title, message, and dismiss button text are configurable via CountlyConfig (each platform has its own default texts, for example the message "How would you rate the app?"). If the user selects a rating:</p><ul>
<li data-list-item-id="ebaca858fa0bb5c79c3489aa223cd6ca7">Records an event with key "[CLY]_star_rating" and segmentation: platform, app_version, rating (1-5).</li>
<li data-list-item-id="ee0fa64553f2e1bbd08438a2f310e8caf">Calls the callback with the selected rating.</li>
</ul><p>If the user dismisses without rating, no event is recorded.</p><h3 id="h_01LEGACY_STAR_RATING_CONSENT">Consent</h3><p>All legacy star rating and rating widget operations require <strong>"star-rating" consent</strong>:</p><ul>
<li data-list-item-id="e2ae7e285af93843c9f5caead85b35098"><code>recordRatingWidgetWithID</code></li>
<li data-list-item-id="ecc43c79b03456b6d1e00d7fadb9c793d"><code>presentRatingWidgetWithID</code></li>
<li data-list-item-id="e964d3b3c364355c2857b3e2e8c7f9454"><code>showStarRating</code></li>
<li data-list-item-id="e01455443c8468e45e36175eadfe86185">Automatic star rating display on session count threshold</li>
</ul><h3 id="h_01LEGACY_STAR_RATING_NETWORKING">Networking and Params</h3><p><strong>Legacy rating widget config</strong></p><p>Fetches the rating widget configuration to check device type targeting before display.</p><pre class="language-plaintext"><code class="language-plaintext">curl --request POST \
  --url 'https://YOUR_SERVER/o/feedback/widget' \
  --data 'widget_id=WIDGET_ID'</code></pre><h3 id="h_01LEGACY_STAR_RATING_STORAGE">Storage</h3><p>Star rating preferences are persisted locally using platform-specific storage (e.g., SharedPreferences on Android, localStorage on Web). The following values are stored:</p><ul>
<li data-list-item-id="e308c8350c6d309318718e0e389131324">Session count for automatic display threshold tracking</li>
<li data-list-item-id="e25505aff2015b9273e0a5124c274a16f">Whether the star rating has been shown for the current app version</li>
<li data-list-item-id="eb8e14df2dcce723e6e2af1cd9215ab9b">The app version for which the star rating was last shown</li>
<li data-list-item-id="e2b4f8a2b5cb56feb98ade2530fa33981">Custom dialog text (title, message, dismiss button text)</li>
</ul><h2 id="01H821RTQ8R9M4X5A2XA17HH61">Remote Config (Legacy)</h2><p>First off, interaction with the Countly Server for the Remote Config feature should be done after you have checked the available API information. The <a href="https://api.count.ly/api/remote-config/o-sdk-fetch">Remote Config API documentation</a> for legacy remote config API includes information about an earlier implementation. This legacy API uses 'method=fetch_remote_config' in the request while fetching the remote config object <em>and</em> enrolling the user to A/B testing automatically.</p><p>The latest API, on the other hand, fetches the remote config object while giving us the ability to enroll the user in the A/B testing or not. This can be done by utilizing 'method=rc' and 'oi=1'(opting in/enrolling the user) or 'oi=0'(opting out/not enrolling the user) in the request.</p><p>There is also another API that is used for enrolling the user to A/B testing for the selected remote config keys without fetching the remote config object. This can be done by using the 'method=ab' in your request.</p><p>Their usage can be seen below. Like every request, they are sent as POST to <code>/o/sdk</code>, with these parameters in the body (see Using GET or POST):</p><pre class="language-plaintext"><code class="language-plaintext">// legacy API
method=fetch_remote_config, metrics, app_key, device_id, ... (optional: keys, omit_keys)

// latest API for remote config
method=rc, metrics, app_key, device_id, ... (optional: keys, omit_keys, oi)

// enrolling users
method=ab, keys, app_key, device_id, ...
</code></pre><p>There are 2 init time config flags associated with these APIs: <em>rcAutoOptinAb</em> (true by default) and <em>useExplicitRcApi</em> (false by default). These flags enable users to change between APIs and control the A/B testing enrolling process. <em>useExplicitRcApi</em> lets the user use the latest API if it is set to true. <em>rcAutoOptinAb</em> decides if auto enrolling (oi=1) must be on (oi=1) or not (oi=0) when using the latest API. Setting it to false should automatically trigger the usage of the latest API and should log a warning to the user.</p><h3 id="01H821RTQ843R82K27AE6V09V9">Automatic Fetch</h3><p>The Remote Config feature allows app developers to change the behavior and appearance of their applications at any time by creating or updating custom key-value pairs on the Countly Server.</p><p>There should be a flag upon initial config to enable the automatic fetching of the remote config upon SDK start. If this flag is set, the SDK will automatically fetch the remote config from the server and store it locally. A locally stored remote config should reflect the server response as is, overwriting any existing remote config. No merging or partial updating. Automatic fetching is performed at SDK start and after a device ID change (see Device ID Change below), not with every begin session. There should also be a callback on the initial config to inform the developer about the results of automatic fetching the remote config.</p><p>e.g. <code>config.enableRemoteConfig = true;</code></p><h3 id="01H821RTQ8QMZHEBPQTH1TEENH">Manual Fetch</h3><p>There should be a method/function to fetch the remote config manually anytime the developer would like. Just like with automatic fetch, this method will fetch the remote config from the server and store it locally. A locally stored remote config should reflect the server response as is, overwriting any existing remote config. No merging or partial updating. This method should take a callback argument to inform the developer about the results of manually fetching the remote config. Callback on initial config should not be affected by manual fetchings, as it is for automatic fetchings only.</p><p>e.g. <code>updateRemoteConfig(callback(){ })</code></p><h3 id="01H821RTQ8PZJWW6459JAM8D6W">Getting Values</h3><p>There should be a method to get remote config values for a given key. It will return the value for a given key. If the key does not exist, or the remote config has yet to be fetched, this method should return nil or null or however the platform handles the absence of values. If the server is not reachable, this method should return the last fetched and locally stored value if available.</p><p>e.g. <code>remoteConfigValueForKey(key)</code></p><h3 id="01H821RTQ822HR5EB6F9TYDR0T">Keys and Omit Keys</h3><p>There should be 2 additional methods for manual fetching: one for specifying which keys will be updated and one for specifying which keys will be ignored.</p><p>These methods should take an array of keys as an argument, in addition to callbacks, and send requests with <code>keys</code> or <code>omit_keys</code> parameter. For the result of these requests, only the keys in the response should be updated in local storage, not a complete overwrite as with an automatic or standard manual fetch.</p><p>e.g. <code>updateRemoteConfigForKeysOnly(keys, callback(){ })</code> e.g. <code>updateRemoteConfigExceptKeys(keys, callback(){ })</code></p><p>Example case: Local storage reflecting server as is (after an automatic or manual fetch):</p><pre class="language-plaintext"><code class="language-plaintext">{
  "a": "x",
  "b": "y",
  "c": "z",
}</code></pre><p>Calling update for specified keys only:</p><pre class="language-plaintext"><code class="language-plaintext">updateRemoteConfigForKeysOnly(["a"], callback(){ });
</code></pre><p>Response:</p><pre class="language-plaintext"><code class="language-plaintext">{
  "a": "xx",
}
</code></pre><p>Local storage:</p><pre class="language-plaintext"><code class="language-plaintext">{
  "a": "xx",
  "b": "y",
  "c": "z",
}
</code></pre><h3 id="01H821RTQ8H0HJ4EBGMH3XX2FB">A/B Testing</h3><p>There should be a call to enroll users in the A/B testing without triggering any other action. This call should be named something similar to <em>enrollUserToAb</em> and should have one parameter named <em>keys</em>. This parameter should be an array of string key values. If an empty array or no value at all is provided the function should be terminated and should log a warning. Else the <em>keys</em> should be stringified and added to the request as 'keys=stringified_values_here'. The response can be parsed and put out as a log. If all is good the response's result field should return something like "Successfully enrolled the user to given keys".</p><h3 id="01H821RTQ8VYEGXZA4K0QJ6Q5R">Consents</h3><p>In case where the <code>consentRequired</code> flag is set upon initial config, remote config actions should only be executed if the "remote-config" consent is given. Additionally, if <code>metrics</code> consent is given, the remote config requests will have <code>metrics</code> info, as described in Remote Config and Device Metrics.</p><h3 id="01H821RTQ8QPZMM69K8HYBPQW7">Device ID Change</h3><p>After a device ID change, the locally stored remote config should be cleaned, and an automatic fetch should be performed if enabled upon initial config. The legacy calls share the stored values with the current API, so value caching and the wait after a change with merge apply as described in Remote Config.</p><h3 id="01H821RTQ8P17JFY9MQTQP11AG">Salt</h3><p>Remote config requests need to include the checksum if enabled upon initial config. The checksum is calculated as for all other requests (see Security and Privacy).</p>