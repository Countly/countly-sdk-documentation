---
title: "HarmonyOS"
id: 27089854037276
url: https://support.countly.com/hc/en-us/articles/27089854037276-HarmonyOS
section: "SDK Specs"
edited_at: 2026-05-20T08:48:07Z
---

<p>This documentation is for the Countly HarmonyOS SDK version 26.1.X. The SDK is written in ArkTS and targets HarmonyOS NEXT using the Stage model.</p><p>The Countly HarmonyOS SDK requires HarmonyOS NEXT 5.0 or later (API level <strong>12+</strong>), the Stage model, and ArkTS strict mode. The SDK is shipped as a standard HarmonyOS library module and does not depend on any platform-specific UI framework beyond what the Stage model provides.</p><p>To examine the example integrations please have a look <a href="#h_01HND_EXAMPLE">here</a>.</p><h1 id="h_01HND_ADDSDK">Adding the SDK to the Project</h1><p>The SDK is distributed as a prebuilt <code>.har</code> attached to <a href="https://github.com/Countly/countly-sdk-hos/releases/tag/26.1.0" target="_blank" rel="noopener noreferrer">GitHub Release</a>.</p><p>Download <code>countly-sdk-hos-26.1.0.har</code> from the published release. Optionally verify the artifact against the published <code>.sha256</code>:</p><pre class="language-bash">shasum -a 256 -c countly-sdk-hos-26.1.0.har.sha256</pre><p>Drop the file into your application module, for example <code>entry/libs/countly-sdk-hos-26.1.0.har</code>. And, reference it from your module-level <code>oh-package.json5</code>:</p><pre class="wysiwyg-code-block"><code class="language-json">{
  "dependencies": {
    "countly-sdk-hos": "file:./libs/countly-sdk-hos-26.1.0.har"
  }
}</code></pre><p>If you prefer to vendor the SDK directly, clone the repository into your project's <code>libs</code> folder and reference it as a local path:</p><pre class="wysiwyg-code-block"><code class="language-json">{
  "dependencies": {
    "countly-sdk-hos": "file:../libs/countly-sdk-hos"
  }
}</code></pre><h1 id="h_01HND_INTEGRATION">SDK Integration</h1><p>Before you can use any functionality, you have to initialize the SDK. The <strong>recommended</strong> place to do this is in an <code>AbilityStage</code>. Initialising from <code>UIAbility.onCreate</code> also works (covered <a href="#h_01HND_INIT_UIABILITY">below</a>) but has a cold-boot timing caveat.</p><h2 id="h_01HND_MINIMAL">Recommended: AbilityStage Initialization</h2><p><code>AbilityStage.onCreate</code> runs <strong>once per HAP module process, before any UIAbility is created</strong>. Initialising the SDK there means the internal <code>applicationStateChange</code> and <code>abilityLifecycle</code> subscriptions are registered ahead of every platform foreground transition: the very first session and auto-view on cold boot are captured cleanly.</p><p>Create <code>entry/src/main/ets/myabilitystage/MyAbilityStage.ets</code>:</p><pre class="wysiwyg-code-block"><code class="language-typescript">import AbilityStage from '@ohos.app.ability.AbilityStage';
import { Countly, CountlyConfig } from 'countly-sdk-hos';

export default class MyAbilityStage extends AbilityStage {
  onCreate(): void {
    const config = new CountlyConfig(
      this.context,          // common.Context (AbilityStageContext here)
      'https://YOUR_SERVER', // your Countly server URL
      'YOUR_APP_KEY'         // your app key from the dashboard
    );
    // onCreate is a synchronous void hook, fire-and-forget the async init.
    Countly.initShared(config).catch((err) =&gt; console.error(`Countly init failed: ${err}`));
  }
}</code></pre><p>Wire the AbilityStage at the module level in <code>entry/src/main/module.json5</code> (this is what tells the platform to load <code>MyAbilityStage</code> instead of the default no-op stage):</p><pre class="wysiwyg-code-block"><code class="language-json">{
  "module": {
    "srcEntry": "./ets/myabilitystage/MyAbilityStage.ets"
  }
}</code></pre><p>With this in place, your <code>EntryAbility</code> carries no SDK code: no <code>Countly.initShared</code> call, no <code>onForeground</code> or <code>onBackground</code> overrides.</p><div class="callout callout--info"><p><strong>AbilityStageContext vs UIAbilityContext.</strong> The context passed into <code>CountlyConfig</code> from an <code>AbilityStage</code> is an <code>AbilityStageContext</code>. Sessions, views, events, crashes, user profiles, and storage all work fine off it. The external-URL-opener path used by Content and Feedback overlays needs <code>startAbility</code> which is only on <code>UIAbilityContext</code>. If you re-enable those modules, call <code>setExternalUrlOpener(...)</code> from a UIAbility's <code>onForeground</code>.</p></div><h2 id="h_01HND_INIT_UIABILITY">Alternative: UIAbility Initialization</h2><p>If you would rather not add an <code>AbilityStage</code>, you can initialize the SDK from <code>EntryAbility.onCreate</code> instead. The SDK still works end-to-end, but be aware that the platform's first foreground transition may fire before the long async <code>init()</code> chain (storage + device-id resolve + module inits + Server Behavior Settings fetch) resolves. In that race the very first session and auto-view of a cold launch may be missed; subsequent foreground/background cycles are unaffected.</p><pre class="wysiwyg-code-block"><code class="language-typescript">import UIAbility from '@ohos.app.ability.UIAbility';
import { Countly, CountlyConfig } from 'countly-sdk-hos';

export default class EntryAbility extends UIAbility {
  async onCreate(want, launchParam): Promise&lt;void&gt; {
    const config = new CountlyConfig(this.context, 'https://YOUR_SERVER', 'YOUR_APP_KEY');
    await Countly.initShared(config);
  }
}</code></pre><p>The call is asynchronous because HarmonyOS <code>@ohos.data.preferences</code> initialization is asynchronous. Make sure you <code>await</code> it before calling any other SDK method.</p><p>The <code>CountlyConfig</code> builder exposes fluent setters for every init-time option. To configure the SDK, chain them on the config object and pass the result to <code>initShared</code>.</p><div class="callout callout--info"><p>If you are in doubt about the correctness of your Countly SDK integration, enable logging and inspect the <code>hilog</code> output to confirm each request is recorded.</p></div><h2 id="h_01HND_LIFECYCLE">Lifecycle Callbacks</h2><p>The SDK auto-subscribes to HarmonyOS's <code>applicationStateChange</code> and <code>abilityLifecycle</code> events during <code>initShared</code> / <code>createInstance</code>, so foreground / background transitions drive sessions, views, and the event queue without any UIAbility wiring on your side. With AbilityStage initialization (recommended, see <a href="#h_01HND_MINIMAL">above</a>), the subscriptions are in place before the first UIAbility is created: every transition, including the cold-boot one, reaches the SDK.</p><pre class="wysiwyg-code-block"><code class="language-typescript">import AbilityStage from '@ohos.app.ability.AbilityStage';
import { Countly, CountlyConfig } from 'countly-sdk-hos';

export default class MyAbilityStage extends AbilityStage {
  onCreate(): void {
    const config = new CountlyConfig(this.context, URL, APP_KEY);
    Countly.initShared(config).catch((err) =&gt; console.error(`Countly init failed: ${err}`));
    // No onForeground / onBackground overrides needed in any UIAbility.
  }
}</code></pre><p>Each <code>CountlyInstance</code> owns its own subscription, so multi-instance setups (one shared + one or more named) all receive the same fg/bg events independently. Halt deregisters that instance's observer cleanly.</p><p><strong>Manual override.</strong> Tests and non-standard ability hosts (services, app extensions) can drive lifecycle directly: <code>Countly.lifecycleForegroundAll()</code> / <code>Countly.lifecycleBackgroundAll()</code> still exist and are the same code path the auto-subscription uses internally.</p><p>If multiple UIAbilities run concurrently (multi-window), the SDK uses an internal foreground counter so a <code>begin_session</code> is only sent on the <code>0 → 1</code> transition and an <code>end_session</code> only on <code>1 → 0</code>. Rapid rotations and configuration changes do not trigger phantom sessions.</p><h2 id="h_01HND_PERMISSIONS">Required App Permissions</h2><p>The SDK needs access to the network. Add the following permission to your <code>module.json5</code>:</p><pre class="wysiwyg-code-block"><code class="language-json">{
  "module": {
    "requestPermissions": [
      { "name": "ohos.permission.INTERNET" },
      { "name": "ohos.permission.GET_NETWORK_INFO" }
    ]
  }
}</code></pre><h1 id="h_01HND_LOGGING">SDK Logging</h1><p>The first thing you should do while integrating the SDK is enable logging. If logging is enabled, the SDK prints debug messages about its internal state and encountered problems. Messages are routed through the standard <code>console</code> API which in turn reaches <code>hilog</code>.</p><pre class="wysiwyg-code-block"><code class="language-typescript">import { Countly, CountlyConfig, LogLevel } from 'countly-sdk-hos';

const config = new CountlyConfig(this.context, URL, APP_KEY);
config.logging
  .enableLogging()
  .setMinLevel(LogLevel.DEBUG);

await Countly.initShared(config);</code></pre><p>For production builds where writing logs to the system console is not desirable, you can attach a log listener. The listener receives each log message together with its level and can forward it to your own logging pipeline.</p><pre class="wysiwyg-code-block"><code class="language-typescript">config.logging.setListener((message: string, level: LogLevel) =&gt; {
  myInternalLogger.log(level, message);
});</code></pre><h2 id="h_01HND_LOGGING_SHAPE">Log Line Shape</h2><p>Every SDK log line follows the form <code>&lt;brand&gt; &lt;module-tag&gt; &lt;message&gt;</code>:</p><ul>
<li data-list-item-id="e7c545a0586f911debd9b1aad51531718">
<strong>Brand prefix</strong> identifies which SDK instance produced the line:<ul>
<li data-list-item-id="e5d5a332e1293ed3f18536bacddb9f821">
<code>[Countly]</code> for the shared instance created via <code>Countly.initShared(config)</code>.</li>
<li data-list-item-id="ee5b7ffaa25626516559e45476dd0c664">
<code>[Countly:&lt;name&gt;]</code> for a named instance created via <code>Countly.createInstance('&lt;name&gt;', config)</code>. The <code>&lt;name&gt;</code> is the value passed to <code>createInstance</code>; it lets you tell concurrent instances apart in a single hilog stream.</li>
</ul>
</li>
<li data-list-item-id="e92caa56d1be8637069ed1b0f1aede038">
<strong>Module tag</strong> identifies which internal subsystem emitted the line, e.g. <code>[Network]</code>, <code>[RequestQueue]</code>, <code>[ModuleEvents]</code>, <code>[ModuleSessions]</code>, <code>[ModuleViews]</code>, <code>[ModuleCrashes]</code>, <code>[ModuleConsent]</code>, <code>[ModuleConfiguration]</code>, <code>[ModuleHealthCheck]</code>, <code>[ModuleRemoteConfig]</code>, <code>[Storage]</code>, and the public facade traces <code>[Events]</code> / <code>[Views]</code> / <code>[Crashes]</code>.</li>
</ul><pre class="wysiwyg-code-block"><code class="language-auto language-text">I  [Countly] [ModuleEvents] recordEvent, queued key='login' count=1 sum=0 dur=0 segmentation={...} queueSize=1
I  [Countly:analytics] [Network] REQUEST SENDING endpoint=/i usePost=true bytes=330 data=...
W  [Countly:analytics] [ModuleSessions] onEnterBackground, unbalanced lifecycle (counter went negative), clamping to 0</code></pre><h2 id="h_01HND_LOGGING_LEVELS">Log Levels and Routing</h2><p>The SDK exposes six logical levels. Each maps to a <code>console.*</code> call, which HarmonyOS routes through hilog with the matching severity column — so the message body does NOT carry an <code>[Info]</code> / <code>[Debug]</code> text tag (hilog already displays it).</p><figure class="wysiwyg-table"><table>
<thead><tr>
<th><code>LogLevel</code></th>
<th>
<code>console</code> method</th>
<th>hilog severity</th>
</tr></thead>
<tbody>
<tr>
<td><code>VERBOSE</code></td>
<td><code>console.debug</code></td>
<td>D</td>
</tr>
<tr>
<td><code>DEBUG</code></td>
<td><code>console.debug</code></td>
<td>D</td>
</tr>
<tr>
<td><code>INFO</code></td>
<td><code>console.info</code></td>
<td>I</td>
</tr>
<tr>
<td><code>WARNING</code></td>
<td><code>console.warn</code></td>
<td>W</td>
</tr>
<tr>
<td><code>ERROR</code></td>
<td><code>console.error</code></td>
<td>E</td>
</tr>
<tr>
<td><code>OFF</code></td>
<td>(no console call)</td>
<td>—</td>
</tr>
</tbody>
</table></figure><p>The default <code>minLevel</code> is <code>DEBUG</code>. <code>VERBOSE</code> is intended for SDK-internal triage; it intentionally floods the queue + request lifecycle.</p><p>The listener registered via <code>config.logging.setListener(...)</code> receives the fully formatted message (brand prefix included) and the numeric level, so a listener that forwards to a remote logger can preserve both the originating instance and the severity. Listener exceptions are caught and surfaced once via <code>console.error</code>, after which subsequent listener failures are suppressed to avoid recursive crashes.</p><h1 id="h_01HND_CRASH">Crash Reporting</h1><p>The SDK can automatically capture uncaught exceptions via <code>@ohos.app.ability.errorManager</code>. It can also record handled exceptions that the developer explicitly reports.</p><h2 id="h_01HND_CRASH_SETUP">Setup</h2><pre class="wysiwyg-code-block"><code class="language-typescript">const config = new CountlyConfig(this.context, URL, APP_KEY);
config.crashes
  .enableCrashReporting()
  .setCustomCrashSegmentation({ 'build': 'debug' })
  .setGlobalCrashFilterCallback((crash) =&gt; {
    // Redact before sending; return true to drop the report.
    crash.stackTrace = crash.stackTrace.replace(/token=[^\s]+/g, 'token=REDACTED');
    return false;
  })
  .enableRecordAllThreadsWithCrash();

await Countly.initShared(config);</code></pre><h2 id="h_01HND_CRASH_MANUAL">Reporting Handled and Unhandled Exceptions</h2><pre class="wysiwyg-code-block"><code class="language-typescript">try {
  doRiskyWork();
} catch (err) {
  await Countly.sharedInstance().crashes.recordHandledException(err as Error, {
    'area': 'checkout'
  });
}

// For explicit fatal cases:
await Countly.sharedInstance().crashes.recordUnhandledException(err as Error, null);</code></pre><h2 id="h_01HND_CRASH_THREADS">Worker Thread Stacks</h2><p>When <code>enableRecordAllThreadsWithCrash()</code> is set, the SDK includes the main thread stack by default. To enrich reports with stacks from your TaskPool / Worker threads, register a provider that returns the latest known stack for each worker (typically maintained over <code>postMessage</code>):</p><pre class="wysiwyg-code-block"><code class="language-typescript">Countly.sharedInstance().crashes.setThreadStackProvider(() =&gt; [
  { name: 'worker-1', stack: latestStackFromWorker1 },
  { name: 'worker-2', stack: latestStackFromWorker2 }
]);</code></pre><h2 id="h_01HND_CRASH_BREADCRUMBS">Breadcrumbs</h2><p>Breadcrumbs are short free-form log lines you add as you navigate the app. When a crash is recorded, the most recent breadcrumbs are included as the <code>_logs</code> field so you can see the path that led to the crash.</p><pre class="wysiwyg-code-block"><code class="language-typescript">Countly.sharedInstance().crashes.addCrashBreadcrumb('entered-checkout');
Countly.sharedInstance().crashes.addCrashBreadcrumb('tapped-pay');</code></pre><h1 id="h_01HND_EVENTS">Events</h1><p>Events capture actions or interactions. The SDK batches them until the event queue threshold is reached, then combines them into a single request.</p><h2 id="h_01HND_EVENTS_RECORD">Recording Events</h2><pre class="wysiwyg-code-block"><code class="language-typescript">const events = Countly.sharedInstance().events;

// simplest form
await events.recordEvent('login');

// with segmentation
await events.recordEvent('level_completed', {
  level: 2,
  score: 500
});

// with count, sum, duration
await events.recordEvent('purchase', { screen: 'main' }, 1, 2.99, 30);

// record an event that happened in the past, pass a Unix epoch in ms
await events.recordPastEvent('signup', { source: 'import' }, 1, 0, 0,
  Date.now() - 60_000);</code></pre><h2 id="h_01HND_EVENTS_TIMED">Timed Events</h2><p>Start a timer, do work, then end it: the SDK calculates the duration and records it automatically.</p><pre class="wysiwyg-code-block"><code class="language-typescript">const events = Countly.sharedInstance().events;
events.startEvent('checkout');
// ... user flows through checkout ...
await events.endEvent('checkout', { status: 'completed' }, 1, 0);

// or discard:
events.cancelEvent('checkout');</code></pre><h1 id="h_01HND_SESSIONS">Sessions</h1><p>By default, sessions are managed automatically. If your app needs fine- grained control (for example to express logical "logged-in" sessions rather than "app in foreground" sessions), enable manual session control.</p><h2 id="h_01HND_SESSIONS_AUTOMATIC">Automatic Sessions</h2><p>No wiring required. The SDK subscribes to <code>applicationStateChange</code> during init and takes care of <code>begin_session</code>, periodic <code>session_duration</code> updates (every 60s by default), and <code>end_session</code>. To drive sessions manually instead, use <code>config.sessions.enableManualControl()</code> below.</p><h2 id="h_01HND_SESSIONS_MANUAL">Manual Sessions</h2><pre class="wysiwyg-code-block"><code class="language-typescript">const config = new CountlyConfig(this.context, URL, APP_KEY);
config.sessions.enableManualControl();
await Countly.initShared(config);

// later
await Countly.sharedInstance().sessions.beginSession();
await Countly.sharedInstance().sessions.updateSession();
await Countly.sharedInstance().sessions.endSession();</code></pre><h2 id="h_01HND_SESSIONS_HYBRID">Hybrid Manual Sessions</h2><p>In hybrid mode the developer manually calls <code>beginSession</code>/<code>endSession</code>, but the SDK still sends the periodic <code>session_duration</code> heartbeat on its own. Manual <code>updateSession</code> calls are ignored.</p><pre class="wysiwyg-code-block"><code class="language-typescript">const config = new CountlyConfig(this.context, URL, APP_KEY);
config.sessions.enableManualHybridMode();</code></pre><h1 id="h_01HND_VIEWS">View Tracking</h1><p>Views are tracked as internal events with the key <code>[CLY]_view</code>. Two flavors are supported: <strong>auto-stopped views</strong> (only one at a time, replaced by the next) and <strong>manual views</strong> (any number, explicitly stopped).</p><h2 id="h_01HND_VIEWS_AUTO">Auto-Stopped Views</h2><pre class="wysiwyg-code-block"><code class="language-typescript">const views = Countly.sharedInstance().views;
await views.startAutoStoppedView('HomeScreen');
// ... user navigates away ...
await views.startAutoStoppedView('SettingsScreen'); // HomeScreen is auto-stopped</code></pre><h2 id="h_01HND_VIEWS_MANUAL">Manual Views</h2><pre class="wysiwyg-code-block"><code class="language-typescript">const id = await views.startView('Checkout');
// ... later ...
await views.stopViewWithID(id!, { completed: true });

// or by name:
await views.stopViewWithName('Checkout');

// stop every open view in one call
await views.stopAllViews({ reason: 'logout' });

// attach segmentation to an in-flight view
views.addSegmentationToViewWithID(id!, { variant: 'A' });
views.addSegmentationToViewWithName('Checkout', { variant: 'A' });</code></pre><h2 id="h_01HND_VIEWS_PAUSE">Pausing and Resuming</h2><pre class="wysiwyg-code-block"><code class="language-typescript">views.pauseViewWithID(id);
// ... while paused, duration is not accumulated ...
views.resumeViewWithID(id);</code></pre><h2 id="h_01HND_VIEWS_GLOBAL">Global View Segmentation</h2><p>Attach segmentation that is automatically added to every view event:</p><pre class="wysiwyg-code-block"><code class="language-typescript">views.setGlobalViewSegmentation({ environment: 'production' });
views.updateGlobalViewSegmentation({ buildNumber: 3401 });</code></pre><p>You can also seed the global segmentation at init time so it is in place before the first view fires:</p><pre class="wysiwyg-code-block"><code class="language-typescript">config.views.setGlobalViewSegmentation({ environment: 'production' });</code></pre><h2 id="h_01HND_VIEWS_AUTOMATIC">Automatic View Tracking</h2><p>When automatic tracking is on, every <code>UIAbility</code> entering the foreground starts an auto-stopped view named after the ability. The other toggles let you trim the name, exclude abilities, opt out of orientation events, and keep a paused manual view paused across fg/bg cycles.</p><pre class="wysiwyg-code-block"><code class="language-typescript">config.views
  .enableAutomaticViewTracking()
  .enableAutomaticViewShortNames()                   // strip module prefix from the view name
  .setAutomaticViewTrackingExclusions(['DebugAbility'])
  .setTrackOrientationChanges(false)                 // suppress [CLY]_orientation events
  .disableViewRestartForManualRecording();           // do not auto-resume paused views on foreground</code></pre><h1 id="h_01HND_DEVICEID">Device ID Management</h1><p>If you do not provide a device ID, the SDK generates one (UUID v4) on first launch and stores it in preferences. You can also supply your own device ID or switch it at runtime.</p><pre class="wysiwyg-code-block"><code class="language-typescript">const config = new CountlyConfig(this.context, URL, APP_KEY);
config.deviceId.setId('logged-in-user-42');</code></pre><h2 id="h_01HND_DEVICEID_CHANGE">Changing the Device ID at Runtime</h2><p><code>setID</code> is the recommended method: it picks "merge" or "no merge" automatically based on the current ID's source. Use the specialized forms only when you need to force a specific behavior.</p><pre class="wysiwyg-code-block"><code class="language-typescript">const deviceId = Countly.sharedInstance().deviceId;

// Recommended: SDK picks the correct merge semantics.
await deviceId.setID('new-user-id');

// Advanced:
await deviceId.changeWithMerge('new-user-id');   // merges old + new profiles on server
await deviceId.changeWithoutMerge('fresh-user'); // treat as new user, clear consent

// Inspect current device ID state:
const id = deviceId.getID();
const type = deviceId.getType();             // DeviceIdType: SDK_GENERATED | DEVELOPER_SUPPLIED | TEMPORARY_ID
const isTemp = deviceId.isTemporaryIdMode();</code></pre><h2 id="h_01HND_DEVICEID_TEMP">Offline and Temporary ID Mode</h2><p>Call <code>enableTemporaryIdMode</code> at runtime (also opt in at init via <code>config.deviceId.enableTemporaryMode()</code>) to record data locally without sending it. When a real ID is later provided, queued requests are replayed with that ID.</p><pre class="wysiwyg-code-block"><code class="language-typescript">await Countly.sharedInstance().deviceId.enableTemporaryIdMode();
// ... user is in onboarding; nothing is sent ...
await Countly.sharedInstance().deviceId.setID('user-1234'); // queued requests flush</code></pre><h1 id="h_01HND_LOCATION">User Location</h1><p>Location can be provided at init or at any time during runtime. Any of the four fields (country code, city, GPS, IP) may be <code>null</code>.</p><pre class="wysiwyg-code-block"><code class="language-typescript">const config = new CountlyConfig(this.context, URL, APP_KEY);
config.location.set('US', 'New York', '40.7,-74.0', null);

// later, updating location mid-session:
await Countly.sharedInstance().location.setLocation('DE', 'Berlin', null, null);

// to opt out:
await Countly.sharedInstance().location.disableLocation();</code></pre><h1 id="h_01HND_REMOTECONFIG">Remote Config</h1><p>Fetch server-side configuration values and read them out by key. The SDK uses the modern <code>method=rc</code> API (the legacy <code>method=fetch_remote_config</code> endpoint is <strong>not</strong> exposed). Downloaded values are cached in memory and persisted so they survive SDK restart.</p><pre class="wysiwyg-code-block"><code class="language-typescript">import { RCData, RCDownloadCallback, RequestResult } from 'countly-sdk-hos';

const rc = Countly.sharedInstance().remoteConfig;

// Full download, replaces the whole cache.
await rc.downloadAllKeys((result, error, fullValueUpdate, downloaded) =&gt; {
  if (result !== RequestResult.Success) {
    console.warn(`RC failed: ${error}`);
    return;
  }
  // `downloaded` is a Record&lt;string, RCData&gt; of the just-fetched values.
});

// Partial downloads (merge into the existing cache).
await rc.downloadSpecificKeys(['hero_variant', 'checkout_discount'], null);
await rc.downloadOmittingKeys(['legacy_flag'], null);

// Read values.
const entry: RCData | null = rc.getValue('hero_variant');
if (entry &amp;&amp; entry.isCurrentUsersData) {
  applyVariant(entry.value);
}
const all: Record&lt;string, RCData&gt; = rc.getValues();

// Register a global callback so every download flows through one listener.
const rcListener: RCDownloadCallback = (result, error, fullValueUpdate, values) =&gt; {
  console.info(`RC update, full=${fullValueUpdate} keys=${Object.keys(values).length}`);
};
rc.registerDownloadCallback(rcListener);

// Detach the listener later (the SDK matches by reference).
rc.removeDownloadCallback(rcListener);

// Clear the persisted + in-memory cache (e.g., on user logout).
await rc.clearAllRemoteConfig();</code></pre><p>Optional init-time flags (set on <code>config.remoteConfig</code>):</p><pre class="wysiwyg-code-block"><code class="language-typescript">// Auto-enroll users in A/B testing on every download (sends oi=1 instead of oi=0).
config.remoteConfig.enrollABonDownload();

// Fire downloadAllKeys automatically on: init (if not temp-id), exit-temp-id,
// device-ID change, and remote-config consent grant. Without this flag the
// integrator calls downloadAllKeys() manually.
config.remoteConfig.enableAutomaticTriggers();

// On device-ID change, preserve values instead of wiping, they stay in the
// cache with isCurrentUsersData=false until the next successful download.
config.remoteConfig.enableValueCaching();

// Global callback, fires on every download (including partial).
config.remoteConfig.registerGlobalCallback((result, error, full, values) =&gt; { /* ... */ });</code></pre><h2 id="h_01HND_ABTESTING">A/B Testing</h2><p>Enroll / exit users in A/B tests. The SDK sends <code>/o/sdk?method=ab</code> (enroll) or <code>method=ab_exit</code> (exit). All of these require <code>remote-config</code> consent and are skipped in temporary-device-id mode.</p><pre class="wysiwyg-code-block"><code class="language-typescript">const rc = Countly.sharedInstance().remoteConfig;

await rc.enrollIntoABTestsForKeys(['hero_variant', 'checkout_discount']);
await rc.exitABTestsForKeys(['hero_variant']);
await rc.exitABTestsForKeys(null);   // null / empty = exit all

// Fetch + enroll in one call.
const entry: RCData | null = await rc.getValueAndEnroll('hero_variant');
const all: Record&lt;string, RCData&gt; = await rc.getAllValuesAndEnroll();</code></pre><p>Not implemented (developer-tooling paths for A/B test design): <code>testingDownloadVariantInformation</code>, <code>testingGetAllVariants</code>, <code>testingGetAllExperimentInfo</code>, <code>testingEnrollIntoVariant</code>. These are for the dashboard A/B designer, not production runtime.</p><h1 id="h_01HND_USERPROFILES">User Profiles</h1><p>Attach identity and behavioral data to the device ID. Changes are buffered in memory and flushed when you call <code>save()</code>, or automatically before sessions and events.</p><pre class="wysiwyg-code-block"><code class="language-typescript">const userProfile = Countly.sharedInstance().userProfile;

userProfile.setProperties({
  name: 'Jane Doe',
  email: 'jane@example.com',
  byear: 1990
});

// Custom properties with modifier semantics:
userProfile.increment('launches');
userProfile.incrementBy('points', 50);
userProfile.multiply('score', 2);
userProfile.saveMax('highScore', 100);
userProfile.saveMin('lowestPing', 42);
userProfile.setOnce('signupDate', '2026-01-01');
userProfile.push('badges', 'gold');
userProfile.pushUnique('tags', 'beta');
userProfile.pull('tags', 'alpha');

await userProfile.save();

// drop any buffered changes without flushing
userProfile.clear();</code></pre><h1 id="h_01HND_CONSENT">User Consent</h1><p>When consent is required, no feature collects or sends data until the user has explicitly opted in. The runtime consent surface is intentionally binary, the SDK exposes only <code>giveConsentAll</code>, <code>removeConsentAll</code>, and <code>checkAllConsent</code>. Per-feature consent decisions are not user-callable; configure consent up front via <code>CountlyConfig.consent</code>. The SDK does not persist consent state, the host app must store the user's choice and re-apply it on every launch.</p><pre class="wysiwyg-code-block"><code class="language-typescript">const config = new CountlyConfig(this.context, URL, APP_KEY);
config.consent
  .setRequiresConsent(true)
  .giveAll();   // pre-grant every feature at init

await Countly.initShared(config);

// Runtime: switch every feature on or off in one call.
Countly.sharedInstance().consent.giveConsentAll();
Countly.sharedInstance().consent.removeConsentAll();

// Inspect current state:
const allGranted = Countly.sharedInstance().consent.checkAllConsent();</code></pre><h2 id="h_01HND_CONSENT_UNKNOWN">Unknown Consent Mode</h2><p>When the user has not yet made a consent decision but you still want the SDK to collect telemetry locally, enable <em>Unknown Consent Mode</em> at init. The SDK records sessions, views, events, etc. into the request queue while the queue is paused AND the network transport is silenced, nothing reaches the server until the integrator resolves the unknown state.</p><pre class="wysiwyg-code-block"><code class="language-typescript">const config = new CountlyConfig(this.context, URL, APP_KEY);
config.consent.enableUnknownConsentMode();  // implies setRequiresConsent(true)

await Countly.initShared(config);

// ... user makes their decision in your UI ...

// Resolution: pick exactly one. The instance keeps running through both,
// no halt, no separate re-init call for the give path.
//
//   giveConsentAll , "consent given, network calls can start." Unsilences
//                     the transport and resumes the queue; buffered data
//                     drains to the server. SDK continues with full consent.
//
//   removeConsentAll, "consent revoked, erase collected data, keep running
//                      without consent." Wipes the buffered queue, ships a
//                      single revocation consent= snapshot (all features
//                      false), and locks the runtime consent surface.
//                      Subsequent give/removeConsentAll runtime calls log
//                      "consent is set per init" and no-op. To re-enable
//                      consent, just call Countly.initShared(newCfg) again,
//                      initShared detects the lock and replaces the instance
//                      with a fresh one (in-process, no app restart).
Countly.sharedInstance().consent.giveConsentAll();</code></pre><h2 id="h_01KS232132TQB1RZ64PNE660D2">Stop, Halt, and In-Process Re-Init</h2><p>The SDK distinguishes between two ways to shut down an instance:</p><ul>
<li data-list-item-id="e4514948559f444f022a94b73941f0ec7">
<code>instance.stop()</code>, halt in-memory (drains modules, halts the request queue, deregisters lifecycle observer, cancels timers) but KEEPS persisted storage. The motivating use case is config swap at runtime.</li>
<li data-list-item-id="e8bc5a844da0d064148d3e3ec6ddd2cff">
<code>instance.halt()</code>, does everything <code>stop()</code> does AND wipes every persisted SDK key (device ID, request queue, server-config cache, health-check counters, user-profile cache, remote-config cache). For "delete my data" flows.</li>
</ul><p>Static fan-outs <code>Countly.stopAll()</code> (preserves all storage) and <code>Countly.haltAll()</code> (wipes all storage) iterate over the shared instance plus every named instance.</p><p>Both are <strong>idempotent</strong> and <strong>per-instance isolated</strong>, stopping or halting one instance does not affect siblings.</p><p><strong>In-process re-init</strong> uses the same <code>initShared</code> call you'd use at startup:</p><pre class="wysiwyg-code-block"><code class="language-typescript">// initShared is idempotent on a healthy shared.
await Countly.initShared(cfg);     // creates the shared
await Countly.initShared(cfg);     // returns the cached one, no replace

// After UCM revoke / stop / halt, the existing shared is unusable. The
// next initShared call detects that and rebuilds with the new config:
await Countly.sharedInstance().consent.removeConsentAll();
await Countly.initShared(newCfg);  // auto-replaces, fresh instance, new config

// Or explicitly stop first to force a config swap:
await Countly.sharedInstance().stop();
await Countly.initShared(newCfg);  // replaces because the previous was stopped</code></pre><p>Replacement only touches the shared instance, named instances created via <code>createInstance</code> are unaffected. Persisted storage survives the replacement (via <code>stop()</code> semantics), so any buffered requests load into the new instance and ship.</p><h2 id="h_01HND_CONSENT_FEATURES">Available Feature Names</h2><p>Feature names are exported on <code>CountlyFeature</code> for diagnostics and for the <code>onConsentChanged</code> wire payload, the public consent surface itself is all-or-nothing.</p><pre class="wysiwyg-code-block"><code class="language-typescript">import { CountlyFeature, CountlyFeatureNames } from 'countly-sdk-hos';

// CountlyFeature.SESSIONS, .EVENTS, .VIEWS, .CRASHES, .USERS, .LOCATION,
// .PUSH, .STAR_RATING, .REMOTE_CONFIG, .FEEDBACK, .CLICKS, .SCROLLS,
// .CONTENT, .METRICS, .FORMS
// CountlyFeatureNames, string[] of every feature name in wire order.</code></pre><h1 id="h_01HND_SECURITY">Security and Privacy</h1><p>To protect against man-in-the-middle tampering, you can configure a SHA-256 salt. Every request gets a <code>&amp;checksum256=...</code> appended before sending; the server validates it against the same salt.</p><pre class="wysiwyg-code-block"><code class="language-typescript">const config = new CountlyConfig(this.context, URL, APP_KEY);
config.network.setParameterTamperingProtectionSalt('shared-salt-from-server');</code></pre><h1 id="h_01HND_OTHER">Other Features and Notes</h1><h2 id="h_01HND_MULTIINSTANCE">Multi-Instance</h2><p>The SDK supports multiple independent Countly instances in the same process. Each instance has its own storage (segmented by app key), its own device ID, and its own request/event queues. Instances never share mutable state.</p><pre class="wysiwyg-code-block"><code class="language-typescript">import { Countly, CountlyConfig } from 'countly-sdk-hos';

const cfgA = new CountlyConfig(this.context, URL_A, APP_KEY_A);
const cfgB = new CountlyConfig(this.context, URL_B, APP_KEY_B);

const a = await Countly.createInstance('analytics', cfgA);
const b = await Countly.createInstance('crash', cfgB);

await a.events.recordEvent('login');
await b.crashes.recordHandledException(new Error('demo'));

// Look up a named instance later, or enumerate every instance that is currently live.
const same = Countly.getInstance('analytics');     // CountlyInstance | undefined
const names = Countly.listInstances();             // string[]</code></pre><p>Each instance auto-subscribes to <code>applicationStateChange</code> independently, so a single fg/bg transition fans out to all of them. Manual control (e.g., tests): <code>Countly.lifecycleForegroundAll()</code> / <code>Countly.lifecycleBackgroundAll()</code>.</p><h2 id="h_01HND_CUSTOMHEADERS">Custom Network Headers</h2><p>If you need to proxy requests or attach authentication:</p><pre class="wysiwyg-code-block"><code class="language-typescript">const config = new CountlyConfig(this.context, URL, APP_KEY);
config.network.addCustomNetworkRequestHeaders({
  'X-Internal-Token': 'abc123'
});</code></pre><h2 id="h_01HND_NETWORK_TUNING">Tuning Queue and Timing Limits</h2><p>All of these have sensible defaults: only touch them if your traffic pattern warrants it. Limits also enforced server-side via SDK Behavior Settings will override these locally when fetched.</p><pre class="wysiwyg-code-block"><code class="language-typescript">config.network
  .setMaxRequestQueueSize(1000)         // hard cap on pending requests (default 1000)
  .setRequestDropAgeHours(72)           // discard requests older than this on send (default 168h / 7 days)
  .setRequestTimeoutDuration(30)        // per-request HTTP timeout in seconds (default 30)
  .setHttpPostForced(true)              // always POST, never GET, regardless of payload size
  .disableBackoffMechanism();           // disable adaptive backoff on repeated failures</code></pre><h2 id="h_01HND_SESSIONS_TUNING">Session Update Interval</h2><p>Automatic / hybrid sessions emit a <code>session_duration</code> heartbeat every 60 seconds by default. Override the cadence at init:</p><pre class="wysiwyg-code-block"><code class="language-typescript">config.sessions.setUpdateIntervalSec(30);</code></pre><h2 id="h_01HND_EVENTS_TUNING">Event Queue Threshold</h2><p>Events are batched in memory; once the threshold is hit the batch is flushed into a single request. Default is 100.</p><pre class="wysiwyg-code-block"><code class="language-typescript">config.events.setQueueSizeToSend(50);</code></pre><h2 id="h_01HND_METRICOVERRIDE">Overriding Device Metrics</h2><p>To override any auto-detected metric (for example, to report a custom device name instead of <code>productModel</code>):</p><pre class="wysiwyg-code-block"><code class="language-typescript">new CountlyConfig(this.context, URL, APP_KEY)
  .setMetricOverride({
    '_device': 'Custom Device',
    '_os_version': '5.0'
  });</code></pre><h2 id="h_01HND_CLEARSTORED">Clearing the Stored Device ID</h2><p>To force a fresh device ID on next launch (for example for debug/test resets), set the clear flag in config:</p><pre class="wysiwyg-code-block"><code class="language-typescript">const config = new CountlyConfig(this.context, URL, APP_KEY);
config.deviceId.enableClearStoredDeviceId();</code></pre><h2 id="h_01HND_OFFLINE">Offline Mode</h2><p>Offline mode keeps <code>enqueue</code> working but suspends the request processor: telemetry accumulates locally (and persists across restart) until <code>disableOfflineMode</code> is called.</p><pre class="wysiwyg-code-block"><code class="language-typescript">const c = Countly.sharedInstance();
c.requests.enableOfflineMode();
// ... telemetry accumulates with no network traffic ...
await c.requests.disableOfflineMode();            // resume with current device id
await c.requests.disableOfflineMode('new_user');  // resume and swap device id first</code></pre><p>You can also start the SDK offline by calling <code>config.network.enableOfflineMode()</code>. This is useful when you need a consent decision before any traffic ships.</p><h2 id="h_01HND_QUEUEOPS">Queue Operations</h2><p>Queue-related operations live under <code>Countly.sharedInstance().requests</code> (the <code>RequestQueueApi</code> facade, backed by <code>ModuleRequestQueue</code>).</p><pre class="wysiwyg-code-block"><code class="language-typescript">const c = Countly.sharedInstance();

// Drop both queues (event + request). Timed events are preserved.
await c.requests.flushQueues();

// Custom request injected directly, consent-gated.
await c.requests.addDirectRequest({ 'custom_param': 'value' });

// After an app-key change, either rewrite the previously-queued traffic…
await c.requests.replaceAllAppKeysInQueueWithCurrentAppKey();

// …or drop it.
await c.requests.removeDifferentAppKeysFromQueue();

// One-off /i request with the standard device-metrics bag plus overrides.
await c.requests.recordMetrics({ '_app_version': '1.0.0-demo' });</code></pre><h2 id="h_01HND_SERVERURL">Changing the Server URL</h2><pre class="wysiwyg-code-block"><code class="language-typescript">Countly.sharedInstance().setServerURL('https://new.countly.server');
// Validation matches the constructor: http(s) only, no userinfo in authority.
// Queued requests will drain to the new host on the next tick.</code></pre><h2 id="h_01HND_HEALTHCHECK">SDK Health Check</h2><p>At init the SDK sends a single immediate report to <code>/i</code> containing internal error/warning log counts, the last failed network request, and backoff stats. No consent is required (diagnostic data only: no PII). On a successful ack the counters are cleared and persisted; on failure they are retained for the next launch.</p><pre class="wysiwyg-code-block"><code class="language-typescript">// Opt out of the one-shot report. Counters still accumulate internally so
// you can re-enable later (e.g., in a debug build).
config.network.disableHealthCheck();</code></pre><h2 id="h_01HND_SBS">Server Configuration</h2><p>Server Configuration is enabled by default. Changes made on SDK Manager SDK Configuration on your server will affect SDK behavior directly.</p><p>In all cases, the configuration may not be applied during the app’s first run. If this is a security sensitive case for the situations, you can provide the server config to the SDK during initialization.</p><pre class="wysiwyg-code-block"><code class="language-typescript">// Bootstrap with a known-good config so the SDK has working settings before
// the first server fetch (or on networks where the SBS endpoint is locked
// down). The string must be a JSON envelope with v / t / c keys, like the
// server response format.
config.setSDKBehaviorSettings('{"v":1,"t":1742459739383,"c":{"eqs":50}}');</code></pre><p>If you want to disable automatic config updates from the server, you can prevent the SDK from making server configuration fetch requests. This is useful if you are trying to reduce network traffic or control request counts.</p><pre class="wysiwyg-code-block"><code class="language-typescript">// Disable the periodic + init-time fetch entirely. The SDK still loads any
// persisted settings; it just never refreshes them from the server.
config.disableSDKBehaviorSettingsUpdates();</code></pre><h2 id="h_01HND_EXPERIMENTAL">Experimental Features</h2><p>Prototype-stage features with no stability guarantee. Exposed under <code>config.experimental</code>:</p><pre class="wysiwyg-code-block"><code class="language-typescript">config.experimental
  // Tag every event/view with cly_v (1 in foreground, 0 in background).
  .enableVisibilityTracking()
  // Add cly_pen (previous event name) + cly_cvn (current view name) to
  // custom events. Useful for reconstructing user navigation from raw data.
  .enablePreviousNameRecording();</code></pre><h1 id="h_01HND_EXAMPLE">Example Integration</h1><p>The following example shows a realistic integration in an <code>AbilityStage</code>. Initialising at the stage level avoids the cold-boot timing race documented in <a href="#h_01HND_INIT_UIABILITY">Alternative: UIAbility Initialization</a>:</p><pre class="wysiwyg-code-block"><code class="language-typescript">import AbilityStage from '@ohos.app.ability.AbilityStage';
import {
  Countly,
  CountlyConfig,
  CountlyFeature,
  LogLevel
} from 'countly-sdk-hos';

const APP_KEY = 'YOUR_APP_KEY';
const URL = 'https://try.count.ly';

export default class MyAbilityStage extends AbilityStage {
  onCreate(): void {
    const config = new CountlyConfig(this.context, URL, APP_KEY)
      .setAppVersion('1.4.2');

    config.logging
      .enableLogging()
      .setMinLevel(LogLevel.DEBUG);

    config.consent
      .setRequiresConsent(true)
      .giveAll();

    config.crashes
      .enableCrashReporting()
      .setCustomCrashSegmentation({ 'buildType': 'release' });

    config.views
      .enableAutomaticViewTracking()
      .enableAutomaticViewShortNames();

    // onCreate is synchronous-void: fire-and-forget the async init.
    // Lifecycle is auto-wired by the SDK, no onForeground / onBackground
    // overrides are needed in your UIAbility.
    Countly.initShared(config).catch((err) =&gt; console.error(`Countly init failed: ${err}`));
  }
}</code></pre><p>Make sure the AbilityStage is registered at the module level in <code>entry/src/main/module.json5</code>:</p><pre class="wysiwyg-code-block"><code class="language-json">{
  "module": {
    "srcEntry": "./ets/myabilitystage/MyAbilityStage.ets"
  }
}</code></pre><h1 id="h_01HND_FAQ">FAQ</h1><h2 id="h_01HND_FAQ_INIT">Why does <code>initShared</code> return a Promise?</h2><p>HarmonyOS's preferences API (<code>@ohos.data.preferences</code>) is asynchronous. The SDK needs to load the stored device ID and any queued requests before accepting new calls, which means init must be async. <code>await</code> the call before using any other SDK method.</p><h2 id="h_01HND_FAQ_CRASH">Will unhandled Promise rejections be captured?</h2><p>Promise rejections reach the <code>errorManager</code> handler only if they bubble up to the ability scope. Where you can, <code>try/catch</code> critical async calls and use <code>crashes.recordHandledException</code> so the crash metadata matches the point where the error occurred.</p><h2 id="h_01HND_FAQ_RESET">How do I reset the SDK for tests?</h2><p>Call <code>Countly.haltAll()</code>. This flushes the in-memory event queue, stops all timers, and clears the static registry of instances. The next <code>initShared</code>/<code>createInstance</code> call starts fresh.</p><h2 id="h_01HND_FAQ_MULTI">Can I use both the shared instance and named instances at once?</h2><p>Yes. The shared instance and named instances share no state; they simply coexist. Each instance has its own <code>applicationStateChange</code> subscription, so the same fg/bg event reaches all of them independently. Manual helpers like <code>lifecycleForegroundAll</code> still iterate every active instance for test-driven control.</p><h2 id="h_01HND_FAQ_OFFLINE">What happens to queued requests if the app is killed?</h2><p>The request queue is persisted via <code>@ohos.data.preferences</code> after every enqueue. On next launch the SDK loads the queue and resumes sending. Requests older than the configured drop age are discarded before being sent.</p>