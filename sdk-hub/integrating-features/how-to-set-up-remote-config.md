---
title: "How to Set Up Remote Config"
id: 25595667211164
url: https://support.countly.com/hc/en-us/articles/25595667211164-How-to-Set-Up-Remote-Config
section: "Integrating Features"
edited_at: 2026-11-12T08:19:00Z
---

<p>Remote Config enables dynamic modification of application behavior and appearance without releasing app updates. By fetching key-value parameters from the Countly server, applications can deliver personalized user experiences, run A/B experiments, and roll out features safely and all managed from the Countly dashboard.</p><div class="callout callout--info"><p>The Remote Config and A/B Testing features are available in <a href="https://count.ly/enterprise-edition" target="_blank" rel="noopener noreferrer">Countly Enterprise</a> and as an add-on in <a href="https://countly.com/flex" target="_blank" rel="noopener noreferrer">Flex</a>.</p></div><h2 id="h_01KHQXTKC7ARFNGFQJWYRGRAMC">What is Remote Config?</h2><p>Remote Config is a server-driven key-value system that allows teams to control application behavior without code deployments. Parameters defined on the Countly dashboard are fetched by client SDKs at runtime and applied locally.</p><p>There are three fundamental principles to understand:</p><ul>
<li data-list-item-id="ed6d84dfa5710bc4e24523f1ec1b9b640">
<strong>Parameter</strong>, a named key-value pair (e.g., button_color = "#FF5733") that the app reads at runtime to control behavior or appearance.</li>
<li data-list-item-id="e7389bd8e57a6b8586b175ded0e8ea93e">
<strong>Condition</strong>, a rule set (based on Cohorts, Events, or User Properties) that assigns different parameter values to different user segments.</li>
<li data-list-item-id="e802203e1463da522f7c33a8739844d24">
<strong>Default Value</strong>, the baseline value served when no condition matches a given user.</li>
</ul><p>You can reach out more detailed information from guide below.</p><div class="card-grid">
  <a href="https://support.countly.com/hc/en-us/articles/9895605514009" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-solid fa-wrench"></em></div>
      <p class="card-text">Remote Config</p>
    </div>
  </a>
</div><h2 id="h_01KHQXKSVR81KAF0ZB3ZA1MRBD">SDK Integration</h2><p>Make sure the SDK and SDK version you will use supports Remote Config feature. To configure the SDKs in the simplest manner, you can follow the quick access guide below to start up your Remote Config journey in the SDKs.</p><div class="card-grid">
  <a href="https://support.countly.com/hc/en-us/articles/21729667311388" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-solid fa-gear"></em></div>
      <p class="card-text">Integrating Remote Config</p>
    </div>
  </a>
</div><p>The role of the SDK integration is to <strong>fetch</strong> the Remote Config parameters (like <code>button_color</code>: blue). SDKs only fetches these values for you. Your app has the responsibility to use it for the desired effect.</p><p>You can overview documentation below to learn remote config communication between SDKs and the Server:</p><div class="card-grid">
  <a href="https://support.countly.com/hc/en-us/articles/21551709869980#h_01K01WFN9YPBFNEMF823D0SY7B" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-solid fa-arrow-right-arrow-left"></em></div>
      <p class="card-text">Remote Config Communication</p>
    </div>
  </a>
</div><p>For the full Remote Config reference, check the SDK documentation of your platform:</p><div class="card-grid three-cols">
  <a href="https://support.countly.com/hc/en-us/articles/360037754031#h_01HAVQDM5VZMRFC551YX1JQSZR" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-brands fa-android"></em></div>
      <p class="card-text">Android</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNF9GJSBX58RD2PBEJ40" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-brands fa-swift"></em></div>
      <p class="card-text">Swift</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RRBKC5DT7Z5HYY70KQ" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
            <path fill="currentColor" d="M 15 3 C 8.3845336 3 3 8.3845336 3 15 L 3 35 C 3 41.615466 8.3845336 47 15 47 L 35 47 C 41.615466 47 47 41.615466 47 35 L 47 15 C 47 8.3845336 41.615466 3 35 3 L 15 3 z M 15 5 L 35 5 C 40.534534 5 45 9.465466 45 15 L 45 35 C 45 40.534534 40.534534 45 35 45 L 15 45 C 9.4654664 45 5 40.534534 5 35 L 5 15 C 5 9.4654664 9.4654664 5 15 5 z M 11.615234 18.066406 C 10.912234 18.066406 10.394531 18.567563 10.394531 19.226562 C 10.394531 19.876563 10.912234 20.376953 11.615234 20.376953 C 12.318234 20.376953 12.837891 19.876562 12.837891 19.226562 C 12.837891 18.567562 12.318234 18.066406 11.615234 18.066406 z M 22.037109 18.636719 C 18.398109 18.636719 16.113281 21.18525 16.113281 25.28125 C 16.113281 29.36825 18.354109 31.933594 22.037109 31.933594 C 25.711109 31.933594 27.943359 29.35925 27.943359 25.28125 C 27.943359 21.19425 25.693109 18.637719 22.037109 18.636719 z M 34.966797 18.636719 C 32.198797 18.636719 30.351562 20.139437 30.351562 22.398438 C 30.351562 24.261437 31.397406 25.37025 33.691406 25.90625 L 35.326172 26.302734 C 37.005172 26.697734 37.744141 27.277141 37.744141 28.244141 C 37.744141 29.369141 36.583953 30.185547 35.001953 30.185547 C 33.306858 30.185547 32.128927 29.421639 31.960938 28.21875 L 30.007812 28.21875 C 30.148813 30.48675 32.037609 31.935547 34.849609 31.935547 C 37.855609 31.935547 39.736328 30.416234 39.736328 27.990234 C 39.736328 26.083234 38.6645 25.027875 36.0625 24.421875 L 34.666016 24.078125 C 33.014016 23.691125 32.345703 23.172578 32.345703 22.267578 C 32.345703 21.124578 33.383453 20.378906 34.939453 20.378906 C 36.416453 20.378906 37.434141 21.106391 37.619141 22.275391 L 39.535156 22.275391 C 39.421156 20.139391 37.541797 18.636719 34.966797 18.636719 z M 22.037109 20.472656 C 24.446109 20.472656 25.931641 22.33725 25.931641 25.28125 C 25.931641 28.20725 24.445109 30.097656 22.037109 30.097656 C 19.603109 30.097656 18.126953 28.20825 18.126953 25.28125 C 18.126953 22.33725 19.646109 20.473656 22.037109 20.472656 z M 10.675781 22.056641 L 10.675781 31.626953 L 12.556641 31.626953 L 12.556641 22.056641 L 10.675781 22.056641 z"></path></svg></div>
      <p class="card-text">iOS</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/360037441932#h_01HABTQ438YJDHDMKPS8X3YK99" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-brands fa-js"></em></div>
      <p class="card-text">Web</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ6GWEATBC0DAVDHW7R" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
            <path fill="currentColor" d="M 27 3 A 1.0001 1.0001 0 0 0 26.292969 3.2929688 L 5.2929688 24.292969 A 1.0001 1.0001 0 0 0 5.2929688 25.707031 L 11.292969 31.707031 A 1.0001 1.0001 0 0 0 12.707031 31.707031 L 39.707031 4.7070312 A 1.0001 1.0001 0 0 0 39 3 L 27 3 z M 27.414062 5 L 36.585938 5 L 12 29.585938 L 7.4140625 25 L 27.414062 5 z M 28 22 A 1.0001 1.0001 0 0 0 27.292969 22.292969 L 15.292969 34.292969 A 1.0001 1.0001 0 0 0 15.292969 35.707031 L 21.292969 41.707031 L 27.292969 47.707031 A 1.0001 1.0001 0 0 0 28 48 L 40 48 A 1.0001 1.0001 0 0 0 40.707031 46.292969 L 29.414062 35 L 40.707031 23.707031 A 1.0001 1.0001 0 0 0 40 22 L 28 22 z M 28.414062 24 L 37.585938 24 L 22 39.585938 L 17.414062 35 L 28.414062 24 z M 28 36.414062 L 37.585938 46 L 28.414062 46 L 23.414062 41 L 28 36.414062 z"></path></svg></div>
      <p class="card-text">Flutter</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/360037813231#h_01HAVQNJQSE9AD9KM7WS7R68J8" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-brands fa-react"></em></div>
      <p class="card-text">React Native</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/360037442892#h_01HABTSEDG6E0VY2C0FHBGVMGV" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-brands fa-node-js"></em></div>
      <p class="card-text">Node</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/27089854037276#h_01HND_REMOTECONFIG" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 129.17021 129.38348" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
            <path fill="currentColor" fill-rule="evenodd" d="M 27.970238,0 H 101.199972 A 27.970238,27.970238 0 0 1 129.17021,27.970238 V 101.413242 A 27.970238,27.970238 0 0 1 101.199972,129.38348 H 27.970238 A 27.970238,27.970238 0 0 1 0,101.413242 V 27.970238 A 27.970238,27.970238 0 0 1 27.970238,0 Z M 31.65583,29.59777 h 5.66207 v 11.60196 h 12.62432 v -11.60196 h 5.66207 v 29.04547 h -5.66207 v -12.25103 h -12.62432 v 12.25103 h -5.66207 z M 70.87079,29.59777 h 5.57819 l 9.18513,15.37462 h 0.33553 l 9.18514,-15.37462 h 5.62013 v 29.04547 h -5.62013 v -14.31991 l 0.33553,-4.86795 h -0.33553 l -7.63331,13.02178 h -3.39724 l -7.67525,-13.02178 h -0.33553 l 0.33553,4.86795 v 14.31991 h -5.57819 z M 86.24355,100.37847 q -1.97246,0 -3.77339,-0.52736 -1.80094,-0.52736 -3.30171,-1.58209 -1.50077,-1.05472 -2.61565,-2.55567 -1.11485,-1.54152 -1.75804,-3.56984 l 5.44566,-2.02831 q 0.60032,2.19058 2.1011,3.65097 1.50077,1.41982 3.94489,1.41982 0.90047,0 1.71518,-0.20284 0.85759,-0.24339 1.50077,-0.64906 0.68608,-0.44623 1.072,-1.09529 0.3859,-0.64906 0.3859,-1.50095 0,-0.81133 -0.30015,-1.46039 -0.30015,-0.64906 -1.02911,-1.21699 -0.68606,-0.56792 -1.84381,-1.09529 -1.11485,-0.52736 -2.78716,-1.09529 l -1.88667,-0.64906 q -1.24352,-0.40566 -2.5299,-1.09529 -1.24349,-0.68962 -2.2726,-1.66321 -1.0291,-0.9736 -1.71517,-2.27172 -0.6432,-1.33869 -0.6432,-3.0019 0,-1.70379 0.68608,-3.16418 0.72894,-1.50095 2.01532,-2.59624 1.32928,-1.13585 3.13019,-1.74435 1.84382,-0.64906 4.07354,-0.64906 2.31549,0 3.98778,0.60849 1.71518,0.56793 2.87292,1.50096 1.20062,0.89246 1.92957,1.98775 0.72895,1.09529 1.07198,2.06888 l -5.10264,2.02831 q -0.42879,-1.21699 -1.58653,-2.19058 -1.11487,-0.97359 -3.08732,-0.97359 -1.8867,0 -3.13019,0.85189 -1.2435,0.81133 -1.2435,2.15002 0,1.29812 1.20063,2.23114 1.20062,0.89246 3.81627,1.74435 l 1.92956,0.6085 q 1.84381,0.60849 3.34459,1.41982 1.54365,0.77076 2.61564,1.86605 1.11486,1.09529 1.67228,2.51511 0.60032,1.37925 0.60032,3.20474 0,2.27171 -0.98622,3.93493 -0.94335,1.62265 -2.44413,2.67737 -1.50078,1.05473 -3.38746,1.58209 -1.88671,0.52736 -3.68762,0.52736 z M 43.64597,100.37847 q -3.16459,0 -5.89404,-1.17642 -2.68989,-1.17642 -4.66775,-3.20474 -1.97788,-2.06888 -3.12503,-4.82739 -1.10761,-2.79907 -1.10761,-5.96324 0,-3.16418 1.10761,-5.92268 1.14715,-2.79908 3.12503,-4.82739 1.97786,-2.06888 4.66775,-3.24531 2.72945,-1.17642 5.89404,-1.17642 3.16457,0 5.85447,1.17642 2.72946,1.17643 4.70732,3.24531 1.97787,2.02831 3.08547,4.82739 1.14716,2.7585 1.14716,5.92268 0,3.16417 -1.14716,5.96324 -1.1076,2.75851 -3.08547,4.82739 -1.97786,2.02832 -4.70732,3.20474 -2.6899,1.17642 -5.85447,1.17642 z m 0,-5.19248 q 1.97786,0 3.67883,-0.7302 1.74051,-0.73019 3.00634,-2.02831 1.3054,-1.29812 2.01743,-3.12361 0.75158,-1.86605 0.75158,-4.09719 0,-2.23115 -0.75158,-4.05663 -0.71203,-1.86605 -2.01743,-3.16418 -1.26583,-1.29812 -3.00634,-2.02831 -1.70097,-0.73019 -3.67883,-0.73019 -1.97787,0 -3.71839,0.73019 -1.70096,0.73019 -3.00635,2.02831 -1.26583,1.29813 -2.01742,3.16418 -0.71204,1.82548 -0.71204,4.05663 0,2.23114 0.71204,4.09719 0.75159,1.82549 2.01742,3.12361 1.30539,1.29812 3.00635,2.02831 1.74052,0.7302 3.71839,0.7302 z M 32.86755,103.12624 h 21.247927 v 4.9444861 h -21.247927 z"></path></svg></div>
      <p class="card-text">HarmonyOS</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/360037813851#remote-config" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-brands fa-unity"></em></div>
      <p class="card-text">Unity</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/360037813891#h_01HE5J5B7V6DSCZWS0KMDV63WY" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-brands fa-java"></em></div>
      <p class="card-text">Java</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/4416163384857#h_01HABV267VNJC6W50CSMZAGN5S" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
            <path fill="currentColor" d="M 25 2 C 24.285156 2 23.574219 2.179688 22.933594 2.539063 L 6.089844 12.003906 C 4.808594 12.726563 4 14.074219 4 15.535156 L 4 34.464844 C 4 35.929688 4.808594 37.277344 6.089844 38 L 22.933594 47.460938 C 24.214844 48.183594 25.785156 48.183594 27.066406 47.460938 L 43.910156 38 C 45.195313 37.277344 46 35.925781 46 34.464844 L 46 15.535156 C 46 14.074219 45.191406 12.726563 43.910156 12.003906 L 27.066406 2.539063 C 26.425781 2.179688 25.714844 2 25 2 Z M 25 4 C 25.375 4 25.753906 4.09375 26.089844 4.28125 L 42.933594 13.746094 C 43.601563 14.125 44 14.804688 44 15.535156 L 44 24 L 42 24 L 42 22 L 40 22 L 40 24 L 38 24 L 38 26 L 40 26 L 40 28 L 42 28 L 42 26 L 44 26 L 44 34.464844 C 44 35.195313 43.601563 35.875 42.929688 36.253906 L 26.089844 45.71875 C 25.417969 46.09375 24.582031 46.09375 23.910156 45.71875 L 7.070313 36.253906 C 6.398438 35.875 6 35.199219 6 34.464844 L 6 15.535156 C 6 14.804688 6.398438 14.125 7.070313 13.746094 L 23.910156 4.28125 C 24.246094 4.09375 24.625 4 25 4 Z M 25 12 C 17.839844 12 12 17.839844 12 25 C 12 32.160156 17.839844 38 25 38 C 29.089844 38 32.886719 36.09375 35.339844 32.863281 L 36.023438 31.960938 L 29.96875 28.453125 L 29.421875 29.046875 C 28.292969 30.28125 26.691406 31 25 31 C 21.683594 31 19 28.316406 19 25 C 19 21.683594 21.683594 19 25 19 C 26.691406 19 28.292969 19.71875 29.421875 20.953125 L 29.96875 21.546875 L 36.023438 18.039063 L 35.339844 17.136719 C 32.886719 13.90625 29.089844 12 25 12 Z M 33 22 L 33 24 L 31 24 L 31 26 L 33 26 L 33 28 L 35 28 L 35 26 L 37 26 L 37 24 L 35 24 L 35 22 Z"></path></svg></div>
      <p class="card-text">C++</p>
    </div>
  </a>
</div><h2 id="h_01KHR06Y2EDT0J8AMQKR8BJS0X">Use Cases</h2><h3 id="h_01KHR24A4VDXRV1F4D5ZYTR408">Feature Flags</h3><p>New features can be shipped rapidly. However, issues may arise after launch, or certain features may need to be discontinued or rolled back. Gating features behind flags mitigates these risks significantly. A flagged feature can be enabled or disabled instantly from the dashboard, no hotfix required, no waiting for store review approval.</p><p><strong>Dashbord Setup:</strong><br>Parameter: <code>chat_enabled</code> - default value: <code>true</code><br>If issues arise, flip the value to <code>false</code></p><p><strong>SDK Setup</strong></p><pre class="wysiwyg-code-block"><code class="language-plaintext">value = RemoteConfig.getValue("chat_enabled")
chatEnabled = (value is not null) ? value : false

IF chatEnabled THEN
    showChatFeature()
ELSE
    hideChatFeature()
END IF</code></pre><figure class="wysiwyg-image"><img style="aspect-ratio: 2076/1251;" src="https://support.countly.com/hc/article_attachments/25648094716316" width="2076" height="1251"></figure><h3 id="h_01KHR24A4VTFP30F2N82MCJ7HY">UI/UX Personalization</h3><p>Not every user should see the same interface. A retail app might want to show different homepage banners based on user region; promotional hero image for US users, a GDPR-friendly minimal banner for European users, and a neutral fallback for everyone else. Remote Config conditions based on user properties like locale make this straightforward, with no code changes needed to add or swap variants.</p><p><strong>Dashbord Setup:</strong><br>Parameter: <code>homepage_banner</code><br>Condition A (User Property: locale contains en_US):</p><pre class="language-json">{ "type": "hero_banner", "image_url": "https://cdn.example.com/us_hero.jpg" }</pre><p>Condition B (User Property: locale contains de_DE, fr_FR, …):</p><pre class="language-json">{ "type": "compact_banner", "image_url": "https://cdn.example.com/eu_compact.jpg" } </pre><p>Default:</p><pre class="language-json">{ "type": "default_banner", "image_url": "https://cdn.example.com/default.jpg" }</pre><p><strong>SDK Setup</strong></p><pre class="wysiwyg-code-block"><code class="language-plaintext">value = RemoteConfig.getValue("homepage_banner")
IF value is not null AND value is Object THEN
    imageUrl = value["image_url"] OR DEFAULT_BANNER_URL
    type     = value["type"] OR "default_banner"
    renderBanner(imageUrl, type)
END IF</code></pre><figure class="wysiwyg-image"><img style="aspect-ratio: 1501/1663;" src="https://support.countly.com/hc/article_attachments/25648076410268" width="1501" height="1663"></figure><h3 id="h_01KHR24A4V39X19K0WPA4KWNS7">Gradual Rollouts</h3><p>Rolling out a new feature to every user at once is risky. Gradual rollouts let you expose a change to a small percentage of users first, monitor crash rates and engagement metrics, then widen the audience in stages. If something goes wrong, only a fraction of users are affected and you can roll back instantly.</p><p><strong>Dashboard Setup:</strong><br>Parameter: <code>new_map_view</code> - default value: <code>false</code><br>Condition: Random Percentile 0–10% - value: <code>true</code><br>Increase the percentile range over time as confidence grows (0–50%, then remove the condition entirely for 100%).</p><p><strong>SDK Setup</strong></p><pre class="wysiwyg-code-block"><code class="language-plaintext">value = RemoteConfig.getValue("new_map_view")
useNewMap = (value is not null) ? value : false

IF useNewMap THEN
    initNewMapView()
ELSE
    initLegacyMapView()
END IF</code></pre><figure class="wysiwyg-image"><img style="aspect-ratio: 1706/1195;" src="https://support.countly.com/hc/article_attachments/25648094718364" width="1706" height="1195"></figure><h3 id="h_01KHR24A4V6RCPA82NB03531YJ">Environment-Based Configuration</h3><p>Cross-platform applications often need different behavior depending on the device or environment. Mobile clients on cellular networks may need longer timeouts, while beta builds benefit from verbose logging. Remote Config lets you tailor these values per platform without maintaining separate builds.</p><p><strong>Dashboard Setup:</strong><br>Parameter: <code>api_timeout_ms</code> - default value: <code>5000</code><br>Condition (User Property: <code>_os</code> = Android OR iOS): <code>10000</code><br>Parameter: <code>log_level</code> - default value: <code>"error"</code><br>Condition (User Property: <code>_os</code> = Android OR iOS): <code>"debug"</code></p><p><strong>SDK Setup</strong></p><pre class="wysiwyg-code-block"><code class="language-plaintext">timeout  = RemoteConfig.getValue("api_timeout_ms") OR 5000
logLevel = RemoteConfig.getValue("log_level") OR "error"

HttpClient.setConnectTimeout(timeout)
Logger.setLevel(logLevel)</code></pre><figure class="wysiwyg-image"><img style="aspect-ratio: 2090/1271;" src="https://support.countly.com/hc/article_attachments/25648076412828" width="2090" height="1271"></figure><h3 id="h_01KHR24A4VB1AD7CM8H820HDZF">Dynamic Onboarding Flows</h3><p>First impressions matter. Different user segments may respond better to different onboarding experiences. With Remote Config, you can serve tailored onboarding sequences based on cohort membership, so a user who signed up during a marketing campaign sees a flow aligned with that campaign's messaging, while everyone else gets the standard experience. You can see below guide to learn more about cohorts.</p><div class="card-grid">
  <a href="https://support.countly.com/hc/en-us/articles/25324248147740" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-solid fa-users-rectangle"></em></div>
      <p class="card-text">Cohorts Explanied</p>
    </div>
  </a>
</div><p><strong>Dashboard Setup:</strong><br>Parameter: <code>onboarding_variant</code> - default value: <code>"standard"</code><br>Condition (Cohort: <code>jan_campaign_signups</code>): <code>"new_year_goals"</code></p><p><strong>SDK Setup</strong></p><pre class="wysiwyg-code-block"><code class="language-plaintext">variant = RemoteConfig.getValue("onboarding_variant") OR "standard"

SWITCH variant
    CASE "new_year_goals":
        startNewYearOnboarding()
    DEFAULT:
        startStandardOnboarding()
END SWITCH</code></pre><figure class="wysiwyg-image"><img style="aspect-ratio: 1064/708;" src="https://support.countly.com/hc/article_attachments/25648076413084" width="1064" height="708"></figure><h3 id="h_01KHR24A4VY6B9Z92VKP5XTFJ1">Pricing Control</h3><p>Subscription pricing that works in one market may not convert in another. Remote Config lets you serve region-specific introductory prices instantly, without app updates. You can test whether a lower price point improves conversion in markets with lower purchasing power, then adjust in real time based on results.</p><p><strong>Dashboard Setup:</strong><br>Parameter: <code>intro_price</code> - default value:</p><pre class="language-json">{ "amount": 9.99, "currency": "USD", "label": "Start your free trial" }</pre><p>Condition (User Property: <code>country_code</code> in IN, BR, ID):</p><pre class="language-json">{ "amount": 2.99, "currency": "USD", "label": "Special introductory offer" }</pre><p><strong>SDK Setup</strong></p><pre class="wysiwyg-code-block"><code class="language-plaintext">pricing = RemoteConfig.getValue("intro_price") OR DEFAULT_PRICING

amount = pricing["amount"] OR 9.99
label  = pricing["label"] OR "Start your free trial"

renderPricingCard(amount, label)</code></pre><figure class="wysiwyg-image"><img style="aspect-ratio: 1550/1562;" src="https://support.countly.com/hc/article_attachments/25648076415516" width="1550" height="1562"></figure><h3 id="h_01KHXEJ7Q9SHEZNSC5P9151HBJ">Maintenance Mode</h3><p>When your backend needs scheduled maintenance, you can show users a friendly maintenance screen instead of letting them hit errors. By flipping a single Remote Config parameter, every running app instance picks up the change and displays a maintenance message with an estimated return time — no client update required.</p><p><strong>Dashboard Setup:</strong><br>Parameter: <code>maintenance_mode</code> - default value:</p><pre class="language-json">{ "active": false, "message": "", "eta": "" }</pre><p>During maintenance, update to:</p><pre class="language-json">{ "active": true, "message": "We're upgrading our systems.", "eta": "2026-02-19T06:00:00Z" }</pre><p><strong>SDK Setup</strong></p><pre class="wysiwyg-code-block"><code class="language-plaintext">RemoteConfig.downloadAllKeys()

maint = RemoteConfig.getValue("maintenance_mode")
IF maint is not null AND maint["active"] == true THEN
    showMaintenanceScreen(maint["message"], maint["eta"])
    RETURN
END IF

proceedToMainApp()</code></pre><figure class="wysiwyg-image"><img style="aspect-ratio: 2113/1274;" src="https://support.countly.com/hc/article_attachments/25648076417820" width="2113" height="1274"></figure>