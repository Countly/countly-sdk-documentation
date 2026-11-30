---
title: "Getting Started with SDKs"
id: 900000908046
url: https://support.countly.com/hc/en-us/articles/900000908046-Getting-Started-with-SDKs
section: "SDK Hub"
edited_at: 2026-11-24T18:45:06Z
---

<p>If you are new to Countly this the perfect place to start your SDK journey. Follow through this document to choose and setup an SDK and start sending data to your server.</p><h1 id="h_01H9QCP8G52MSJGQZCFGV0HMWM">Select an SDK</h1><p>Countly provides various functionalities through different SDKs targeted for mobile, web, desktop, and server-to-server use cases. You should start by selecting an SDK that fits your goals first:</p><figure class="wysiwyg-table" style="width: 100%;"><table class="browser-table table--color-header table--bordered wysiwyg-table-resized" style="margin-left: 0px; margin-right: auto;">
<colgroup>
<col style="width: 14%;">
<col style="width: 11%;">
<col style="width: 11%;">
<col style="width: 15%;">
<col style="width: 12%;">
<col style="width: 12%;">
<col style="width: 12%;">
<col style="width: 13%;">
</colgroup>
<thead><tr>
<th>SDK</th>
<th>Journeys</th>
<th>Analytics</th>
<th>Push Notifications</th>
<th>User Profiles</th>
<th>Crash Reports</th>
<th>A/B Testing</th>
<th>Feedback widgets</th>
</tr></thead>
<tbody>
<tr>
<td><strong>Swift</strong></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
</tr>
<tr>
<td><strong>iOS</strong></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
</tr>
<tr>
<td><strong>Android</strong></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
</tr>
<tr>
<td><strong>Web</strong></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
</tr>
<tr>
<td><strong>Node.js</strong></td>
<td>-</td>
<td><span style="color: #00CC00;">●</span></td>
<td>-</td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td>-</td>
</tr>
<tr>
<td><strong>React Native</strong></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
</tr>
<tr>
<td><strong>Flutter</strong></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
</tr>
<tr>
<td><strong>Windows </strong></td>
<td><span style="color: #CC0000;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td>-</td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #CC0000;">●</span></td>
<td><span style="color: #CC0000;">●</span></td>
</tr>
<tr>
<td><strong>C++</strong></td>
<td>-</td>
<td><span style="color: #00CC00;">●</span></td>
<td>-</td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #CC0000;">●</span></td>
</tr>
<tr>
<td><strong>Unity</strong></td>
<td><span style="color: #CC0000;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #CC0000;">●</span></td>
</tr>
<tr>
<td><strong>Java</strong></td>
<td>-</td>
<td><span style="color: #00CC00;">●</span></td>
<td>-</td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
</tr>
<tr>
<td><strong>GTM</strong></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td>-</td>
<td><span style="color: #CC0000;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #CC0000;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
</tr>
<tr>
<td><strong>Dart</strong></td>
<td><span style="color: #CC0000;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td>-</td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #CC0000;">●</span></td>
<td><span style="color: #CC0000;">●</span></td>
</tr>
<tr>
<td><strong>HarmonyOS</strong></td>
<td><span style="color: #CC0000;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #CC0000;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #00CC00;">●</span></td>
<td><span style="color: #CC0000;">●</span></td>
</tr>
</tbody>
</table></figure><h2 id="h_01M7794GFXTTVXW06201Y2YPS1">Choosing Between the Swift and iOS SDKs</h2><p>For Apple platforms, Countly has two SDKs: the <a href="https://support.countly.com/hc/en-us/articles/31734326636572" target="_blank" rel="noopener noreferrer">Swift SDK</a> and the <a href="https://support.countly.com/hc/en-us/articles/360037753511" target="_blank" rel="noopener noreferrer">iOS SDK</a>. Both support iOS and iPadOS 15, tvOS 15, watchOS 9, macOS 12, and visionOS 1, and both can be called from Swift and Objective-C. Pick the one that fits your app:</p><figure class="wysiwyg-table" style="width: 100%;"><table class="browser-table table--color-header table--bordered wysiwyg-table-resized" style="margin-left: 0px; margin-right: auto;">
<colgroup>
<col style="width: 22%;">
<col style="width: 39%;">
<col style="width: 39%;">
</colgroup>
<thead><tr>
<th></th>
<th>Swift SDK</th>
<th>iOS SDK</th>
</tr></thead>
<tbody>
<tr>
<td><strong>Written in</strong></td>
<td>Swift, with an Objective-C interface</td>
<td>Objective-C, callable from Swift</td>
</tr>
<tr>
<td><strong>Install with</strong></td>
<td>Swift Package Manager</td>
<td>Swift Package Manager, CocoaPods, Carthage, or the source files</td>
</tr>
<tr>
<td><strong>Only in this SDK</strong></td>
<td>An API grouped by feature, a SwiftUI modifier for view tracking, several instances in one app, and a request queue kept in SQLite, so a crash or a forced quit loses nothing</td>
<td>Application Performance Monitoring, and crash reporting through PLCrashReporter</td>
</tr>
<tr>
<td><strong>Best for</strong></td>
<td>New apps, apps built with Swift or SwiftUI, and apps that send data to more than one app key or server</td>
<td>Apps that already use it, that need Application Performance Monitoring or PLCrashReporter, or that install with CocoaPods or Carthage</td>
</tr>
</tbody>
</table></figure><p>Moving from the iOS SDK to the Swift SDK keeps the device ID, the cached remote config, and the queued requests. See <a href="https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNDCM89BGKGSEE14515T" target="_blank" rel="noopener noreferrer">Moving from the iOS SDK</a>.</p><p>Building with Flutter or React Native? Use that framework's SDK, which includes the iOS SDK.</p><h1 id="h_01HABSX9KX44C9SF48WRPQNCP3">Acquiring Your Application Key and Server URL</h1><p>For using an SDK you will need your Countly server URL and the app key of the Countly app you want to send data to:</p><p><strong>Acquiring the Application Key</strong></p><p><span style="font-weight: 400;">Also referred to as 'appKey' or 'app_key' as shorthand, the application key is used to identify the application for which the information will be gathered by the SDK. You receive this value by creating a new application in Countly and accessing it on its application management screen.</span></p><p><span style="font-weight: 400;"><strong>Note: </strong>Ensure you are using the App Key (found under <strong>Management -&gt; Applications</strong>) and not the API Key. Entering the API Key will not work.</span></p><figure class="wysiwyg-image"><img style="aspect-ratio: 1187/634;" src="https://support.countly.com/hc/article_attachments/24408114275612" width="1187" height="634"></figure><p><strong>Acquiring the Server URL</strong></p><p><span style="font-weight: 400;">This is the domain from which you are accessing your Countly server. </span><span style="font-weight: 400;">During your SDK initialization, you'll see a config parameter called 'url', 'server url,' or a similar value that you need to fill in while configuring the SDK. You have to fill that value with the IP or hostname of your server. For example, if you have Countly installed on 192.168.1.1, then inside the SDK, you will need to write </span><a href="https://192.168.1.1"><span style="font-weight: 400;">https://192.168.1.1</span></a><span style="font-weight: 400;"> , if the SSL configuration is complete, or </span><a href="http://192.168.1.1" target="_self" rel="undefined"><span style="font-weight: 400;">http://192.168.1.1</span></a><span style="font-weight: 400;"> if there is no SSL configuration.</span><span style="font-weight: 400;"> If there is a server name associated with your IP, that server name may also be used instead (e.g. </span><a href="https://countly.mycompany.com)." target="_self" rel="undefined"><span style="font-weight: 400;">https://countly.mycompany.com)</span></a><span style="font-weight: 400;">.</span></p><h1 id="h_01KD371S3WW1VEZY81DYC8A93J">Integrate an SDK</h1><p>After deciding on which SDK to use and acquiring your app key, now you should continue with a basic integration to make further implementation as smooth as possible. Quick access documentation is perfect for this task:</p><div class="card-grid"><div class="card">
<div class="card-icon"><a href="https://support.countly.com/hc/en-us/articles/21624628336028" target="_blank" rel="noopener noreferrer"><em class="fa-solid fa-puzzle-piece"></em></a></div>
<p class="card-text"><a class="card-link" href="https://support.countly.com/hc/en-us/articles/21624628336028" target="_blank" rel="noopener noreferrer">Integrate an SDK</a></p>
</div></div><h1 id="h_01KD37HD091GDJ639EA0HQ601S">Verify SDK-Server Connection</h1><p>After integrating an SDK into your project, when you open your application or visit your website you should start seeing data flow into your server. If you experience any problems at this step you can check out our Validation FAQ:</p><div class="card-grid"><div class="card">
<div class="card-icon"><a href="https://support.countly.com/hc/en-us/articles/21273428876700-How-to-Validate-Your-Countly-SDK-Integration" target="_blank" rel="noopener noreferrer"><em class="fa-solid fa-toolbox"></em></a></div>
<p class="card-text"><a class="card-link" href="https://support.countly.com/hc/en-us/articles/21273428876700-How-to-Validate-Your-Countly-SDK-Integration" target="_blank" rel="noopener noreferrer">Validate SDK Integration</a></p>
</div></div><h1 id="h_01KD387Z07QSCS6RFNKPW3ZMVM">Integration Strategy</h1><p>Is it better to create a unique event for each user action or a universal event will be better? How to track multiple users on a single device? To answer these and many more implementation questions like these we have an integration strategy guide to help you design your tracking strategy:</p><div class="card-grid"><div class="card">
<div class="card-icon"><a href="https://support.countly.com/hc/en-us/articles/900002198983-Integration-Strategy-Overview" target="_blank" rel="noopener noreferrer"><em class="fa-solid fa-chess"></em></a></div>
<p class="card-text"><a class="card-link" href="https://support.countly.com/hc/en-us/articles/900002198983-Integration-Strategy-Overview" target="_blank" rel="noopener noreferrer">Integration Strategy</a></p>
</div></div><h1 id="h_01KD387Z07HP5Y3QBBWBE726XE">Feel Free to Reach Out</h1><p>Do not forget to reach us out when you are in need. You can open a ticket if you are an Enterprise customer and for Countly Lite users (and for all Countliers) we have our Discord channel:</p><div class="card-grid"><div class="card">
<div class="card-icon"><a href="https://discord.gg/countly" target="_blank" rel="noopener noreferrer"><em class="fa-brands fa-discord"></em></a></div>
<p class="card-text"><a class="card-link" href="https://discord.gg/countly" target="_blank" rel="noopener noreferrer">Countly Discord Channel</a></p>
</div></div><style>
    .wysiwyg-table { overflow-x: auto !important; -webkit-overflow-scrolling: touch; display: block !important; }
    .browser-table { width: 100% !important; min-width: 500px; table-layout: fixed; border-collapse: separate; border-spacing: 0; border: none !important; outline: none !important; box-shadow: none !important; }
    .browser-table th { text-align: center; border: none !important; font-size: 14px !important; padding: 12px; background: #23ad6a; color: #ffffff; }
    .browser-table th:first-child { border-radius: 6px 0 0 0; }
    .browser-table th:last-child { border-radius: 0 6px 0 0; }
    .browser-table th + th { border-left: 1px solid rgba(255,255,255,0.3) !important; }
    .browser-table td { text-align: center; border-top: 1px solid #ddd !important; border-right: 1px solid #ddd !important; border-bottom: none !important; border-left: none !important; padding: 10px; font-size: 14px; color: #333; }
    .browser-table td:first-child { border-left: none !important; }
    .browser-table td:last-child { border-right: none !important; }
    @media (max-width: 640px) {
      .wysiwyg-table { overflow-x: auto; -webkit-overflow-scrolling: touch; }
      .browser-table { min-width: 600px; }
      .browser-table th, .browser-table td { padding: 10px 8px; font-size: 13px !important; }
    }
    .browser-table th code { color: #333; }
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