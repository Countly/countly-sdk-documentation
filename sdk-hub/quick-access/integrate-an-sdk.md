---
title: "Integrate an SDK"
id: 21624628336028
url: https://support.countly.com/hc/en-us/articles/21624628336028-Integrate-an-SDK
section: "Quick Access"
edited_at: 2026-11-30T08:57:15Z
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
  </style><div class="callout callout--info"><p>This integration guide includes selected snippets from the SDK spec documentation. For more detail, always check the spec documentation of your specific SDK.</p></div><p>Select an SDK:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Web</span> <span class="tabs-link">Android</span> <span class="tabs-link">iOS</span> <span class="tabs-link">Swift</span> <span class="tabs-link">Node</span> <span class="tabs-link">Flutter</span> <span class="tabs-link">Dart</span> <span class="tabs-link">React Native</span> <span class="tabs-link">HarmonyOS</span> <span class="tabs-link">Windows</span> <span class="tabs-link">Unity</span> <span class="tabs-link">Java</span> <span class="tabs-link">C++</span> <span class="tabs-link">GTM</span> <span class="tabs-link">API Call</span>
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
</div><hr><h2 id="h_01K38WE3ZX6QHZQSR1MPCV4Y9H">Adding SDK to Your Project</h2><div class="automated-tab-item-generated-0">
<p><span style="font-weight: 400;">To track your web pages (SPA, MPA or mobile applications that consist of HTML5 views) and browser extensions, you can use Countly Web SDK. Countly can run with all browsers that supports ECMAScript 5.</span></p>
<p>Use one of these methods to add it to your project:</p>
<div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">From Server</span> <span class="tabs-link">npm</span> <span class="tabs-link">yarn</span> <span class="tabs-link">CDN</span> <span class="tabs-link">Github</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-bash">https://yourcountlydomain/sdk/web/countly.min.js</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-bash">npm install countly-sdk-web</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-bash">yarn add countly-sdk-web</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-bash"># latest non minified
<a href="https://cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.js" target="_blank" rel="noopener noreferrer">cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.js</a>

# latest minified
<a href="https://cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.min.js" target="_blank" rel="noopener noreferrer">cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.min.js</a>
      
# 26.8.0 non minified
<a href="https://cdn.jsdelivr.net/npm/countly-sdk-web@26.8.0/lib/countly.js" target="_blank" rel="noopener noreferrer">cdn.jsdelivr.net/npm/countly-sdk-web@26.8.0/lib/countly.js</a>

# 26.8.0 minified (JSDelivr or Cloudflare)
<a href="https://cdn.jsdelivr.net/npm/countly-sdk-web@26.8.0/lib/countly.min.js" target="_blank" rel="noopener noreferrer">cdn.jsdelivr.net/npm/countly-sdk-web@26.8.0/lib/countly.min.js</a> 
# or
<a href="https://cdnjs.cloudflare.com/ajax/libs/countly-sdk-web/26.8.0/countly.min.js" target="_blank" rel="noopener noreferrer">cdnjs.cloudflare.com/ajax/libs/countly-sdk-web/26.8.0/countly.min.js</a></code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-bash"><a href="https://github.com/Countly/countly-sdk-web/tree/master/lib">countly.min.js</a></code></pre></div>
</div>
</div><div class="automated-tab-item-generated-1">
<p><span style="font-weight: 400;">To track your mobile Android applications you can use Countly Android SDK. Countly Android SDK requires a minimum Android version of 5.0 (API Level 21).</span></p>
<p>Add the Countly Maven repository to the <code>dependencyResolutionManagement</code> block of your <code>settings.gradle</code> file:</p>
<pre class="wysiwyg-code-block"><code class="language-java">dependencyResolutionManagement {
  repositories {
    google()
    mavenCentral()
    maven {
      url = 'https://maven.countly.com'
      content { includeGroupByRegex 'ly\\.count\\..*' }
    }
  }
}</code></pre>
<p>Then add the Countly SDK dependency to your app's <code>build.gradle</code> file:</p>
<pre class="wysiwyg-code-block"><code class="language-java">dependencies {
  implementation 'ly.count.android:sdk:26.8.1'
}</code></pre>
<p>Versions up to 26.1.6 are also available on Maven Central. For the Kotlin DSL and more details, see the <a href="https://support.countly.com/hc/en-us/articles/360037754031#h_01HAVQDM5SZRDX323EDDTNNMEF" target="_blank" rel="noopener noreferrer">Android SDK documentation</a>.</p>
<p><span style="font-weight: 400;">Additionally, ensure </span><code><span style="font-weight: 400;">INTERNET</span></code><span style="font-weight: 400;"> and </span><code><span style="font-weight: 400;">ACCESS_NETWORK_STATE</span></code><span style="font-weight: 400;"> permissions are set in your manifest file:</span></p>
<pre class="wysiwyg-code-block"><code class="language-java">&lt;uses-permission android:name="android.permission.INTERNET"/&gt;
&lt;uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" /&gt;</code></pre>
</div><div class="automated-tab-item-generated-2">
<p>Countly iOS SDK supports minimum <code>Deployment Target</code> <strong>iOS 15.0</strong> (watchOS 9.0, tvOS 15.0, macOS 12.0, visionOS 1.0). Swift Package Manager requires Xcode 15.0+, the other methods Xcode 13.0+.</p>
<p>Use one of these methods to add it to your project, you can use <code>master</code> branch to get latest updates easily or you can lock version to latest <code>26.8.1</code>:</p>
<div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">SPM</span> <span class="tabs-link">CocoaPods</span> <span class="tabs-link">Carthage</span> <span class="tabs-link">Github</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-bash"># XCode &gt; File &gt; Add Packages and target the master branch or exact version
<a href="https://github.com/Countly/countly-sdk-ios.git" target="_blank" rel="noopener noreferrer">https://github.com/Countly/countly-sdk-ios.git </a></code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-bash"># in Podfile, target master branch or exact version
# CocoaPods support is obsolete, so 26.1.0 is the last version published to CocoaPods
# the Git source below also gets the newer versions; to target master branch remove the :tag parameter
countly = { :git =&gt; 'https://github.com/Countly/countly-sdk-ios.git', :tag =&gt; '26.8.1' }

target 'MyApp' do
  pod 'Countly', countly
end
# pod install</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-bash"># in Cartfile, target master branch or exact version
# to target master branch remove "==" and version
github "Countly/countly-sdk-ios" == 26.8.1</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-bash">git submodule add <a href="https://github.com/Countly/countly-sdk-ios" target="_blank" rel="noopener noreferrer">https://github.com/Countly/countly-sdk-ios</a>
# and to target exact version do steps below
cd countly-sdk-ios
git checkout 26.8.1</code></pre></div>
</div>
</div><div class="automated-tab-item-generated-3">
<p>The Countly Swift SDK supports iOS and iPadOS 15.0, tvOS 15.0, watchOS 9.0, macOS 12.0, and visionOS 1.0 or later, through Swift Package Manager.</p>
<p>In Xcode, go to <strong>File &gt; Add Package Dependencies</strong> and enter <code>https://github.com/Countly/countly-sdk-swift.git</code>, or add the package to your <code>Package.swift</code>:</p>
<pre class="wysiwyg-code-block"><code class="language-swift">.package(url: "https://github.com/Countly/countly-sdk-swift.git", from: "26.8.0")</code></pre>
</div><style>
    .browser-table { width: 100% !important; table-layout: fixed; border-collapse: collapse; border: none !important; }
    .browser-table th { text-align: center; border: none !important; font-size: 14px !important; padding: 12px; background: #23ad6a; color: #ffffff; }
    .browser-table th + th { border-left: 1px solid #ddd !important; }
    .browser-table td { text-align: center; border: 1px solid #ddd !important; padding: 10px; font-size: 14px; }
  </style><div class="automated-tab-item-generated-4">
<p>For server-side tracking you can use Countly NodeJS. It runs with the following Node.js versions and up:</p>
<figure class="wysiwyg-table" style="width: 100%;"><table class="browser-table table--color-header">
<thead><tr><th colspan="9">Node Versions</th></tr></thead>
<tbody><tr>
<td>^26</td>
<td>^24</td>
<td>^22</td>
<td>^20</td>
<td>^18</td>
<td>^16</td>
<td>^14</td>
<td>^12</td>
<td>^10.12</td>
</tr></tbody>
</table></figure><p>Use one of these methods to add it to your project:</p>
<div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">npm</span> <span class="tabs-link">yarn</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-bash">npm install countly-sdk-nodejs</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-bash">yarn add countly-sdk-nodejs</code></pre></div>
</div>
</div><div class="automated-tab-item-generated-5">
<p>For your Flutter applications running on Android, iOS and web you can use Countly Flutter SDK. It uses Web, Android and iOS Countly SDKs underneath so same minimum platform limitations apply.</p>
<p>Add this to your project's <code>pubspec.yaml</code> file:</p>
<pre class="wysiwyg-code-block"><code class="language-yaml">dependencies:
  countly_flutter: ^26.1.0</code></pre>
<p>Next to download the SDK:</p>
<pre class="wysiwyg-code-block"><code class="language-bash">flutter pub get</code></pre>
</div><div class="automated-tab-item-generated-6">
<p>For pure Dart applications (CLI, server-side and other non-Flutter runtimes), use Countly Dart Core SDK.</p>
<p>Add this to your project's <code>pubspec.yaml</code> file:</p>
<pre class="wysiwyg-code-block"><code class="language-yaml">dependencies:
  countly_sdk_dart_core: ^26.1.0</code></pre>
<p>Next to download the SDK:</p>
<pre class="wysiwyg-code-block"><code class="language-bash">dart pub get</code></pre>
</div><div class="automated-tab-item-generated-7">
<p>For your React Native applications running on Android and iOS you can use Countly React Native SDK. It uses Android and iOS Countly SDKs underneath so same minimum platform limitations apply. While it can possibly work with older versions, the currently supported react-native versions are 0.60.0</p>
<p>Add it to your project with npm:</p>
<pre class="wysiwyg-code-block"><code class="language-bash">npm install --save countly-sdk-react-native-bridge@latest
</code></pre>
</div><div class="automated-tab-item-generated-8 hos-content">
<p><span style="font-weight: 400;">To track your HarmonyOS NEXT applications you can use the Countly HarmonyOS SDK. The SDK requires a minimum HarmonyOS NEXT version of 5.0 (API Level 12), is written in ArkTS strict mode, and supports the Stage Model only.</span></p>
<p><span style="font-weight: 400;">The SDK is distributed as a prebuilt </span><code><span style="font-weight: 400;">.har</span></code><span style="font-weight: 400;"> attached to each </span><a href="https://github.com/Countly/countly-sdk-hos/releases" target="_blank" rel="noopener noreferrer">GitHub Release</a><span style="font-weight: 400;">. Drop the file into your application module (for example </span><code><span style="font-weight: 400;">entry/libs/</span></code><span style="font-weight: 400;">) and reference it from your module-level </span><code><span style="font-weight: 400;">oh-package.json5</span></code><span style="font-weight: 400;">:</span></p>
<pre class="wysiwyg-code-block"><code class="language-json">{
  "dependencies": {
    "countly-sdk-hos": "file:./libs/countly-sdk-hos-26.1.0.har"
  }
}</code></pre>
<p><span style="font-weight: 400;">Run </span><code><span style="font-weight: 400;">ohpm install</span></code><span style="font-weight: 400;"> (or sync from DevEco Studio), then import in ArkTS:</span></p>
<pre class="wysiwyg-code-block"><code class="language-typescript">import { Countly, CountlyConfig } from 'countly-sdk-hos';</code></pre>
<p><span style="font-weight: 400;">Additionally, ensure </span><code><span style="font-weight: 400;">ohos.permission.INTERNET</span></code><span style="font-weight: 400;"> and </span><code><span style="font-weight: 400;">ohos.permission.GET_NETWORK_INFO</span></code><span style="font-weight: 400;"> permissions are declared in your </span><code><span style="font-weight: 400;">module.json5</span></code><span style="font-weight: 400;">:</span></p>
<pre class="wysiwyg-code-block"><code class="language-json">{
  "module": {
    "requestPermissions": [
      { "name": "ohos.permission.INTERNET" },
      { "name": "ohos.permission.GET_NETWORK_INFO" }
    ]
  }
}</code></pre>
</div><div class="automated-tab-item-generated-9">
<p>For your .NET applications you can use Countly Windows SDK. For included and compatible target framework list you can check <a href="https://www.nuget.org/packages/Countly/" target="_blank" rel="noopener noreferrer">here</a>.</p>
<p>To install the package, you can use either the NuGet Package Manager or the Package Manager Console. When you install a package, NuGet records the dependency, either in your project file or a <code>packages.config</code> file (depending on the project format).</p>
<ol>
<li data-list-item-id="eb64ea2d79335296dc2c78aa41fb6032e">In Solution Explorer, right-click <strong>References</strong> and choose <strong>Manage NuGet Packages</strong>.<img src="https://support.countly.com/hc/article_attachments/21654551307420" alt="image-NuGet-packages.png">
</li>
<li data-list-item-id="e0673cd5572016ac885483b1d0a817bf5">Choose "nuget.org" as the <strong>Package source</strong>, select the <strong>Browse</strong> tab, search for <strong>Countly</strong>, select that package in the list, and select <strong>Install</strong>:<img src="https://support.countly.com/hc/article_attachments/21654551308060" alt="mceclip0.png">
</li>
<li data-list-item-id="eca8ded94ed89e1927b308c91d9ce4679">Accept any license prompts.</li>
</ol>
</div><div class="automated-tab-item-generated-10">
<p>For your Unity projects you can use Countly Unity SDK. SDK requires the .NET profile to be at least ".NET 4.x" (".NET Framework " or ".NET Standard 2.1" are acceptable targets.)</p>
<p>It is validated against the following platforms: Android, iOS, Windows, UWP, Linux, and Mac OSX. The SDK is also validated against the following LTS versions: 2020.X, 2021.X, 2022.X, and 2023.X.</p>
<p>Download the <code>unitypackage</code> from <a href="https://github.com/Countly/countly-sdk-unity/releases" target="_blank" rel="noopener noreferrer">GitHub</a> and import it into your project.</p>
<p>To import the package (right click on <strong>Assets </strong>=&gt; <strong>Import Package </strong>=&gt; <strong>Custom Package </strong>=&gt; <strong>Path_To_Package</strong>) and leave all the files checked because we need to import all the files in the package.</p>
<p class="wysiwyg-text-align-center"><img src="https://support.countly.com/hc/article_attachments/21654551308444" alt="Screenshot_2021-03-09_at_6.02.04_PM.png" width="435" height="719"></p>
<p>This SDK uses the <strong>Newtonsoft Json</strong> package internally and it is required for the SDK to work.</p>
<p><span data-preserver-spaces="true">Since Unity version 2020 this package is added to your project automatically by Unity. For versions before that, (2018 and 2019) you have to install this package in the project manually.</span></p>
<p><span data-preserver-spaces="true">One way to do Install the </span><span data-preserver-spaces="true"><strong>Newtonsoft Json </strong></span><span data-preserver-spaces="true">package would be to use the built-in package manager. You would go to </span><span data-preserver-spaces="true"><strong>Windows </strong></span><span data-preserver-spaces="true">=&gt; </span><span data-preserver-spaces="true"><strong>Package Manager</strong></span><span data-preserver-spaces="true">. In there you would see something like this:<img src="https://support.countly.com/hc/article_attachments/21654551308956" alt="image-newtonsoft.png"></span></p>
<p>If the Newtonsoft Json package doesn't appear in the Package Manager, you can add it manually. To achieve this, you would need to add:</p>
<p><code>"com.unity.nuget.newtonsoft-json": "3.0.2"</code></p>
<p>This line, in the "<strong>manifest.json</strong>" file. After adding the line and saving it, the package would be added automatically. It should also appear in the Package Manager afterward.</p>
</div><div class="automated-tab-item-generated-11">
<p>For server-side tracking and for your Java projects you can use Countly Java SDK. Minimum supported target version is Java 8.</p>
<p><span style="font-weight: 400;">Make sure MavenCentral repository is included in your project and add the dependency </span><code><span style="font-weight: 400;">build.gradle</span></code><span style="font-weight: 400;"> like:</span></p>
<pre class="wysiwyg-code-block"><code class="language-plaintext">buildscript {
  repositories {
    mavenCentral()
  }
}
  
dependencies {
  implementation "ly.count.sdk:java:26.8.0"
}</code></pre>
<p>Or as:</p>
<pre class="wysiwyg-code-block"><code class="language-xml">&lt;dependency&gt;
  &lt;groupId&gt;ly.count.sdk&lt;/groupId&gt;
  &lt;artifactId&gt;java&lt;/artifactId&gt;
  &lt;version&gt;26.8.0&lt;/version&gt;
  &lt;type&gt;pom&lt;/type&gt;
&lt;/dependency&gt;</code></pre>
</div><div class="automated-tab-item-generated-12">
<p>Countly C++ SDK has been designed to work with very few dependencies in order to run on most platforms. To build this SDK, you need:</p>
<ul>
<li data-list-item-id="e6159827fc25ba609b59a3663172b00d3">C++ compiler with C++14 support</li>
<li data-list-item-id="e529986a2befcd754d108e3eae0793495">libcurl (with openssl) and its headers if you are on *nix</li>
<li data-list-item-id="e9e8414bab9877d300736d1658cfac709">cmake &gt;= 3.13</li>
</ul>
<p>First, clone the repository with its submodules:</p>
<div><pre class="wysiwyg-code-block"><code class="language-bash">git clone --recursive https://github.com/Countly/countly-sdk-cpp
# if needed:
# git submodule update --init --recursive</code></pre></div>
<p>If you want to use SQLite to store session data persistently, build sqlite:</p>
<div><pre class="wysiwyg-code-block"><code class="language-plaintext"># assuming we are on project root
cd vendor/sqlite
cmake -D BUILD_SHARED_LIBS=ON -B build . # out of source build, we don't like clutter :)
# we define `BUILD_SHARED_LIBS` because sqlite's cmake file compiles statically by default for some reason
cd build
make # you might want to add something like -j8 to parallelize the build process</code></pre></div>
<p>The cmake build flow is pretty straightforward:</p>
<div>
<pre class="wysiwyg-code-block"><code class="language-plaintext"># assuming we are on project root again
ccmake -B build . # this will launch a TUI, configure the build as you see fit
cd build
make</code></pre>
<p>In case you would also need to install the built library, check for more information <a href="#additional-project-install-option" target="_self">here</a>.</p>
<p>Build with the option <code>COUNTLY_BUILD_TESTS</code> and <code>COUNTLY_BUILD_SAMPLE</code><strong>ON</strong> to build executables to run the tests and the sample app. Also set the <code>COUNTLY_USE_SQLITE</code><strong>ON</strong> to use SQLite in your project.</p>
<div><pre class="wysiwyg-code-block"><code class="language-plaintext">cmake -DCOUNTLY_BUILD_SAMPLE=ON -DCOUNTLY_BUILD_TESTS=ON -DCOUNTLY_USE_SQLITE=ON -B build . # or do it interactively with cmake
cd build
make ./countly-tests   # run unit test
make ./countly-sample  # run sample app</code></pre></div>
</div>
</div><div class="automated-tab-item-generated-13">
<p>For your Google Tag Manager projects you can use Countly GTM SDK.</p>
<p>You can reach the Countly SDK template in your Google Tag Manager container through:</p>
<pre class="wysiwyg-code-block"><code class="language-plaintext">Workspace &gt; Tags &gt; New &gt; Tag Configuration &gt; Community Template Gallery &gt; Countly Analytics
</code></pre>
<p>Another method to get the SDK template is to add it manually after downloading it from the Git repo <a href="https://github.com/Countly/countly-sdk-gtm" target="_blank" rel="noopener noreferrer">here</a>. You can either download it as a zip file and extract its content:</p>
<pre class="wysiwyg-code-block"><code class="language-plaintext">Code &gt; Download ZIP </code></pre>
<p>or you can clone the repo and reach files directly:</p>
<pre class="wysiwyg-code-block"><code class="language-bash">git clone https://github.com/Countly/countly-sdk-gtm.git</code></pre>
<p>After you should import the <code>template.tpl</code> file you have downloaded to your container through:</p>
<pre class="wysiwyg-code-block"><code class="language-plaintext">Workspace &gt; Templates &gt; New &gt; Import
</code></pre>
<p>Now it should be available at:</p>
<pre class="wysiwyg-code-block"><code class="language-plaintext">Workspace &gt; Tags &gt; New &gt; Tag Configuration &gt; Countly Analytics
</code></pre>
</div><div class="automated-tab-item-generated-14"><p>If none of our SDK offerings is suitible for your projects you can still feed data to your server with custom API calls. In this method you will not need any installation. You can directly read other Quick Access documents to see how to send data.</p></div><h2 id="h_01K38WE3ZYXDQRA7QG6R3QS9BD">Initializing the SDK</h2><div class="callout callout--info automated-tab-item-generated-0 automated-tab-item-generated-1 automated-tab-item-generated-2 automated-tab-item-generated-3 automated-tab-item-generated-4 automated-tab-item-generated-5 automated-tab-item-generated-6 automated-tab-item-generated-7 automated-tab-item-generated-8 automated-tab-item-generated-9 automated-tab-item-generated-10 automated-tab-item-generated-11 automated-tab-item-generated-12 automated-tab-item-generated-13"><p>Below you would need to replace <code>APP_KEY</code> and <code>SERVER_URL</code> values. Please check <a href="https://support.countly.com/hc/en-us/articles/900000908046-Getting-Started-with-SDKs#h_01HABSX9KX44C9SF48WRPQNCP3">here</a> for more information on how to acquire them.</p></div><div class="automated-tab-item-generated-0">
<p>When embedding directly into your website you can use Countly Web SDK synchronously or asynchronously. Asynchronous usage would work without blocking content loading. This would also allow you to use Countly while the Countly script has not yet been loaded. This can be done by pushing function calls into the <strong>Countly.q</strong> queue, which SDK will execute after it is initialized. If you are using a framework then sync method is preferred. With the HTML (Recommended) loader, call the SDK methods directly, as in the Synchronous examples of the other Quick Access guides: the <strong>Countly.q</strong> queue belongs to the HTML (Async) snippet.</p>
<div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">HTML (Recommended)</span> <span class="tabs-link">Frameworks</span> <span class="tabs-link">HTML (Async)</span> <span class="tabs-link">HTML (Sync)</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-javascript">&lt;script type='text/javascript'&gt;
  (function(l,t){function y(c){return function(){p.push([c].concat(Array.prototype.slice.call(arguments,0)));return d}}function u(c,a,e){e=y(e||a);e.__isCountlyStub=!0;c[a]=e}function z(c){if(!v&amp;&amp;!m){m=!0;var a=t.createElement("script");a.type="text/javascript";a.async=!0;a.src=c;a.crossOrigin="anonymous";a.onload=function(){v=!0;m=!1;var h=l.Countly;h&amp;&amp;"function"===typeof h.init&amp;&amp;h.init(w||{});h=l.Countly;var x=p.slice();p=[];for(var q=0;q&lt;x.length;q++){var b=x[q],f=h,A=b.slice(1);b=b[0].split(".");
  for(var r=0;r&lt;b.length-1;r++)f=f&amp;&amp;f[b[r]];b=b[b.length-1];b=f&amp;&amp;f[b];"function"!==typeof b||b.__isCountlyStub||b.apply(f,A||[])}};a.onerror=function(){m=!1;console.error("Countly loader failed to load SDK from:",c)};var e=t.getElementsByTagName("script")[0];e.parentNode.insertBefore(a,e)}}var d=l.Countly||(l.Countly={}),p=[],m=!1,v=!1,w=null;d.__clyBootstrap={version:"1.0.0",name:"countly-unified-loader"};for(var n="track_sessions track_pageview track_performance add_event user_details track_errors track_forms track_clicks track_scrolls track_links recordError change_id set_id uploadUserProfilePicture add_consent remove_consent group_features opt_in opt_out begin_session end_session session_duration start_event end_event track_view add_log log_error report_trace enable_offline_mode disable_offline_mode attempt_to_send_stored_requests fetch_remote_config enrollUserToAb recordDirectAttribution collect_from_forms collect_from_facebook get_available_feedback_widgets getFeedbackWidgetData present_feedback_widget reportFeedbackWidgetManually recordRatingWidgetWithID content.enterContentZone content.refreshContentZone content.exitContentZone content.setGlobalContentSegmentation content.setTheme feedback.showNPS feedback.showSurvey feedback.showRating userData.set userData.set_once userData.increment userData.increment_by userData.multiply userData.max userData.min userData.push userData.push_unique userData.pull userData.unset userData.save enable_push_notifications disable_push_notifications record_push_action set_push_notification_listener".split(" "),
  k=0;k&lt;n.length;k++){var g=n[k].split(".");2===g.length?(d[g[0]]=d[g[0]]||{},u(d[g[0]],g[1],n[k])):u(d,g[0],n[k])}d.init=function(c,a){"object"===typeof c&amp;&amp;(a=c||{},c=a.app_key);a=a||{};c&amp;&amp;(a.app_key=c);for(var e in a)Object.prototype.hasOwnProperty.call(a,e)&amp;&amp;(d[e]=a[e]);"YOUR_APP_KEY"!==d.app_key&amp;&amp;"https://your.server.ly"!==d.url||console.warn("Please do not use default set of app key and server url");w=a;z(d.sdk_url||"https://cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.min.js");return d}})(window,
  document);

  Countly.init("YOUR_APP_KEY", {
    url: "https://YOUR_SERVER_URL",
  });
&lt;/script&gt;      </code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">import Countly from "countly-sdk-web";

window.Countly = Countly;
Countly.init({
  app_key: "APP_KEY",
  url: "SERVER_URL"
});</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">&lt;!--inside &lt;head&gt;&lt;/head&gt;--&gt;
&lt;script type='text/javascript'&gt;
var Countly = Countly || {};
Countly.q = Countly.q || [];

Countly.app_key = "APP_KEY"; 
Countly.url = "SERVER_URL";

// Load Countly script asynchronously
(function() {
  var cly = document.createElement('script'); cly.type = 'text/javascript';
  cly.async = true;
  cly.src = 'https://cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.min.js';
  cly.onload = function(){Countly.init()};
  var s = document.getElementsByTagName('script')[0]; s.parentNode.insertBefore(cly, s);
})();
&lt;/script&gt;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-javascript">&lt;!--inside &lt;head&gt;&lt;/head&gt;--&gt;
&lt;script type='text/javascript' src='https://cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.min.js'&gt;&lt;/script&gt;
&lt;script type='text/javascript'&gt;

Countly.init({
  app_key: "APP_KEY",
  url: "SERVER_URL"
});
&lt;/script&gt;</code></pre></div>
</div>
</div><div class="automated-tab-item-generated-1">
<p>Before you can use any functionality, you have to initialize the SDK. That can be done either in your <code>Application</code> subclass (strongly recommended), or from your main activity <code>onCreate</code> method.</p>
<p>The shortest way to init the SDK is with this call:</p>
<pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().init(new CountlyConfig(this, APP_KEY, SERVER_URL));</code></pre>
</div><div class="automated-tab-item-generated-2">
<p>In your application delegate, import <code>Countly.h</code>, and <span style="font-weight: 400;">add the following lines at the beginning inside </span><code>application:didFinishLaunchingWithOptions:</code></p>
<div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-objectivec">#import "Countly.h"

- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary *)launchOptions
{
  CountlyConfig* config = CountlyConfig.new;
  config.appKey = @"APP_KEY";
  config.host = @"SERVER_URL";
  [Countly.sharedInstance startWithConfig:config];

  // your code

  return YES;
}
</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift">func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplicationLaunchOptionsKey: Any]?) -&gt; Bool
{
  let config: CountlyConfig = CountlyConfig()
  config.appKey = "APP_KEY"
  config.host = "SERVER_URL"
  Countly.sharedInstance().start(with: config)
  
  // your code

  return true
}</code></pre></div>
</div>
<p><strong>Note:</strong> Make sure you start Countly iOS SDK on the main thread.</p>
</div><div class="automated-tab-item-generated-3">
<p>Import <code>Countly</code> and start the SDK as early as possible, on the main thread, for example in <code>application(_:didFinishLaunchingWithOptions:)</code> or in the initializer of your SwiftUI <code>App</code>:</p>
<pre class="wysiwyg-code-block"><code class="language-swift">import Countly

let config = CountlyConfig(appKey: "APP_KEY", host: "SERVER_URL")
Countly.shared.start(with: config)</code></pre>
</div><div class="automated-tab-item-generated-4">
<p>Import and initialize the SDK:</p>
<pre class="wysiwyg-code-block"><code class="language-javascript">var Countly = require('countly-sdk-nodejs');

Countly.init({
  app_key: "APP_KEY",
  url: "SERVER_URL"
});</code></pre>
</div><div class="automated-tab-item-generated-5"><pre class="wysiwyg-code-block"><code class="language-java">CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);

Countly.initWithConfig(config).then((value){
  // handle extra SDK logic if needed
});</code></pre></div><div class="automated-tab-item-generated-6"><pre class="wysiwyg-code-block"><code class="language-java">import 'package:countly_sdk_dart_core/countly_sdk_dart_core.dart';

final config = CountlyConfig(
    appKey: 'APP_KEY',
    serverUrl: 'SERVER_URL',
);

final sdk = await Countly.init(config);
await sdk.consents.giveConsent();</code></pre></div><div class="automated-tab-item-generated-7">
<p>Your main app component's <code class="JavaScript">componentDidMount</code>method may be a good place for initialization:</p>
<pre class="wysiwyg-code-block"><code class="language-javascript">import Countly from 'countly-sdk-react-native-bridge';
import CountlyConfig from 'countly-sdk-react-native-bridge/CountlyConfig';

const countlyConfig = new CountlyConfig("SERVER_URL", "APP_KEY");
await Countly.initWithConfig(countlyConfig);</code></pre>
</div><div class="automated-tab-item-generated-8 hos-content">
<p>Before you can use any functionality, you have to initialize the SDK. That can be done either in your <code>AbilityStage</code> subclass (strongly recommended), or from your main <code>UIAbility</code>'s <code>onCreate</code> method.</p>
<p>The shortest way to init the SDK is with this call:</p>
<pre class="wysiwyg-code-block"><code class="language-typescript">await Countly.initShared(new CountlyConfig(this.context, SERVER_URL, APP_KEY));</code></pre>
</div><div class="automated-tab-item-generated-9">
<p>The shortest way to initialize the SDK is with this call:</p>
<pre class="wysiwyg-code-block"><code class="language-csharp">CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "SERVER_URL";
cc.appKey = "APP_KEY";

Countly.Instance.Init(cc);</code></pre>
</div><div class="automated-tab-item-generated-10">
<p>The shortest way to initialize the SDK is with this code snippet:</p>
<pre class="wysiwyg-code-block"><code class="language-csharp !whitespace-pre hljs">string appKey = "APP_KEY";
string serverUrl = "SERVER_URL";

CountlyConfiguration config = new CountlyConfiguration(appKey, serverUrl);
Countly.Instance.Init(config);
</code></pre>
</div><div class="automated-tab-item-generated-11">
<p>The shortest way to initialize the SDK is with this code snippet:</p>
<pre class="wysiwyg-code-block"><code class="language-java hljs">File targetFolder = new File("d:\\__COUNTLY\\java\\");

Config config = new Config("SERVER_URL", "APP_KEY", targetFolder);
Countly.instance().init(config);</code></pre>
</div><div class="automated-tab-item-generated-12">
<p>The shortest way to initialize the SDK is with this code snippet:</p>
<pre class="wysiwyg-code-block"><code class="language-plaintext">cly::Countly&amp; countly = cly::Countly::getInstance();
countly.start("APP_KEY", "SERVER_URL", 443, true);</code></pre>
</div><div class="automated-tab-item-generated-13">
<p>The first thing you should be doing with the SDK template is to initialize the SDK as soon as possible on your web page by selecting a proper trigger. <code>Initialization</code> trigger is a good candidate for this. For SDK initialization the template offers the action <code>Initialize the SDK</code> in the drop down menu:</p>
<p><img src="https://support.countly.com/hc/article_attachments/21654903583516" width="500" height="500"></p>
</div><div class="automated-tab-item-generated-14">
<p>In this method you will not need to initialize an SDK. You can directly read other Quick Access documents to see how to send data.</p>
<div class="callout callout--info"><p><span style="font-weight: 400;">You can check our REST API reference from </span><a href="https://api.count.ly/api/core/bulk/ingestion" target="blank"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;"> for a headstart before reading other documentation.</span></p></div>
</div><p> </p><div class="callout callout--info automated-tab-item-generated-0 automated-tab-item-generated-1 automated-tab-item-generated-2 automated-tab-item-generated-3 automated-tab-item-generated-4 automated-tab-item-generated-5 automated-tab-item-generated-6 automated-tab-item-generated-7 automated-tab-item-generated-8 automated-tab-item-generated-9 automated-tab-item-generated-10 automated-tab-item-generated-11 automated-tab-item-generated-12 automated-tab-item-generated-13"><p><span style="font-weight: 400;">If </span>you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from <a href="https://support.countly.com/hc/en-us/articles/21273428876700-How-to-Validate-Your-Countly-SDK-Integration" target="_blank" rel="noopener noreferrer">here</a>.</p></div><p class="automated-tab-item-generated-0 automated-tab-item-generated-1 automated-tab-item-generated-2 automated-tab-item-generated-3 automated-tab-item-generated-4 automated-tab-item-generated-5 automated-tab-item-generated-6 automated-tab-item-generated-7 automated-tab-item-generated-8 automated-tab-item-generated-9 automated-tab-item-generated-10 automated-tab-item-generated-11 automated-tab-item-generated-12 automated-tab-item-generated-13">If you want to learn more about the feature integration and settings, have a look at the SDK documentation below:</p><div class="automated-tab-item-generated-0">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037441932#h_01HABTQ436ACJV96Q5P2MMNGWZ" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-js"></em>
          </div>
          <p class="card-text">SDK Integration</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-1">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037754031#h_01HAVQDM5SZRDX323EDDTNNMEF" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-android"></em>
          </div>
          <p class="card-text">SDK Integration</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-2">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RNNZT7742WNX46GS1R" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M 15 3 C 8.3845336 3 3 8.3845336 3 15 L 3 35 C 3 41.615466 8.3845336 47 15 47 L 35 47 C 41.615466 47 47 41.615466 47 35 L 47 15 C 47 8.3845336 41.615466 3 35 3 L 15 3 z M 15 5 L 35 5 C 40.534534 5 45 9.465466 45 15 L 45 35 C 45 40.534534 40.534534 45 35 45 L 15 45 C 9.4654664 45 5 40.534534 5 35 L 5 15 C 5 9.4654664 9.4654664 5 15 5 z M 11.615234 18.066406 C 10.912234 18.066406 10.394531 18.567563 10.394531 19.226562 C 10.394531 19.876563 10.912234 20.376953 11.615234 20.376953 C 12.318234 20.376953 12.837891 19.876562 12.837891 19.226562 C 12.837891 18.567562 12.318234 18.066406 11.615234 18.066406 z M 22.037109 18.636719 C 18.398109 18.636719 16.113281 21.18525 16.113281 25.28125 C 16.113281 29.36825 18.354109 31.933594 22.037109 31.933594 C 25.711109 31.933594 27.943359 29.35925 27.943359 25.28125 C 27.943359 21.19425 25.693109 18.637719 22.037109 18.636719 z M 34.966797 18.636719 C 32.198797 18.636719 30.351562 20.139437 30.351562 22.398438 C 30.351562 24.261437 31.397406 25.37025 33.691406 25.90625 L 35.326172 26.302734 C 37.005172 26.697734 37.744141 27.277141 37.744141 28.244141 C 37.744141 29.369141 36.583953 30.185547 35.001953 30.185547 C 33.306858 30.185547 32.128927 29.421639 31.960938 28.21875 L 30.007812 28.21875 C 30.148813 30.48675 32.037609 31.935547 34.849609 31.935547 C 37.855609 31.935547 39.736328 30.416234 39.736328 27.990234 C 39.736328 26.083234 38.6645 25.027875 36.0625 24.421875 L 34.666016 24.078125 C 33.014016 23.691125 32.345703 23.172578 32.345703 22.267578 C 32.345703 21.124578 33.383453 20.378906 34.939453 20.378906 C 36.416453 20.378906 37.434141 21.106391 37.619141 22.275391 L 39.535156 22.275391 C 39.421156 20.139391 37.541797 18.636719 34.966797 18.636719 z M 22.037109 20.472656 C 24.446109 20.472656 25.931641 22.33725 25.931641 25.28125 C 25.931641 28.20725 24.445109 30.097656 22.037109 30.097656 C 19.603109 30.097656 18.126953 28.20825 18.126953 25.28125 C 18.126953 22.33725 19.646109 20.473656 22.037109 20.472656 z M 10.675781 22.056641 L 10.675781 31.626953 L 12.556641 31.626953 L 12.556641 22.056641 L 10.675781 22.056641 z"></path></svg>
          </div>
          <p class="card-text">SDK Integration</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-3">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBND86PE8FFTH23WNSRPK" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-swift"></em>
          </div>
          <p class="card-text">SDK Integration</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-4">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037442892#h_01HABTSEDFXYDEN0QDRY7DEVR7" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-node-js"></em>
          </div>
          <p class="card-text">SDK Integration</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-5">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ59MD94NK0NP68GNGT" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M 27 3 A 1.0001 1.0001 0 0 0 26.292969 3.2929688 L 5.2929688 24.292969 A 1.0001 1.0001 0 0 0 5.2929688 25.707031 L 11.292969 31.707031 A 1.0001 1.0001 0 0 0 12.707031 31.707031 L 39.707031 4.7070312 A 1.0001 1.0001 0 0 0 39 3 L 27 3 z M 27.414062 5 L 36.585938 5 L 12 29.585938 L 7.4140625 25 L 27.414062 5 z M 28 22 A 1.0001 1.0001 0 0 0 27.292969 22.292969 L 15.292969 34.292969 A 1.0001 1.0001 0 0 0 15.292969 35.707031 L 21.292969 41.707031 L 27.292969 47.707031 A 1.0001 1.0001 0 0 0 28 48 L 40 48 A 1.0001 1.0001 0 0 0 40.707031 46.292969 L 29.414062 35 L 40.707031 23.707031 A 1.0001 1.0001 0 0 0 40 22 L 28 22 z M 28.414062 24 L 37.585938 24 L 22 39.585938 L 17.414062 35 L 28.414062 24 z M 28 36.414062 L 37.585938 46 L 28.414062 46 L 23.414062 41 L 28 36.414062 z"></path></svg>
          </div>
          <p class="card-text">SDK Integration</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-6">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/25623697635356#h_01H930GAQ59MD94NK0NP68GNGT" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 512 512" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M378.6 78.9c-2.8-.1-5.6-.2-8.5-.2l-264.1 0 143.2-72c7.4-4.4 18.8-6.7 30.4-6.7 13.5 0 29.4 9.2 37 16.8l62 62 0 .1zM107.3 96.5l262.8 0c16 0 25.4 1.4 35.4 9.3l106.5 106.4 0 208.8-79.3 .7-325.4-325.2zM96.5 373l0-262.2 323.8 323.8 .7 77.4-212.2 0-98.1-98.2C99.4 402.5 96.5 398.5 96.5 373zM78.7 105.3l0 267.7c0 3.3 .1 6.3 .2 9.1l-62-62C6.5 309.3 0 294.3 0 279.6 0 272.8 3.9 262.1 6.7 256l72-150.7z"></path></svg>
          </div>
          <p class="card-text">SDK Integration</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-7">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037813231#h_01HAVQNJQQY6AYCGY7TW5TR2GC" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-react"></em>
          </div>
          <p class="card-text">SDK Integration</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-8">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/27089854037276#h_01HND_ADDSDK" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 129.17021 129.38348" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" fill-rule="evenodd" d="M 27.970238,0 H 101.199972 A 27.970238,27.970238 0 0 1 129.17021,27.970238 V 101.413242 A 27.970238,27.970238 0 0 1 101.199972,129.38348 H 27.970238 A 27.970238,27.970238 0 0 1 0,101.413242 V 27.970238 A 27.970238,27.970238 0 0 1 27.970238,0 Z M 31.65583,29.59777 h 5.66207 v 11.60196 h 12.62432 v -11.60196 h 5.66207 v 29.04547 h -5.66207 v -12.25103 h -12.62432 v 12.25103 h -5.66207 z M 70.87079,29.59777 h 5.57819 l 9.18513,15.37462 h 0.33553 l 9.18514,-15.37462 h 5.62013 v 29.04547 h -5.62013 v -14.31991 l 0.33553,-4.86795 h -0.33553 l -7.63331,13.02178 h -3.39724 l -7.67525,-13.02178 h -0.33553 l 0.33553,4.86795 v 14.31991 h -5.57819 z M 86.24355,100.37847 q -1.97246,0 -3.77339,-0.52736 -1.80094,-0.52736 -3.30171,-1.58209 -1.50077,-1.05472 -2.61565,-2.55567 -1.11485,-1.54152 -1.75804,-3.56984 l 5.44566,-2.02831 q 0.60032,2.19058 2.1011,3.65097 1.50077,1.41982 3.94489,1.41982 0.90047,0 1.71518,-0.20284 0.85759,-0.24339 1.50077,-0.64906 0.68608,-0.44623 1.072,-1.09529 0.3859,-0.64906 0.3859,-1.50095 0,-0.81133 -0.30015,-1.46039 -0.30015,-0.64906 -1.02911,-1.21699 -0.68606,-0.56792 -1.84381,-1.09529 -1.11485,-0.52736 -2.78716,-1.09529 l -1.88667,-0.64906 q -1.24352,-0.40566 -2.5299,-1.09529 -1.24349,-0.68962 -2.2726,-1.66321 -1.0291,-0.9736 -1.71517,-2.27172 -0.6432,-1.33869 -0.6432,-3.0019 0,-1.70379 0.68608,-3.16418 0.72894,-1.50095 2.01532,-2.59624 1.32928,-1.13585 3.13019,-1.74435 1.84382,-0.64906 4.07354,-0.64906 2.31549,0 3.98778,0.60849 1.71518,0.56793 2.87292,1.50096 1.20062,0.89246 1.92957,1.98775 0.72895,1.09529 1.07198,2.06888 l -5.10264,2.02831 q -0.42879,-1.21699 -1.58653,-2.19058 -1.11487,-0.97359 -3.08732,-0.97359 -1.8867,0 -3.13019,0.85189 -1.2435,0.81133 -1.2435,2.15002 0,1.29812 1.20063,2.23114 1.20062,0.89246 3.81627,1.74435 l 1.92956,0.6085 q 1.84381,0.60849 3.34459,1.41982 1.54365,0.77076 2.61564,1.86605 1.11486,1.09529 1.67228,2.51511 0.60032,1.37925 0.60032,3.20474 0,2.27171 -0.98622,3.93493 -0.94335,1.62265 -2.44413,2.67737 -1.50078,1.05473 -3.38746,1.58209 -1.88671,0.52736 -3.68762,0.52736 z M 43.64597,100.37847 q -3.16459,0 -5.89404,-1.17642 -2.68989,-1.17642 -4.66775,-3.20474 -1.97788,-2.06888 -3.12503,-4.82739 -1.10761,-2.79907 -1.10761,-5.96324 0,-3.16418 1.10761,-5.92268 1.14715,-2.79908 3.12503,-4.82739 1.97786,-2.06888 4.66775,-3.24531 2.72945,-1.17642 5.89404,-1.17642 3.16457,0 5.85447,1.17642 2.72946,1.17643 4.70732,3.24531 1.97787,2.02831 3.08547,4.82739 1.14716,2.7585 1.14716,5.92268 0,3.16417 -1.14716,5.96324 -1.1076,2.75851 -3.08547,4.82739 -1.97786,2.02832 -4.70732,3.20474 -2.6899,1.17642 -5.85447,1.17642 z m 0,-5.19248 q 1.97786,0 3.67883,-0.7302 1.74051,-0.73019 3.00634,-2.02831 1.3054,-1.29812 2.01743,-3.12361 0.75158,-1.86605 0.75158,-4.09719 0,-2.23115 -0.75158,-4.05663 -0.71203,-1.86605 -2.01743,-3.16418 -1.26583,-1.29812 -3.00634,-2.02831 -1.70097,-0.73019 -3.67883,-0.73019 -1.97787,0 -3.71839,0.73019 -1.70096,0.73019 -3.00635,2.02831 -1.26583,1.29813 -2.01742,3.16418 -0.71204,1.82548 -0.71204,4.05663 0,2.23114 0.71204,4.09719 0.75159,1.82549 2.01742,3.12361 1.30539,1.29812 3.00635,2.02831 1.74052,0.7302 3.71839,0.7302 z M 32.86755,103.12624 h 21.247927 v 4.9444861 h -21.247927 z"></path></svg>
          </div>
          <p class="card-text">SDK Integration</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-9">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037754691#h_01HABTXQF7822Y2MQ0PHE8ARYH" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-windows"></em>
          </div>
          <p class="card-text">SDK Integration</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-10">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037813851#h_01HABTZ314WVHKW01D3RTT1RYX" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-unity"></em>
          </div>
          <p class="card-text">SDK Integration</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-11">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/360037813891#h_01HABV0K6BZ251ANK02RZK3Z5H" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <em class="fa-brands fa-java"></em>
          </div>
          <p class="card-text">SDK Integration</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-12">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/4416163384857#AddingTheSdkToTheProject" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M 25 2 C 24.285156 2 23.574219 2.179688 22.933594 2.539063 L 6.089844 12.003906 C 4.808594 12.726563 4 14.074219 4 15.535156 L 4 34.464844 C 4 35.929688 4.808594 37.277344 6.089844 38 L 22.933594 47.460938 C 24.214844 48.183594 25.785156 48.183594 27.066406 47.460938 L 43.910156 38 C 45.195313 37.277344 46 35.925781 46 34.464844 L 46 15.535156 C 46 14.074219 45.191406 12.726563 43.910156 12.003906 L 27.066406 2.539063 C 26.425781 2.179688 25.714844 2 25 2 Z M 25 4 C 25.375 4 25.753906 4.09375 26.089844 4.28125 L 42.933594 13.746094 C 43.601563 14.125 44 14.804688 44 15.535156 L 44 24 L 42 24 L 42 22 L 40 22 L 40 24 L 38 24 L 38 26 L 40 26 L 40 28 L 42 28 L 42 26 L 44 26 L 44 34.464844 C 44 35.195313 43.601563 35.875 42.929688 36.253906 L 26.089844 45.71875 C 25.417969 46.09375 24.582031 46.09375 23.910156 45.71875 L 7.070313 36.253906 C 6.398438 35.875 6 35.199219 6 34.464844 L 6 15.535156 C 6 14.804688 6.398438 14.125 7.070313 13.746094 L 23.910156 4.28125 C 24.246094 4.09375 24.625 4 25 4 Z M 25 12 C 17.839844 12 12 17.839844 12 25 C 12 32.160156 17.839844 38 25 38 C 29.089844 38 32.886719 36.09375 35.339844 32.863281 L 36.023438 31.960938 L 29.96875 28.453125 L 29.421875 29.046875 C 28.292969 30.28125 26.691406 31 25 31 C 21.683594 31 19 28.316406 19 25 C 19 21.683594 21.683594 19 25 19 C 26.691406 19 28.292969 19.71875 29.421875 20.953125 L 29.96875 21.546875 L 36.023438 18.039063 L 35.339844 17.136719 C 32.886719 13.90625 29.089844 12 25 12 Z M 33 22 L 33 24 L 31 24 L 31 26 L 33 26 L 33 28 L 35 28 L 35 26 L 37 26 L 37 24 L 35 24 L 35 22 Z"></path></svg>
          </div>
          <p class="card-text">SDK Integration</p>
        </div>
      </a>
    </div>
  </div><div class="automated-tab-item-generated-13">
    <div class="card-grid">
      <a href="https://support.countly.com/hc/en-us/articles/26404933988121#h_01HABTQ436ACJV96Q5P2MMNGWZ" class="card-link" target="_blank" rel="noopener noreferrer">
        <div class="card">
          <div class="card-icon">
            <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 48 48" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
              <path fill="currentColor" d="M44.945,21.453L26.547,3.055c-1.404-1.404-3.689-1.404-5.094,0L3.055,21.453 c-1.404,1.404-1.404,3.689,0,5.094l18.398,18.398c0.702,0.702,1.625,1.053,2.547,1.053s1.845-0.351,2.547-1.053l18.398-18.398 C46.349,25.143,46.349,22.857,44.945,21.453z M24,29l-5-5l5-5l5,5L24,29z"></path></svg>
          </div>
          <p class="card-text">SDK Integration</p>
        </div>
      </a>
    </div>
  </div>