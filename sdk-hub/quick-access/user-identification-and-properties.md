---
title: "User Identification and Properties"
id: 21655170200220
url: https://support.countly.com/hc/en-us/articles/21655170200220-User-Identification-and-Properties
section: "Quick Access"
edited_at: 2026-11-11T09:32:47Z
---

<div class="callout callout--info"><p>This integration guide includes selected snippets from the SDK spec documentation. For more detail, always check the spec documentation of your specific SDK.</p></div><p>SDKs' default behavior is to track the device it is running on (with a unique device ID), where each user you see in your dashboard indicates a device (like browser or a phone.) However if you are able identify the person using that device you can let the SDK know and this way migrate from device tracking to user tracking.</p><p>Do not forget to check our User Tracking strategy guide:</p><div class="card-grid">
    <a href="https://support.countly.com/hc/en-us/articles/900002449486" class="card-link" target="_blank" rel="noopener noreferrer">
      <div class="card">
        <div class="card-icon">
          <em class="fa-solid fa-users"></em>
        </div>
        <p class="card-text">Tracking Users in Countly</p>
      </div>
    </a>
  </div><p><span style="font-weight: 400;">You can also provide user information like a username or email address. This will allow you to distinguish users further on "User Profiles".</span></p><div class="callout callout--info"><p>User Profiles is a <a href="https://countly.com/enterprise" target="_blank" rel="noopener noreferrer">Countly Enterprise</a> plugin and built-in <a href="https://countly.com/flex" target="_blank" rel="noopener noreferrer">Flex</a>.</p></div><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Web</span> <span class="tabs-link">Android</span> <span class="tabs-link">iOS</span> <span class="tabs-link">Swift</span> <span class="tabs-link">Node</span> <span class="tabs-link">Flutter</span> <span class="tabs-link">Dart</span> <span class="tabs-link">HarmonyOS</span> <span class="tabs-link">React Native</span> <span class="tabs-link">Windows</span> <span class="tabs-link">Unity</span> <span class="tabs-link">Java</span> <span class="tabs-link">C++</span> <span class="tabs-link">API Call</span>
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
</div><hr><h1 id="h_01K3N880KEHQ5WSPHAZV14DJSX">User Identification</h1><p>To change the device ID provide your unique identifier.</p><div class="automated-tab-item-generated-0"><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre><code class="language-javascript javascript">Countly.q.push(['set_id', "newID"]);</code></pre></div>
<div class="tab is-hidden"><pre><code class="language-javascript javascript">Countly.set_id("newID");</code></pre></div>
</div></div><div class="automated-tab-item-generated-1"><pre><code class="language-java java">Countly.sharedInstance().deviceId().setID("newID");</code></pre></div><div class="automated-tab-item-generated-2"><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre><code class="language-objectivec objectivec">[Countly.sharedInstance setID:@"newID"];</code></pre></div>
<div class="tab is-hidden"><pre><code class="language-swift swift">Countly.sharedInstance().setID("newID")</code></pre></div>
</div></div><div class="automated-tab-item-generated-3"><pre class="wysiwyg-code-block"><code class="language-swift">Countly.shared.deviceID.setID("newID")</code></pre></div><div class="automated-tab-item-generated-4"><pre><code class="language-javascript javascript">Countly.set_id("newID");</code></pre></div><div class="automated-tab-item-generated-5"><pre><code class="language-java java">Countly.instance.deviceId.setID("newID");</code></pre></div><div class="automated-tab-item-generated-6"><pre><code class="language-java java">final sdk = Countly.defaultInstance!;

// change alias for the same user (merge)
await sdk.id.changeWithMerge("newID");

// for a new user (without merge)
await sdk.id.changeWithoutMerge("newAnonymousID");
await sdk.consents.giveConsent();</code></pre></div><div class="automated-tab-item-generated-7"><pre class="language-typescript">await Countly.sharedInstance().deviceId.setID('newID');</pre></div><div class="automated-tab-item-generated-8"><pre><code class="language-javascript javascript">Countly.deviceId.setID("newID");

// or explicitly control merge behavior
Countly.deviceId.changeID("newID", true);
Countly.deviceId.changeID("newAnonymousID", false);</code></pre></div><div class="automated-tab-item-generated-9"><pre><code class="language-csharp csharp">await Countly.Instance.SetId("newID");</code></pre></div><div class="automated-tab-item-generated-10"><pre><code class="language-csharp csharp">Countly.Instance.Device.SetId("newID");</code></pre></div><div class="automated-tab-item-generated-11"><pre><code class="language-java java">Countly.instance().deviceId().setID("newID");</code></pre></div><div class="automated-tab-item-generated-12">
<p>To create a new user you would call:</p>
<pre><code class="language-cpp cpp">cly::Countly::getInstance().setDeviceID("newID", false);</code></pre>
<p>To change the server alias (device ID) of the <strong>same</strong> user you would use:</p>
<pre><code class="language-cpp cpp">cly::Countly::getInstance().setDeviceID("newID", true);</code></pre>
</div><div class="automated-tab-item-generated-13">
<p>Simply providing a device ID in your requests will create a user if they don't exist in your server yet. Whenever you want to change the device ID of an already existing user (basically the alias they have in the server) then you can do it the following way:</p>
<p>PS: This is a <strong>resource intensive</strong> operation for server which we call 'user merging' so use it sparingly.</p>
<pre><code class="language-bash bash">curl --request GET \
  --url 'https://YOUR_SERVER/i?app_key=APP_KEY&amp;device_id=NEW_DEVICE_ID&amp;old_device_id=PREVIOUS_DEVICE_ID' \
  --header 'Accept: application/json' \
  --header 'Content-Type: application/json' \
</code></pre>
<p>You should expect the response to be:</p>
<pre><code class="language-bash bash"># 200
{
  "result": "Success"
}</code></pre>
</div><p class="automated-tab-item-generated-0 automated-tab-item-generated-1 automated-tab-item-generated-2 automated-tab-item-generated-3 automated-tab-item-generated-4 automated-tab-item-generated-5 automated-tab-item-generated-6 automated-tab-item-generated-7 automated-tab-item-generated-8 automated-tab-item-generated-9 automated-tab-item-generated-10 automated-tab-item-generated-11 automated-tab-item-generated-12">If you want to learn more about the feature integration and settings, have a look at the SDK documentation below:</p><div class="automated-tab-item-generated-0">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037441932#h_01HABTQ438A1RWJXN4K84XP16R" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-js"></em>
          </div>
          <p class="card-text">Device ID Management</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-1">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037754031#h_01HAVQDM5TMQ1QR8F433J3B5P3" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-android"></em>
          </div>
          <p class="card-text">Device ID Management</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-2">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RPRWDT82DVYT4ABT9V" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M 15 3 C 8.3845336 3 3 8.3845336 3 15 L 3 35 C 3 41.615466 8.3845336 47 15 47 L 35 47 C 41.615466 47 47 41.615466 47 35 L 47 15 C 47 8.3845336 41.615466 3 35 3 L 15 3 z M 15 5 L 35 5 C 40.534534 5 45 9.465466 45 15 L 45 35 C 45 40.534534 40.534534 45 35 45 L 15 45 C 9.4654664 45 5 40.534534 5 35 L 5 15 C 5 9.4654664 9.4654664 5 15 5 z M 11.615234 18.066406 C 10.912234 18.066406 10.394531 18.567563 10.394531 19.226562 C 10.394531 19.876563 10.912234 20.376953 11.615234 20.376953 C 12.318234 20.376953 12.837891 19.876562 12.837891 19.226562 C 12.837891 18.567562 12.318234 18.066406 11.615234 18.066406 z M 22.037109 18.636719 C 18.398109 18.636719 16.113281 21.18525 16.113281 25.28125 C 16.113281 29.36825 18.354109 31.933594 22.037109 31.933594 C 25.711109 31.933594 27.943359 29.35925 27.943359 25.28125 C 27.943359 21.19425 25.693109 18.637719 22.037109 18.636719 z M 34.966797 18.636719 C 32.198797 18.636719 30.351562 20.139437 30.351562 22.398438 C 30.351562 24.261437 31.397406 25.37025 33.691406 25.90625 L 35.326172 26.302734 C 37.005172 26.697734 37.744141 27.277141 37.744141 28.244141 C 37.744141 29.369141 36.583953 30.185547 35.001953 30.185547 C 33.306858 30.185547 32.128927 29.421639 31.960938 28.21875 L 30.007812 28.21875 C 30.148813 30.48675 32.037609 31.935547 34.849609 31.935547 C 37.855609 31.935547 39.736328 30.416234 39.736328 27.990234 C 39.736328 26.083234 38.6645 25.027875 36.0625 24.421875 L 34.666016 24.078125 C 33.014016 23.691125 32.345703 23.172578 32.345703 22.267578 C 32.345703 21.124578 33.383453 20.378906 34.939453 20.378906 C 36.416453 20.378906 37.434141 21.106391 37.619141 22.275391 L 39.535156 22.275391 C 39.421156 20.139391 37.541797 18.636719 34.966797 18.636719 z M 22.037109 20.472656 C 24.446109 20.472656 25.931641 22.33725 25.931641 25.28125 C 25.931641 28.20725 24.445109 30.097656 22.037109 30.097656 C 19.603109 30.097656 18.126953 28.20825 18.126953 25.28125 C 18.126953 22.33725 19.646109 20.473656 22.037109 20.472656 z M 10.675781 22.056641 L 10.675781 31.626953 L 12.556641 31.626953 L 12.556641 22.056641 L 10.675781 22.056641 z"></path></svg>
          </div>
          <p class="card-text">Device ID Management</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-3">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNEP9BHP68NFNVFZNXS0" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-swift"></em>
          </div>
          <p class="card-text">Device ID Management</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-4">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037442892#h_01HABTSEDGC162BVG9Y5PZY0YE" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-node-js"></em>
          </div>
          <p class="card-text">Device ID Management</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-5">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ65W1S9T2R1K2EQQFJ" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M 27 3 A 1.0001 1.0001 0 0 0 26.292969 3.2929688 L 5.2929688 24.292969 A 1.0001 1.0001 0 0 0 5.2929688 25.707031 L 11.292969 31.707031 A 1.0001 1.0001 0 0 0 12.707031 31.707031 L 39.707031 4.7070312 A 1.0001 1.0001 0 0 0 39 3 L 27 3 z M 27.414062 5 L 36.585938 5 L 12 29.585938 L 7.4140625 25 L 27.414062 5 z M 28 22 A 1.0001 1.0001 0 0 0 27.292969 22.292969 L 15.292969 34.292969 A 1.0001 1.0001 0 0 0 15.292969 35.707031 L 21.292969 41.707031 L 27.292969 47.707031 A 1.0001 1.0001 0 0 0 28 48 L 40 48 A 1.0001 1.0001 0 0 0 40.707031 46.292969 L 29.414062 35 L 40.707031 23.707031 A 1.0001 1.0001 0 0 0 40 22 L 28 22 z M 28.414062 24 L 37.585938 24 L 22 39.585938 L 17.414062 35 L 28.414062 24 z M 28 36.414062 L 37.585938 46 L 28.414062 46 L 23.414062 41 L 28 36.414062 z"></path></svg>
          </div>
          <p class="card-text">Device ID Management</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-6">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/25623697635356#h_01H930GAQ65W1S9T2R1K2EQQFJ" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 512 512" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M378.6 78.9c-2.8-.1-5.6-.2-8.5-.2l-264.1 0 143.2-72c7.4-4.4 18.8-6.7 30.4-6.7 13.5 0 29.4 9.2 37 16.8l62 62 0 .1zM107.3 96.5l262.8 0c16 0 25.4 1.4 35.4 9.3l106.5 106.4 0 208.8-79.3 .7-325.4-325.2zM96.5 373l0-262.2 323.8 323.8 .7 77.4-212.2 0-98.1-98.2C99.4 402.5 96.5 398.5 96.5 373zM78.7 105.3l0 267.7c0 3.3 .1 6.3 .2 9.1l-62-62C6.5 309.3 0 294.3 0 279.6 0 272.8 3.9 262.1 6.7 256l72-150.7z"></path></svg>
          </div>
          <p class="card-text">Device ID Management</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-7">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/27089854037276#h_01HND_DEVICEID" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 129.17021 129.38348" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" fill-rule="evenodd" d="M 27.970238,0 H 101.199972 A 27.970238,27.970238 0 0 1 129.17021,27.970238 V 101.413242 A 27.970238,27.970238 0 0 1 101.199972,129.38348 H 27.970238 A 27.970238,27.970238 0 0 1 0,101.413242 V 27.970238 A 27.970238,27.970238 0 0 1 27.970238,0 Z M 31.65583,29.59777 h 5.66207 v 11.60196 h 12.62432 v -11.60196 h 5.66207 v 29.04547 h -5.66207 v -12.25103 h -12.62432 v 12.25103 h -5.66207 z M 70.87079,29.59777 h 5.57819 l 9.18513,15.37462 h 0.33553 l 9.18514,-15.37462 h 5.62013 v 29.04547 h -5.62013 v -14.31991 l 0.33553,-4.86795 h -0.33553 l -7.63331,13.02178 h -3.39724 l -7.67525,-13.02178 h -0.33553 l 0.33553,4.86795 v 14.31991 h -5.57819 z M 86.24355,100.37847 q -1.97246,0 -3.77339,-0.52736 -1.80094,-0.52736 -3.30171,-1.58209 -1.50077,-1.05472 -2.61565,-2.55567 -1.11485,-1.54152 -1.75804,-3.56984 l 5.44566,-2.02831 q 0.60032,2.19058 2.1011,3.65097 1.50077,1.41982 3.94489,1.41982 0.90047,0 1.71518,-0.20284 0.85759,-0.24339 1.50077,-0.64906 0.68608,-0.44623 1.072,-1.09529 0.3859,-0.64906 0.3859,-1.50095 0,-0.81133 -0.30015,-1.46039 -0.30015,-0.64906 -1.02911,-1.21699 -0.68606,-0.56792 -1.84381,-1.09529 -1.11485,-0.52736 -2.78716,-1.09529 l -1.88667,-0.64906 q -1.24352,-0.40566 -2.5299,-1.09529 -1.24349,-0.68962 -2.2726,-1.66321 -1.0291,-0.9736 -1.71517,-2.27172 -0.6432,-1.33869 -0.6432,-3.0019 0,-1.70379 0.68608,-3.16418 0.72894,-1.50095 2.01532,-2.59624 1.32928,-1.13585 3.13019,-1.74435 1.84382,-0.64906 4.07354,-0.64906 2.31549,0 3.98778,0.60849 1.71518,0.56793 2.87292,1.50096 1.20062,0.89246 1.92957,1.98775 0.72895,1.09529 1.07198,2.06888 l -5.10264,2.02831 q -0.42879,-1.21699 -1.58653,-2.19058 -1.11487,-0.97359 -3.08732,-0.97359 -1.8867,0 -3.13019,0.85189 -1.2435,0.81133 -1.2435,2.15002 0,1.29812 1.20063,2.23114 1.20062,0.89246 3.81627,1.74435 l 1.92956,0.6085 q 1.84381,0.60849 3.34459,1.41982 1.54365,0.77076 2.61564,1.86605 1.11486,1.09529 1.67228,2.51511 0.60032,1.37925 0.60032,3.20474 0,2.27171 -0.98622,3.93493 -0.94335,1.62265 -2.44413,2.67737 -1.50078,1.05473 -3.38746,1.58209 -1.88671,0.52736 -3.68762,0.52736 z M 43.64597,100.37847 q -3.16459,0 -5.89404,-1.17642 -2.68989,-1.17642 -4.66775,-3.20474 -1.97788,-2.06888 -3.12503,-4.82739 -1.10761,-2.79907 -1.10761,-5.96324 0,-3.16418 1.10761,-5.92268 1.14715,-2.79908 3.12503,-4.82739 1.97786,-2.06888 4.66775,-3.24531 2.72945,-1.17642 5.89404,-1.17642 3.16457,0 5.85447,1.17642 2.72946,1.17643 4.70732,3.24531 1.97787,2.02831 3.08547,4.82739 1.14716,2.7585 1.14716,5.92268 0,3.16417 -1.14716,5.96324 -1.1076,2.75851 -3.08547,4.82739 -1.97786,2.02832 -4.70732,3.20474 -2.6899,1.17642 -5.85447,1.17642 z m 0,-5.19248 q 1.97786,0 3.67883,-0.7302 1.74051,-0.73019 3.00634,-2.02831 1.3054,-1.29812 2.01743,-3.12361 0.75158,-1.86605 0.75158,-4.09719 0,-2.23115 -0.75158,-4.05663 -0.71203,-1.86605 -2.01743,-3.16418 -1.26583,-1.29812 -3.00634,-2.02831 -1.70097,-0.73019 -3.67883,-0.73019 -1.97787,0 -3.71839,0.73019 -1.70096,0.73019 -3.00635,2.02831 -1.26583,1.29813 -2.01742,3.16418 -0.71204,1.82548 -0.71204,4.05663 0,2.23114 0.71204,4.09719 0.75159,1.82549 2.01742,3.12361 1.30539,1.29812 3.00635,2.02831 1.74052,0.7302 3.71839,0.7302 z M 32.86755,103.12624 h 21.247927 v 4.9444861 h -21.247927 z"></path></svg>
          </div>
          <p class="card-text">Device ID Management</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-8">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037813231#h_01HAVQNJQR4M6EJ5WS9HRBX2Q4" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-react"></em>
          </div>
          <p class="card-text">Device ID Management</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-9">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037754691#h_01HABTXQF9BT70PJB4WDD4DEA8" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-windows"></em>
          </div>
          <p class="card-text">Device ID Management</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-10">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037813851#h_01HABTZ315QACRZ219TTBZS5ZN" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-unity"></em>
          </div>
          <p class="card-text">Device ID Management</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-11">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037813891#h_01HABV0K6CCY07B2BS5JVW72QQ" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-java"></em>
          </div>
          <p class="card-text">Device ID Management</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-12">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/4416163384857#h_01HABV267V29T7XAKPEGF4Z9RX" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M 25 2 C 24.285156 2 23.574219 2.179688 22.933594 2.539063 L 6.089844 12.003906 C 4.808594 12.726563 4 14.074219 4 15.535156 L 4 34.464844 C 4 35.929688 4.808594 37.277344 6.089844 38 L 22.933594 47.460938 C 24.214844 48.183594 25.785156 48.183594 27.066406 47.460938 L 43.910156 38 C 45.195313 37.277344 46 35.925781 46 34.464844 L 46 15.535156 C 46 14.074219 45.191406 12.726563 43.910156 12.003906 L 27.066406 2.539063 C 26.425781 2.179688 25.714844 2 25 2 Z M 25 4 C 25.375 4 25.753906 4.09375 26.089844 4.28125 L 42.933594 13.746094 C 43.601563 14.125 44 14.804688 44 15.535156 L 44 24 L 42 24 L 42 22 L 40 22 L 40 24 L 38 24 L 38 26 L 40 26 L 40 28 L 42 28 L 42 26 L 44 26 L 44 34.464844 C 44 35.195313 43.601563 35.875 42.929688 36.253906 L 26.089844 45.71875 C 25.417969 46.09375 24.582031 46.09375 23.910156 45.71875 L 7.070313 36.253906 C 6.398438 35.875 6 35.199219 6 34.464844 L 6 15.535156 C 6 14.804688 6.398438 14.125 7.070313 13.746094 L 23.910156 4.28125 C 24.246094 4.09375 24.625 4 25 4 Z M 25 12 C 17.839844 12 12 17.839844 12 25 C 12 32.160156 17.839844 38 25 38 C 29.089844 38 32.886719 36.09375 35.339844 32.863281 L 36.023438 31.960938 L 29.96875 28.453125 L 29.421875 29.046875 C 28.292969 30.28125 26.691406 31 25 31 C 21.683594 31 19 28.316406 19 25 C 19 21.683594 21.683594 19 25 19 C 26.691406 19 28.292969 19.71875 29.421875 20.953125 L 29.96875 21.546875 L 36.023438 18.039063 L 35.339844 17.136719 C 32.886719 13.90625 29.089844 12 25 12 Z M 33 22 L 33 24 L 31 24 L 31 26 L 33 26 L 33 28 L 35 28 L 35 26 L 37 26 L 37 24 L 35 24 L 35 22 Z"></path></svg>
          </div>
          <p class="card-text">Device ID Management</p>
        </div>
      </a>
    </div>
  </div><h1 id="h_01K3N880KFG0B56RXRAXBD53QA">User Properties</h1><p>To record predefined (which has a special UI location in your server) or custom User Properties alike:</p><p>To understand how you can leverage User Profiles in your dashboard, check the guide below:</p><div class="card-grid">
    <a href="https://support.countly.com/hc/en-us/articles/4403281285913#h_01HBPA9VW7STYZBQE3BD3T3EKB" class="card-link" target="_blank" rel="noopener noreferrer">
      <div class="card">
        <div class="card-icon">
          <em class="fa-solid fa-address-card"></em>
        </div>
        <p class="card-text">User Properties and Notes</p>
      </div>
    </a>
  </div><div class="automated-tab-item-generated-0"><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre><code class="language-javascript javascript">Countly.q.push(['user_details',{
  "name": "John Smith",
  "username": "johnS",
  "email": "js@mail.com",
  "organization": "Company A",
  "phone": "+999000555",
  "picture": "https://imagehost/avatar.jpg", 
  "gender": "M",
  "byear": 1960,
  "custom":{
    "custom key":"custom value",
    ...
  }
}]);</code></pre></div>
<div class="tab is-hidden"><pre><code class="language-javascript javascript">Countly.user_details({
  "name": "John Smith",
  "username": "johnS",
  "email": "js@mail.com",
  "organization": "Company A",
  "phone": "+999000555",
  "picture": "https://imagehost/avatar.jpg",
  "gender": "M",
  "byear": 1960,
  "custom":{
    "custom key":"custom value",
    ...
  }
 });</code></pre></div>
</div></div><div class="automated-tab-item-generated-1"><pre><code class="language-java java">Map&lt;String, Object&gt; userInformation = new HashMap&lt;&gt;();
userInformation.put("name", "John Smith");
userInformation.put("username", "johnS");
userInformation.put("email", "js@mail.com");
userInformation.put("organization", "Company A");
userInformation.put("phone", "+999000555");
userInformation.put("picture", "https://imagehost/avatar.jpg");
userInformation.put("gender", "M");
userInformation.put("byear", 1960);
userInformation.put("custom key", "custom val");

Countly.sharedInstance().userProfile().setProperties(userInformation);</code></pre></div><div class="automated-tab-item-generated-2"><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre><code class="language-objectivec objectivec">//default properties
Countly.user.name = @"John Smith";
Countly.user.username = @"johnS";
Countly.user.email = @"js@mail.com";
Countly.user.birthYear = @1960;
Countly.user.organization = @"Company A";
Countly.user.gender = @"M";
Countly.user.phone = @"+999000555";
Countly.user.custom = @{@"custom key": @"custom value"};
Countly.user.pictureURL = @"https://imagehost/avatar.jpg";
//or local image on the device
Countly.user.pictureLocalPath = localImagePath;
</code></pre></div>
<div class="tab is-hidden"><pre><code class="language-swift swift">//default properties
Countly.user().name = "John Smith" as CountlyUserDetailsNullableString
Countly.user().username = "johnS" as CountlyUserDetailsNullableString
Countly.user().email = "js@mail.com" as CountlyUserDetailsNullableString
Countly.user().birthYear = 1960 as CountlyUserDetailsNullableNumber
Countly.user().organization = "Company A" as CountlyUserDetailsNullableString
Countly.user().gender = "M" as CountlyUserDetailsNullableString
Countly.user().phone = "+999000555" as CountlyUserDetailsNullableString
Countly.user().custom = ["custom key": "custom value"] as CountlyUserDetailsNullableDictionary
Countly.user().pictureURL = "https://imagehost/avatar.jpg" as CountlyUserDetailsNullableString
//or local image on the device
Countly.user().pictureLocalPath = localImagePath as CountlyUserDetailsNullableString
</code></pre></div>
</div></div><div class="automated-tab-item-generated-3"><pre class="wysiwyg-code-block"><code class="language-swift">// default properties
Countly.shared.userProfile.setProperties([
    "name": "John Smith",
    "username": "johnS",
    "email": "js@mail.com",
    "byear": 1960,
    "organization": "Company A",
    "gender": "M",
    "phone": "+999000555",
    "picture": "https://imagehost/avatar.jpg"
])

// custom properties
Countly.shared.userProfile.setProperty("custom key", value: "custom value")

// or a local image on the device, on iOS and visionOS
Countly.shared.userProfile.setProperty("picturePath", value: "/path/to/avatar.jpg")

Countly.shared.userProfile.save()</code></pre></div><div class="automated-tab-item-generated-4"><pre><code class="language-javascript javascript">Countly.user_details({
  "name": "John Smith",
  "username": "johnS",
  "email": "js@mail.com",
  "organization": "Countly",
  "phone": "+999000555",
  "picture": "https://imagehost/avatar.jpg", 
  "gender": "M",
  "byear": 1960,
  "custom":{
    "custom key":"custom value",
    ...
  }
 });</code></pre></div><div class="automated-tab-item-generated-5"><pre><code class="language-java java">Map&lt;String, Object&gt; userProperties= {
  "name": "John Smith",
  "username": "johnS",
  "email": "js@mail.com",
  "organization": "Company A",
  "phone": "+999000555",
  "picture": "https://imagehost/avatar.jpg",
  "gender": "M",
  "byear": "1960",
  "custom key": "custom value"
};
Countly.instance.userProfile.setUserProperties(userProperties);</code></pre></div><div class="automated-tab-item-generated-6"><pre><code class="language-java java">final sdk = Countly.defaultInstance!;

await sdk.users.setProperties({
    NamedUserProperty.name: 'John Smith',
    NamedUserProperty.username: 'johnS',
    NamedUserProperty.email: 'js@mail.com',
    NamedUserProperty.organization: 'Company A',
    NamedUserProperty.phone: '+999000555',
    NamedUserProperty.picture: 'https://imagehost/avatar.jpg',
    NamedUserProperty.gender: 'M',
    NamedUserProperty.byear: 1960,
    'custom key': 'custom value',
});</code></pre></div><div class="automated-tab-item-generated-7"><pre class="language-typescript">const userProfile = Countly.sharedInstance().userProfile;

userProfile.setProperties({
  'name': 'John Smith',
  'username': 'johnS',
  'email': 'js@mail.com',
  'organization': 'Company A',
  'phone': '+999000555',
  'picture': 'https://imagehost/avatar.jpg',
  'gender': 'M',
  'byear': 1960,
  'custom key': 'custom value',
});

// property modifiers (also need .save() to flush)
userProfile.increment('launches');
userProfile.incrementBy('points', 50);
userProfile.saveMax('highScore', 100);
userProfile.push('badges', 'gold');

// flush the buffered changes to the server
await userProfile.save();</pre></div><div class="automated-tab-item-generated-8"><pre><code class="language-javascript javascript">const options = {};

options.name = "John Smith";
options.username = "johnS";
options.email = "js@mail.com";
options.organization = "Company A";
options.phone = "+999000555";
options.gender = "M";
options.byear = 1960;
  options.custom = {"custom key": "custom value"};
options.picture = "https://imagehost/avatar.jpg";
// or
options.picturePath = "/some/path";
  
Countly.setUserData(options);</code></pre></div><div class="automated-tab-item-generated-9">
<p>Each time you change a property value, Countly syncs it with a server. If you set value as <code>null</code>, you will delete the property.</p>
<p>Example:</p>
<pre><code class="language-csharp csharp">Countly.UserDetails.Name = "John Smith";
Countly.UserDetails.Username = "johnS";
Countly.UserDetails.Email = "js@mail.com";
Countly.UserDetails.Organization = "Company A";
Countly.UserDetails.Phone = "+999000555";
Countly.UserDetails.Gender = "M";
Countly.UserDetails.BirthYear = 1960;
Countly.UserDetails.Custom.Add("custom key", "custom value");
Countly.UserDetails.Picture = "https://imagehost/avatar.jpg";
// or
Countly.UserDetails.UploadUserPicture(picture_stream);</code></pre>
</div><div class="automated-tab-item-generated-10"><pre><code class="language-csharp csharp">var userProperties = new Dictionary&lt;string, object="object"&gt;
{
  { "name", "John Smith" },
  { "username", "johnS" },
  { "email", "js@mail.com" },
  { "organization", "Company A" },
  { "phone", "+999000555" },
  { "picture", "https://imagehost/avatar.jpg" },
  { "gender", "M" },
  { "byear", 1960 },
  { "custom key", "custom val" },
};
Countly.Instance.UserProfile.SetProperties(userProperties);&lt;/string,&gt;</code></pre></div><div class="automated-tab-item-generated-11"><pre><code class="language-java java">Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.NAME, "John Smith");
Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.EMAIL, "js@mail.com");
Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.USERNAME, "johnS");
Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.ORGANIZATION, "Company A");
Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.PHONE, "+999000555");
Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.PICTURE, "https://imagehost/avatar.jpg");
Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.GENDER, "M");
Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.BIRTHYEAR, 1960);
Countly.instance().userProfile().setProperty("custom key", "custom val");
Countly.instance().userProfile().save();
</code></pre></div><div class="automated-tab-item-generated-12"><pre class="language-auto">std::map&lt;std::string, std::string&gt; userdetail = { 
  {"name", "John Smith"}, 
  {"username", "johnS"},
  {"email", "js@mail.com"},
  {"phone", "+999000555"},
  {"picture", "https://imagehost/avatar.jpg"},
  {"gender", "M"},
  {"byear", "1960"},
  {"organization", "Company A"},
};
cly::Countly.getInstance().setUserDetails(userdetail);</pre></div><div class="automated-tab-item-generated-13">
<p>You can simply make a POST request to send the user properties:</p>
<pre><code class="language-bash bash">curl --request POST \
  --url 'https://YOUR_SERVER/i?app_key=APP_KEY&amp;device_id=DEVICE_ID' \
  --header 'Accept: application/json' \
  --header 'Content-Type: application/json' \
  --data '{
    "user_details": {
      "name": "John Smith",
      "username": "johnS",
      "email": "js@mail.com",
      "organization": "Company A",
      "phone": "+999000555",
      "picture": "https://imagehost/avatar.jpg",
      "gender": "M",
      "byear": 1960,
      "custom": {
        "key": "value",
      }
    }
  }'</code></pre>
<p>You should expect the response to be:</p>
<pre><code class="language-bash bash"># 200
{
  "result": "Success"
}</code></pre>
</div><div class="callout callout--warning"><p>If a parameter is set as an empty string, it will be deleted on the server side.</p></div><p>The keys for <strong>predefined user properties</strong> are as follows:</p><figure class="wysiwyg-table"><table class="table--bordered table--color-header">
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
<td>URL to avatar or profile picture of the user*</td>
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
</table></figure><p>* With Android and Unity SDKs picturePath and with iOS SDK pictureURL and pictureLocalPath available.</p><p class="automated-tab-item-generated-0 automated-tab-item-generated-1 automated-tab-item-generated-2 automated-tab-item-generated-3 automated-tab-item-generated-4 automated-tab-item-generated-5 automated-tab-item-generated-6 automated-tab-item-generated-7 automated-tab-item-generated-8 automated-tab-item-generated-9 automated-tab-item-generated-10 automated-tab-item-generated-11 automated-tab-item-generated-12">If you want to learn more about the feature integration and settings, have a look at the SDK documentation below:</p><div class="automated-tab-item-generated-0">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037441932#h_01HABTQ439MH1SD5Q76905BRWP" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-js"></em>
          </div>
          <p class="card-text">User Profiles</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-1">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037754031#h_01HAVQDM5V9WJ0K26PAYZF71R3" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-android"></em>
          </div>
          <p class="card-text">User Profiles</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-2">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RRRH4M1Y4CDJSHGERJ" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M 15 3 C 8.3845336 3 3 8.3845336 3 15 L 3 35 C 3 41.615466 8.3845336 47 15 47 L 35 47 C 41.615466 47 47 41.615466 47 35 L 47 15 C 47 8.3845336 41.615466 3 35 3 L 15 3 z M 15 5 L 35 5 C 40.534534 5 45 9.465466 45 15 L 45 35 C 45 40.534534 40.534534 45 35 45 L 15 45 C 9.4654664 45 5 40.534534 5 35 L 5 15 C 5 9.4654664 9.4654664 5 15 5 z M 11.615234 18.066406 C 10.912234 18.066406 10.394531 18.567563 10.394531 19.226562 C 10.394531 19.876563 10.912234 20.376953 11.615234 20.376953 C 12.318234 20.376953 12.837891 19.876562 12.837891 19.226562 C 12.837891 18.567562 12.318234 18.066406 11.615234 18.066406 z M 22.037109 18.636719 C 18.398109 18.636719 16.113281 21.18525 16.113281 25.28125 C 16.113281 29.36825 18.354109 31.933594 22.037109 31.933594 C 25.711109 31.933594 27.943359 29.35925 27.943359 25.28125 C 27.943359 21.19425 25.693109 18.637719 22.037109 18.636719 z M 34.966797 18.636719 C 32.198797 18.636719 30.351562 20.139437 30.351562 22.398438 C 30.351562 24.261437 31.397406 25.37025 33.691406 25.90625 L 35.326172 26.302734 C 37.005172 26.697734 37.744141 27.277141 37.744141 28.244141 C 37.744141 29.369141 36.583953 30.185547 35.001953 30.185547 C 33.306858 30.185547 32.128927 29.421639 31.960938 28.21875 L 30.007812 28.21875 C 30.148813 30.48675 32.037609 31.935547 34.849609 31.935547 C 37.855609 31.935547 39.736328 30.416234 39.736328 27.990234 C 39.736328 26.083234 38.6645 25.027875 36.0625 24.421875 L 34.666016 24.078125 C 33.014016 23.691125 32.345703 23.172578 32.345703 22.267578 C 32.345703 21.124578 33.383453 20.378906 34.939453 20.378906 C 36.416453 20.378906 37.434141 21.106391 37.619141 22.275391 L 39.535156 22.275391 C 39.421156 20.139391 37.541797 18.636719 34.966797 18.636719 z M 22.037109 20.472656 C 24.446109 20.472656 25.931641 22.33725 25.931641 25.28125 C 25.931641 28.20725 24.445109 30.097656 22.037109 30.097656 C 19.603109 30.097656 18.126953 28.20825 18.126953 25.28125 C 18.126953 22.33725 19.646109 20.473656 22.037109 20.472656 z M 10.675781 22.056641 L 10.675781 31.626953 L 12.556641 31.626953 L 12.556641 22.056641 L 10.675781 22.056641 z"></path></svg>
          </div>
          <p class="card-text">User Profiles</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-3">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNFTP3Y1E2R4HW78TTBJ" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-swift"></em>
          </div>
          <p class="card-text">User Profiles</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-4">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037442892#h_01HABTSEDG0TDK1PCNWM8QENG0" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-node-js"></em>
          </div>
          <p class="card-text">User Profiles</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-5">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ7DZQB56330E1PGK1E" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M 27 3 A 1.0001 1.0001 0 0 0 26.292969 3.2929688 L 5.2929688 24.292969 A 1.0001 1.0001 0 0 0 5.2929688 25.707031 L 11.292969 31.707031 A 1.0001 1.0001 0 0 0 12.707031 31.707031 L 39.707031 4.7070312 A 1.0001 1.0001 0 0 0 39 3 L 27 3 z M 27.414062 5 L 36.585938 5 L 12 29.585938 L 7.4140625 25 L 27.414062 5 z M 28 22 A 1.0001 1.0001 0 0 0 27.292969 22.292969 L 15.292969 34.292969 A 1.0001 1.0001 0 0 0 15.292969 35.707031 L 21.292969 41.707031 L 27.292969 47.707031 A 1.0001 1.0001 0 0 0 28 48 L 40 48 A 1.0001 1.0001 0 0 0 40.707031 46.292969 L 29.414062 35 L 40.707031 23.707031 A 1.0001 1.0001 0 0 0 40 22 L 28 22 z M 28.414062 24 L 37.585938 24 L 22 39.585938 L 17.414062 35 L 28.414062 24 z M 28 36.414062 L 37.585938 46 L 28.414062 46 L 23.414062 41 L 28 36.414062 z"></path></svg>
          </div>
          <p class="card-text">User Profiles</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-6">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/25623697635356#h_01H930GAQ7DZQB56330E1PGK1E" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 512 512" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M378.6 78.9c-2.8-.1-5.6-.2-8.5-.2l-264.1 0 143.2-72c7.4-4.4 18.8-6.7 30.4-6.7 13.5 0 29.4 9.2 37 16.8l62 62 0 .1zM107.3 96.5l262.8 0c16 0 25.4 1.4 35.4 9.3l106.5 106.4 0 208.8-79.3 .7-325.4-325.2zM96.5 373l0-262.2 323.8 323.8 .7 77.4-212.2 0-98.1-98.2C99.4 402.5 96.5 398.5 96.5 373zM78.7 105.3l0 267.7c0 3.3 .1 6.3 .2 9.1l-62-62C6.5 309.3 0 294.3 0 279.6 0 272.8 3.9 262.1 6.7 256l72-150.7z"></path></svg>
          </div>
          <p class="card-text">User Profiles</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-7">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/27089854037276#h_01HND_USERPROFILES" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 129.17021 129.38348" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" fill-rule="evenodd" d="M 27.970238,0 H 101.199972 A 27.970238,27.970238 0 0 1 129.17021,27.970238 V 101.413242 A 27.970238,27.970238 0 0 1 101.199972,129.38348 H 27.970238 A 27.970238,27.970238 0 0 1 0,101.413242 V 27.970238 A 27.970238,27.970238 0 0 1 27.970238,0 Z M 31.65583,29.59777 h 5.66207 v 11.60196 h 12.62432 v -11.60196 h 5.66207 v 29.04547 h -5.66207 v -12.25103 h -12.62432 v 12.25103 h -5.66207 z M 70.87079,29.59777 h 5.57819 l 9.18513,15.37462 h 0.33553 l 9.18514,-15.37462 h 5.62013 v 29.04547 h -5.62013 v -14.31991 l 0.33553,-4.86795 h -0.33553 l -7.63331,13.02178 h -3.39724 l -7.67525,-13.02178 h -0.33553 l 0.33553,4.86795 v 14.31991 h -5.57819 z M 86.24355,100.37847 q -1.97246,0 -3.77339,-0.52736 -1.80094,-0.52736 -3.30171,-1.58209 -1.50077,-1.05472 -2.61565,-2.55567 -1.11485,-1.54152 -1.75804,-3.56984 l 5.44566,-2.02831 q 0.60032,2.19058 2.1011,3.65097 1.50077,1.41982 3.94489,1.41982 0.90047,0 1.71518,-0.20284 0.85759,-0.24339 1.50077,-0.64906 0.68608,-0.44623 1.072,-1.09529 0.3859,-0.64906 0.3859,-1.50095 0,-0.81133 -0.30015,-1.46039 -0.30015,-0.64906 -1.02911,-1.21699 -0.68606,-0.56792 -1.84381,-1.09529 -1.11485,-0.52736 -2.78716,-1.09529 l -1.88667,-0.64906 q -1.24352,-0.40566 -2.5299,-1.09529 -1.24349,-0.68962 -2.2726,-1.66321 -1.0291,-0.9736 -1.71517,-2.27172 -0.6432,-1.33869 -0.6432,-3.0019 0,-1.70379 0.68608,-3.16418 0.72894,-1.50095 2.01532,-2.59624 1.32928,-1.13585 3.13019,-1.74435 1.84382,-0.64906 4.07354,-0.64906 2.31549,0 3.98778,0.60849 1.71518,0.56793 2.87292,1.50096 1.20062,0.89246 1.92957,1.98775 0.72895,1.09529 1.07198,2.06888 l -5.10264,2.02831 q -0.42879,-1.21699 -1.58653,-2.19058 -1.11487,-0.97359 -3.08732,-0.97359 -1.8867,0 -3.13019,0.85189 -1.2435,0.81133 -1.2435,2.15002 0,1.29812 1.20063,2.23114 1.20062,0.89246 3.81627,1.74435 l 1.92956,0.6085 q 1.84381,0.60849 3.34459,1.41982 1.54365,0.77076 2.61564,1.86605 1.11486,1.09529 1.67228,2.51511 0.60032,1.37925 0.60032,3.20474 0,2.27171 -0.98622,3.93493 -0.94335,1.62265 -2.44413,2.67737 -1.50078,1.05473 -3.38746,1.58209 -1.88671,0.52736 -3.68762,0.52736 z M 43.64597,100.37847 q -3.16459,0 -5.89404,-1.17642 -2.68989,-1.17642 -4.66775,-3.20474 -1.97788,-2.06888 -3.12503,-4.82739 -1.10761,-2.79907 -1.10761,-5.96324 0,-3.16418 1.10761,-5.92268 1.14715,-2.79908 3.12503,-4.82739 1.97786,-2.06888 4.66775,-3.24531 2.72945,-1.17642 5.89404,-1.17642 3.16457,0 5.85447,1.17642 2.72946,1.17643 4.70732,3.24531 1.97787,2.02831 3.08547,4.82739 1.14716,2.7585 1.14716,5.92268 0,3.16417 -1.14716,5.96324 -1.1076,2.75851 -3.08547,4.82739 -1.97786,2.02832 -4.70732,3.20474 -2.6899,1.17642 -5.85447,1.17642 z m 0,-5.19248 q 1.97786,0 3.67883,-0.7302 1.74051,-0.73019 3.00634,-2.02831 1.3054,-1.29812 2.01743,-3.12361 0.75158,-1.86605 0.75158,-4.09719 0,-2.23115 -0.75158,-4.05663 -0.71203,-1.86605 -2.01743,-3.16418 -1.26583,-1.29812 -3.00634,-2.02831 -1.70097,-0.73019 -3.67883,-0.73019 -1.97787,0 -3.71839,0.73019 -1.70096,0.73019 -3.00635,2.02831 -1.26583,1.29813 -2.01742,3.16418 -0.71204,1.82548 -0.71204,4.05663 0,2.23114 0.71204,4.09719 0.75159,1.82549 2.01742,3.12361 1.30539,1.29812 3.00635,2.02831 1.74052,0.7302 3.71839,0.7302 z M 32.86755,103.12624 h 21.247927 v 4.9444861 h -21.247927 z"></path></svg>
          </div>
          <p class="card-text">User Profiles</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-8">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037813231#h_01HAVQNJQSW54CC0XFHA30BPC8" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-react"></em>
          </div>
          <p class="card-text">User Profiles</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-9">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037754691#h_01HABTXQF9JJKC5F91FNMKHNT5" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-windows"></em>
          </div>
          <p class="card-text">User Profiles</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-10">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037813851#h_01HABTZ3164RBD3AC31PH330W9" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-unity"></em>
          </div>
          <p class="card-text">User Profiles</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-11">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037813891#h_01HABV0K6C4TX8B97XNK8XWNVA" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-java"></em>
          </div>
          <p class="card-text">User Profiles</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-12">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/4416163384857#h_01HABV267VBEGTN641MTTCYTP2" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M 25 2 C 24.285156 2 23.574219 2.179688 22.933594 2.539063 L 6.089844 12.003906 C 4.808594 12.726563 4 14.074219 4 15.535156 L 4 34.464844 C 4 35.929688 4.808594 37.277344 6.089844 38 L 22.933594 47.460938 C 24.214844 48.183594 25.785156 48.183594 27.066406 47.460938 L 43.910156 38 C 45.195313 37.277344 46 35.925781 46 34.464844 L 46 15.535156 C 46 14.074219 45.191406 12.726563 43.910156 12.003906 L 27.066406 2.539063 C 26.425781 2.179688 25.714844 2 25 2 Z M 25 4 C 25.375 4 25.753906 4.09375 26.089844 4.28125 L 42.933594 13.746094 C 43.601563 14.125 44 14.804688 44 15.535156 L 44 24 L 42 24 L 42 22 L 40 22 L 40 24 L 38 24 L 38 26 L 40 26 L 40 28 L 42 28 L 42 26 L 44 26 L 44 34.464844 C 44 35.195313 43.601563 35.875 42.929688 36.253906 L 26.089844 45.71875 C 25.417969 46.09375 24.582031 46.09375 23.910156 45.71875 L 7.070313 36.253906 C 6.398438 35.875 6 35.199219 6 34.464844 L 6 15.535156 C 6 14.804688 6.398438 14.125 7.070313 13.746094 L 23.910156 4.28125 C 24.246094 4.09375 24.625 4 25 4 Z M 25 12 C 17.839844 12 12 17.839844 12 25 C 12 32.160156 17.839844 38 25 38 C 29.089844 38 32.886719 36.09375 35.339844 32.863281 L 36.023438 31.960938 L 29.96875 28.453125 L 29.421875 29.046875 C 28.292969 30.28125 26.691406 31 25 31 C 21.683594 31 19 28.316406 19 25 C 19 21.683594 21.683594 19 25 19 C 26.691406 19 28.292969 19.71875 29.421875 20.953125 L 29.96875 21.546875 L 36.023438 18.039063 L 35.339844 17.136719 C 32.886719 13.90625 29.089844 12 25 12 Z M 33 22 L 33 24 L 31 24 L 31 26 L 33 26 L 33 28 L 35 28 L 35 26 L 37 26 L 37 24 L 35 24 L 35 22 Z"></path></svg>
          </div>
          <p class="card-text">User Profiles</p>
        </div>
      </a>
    </div>
  </div>