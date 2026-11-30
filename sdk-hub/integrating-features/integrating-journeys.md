---
title: "Integrating Journeys"
id: 18995770340380
url: https://support.countly.com/hc/en-us/articles/18995770340380-Integrating-Journeys
section: "Integrating Features"
edited_at: 2026-11-30T08:57:13Z
---

<style>
    /* Cards: keep the theme's look and the whole-card click target if the editor moves the link inside the card */
    .card-grid > .card { flex: 1 1 calc(50% - 16px); max-width: calc(50% - 16px); box-sizing: border-box; position: relative; }
    .card-grid.three-cols > .card { flex: 1 1 calc(33.333% - 16px); max-width: calc(33.333% - 16px); }
    .card-icon a, .card-icon a:hover, .card-icon a:focus { color: inherit; text-decoration: none; }
    .card-text a, .card-text a:hover, .card-text a:focus { color: var(--color-text-primary, #333); text-decoration: none; }
    .card-text a::after { content: ""; position: absolute; top: 0; right: 0; bottom: 0; left: 0; }
    @media (max-width: 768px) {
      .card-grid > .card { flex: 1 1 100%; max-width: 100%; }
    }
  </style><div class="callout callout--info"><p>This integration guide includes selected snippets from the SDK spec documentation. For more detail, always check the spec documentation of your specific SDK.</p></div><p>Journeys allows you to engage with your users through in-app messages, feedback widgets, or lets you record data on behalf of them without code changes with respect to conditions and triggers you set.</p><p>For an overview of Journeys and what you can do with them please check our Journeys Explained quick guide:</p><div class="card-grid">
  <a href="https://support.countly.com/hc/en-us/articles/24680249071900" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-solid fa-book-open"></em></div>
      <p class="card-text">Journeys Explained</p>
    </div>
  </a>
</div><p>SDK integration for the Journeys is quite straight forward. Only parts that would need some extra steps are creating engagement blocks (in-app messages and surveys.)</p><h1 id="h_01JP9QWQBZC3NHMTNWFQFFYS99">Creating Engagement Blocks</h1><p>To show in-app messages or surveys you need to:</p><ol>
<li data-list-item-id="e8a7b9a49a6cae10db432cefa6f1ccdff">
<p><strong>Create a Content</strong>: Journeys &gt; Library &gt; Content Block &gt; New Block. For detailed instructions, refer to the <a href="https://support.countly.com/hc/en-us/articles/17072500159388" target="_new" rel="noopener">Content Builder documentation</a>. <br><strong>OR</strong><br><strong>Create a survey</strong>: Feedback &gt; Surveys &gt; New Survey. For detailed instructions, refer to the <a href="https://support.countly.com/hc/en-us/articles/30243310651289">Surveys documentation</a>.</p>
<p>PS: You can skip this step and create content/survey while creating a Journey.</p>
</li>
<li data-list-item-id="e22e021268dfbf47b89d0f0a86d270e19">
<strong>Set up a Journey</strong>: After creating the content block or the survey widget, configure a Journey to define when and how the engagement block will be presented to your users. For more information on creating a journey, refer to the <a href="https://support.countly.com/hc/en-us/articles/17072475592988" target="_new" rel="noopener">Journeys documentation</a>.</li>
</ol><h1 id="h_01JP9QWQBZ0N2Q140V3E97G7R3">Integrating Journeys in SDKs</h1><p>Integrating journeys with the SDKs is straightforward and requires just a single line of code for all supported SDKs. Please note that all functions must be called after initializing the SDK; otherwise, the call will not be executed successfully.</p><p>This call will retrieve and display the most up-to-date engagement block available for the user. By making this request, the system ensures that the user receives the latest content.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Android</span> <span class="tabs-link">iOS</span> <span class="tabs-link">Swift</span> <span class="tabs-link">Web</span> <span class="tabs-link">Flutter</span> <span class="tabs-link">React Native</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().contents().enterContentZone();</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-objectivec">[Countly.sharedInstance.content enterContentZone];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift">Countly.shared.content.enterContentZone()</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.content.enterContentZone();</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-java">Countly.instance.content.enterContentZone()
</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.content.enterContentZone();
</code></pre></div>
</div><p>Web SDK 26.8.0 also passes your site's light or dark theme to content (override it with <code>content.setTheme</code>) and can add your own segmentation to every event that content and feedback widgets record (<code>content.setGlobalContentSegmentation</code>). See <a href="https://support.countly.com/hc/en-us/articles/360037441932#h_01M4ZQ05C6W7EHRHNPJ01JF5CM" target="_blank" rel="noopener noreferrer">Content Theme</a> and <a href="https://support.countly.com/hc/en-us/articles/360037441932#h_01M4ZQ05C5SQGDGGQV26CF74AD" target="_blank" rel="noopener noreferrer">Global Content Segmentation</a>.</p><h3 id="h_01JP9XB7X6SXZ4RE7QV6B52QW2">Current Limitations</h3><p>Engagement blocks may not appear immediately, as content is fetched periodically from the server. This means that there could be a slight delay in displaying the latest messages to users, depending on the fetch interval set for the content.</p><p>After a device ID change without merge, call <code>enterContentZone</code> again to show content to the new user.</p><div class="callout callout--warning"><p>Frequent manual fetching can increase server load and lead to performance issues.</p></div><p>If you need to achieve an instant fetch, you can manually trigger a content refresh by using the "refresh" function, which will force the SDK to fetch the content immediately, bypassing the timer interval.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Android</span> <span class="tabs-link">iOS</span> <span class="tabs-link">Swift</span> <span class="tabs-link">Web</span> <span class="tabs-link">Flutter</span> <span class="tabs-link">React Native</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().contents().refreshContentZone();</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-objectivec">[Countly.sharedInstance.content refreshContentZone];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift">Countly.shared.content.refreshContentZone()</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.content.refreshContentZone();</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-java">Countly.instance.content.refreshContentZone()
</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.content.refreshContentZone();
</code></pre></div>
</div><div class="callout callout--info"><p>From version 26.8.1, the Android and iOS SDKs ask for the content of a journey right after the action that triggers it, when your server runs Countly 27.0.1 or later. You do not need to call the refresh function for these triggers. For details, see Content Triggers in the <a href="https://support.countly.com/hc/en-us/articles/360037754031" target="_blank" rel="noopener noreferrer">Android</a> and <a href="https://support.countly.com/hc/en-us/articles/360037753511" target="_blank" rel="noopener noreferrer">iOS</a> documentation.</p></div><p>For detailed information on content-related methods, you can refer to the Content Zone section in the <a href="https://support.countly.com/hc/en-us/sections/22001374296988" target="_blank" rel="noopener noreferrer">SDKs documentation</a> of your respective platform. For understanding the SDK-Server communication related to Journeys you can check this article:</p><div class="card-grid">
  <a href="https://support.countly.com/hc/en-us/articles/21551709869980#h_01K01WFE4CTA2HHTX7F1RA1CY7" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-solid fa-screwdriver-wrench"></em></div>
      <p class="card-text">How SDKs Work</p>
    </div>
  </a>
</div><p>For the full Content Zone reference, check the SDK documentation of your platform:</p><div class="card-grid three-cols">
  <a href="https://support.countly.com/hc/en-us/articles/360037754031#h_01J7191100003PJ0HZHYR8GS5B" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-brands fa-android"></em></div>
      <p class="card-text">Android</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNE3VRDTJHVCGCM3GABE" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-brands fa-swift"></em></div>
      <p class="card-text">Swift</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/360037753511#h_01J7191100003PJ0HZHYR8GS5B" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
            <path fill="currentColor" d="M 15 3 C 8.3845336 3 3 8.3845336 3 15 L 3 35 C 3 41.615466 8.3845336 47 15 47 L 35 47 C 41.615466 47 47 41.615466 47 35 L 47 15 C 47 8.3845336 41.615466 3 35 3 L 15 3 z M 15 5 L 35 5 C 40.534534 5 45 9.465466 45 15 L 45 35 C 45 40.534534 40.534534 45 35 45 L 15 45 C 9.4654664 45 5 40.534534 5 35 L 5 15 C 5 9.4654664 9.4654664 5 15 5 z M 11.615234 18.066406 C 10.912234 18.066406 10.394531 18.567563 10.394531 19.226562 C 10.394531 19.876563 10.912234 20.376953 11.615234 20.376953 C 12.318234 20.376953 12.837891 19.876562 12.837891 19.226562 C 12.837891 18.567562 12.318234 18.066406 11.615234 18.066406 z M 22.037109 18.636719 C 18.398109 18.636719 16.113281 21.18525 16.113281 25.28125 C 16.113281 29.36825 18.354109 31.933594 22.037109 31.933594 C 25.711109 31.933594 27.943359 29.35925 27.943359 25.28125 C 27.943359 21.19425 25.693109 18.637719 22.037109 18.636719 z M 34.966797 18.636719 C 32.198797 18.636719 30.351562 20.139437 30.351562 22.398438 C 30.351562 24.261437 31.397406 25.37025 33.691406 25.90625 L 35.326172 26.302734 C 37.005172 26.697734 37.744141 27.277141 37.744141 28.244141 C 37.744141 29.369141 36.583953 30.185547 35.001953 30.185547 C 33.306858 30.185547 32.128927 29.421639 31.960938 28.21875 L 30.007812 28.21875 C 30.148813 30.48675 32.037609 31.935547 34.849609 31.935547 C 37.855609 31.935547 39.736328 30.416234 39.736328 27.990234 C 39.736328 26.083234 38.6645 25.027875 36.0625 24.421875 L 34.666016 24.078125 C 33.014016 23.691125 32.345703 23.172578 32.345703 22.267578 C 32.345703 21.124578 33.383453 20.378906 34.939453 20.378906 C 36.416453 20.378906 37.434141 21.106391 37.619141 22.275391 L 39.535156 22.275391 C 39.421156 20.139391 37.541797 18.636719 34.966797 18.636719 z M 22.037109 20.472656 C 24.446109 20.472656 25.931641 22.33725 25.931641 25.28125 C 25.931641 28.20725 24.445109 30.097656 22.037109 30.097656 C 19.603109 30.097656 18.126953 28.20825 18.126953 25.28125 C 18.126953 22.33725 19.646109 20.473656 22.037109 20.472656 z M 10.675781 22.056641 L 10.675781 31.626953 L 12.556641 31.626953 L 12.556641 22.056641 L 10.675781 22.056641 z"></path></svg></div>
      <p class="card-text">iOS</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/360037441932#h_01JF7TA0TASABV8RSAX2PWYAZ8" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-brands fa-js"></em></div>
      <p class="card-text">Web</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/360037944212#h_01JDHWBTSH0SJXE2NKFN1ZX45G" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
            <path fill="currentColor" d="M 27 3 A 1.0001 1.0001 0 0 0 26.292969 3.2929688 L 5.2929688 24.292969 A 1.0001 1.0001 0 0 0 5.2929688 25.707031 L 11.292969 31.707031 A 1.0001 1.0001 0 0 0 12.707031 31.707031 L 39.707031 4.7070312 A 1.0001 1.0001 0 0 0 39 3 L 27 3 z M 27.414062 5 L 36.585938 5 L 12 29.585938 L 7.4140625 25 L 27.414062 5 z M 28 22 A 1.0001 1.0001 0 0 0 27.292969 22.292969 L 15.292969 34.292969 A 1.0001 1.0001 0 0 0 15.292969 35.707031 L 21.292969 41.707031 L 27.292969 47.707031 A 1.0001 1.0001 0 0 0 28 48 L 40 48 A 1.0001 1.0001 0 0 0 40.707031 46.292969 L 29.414062 35 L 40.707031 23.707031 A 1.0001 1.0001 0 0 0 40 22 L 28 22 z M 28.414062 24 L 37.585938 24 L 22 39.585938 L 17.414062 35 L 28.414062 24 z M 28 36.414062 L 37.585938 46 L 28.414062 46 L 23.414062 41 L 28 36.414062 z"></path></svg></div>
      <p class="card-text">Flutter</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/360037813231#h_01JJBY6PBD74SVR8X0FZ9BS6QA" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-brands fa-react"></em></div>
      <p class="card-text">React Native</p>
    </div>
  </a>
</div><h1 id="h_01_journeys_user_consent">User Consent</h1><p>If your app requires GDPR compliance or uses Countly's consent management feature, you must grant the relevant consents for Journeys to function. Engagement blocks rendered as in-app messages require the <code>content</code> consent. Engagement blocks rendered as surveys require the <code>feedback</code> consent. Without these consents, the SDK will not fetch or display Journey content for the user. The Web SDK has the <code>content</code> consent from version 26.8.0.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Android</span> <span class="tabs-link">iOS</span> <span class="tabs-link">Swift</span> <span class="tabs-link">Web</span> <span class="tabs-link">Flutter</span> <span class="tabs-link">React Native</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-java">// Give content consent during initialization
config.setConsentEnabled(new String[]{"content", "feedback"});

// Or after initialization
Countly.sharedInstance().consent().giveConsent(new String[]{"content", "feedback"});

// Revoke consent
Countly.sharedInstance().consent().removeConsent(new String[]{"content", "feedback"});</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-objectivec">// Give content consent during initialization
config.consents = @[CLYConsentContent, CLYConsentFeedback];

// Or after initialization
[Countly.sharedInstance giveConsentForFeatures:@[CLYConsentContent, CLYConsentFeedback]];

// Revoke consent
[Countly.sharedInstance cancelConsentForFeatures:@[CLYConsentContent, CLYConsentFeedback]];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift">// Give content consent during initialization
config.consents = [.content, .feedback]

// Or after initialization
Countly.shared.consent.giveConsent(for: [.content, .feedback])

// Revoke consent
Countly.shared.consent.cancelConsent(for: [.content, .feedback])</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">// Give content consent during initialization
Countly.init({ app_key: "APP_KEY", url: "https://YOUR_SERVER", require_consent: true });
Countly.add_consent(["content", "feedback"]);

// Revoke consent
Countly.remove_consent(["content", "feedback"]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-java">// Give content consent during initialization
config.setConsentEnabled([CountlyConsent.content, CountlyConsent.feedback]);

// Or after initialization
Countly.giveConsent([CountlyConsent.content, CountlyConsent.feedback]);

// Revoke consent
Countly.removeConsent([CountlyConsent.content, CountlyConsent.feedback]);</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">// Give content consent during initialization
countlyConfig.giveConsent(["content", "feedback"]);

// Or after initialization
Countly.giveConsent(["content", "feedback"]);

// Revoke consent
Countly.removeConsent(["content", "feedback"]);</code></pre></div>
</div><h3 id="h_01_marketing_vs_informative_journeys">Separating Marketing and Informative In-App Messages</h3><p>SDK consent acts as a channel-wide gate. When the <code>content</code> consent is not granted, no engagement blocks reach the user, including informative ones such as feature announcements or in-product onboarding. To deliver informative in-app messages to every user while reserving marketing messages for opted-in users, grant SDK consent unconditionally and segment journeys on the server through a custom user property.</p><ol>
<li data-list-item-id="ec359ce9e18b6c258b6a990631a5ea4d3">
<strong>Grant SDK consent unconditionally.</strong> Regardless of the user's marketing preference, grant the <code>content</code> consent (and <code>feedback</code> if you use survey-based engagement blocks). This keeps the user eligible to receive any engagement block, whether informative or marketing.</li>
<li data-list-item-id="e31b2e33d27edb1703b5bf08c066c4742">
<p><strong>Track the marketing preference as a custom user property.</strong> When the user accepts or declines marketing communications in your app, record that decision as a user property such as <code>marketing_consent</code>:</p>
<pre class="wysiwyg-code-block"><code class="language-java">// Android
Countly.sharedInstance().userProfile().setProperty("marketing_consent", "true");
Countly.sharedInstance().userProfile().save();</code></pre>
<p>Equivalent user-profile methods exist in every Countly SDK. See the User Profile section of the SDK documentation for your platform.</p>
</li>
<li data-list-item-id="ec56b347756fb8442bf58c65893062675">
<strong>Segment journeys in Countly.</strong> Use <code>marketing_consent</code> as a segmentation filter when configuring a journey:<ul>
<li data-list-item-id="e7025a3ee4c237ea32e49f6b27eb17403">
<strong>Informative journeys</strong> (feature announcements, onboarding nudges): no filter on <code>marketing_consent</code>, so every consented user is reachable.</li>
<li data-list-item-id="ea0a5e37a7090958baa94f904ce3e1003">
<strong>Marketing journeys</strong> (promotions, cross-sell): filter by <code>marketing_consent = "true"</code>, so only opted-in users receive them.</li>
</ul>
</li>
</ol><div class="callout callout--warning"><p>Set <code>marketing_consent</code> explicitly for every user during onboarding, even when the user skips the consent prompt. If the property is never recorded, those users may unintentionally pass through marketing filters depending on how the journey condition is configured.</p></div><p>For the full User Consent reference, check the SDK documentation of your platform:</p><div class="card-grid three-cols">
  <a href="https://support.countly.com/hc/en-us/articles/360037754031#h_01HAVQDM5V1ZB8ECYTH1SPR3Q7" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-brands fa-android"></em></div>
      <p class="card-text">Android</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNG0NBS8AT79SBJKK84Q" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-brands fa-swift"></em></div>
      <p class="card-text">Swift</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RSD3G39KNP8ZP9WD69" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
            <path fill="currentColor" d="M 15 3 C 8.3845336 3 3 8.3845336 3 15 L 3 35 C 3 41.615466 8.3845336 47 15 47 L 35 47 C 41.615466 47 47 41.615466 47 35 L 47 15 C 47 8.3845336 41.615466 3 35 3 L 15 3 z M 15 5 L 35 5 C 40.534534 5 45 9.465466 45 15 L 45 35 C 45 40.534534 40.534534 45 35 45 L 15 45 C 9.4654664 45 5 40.534534 5 35 L 5 15 C 5 9.4654664 9.4654664 5 15 5 z M 11.615234 18.066406 C 10.912234 18.066406 10.394531 18.567563 10.394531 19.226562 C 10.394531 19.876563 10.912234 20.376953 11.615234 20.376953 C 12.318234 20.376953 12.837891 19.876562 12.837891 19.226562 C 12.837891 18.567562 12.318234 18.066406 11.615234 18.066406 z M 22.037109 18.636719 C 18.398109 18.636719 16.113281 21.18525 16.113281 25.28125 C 16.113281 29.36825 18.354109 31.933594 22.037109 31.933594 C 25.711109 31.933594 27.943359 29.35925 27.943359 25.28125 C 27.943359 21.19425 25.693109 18.637719 22.037109 18.636719 z M 34.966797 18.636719 C 32.198797 18.636719 30.351562 20.139437 30.351562 22.398438 C 30.351562 24.261437 31.397406 25.37025 33.691406 25.90625 L 35.326172 26.302734 C 37.005172 26.697734 37.744141 27.277141 37.744141 28.244141 C 37.744141 29.369141 36.583953 30.185547 35.001953 30.185547 C 33.306858 30.185547 32.128927 29.421639 31.960938 28.21875 L 30.007812 28.21875 C 30.148813 30.48675 32.037609 31.935547 34.849609 31.935547 C 37.855609 31.935547 39.736328 30.416234 39.736328 27.990234 C 39.736328 26.083234 38.6645 25.027875 36.0625 24.421875 L 34.666016 24.078125 C 33.014016 23.691125 32.345703 23.172578 32.345703 22.267578 C 32.345703 21.124578 33.383453 20.378906 34.939453 20.378906 C 36.416453 20.378906 37.434141 21.106391 37.619141 22.275391 L 39.535156 22.275391 C 39.421156 20.139391 37.541797 18.636719 34.966797 18.636719 z M 22.037109 20.472656 C 24.446109 20.472656 25.931641 22.33725 25.931641 25.28125 C 25.931641 28.20725 24.445109 30.097656 22.037109 30.097656 C 19.603109 30.097656 18.126953 28.20825 18.126953 25.28125 C 18.126953 22.33725 19.646109 20.473656 22.037109 20.472656 z M 10.675781 22.056641 L 10.675781 31.626953 L 12.556641 31.626953 L 12.556641 22.056641 L 10.675781 22.056641 z"></path></svg></div>
      <p class="card-text">iOS</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/360037441932#h_01HABTQ439V9NNDDCW31XG086F" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-brands fa-js"></em></div>
      <p class="card-text">Web</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ77F3QXV695Z9DE6PJ" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
            <path fill="currentColor" d="M 27 3 A 1.0001 1.0001 0 0 0 26.292969 3.2929688 L 5.2929688 24.292969 A 1.0001 1.0001 0 0 0 5.2929688 25.707031 L 11.292969 31.707031 A 1.0001 1.0001 0 0 0 12.707031 31.707031 L 39.707031 4.7070312 A 1.0001 1.0001 0 0 0 39 3 L 27 3 z M 27.414062 5 L 36.585938 5 L 12 29.585938 L 7.4140625 25 L 27.414062 5 z M 28 22 A 1.0001 1.0001 0 0 0 27.292969 22.292969 L 15.292969 34.292969 A 1.0001 1.0001 0 0 0 15.292969 35.707031 L 21.292969 41.707031 L 27.292969 47.707031 A 1.0001 1.0001 0 0 0 28 48 L 40 48 A 1.0001 1.0001 0 0 0 40.707031 46.292969 L 29.414062 35 L 40.707031 23.707031 A 1.0001 1.0001 0 0 0 40 22 L 28 22 z M 28.414062 24 L 37.585938 24 L 22 39.585938 L 17.414062 35 L 28.414062 24 z M 28 36.414062 L 37.585938 46 L 28.414062 46 L 23.414062 41 L 28 36.414062 z"></path></svg></div>
      <p class="card-text">Flutter</p>
    </div>
  </a>
  <a href="https://support.countly.com/hc/en-us/articles/360037813231#h_01HAVQNJQTPBHA4HKBXA3SJG7Z" class="card-link" target="_blank" rel="noopener noreferrer">
    <div class="card">
      <div class="card-icon"><em class="fa-brands fa-react"></em></div>
      <p class="card-text">React Native</p>
    </div>
  </a>
</div>