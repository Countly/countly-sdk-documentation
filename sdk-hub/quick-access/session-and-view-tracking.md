---
title: "Session and View Tracking"
id: 21670583492124
url: https://support.countly.com/hc/en-us/articles/21670583492124-Session-and-View-Tracking
section: "Quick Access"
edited_at: 2026-11-30T08:57:11Z
---

<div class="callout callout--info"><p>This integration guide includes selected snippets from the SDK spec documentation. For more detail, always check the spec documentation of your specific SDK.</p></div><p>A Session is a timeframe that should indicate the screen time of your user and a View is a way to indicate which page or section of your application your user is seeing on your application.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Web</span> <span class="tabs-link">Android</span> <span class="tabs-link">iOS</span> <span class="tabs-link">Swift</span> <span class="tabs-link">Node</span> <span class="tabs-link">Flutter</span> <span class="tabs-link">React Native</span> <span class="tabs-link">Windows</span> <span class="tabs-link">Unity</span> <span class="tabs-link">Java</span> <span class="tabs-link">C++</span> <span class="tabs-link">GTM</span> <span class="tabs-link">Dart</span> <span class="tabs-link">HarmonyOS</span> <span class="tabs-link">API Call</span>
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
<div class="tab is-hidden"></div>
</div><hr><h2 id="h_01K2EVZDB9XJ3ASXMCSKZNV3GS">Sessions</h2><p>Automatic Sessions are when SDK detects the screen time of the user and automatically reports it to your server. Manual Sessions are when you start, update or end a Session as you see fit.</p><p>To see where the Session data you send appears in Countly, check the guide below:</p><div class="card-grid">
    <a href="https://support.countly.com/hc/en-us/articles/4431589003545#h_01HAWAJ8QMNEZJAT1QD8VM2TE4" class="card-link cv-until-26.01" target="_blank" rel="noopener noreferrer">
      <div class="card cv-until-26.01">
        <div class="card-icon">
          <em class="fa-solid fa-earth"></em>
        </div>
        <p class="card-text">Users Overview</p>
      </div>
    </a>
    <a href="https://support.countly.com/hc/en-us/articles/30024164444060" class="card-link cv-since-27.0" target="_blank" rel="noopener noreferrer">
      <div class="card cv-since-27.0">
        <div class="card-icon">
          <em class="fa-solid fa-earth"></em>
        </div>
        <p class="card-text">Active Profiles</p>
      </div>
    </a>
  </div><h3 id="h_01K2EVZDB9YMN548GV34XE38NX">Automatic Sessions</h3><div class="automated-tab-item-generated-0">
<p>Call after initialization:</p>
<div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre><code class="language-javascript javascript">Countly.q.push(['track_sessions']);</code></pre></div>
<div class="tab is-hidden"><pre><code class="language-javascript javascript">Countly.track_sessions();</code></pre></div>
</div>
</div><div class="automated-tab-item-generated-1">
<p>If Application class is provided during init you can omit these step as SDK would automatically start tracking sessions. If not, after the initialization, you'll need to add the following calls to all your activities.</p>
<ul>
<li data-list-item-id="e26d18fc0f9a9ec07a11889af2b36696d">Call <code>Countly.sharedInstance().onStart(this)</code> in onStart, where <code>this</code> is a link to the current Activity.</li>
<li data-list-item-id="ed7736e6dfabbab19c88b1e871a26c48c">Call <code>Countly.sharedInstance().onStop()</code> in onStop.</li>
<li data-list-item-id="ea5b565d0547234d4423bc4ea7ebc7b63">Call <code>Countly.sharedInstance().onConfigurationChanged(newConfig)</code> in onConfigurationChanged if you want to track the orientation changes.</li>
</ul>
</div><div class="automated-tab-item-generated-2"><p>Automatic Session Tracking is enabled by default.</p></div><div class="automated-tab-item-generated-3"><p>Automatic Session Tracking is enabled by default.</p></div><div class="automated-tab-item-generated-4"><p>Not supported.</p></div><div class="automated-tab-item-generated-5"><p>Automatic Session Tracking is enabled by default.</p></div><div class="automated-tab-item-generated-6"><p>Automatic Session Tracking is enabled by default.</p></div><div class="automated-tab-item-generated-7"><p>Not supported.</p></div><div class="automated-tab-item-generated-8"><p>Automatic Session Tracking is enabled by default.</p></div><div class="automated-tab-item-generated-9"><p>Not supported.</p></div><div class="automated-tab-item-generated-10"><p>Automatic Session Tracking is enabled by default.</p></div><div class="automated-tab-item-generated-11">
<p>Automatic sessions can be enabled from initialization template:</p>
<p><img src="https://support.countly.com/hc/article_attachments/21675264431772" width="500" height="500"></p>
</div><div class="automated-tab-item-generated-12"><p>Not supported.</p></div><div class="automated-tab-item-generated-14"><p>Not applicable.</p></div><div class="automated-tab-item-generated-13"><p>Automatic Session Tracking is enabled by default.</p></div><h3 id="h_01K2EVZDB9ZKZFKMDC8CZXR5ZG">Manual Sessions</h3><div class="automated-tab-item-generated-0">
<p>Only use the methods below if you aren’t planning on using the automatic session tracking and set the <code>use_session_cookie</code> setting to false during init for more granular control of the session.</p>
<p><span style="font-weight: 400;">SDK will automatically report elapsed session duration with 60 seconds intervals (this can be modified during init with </span><code><span style="font-weight: 400;">session_update</span></code><span style="font-weight: 400;"> config option).</span></p>
<div class="tabs">
<p><span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span></p>
<div class="tab"><pre><code class="language-javascript javascript">Countly.q.push(['begin_session']);
Countly.q.push(['end_session']);</code></pre></div>
<div class="tab is-hidden"><pre><code class="language-javascript javascript">Countly.begin_session();
Countly.end_session();</code></pre></div>
</div>
</div><div class="automated-tab-item-generated-1"><pre><code class="language-java java">// during init
config.enableManualSessionControl();

//after init
Countly.sharedInstance().sessions().beginSession();
Countly.sharedInstance().sessions().updateSession();
Countly.sharedInstance().sessions().endSession();</code></pre></div><div class="automated-tab-item-generated-2"><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre><code class="language-objectivec objectivec">// during init
config.manualSessionHandling = YES;

// after init
[Countly.sharedInstance beginSession];
[Countly.sharedInstance updateSession];
[Countly.sharedInstance endSession];</code></pre></div>
<div class="tab is-hidden"><pre><code class="language-swift swift">// during init
config.manualSessionHandling = true

// after init        
Countly.sharedInstance().beginSession()
Countly.sharedInstance().updateSession()
Countly.sharedInstance().endSession()</code></pre></div>
</div></div><div class="automated-tab-item-generated-3"><pre class="wysiwyg-code-block"><code class="language-swift">// during init
config.manualSessionHandling = true

// after init
Countly.shared.sessions.beginSession()
Countly.shared.sessions.updateSession()
Countly.shared.sessions.endSession()</code></pre></div><div class="automated-tab-item-generated-4"><pre><code class="language-javascript javascript">Countly.begin_session(true);
Countly.session_duration(seconds);
Countly.end_session(seconds);</code></pre></div><div class="automated-tab-item-generated-5"><pre><code class="language-java language-dart dart">// during init
config.enableManualSessionHandling();

// after init
Countly.instance.sessions.beginSession();
Countly.instance.sessions.updateSession();
Countly.instance.sessions.endSession();</code></pre></div><div class="automated-tab-item-generated-6"><pre><code class="language-javascript javascript">const countlyConfig = new CountlyConfig("SERVER_URL", "APP_KEY");
countlyConfig.enableManualSessionControl();
// Optional hybrid mode:
// countlyConfig.enableManualSessionControlHybridMode();

await Countly.initWithConfig(countlyConfig);

await Countly.sessions.beginSession();
await Countly.sessions.updateSession();
await Countly.sessions.endSession();</code></pre></div><div class="automated-tab-item-generated-7"><pre><code class="language-csharp csharp">Countly.Instance.SessionBegin();
Countly.Instance.SessionEnd();
Countly.Instance.SessionUpdate(elapsedTime);</code></pre></div><div class="automated-tab-item-generated-8"><p>Not supported.</p></div><div class="automated-tab-item-generated-9"><pre><code class="language-csharp csharp">Countly.session().begin();
Countly.session().end();
Countly.session().update()</code></pre></div><div class="automated-tab-item-generated-10"><pre><code class="language-cpp cpp"># during init
cly::Countly::getInstance().enableManualSessionControl();

# later
cly::Countly::getInstance().beginSession();
cly::Countly::getInstance().updateSession();
cly::Countly::getInstance().endSession();</code></pre></div><div class="automated-tab-item-generated-11"><p>Not supported.</p></div><div class="automated-tab-item-generated-12"><p>Not supported.</p></div><div class="automated-tab-item-generated-14">
<p>To begin a Session</p>
<pre><code class="language-bash bash">curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --header 'Accept: application/json' \
  --header 'Content-Type: application/x-www-form-urlencoded' \
  --data 'begin_session=1' \
  --data 'app_key=APP_KEY' \
  --data 'device_id=DEVICE_ID' \
  --data 'timestamp=TIMESTAMP' \
  --data 'hour=HOUR' \
  --data 'dow=DAYOFTHEWEEK' \
  --data 'tz=TIMEZONE'</code></pre>
<p>To end a Session</p>
<pre><code class="language-bash bash">curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --header 'Accept: application/json' \
  --header 'Content-Type: application/x-www-form-urlencoded' \
  --data 'end_session=1' \
  --data 'session_duration=DURATION' \
  --data 'app_key=APP_KEY' \
  --data 'device_id=DEVICE_ID' \
  --data 'timestamp=TIMESTAMP' \
  --data 'hour=HOUR' \
  --data 'dow=DAYOFTHEWEEK' \
  --data 'tz=TIMEZONE'</code></pre>
<p>To inform Session duration (for live data)</p>
<pre><code class="language-bash bash">curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --header 'Accept: application/json' \
  --header 'Content-Type: application/x-www-form-urlencoded' \
  --data 'session_duration=DURATION' \
  --data 'app_key=APP_KEY' \
  --data 'device_id=DEVICE_ID' \
  --data 'timestamp=TIMESTAMP' \
  --data 'hour=HOUR' \
  --data 'dow=DAYOFTHEWEEK' \
  --data 'tz=TIMEZONE'</code></pre>
</div><div class="automated-tab-item-generated-13"><pre class="language-typescript">// during init
config.sessions.enableManualControl();

// after init
const sessions = Countly.sharedInstance().sessions;
await sessions.beginSession();
await sessions.updateSession();
await sessions.endSession();</pre></div><p class="automated-tab-item-generated-0 automated-tab-item-generated-1 automated-tab-item-generated-2 automated-tab-item-generated-3 automated-tab-item-generated-4 automated-tab-item-generated-5 automated-tab-item-generated-6 automated-tab-item-generated-7 automated-tab-item-generated-8 automated-tab-item-generated-9 automated-tab-item-generated-10 automated-tab-item-generated-11 automated-tab-item-generated-13">If you want to learn more about the feature integration and settings, have a look at the SDK documentation below:</p><div class="automated-tab-item-generated-0">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037441932#h_01HABTQ437NA2XTXAMAXSQ9MD5" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-js"></em>
          </div>
          <p class="card-text">Sessions</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-1">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037754031#h_01HAVQDM5T14975HJ27TKPN43E" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-android"></em>
          </div>
          <p class="card-text">Sessions</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-2">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RPNX1XDJN28R04FAW0" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M 15 3 C 8.3845336 3 3 8.3845336 3 15 L 3 35 C 3 41.615466 8.3845336 47 15 47 L 35 47 C 41.615466 47 47 41.615466 47 35 L 47 15 C 47 8.3845336 41.615466 3 35 3 L 15 3 z M 15 5 L 35 5 C 40.534534 5 45 9.465466 45 15 L 45 35 C 45 40.534534 40.534534 45 35 45 L 15 45 C 9.4654664 45 5 40.534534 5 35 L 5 15 C 5 9.4654664 9.4654664 5 15 5 z M 11.615234 18.066406 C 10.912234 18.066406 10.394531 18.567563 10.394531 19.226562 C 10.394531 19.876563 10.912234 20.376953 11.615234 20.376953 C 12.318234 20.376953 12.837891 19.876562 12.837891 19.226562 C 12.837891 18.567562 12.318234 18.066406 11.615234 18.066406 z M 22.037109 18.636719 C 18.398109 18.636719 16.113281 21.18525 16.113281 25.28125 C 16.113281 29.36825 18.354109 31.933594 22.037109 31.933594 C 25.711109 31.933594 27.943359 29.35925 27.943359 25.28125 C 27.943359 21.19425 25.693109 18.637719 22.037109 18.636719 z M 34.966797 18.636719 C 32.198797 18.636719 30.351562 20.139437 30.351562 22.398438 C 30.351562 24.261437 31.397406 25.37025 33.691406 25.90625 L 35.326172 26.302734 C 37.005172 26.697734 37.744141 27.277141 37.744141 28.244141 C 37.744141 29.369141 36.583953 30.185547 35.001953 30.185547 C 33.306858 30.185547 32.128927 29.421639 31.960938 28.21875 L 30.007812 28.21875 C 30.148813 30.48675 32.037609 31.935547 34.849609 31.935547 C 37.855609 31.935547 39.736328 30.416234 39.736328 27.990234 C 39.736328 26.083234 38.6645 25.027875 36.0625 24.421875 L 34.666016 24.078125 C 33.014016 23.691125 32.345703 23.172578 32.345703 22.267578 C 32.345703 21.124578 33.383453 20.378906 34.939453 20.378906 C 36.416453 20.378906 37.434141 21.106391 37.619141 22.275391 L 39.535156 22.275391 C 39.421156 20.139391 37.541797 18.636719 34.966797 18.636719 z M 22.037109 20.472656 C 24.446109 20.472656 25.931641 22.33725 25.931641 25.28125 C 25.931641 28.20725 24.445109 30.097656 22.037109 30.097656 C 19.603109 30.097656 18.126953 28.20825 18.126953 25.28125 C 18.126953 22.33725 19.646109 20.473656 22.037109 20.472656 z M 10.675781 22.056641 L 10.675781 31.626953 L 12.556641 31.626953 L 12.556641 22.056641 L 10.675781 22.056641 z"></path></svg>
          </div>
          <p class="card-text">Sessions</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-3">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNDY72WVJRJNDSZJHRVV" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-swift"></em>
          </div>
          <p class="card-text">Sessions</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-4">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037442892#h_01HABTSEDFMAR3E3AT8DGSRZ98" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-node-js"></em>
          </div>
          <p class="card-text">Sessions</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-5">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ5AHF46JK3WQ9Y7M01" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M 27 3 A 1.0001 1.0001 0 0 0 26.292969 3.2929688 L 5.2929688 24.292969 A 1.0001 1.0001 0 0 0 5.2929688 25.707031 L 11.292969 31.707031 A 1.0001 1.0001 0 0 0 12.707031 31.707031 L 39.707031 4.7070312 A 1.0001 1.0001 0 0 0 39 3 L 27 3 z M 27.414062 5 L 36.585938 5 L 12 29.585938 L 7.4140625 25 L 27.414062 5 z M 28 22 A 1.0001 1.0001 0 0 0 27.292969 22.292969 L 15.292969 34.292969 A 1.0001 1.0001 0 0 0 15.292969 35.707031 L 21.292969 41.707031 L 27.292969 47.707031 A 1.0001 1.0001 0 0 0 28 48 L 40 48 A 1.0001 1.0001 0 0 0 40.707031 46.292969 L 29.414062 35 L 40.707031 23.707031 A 1.0001 1.0001 0 0 0 40 22 L 28 22 z M 28.414062 24 L 37.585938 24 L 22 39.585938 L 17.414062 35 L 28.414062 24 z M 28 36.414062 L 37.585938 46 L 28.414062 46 L 23.414062 41 L 28 36.414062 z"></path></svg>
          </div>
          <p class="card-text">Sessions</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-6">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037813231#h_01H930GAQ5AHF46JK3WQ9Y7M01" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-react"></em>
          </div>
          <p class="card-text">Sessions</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-7">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037754691#h_01HABTXQF9T19CW94K1JKR0T4S" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-windows"></em>
          </div>
          <p class="card-text">Sessions</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-8">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037813851#h_01HABTZ315HHZYGQ0HX865WJ5M" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-unity"></em>
          </div>
          <p class="card-text">Sessions</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-9">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037813891#h_01HABV0K6C1HY4JZZHKT5A83DD" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-java"></em>
          </div>
          <p class="card-text">Sessions</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-10">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/4416163384857#h_01HABV267VFHP206YEJ9RMAEDQ" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M 25 2 C 24.285156 2 23.574219 2.179688 22.933594 2.539063 L 6.089844 12.003906 C 4.808594 12.726563 4 14.074219 4 15.535156 L 4 34.464844 C 4 35.929688 4.808594 37.277344 6.089844 38 L 22.933594 47.460938 C 24.214844 48.183594 25.785156 48.183594 27.066406 47.460938 L 43.910156 38 C 45.195313 37.277344 46 35.925781 46 34.464844 L 46 15.535156 C 46 14.074219 45.191406 12.726563 43.910156 12.003906 L 27.066406 2.539063 C 26.425781 2.179688 25.714844 2 25 2 Z M 25 4 C 25.375 4 25.753906 4.09375 26.089844 4.28125 L 42.933594 13.746094 C 43.601563 14.125 44 14.804688 44 15.535156 L 44 24 L 42 24 L 42 22 L 40 22 L 40 24 L 38 24 L 38 26 L 40 26 L 40 28 L 42 28 L 42 26 L 44 26 L 44 34.464844 C 44 35.195313 43.601563 35.875 42.929688 36.253906 L 26.089844 45.71875 C 25.417969 46.09375 24.582031 46.09375 23.910156 45.71875 L 7.070313 36.253906 C 6.398438 35.875 6 35.199219 6 34.464844 L 6 15.535156 C 6 14.804688 6.398438 14.125 7.070313 13.746094 L 23.910156 4.28125 C 24.246094 4.09375 24.625 4 25 4 Z M 25 12 C 17.839844 12 12 17.839844 12 25 C 12 32.160156 17.839844 38 25 38 C 29.089844 38 32.886719 36.09375 35.339844 32.863281 L 36.023438 31.960938 L 29.96875 28.453125 L 29.421875 29.046875 C 28.292969 30.28125 26.691406 31 25 31 C 21.683594 31 19 28.316406 19 25 C 19 21.683594 21.683594 19 25 19 C 26.691406 19 28.292969 19.71875 29.421875 20.953125 L 29.96875 21.546875 L 36.023438 18.039063 L 35.339844 17.136719 C 32.886719 13.90625 29.089844 12 25 12 Z M 33 22 L 33 24 L 31 24 L 31 26 L 33 26 L 33 28 L 35 28 L 35 26 L 37 26 L 37 24 L 35 24 L 35 22 Z"></path></svg>
          </div>
          <p class="card-text">Sessions</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-11">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/26404933988121#h_01HHNRWK1D3WCXZW2H3WQKGX42" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 48 48" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M44.945,21.453L26.547,3.055c-1.404-1.404-3.689-1.404-5.094,0L3.055,21.453 c-1.404,1.404-1.404,3.689,0,5.094l18.398,18.398c0.702,0.702,1.625,1.053,2.547,1.053s1.845-0.351,2.547-1.053l18.398-18.398 C46.349,25.143,46.349,22.857,44.945,21.453z M24,29l-5-5l5-5l5,5L24,29z"></path></svg>
          </div>
          <p class="card-text">Sessions</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-13">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/27089854037276#h_01HND_SESSIONS" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 129.17021 129.38348" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" fill-rule="evenodd" d="M 27.970238,0 H 101.199972 A 27.970238,27.970238 0 0 1 129.17021,27.970238 V 101.413242 A 27.970238,27.970238 0 0 1 101.199972,129.38348 H 27.970238 A 27.970238,27.970238 0 0 1 0,101.413242 V 27.970238 A 27.970238,27.970238 0 0 1 27.970238,0 Z M 31.65583,29.59777 h 5.66207 v 11.60196 h 12.62432 v -11.60196 h 5.66207 v 29.04547 h -5.66207 v -12.25103 h -12.62432 v 12.25103 h -5.66207 z M 70.87079,29.59777 h 5.57819 l 9.18513,15.37462 h 0.33553 l 9.18514,-15.37462 h 5.62013 v 29.04547 h -5.62013 v -14.31991 l 0.33553,-4.86795 h -0.33553 l -7.63331,13.02178 h -3.39724 l -7.67525,-13.02178 h -0.33553 l 0.33553,4.86795 v 14.31991 h -5.57819 z M 86.24355,100.37847 q -1.97246,0 -3.77339,-0.52736 -1.80094,-0.52736 -3.30171,-1.58209 -1.50077,-1.05472 -2.61565,-2.55567 -1.11485,-1.54152 -1.75804,-3.56984 l 5.44566,-2.02831 q 0.60032,2.19058 2.1011,3.65097 1.50077,1.41982 3.94489,1.41982 0.90047,0 1.71518,-0.20284 0.85759,-0.24339 1.50077,-0.64906 0.68608,-0.44623 1.072,-1.09529 0.3859,-0.64906 0.3859,-1.50095 0,-0.81133 -0.30015,-1.46039 -0.30015,-0.64906 -1.02911,-1.21699 -0.68606,-0.56792 -1.84381,-1.09529 -1.11485,-0.52736 -2.78716,-1.09529 l -1.88667,-0.64906 q -1.24352,-0.40566 -2.5299,-1.09529 -1.24349,-0.68962 -2.2726,-1.66321 -1.0291,-0.9736 -1.71517,-2.27172 -0.6432,-1.33869 -0.6432,-3.0019 0,-1.70379 0.68608,-3.16418 0.72894,-1.50095 2.01532,-2.59624 1.32928,-1.13585 3.13019,-1.74435 1.84382,-0.64906 4.07354,-0.64906 2.31549,0 3.98778,0.60849 1.71518,0.56793 2.87292,1.50096 1.20062,0.89246 1.92957,1.98775 0.72895,1.09529 1.07198,2.06888 l -5.10264,2.02831 q -0.42879,-1.21699 -1.58653,-2.19058 -1.11487,-0.97359 -3.08732,-0.97359 -1.8867,0 -3.13019,0.85189 -1.2435,0.81133 -1.2435,2.15002 0,1.29812 1.20063,2.23114 1.20062,0.89246 3.81627,1.74435 l 1.92956,0.6085 q 1.84381,0.60849 3.34459,1.41982 1.54365,0.77076 2.61564,1.86605 1.11486,1.09529 1.67228,2.51511 0.60032,1.37925 0.60032,3.20474 0,2.27171 -0.98622,3.93493 -0.94335,1.62265 -2.44413,2.67737 -1.50078,1.05473 -3.38746,1.58209 -1.88671,0.52736 -3.68762,0.52736 z M 43.64597,100.37847 q -3.16459,0 -5.89404,-1.17642 -2.68989,-1.17642 -4.66775,-3.20474 -1.97788,-2.06888 -3.12503,-4.82739 -1.10761,-2.79907 -1.10761,-5.96324 0,-3.16418 1.10761,-5.92268 1.14715,-2.79908 3.12503,-4.82739 1.97786,-2.06888 4.66775,-3.24531 2.72945,-1.17642 5.89404,-1.17642 3.16457,0 5.85447,1.17642 2.72946,1.17643 4.70732,3.24531 1.97787,2.02831 3.08547,4.82739 1.14716,2.7585 1.14716,5.92268 0,3.16417 -1.14716,5.96324 -1.1076,2.75851 -3.08547,4.82739 -1.97786,2.02832 -4.70732,3.20474 -2.6899,1.17642 -5.85447,1.17642 z m 0,-5.19248 q 1.97786,0 3.67883,-0.7302 1.74051,-0.73019 3.00634,-2.02831 1.3054,-1.29812 2.01743,-3.12361 0.75158,-1.86605 0.75158,-4.09719 0,-2.23115 -0.75158,-4.05663 -0.71203,-1.86605 -2.01743,-3.16418 -1.26583,-1.29812 -3.00634,-2.02831 -1.70097,-0.73019 -3.67883,-0.73019 -1.97787,0 -3.71839,0.73019 -1.70096,0.73019 -3.00635,2.02831 -1.26583,1.29813 -2.01742,3.16418 -0.71204,1.82548 -0.71204,4.05663 0,2.23114 0.71204,4.09719 0.75159,1.82549 2.01742,3.12361 1.30539,1.29812 3.00635,2.02831 1.74052,0.7302 3.71839,0.7302 z M 32.86755,103.12624 h 21.247927 v 4.9444861 h -21.247927 z"></path></svg>
          </div>
          <p class="card-text">Sessions</p>
        </div>
      </a>
    </div>
  </div><h2 id="h_01K2ETV0BK5ZC0Z26J32NR6RFK">Views</h2><p>Automatic Views are when SDK detects a page change happens and automatically reports this to your server. Manual Views are when you decide a View starts and when it ends (by starting a new View.)</p><p>To understand how you can leverage Views in your dashboard, check the guide below:</p><div class="card-grid">
    <a href="https://support.countly.com/hc/en-us/articles/4431589003545#h_01HAWAJ8QP89XMBYDBPWBPQ14C" class="card-link cv-until-26.01" target="_blank" rel="noopener noreferrer">
      <div class="card cv-until-26.01">
        <div class="card-icon">
          <em class="fa-solid fa-earth"></em>
        </div>
        <p class="card-text">Views</p>
      </div>
    </a>
    <a href="https://support.countly.com/hc/en-us/articles/30020293856156" class="card-link cv-since-27.0" target="_blank" rel="noopener noreferrer">
      <div class="card cv-since-27.0">
        <div class="card-icon">
          <em class="fa-solid fa-earth"></em>
        </div>
        <p class="card-text">Views</p>
      </div>
    </a>
  </div><h3 id="h_01K2EVZDB9YFTMNDFM551422CT">Automatic Views</h3><div class="automated-tab-item-generated-0">
<p>Putting this directly after init would record the page SDK was initialized</p>
<div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre><code class="language-javascript javascript">Countly.q.push(['track_pageview']);</code></pre></div>
<div class="tab is-hidden"><pre><code class="language-javascript javascript">Countly.track_pageview();</code></pre></div>
</div>
</div><div class="automated-tab-item-generated-1"><pre><code class="language-java java">config.enableAutomaticViewTracking();</code></pre></div><div class="automated-tab-item-generated-2"><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre><code class="language-objectivec objectivec">config.enableAutomaticViewTracking = YES;</code></pre></div>
<div class="tab is-hidden"><pre><code class="language-swift swift">config.enableAutomaticViewTracking = true</code></pre></div>
</div></div><div class="automated-tab-item-generated-3"><pre class="wysiwyg-code-block"><code class="language-swift">config.enableAutomaticViewTracking = true</code></pre></div><div class="automated-tab-item-generated-4"><p>Not supported.</p></div><div class="automated-tab-item-generated-5"><p>Not supported.</p></div><div class="automated-tab-item-generated-6"><pre><code class="language-javascript javascript">const countlyConfig = new CountlyConfig("SERVER_URL", "APP_KEY");
countlyConfig.enableAutomaticViewTracking();
// Optional:
countlyConfig.setAutomaticViewTrackingExclusionList(["ModalView"]);

await Countly.initWithConfig(countlyConfig);</code></pre></div><div class="automated-tab-item-generated-7"><p>Not supported.</p></div><div class="automated-tab-item-generated-8"><p>Not supported.</p></div><div class="automated-tab-item-generated-9"><p>Not supported.</p></div><div class="automated-tab-item-generated-10"><p>Not supported.</p></div><div class="automated-tab-item-generated-11">
<p>Automatic views can be enabled from initialization template:</p>
<p><img src="https://support.countly.com/hc/article_attachments/21675264431772" width="500" height="500"></p>
</div><div class="automated-tab-item-generated-12"><p>Not supported.</p></div><div class="automated-tab-item-generated-13"><pre class="language-typescript">config.views.enableAutomaticViewTracking();</pre></div><div class="automated-tab-item-generated-14"><p>Not supported.</p></div><h3 id="h_01K2EVZDBAEDNKZ7P9W09SQD5Z">Manual Views</h3><div class="automated-tab-item-generated-0"><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre><code class="language-javascript javascript">Countly.q.push(['track_pageview', "View Name", null, {"custom key":"custom value"}]);</code></pre></div>
<div class="tab is-hidden"><pre><code class="language-javascript javascript">Countly.track_pageview("View Name", null, {"custom key":"custom value"});</code></pre></div>
</div></div><div class="automated-tab-item-generated-1"><pre><code class="language-java java">Map&lt;String, Object&gt; segmentation = new ConcurrentHashMap&lt;&gt;();
segmentation.put("custom key", "custom value");
    
Countly.sharedInstance().views().startAutoStoppedView("View Name", segmentation);</code></pre></div><div class="automated-tab-item-generated-2"><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre><code class="language-objectivec objectivec">[Countly.sharedInstance.views startAutoStoppedView:@"View Name" segmentation:@{@"custom key": @"custom value"}];</code></pre></div>
<div class="tab is-hidden"><pre><code class="language-swift swift">Countly.sharedInstance().views().startAutoStoppedView("View Name", segmentation: ["custom key": "custom value"])</code></pre></div>
</div></div><div class="automated-tab-item-generated-3"><pre class="wysiwyg-code-block"><code class="language-swift">Countly.shared.views.startAutoStoppedView("View Name", segmentation: ["custom key": "custom value"])</code></pre></div><div class="automated-tab-item-generated-4"><pre><code class="language-javascript javascript">Countly.track_view("View Name", {"custom key":"custom value"});</code></pre></div><div class="automated-tab-item-generated-5"><pre><code class="language-java language-dart dart">Map&lt;String, Object&gt; segmentation = {"custom key": "custom value"};

final String? anotherViewID = Countly.instance.views.startAutoStoppedView("View Name", segmentation);
</code></pre></div><div class="automated-tab-item-generated-6"><pre><code class="language-javascript javascript">const viewSegmentation = {"custom key": "custom value"};

const autoStoppedViewID = await Countly.views.startAutoStoppedView("View Name", viewSegmentation);

const manualViewID = await Countly.views.startView("Another View", viewSegmentation);
await Countly.views.stopViewWithID(manualViewID);</code></pre></div><div class="automated-tab-item-generated-7"><pre><code class="language-csharp csharp">Countly.Instance.RecordView("View Name");</code></pre></div><div class="automated-tab-item-generated-8"><pre><code class="language-csharp csharp">Dictionary&lt;string, object&gt; viewSegmentation = new Dictionary&lt;string, object&gt;();
viewSegmentation.Add("custom key", "custom value");

Countly.Instance.Views.StartAutoStoppedView("View Name", viewSegmentation);</code></pre></div><div class="automated-tab-item-generated-9"><pre><code class="language-java java">Map&lt;String, Object&gt; viewSegmentation = new HashMap&lt;&gt;();
viewSegmentation.put("custom key", "custom value");

String viewID = Countly.instance().views().startAutoStoppedView("View Name", viewSegmentation);</code></pre></div><div class="automated-tab-item-generated-10"><pre><code class="language-cpp cpp">std::map&lt;std::string, std::string&gt; segmentation = {
  {"custom key", "custom value"} 
};

std::string&amp; viewID = cly::Countly::getInstance().views().openView("View Name", segmentation);
</code></pre></div><div class="automated-tab-item-generated-11"><p>Not supported.</p></div><div class="automated-tab-item-generated-12"><pre><code class="language-java language-dart dart">final sdk = Countly.defaultInstance!;

await sdk.views.startAutoStoppedView(
  'View Name',
  segmentation: {'custom key': 'custom value'},
);

await sdk.views.endActiveView();</code></pre></div><div class="automated-tab-item-generated-13"><pre class="language-typescript">const views = Countly.sharedInstance().views;
const viewSegmentation: Record&lt;string, string&gt; = { 'custom key': 'custom value' };

// Auto-stopped (ends when another view starts)
await views.startAutoStoppedView('View Name', viewSegmentation);

// Manual view, end explicitly
const id = await views.startView('Another View', viewSegmentation);
await views.stopViewWithID(id!, viewSegmentation);
// or stop by name:
// await views.stopViewWithName('Another View', viewSegmentation);</pre></div><div class="automated-tab-item-generated-14">
<p>To start a View:</p>
<pre><code class="language-bash bash">curl --request POST \
--url "https://YOUR_SERVER/i" \
--header "Accept: application/json" \
--header "Content-Type: application/x-www-form-urlencoded" \
--data "app_key=APP_KEY" \
--data "device_id=DEVICE_ID" \
--data "timestamp=TIMESTAMP" \
--data "hour=HOUR" \
--data "dow=DAYOFTHEWEEK" \
--data "tz=TIMEZONE" \
--data "events=[{\"key\":\"[CLY]_view\",\"count\":1,\"segmentation\":{\"name\":\"VIEW_NAME\",\"visit\":1,\"view\":\"END_POINT\",\"domain\":\"DOMAIN\"},\"timestamp\":TIMESTAMP,\"hour\":HOUR,\"dow\":DAYOFTHEWEEK}]"
</code></pre>
<p>To end that View:</p>
<pre><code class="language-bash bash">curl --request POST \
--url "https://YOUR_SERVER/i" \
--header "Accept: application/json" \
--header "Content-Type: application/x-www-form-urlencoded" \
--data "app_key=APP_KEY" \
--data "device_id=DEVICE_ID" \
--data "timestamp=TIMESTAMP" \
--data "hour=HOUR" \
--data "dow=DAYOFTHEWEEK" \
--data "tz=TIMEZONE" \
--data "events=[{"key":"[CLY]_view","count":1,"dur":DURATION,"segmentation":{"name":"VIEW_NAME"},"timestamp":TIMESTAMP,"hour":HOUR,"dow":DAYOFTHEWEEK}]"
</code></pre>
</div><p class="automated-tab-item-generated-0 automated-tab-item-generated-1 automated-tab-item-generated-2 automated-tab-item-generated-3 automated-tab-item-generated-4 automated-tab-item-generated-5 automated-tab-item-generated-6 automated-tab-item-generated-7 automated-tab-item-generated-8 automated-tab-item-generated-9 automated-tab-item-generated-10 automated-tab-item-generated-11 automated-tab-item-generated-12 automated-tab-item-generated-13">If you want to learn more about the feature integration and settings, have a look at the SDK documentation below:</p><div class="automated-tab-item-generated-0">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037441932#h_01HABTQ437CAD08ESRK6RMJ2FG" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-js"></em>
          </div>
          <p class="card-text">View Tracking</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-1">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037754031#h_01HAVQDM5T4KYTSDG1BQ41WDM1" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-android"></em>
          </div>
          <p class="card-text">View Tracking</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-2">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RPKXBCWY438V198Q6A" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M 15 3 C 8.3845336 3 3 8.3845336 3 15 L 3 35 C 3 41.615466 8.3845336 47 15 47 L 35 47 C 41.615466 47 47 41.615466 47 35 L 47 15 C 47 8.3845336 41.615466 3 35 3 L 15 3 z M 15 5 L 35 5 C 40.534534 5 45 9.465466 45 15 L 45 35 C 45 40.534534 40.534534 45 35 45 L 15 45 C 9.4654664 45 5 40.534534 5 35 L 5 15 C 5 9.4654664 9.4654664 5 15 5 z M 11.615234 18.066406 C 10.912234 18.066406 10.394531 18.567563 10.394531 19.226562 C 10.394531 19.876563 10.912234 20.376953 11.615234 20.376953 C 12.318234 20.376953 12.837891 19.876562 12.837891 19.226562 C 12.837891 18.567562 12.318234 18.066406 11.615234 18.066406 z M 22.037109 18.636719 C 18.398109 18.636719 16.113281 21.18525 16.113281 25.28125 C 16.113281 29.36825 18.354109 31.933594 22.037109 31.933594 C 25.711109 31.933594 27.943359 29.35925 27.943359 25.28125 C 27.943359 21.19425 25.693109 18.637719 22.037109 18.636719 z M 34.966797 18.636719 C 32.198797 18.636719 30.351562 20.139437 30.351562 22.398438 C 30.351562 24.261437 31.397406 25.37025 33.691406 25.90625 L 35.326172 26.302734 C 37.005172 26.697734 37.744141 27.277141 37.744141 28.244141 C 37.744141 29.369141 36.583953 30.185547 35.001953 30.185547 C 33.306858 30.185547 32.128927 29.421639 31.960938 28.21875 L 30.007812 28.21875 C 30.148813 30.48675 32.037609 31.935547 34.849609 31.935547 C 37.855609 31.935547 39.736328 30.416234 39.736328 27.990234 C 39.736328 26.083234 38.6645 25.027875 36.0625 24.421875 L 34.666016 24.078125 C 33.014016 23.691125 32.345703 23.172578 32.345703 22.267578 C 32.345703 21.124578 33.383453 20.378906 34.939453 20.378906 C 36.416453 20.378906 37.434141 21.106391 37.619141 22.275391 L 39.535156 22.275391 C 39.421156 20.139391 37.541797 18.636719 34.966797 18.636719 z M 22.037109 20.472656 C 24.446109 20.472656 25.931641 22.33725 25.931641 25.28125 C 25.931641 28.20725 24.445109 30.097656 22.037109 30.097656 C 19.603109 30.097656 18.126953 28.20825 18.126953 25.28125 C 18.126953 22.33725 19.646109 20.473656 22.037109 20.472656 z M 10.675781 22.056641 L 10.675781 31.626953 L 12.556641 31.626953 L 12.556641 22.056641 L 10.675781 22.056641 z"></path></svg>
          </div>
          <p class="card-text">View Tracking</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-3">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNEB83HQKFY4Y5HEHYFN" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-swift"></em>
          </div>
          <p class="card-text">View Tracking</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-4">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037442892#h_01HABTSEDGBS3Z9EX21HVYSCVS" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-node-js"></em>
          </div>
          <p class="card-text">View Tracking</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-5">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ6R8N0G7CAPDJ60AN0" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M 27 3 A 1.0001 1.0001 0 0 0 26.292969 3.2929688 L 5.2929688 24.292969 A 1.0001 1.0001 0 0 0 5.2929688 25.707031 L 11.292969 31.707031 A 1.0001 1.0001 0 0 0 12.707031 31.707031 L 39.707031 4.7070312 A 1.0001 1.0001 0 0 0 39 3 L 27 3 z M 27.414062 5 L 36.585938 5 L 12 29.585938 L 7.4140625 25 L 27.414062 5 z M 28 22 A 1.0001 1.0001 0 0 0 27.292969 22.292969 L 15.292969 34.292969 A 1.0001 1.0001 0 0 0 15.292969 35.707031 L 21.292969 41.707031 L 27.292969 47.707031 A 1.0001 1.0001 0 0 0 28 48 L 40 48 A 1.0001 1.0001 0 0 0 40.707031 46.292969 L 29.414062 35 L 40.707031 23.707031 A 1.0001 1.0001 0 0 0 40 22 L 28 22 z M 28.414062 24 L 37.585938 24 L 22 39.585938 L 17.414062 35 L 28.414062 24 z M 28 36.414062 L 37.585938 46 L 28.414062 46 L 23.414062 41 L 28 36.414062 z"></path></svg>
          </div>
          <p class="card-text">View Tracking</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-6">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037813231#h_01HAVQNJQR7VTSADNK0KZGAE8H" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-react"></em>
          </div>
          <p class="card-text">View Tracking</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-7">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037754691#h_01HABTXQF9CRMPFGV4SVBTDZ7A" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-windows"></em>
          </div>
          <p class="card-text">View Tracking</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-8">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037813851#h_01HABTZ315E40XEHJHRMQMW0J6" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-unity"></em>
          </div>
          <p class="card-text">View Tracking</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-9">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037813891#h_01HD1EJB1JHW9PJSSQDX0YC0TC" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-java"></em>
          </div>
          <p class="card-text">View Tracking</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-10">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/4416163384857#h_01HABV267VGCPY51JCE4K88RWX" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M 25 2 C 24.285156 2 23.574219 2.179688 22.933594 2.539063 L 6.089844 12.003906 C 4.808594 12.726563 4 14.074219 4 15.535156 L 4 34.464844 C 4 35.929688 4.808594 37.277344 6.089844 38 L 22.933594 47.460938 C 24.214844 48.183594 25.785156 48.183594 27.066406 47.460938 L 43.910156 38 C 45.195313 37.277344 46 35.925781 46 34.464844 L 46 15.535156 C 46 14.074219 45.191406 12.726563 43.910156 12.003906 L 27.066406 2.539063 C 26.425781 2.179688 25.714844 2 25 2 Z M 25 4 C 25.375 4 25.753906 4.09375 26.089844 4.28125 L 42.933594 13.746094 C 43.601563 14.125 44 14.804688 44 15.535156 L 44 24 L 42 24 L 42 22 L 40 22 L 40 24 L 38 24 L 38 26 L 40 26 L 40 28 L 42 28 L 42 26 L 44 26 L 44 34.464844 C 44 35.195313 43.601563 35.875 42.929688 36.253906 L 26.089844 45.71875 C 25.417969 46.09375 24.582031 46.09375 23.910156 45.71875 L 7.070313 36.253906 C 6.398438 35.875 6 35.199219 6 34.464844 L 6 15.535156 C 6 14.804688 6.398438 14.125 7.070313 13.746094 L 23.910156 4.28125 C 24.246094 4.09375 24.625 4 25 4 Z M 25 12 C 17.839844 12 12 17.839844 12 25 C 12 32.160156 17.839844 38 25 38 C 29.089844 38 32.886719 36.09375 35.339844 32.863281 L 36.023438 31.960938 L 29.96875 28.453125 L 29.421875 29.046875 C 28.292969 30.28125 26.691406 31 25 31 C 21.683594 31 19 28.316406 19 25 C 19 21.683594 21.683594 19 25 19 C 26.691406 19 28.292969 19.71875 29.421875 20.953125 L 29.96875 21.546875 L 36.023438 18.039063 L 35.339844 17.136719 C 32.886719 13.90625 29.089844 12 25 12 Z M 33 22 L 33 24 L 31 24 L 31 26 L 33 26 L 33 28 L 35 28 L 35 26 L 37 26 L 37 24 L 35 24 L 35 22 Z"></path></svg>
          </div>
          <p class="card-text">View Tracking</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-11">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/26404933988121#h_01HHNRWK1D3WCXZW2H3WQKGX42" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 48 48" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M44.945,21.453L26.547,3.055c-1.404-1.404-3.689-1.404-5.094,0L3.055,21.453 c-1.404,1.404-1.404,3.689,0,5.094l18.398,18.398c0.702,0.702,1.625,1.053,2.547,1.053s1.845-0.351,2.547-1.053l18.398-18.398 C46.349,25.143,46.349,22.857,44.945,21.453z M24,29l-5-5l5-5l5,5L24,29z"></path></svg>
          </div>
          <p class="card-text">View Tracking</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-12">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/25623697635356#h_01H930GAQ6R8N0G7CAPDJ60AN0" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 512 512" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M378.6 78.9c-2.8-.1-5.6-.2-8.5-.2l-264.1 0 143.2-72c7.4-4.4 18.8-6.7 30.4-6.7 13.5 0 29.4 9.2 37 16.8l62 62 0 .1zM107.3 96.5l262.8 0c16 0 25.4 1.4 35.4 9.3l106.5 106.4 0 208.8-79.3 .7-325.4-325.2zM96.5 373l0-262.2 323.8 323.8 .7 77.4-212.2 0-98.1-98.2C99.4 402.5 96.5 398.5 96.5 373zM78.7 105.3l0 267.7c0 3.3 .1 6.3 .2 9.1l-62-62C6.5 309.3 0 294.3 0 279.6 0 272.8 3.9 262.1 6.7 256l72-150.7z"></path></svg>
          </div>
          <p class="card-text">View Tracking</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-13">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/27089854037276#h_01HND_VIEWS" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 129.17021 129.38348" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" fill-rule="evenodd" d="M 27.970238,0 H 101.199972 A 27.970238,27.970238 0 0 1 129.17021,27.970238 V 101.413242 A 27.970238,27.970238 0 0 1 101.199972,129.38348 H 27.970238 A 27.970238,27.970238 0 0 1 0,101.413242 V 27.970238 A 27.970238,27.970238 0 0 1 27.970238,0 Z M 31.65583,29.59777 h 5.66207 v 11.60196 h 12.62432 v -11.60196 h 5.66207 v 29.04547 h -5.66207 v -12.25103 h -12.62432 v 12.25103 h -5.66207 z M 70.87079,29.59777 h 5.57819 l 9.18513,15.37462 h 0.33553 l 9.18514,-15.37462 h 5.62013 v 29.04547 h -5.62013 v -14.31991 l 0.33553,-4.86795 h -0.33553 l -7.63331,13.02178 h -3.39724 l -7.67525,-13.02178 h -0.33553 l 0.33553,4.86795 v 14.31991 h -5.57819 z M 86.24355,100.37847 q -1.97246,0 -3.77339,-0.52736 -1.80094,-0.52736 -3.30171,-1.58209 -1.50077,-1.05472 -2.61565,-2.55567 -1.11485,-1.54152 -1.75804,-3.56984 l 5.44566,-2.02831 q 0.60032,2.19058 2.1011,3.65097 1.50077,1.41982 3.94489,1.41982 0.90047,0 1.71518,-0.20284 0.85759,-0.24339 1.50077,-0.64906 0.68608,-0.44623 1.072,-1.09529 0.3859,-0.64906 0.3859,-1.50095 0,-0.81133 -0.30015,-1.46039 -0.30015,-0.64906 -1.02911,-1.21699 -0.68606,-0.56792 -1.84381,-1.09529 -1.11485,-0.52736 -2.78716,-1.09529 l -1.88667,-0.64906 q -1.24352,-0.40566 -2.5299,-1.09529 -1.24349,-0.68962 -2.2726,-1.66321 -1.0291,-0.9736 -1.71517,-2.27172 -0.6432,-1.33869 -0.6432,-3.0019 0,-1.70379 0.68608,-3.16418 0.72894,-1.50095 2.01532,-2.59624 1.32928,-1.13585 3.13019,-1.74435 1.84382,-0.64906 4.07354,-0.64906 2.31549,0 3.98778,0.60849 1.71518,0.56793 2.87292,1.50096 1.20062,0.89246 1.92957,1.98775 0.72895,1.09529 1.07198,2.06888 l -5.10264,2.02831 q -0.42879,-1.21699 -1.58653,-2.19058 -1.11487,-0.97359 -3.08732,-0.97359 -1.8867,0 -3.13019,0.85189 -1.2435,0.81133 -1.2435,2.15002 0,1.29812 1.20063,2.23114 1.20062,0.89246 3.81627,1.74435 l 1.92956,0.6085 q 1.84381,0.60849 3.34459,1.41982 1.54365,0.77076 2.61564,1.86605 1.11486,1.09529 1.67228,2.51511 0.60032,1.37925 0.60032,3.20474 0,2.27171 -0.98622,3.93493 -0.94335,1.62265 -2.44413,2.67737 -1.50078,1.05473 -3.38746,1.58209 -1.88671,0.52736 -3.68762,0.52736 z M 43.64597,100.37847 q -3.16459,0 -5.89404,-1.17642 -2.68989,-1.17642 -4.66775,-3.20474 -1.97788,-2.06888 -3.12503,-4.82739 -1.10761,-2.79907 -1.10761,-5.96324 0,-3.16418 1.10761,-5.92268 1.14715,-2.79908 3.12503,-4.82739 1.97786,-2.06888 4.66775,-3.24531 2.72945,-1.17642 5.89404,-1.17642 3.16457,0 5.85447,1.17642 2.72946,1.17643 4.70732,3.24531 1.97787,2.02831 3.08547,4.82739 1.14716,2.7585 1.14716,5.92268 0,3.16417 -1.14716,5.96324 -1.1076,2.75851 -3.08547,4.82739 -1.97786,2.02832 -4.70732,3.20474 -2.6899,1.17642 -5.85447,1.17642 z m 0,-5.19248 q 1.97786,0 3.67883,-0.7302 1.74051,-0.73019 3.00634,-2.02831 1.3054,-1.29812 2.01743,-3.12361 0.75158,-1.86605 0.75158,-4.09719 0,-2.23115 -0.75158,-4.05663 -0.71203,-1.86605 -2.01743,-3.16418 -1.26583,-1.29812 -3.00634,-2.02831 -1.70097,-0.73019 -3.67883,-0.73019 -1.97787,0 -3.71839,0.73019 -1.70096,0.73019 -3.00635,2.02831 -1.26583,1.29813 -2.01742,3.16418 -0.71204,1.82548 -0.71204,4.05663 0,2.23114 0.71204,4.09719 0.75159,1.82549 2.01742,3.12361 1.30539,1.29812 3.00635,2.02831 1.74052,0.7302 3.71839,0.7302 z M 32.86755,103.12624 h 21.247927 v 4.9444861 h -21.247927 z"></path></svg>
          </div>
          <p class="card-text">View Tracking</p>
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