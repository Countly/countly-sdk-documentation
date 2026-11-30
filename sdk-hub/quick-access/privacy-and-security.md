---
title: "Privacy and Security"
id: 21791284726428
url: https://support.countly.com/hc/en-us/articles/21791284726428-Privacy-and-Security
section: "Quick Access"
edited_at: 2026-11-30T08:56:56Z
---

<div class="callout callout--info"><p>This integration guide includes selected snippets from the SDK spec documentation. For more detail, always check the spec documentation of your specific SDK.</p></div><p>SDK privacy and security features helps you prevent data integrity issues and comply with user data privacy concerns. If you want to get user consent before tracking them then with Consents feature you can make SDK collect data only after your users give their consent. With SDKs tampering protection abilities you would also be able to mitigate man-in-the-middle (MitM) and ensure data integrity.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Web</span> <span class="tabs-link">Android</span> <span class="tabs-link">iOS</span> <span class="tabs-link">Swift</span> <span class="tabs-link">Flutter</span> <span class="tabs-link">Dart</span> <span class="tabs-link">HarmonyOS</span> <span class="tabs-link">React Native</span> <span class="tabs-link">Windows</span> <span class="tabs-link">Unity</span> <span class="tabs-link">Java</span> <span class="tabs-link">C++</span> <span class="tabs-link">API Call</span>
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
</div><hr><h2 id="h_01K2Y25KMKBZDPJ259S5RVHNPE">User Consent</h2><p class="automated-tab-item-generated-0 automated-tab-item-generated-1 automated-tab-item-generated-2 automated-tab-item-generated-3 automated-tab-item-generated-4 automated-tab-item-generated-5 automated-tab-item-generated-6 automated-tab-item-generated-7 automated-tab-item-generated-8 automated-tab-item-generated-9">For consent to work, first you need to enable it during initialization, later you should provide or revoke consent. If this feature is enabled data tracking will only work when consent is given and as SDK does not store consent information it should be given after each init or user change.</p><div class="automated-tab-item-generated-0"><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre><code class="language-javascript javascript">// in your Countly init script
Countly.require_consent = true;
      
// to give consent {string|array}
Countly.q.push(['add_consent', feature]);

// to remove consent {string|array}
Countly.q.push(['remove_consent', feature]);</code></pre></div>
<div class="tab is-hidden"><pre><code class="language-javascript javascript">Countly.init({
  app_key: "APP_KEY",
  url: "SERVER_URL",
  require_consent: true // this will enable consent management
});
      
// to give consent {string|array}
Countly.add_consent(feature)

// to remove consent {string|array}
Countly.remove_consent(feature)</code></pre></div>
</div></div><div class="automated-tab-item-generated-1"><pre class="language-java">// during init
config.setRequiresConsent(true);
  
// give all consents for all features
config.giveAllConsents();

// give consents for the features which specified below
config.setConsentEnabled(String[] featureNames);
  
// give consent for all features
Countly.sharedInstance().consent().giveConsentAll(); // or singular version giveConsent(String[] featureNames)

// remove consent for all features
Countly.sharedInstance().consent().removeConsentAll(); // or singular version removeConsent(String[] featureNames)</pre></div><div class="automated-tab-item-generated-2"><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="language-objectivec">// enable during init
config.requiresConsent = YES;

// giving all consent during init
config.enableAllConsents = YES;

// giving partial consent during init
config.consents = @[CLYConsentSessions, CLYConsentEvents];

// giving consent after init
[Countly.sharedInstance giveAllConsents];
[Countly.sharedInstance giveConsentForFeatures:@[CLYConsentSessions, CLYConsentEvents];
[Countly.sharedInstance cancelConsentForFeatures:@[CLYConsentSessions, CLYConsentEvents];
[Countly.sharedInstance cancelConsentForAllFeatures];</pre></div>
<div class="tab is-hidden"><pre class="language-swift">// enable during init
config.requiresConsent = true

// giving all consent during init
config.enableAllConsents = true

// giving partial consent during init
config.consents = [CLYConsentSessions, CLYConsentEvents];

// giving consent after init
Countly.sharedInstance().giveAllConsents()
Countly.sharedInstance().giveConsent(forFeatures: [CLYConsentSessions, CLYConsentEvents])
Countly.sharedInstance().cancelConsent(forFeatures: [CLYConsentSessions, CLYConsentEvents])
Countly.sharedInstance().cancelConsentForAllFeatures()</pre></div>
</div></div><div class="automated-tab-item-generated-3"><pre class="wysiwyg-code-block"><code class="language-swift">// enable during init
config.requiresConsent = true

// give all consent during init
config.enableAllConsents = true

// give partial consent during init
config.consents = [.sessions, .events]

// give or cancel consent after init
Countly.shared.consent.giveAllConsents()
Countly.shared.consent.giveConsent(for: [.sessions, .events])
Countly.shared.consent.cancelConsent(for: [.sessions, .events])
Countly.shared.consent.cancelAllConsents()</code></pre></div><div class="automated-tab-item-generated-4"><pre class="language-java">// enable during init
config.setRequiresConsent(true);

// giving consent during init  
config.setConsentEnabled([CountlyConsent.location, CountlyConsent.sessions, CountlyConsent.attribution, CountlyConsent.push, CountlyConsent.events, CountlyConsent.views, CountlyConsent.crashes, CountlyConsent.users, CountlyConsent.push, CountlyConsent.starRating, CountlyConsent.apm, CountlyConsent.feedback, CountlyConsent.remoteConfig, CountlyConsent.content])

// giving all consent during init
config.giveAllConsents()
  
//give consent values after init
Countly.giveConsent([CountlyConsent.events, CountlyConsent.views, CountlyConsent.starRating, CountlyConsent.crashes]);

//remove consent values after init
Countly.removeConsent([CountlyConsent.events, CountlyConsent.views, CountlyConsent.starRating, CountlyConsent.crashes]);
  
//give consent to all features
Countly.giveAllConsent();

//remove consent from all features
Countly.removeAllConsent();</pre></div><div class="automated-tab-item-generated-5"><pre><code class="language-csharp dart">// during init sdk already requires consent
final config = CountlyConfig(
    appKey: 'APP_KEY',
    serverUrl: 'SERVER_URL',
    startWithUnknownConsent: true, // optional
);

final sdk = await Countly.init(config);

// give consent (for all)
await sdk.consents.giveConsent();

// revoke consent (for all)
await sdk.consents.revokeConsent();</code></pre></div><div class="automated-tab-item-generated-6"><pre class="language-typescript">// during init
config.consent.setRequiresConsent(true);
// optionally start in Unknown Consent Mode (collect locally, hold transport
// until the integrator resolves the unknown state)
config.consent.enableUnknownConsentMode();

// after init — runtime API is binary (all features at once)
const consent = Countly.sharedInstance().consent;
consent.giveConsentAll();
consent.removeConsentAll();
const allGranted: boolean = consent.checkAllConsent();</pre></div><div class="automated-tab-item-generated-7"><pre class="language-javascript">// enable during init
config.setRequiresConsent(true);

// giving consent during init      
config.giveConsent(["events", "views", "star-rating", "crashes"]);

// To add/remove consent for a single feature (string parameter)
Countly.giveConsent("events");
Countly.removeConsent("events");

// To add/remove consent for a subset of features (array of strings parameters)
Countly.giveConsent(["events", "views", "star-rating", "crashes"]);
Countly.removeConsent(["events", "views", "star-rating", "crashes"]);
  
// To add/remove consent for all available features
Countly.giveAllConsent();
Countly.removeAllConsent();</pre></div><div class="automated-tab-item-generated-8"><pre class="language-csharp">// enable during init
config.consentRequired = true;

// giving consent during init
Dictionary&lt;ConsentFeatures, bool&gt; consent = new Dictionary&lt;ConsentFeatures, bool&gt;();
consent.Add(ConsentFeatures.Crashes, true);
config.givenConsent = consent;

  
//preparing consent features
Dictionary&lt;ConsentFeatures, bool&gt; consent = new Dictionary&lt;ConsentFeatures, bool&gt;();
consent.Add(ConsentFeatures.Crashes, true);

//changing consent
Countly.Instance.SetConsent(consent);</pre></div><div class="automated-tab-item-generated-9"><pre class="language-csharp">// enable during init
config.SetRequiresConsent(true);

// giving consent during init
Consents[] consents = new Consents[] { Consents.Users, Consents.Location };
config.GiveConsent(consents);

// give consent to "X" feature
Countly.Instance.Consents.GiveConsent(new Consents[] { Consents.Sessions });

// remove consent from "X" feature
Countly.Instance.Consents.RemoveConsent(new Consents[] { Consents.Sessions });
  
// give consent to all features
Countly.Instance.Consent.GiveConsentAll();

// remove consent from all features
Countly.Instance.Consent.RemoveAllConsent();  
  </pre></div><div class="automated-tab-item-generated-10 automated-tab-item-generated-11"><p>Not supported.</p></div><div class="automated-tab-item-generated-12">
<p>To send user consent changes to the server:</p>
<pre class="language-bash">curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --header 'Accept: application/json' \
  --header 'Content-Type: application/x-www-form-urlencoded' \
  --data 'app_key=APP_KEY' \
  --data 'device_id=DEVICE_ID' \
  --data 'timestamp=TIMESTAMP' \
  --data 'hour=HOUR' \
  --data 'dow=DAYOFTHEWEEK' \
  --data 'consent={"events": true, "scrolls": false, "crashes": true}'
</pre>
<p>You should expect the response to be:</p>
<pre class="language-bash"># 200
{
  "result": "Success"
}</pre>
</div><div class="automated-tab-item-generated-0 automated-tab-item-generated-1 automated-tab-item-generated-4 automated-tab-item-generated-5 automated-tab-item-generated-6 automated-tab-item-generated-7 automated-tab-item-generated-8 automated-tab-item-generated-9 automated-tab-item-generated-12"><pre class="language-bash"># All possible consents:
sessions, events, views, scrolls, clicks, forms, crashes, attribution, users, feedback, 
apm, location, push, content, star-rating, remote-config starRating, remoteConfig
  </pre></div><div class="automated-tab-item-generated-2"><pre class="language-swift"># All possible consents:
CLYConsentSessions, CLYConsentEvents, CLYConsentUserDetails, CLYConsentCrashReporting, CLYConsentPushNotifications,
CLYConsentLocation, CLYConsentViewTracking, CLYConsentAttribution, CLYConsentPerformanceMonitoring, CLYConsentFeedback,
CLYConsentRemoteConfig, CLYConsentContent
        </pre></div><div class="automated-tab-item-generated-3"><pre class="wysiwyg-code-block"><code class="language-swift">// All possible consents:
.sessions, .events, .userDetails, .crashReporting, .pushNotifications, .location, .viewTracking,
.attribution, .feedback, .remoteConfig, .content, .metrics, .starRating</code></pre></div><p class="automated-tab-item-generated-0 automated-tab-item-generated-1 automated-tab-item-generated-2 automated-tab-item-generated-3 automated-tab-item-generated-4 automated-tab-item-generated-5 automated-tab-item-generated-6 automated-tab-item-generated-7 automated-tab-item-generated-8 automated-tab-item-generated-9">If you want to learn more about the feature integration and settings, have a look at the SDK documentation below:</p><div class="automated-tab-item-generated-0">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037441932#h_01HABTQ439V9NNDDCW31XG086F" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-js"></em>
          </div>
          <p class="card-text">User Consent</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-1">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037754031#h_01HAVQDM5V1ZB8ECYTH1SPR3Q7" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-android"></em>
          </div>
          <p class="card-text">User Consent</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-2">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RSD3G39KNP8ZP9WD69" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M 15 3 C 8.3845336 3 3 8.3845336 3 15 L 3 35 C 3 41.615466 8.3845336 47 15 47 L 35 47 C 41.615466 47 47 41.615466 47 35 L 47 15 C 47 8.3845336 41.615466 3 35 3 L 15 3 z M 15 5 L 35 5 C 40.534534 5 45 9.465466 45 15 L 45 35 C 45 40.534534 40.534534 45 35 45 L 15 45 C 9.4654664 45 5 40.534534 5 35 L 5 15 C 5 9.4654664 9.4654664 5 15 5 z M 11.615234 18.066406 C 10.912234 18.066406 10.394531 18.567563 10.394531 19.226562 C 10.394531 19.876563 10.912234 20.376953 11.615234 20.376953 C 12.318234 20.376953 12.837891 19.876562 12.837891 19.226562 C 12.837891 18.567562 12.318234 18.066406 11.615234 18.066406 z M 22.037109 18.636719 C 18.398109 18.636719 16.113281 21.18525 16.113281 25.28125 C 16.113281 29.36825 18.354109 31.933594 22.037109 31.933594 C 25.711109 31.933594 27.943359 29.35925 27.943359 25.28125 C 27.943359 21.19425 25.693109 18.637719 22.037109 18.636719 z M 34.966797 18.636719 C 32.198797 18.636719 30.351562 20.139437 30.351562 22.398438 C 30.351562 24.261437 31.397406 25.37025 33.691406 25.90625 L 35.326172 26.302734 C 37.005172 26.697734 37.744141 27.277141 37.744141 28.244141 C 37.744141 29.369141 36.583953 30.185547 35.001953 30.185547 C 33.306858 30.185547 32.128927 29.421639 31.960938 28.21875 L 30.007812 28.21875 C 30.148813 30.48675 32.037609 31.935547 34.849609 31.935547 C 37.855609 31.935547 39.736328 30.416234 39.736328 27.990234 C 39.736328 26.083234 38.6645 25.027875 36.0625 24.421875 L 34.666016 24.078125 C 33.014016 23.691125 32.345703 23.172578 32.345703 22.267578 C 32.345703 21.124578 33.383453 20.378906 34.939453 20.378906 C 36.416453 20.378906 37.434141 21.106391 37.619141 22.275391 L 39.535156 22.275391 C 39.421156 20.139391 37.541797 18.636719 34.966797 18.636719 z M 22.037109 20.472656 C 24.446109 20.472656 25.931641 22.33725 25.931641 25.28125 C 25.931641 28.20725 24.445109 30.097656 22.037109 30.097656 C 19.603109 30.097656 18.126953 28.20825 18.126953 25.28125 C 18.126953 22.33725 19.646109 20.473656 22.037109 20.472656 z M 10.675781 22.056641 L 10.675781 31.626953 L 12.556641 31.626953 L 12.556641 22.056641 L 10.675781 22.056641 z"></path></svg>
          </div>
          <p class="card-text">User Consent</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-3">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNG0NBS8AT79SBJKK84Q" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-swift"></em>
          </div>
          <p class="card-text">User Consent</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-4">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ77F3QXV695Z9DE6PJ" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M 27 3 A 1.0001 1.0001 0 0 0 26.292969 3.2929688 L 5.2929688 24.292969 A 1.0001 1.0001 0 0 0 5.2929688 25.707031 L 11.292969 31.707031 A 1.0001 1.0001 0 0 0 12.707031 31.707031 L 39.707031 4.7070312 A 1.0001 1.0001 0 0 0 39 3 L 27 3 z M 27.414062 5 L 36.585938 5 L 12 29.585938 L 7.4140625 25 L 27.414062 5 z M 28 22 A 1.0001 1.0001 0 0 0 27.292969 22.292969 L 15.292969 34.292969 A 1.0001 1.0001 0 0 0 15.292969 35.707031 L 21.292969 41.707031 L 27.292969 47.707031 A 1.0001 1.0001 0 0 0 28 48 L 40 48 A 1.0001 1.0001 0 0 0 40.707031 46.292969 L 29.414062 35 L 40.707031 23.707031 A 1.0001 1.0001 0 0 0 40 22 L 28 22 z M 28.414062 24 L 37.585938 24 L 22 39.585938 L 17.414062 35 L 28.414062 24 z M 28 36.414062 L 37.585938 46 L 28.414062 46 L 23.414062 41 L 28 36.414062 z"></path></svg>
          </div>
          <p class="card-text">User Consent</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-5">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/25623697635356#h_01H930GAQ77F3QXV695Z9DE6PJ" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 512 512" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M378.6 78.9c-2.8-.1-5.6-.2-8.5-.2l-264.1 0 143.2-72c7.4-4.4 18.8-6.7 30.4-6.7 13.5 0 29.4 9.2 37 16.8l62 62 0 .1zM107.3 96.5l262.8 0c16 0 25.4 1.4 35.4 9.3l106.5 106.4 0 208.8-79.3 .7-325.4-325.2zM96.5 373l0-262.2 323.8 323.8 .7 77.4-212.2 0-98.1-98.2C99.4 402.5 96.5 398.5 96.5 373zM78.7 105.3l0 267.7c0 3.3 .1 6.3 .2 9.1l-62-62C6.5 309.3 0 294.3 0 279.6 0 272.8 3.9 262.1 6.7 256l72-150.7z"></path></svg>
          </div>
          <p class="card-text">User Consent</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-6">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/27089854037276#h_01HND_CONSENT" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 129.17021 129.38348" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" fill-rule="evenodd" d="M 27.970238,0 H 101.199972 A 27.970238,27.970238 0 0 1 129.17021,27.970238 V 101.413242 A 27.970238,27.970238 0 0 1 101.199972,129.38348 H 27.970238 A 27.970238,27.970238 0 0 1 0,101.413242 V 27.970238 A 27.970238,27.970238 0 0 1 27.970238,0 Z M 31.65583,29.59777 h 5.66207 v 11.60196 h 12.62432 v -11.60196 h 5.66207 v 29.04547 h -5.66207 v -12.25103 h -12.62432 v 12.25103 h -5.66207 z M 70.87079,29.59777 h 5.57819 l 9.18513,15.37462 h 0.33553 l 9.18514,-15.37462 h 5.62013 v 29.04547 h -5.62013 v -14.31991 l 0.33553,-4.86795 h -0.33553 l -7.63331,13.02178 h -3.39724 l -7.67525,-13.02178 h -0.33553 l 0.33553,4.86795 v 14.31991 h -5.57819 z M 86.24355,100.37847 q -1.97246,0 -3.77339,-0.52736 -1.80094,-0.52736 -3.30171,-1.58209 -1.50077,-1.05472 -2.61565,-2.55567 -1.11485,-1.54152 -1.75804,-3.56984 l 5.44566,-2.02831 q 0.60032,2.19058 2.1011,3.65097 1.50077,1.41982 3.94489,1.41982 0.90047,0 1.71518,-0.20284 0.85759,-0.24339 1.50077,-0.64906 0.68608,-0.44623 1.072,-1.09529 0.3859,-0.64906 0.3859,-1.50095 0,-0.81133 -0.30015,-1.46039 -0.30015,-0.64906 -1.02911,-1.21699 -0.68606,-0.56792 -1.84381,-1.09529 -1.11485,-0.52736 -2.78716,-1.09529 l -1.88667,-0.64906 q -1.24352,-0.40566 -2.5299,-1.09529 -1.24349,-0.68962 -2.2726,-1.66321 -1.0291,-0.9736 -1.71517,-2.27172 -0.6432,-1.33869 -0.6432,-3.0019 0,-1.70379 0.68608,-3.16418 0.72894,-1.50095 2.01532,-2.59624 1.32928,-1.13585 3.13019,-1.74435 1.84382,-0.64906 4.07354,-0.64906 2.31549,0 3.98778,0.60849 1.71518,0.56793 2.87292,1.50096 1.20062,0.89246 1.92957,1.98775 0.72895,1.09529 1.07198,2.06888 l -5.10264,2.02831 q -0.42879,-1.21699 -1.58653,-2.19058 -1.11487,-0.97359 -3.08732,-0.97359 -1.8867,0 -3.13019,0.85189 -1.2435,0.81133 -1.2435,2.15002 0,1.29812 1.20063,2.23114 1.20062,0.89246 3.81627,1.74435 l 1.92956,0.6085 q 1.84381,0.60849 3.34459,1.41982 1.54365,0.77076 2.61564,1.86605 1.11486,1.09529 1.67228,2.51511 0.60032,1.37925 0.60032,3.20474 0,2.27171 -0.98622,3.93493 -0.94335,1.62265 -2.44413,2.67737 -1.50078,1.05473 -3.38746,1.58209 -1.88671,0.52736 -3.68762,0.52736 z M 43.64597,100.37847 q -3.16459,0 -5.89404,-1.17642 -2.68989,-1.17642 -4.66775,-3.20474 -1.97788,-2.06888 -3.12503,-4.82739 -1.10761,-2.79907 -1.10761,-5.96324 0,-3.16418 1.10761,-5.92268 1.14715,-2.79908 3.12503,-4.82739 1.97786,-2.06888 4.66775,-3.24531 2.72945,-1.17642 5.89404,-1.17642 3.16457,0 5.85447,1.17642 2.72946,1.17643 4.70732,3.24531 1.97787,2.02831 3.08547,4.82739 1.14716,2.7585 1.14716,5.92268 0,3.16417 -1.14716,5.96324 -1.1076,2.75851 -3.08547,4.82739 -1.97786,2.02832 -4.70732,3.20474 -2.6899,1.17642 -5.85447,1.17642 z m 0,-5.19248 q 1.97786,0 3.67883,-0.7302 1.74051,-0.73019 3.00634,-2.02831 1.3054,-1.29812 2.01743,-3.12361 0.75158,-1.86605 0.75158,-4.09719 0,-2.23115 -0.75158,-4.05663 -0.71203,-1.86605 -2.01743,-3.16418 -1.26583,-1.29812 -3.00634,-2.02831 -1.70097,-0.73019 -3.67883,-0.73019 -1.97787,0 -3.71839,0.73019 -1.70096,0.73019 -3.00635,2.02831 -1.26583,1.29813 -2.01742,3.16418 -0.71204,1.82548 -0.71204,4.05663 0,2.23114 0.71204,4.09719 0.75159,1.82549 2.01742,3.12361 1.30539,1.29812 3.00635,2.02831 1.74052,0.7302 3.71839,0.7302 z M 32.86755,103.12624 h 21.247927 v 4.9444861 h -21.247927 z"></path></svg>
          </div>
          <p class="card-text">User Consent</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-7">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037813231#h_01HAVQNJQTPBHA4HKBXA3SJG7Z" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-react"></em>
          </div>
          <p class="card-text">User Consent</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-8">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037754691#h_01HABTXQFA0BSMZM04KRSMDVAP" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-windows"></em>
          </div>
          <p class="card-text">User Consent</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-9">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037813851#user-consent-management" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-unity"></em>
          </div>
          <p class="card-text">User Consent</p>
        </div>
      </a>
    </div>
  </div><p>To understand how Countly handles the data you collect, check the guide below:</p><div class="card-grid">
    <a href="https://support.countly.com/hc/en-us/articles/360037501372" class="card-link" target="_blank" rel="noopener noreferrer">
      <div class="card">
        <div class="card-icon">
          <em class="fa-solid fa-shield-halved"></em>
        </div>
        <p class="card-text">Security, Privacy, and Access FAQ</p>
      </div>
    </a>
  </div><h2 id="h_01K2Y25KMKCC5VTB2P1B8J6B8G">Parameter Tamper Protection</h2><p>Countly can be configured to use a salt (from Management → Applications and inside the SDK) to add checksum to SDK requests in order to prevent parameter tampering.</p><div class="automated-tab-item-generated-0"><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre class="language-javascript">// befor init
Countly.salt = "your_salt";     </pre></div>
<div class="tab is-hidden"><pre class="language-javascript">Countly.init({
  app_key: "APP_KEY",
  url: "SERVER_URL",
  salt: "your_salt"
});</pre></div>
</div></div><div class="automated-tab-item-generated-1"><pre class="language-java">config.setParameterTamperingProtectionSalt("your_salt");</pre></div><div class="automated-tab-item-generated-2"><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="language-objectivec">config.secretSalt = @"your_salt";</pre></div>
<div class="tab is-hidden"><pre class="language-swift">config.secretSalt = "your_salt"</pre></div>
</div></div><div class="automated-tab-item-generated-3"><pre class="wysiwyg-code-block"><code class="language-swift">config.secretSalt = "your_salt"</code></pre></div><div class="automated-tab-item-generated-4"><pre class="language-java">config.setParameterTamperingProtectionSalt("your_salt");</pre></div><div class="automated-tab-item-generated-5"><p>Not supported.</p></div><div class="automated-tab-item-generated-6"><pre class="language-typescript">config.network.setParameterTamperingProtectionSalt('your_salt');</pre></div><div class="automated-tab-item-generated-7"><pre class="language-javascript">config.enableParameterTamperingProtection("your_salt");</pre></div><div class="automated-tab-item-generated-8"><pre class="language-csharp">config.SetParamaterTamperingProtectionSalt("your_salt");</pre></div><div class="automated-tab-item-generated-9"><pre class="language-csharp">config.SetParameterTamperingProtectionSalt("your_salt");</pre></div><div class="automated-tab-item-generated-10"><pre class="language-java">config.enableParameterTamperingProtection("your_salt");</pre></div><div class="automated-tab-item-generated-11"><pre class="language-cpp">cly::Countly.getInstance().setSalt("your_salt");</pre></div><div class="automated-tab-item-generated-12">
<p>To enable it, you need to generate a salted checksum and attach it to each request. Follow these steps:</p>
<ol>
<li data-list-item-id="e4537c2e2f5095e0dbfa4165b21cb45e5">Form a query string with your request (key=value pairs, joined by &amp;). Do not URL-encode values yet. If any value is URL-encoded, decode them first.</li>
<li data-list-item-id="e282d7707155e7c0448899715d465d486">Append the salt to the end of the String value you have prepared. And calcuate sha256 hash of it.</li>
<li data-list-item-id="ee52201638ebaae32b492efd3600cac37">URL-encode the query string. After that append the calculated hash like this: <code>&amp;checksum256=CALCULATED_HASH</code>.</li>
<li data-list-item-id="e18203671c327d8707534a94b96263610">Now you can send it either with GET via appending query string to the URL or with POST using <code>application/x-www-form-urlencoded</code> and providing the prepared query string as raw body.</li>
</ol>
</div><p>To learn where you set the matching salt in Countly, check the guide below:</p><div class="card-grid">
    <a href="https://support.countly.com/hc/en-us/articles/360037501372#h_01JAFFKYPGJTADZ5V3N6T63EPD" class="card-link" target="_blank" rel="noopener noreferrer">
      <div class="card">
        <div class="card-icon">
          <em class="fa-solid fa-shield-halved"></em>
        </div>
        <p class="card-text">Parameter Tampering Protection</p>
      </div>
    </a>
  </div><h2 id="h_01K2Y25KMKFYY31NDTJ6PM8RX9">SSL Certificate Pinning</h2><div class="automated-tab-item-generated-0 automated-tab-item-generated-4 automated-tab-item-generated-5 automated-tab-item-generated-6 automated-tab-item-generated-8 automated-tab-item-generated-9 automated-tab-item-generated-11"><p>Not supported.</p></div><div class="automated-tab-item-generated-1"><pre class="language-java">//sample certificate for the countly try server
// RSA Public Key encoded in Base64 inside -----BEGIN PUBLIC KEY----- and -----END PUBLIC KEY----- markers.
String[] certificates = new String[] {...};
CountlyConfig countlyConfig = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
countlyConfig.enablePublicKeyPinning(certificates);
Countly.sharedInstance().init(countlyConfig);</pre></div><div class="automated-tab-item-generated-2"><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="language-objectivec">config.pinnedCertificates = @[@"mycertificate.cer"];</pre></div>
<div class="tab is-hidden"><pre class="language-swift">config.pinnedCertificates = ["mycertificate.cer"]</pre></div>
</div></div><div class="automated-tab-item-generated-3"><pre class="wysiwyg-code-block"><code class="language-swift">config.pinnedCertificates = ["mycertificate.cer"]</code></pre></div><div class="automated-tab-item-generated-7"><pre class="language-javascript">Countly.pinnedCertificates("count.ly.cer");</pre></div><div class="automated-tab-item-generated-10"><pre class="language-java">Config config = new Config(COUNTLY_SERVER_URL, COUNTLY_APP_KEY, sdkStorageRootDirectory)
  .addPublicKeyPin(
    "oIssIjsNsgkqhkiG9s0BAQEFAAsCAs8AMIIBCsgKCAQEtmTk89AsQboS+sMbVoOJ\n"
    + "cXsOz0TWJqNs9M00atZasr//WcNTQvmGps66hWqhYglPFH76CWlsq34aOsHXoHyS\n"
    + "sQIDsQAs\n")
  .addCertificatePin("MIIE6zCCA9OgAwIBAgISBOnD4DLsF/BN6DfX48OHnxJeMA0GCSqGSIb3DQEBCwUA\n"
    + "ihXZ0bqI3D3luTIsKb4ld3Fwzs9E1iajevTNNGrWWqq//1nDU0L5hqbOuoVqoWIJ\n"
    + "AQIBMIIBBAYKKwYBBAHWeQIEAgSB9QSB8gDwAHYAouK/1h7eLy8HoNZObTen3GVD\n"
    + "jYuULqgPlvynDMFMG+mB\n");
            
Countly.instance().init(config);</pre></div><div class="automated-tab-item-generated-12"><p>Since the setup process for pinning differs between platforms and frameworks, it is recommended to consult platform specific examples.</p></div><p class="automated-tab-item-generated-0 automated-tab-item-generated-1 automated-tab-item-generated-2 automated-tab-item-generated-3 automated-tab-item-generated-4 automated-tab-item-generated-6 automated-tab-item-generated-7 automated-tab-item-generated-8 automated-tab-item-generated-9 automated-tab-item-generated-10 automated-tab-item-generated-11">If you want to learn more about the feature integration and settings, have a look at the SDK documentation below:</p><div class="automated-tab-item-generated-0">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037441932#h_01HW5T3ZW11W74T71BGP3N4DD2" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-js"></em>
          </div>
          <p class="card-text">Security and Privacy</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-1">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037754031#h_01HAVQDM5VQ3PVAC0AHJ116BCQ" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-android"></em>
          </div>
          <p class="card-text">Security and Privacy</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-2">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RS0GVN3HY2JNXCJN01" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M 15 3 C 8.3845336 3 3 8.3845336 3 15 L 3 35 C 3 41.615466 8.3845336 47 15 47 L 35 47 C 41.615466 47 47 41.615466 47 35 L 47 15 C 47 8.3845336 41.615466 3 35 3 L 15 3 z M 15 5 L 35 5 C 40.534534 5 45 9.465466 45 15 L 45 35 C 45 40.534534 40.534534 45 35 45 L 15 45 C 9.4654664 45 5 40.534534 5 35 L 5 15 C 5 9.4654664 9.4654664 5 15 5 z M 11.615234 18.066406 C 10.912234 18.066406 10.394531 18.567563 10.394531 19.226562 C 10.394531 19.876563 10.912234 20.376953 11.615234 20.376953 C 12.318234 20.376953 12.837891 19.876562 12.837891 19.226562 C 12.837891 18.567562 12.318234 18.066406 11.615234 18.066406 z M 22.037109 18.636719 C 18.398109 18.636719 16.113281 21.18525 16.113281 25.28125 C 16.113281 29.36825 18.354109 31.933594 22.037109 31.933594 C 25.711109 31.933594 27.943359 29.35925 27.943359 25.28125 C 27.943359 21.19425 25.693109 18.637719 22.037109 18.636719 z M 34.966797 18.636719 C 32.198797 18.636719 30.351562 20.139437 30.351562 22.398438 C 30.351562 24.261437 31.397406 25.37025 33.691406 25.90625 L 35.326172 26.302734 C 37.005172 26.697734 37.744141 27.277141 37.744141 28.244141 C 37.744141 29.369141 36.583953 30.185547 35.001953 30.185547 C 33.306858 30.185547 32.128927 29.421639 31.960938 28.21875 L 30.007812 28.21875 C 30.148813 30.48675 32.037609 31.935547 34.849609 31.935547 C 37.855609 31.935547 39.736328 30.416234 39.736328 27.990234 C 39.736328 26.083234 38.6645 25.027875 36.0625 24.421875 L 34.666016 24.078125 C 33.014016 23.691125 32.345703 23.172578 32.345703 22.267578 C 32.345703 21.124578 33.383453 20.378906 34.939453 20.378906 C 36.416453 20.378906 37.434141 21.106391 37.619141 22.275391 L 39.535156 22.275391 C 39.421156 20.139391 37.541797 18.636719 34.966797 18.636719 z M 22.037109 20.472656 C 24.446109 20.472656 25.931641 22.33725 25.931641 25.28125 C 25.931641 28.20725 24.445109 30.097656 22.037109 30.097656 C 19.603109 30.097656 18.126953 28.20825 18.126953 25.28125 C 18.126953 22.33725 19.646109 20.473656 22.037109 20.472656 z M 10.675781 22.056641 L 10.675781 31.626953 L 12.556641 31.626953 L 12.556641 22.056641 L 10.675781 22.056641 z"></path></svg>
          </div>
          <p class="card-text">Security and Privacy</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-3">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNG58WA92BJS1VTY1TQD" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-swift"></em>
          </div>
          <p class="card-text">Security and Privacy</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-4">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ8RHCMMEPCJGC36BR7" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M 27 3 A 1.0001 1.0001 0 0 0 26.292969 3.2929688 L 5.2929688 24.292969 A 1.0001 1.0001 0 0 0 5.2929688 25.707031 L 11.292969 31.707031 A 1.0001 1.0001 0 0 0 12.707031 31.707031 L 39.707031 4.7070312 A 1.0001 1.0001 0 0 0 39 3 L 27 3 z M 27.414062 5 L 36.585938 5 L 12 29.585938 L 7.4140625 25 L 27.414062 5 z M 28 22 A 1.0001 1.0001 0 0 0 27.292969 22.292969 L 15.292969 34.292969 A 1.0001 1.0001 0 0 0 15.292969 35.707031 L 21.292969 41.707031 L 27.292969 47.707031 A 1.0001 1.0001 0 0 0 28 48 L 40 48 A 1.0001 1.0001 0 0 0 40.707031 46.292969 L 29.414062 35 L 40.707031 23.707031 A 1.0001 1.0001 0 0 0 40 22 L 28 22 z M 28.414062 24 L 37.585938 24 L 22 39.585938 L 17.414062 35 L 28.414062 24 z M 28 36.414062 L 37.585938 46 L 28.414062 46 L 23.414062 41 L 28 36.414062 z"></path></svg>
          </div>
          <p class="card-text">Security and Privacy</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-6">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/27089854037276#h_01HND_SECURITY" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 129.17021 129.38348" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" fill-rule="evenodd" d="M 27.970238,0 H 101.199972 A 27.970238,27.970238 0 0 1 129.17021,27.970238 V 101.413242 A 27.970238,27.970238 0 0 1 101.199972,129.38348 H 27.970238 A 27.970238,27.970238 0 0 1 0,101.413242 V 27.970238 A 27.970238,27.970238 0 0 1 27.970238,0 Z M 31.65583,29.59777 h 5.66207 v 11.60196 h 12.62432 v -11.60196 h 5.66207 v 29.04547 h -5.66207 v -12.25103 h -12.62432 v 12.25103 h -5.66207 z M 70.87079,29.59777 h 5.57819 l 9.18513,15.37462 h 0.33553 l 9.18514,-15.37462 h 5.62013 v 29.04547 h -5.62013 v -14.31991 l 0.33553,-4.86795 h -0.33553 l -7.63331,13.02178 h -3.39724 l -7.67525,-13.02178 h -0.33553 l 0.33553,4.86795 v 14.31991 h -5.57819 z M 86.24355,100.37847 q -1.97246,0 -3.77339,-0.52736 -1.80094,-0.52736 -3.30171,-1.58209 -1.50077,-1.05472 -2.61565,-2.55567 -1.11485,-1.54152 -1.75804,-3.56984 l 5.44566,-2.02831 q 0.60032,2.19058 2.1011,3.65097 1.50077,1.41982 3.94489,1.41982 0.90047,0 1.71518,-0.20284 0.85759,-0.24339 1.50077,-0.64906 0.68608,-0.44623 1.072,-1.09529 0.3859,-0.64906 0.3859,-1.50095 0,-0.81133 -0.30015,-1.46039 -0.30015,-0.64906 -1.02911,-1.21699 -0.68606,-0.56792 -1.84381,-1.09529 -1.11485,-0.52736 -2.78716,-1.09529 l -1.88667,-0.64906 q -1.24352,-0.40566 -2.5299,-1.09529 -1.24349,-0.68962 -2.2726,-1.66321 -1.0291,-0.9736 -1.71517,-2.27172 -0.6432,-1.33869 -0.6432,-3.0019 0,-1.70379 0.68608,-3.16418 0.72894,-1.50095 2.01532,-2.59624 1.32928,-1.13585 3.13019,-1.74435 1.84382,-0.64906 4.07354,-0.64906 2.31549,0 3.98778,0.60849 1.71518,0.56793 2.87292,1.50096 1.20062,0.89246 1.92957,1.98775 0.72895,1.09529 1.07198,2.06888 l -5.10264,2.02831 q -0.42879,-1.21699 -1.58653,-2.19058 -1.11487,-0.97359 -3.08732,-0.97359 -1.8867,0 -3.13019,0.85189 -1.2435,0.81133 -1.2435,2.15002 0,1.29812 1.20063,2.23114 1.20062,0.89246 3.81627,1.74435 l 1.92956,0.6085 q 1.84381,0.60849 3.34459,1.41982 1.54365,0.77076 2.61564,1.86605 1.11486,1.09529 1.67228,2.51511 0.60032,1.37925 0.60032,3.20474 0,2.27171 -0.98622,3.93493 -0.94335,1.62265 -2.44413,2.67737 -1.50078,1.05473 -3.38746,1.58209 -1.88671,0.52736 -3.68762,0.52736 z M 43.64597,100.37847 q -3.16459,0 -5.89404,-1.17642 -2.68989,-1.17642 -4.66775,-3.20474 -1.97788,-2.06888 -3.12503,-4.82739 -1.10761,-2.79907 -1.10761,-5.96324 0,-3.16418 1.10761,-5.92268 1.14715,-2.79908 3.12503,-4.82739 1.97786,-2.06888 4.66775,-3.24531 2.72945,-1.17642 5.89404,-1.17642 3.16457,0 5.85447,1.17642 2.72946,1.17643 4.70732,3.24531 1.97787,2.02831 3.08547,4.82739 1.14716,2.7585 1.14716,5.92268 0,3.16417 -1.14716,5.96324 -1.1076,2.75851 -3.08547,4.82739 -1.97786,2.02832 -4.70732,3.20474 -2.6899,1.17642 -5.85447,1.17642 z m 0,-5.19248 q 1.97786,0 3.67883,-0.7302 1.74051,-0.73019 3.00634,-2.02831 1.3054,-1.29812 2.01743,-3.12361 0.75158,-1.86605 0.75158,-4.09719 0,-2.23115 -0.75158,-4.05663 -0.71203,-1.86605 -2.01743,-3.16418 -1.26583,-1.29812 -3.00634,-2.02831 -1.70097,-0.73019 -3.67883,-0.73019 -1.97787,0 -3.71839,0.73019 -1.70096,0.73019 -3.00635,2.02831 -1.26583,1.29813 -2.01742,3.16418 -0.71204,1.82548 -0.71204,4.05663 0,2.23114 0.71204,4.09719 0.75159,1.82549 2.01742,3.12361 1.30539,1.29812 3.00635,2.02831 1.74052,0.7302 3.71839,0.7302 z M 32.86755,103.12624 h 21.247927 v 4.9444861 h -21.247927 z"></path></svg>
          </div>
          <p class="card-text">Security and Privacy</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-7">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037813231#h_01HAVQNJQTD0RS47PZ0SX4ZW1X" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-react"></em>
          </div>
          <p class="card-text">Security and Privacy</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-8">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037754691#h_01K0EMFX4RGV1HY01J8YTNVDTK" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-windows"></em>
          </div>
          <p class="card-text">Security and Privacy</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-9">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037813851#h_01HABTZ316AYQFEVA6BEXF711V" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-unity"></em>
          </div>
          <p class="card-text">Security and Privacy</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-10">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037813891#h_01HD1H1HNJVYBP0PNP0YSMFZY6" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-java"></em>
          </div>
          <p class="card-text">Security and Privacy</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-11">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/4416163384857#h_01HABV267WHKGYMQE1YP16C606" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M 25 2 C 24.285156 2 23.574219 2.179688 22.933594 2.539063 L 6.089844 12.003906 C 4.808594 12.726563 4 14.074219 4 15.535156 L 4 34.464844 C 4 35.929688 4.808594 37.277344 6.089844 38 L 22.933594 47.460938 C 24.214844 48.183594 25.785156 48.183594 27.066406 47.460938 L 43.910156 38 C 45.195313 37.277344 46 35.925781 46 34.464844 L 46 15.535156 C 46 14.074219 45.191406 12.726563 43.910156 12.003906 L 27.066406 2.539063 C 26.425781 2.179688 25.714844 2 25 2 Z M 25 4 C 25.375 4 25.753906 4.09375 26.089844 4.28125 L 42.933594 13.746094 C 43.601563 14.125 44 14.804688 44 15.535156 L 44 24 L 42 24 L 42 22 L 40 22 L 40 24 L 38 24 L 38 26 L 40 26 L 40 28 L 42 28 L 42 26 L 44 26 L 44 34.464844 C 44 35.195313 43.601563 35.875 42.929688 36.253906 L 26.089844 45.71875 C 25.417969 46.09375 24.582031 46.09375 23.910156 45.71875 L 7.070313 36.253906 C 6.398438 35.875 6 35.199219 6 34.464844 L 6 15.535156 C 6 14.804688 6.398438 14.125 7.070313 13.746094 L 23.910156 4.28125 C 24.246094 4.09375 24.625 4 25 4 Z M 25 12 C 17.839844 12 12 17.839844 12 25 C 12 32.160156 17.839844 38 25 38 C 29.089844 38 32.886719 36.09375 35.339844 32.863281 L 36.023438 31.960938 L 29.96875 28.453125 L 29.421875 29.046875 C 28.292969 30.28125 26.691406 31 25 31 C 21.683594 31 19 28.316406 19 25 C 19 21.683594 21.683594 19 25 19 C 26.691406 19 28.292969 19.71875 29.421875 20.953125 L 29.96875 21.546875 L 36.023438 18.039063 L 35.339844 17.136719 C 32.886719 13.90625 29.089844 12 25 12 Z M 33 22 L 33 24 L 31 24 L 31 26 L 33 26 L 33 28 L 35 28 L 35 26 L 37 26 L 37 24 L 35 24 L 35 22 Z"></path></svg>
          </div>
          <p class="card-text">Security and Privacy</p>
        </div>
      </a>
    </div>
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