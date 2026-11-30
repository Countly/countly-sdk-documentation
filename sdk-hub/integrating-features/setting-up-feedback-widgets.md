---
title: "Setting Up Feedback Widgets"
id: 28034439942172
url: https://support.countly.com/hc/en-us/articles/28034439942172-Setting-Up-Feedback-Widgets
section: "Integrating Features"
edited_at: 2026-11-12T08:18:56Z
---

<p>Feedback Widgets let you collect first-hand input from your users through three widget types: Surveys, NPS (Net Promoter Score®), and Ratings. You create and configure these widgets on your Countly Server, where you also define the conditions that decide <strong>which</strong> users are eligible to see them. When and where a widget actually appears is your call: you display it from your application by calling a single SDK method at the moment that suits your user experience.</p><div class="callout callout--info"><p>The Feedback Widgets feature is available in <a href="https://count.ly/enterprise-edition" target="_blank" rel="noopener noreferrer">Countly Enterprise</a> and as an add-on in <a href="https://countly.com/flex" target="_blank" rel="noopener noreferrer">Flex</a>.</p></div><p>For an overview of the Feedback features and guidance on choosing the right widget for each situation, have a look at the Feedback Overview:</p><div class="card-grid">
  <a href="https://support.countly.com/hc/en-us/articles/4652903481753" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-solid fa-book-open"></em></div>
      <p class="card-text">Feedback Overview</p>
    </div>
  </a>
</div><h1 id="h_01KTVFCMEXNN8514E97W1F5K5P">Creating Feedback Widgets</h1><p>Before an SDK can display anything, the widget must exist on your Countly Server. Create the widget that fits your goal:</p><ol>
<li data-list-item-id="e720e6e901042c9f0dce1786f2ec23428">
<strong>Create a Survey</strong>: In the Sidebar, go to <strong>Feedback &gt; Surveys &gt; New Survey</strong>. Surveys run on behavioral or user property segmentation and let you customize up to five questions. For detailed instructions, refer to the <a href="https://support.countly.com/hc/en-us/articles/30243310651289" target="_blank" rel="noopener noreferrer">Surveys documentation</a>.</li>
<li data-list-item-id="e3b75dc6b467c07f640a07f6a86516184">
<strong>Create an NPS widget</strong>: In the Sidebar, go to <strong>Feedback &gt; NPS &gt; New NPS</strong>. NPS widgets collect customer loyalty sentiment with a standardized score that is suitable for industry comparison. For detailed instructions, refer to the <a href="https://support.countly.com/hc/en-us/articles/30243413088921" target="_blank" rel="noopener noreferrer">NPS documentation</a>.</li>
<li data-list-item-id="e748731962c7f2792d10e23c8e7b76f2e">
<strong>Create a Rating widget</strong>: In the Sidebar, go to <strong>Feedback &gt; Ratings &gt; New Rating</strong>. Ratings can be added to any page and incorporate a scale to answer a straightforward customer satisfaction question. For detailed instructions, refer to the <a href="https://support.countly.com/hc/en-us/articles/30243440966041" target="_blank" rel="noopener noreferrer">Ratings documentation</a>.</li>
</ol><div class="callout callout--info"><p>Each widget can carry its own availability conditions, such as targeting a specific platform or user segment. The Server applies these conditions to decide which widgets are returned to a given user, so a widget is presented only when its conditions are met.</p></div><h1 id="h_01KTVFCMEXZEEA7RWPXT3E5DXS">Integrating Feedback Widgets in SDKs</h1><p>Displaying a widget with the SDKs is straightforward and requires just a single method call on most platforms. Please note that all functions must be called after initializing the SDK; otherwise, the call will not be executed successfully.</p><p>For the per-platform code that fetches and presents a widget, including Web, Android, iOS, Flutter, React Native, Java, and direct API calls, follow the Feedback Widgets section of the Interacting with Users quick access guide:</p><div class="card-grid">
  <a href="https://support.countly.com/hc/en-us/articles/21687198067484" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-solid fa-code"></em></div>
      <p class="card-text">Interacting with Users</p>
    </div>
  </a>
</div><h1 id="h_01KTVFCMEX47AXYEYH0ZV5SQ1B">Showing Surveys Through Journeys</h1><p>If you would rather control widget timing from the Server without adding presentation code, you can let a Journey display a widget for you. Journeys engagement blocks can show feedback widgets, currently with Survey support only, triggered by the conditions and events you define.</p><p>In this no-code approach, you do not call the present methods above. Instead, your SDK enters the content zone, and the Server delivers the survey as part of the Journey when its triggers are met. You can create the survey directly while building the Journey, or reuse one you created in the Feedback section.</p><div class="card-grid">
  <a href="https://support.countly.com/hc/en-us/articles/18995770340380" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-solid fa-gear"></em></div>
      <p class="card-text">Integrating Journeys</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/24680249071900" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-solid fa-book-open"></em></div>
      <p class="card-text">Journeys Explained</p>
    </div>
  </a>
</div><h1 id="h_01KTVFCMEX7AG35NVQZMAFHA90">Current Limitations</h1><p>A widget may not become available the instant its conditions are met. The Server can only mark a widget as eligible after it has received the data those conditions depend on, such as the platform or user properties. Because SDKs send most requests through a queue at regular intervals, there can be a short delay between a condition being satisfied and the matching widget being returned to the SDK.</p><div class="callout callout--warning"><p>Avoid requesting widgets in a tight loop. Frequent manual fetching increases server load and can lead to performance issues.</p></div><h1 id="h_01KTVFCMEXQH21Y2MZD3C9559P">Manual Control and Communication</h1><p>The present and show methods above combine three steps for you: requesting the available widgets, selecting one, and displaying it. For custom client-side logic, most SDKs also expose these steps as separate methods, such as <code>getAvailableFeedbackWidgets</code> to fetch the list and <code>reportFeedbackWidgetManually</code> to submit a result with your own UI. For the exact method names and signatures on your platform, refer to the Feedback Widgets section of your respective SDK documentation.</p><p>To understand the SDK-Server communication behind feedback widgets, including why a delay can occur, you can check this article:</p><div class="card-grid">
  <a href="https://support.countly.com/hc/en-us/articles/21551709869980#h_01K01WG9E8EYYDF8DHYB0XAJZP" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-solid fa-screwdriver-wrench"></em></div>
      <p class="card-text">How SDKs Work</p>
    </div>
  </a>
</div><p>For the full Feedback Widgets reference, check the SDK documentation of your platform:</p><div class="card-grid three-cols">
  <a href="https://support.countly.com/hc/en-us/articles/360037754031#01HC29WEYDQWW3351APKG4219Q" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-brands fa-android"></em></div>
      <p class="card-text">Android</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNFQ163TKXSDX07GAA4G" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-brands fa-swift"></em></div>
      <p class="card-text">Swift</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RRN4E332BBZ3TVDDPF" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
            <path fill="currentColor" d="M 15 3 C 8.3845336 3 3 8.3845336 3 15 L 3 35 C 3 41.615466 8.3845336 47 15 47 L 35 47 C 41.615466 47 47 41.615466 47 35 L 47 15 C 47 8.3845336 41.615466 3 35 3 L 15 3 z M 15 5 L 35 5 C 40.534534 5 45 9.465466 45 15 L 45 35 C 45 40.534534 40.534534 45 35 45 L 15 45 C 9.4654664 45 5 40.534534 5 35 L 5 15 C 5 9.4654664 9.4654664 5 15 5 z M 11.615234 18.066406 C 10.912234 18.066406 10.394531 18.567563 10.394531 19.226562 C 10.394531 19.876563 10.912234 20.376953 11.615234 20.376953 C 12.318234 20.376953 12.837891 19.876562 12.837891 19.226562 C 12.837891 18.567562 12.318234 18.066406 11.615234 18.066406 z M 22.037109 18.636719 C 18.398109 18.636719 16.113281 21.18525 16.113281 25.28125 C 16.113281 29.36825 18.354109 31.933594 22.037109 31.933594 C 25.711109 31.933594 27.943359 29.35925 27.943359 25.28125 C 27.943359 21.19425 25.693109 18.637719 22.037109 18.636719 z M 34.966797 18.636719 C 32.198797 18.636719 30.351562 20.139437 30.351562 22.398438 C 30.351562 24.261437 31.397406 25.37025 33.691406 25.90625 L 35.326172 26.302734 C 37.005172 26.697734 37.744141 27.277141 37.744141 28.244141 C 37.744141 29.369141 36.583953 30.185547 35.001953 30.185547 C 33.306858 30.185547 32.128927 29.421639 31.960938 28.21875 L 30.007812 28.21875 C 30.148813 30.48675 32.037609 31.935547 34.849609 31.935547 C 37.855609 31.935547 39.736328 30.416234 39.736328 27.990234 C 39.736328 26.083234 38.6645 25.027875 36.0625 24.421875 L 34.666016 24.078125 C 33.014016 23.691125 32.345703 23.172578 32.345703 22.267578 C 32.345703 21.124578 33.383453 20.378906 34.939453 20.378906 C 36.416453 20.378906 37.434141 21.106391 37.619141 22.275391 L 39.535156 22.275391 C 39.421156 20.139391 37.541797 18.636719 34.966797 18.636719 z M 22.037109 20.472656 C 24.446109 20.472656 25.931641 22.33725 25.931641 25.28125 C 25.931641 28.20725 24.445109 30.097656 22.037109 30.097656 C 19.603109 30.097656 18.126953 28.20825 18.126953 25.28125 C 18.126953 22.33725 19.646109 20.473656 22.037109 20.472656 z M 10.675781 22.056641 L 10.675781 31.626953 L 12.556641 31.626953 L 12.556641 22.056641 L 10.675781 22.056641 z"></path></svg></div>
      <p class="card-text">iOS</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/360037441932#h_01HABTQ438JABXJNTKRC4T9QXV" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-brands fa-js"></em></div>
      <p class="card-text">Web</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ71TKNV8BD6Q0F4P8H" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
            <path fill="currentColor" d="M 27 3 A 1.0001 1.0001 0 0 0 26.292969 3.2929688 L 5.2929688 24.292969 A 1.0001 1.0001 0 0 0 5.2929688 25.707031 L 11.292969 31.707031 A 1.0001 1.0001 0 0 0 12.707031 31.707031 L 39.707031 4.7070312 A 1.0001 1.0001 0 0 0 39 3 L 27 3 z M 27.414062 5 L 36.585938 5 L 12 29.585938 L 7.4140625 25 L 27.414062 5 z M 28 22 A 1.0001 1.0001 0 0 0 27.292969 22.292969 L 15.292969 34.292969 A 1.0001 1.0001 0 0 0 15.292969 35.707031 L 21.292969 41.707031 L 27.292969 47.707031 A 1.0001 1.0001 0 0 0 28 48 L 40 48 A 1.0001 1.0001 0 0 0 40.707031 46.292969 L 29.414062 35 L 40.707031 23.707031 A 1.0001 1.0001 0 0 0 40 22 L 28 22 z M 28.414062 24 L 37.585938 24 L 22 39.585938 L 17.414062 35 L 28.414062 24 z M 28 36.414062 L 37.585938 46 L 28.414062 46 L 23.414062 41 L 28 36.414062 z"></path></svg></div>
      <p class="card-text">Flutter</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/360037813231#h_01HAVQNJQS2ZB1K5WM9YA34TX9" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-brands fa-react"></em></div>
      <p class="card-text">React Native</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/360037813891#01HD3Q7MES8WBFJXDP7CP6E5V2" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-brands fa-java"></em></div>
      <p class="card-text">Java</p>
    </div>
  </a>
</div>