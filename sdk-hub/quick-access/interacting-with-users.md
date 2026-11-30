---
title: "Interacting with Users"
id: 21687198067484
url: https://support.countly.com/hc/en-us/articles/21687198067484-Interacting-with-Users
section: "Quick Access"
edited_at: 2026-11-11T09:31:05Z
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
  </style><div class="callout callout--info"><p>This integration guide includes selected snippets from the SDK spec documentation. For more detail, always check the spec documentation of your specific SDK.</p></div><p>Reach and engage your users directly through Countly’s interaction tools. Use Journeys to guide them with various personalized contents, Feedback Widgets to capture insights in real time, and Push Notifications to re-engage them with timely updates and offers. Together, these features help you create meaningful, targeted user experiences that drive engagement and retention.</p><div class="callout callout--info"><p>The Journeys and Feedback Widgets features are available in <a href="https://count.ly/enterprise-edition" target="_blank" rel="noopener noreferrer">Countly Enterprise</a> and as an add-on in <a href="https://countly.com/flex" target="_blank" rel="noopener noreferrer">Flex</a>.</p></div><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Web</span> <span class="tabs-link">Android</span> <span class="tabs-link">iOS</span> <span class="tabs-link">Swift</span> <span class="tabs-link">Flutter</span> <span class="tabs-link">React Native</span> <span class="tabs-link">Unity</span> <span class="tabs-link">Java</span> <span class="tabs-link">API Call</span>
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
</div><hr><h2 id="h_01K2F2E9JFGVB57A93J9QXPWEF">Journeys</h2><p>To understand how you can leverage Journeys in your dashboard, check the guide below:</p><div class="card-grid">
    <a href="https://support.countly.com/hc/en-us/articles/24680249071900" class="card-link" target="_blank" rel="noopener noreferrer">
      <div class="card">
        <div class="card-icon">
          <em class="fa-solid fa-book-open"></em>
        </div>
        <p class="card-text">Journeys Explained</p>
      </div>
    </a>
  </div><div class="automated-tab-item-generated-0 automated-tab-item-generated-1 automated-tab-item-generated-2 automated-tab-item-generated-3 automated-tab-item-generated-4 automated-tab-item-generated-5 automated-tab-item-generated-8"><p>To enable the Journeys feature:</p></div><div class="automated-tab-item-generated-0">
<div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre><code class="language-javascript javascript">Countly.q.push(() =&gt; { Countly.content.enterContentZone(); });

// or
Countly.q.push(['content.enterContentZone']);</code></pre></div>
<div class="tab is-hidden"><pre><code class="language-javascript javascript">Countly.content.enterContentZone();</code></pre></div>
</div>
<p>If you require consent (<code>require_consent</code>), also give the <code>content</code> consent. From Web SDK 26.8.0, the content zone waits until it is given:</p>
<pre><code class="language-javascript javascript">Countly.q.push(['add_consent', 'content']);</code></pre>
</div><div class="automated-tab-item-generated-1"><pre class="language-java">Countly.sharedInstance().contents().enterContentZone()</pre></div><div class="class automated-tab-item-generated-2"><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span><span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="language-objectivec">[Countly.sharedInstance.content enterContentZone];</pre></div>
<div class="tab is-hidden"><pre class="language-swift">Countly.sharedInstance().content().enterContentZone();</pre></div>
</div></div><div class="automated-tab-item-generated-3"><pre class="wysiwyg-code-block"><code class="language-swift">Countly.shared.content.enterContentZone()</code></pre></div><div class="automated-tab-item-generated-4"><pre class="language-java">Countly.instance.content.enterContentZone()</pre></div><div class="automated-tab-item-generated-5"><pre class="language-javascript">Countly.content.enterContentZone()</pre></div><div class="automated-tab-item-generated-6"><p>Not supported.</p></div><div class="automated-tab-item-generated-7"><p>Not supported.</p></div><div class="automated-tab-item-generated-8">
<pre class="language-bash">curl --request POST \
  --url 'https://YOUR_SERVER/o/sdk/content' \
  --header 'Accept: application/json' \
  --header 'Content-Type: application/x-www-form-urlencoded' \
  --data 'app_key=APP_KEY' \
  --data 'device_id=DEVICE_ID' \ 
  --data 'sdk_name=SDK_NAME' \
  --data 'sdk_version=SDK_VERSION' \
  --data 'av=APP_VERSION' \
  --data 'timestamp=TIMESTAMP' \
  --data 'hour=HOUR' \
  --data 'dow=DAYOFTHEWEEK' \
  --data 'tz=TIMEZONE' \
  --data 'resolution={"l":{"w":WIDTH_DP,"h":HEIGHT_DP},"p":{"w":WIDTH_DP,"h":HEIGHT_DP}}' \ # "l": landscape, "p": portrait
  --data 'la=ISO_LANGUAGE_CODE' \
  --data 'dt=DEVICE_TYPE' #[console, mobile, tablet, smarttv, wearable, embedded, desktop]</pre>
<p>You should expect the responses to be:</p>
<pre class="language-bash"># 200
{
  "html": "CONTENT_URL_TO_BE_SHOWN_WITH_WEBVIEW",
  "geo": {
    "l": {  // Landscape layout in DP
      "x": LANDSCAPE_X_DP,
      "y": LANDSCAPE_Y_DP,
      "w": LANDSCAPE_WIDTH_DP,
      "h": LANDSCAPE_HEIGHT_DP
    },
    "p": {  // Portrait layout in DP
      "x": PORTRAIT_X_DP,
      "y": PORTRAIT_Y_DP,
      "w": PORTRAIT_WIDTH_DP,
      "h": PORTRAIT_HEIGHT_DP
    }
  }
}

# 200 - No content
{
  "result": "No content block found!"
}</pre>
</div><p class="automated-tab-item-generated-0 automated-tab-item-generated-1 automated-tab-item-generated-2 automated-tab-item-generated-3 automated-tab-item-generated-4 automated-tab-item-generated-5">If you want to learn more about the feature integration and settings, have a look at the SDK documentation below:</p><div class="automated-tab-item-generated-0">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037441932#h_01JF7TA0TASABV8RSAX2PWYAZ8" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-js"></em>
          </div>
          <p class="card-text">Content Zone</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-1">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037754031#h_01J7191100003PJ0HZHYR8GS5B" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-android"></em>
          </div>
          <p class="card-text">Content Zone</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-2">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037753511#h_01J7191100003PJ0HZHYR8GS5B" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M 15 3 C 8.3845336 3 3 8.3845336 3 15 L 3 35 C 3 41.615466 8.3845336 47 15 47 L 35 47 C 41.615466 47 47 41.615466 47 35 L 47 15 C 47 8.3845336 41.615466 3 35 3 L 15 3 z M 15 5 L 35 5 C 40.534534 5 45 9.465466 45 15 L 45 35 C 45 40.534534 40.534534 45 35 45 L 15 45 C 9.4654664 45 5 40.534534 5 35 L 5 15 C 5 9.4654664 9.4654664 5 15 5 z M 11.615234 18.066406 C 10.912234 18.066406 10.394531 18.567563 10.394531 19.226562 C 10.394531 19.876563 10.912234 20.376953 11.615234 20.376953 C 12.318234 20.376953 12.837891 19.876562 12.837891 19.226562 C 12.837891 18.567562 12.318234 18.066406 11.615234 18.066406 z M 22.037109 18.636719 C 18.398109 18.636719 16.113281 21.18525 16.113281 25.28125 C 16.113281 29.36825 18.354109 31.933594 22.037109 31.933594 C 25.711109 31.933594 27.943359 29.35925 27.943359 25.28125 C 27.943359 21.19425 25.693109 18.637719 22.037109 18.636719 z M 34.966797 18.636719 C 32.198797 18.636719 30.351562 20.139437 30.351562 22.398438 C 30.351562 24.261437 31.397406 25.37025 33.691406 25.90625 L 35.326172 26.302734 C 37.005172 26.697734 37.744141 27.277141 37.744141 28.244141 C 37.744141 29.369141 36.583953 30.185547 35.001953 30.185547 C 33.306858 30.185547 32.128927 29.421639 31.960938 28.21875 L 30.007812 28.21875 C 30.148813 30.48675 32.037609 31.935547 34.849609 31.935547 C 37.855609 31.935547 39.736328 30.416234 39.736328 27.990234 C 39.736328 26.083234 38.6645 25.027875 36.0625 24.421875 L 34.666016 24.078125 C 33.014016 23.691125 32.345703 23.172578 32.345703 22.267578 C 32.345703 21.124578 33.383453 20.378906 34.939453 20.378906 C 36.416453 20.378906 37.434141 21.106391 37.619141 22.275391 L 39.535156 22.275391 C 39.421156 20.139391 37.541797 18.636719 34.966797 18.636719 z M 22.037109 20.472656 C 24.446109 20.472656 25.931641 22.33725 25.931641 25.28125 C 25.931641 28.20725 24.445109 30.097656 22.037109 30.097656 C 19.603109 30.097656 18.126953 28.20825 18.126953 25.28125 C 18.126953 22.33725 19.646109 20.473656 22.037109 20.472656 z M 10.675781 22.056641 L 10.675781 31.626953 L 12.556641 31.626953 L 12.556641 22.056641 L 10.675781 22.056641 z"></path></svg>
          </div>
          <p class="card-text">Content Zone</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-3">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNE3VRDTJHVCGCM3GABE" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-swift"></em>
          </div>
          <p class="card-text">Content Zone</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-4">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037944212#h_01JDHWBTSH0SJXE2NKFN1ZX45G" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M 27 3 A 1.0001 1.0001 0 0 0 26.292969 3.2929688 L 5.2929688 24.292969 A 1.0001 1.0001 0 0 0 5.2929688 25.707031 L 11.292969 31.707031 A 1.0001 1.0001 0 0 0 12.707031 31.707031 L 39.707031 4.7070312 A 1.0001 1.0001 0 0 0 39 3 L 27 3 z M 27.414062 5 L 36.585938 5 L 12 29.585938 L 7.4140625 25 L 27.414062 5 z M 28 22 A 1.0001 1.0001 0 0 0 27.292969 22.292969 L 15.292969 34.292969 A 1.0001 1.0001 0 0 0 15.292969 35.707031 L 21.292969 41.707031 L 27.292969 47.707031 A 1.0001 1.0001 0 0 0 28 48 L 40 48 A 1.0001 1.0001 0 0 0 40.707031 46.292969 L 29.414062 35 L 40.707031 23.707031 A 1.0001 1.0001 0 0 0 40 22 L 28 22 z M 28.414062 24 L 37.585938 24 L 22 39.585938 L 17.414062 35 L 28.414062 24 z M 28 36.414062 L 37.585938 46 L 28.414062 46 L 23.414062 41 L 28 36.414062 z"></path></svg>
          </div>
          <p class="card-text">Content Zone</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-5">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037813231#h_01JJBY6PBD74SVR8X0FZ9BS6QA" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-react"></em>
          </div>
          <p class="card-text">Content Zone</p>
        </div>
      </a>
    </div>
  </div><h2 id="h_01K2F2EG26JA3TGJY22P7D46R9">Feedback Widgets</h2><p>To understand how you can leverage Feedback Widgets in your dashboard, check the guide below:</p><div class="card-grid">
    <a href="https://support.countly.com/hc/en-us/articles/4652903481753" class="card-link cv-until-26.01" target="_blank" rel="noopener noreferrer">
      <div class="card cv-until-26.01">
        <div class="card-icon">
          <em class="fa-solid fa-book-open"></em>
        </div>
        <p class="card-text">Feedback Overview</p>
      </div>
    </a>
    <a href="https://support.countly.com/hc/en-us/articles/30537166942620" class="card-link cv-since-27.0" target="_blank" rel="noopener noreferrer">
      <div class="card cv-since-27.0">
        <div class="card-icon">
          <em class="fa-solid fa-book-open"></em>
        </div>
        <p class="card-text">Survey Campaigns</p>
      </div>
    </a>
  </div><div class="automated-tab-item-generated-0 automated-tab-item-generated-1 automated-tab-item-generated-2 automated-tab-item-generated-3 automated-tab-item-generated-4 automated-tab-item-generated-5 automated-tab-item-generated-8"><p>To show a Feedback Widget according to its name, tag, ID or just the type (with no param):</p></div><div class="automated-tab-item-generated-0"><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span><span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre><code class="language-javascript javascript">// default no param use to show first available widget
Countly.q.push(() =&gt; { Countly.feedback.showNPS(); });
Countly.q.push(() =&gt; { Countly.feedback.showSurvey(); });
Countly.q.push(() =&gt; { Countly.feedback.showRating(); });
        
// or
Countly.q.push(() =&gt; { Countly.feedback.showNPS("nameTagOrID"); });
Countly.q.push(() =&gt; { Countly.feedback.showSurvey("nameTagOrID"); });
Countly.q.push(() =&gt; { Countly.feedback.showRating("nameTagOrID"); });

// or
Countly.q.push(["feedback.showNPS", "nameTagOrID"]);
Countly.q.push(["feedback.showSurvey", "nameTagOrID"]);
Countly.q.push(["feedback.showRating", "nameTagOrID"]);</code></pre></div>
<div class="tab is-hidden"><pre><code class="language-javascript javascript">// default no param use to show first available widget
Countly.feedback.showNPS();
Countly.feedback.showSurvey();
Countly.feedback.showRating();
        
// or
Countly.feedback.showNPS("nameTagOrID");
Countly.feedback.showSurvey("nameTagOrID");
Countly.feedback.showRating("nameTagOrID");</code></pre></div>
</div></div><div class="automated-tab-item-generated-1"><pre class="language-java">// easiest way to show first available widget
Countly.sharedInstance().feedback().presentNPS(Context context)
Countly.sharedInstance().feedback().presentRating(Context context)
Countly.sharedInstance().feedback().presentSurvey(Context context)

// or
Countly.sharedInstance().feedback().presentNPS(Context context, String nameIDorTag)
Countly.sharedInstance().feedback().presentRating(Context context, String nameIDorTag)
Countly.sharedInstance().feedback().presentSurvey(Context context, String nameIDorTag)</pre></div><div class="automated-tab-item-generated-2"><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span><span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="language-objectivec">// easiest way to show first available widget
[Countly.sharedInstance.feedback presentNPS];
[Countly.sharedInstance.feedback presentSurvey];
[Countly.sharedInstance.feedback presentRating];

// or        
[Countly.sharedInstance.feedback presentNPS:@"nameIDorTag"];
[Countly.sharedInstance.feedback presentSurvey:@"nameIDorTag"];
[Countly.sharedInstance.feedback presentRating:@"nameIDorTag"];   </pre></div>
<div class="tab is-hidden"><pre class="language-swift">// easiest way to show first available widget
Countly.sharedInstance().feedback().presentNPS()
Countly.sharedInstance().feedback().presentSurvey()
Countly.sharedInstance().feedback().presentRating()

// or
Countly.sharedInstance().feedback().presentNPS("nameIDorTag")
Countly.sharedInstance().feedback().presentSurvey("nameIDorTag")
Countly.sharedInstance().feedback().presentRating("nameIDorTag")</pre></div>
</div></div><div class="automated-tab-item-generated-3"><pre class="wysiwyg-code-block"><code class="language-swift">// show the first available widget
Countly.shared.feedback.presentNPS()
Countly.shared.feedback.presentSurvey()
Countly.shared.feedback.presentRating()

// or show a widget by its name, ID, or tag
Countly.shared.feedback.presentNPS("nameIDorTag")
Countly.shared.feedback.presentSurvey("nameIDorTag")
Countly.shared.feedback.presentRating("nameIDorTag")</code></pre></div><div class="automated-tab-item-generated-4"><pre class="language-java">Countly.instance.feedback.presentNPS([String? nameIDorTag, FeedbackCallback? feedbackCallback])
Countly.instance.feedback.presentRating([String? nameIDorTag, FeedbackCallback? feedbackCallback])
Countly.instance.feedback.presentSurvey([String? nameIDorTag, FeedbackCallback? feedbackCallback])</pre></div><div class="automated-tab-item-generated-5"><pre class="language-javascript">// easiest way to show first available widget
Countly.feedback.presentNPS();
Countly.feedback.presentSurvey();
Countly.feedback.presentRating();

// or
Countly.feedback.presentNPS("nameTagOrID", () =&gt; {
  console.log("Widget shown");
}, () =&gt; {
  console.log("Widget closed");
});
Countly.feedback.presentSurvey("nameTagOrID");
Countly.feedback.presentRating("nameTagOrID");</pre></div><div class="automated-tab-item-generated-6"><p>Not supported.</p></div><div class="automated-tab-item-generated-7">
<p>The Java SDK does not provide a built-in presentation mechanism. Instead, it returns a generated URL, which you can display using a WebView implementation.</p>
<pre class="language-java">Countly.instance().feedback().constructFeedbackWidgetUrl(chosenWidget, (constructedUrl, error) - {
  // handle error and the constructed url
});
</pre>
</div><div class="automated-tab-item-generated-8">
<pre class="language-bash">curl --request POST \
  --url 'https://YOUR_SERVER/o/sdk' \
  --header 'Accept: application/json' \
  --header 'Content-Type: application/x-www-form-urlencoded' \
  --data 'app_key=APP_KEY' \
  --data 'device_id=DEVICE_ID' \
  --data 'method=feedback' \
  --data 'sdk_name=SDK_NAME' \
  --data 'sdk_version=SDK_VERSION' \
  --data 'av=APP_VERSION' \
  --data 'timestamp=TIMESTAMP' \
  --data 'hour=HOUR' \
  --data 'dow=DAYOFTHEWEEK'</pre>
<p>You should expect the responses to be:</p>
<pre class="language-bash"># 200
{
  "result": [
    {
      "_id": "WIDGET_ID",
      "type": "WIDGET_TYPE",  # [rating, nps, survey]
      "name": "WIDGET_NAME",
      "wv": "WIDGET_VERSION", 
      "tg": ["TAGS"],
      ...
    },
    ...
  ]
}


# 200 - No widget
{
  "result": []
}</pre>
<p>This call fetches all available feedback widgets from the server. The widget to be presented can be filtered from the result array.</p>
<p>To present a feedback widget, you can generate a URL and display it inside a WebView.</p>
<pre class="language-bash">https://YOUR_SERVER/feedback/{WIDGET_TYPE}?widget_id={WIDGET_ID}&amp;device_id={DEVICE_ID}&amp;app_key={APP_KEY}&amp;sdk_version={SDK_VERSION}&amp;sdk_name={SDK_NAME}&amp;platform={PLATFORM}&amp;custom={"tc":1,"rw":1,"xb":1} #platform: [android, ios, web, desktop]</pre>
<p>More information about feedback widgets can be found <a href="https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide#01H821RTQ689TVKC3WBTZ610X7">here</a>.</p>
</div><p class="automated-tab-item-generated-0 automated-tab-item-generated-1 automated-tab-item-generated-2 automated-tab-item-generated-3 automated-tab-item-generated-4 automated-tab-item-generated-5 automated-tab-item-generated-7">If you want to learn more about the feature integration and settings, have a look at the SDK documentation below:</p><div class="automated-tab-item-generated-0">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037441932#h_01HABTQ438JABXJNTKRC4T9QXV" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-js"></em>
          </div>
          <p class="card-text">Feedback Widgets</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-1">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037754031#01HC29WEYDQWW3351APKG4219Q" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-android"></em>
          </div>
          <p class="card-text">Feedback Widgets</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-2">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RRN4E332BBZ3TVDDPF" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M 15 3 C 8.3845336 3 3 8.3845336 3 15 L 3 35 C 3 41.615466 8.3845336 47 15 47 L 35 47 C 41.615466 47 47 41.615466 47 35 L 47 15 C 47 8.3845336 41.615466 3 35 3 L 15 3 z M 15 5 L 35 5 C 40.534534 5 45 9.465466 45 15 L 45 35 C 45 40.534534 40.534534 45 35 45 L 15 45 C 9.4654664 45 5 40.534534 5 35 L 5 15 C 5 9.4654664 9.4654664 5 15 5 z M 11.615234 18.066406 C 10.912234 18.066406 10.394531 18.567563 10.394531 19.226562 C 10.394531 19.876563 10.912234 20.376953 11.615234 20.376953 C 12.318234 20.376953 12.837891 19.876562 12.837891 19.226562 C 12.837891 18.567562 12.318234 18.066406 11.615234 18.066406 z M 22.037109 18.636719 C 18.398109 18.636719 16.113281 21.18525 16.113281 25.28125 C 16.113281 29.36825 18.354109 31.933594 22.037109 31.933594 C 25.711109 31.933594 27.943359 29.35925 27.943359 25.28125 C 27.943359 21.19425 25.693109 18.637719 22.037109 18.636719 z M 34.966797 18.636719 C 32.198797 18.636719 30.351562 20.139437 30.351562 22.398438 C 30.351562 24.261437 31.397406 25.37025 33.691406 25.90625 L 35.326172 26.302734 C 37.005172 26.697734 37.744141 27.277141 37.744141 28.244141 C 37.744141 29.369141 36.583953 30.185547 35.001953 30.185547 C 33.306858 30.185547 32.128927 29.421639 31.960938 28.21875 L 30.007812 28.21875 C 30.148813 30.48675 32.037609 31.935547 34.849609 31.935547 C 37.855609 31.935547 39.736328 30.416234 39.736328 27.990234 C 39.736328 26.083234 38.6645 25.027875 36.0625 24.421875 L 34.666016 24.078125 C 33.014016 23.691125 32.345703 23.172578 32.345703 22.267578 C 32.345703 21.124578 33.383453 20.378906 34.939453 20.378906 C 36.416453 20.378906 37.434141 21.106391 37.619141 22.275391 L 39.535156 22.275391 C 39.421156 20.139391 37.541797 18.636719 34.966797 18.636719 z M 22.037109 20.472656 C 24.446109 20.472656 25.931641 22.33725 25.931641 25.28125 C 25.931641 28.20725 24.445109 30.097656 22.037109 30.097656 C 19.603109 30.097656 18.126953 28.20825 18.126953 25.28125 C 18.126953 22.33725 19.646109 20.473656 22.037109 20.472656 z M 10.675781 22.056641 L 10.675781 31.626953 L 12.556641 31.626953 L 12.556641 22.056641 L 10.675781 22.056641 z"></path></svg>
          </div>
          <p class="card-text">Feedback Widgets</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-3">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNFQ163TKXSDX07GAA4G" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-swift"></em>
          </div>
          <p class="card-text">Feedback Widgets</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-4">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ71TKNV8BD6Q0F4P8H" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M 27 3 A 1.0001 1.0001 0 0 0 26.292969 3.2929688 L 5.2929688 24.292969 A 1.0001 1.0001 0 0 0 5.2929688 25.707031 L 11.292969 31.707031 A 1.0001 1.0001 0 0 0 12.707031 31.707031 L 39.707031 4.7070312 A 1.0001 1.0001 0 0 0 39 3 L 27 3 z M 27.414062 5 L 36.585938 5 L 12 29.585938 L 7.4140625 25 L 27.414062 5 z M 28 22 A 1.0001 1.0001 0 0 0 27.292969 22.292969 L 15.292969 34.292969 A 1.0001 1.0001 0 0 0 15.292969 35.707031 L 21.292969 41.707031 L 27.292969 47.707031 A 1.0001 1.0001 0 0 0 28 48 L 40 48 A 1.0001 1.0001 0 0 0 40.707031 46.292969 L 29.414062 35 L 40.707031 23.707031 A 1.0001 1.0001 0 0 0 40 22 L 28 22 z M 28.414062 24 L 37.585938 24 L 22 39.585938 L 17.414062 35 L 28.414062 24 z M 28 36.414062 L 37.585938 46 L 28.414062 46 L 23.414062 41 L 28 36.414062 z"></path></svg>
          </div>
          <p class="card-text">Feedback Widgets</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-5">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037813231#h_01HAVQNJQS2ZB1K5WM9YA34TX9" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-react"></em>
          </div>
          <p class="card-text">Feedback Widgets</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-7">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037813891#01HD3Q7MES8WBFJXDP7CP6E5V2" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-java"></em>
          </div>
          <p class="card-text">Feedback Widgets</p>
        </div>
      </a>
    </div>
  </div><h2 id="h_01K2F2EMKG201XHX70BQD2WT74">Push Notifications</h2><p>To understand how you can leverage Push Notifications in your dashboard, check the guide below:</p><div class="card-grid">
    <a href="https://support.countly.com/hc/en-us/articles/26412512035484" class="card-link" target="_blank" rel="noopener noreferrer">
      <div class="card">
        <div class="card-icon">
          <em class="fa-solid fa-bell"></em>
        </div>
        <p class="card-text">Push Notification Introduction</p>
      </div>
    </a>
  </div><div class="automated-tab-item-generated-0">
<p>Countly Web SDK 26.8.0 and later supports web push notifications on websites served over HTTPS. Serve a copy of <code>countly_sw.js</code> (from the SDK package) on your site, by default at <code>/countly_sw.js</code>, and give the SDK the VAPID public key of your app:</p>
<div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Asynchronous</span> <span class="tabs-link">Synchronous</span>
</div>
<div class="tab"><pre><code class="language-javascript javascript">// in your Countly init script
Countly.push_vapid_public_key = "VAPID_PUBLIC_KEY";

// in the click handler of your "Enable notifications" button, once the SDK has loaded
Countly.enable_push_notifications();</code></pre></div>
<div class="tab is-hidden"><pre><code class="language-javascript javascript">Countly.init({
  app_key: "APP_KEY",
  url: "SERVER_URL",
  push_vapid_public_key: "VAPID_PUBLIC_KEY"
});

// in the click handler of your "Enable notifications" button
Countly.enable_push_notifications();</code></pre></div>
</div>
<p>Browsers show the permission prompt only while handling a click or tap, so call <code>enable_push_notifications</code> directly in the click handler, not through <code>Countly.q</code>.</p>
<p>For Push Notification setup you should check <a href="https://support.countly.com/hc/en-us/articles/360037441932#h_01M4ZQ05C809PYFR85MGEMETK9" target="_blank" rel="noopener noreferrer">here</a>.</p>
</div><div class="automated-tab-item-generated-1">
<p>Countly SDK supports FCM and Huawei Push Kit as push notification service providers.</p>
<pre class="language-java">CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this).setProvider(Countly.CountlyMessagingProvider.FCM); // or HMS
CountlyPush.init(countlyConfigPush);</pre>
<p>For Push Notification setup you should check <a href="https://support.countly.com/hc/en-us/articles/360037754031-Android#h_01HAVQDM5TNGS4ZR4109W4S5TK" target="_blank" rel="noopener noreferrer">here</a>.</p>
</div><div class="automated-tab-item-generated-2">
<div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="language-objectivec">#import "Countly.h"

- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary *)launchOptions
{
  //Start Countly with CLYPushNotifications feature as follows
  CountlyConfig* config = CountlyConfig.new;
  config.appKey = @"APP_KEY";
  config.host = @"https://SERVER_URL";
  config.features = @[CLYPushNotifications];
  //config.pushTestMode = CLYPushTestModeDevelopment;
  [Countly.sharedInstance startWithConfig:config];


  //Ask for user's permission for Push Notifications (not necessarily here)
  //You can do this later at any point in the app after starting Countly
  [Countly.sharedInstance askForNotificationPermission];

  // your code

  return YES;
}</pre></div>
<div class="tab is-hidden"><pre class="language-swift">func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplicationLaunchOptionsKey: Any]?) -&gt; Bool
{
  //Start Countly with CLYPushNotifications feature as follows
  let config: CountlyConfig = CountlyConfig()
  config.appKey = "APP_KEY"
  config.host = "https://SERVER_URL"
  config.features = [CLYPushNotifications]
  //config.pushTestMode = CLYPushTestModeDevelopment
  Countly.sharedInstance().start(with: config)

  //Ask for user's permission for Push Notifications (not necessarily here)
  //You can do this later at any point in the app after starting Countly
  Countly.sharedInstance().askForNotificationPermission()

  // your code

  return true
}</pre></div>
</div>
<p>For Push Notification setup you should check <a href="https://support.countly.com/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS#h_01HAVHW0RQD3WBN560GAKTB77T" target="_blank" rel="noopener noreferrer">here</a>.</p>
</div><div class="automated-tab-item-generated-3">
<pre class="wysiwyg-code-block"><code class="language-swift">import Countly

let config = CountlyConfig(appKey: "APP_KEY", host: "https://SERVER_URL")
config.features = [.pushNotifications]
// config.pushTestMode = .development
Countly.shared.start(with: config)

// ask for the user's permission, here or later in the app
Countly.shared.push.askForNotificationPermission()</code></pre>
<p>For the push notification setup, check <a href="https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNEVMYZF3H97C1CFEYEN" target="_blank" rel="noopener noreferrer">here</a>.</p>
</div><div class="automated-tab-item-generated-4">
<pre class="language-java">// Set messaging mode to your need before init
Countly.pushTokenType(Countly.messagingMode["TEST"]);

// This method will ask for permission, enables push notification and send push token to countly server
Countly.askForNotificationPermission();

// for handling received notification
Countly.onNotification((String notification) {
  // ...
});</pre>
<p>For Push Notification setup you should check <a href="https://support.countly.com/hc/en-us/articles/360037944212-Flutter#h_01H930GAQ6K5T1NRS29Z3Y8WSY" target="_blank" rel="noopener noreferrer">here</a>.</p>
</div><div class="automated-tab-item-generated-5">
<pre class="language-javascript">// set messaging mode to your need before init
countlyConfig.setPushTokenType(Countly.messagingMode.DEVELOPMENT);

// after init to ask for permission and enable the feature  
Countly.askForNotificationPermission();</pre>
<p>For Push Notification setup you should check <a href="https://support.countly.com/hc/en-us/articles/360037813231-React-Native-Bridge#01JJ4DBW377XGBDH1A3YZ4AYNJ" target="_blank" rel="noopener noreferrer">here</a>.</p>
</div><div class="automated-tab-item-generated-6">
<pre class="language-javascript">// set messaging mode for your need before init
.SetNotificationMode(TestMode.AndroidTestToken);</pre>
<p>For Push Notification setup you should check <a href="https://support.countly.com/hc/en-us/articles/360037813851-Unity#h_01HABTZ3157PQZHXH7YT210DJQ" target="_blank" rel="noopener noreferrer">here</a>.</p>
</div><div class="automated-tab-item-generated-7"><p>Not supported.</p></div><div class="automated-tab-item-generated-8">
<p>Push notifications are platform-specific, and not all platforms support them. iOS, Android and web browsers are supported. To use this feature, a platform-specific token must be reported to the server (for web, <code>web_token</code> is the browser's push subscription as a URL-encoded JSON string, sent with <code>token_provider=WEB</code>):</p>
<pre class="language-bash">curl --request GET \
  --url 'https://YOUR_SERVER/i?token_session=1&amp;{android_token=ANDROID_PUSH_TOKEN or ios_token=IOS_PUSH_TOKEN or web_token=WEB_PUSH_SUBSCRIPTION_JSON&amp;token_provider=WEB}&amp;app_key=APP_KEY&amp;device_id=DEVICE_ID&amp;sdk_name=SDK_NAME&amp;sdk_version=SDK_VERSION&amp;av=APP_VERSION&amp;timestamp=TIMESTAMP&amp;hour=HOUR&amp;dow=DAYOFTHEWEEK&amp;tz=TIMEZONE' \
  --header 'Accept: application/json'</pre>
<p>You should expect the responses to be:</p>
<pre class="language-bash"># 200
{
  "result": "Success"
}</pre>
<p>More information about the request calls can be found <a href="https://api.count.ly/api/core/bulk/ingestion#push-cly_push_action-and-cly_push_sent">here</a> and the feature can be found <a href="https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide#01H821RTQ4N0QMR49CM619Z3ZE">here</a>.</p>
</div>