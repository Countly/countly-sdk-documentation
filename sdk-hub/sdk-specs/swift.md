---
title: "Swift"
id: 31734326636572
url: https://support.countly.com/hc/en-us/articles/31734326636572-Swift
section: "SDK Specs"
edited_at: 2026-11-12T07:18:53Z
---

<p>This documentation is for the Countly Swift SDK version 26.8.X. The SDK source code repository can be found <a href="https://github.com/Countly/countly-sdk-swift">here</a>.</p><p>The Countly Swift SDK supports iOS and iPadOS 15.0, tvOS 15.0, watchOS 9.0, macOS 12.0, and visionOS 1.0 or later. It is distributed as a Swift package and needs Swift 5.9 or later.</p><p>Applications written in Objective-C use the same SDK. See <a href="#h_01M74QBNDFTQXEXMCKWWXA07YV">Using the SDK from Objective-C</a>.</p><div class="callout callout--info"><p>If your application already uses the Countly iOS SDK, the Swift SDK picks up the device ID, the cached remote config, and the queued requests it left behind. See <a href="#h_01M74QBNDCM89BGKGSEE14515T">Moving from the iOS SDK</a>, or <a href="https://support.countly.com/hc/en-us/articles/900000908046#h_01M7794GFXTTVXW06201Y2YPS1" target="_blank" rel="noopener noreferrer">compare the two SDKs</a>.</p></div><div class="callout callout--info"><p>If you are in doubt about the correctness of your Countly SDK integration, you can learn about the verification methods from <a href="https://support.countly.com/hc/en-us/articles/900000908046#h_01HABSX9KXE6YKVETHDWPP8J3K" target="blank">here</a>.</p></div><h1 id="h_01M74QBND86PE8FFTH23WNSRPK">Adding the SDK to the Project</h1><p>The SDK is added with Swift Package Manager. In Xcode, go to <strong>File &gt; Add Package Dependencies</strong>, enter <code>https://github.com/Countly/countly-sdk-swift.git</code>, and add the <code>Countly</code> library to your app target. In a <code>Package.swift</code> manifest, add the package to your dependencies:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">.package(url: "https://github.com/Countly/countly-sdk-swift.git", from: "26.8.0")</code></pre><p>Then add <code>.product(name: "Countly", package: "countly-sdk-swift")</code> to the dependencies of your target.</p><p>The package has a second library, <code>CountlyNotificationService</code>, for the notification service extension that shows rich push notifications. See <a href="#h_01M74QBNEZ3D1PAR4453PJCB3T">Rich Media</a>.</p><h1 id="h_01M74QBND96EWRNKRQ2EYE7Z5V">SDK Integration</h1><h2 id="h_01M74QBNDAK4FNJ571FXFFK9Q0">Minimal Setup</h2><p>Import <code>Countly</code>, create a <code>CountlyConfig</code> with your app key and server URL, and start the SDK as early as possible, on the main thread:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">import Countly

let config = CountlyConfig()
config.appKey = "YOUR_APP_KEY"
config.host = "https://YOUR_COUNTLY_SERVER"
Countly.shared.start(with: config)</code></pre><p>In a UIKit application, start the SDK in <code>application(_:didFinishLaunchingWithOptions:)</code>. In a SwiftUI application, start it in the initializer of your <code>App</code>:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">import SwiftUI
import Countly

@main
struct MyApp: App {
    init() {
        let config = CountlyConfig(appKey: "YOUR_APP_KEY", host: "https://YOUR_COUNTLY_SERVER")
        Countly.shared.start(with: config)
    }

    var body: some Scene {
        WindowGroup { Text("Hello") }
    }
}</code></pre><p>That is the whole integration. Sessions, device metrics, and the device ID are handled from there. The app key is on <strong>Management &gt; Applications</strong> in Countly, and the server URL is the address you open Countly at.</p><div class="callout callout--info"><p>Starting the SDK copies the config, so changing the <code>CountlyConfig</code> object afterwards has no effect on the running SDK.</p></div><p>Every feature is reached through its own property on the instance:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.events.recordEvent("purchase", segmentation: ["item": "hat"], count: 1, sum: 9.99)

if let viewID = Countly.shared.views.startView("Checkout") {
    Countly.shared.views.stopView(id: viewID)
}

Countly.shared.userProfile.setProperties(["name": "Ada", "email": "ada@example.com"])
Countly.shared.userProfile.save()</code></pre><h2 id="h_01M74QBNDB1960P182TGG28PS6">Additional Features</h2><p>Automatic crash reporting and push notifications are switched on with <code>features</code> before start:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.features = [.crashReporting, .pushNotifications]</code></pre><h2 id="h_01M74QBNDCM89BGKGSEE14515T">Moving from the iOS SDK</h2><p><code>Countly.shared</code>, the default instance, reads and writes the same storage the Countly iOS SDK used. An application that replaces the iOS SDK with the Swift SDK keeps its device ID, its cached remote config values, and the requests still waiting to be sent, which move into the Swift SDK's own database on the first start.</p><p>An application that goes back to the iOS SDK after a release with the Swift SDK takes the queued requests along when it adds <code>Migration/CountlySwiftSDKMigration.m</code> from the repository to its app target. There is nothing to call: on the first launch it moves the queue to where the iOS SDK reads it. Without the file nothing is lost either: the requests wait until the application comes back to the Swift SDK.</p><h2 id="h_01M74QBNDDZ747S7CGT39Z9YGJ">SDK Data Storage</h2><p>The SDK keeps everything on the device until the server accepts it, so nothing recorded is lost when the application is closed, killed, or offline. It uses two places:</p><ul>
<li data-list-item-id="e0e1f017f3f3128ec1bbbe9c08e342482">
<strong>An SQLite database for the request queue</strong>: <code>CountlyRequests.sqlite</code>, with the <code>-wal</code> and <code>-shm</code> files SQLite keeps next to it. It holds every request waiting to be sent, crash reports included, up to <code>storedRequestsLimit</code> requests (1000 by default). Each change is written as one transaction.</li>
<li data-list-item-id="ebb4583be17f94839975f4ef3d61f4c8b">
<code><strong>UserDefaults</strong></code><strong> for everything else</strong>: the device ID, the events recorded but not yet moved into a request (at most 1000), the remote config values, the SDK behavior settings, the push token state, and the health check counters.</li>
</ul><p>The database is in the Application Support directory. On macOS it is in a folder named after the bundle identifier, and on tvOS it is in the Caches directory, the only directory tvOS guarantees to be writable. A named instance has its own database file, with the instance's name in the file name, and its own <code>UserDefaults</code> keys.</p><p>The database survives problems on its own:</p><ul>
<li data-list-item-id="e9aa07a9507255a1ce19cfa216f0b4e1a">A database that cannot be opened, such as a protected file on a locked device, is left alone and opened later.</li>
<li data-list-item-id="ef0f30cc1393f8158d836ab71ddf521ee">A corrupt database is set aside with a <code>.corrupt</code> extension and a new one is started.</li>
<li data-list-item-id="ed34f46d57b09567d6307b23d79a2061f">If the application crashes while a change is being written, the queue goes to <code>CountlyRequests.pending</code> instead, and the next launch adds it back.</li>
</ul><p>The Countly iOS SDK keeps its queue in a file named <code>Countly.dat</code>. On the first launch after you move to the Swift SDK, its requests are added to the database and the file is removed. See <a href="#h_01M74QBNDCM89BGKGSEE14515T">Moving from the iOS SDK</a>.</p><h2 id="h_01M74QBNDEG3BQ1FCK8R3R56HQ">Multiple Instances</h2><p>Several instances can run side by side. Each one owns its storage, device ID, request queue, timers, and log level, so one application can report to two app keys or two servers at once without them seeing each other's data:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">let analyticsConfig = CountlyConfig(appKey: "SECOND_APP_KEY", host: "https://YOUR_COUNTLY_SERVER")
let analytics = Countly.instance(named: "analytics")
analytics.start(with: analyticsConfig)
analytics.events.recordEvent("opened_from_widget")</code></pre><ul>
<li data-list-item-id="e978d107cfcdd7276d76e3ac322b42a06">
<code>Countly.instance(named:)</code> creates the instance if needed but never starts it, so holding a reference cannot begin collecting data by accident. An empty name is refused.</li>
<li data-list-item-id="ec0c5d4f9e3eb1914c9cd92e4b3a1d57f">
<code>Countly.getInstance(named:)</code> returns an existing instance or <code>nil</code>, and <code>Countly.listInstances()</code> returns the names in use.</li>
<li data-list-item-id="eaa8df28b443690222c47acb749fe4a57">
<code>halt(clearStorage:)</code> stops an instance and keeps it registered, so it can be started again. With <code>clearStorage: true</code> it erases everything the instance stored.</li>
<li data-list-item-id="e6e9660c4097aec9d06363d955b42e440">
<code>Countly.removeInstance(named:)</code> stops a named instance, drops it from the registry, and keeps its stored data.</li>
<li data-list-item-id="e1258eb53c824b41f39064208f0fe9092">Push notifications belong to the default instance only, because the device token and the notification taps belong to the whole process.</li>
</ul><h2 id="h_01M74QBNDFTQXEXMCKWWXA07YV">Using the SDK from Objective-C</h2><p>The interface is available to Objective-C under the same names, apart from the SwiftUI <code>countlyView</code> modifier:</p><pre class="wysiwyg-code-block"><code class="language-objectivec objectivec">@import Countly;

CountlyConfig *config = [[CountlyConfig alloc] initWithAppKey:@"YOUR_APP_KEY" host:@"https://YOUR_COUNTLY_SERVER"];
config.consents = @[@(ConsentFeatureSessions), @(ConsentFeatureEvents)];
[Countly.shared startWithConfig:config];

[Countly.shared.events recordEvent:@"purchase" segmentation:@{@"item": @"hat"}];
[Countly.shared.views startView:@"Checkout" segmentation:nil];</code></pre><p>Swift default arguments do not exist in Objective-C, so pass <code>nil</code> for an argument you would leave out in Swift. A value Swift keeps as an optional enum or an array of enums, such as <code>config.pushTestMode</code> or <code>config.consents</code>, is an <code>NSNumber</code> holding the enum value.</p><h1 id="h_01M74QBNDGZMTJ84R2MXR2TJMB">SDK Logging</h1><p>Set <code>enableDebug</code> to see the SDK's internal log in the Xcode console. <code>internalLogLevel</code> picks the lowest level printed, debug by default:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.enableDebug = true
config.internalLogLevel = .verbose</code></pre><p>The levels are <code>.error</code>, <code>.warning</code>, <code>.info</code>, <code>.debug</code>, and <code>.verbose</code>. <code>disableSDKLoggingInProduction</code> keeps the console quiet in release builds even when <code>enableDebug</code> is on.</p><h3 id="h_01M74QBNDH7V0PJD57ET1RW4ZK">Logger Delegate</h3><p>To receive the log lines yourself, for example to forward them to your own logging, set a <code>loggerDelegate</code>. It gets every line at the configured level, also when <code>enableDebug</code> is off:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">final class LogForwarder: NSObject, CountlyLoggerDelegate {
    func internalLog(_ log: String, level: CountlyLogLevel) {
        print("Countly", level.rawValue, log)
    }
}</code></pre><pre class="wysiwyg-code-block"><code class="language-swift swift">let forwarder = LogForwarder()
config.loggerDelegate = forwarder</code></pre><div class="callout callout--info"><p>The config holds the delegate weakly, so keep a strong reference to it for as long as the SDK runs.</p></div><h2 id="h_01M74QBNDJSSCRNQ4ESPY9K8PR">SDK Log Gathering</h2><p>If a user reports a problem you cannot reproduce, you can ask the SDK on that user's device to send its own log lines to your Countly server. Start log gathering from the user's profile in Countly (<strong>Open SDK Debugger</strong> in the profile's menu) and pick the log levels to collect. The request reaches the SDK with the SDK behavior settings, so gathering starts the next time the SDK fetches them on that device. The lines are uploaded in batches, also when logging is disabled in the app. When consent is required, a line is uploaded only after the consent of the feature that wrote it is given.</p><h2 id="h_01M74QBNDK0BY5QHFECQGRTCPB">Connection Test</h2><p>When data from a user does not reach your server, a connection test shows which Countly endpoints that user's device can reach. Request it from the user's profile in Countly (<strong>Open SDK Debugger</strong>, then <strong>Connection test</strong>). The SDK picks the request up with its next SDK behavior settings fetch, checks every endpoint it depends on, and reports for each one whether it answered, with the HTTP status and the response time. The report needs no consent.</p><h1 id="h_01M74QBNDMRMXZJ6W45SP4JQ42">Crash Reporting</h1><h2 id="h_01M74QBNDNQ60H3HB2BGBYHB8K">Automatic Crash Handling</h2><p>Add <code>.crashReporting</code> to <code>features</code> to catch uncaught exceptions and fatal signals:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.features = [.crashReporting]</code></pre><p>A crash is written to storage while the process goes down and sent on the next launch, so nothing is sent from inside the crash handler. The SDK chains to any handler installed before it, and a signal the application ignores, such as SIGPIPE, is left alone.</p><div class="callout callout--info"><p>A named instance installs the automatic handlers only when its own <code>features</code> includes crash reporting.</p></div><h2 id="h_01M74QBNDP3R3HBH6M69FYYQ6S">Recording Handled Errors</h2><p>Report an error you caught with <code>recordError</code>. A Swift error is reported with its type as the crash type, and an <code>NSError</code> with its domain:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">enum StorageError: Error {
    case diskFull
}

do {
    throw StorageError.diskFull
} catch {
    Countly.shared.crashes.recordError(error, segmentation: ["screen": "settings"])
}</code></pre><p>An error known only by name, an <code>NSException</code>, a stack trace of your own, and fatal errors are recorded too:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.crashes.recordError("Payment failed", isFatal: false, stackTrace: Thread.callStackSymbols)

let exception = NSException(name: .genericException, reason: "Unexpected state", userInfo: nil)
Countly.shared.crashes.recordException(exception, isFatal: false, segmentation: ["build": "beta"])</code></pre><p>Without a stack trace, the SDK records the stack of the calling thread.</p><h2 id="h_01M74QBNDQ50DFY9CSF6ZVPJ4S">Crash Breadcrumbs</h2><p>Breadcrumbs are short log lines sent with the next crash report, describing what the user did before it:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.crashes.addCrashBreadcrumb("Opened the checkout screen")
Countly.shared.crashes.clearCrashBreadcrumbs()</code></pre><p>At most 100 breadcrumbs are kept, the oldest one dropped first. <code>sdkInternalLimits.maxBreadcrumbCount</code> changes the limit.</p><h2 id="h_01M74QBNDRY5T9VEJPK82JNBES">Custom Crash Segmentation</h2><p>Segmentation given at start, or set later, is sent with every crash report:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.crashSegmentation = ["flavor": "paid"]</code></pre><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.crashes.setCrashSegmentation(["flavor": "paid", "theme": "dark"])</code></pre><p>Segmentation passed with a single report wins over both.</p><h2 id="h_01M74QBNDSVG2NXMPV9DF3SZM7">Crash Filtering</h2><p>Set <code>crashes.crashFilterCallback</code> to inspect each report before it is sent. Return <code>true</code> to drop the report. The report can also be changed in place, for example to remove sensitive data:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.crashes.crashFilterCallback = { crash in
    if crash.crashDescription.contains("SECRET") {
        return true
    }
    crash.crashSegmentation["filtered"] = true
    return false
}</code></pre><p>The callback gets the stack trace, the name, the description, the breadcrumbs, the segmentation, and the device metrics of the report.</p><h2 id="h_01M74QBNDTZACHF6NW2BZVNPHY">Symbolication</h2><p>Crash reports carry the binary images, the build UUID, and the CPU architecture the server needs to symbolicate them. Upload the dSYM file of each build as described in the <a href="https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RP2HVF94RFG0TJY063">iOS SDK documentation</a>, then symbolicate reports in Countly as described <a href="https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RPGRH26TX797Y456S7">here</a>.</p><h1 id="h_01M74QBNDVQDQM8P4MFEEVQTVZ">Events</h1><h2 id="h_01M74QBNDWBZN4J3ZRDZDC9ZBC">Recording Events</h2><p>An event has a key and, optionally, segmentation, a count, a sum, and a duration in seconds:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">let events = Countly.shared.events
events.recordEvent("level_finished")
events.recordEvent("purchase", segmentation: ["item": "hat", "price_tier": 2], count: 1, sum: 9.99)
events.recordEvent("video_watched", segmentation: ["video": "intro"], duration: 42)</code></pre><p>Segmentation values can be strings, numbers, booleans, dates, or arrays of these. A count below one is recorded as 1, and a sum or duration that is not a finite number, or a negative duration, as 0, with a warning in the log.</p><p>Events are held in memory and in storage and sent in batches: after <code>eventSendThreshold</code> events (100 by default), with every session update, and when the application goes to the background.</p><h2 id="h_01M74QBNDXKDRDG61WMFARJPCQ">Timed Events</h2><p>A timed event measures its own duration from start to end:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">let events = Countly.shared.events
events.startEvent("checkout")
events.endEvent("checkout", segmentation: ["payment": "card"], count: 1, sum: 24.5)

events.startEvent("tutorial")
events.cancelEvent("tutorial")</code></pre><p>Starting an event that is already running, or ending or cancelling one that is not, is ignored with a warning.</p><h1 id="h_01M74QBNDY72WVJRJNDSZJHRVV">Sessions</h1><h2 id="h_01M74QBNDZ9RNV3DKBDMPYPERC">Automatic Session Tracking</h2><p>By default the SDK begins a session when the application comes to the foreground, updates it every <code>updateSessionPeriod</code> seconds, and ends it when the application goes to the background. On macOS the session also ends when the application hides or quits, and the next activation begins a new one. On watchOS the session follows the extension's active state.</p><p>Session durations come from a monotonic clock, so changing the device's date and time cannot stretch or shrink a session.</p><h2 id="h_01M74QBNE0SQJWCYP37KMP6PXC">Manual Sessions</h2><p>Set <code>manualSessionHandling</code> to control sessions yourself:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.manualSessionHandling = true</code></pre><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.sessions.beginSession()
Countly.shared.sessions.updateSession()
Countly.shared.sessions.endSession()</code></pre><p>Events recorded inside a session are sent before it ends. Beginning a session that is running, or updating or ending one that is not, is ignored with a warning.</p><h3 id="h_01M74QBNE13XMRAQ1JH8P6XC55">Hybrid Mode</h3><p>With <code>enableManualSessionControlHybridMode</code> you begin and end sessions yourself while the SDK sends the periodic updates:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.manualSessionHandling = true
config.enableManualSessionControlHybridMode = true</code></pre><h2 id="h_01M74QBNE2VYQG691V7NDYXAG3">Update Session Period</h2><p><code>updateSessionPeriod</code> is the interval of session updates and event batches, 60 seconds by default and 20 seconds on watchOS:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.updateSessionPeriod = 30</code></pre><h1 id="h_01M74QBNE3VRDTJHVCGCM3GABE">Content Zone</h1><p>The content zone shows content made with the content builder in Countly, such as announcements and journey steps. Content needs a web view, so it is available on iOS, visionOS, and macOS. On tvOS and watchOS these calls are ignored and nothing is fetched.</p><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.content.enterContentZone()</code></pre><p>After entering, the SDK asks the server for content at the start and then every <code>content.zoneTimerInterval</code> seconds, and shows what it gets as an overlay. Leave the zone when content should no longer appear:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.content.exitContentZone()</code></pre><p><code>refreshContentZone()</code> asks again as soon as everything queued has reached the server, and <code>previewContent(_:)</code> shows a single content by its 24 character ID, for checking a content before you publish it.</p><div class="callout callout--info"><p>Content is not shown in temporary device ID mode or while <code>disableWebView</code> is set, and the SDK asks for nothing while a content or a feedback widget is already on screen.</p></div><h2 id="h_01M74QBNE4P85X7N0PH3ZAKNXZ">Fine Tuning Content</h2><p><code>zoneTimerInterval</code> takes 30 seconds by default and 15 seconds or more. After a content closes, the next fetch waits two intervals:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.content.zoneTimerInterval = 60</code></pre><h2 id="h_01M74QBNE5FY06A093JTNQD2G9">Content Callback</h2><p><code>globalContentCallback</code> tells you when a content was completed or closed, with the data the content sent:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.content.globalContentCallback = { status, data in
    switch status {
    case .completed:
        print("Content completed", data)
    case .closed:
        print("Content closed", data)
    @unknown default:
        break
    }
}</code></pre><h2 id="h_01M74QBNE6Y48G5CWMHP5G5WBB">Deep Links</h2><p>Content can open links. To handle a link yourself, set <code>contentURLHandler</code> and return <code>true</code> when you handled it. The links you do not handle are opened by the SDK. By default every scheme is allowed except the dangerous ones, such as <code>javascript</code> and <code>file</code>, which are never opened. To allow only some schemes, list them in <code>allowedLinkSchemes</code>:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.content.allowedLinkSchemes = ["https", "myapp"]
config.content.contentURLHandler = { url in
    guard url.scheme == "myapp" else { return false }
    print("Open", url)
    return true
}</code></pre><h2 id="h_01M74QBNE7T6FBN2SWNMK5BPE9">Display Options</h2><p><code>webViewDisplayOption</code> decides whether content covers the whole screen (<code>.immersive</code>) or stays inside the safe area (<code>.safeArea</code>). <code>overlayCornerRadius</code> rounds the overlay's corners:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.content.webViewDisplayOption = .safeArea
config.content.overlayCornerRadius = 12</code></pre><h2 id="h_01M74QBNE8GVGPXZXXJA8ABNKY">Reloading Content on Stall</h2><p>With <code>enableContentReloadOnStall</code>, a content that has not finished loading after <code>contentReloadOnStallTimeout</code> milliseconds (1000 by default) is loaded again:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.content.enableContentReloadOnStall = true
config.content.contentReloadOnStallTimeout = 2000</code></pre><h2 id="h_01M74QBNE9QT6X55AR64CV0F5G">Disabling Zoom and Rotation</h2><pre class="wysiwyg-code-block"><code class="language-swift swift">config.content.disableZoom = true
config.content.disableRotation = true</code></pre><p><code>disableZoom</code> stops the user from zooming content, and <code>disableRotation</code> keeps a content in the orientation it was shown in.</p><h2 id="h_01M74QBNEAWVGR3KP90PQX4Z3J">Global Content Segmentation</h2><p>Segmentation set here is recorded with every content and feedback widget event:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.content.setGlobalContentSegmentation(["campaign": "spring"])</code></pre><h1 id="h_01M74QBNEB83HQKFY4Y5HEHYFN">View Tracking</h1><h2 id="h_01M74QBNECS44MTBB570RB1N1G">Automatic Views</h2><p>On iOS, tvOS, and visionOS, <code>enableAutomaticViewTracking</code> reports every view controller that appears, by its title or class name. A SwiftUI hosting controller is reported under the name of the view it hosts:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.enableAutomaticViewTracking = true</code></pre><h3 id="h_01M74QBNEDR8199FEX198G7JPZ">Automatic View Exceptions</h3><p>Exclude screens by their reported name, their class name, or a superclass, at start or later:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.automaticViewTrackingExclusionList = ["SplashViewController", "Onboarding"]</code></pre><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.views.addAutoViewTrackingExclusionList(["DebugMenu"])</code></pre><p>A view controller can name itself by adopting <code>CountlyAutoViewTrackingName</code>. <code>disableSwizzling</code> turns automatic view tracking off for its instance.</p><h3 id="h_01M74QBNEE5Q3DZHGVGWMDK852">SwiftUI Views</h3><p>A SwiftUI screen names itself with the <code>countlyView</code> modifier, which reports the view when it appears and stops it when it disappears. It works with automatic view tracking on or off:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">import SwiftUI
import Countly

struct CheckoutView: View {
    var body: some View {
        Text("Checkout")
            .countlyView("Checkout", segmentation: ["step": 2])
    }
}</code></pre><p>For a named instance, pass it: <code>countlyView("Checkout", instance: analytics)</code>.</p><h2 id="h_01M74QBNEF9RSRZWEJ4KBSQ8QH">Manual View Recording</h2><h3 id="h_01M74QBNEGVRSGN8E3CZEWCHTD">Auto Stopped Views</h3><p>An auto stopped view ends when the next one starts:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.views.startAutoStoppedView("Home", segmentation: ["tab": "featured"])</code></pre><h3 id="h_01M74QBNEH2NH9F9DB58Z1P184">Regular Views</h3><p>A regular view runs until you stop it, so several can run at once. Starting one returns its ID:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">let viewID = Countly.shared.views.startView("Product", segmentation: ["sku": "A-12"])</code></pre><h3 id="h_01M74QBNEJB98QMSFD8GB1Z9ZW">Stopping Views</h3><pre class="wysiwyg-code-block"><code class="language-swift swift">let views = Countly.shared.views
if let viewID = views.startView("Product") {
    views.stopView(id: viewID, segmentation: ["scrolled": true])
}
views.stopView(name: "Home")
views.stopAllViews(segmentation: nil)</code></pre><p>Of several open views with one name, stopping by name stops the last one started.</p><h3 id="h_01M74QBNEK7AZ6693HFCC3RYS1">Pausing and Resuming Views</h3><pre class="wysiwyg-code-block"><code class="language-swift swift">let views = Countly.shared.views
if let viewID = views.startView("Video") {
    views.pauseView(id: viewID)
    views.resumeView(id: viewID)
}</code></pre><p>A paused view stops counting time until it resumes. Every running view stops when the application goes to the background and starts again as a new visit when it returns.</p><h3 id="h_01M74QBNEMQA8KHGM2HZDJH8NR">Adding Segmentation to Started Views</h3><pre class="wysiwyg-code-block"><code class="language-swift swift">let views = Countly.shared.views
if let viewID = views.startView("Search") {
    views.addSegmentation(toViewWithID: viewID, segmentation: ["results": 12])
}
views.addSegmentation(toViewWithName: "Search", segmentation: ["filter": "price"])</code></pre><h2 id="h_01M74QBNENFJJEHSY6PX024C43">Global View Segmentation</h2><p>Global view segmentation is added to every view. Set it at start, replace it, or merge new values into it:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.globalViewSegmentation = ["app_flavor": "pro"]</code></pre><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.views.setGlobalViewSegmentation(["app_flavor": "pro"])
Countly.shared.views.updateGlobalViewSegmentation(["theme": "dark"])</code></pre><p>Segmentation given to a single view wins over the global values.</p><h1 id="h_01M74QBNEP9BHP68NFNVFZNXS0">Device ID Management</h1><p>The SDK generates a device ID on the first start and keeps it. To use your own, set <code>deviceID</code> before start:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.deviceID = "user-1234"</code></pre><h2 id="h_01M74QBNEQZ506504XG1P5ED00">Changing Device ID</h2><p><code>setID</code> picks the merge behavior for you: an ID the SDK generated is merged into the new one on the server, and an ID you supplied is not. To choose yourself, call one of the explicit methods:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">let deviceID = Countly.shared.deviceID
deviceID.setID("user-1234")
deviceID.changeWithMerge("user-1234")
deviceID.changeWithoutMerge("user-5678")</code></pre><p>Merging keeps the user's history under the new ID, which suits a user logging in. A change without merge starts a new user: the SDK first sends what belongs to the leaving user, ends the session, and removes the consent given for them.</p><h2 id="h_01M74QBNER1SVKY1Y1FBSQXZQ0">Temporary Device ID</h2><p>In temporary device ID mode the SDK keeps recording but sends nothing until a real device ID is set, so a user who is not identified yet does not create a profile of their own:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.temporaryDeviceIDMode = true</code></pre><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.deviceID.enableTemporaryIDMode()
Countly.shared.deviceID.disableTemporaryIDMode("user-1234")</code></pre><p>The requests held back go out under the device ID set when the mode ends. Without an ID, the SDK returns to the device ID used before the mode began.</p><h2 id="h_01M74QBNES0H06XTARMY04NXT1">Retrieving Current Device ID</h2><pre class="wysiwyg-code-block"><code class="language-swift swift">let current = Countly.shared.deviceID.current
let type = Countly.shared.deviceID.type
let isTemporary = Countly.shared.deviceID.isTemporaryIDMode
print(current ?? "-", type.map { "\($0)" } ?? "-", isTemporary)</code></pre><p>The type is <code>.developerSupplied</code>, <code>.sdkGenerated</code>, or <code>.temporary</code>.</p><h2 id="h_01M74QBNET7KVC4Z4FHJE27EX5">Resetting Stored Device ID</h2><p><code>resetStoredDeviceID</code> drops the stored device ID at start, so the configured one, or a new generated one, is used:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.resetStoredDeviceID = true</code></pre><h1 id="h_01M74QBNEVMYZF3H97C1CFEYEN">Push Notifications</h1><p>Push notifications work on iOS, visionOS, and macOS, through the default instance. Before integrating, set up your credentials in Countly as described <a href="https://support.countly.com/hc/en-us/articles/360037753511#h_01HNF5NAJ41Y4YT87PGV5HKE39">here</a>.</p><h2 id="h_01M74QBNEW128B9KQJSNNET77T">Integration</h2><p>In Xcode, add the <strong>Push Notifications</strong> capability and the <strong>Remote notifications</strong> background mode to your app target. Then add <code>.pushNotifications</code> to <code>features</code> and set the test mode of the build:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.features = [.pushNotifications]
config.pushTestMode = .development</code></pre><p>Use <code>.development</code> for builds run from Xcode, <code>.testFlightOrAdHoc</code> for TestFlight and ad hoc builds, and leave it <code>nil</code> for App Store builds.</p><p>With push on, the SDK claims the two remote notification registration callbacks of your application delegate and the <code>UNUserNotificationCenter</code> delegate, and always calls your own implementations afterwards. The device token is reported, a tapped notification records its action event, and its link is opened.</p><h2 id="h_01M74QBNEX6XEKMR2PAT5730HN">Enabling Push</h2><p>Ask the user for permission when it suits your application:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.push.askForNotificationPermission()</code></pre><p>To choose the notification types, pass <code>UNAuthorizationOptions</code> raw values, and receive the answer in a callback:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">let options = UNAuthorizationOptions([.alert, .badge, .sound]).rawValue
Countly.shared.push.askForNotificationPermission(options: options) { granted, error in
    print("Push permission", granted, error as Any)
}</code></pre><p>Add <code>.provisional</code> to the options to get provisional permission without a prompt; such notifications arrive quietly in the Notification Center.</p><h2 id="h_01M74QBNEYZD8NJWKDGVQE7YQZ">Manually Handling Notifications</h2><p>Set <code>disableAutomaticPushHandling</code> to keep the SDK out of both delegates, and forward the callbacks yourself:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.disableAutomaticPushHandling = true</code></pre><pre class="wysiwyg-code-block"><code class="language-swift swift">final class AppDelegate: NSObject, UIApplicationDelegate, UNUserNotificationCenterDelegate {
    func application(_ application: UIApplication,
                     didRegisterForRemoteNotificationsWithDeviceToken deviceToken: Data) {
        Countly.didRegisterForRemoteNotifications(deviceToken: deviceToken)
    }

    func application(_ application: UIApplication,
                     didFailToRegisterForRemoteNotificationsWithError error: Error) {
        Countly.didFailToRegisterForRemoteNotifications(error: error)
    }

    func userNotificationCenter(_ center: UNUserNotificationCenter,
                                didReceive response: UNNotificationResponse,
                                withCompletionHandler completionHandler: @escaping () -&gt; Void) {
        Countly.handleNotificationResponse(response)
        completionHandler()
    }
}</code></pre><p>A tap handed over before the SDK started is kept and recorded at start. To record a button tap from a notification you show yourself, call <code>recordAction(for:clickedButtonIndex:)</code>.</p><h2 id="h_01M74QBNEZ3D1PAR4453PJCB3T">Rich Media</h2><p>Action buttons and media attachments need a notification service extension. Add a <strong>Notification Service Extension</strong> target, link the <code>CountlyNotificationService</code> library to it, and forward the request:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">import UserNotifications
import CountlyNotificationService

final class NotificationService: UNNotificationServiceExtension {
    override func didReceive(_ request: UNNotificationRequest,
                             withContentHandler contentHandler: @escaping (UNNotificationContent) -&gt; Void) {
        CountlyNotificationService.didReceive(request, withContentHandler: contentHandler)
    }
}</code></pre><p>The extension keeps your own notification categories and downloads the attachment before the notification is shown.</p><h2 id="h_01M74QBNF0W6EM45BQ1WMZ5XB9">Deep Links</h2><p>A tapped notification opens its link. <code>pushActionHandler</code> sees the link first and can take it over by returning <code>true</code>. By default every scheme is allowed except the dangerous ones, which are never opened. To allow only some schemes, list them in <code>pushAllowedLinkSchemes</code>. The action is recorded either way:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.pushAllowedLinkSchemes = ["https", "myapp"]
config.pushActionHandler = { link, userInfo in
    guard let link, link.scheme == "myapp" else { return false }
    print("Handle", link, userInfo.count)
    return true
}</code></pre><h2 id="h_01M74QBNF1QTJHBGM37EW8N9SE">Advanced Setup</h2><h3 id="h_01M74QBNF2Z4Y36Z2E7BEAMY7R">Disabling Alerts Shown by Notifications</h3><p>By default a notification that arrives while the application is in the foreground is shown as a banner. <code>doNotShowAlertForNotifications</code> turns that off.</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.doNotShowAlertForNotifications = true</code></pre><h3 id="h_01M74QBNF3XGFNQ7QHT69P1B09">Always Sending Push Tokens</h3><p>By default the token is sent once the user allowed notifications. <code>sendPushTokenAlways</code> sends it whatever the permission, so the server holds it if permission arrives later:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.sendPushTokenAlways = true</code></pre><h3 id="h_01M74QBNF452ZMV9W0E6RJ3Z1S">Sending or Clearing the Token</h3><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.push.recordPushNotificationToken()
Countly.shared.push.clearPushNotificationToken()</code></pre><p>Clearing sends an empty token, so the server stops sending notifications to the device.</p><h3 id="h_01M74QBNF56ZN8R1TWHX4D6S9A">macOS Launch Notification</h3><p>On macOS, pass the user info of the launch notification to <code>launchNotification</code>, so a tap that launched the application is recorded:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">func applicationDidFinishLaunching(_ notification: Notification) {
    let config = CountlyConfig(appKey: "YOUR_APP_KEY", host: "https://YOUR_COUNTLY_SERVER")
    config.features = [.pushNotifications]
    config.launchNotification = notification.userInfo
    Countly.shared.start(with: config)
}</code></pre><p>The SDK reports the same token twice within a minute only once, and a failed registration sends nothing, so the token the server holds stays.</p><h1 id="h_01M74QBNF6C2R4RGEXW906615G">User Location</h1><h2 id="h_01M74QBNF7ZD5D09084KR3YKPS">Setting Location</h2><p>By default the server works out the user's location from the IP address. To set it yourself, pass the values at start or later. They go with the next session start, or on their own when no session is coming:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.location = CLLocationCoordinate2D(latitude: 38.42, longitude: 27.14)
config.city = "Izmir"
config.isoCountryCode = "TR"
config.ipAddress = "192.0.2.1"</code></pre><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.location.recordLocation(CLLocationCoordinate2D(latitude: 38.42, longitude: 27.14),
                                       city: "Izmir",
                                       isoCountryCode: "TR",
                                       ipAddress: nil)</code></pre><h2 id="h_01M74QBNF8MJB9E089Z81KREKV">Disabling Location</h2><p>Disabling location erases the location stored on the server and stops it from being inferred:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.disableLocation = true</code></pre><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.location.disableLocationInfo()</code></pre><h1 id="h_01M74QBNF9GJSBX58RD2PBEJ40">Remote Config</h1><p>Remote config lets you change your application's behavior from Countly without a new release. Values are stored on the device until replaced or cleared.</p><h2 id="h_01M74QBNFAJKVHWJ4JP0C0JFKH">Downloading Values</h2><h3 id="h_01M74QBNFBSV63YTJ7S6KN2YVS">Automatic Remote Config Triggers</h3><p>With <code>enableRemoteConfigAutomaticTriggers</code>, the SDK downloads every value at start, after a device ID change, and when consent for remote config is given:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.enableRemoteConfigAutomaticTriggers = true
config.enableRemoteConfigValueCaching = true</code></pre><p><code>enableRemoteConfigValueCaching</code> keeps the values a later download did not return, instead of clearing them.</p><h3 id="h_01M74QBNFCG4P2QGD4KG5W7FKZ">Manual Calls</h3><pre class="wysiwyg-code-block"><code class="language-swift swift">let remoteConfig = Countly.shared.remoteConfig
remoteConfig.downloadKeys { result, error, fullValueUpdate, values in
    print(result == .success, error as Any, fullValueUpdate, values.keys)
}
remoteConfig.downloadSpecificKeys(["button_color", "welcome_text"])
remoteConfig.downloadOmittingKeys(["large_payload"])</code></pre><p>The result is <code>.success</code>, <code>.networkIssue</code>, or <code>.error</code>. Empty keys are ignored, and a list with no usable key downloads every value.</p><h2 id="h_01M74QBNFD2FVGFZYVEKFDF4S9">Accessing Values</h2><pre class="wysiwyg-code-block"><code class="language-swift swift">let remoteConfig = Countly.shared.remoteConfig
let color = remoteConfig.getValue("button_color")
if let value = color.value as? String, color.isCurrentUsersData {
    print("Use", value)
}
let all = remoteConfig.getAllValues()
print(all.count)</code></pre><p><code>isCurrentUsersData</code> is false when the value was downloaded for a different user than the current one.</p><h2 id="h_01M74QBNFE2325N0B983DFR8SM">Clearing Stored Values</h2><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.remoteConfig.clearAll()</code></pre><h2 id="h_01M74QBNFF89NQCTTR65YQK5C0">Global Download Callbacks</h2><p>Register callbacks to hear about every download, at start or later:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.remoteConfigRegisterGlobalCallback { result, error, fullValueUpdate, values in
    print("Downloaded", values.count)
}</code></pre><pre class="wysiwyg-code-block"><code class="language-swift swift">let remoteConfig = Countly.shared.remoteConfig
let token = remoteConfig.registerDownloadCallback { result, _, _, _ in
    print(result == .success)
}
if let token {
    remoteConfig.removeDownloadCallback(token)
}
remoteConfig.removeAllDownloadCallbacks()</code></pre><h2 id="h_01M74QBNFGGTS0ARF7DBG8AT2S">A/B Testing</h2><p>A/B testing assigns a user to an experiment variant through remote config keys. Enrolling tells the server the user takes part.</p><h3 id="h_01M74QBNFH2E3DXHXVJYN94Q7Z">Enrollment on Download</h3><pre class="wysiwyg-code-block"><code class="language-swift swift">config.enrollABOnRCDownload = true</code></pre><h3 id="h_01M74QBNFJ9WS36G5V1FDZ33YT">Enrollment on Access</h3><pre class="wysiwyg-code-block"><code class="language-swift swift">let value = Countly.shared.remoteConfig.getValueAndEnroll("button_color")
let values = Countly.shared.remoteConfig.getAllValuesAndEnroll()
print(value.value as Any, values.count)</code></pre><h3 id="h_01M74QBNFK0SKT0ZX5TS75EHQ5">Enrollment on Action</h3><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.remoteConfig.enrollIntoABTests(forKeys: ["button_color"])</code></pre><h3 id="h_01M74QBNFM4PPSY8AMCS2ZM6ZS">Exiting A/B Tests</h3><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.remoteConfig.exitABTests(forKeys: ["button_color"])</code></pre><p>An empty list exits every A/B test.</p><h3 id="h_01M74QBNFNQF20PH075NXF5DHZ">Testing Variants</h3><p>For testing, you can download the experiments and their variants and enroll into a variant of your choice:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">let remoteConfig = Countly.shared.remoteConfig
remoteConfig.testingDownloadVariantInformation { result, error in
    print(remoteConfig.testingGetAllVariants())
}
remoteConfig.testingEnrollIntoVariant(key: "button_color", variantName: "Variant A") { result, error in
    print(result == .success)
}</code></pre><h1 id="h_01M74QBNFP3PDSK5A8QJ83PJRH">User Feedback</h1><p>Feedback widgets (surveys, NPS, and ratings) are made in Countly and shown in a web view, so they are available on iOS, visionOS, and macOS. Learn more about them <a href="https://support.countly.com/hc/en-us/articles/4652903481753">here</a>.</p><h2 id="h_01M74QBNFQ163TKXSDX07GAA4G">Feedback Widgets</h2><p>Show a widget by its ID, name, or tag. Without one, the first widget of that type is shown:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">let feedback = Countly.shared.feedback
feedback.presentNPS()
feedback.presentSurvey("onboarding")
feedback.presentRating("app_rating") { state in
    switch state {
    case .appeared: print("Shown")
    case .closed: print("Closed")
    case .failed: print("Could not be shown")
    @unknown default: break
    }
}</code></pre><p>To pick a widget yourself, get the list of widgets available to the user and present one:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.feedback.getAvailableFeedbackWidgets { widgets, error in
    guard let widget = widgets?.first(where: { $0.type == .survey }) else { return }
    widget.present { state in
        print(state.rawValue)
    }
}</code></pre><h3 id="h_01M74QBNFR97PRPESBPH2W8ZF3">Manual Reporting</h3><p>To show the questions in your own interface, get the widget's data and record the answer. An NPS answer needs a whole number <code>rating</code> from 0 to 10, and a rating from 1 to 5:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.feedback.getAvailableFeedbackWidgets { widgets, _ in
    guard let widget = widgets?.first(where: { $0.type == .nps }) else { return }
    widget.getWidgetData { data, error in
        widget.recordResult(["rating": 9, "comment": "Great"])
    }
}</code></pre><p>Recording <code>nil</code> reports the widget as closed without an answer.</p><h2 id="h_01M74QBNFSB3MKQR5ZZVK2XJN4">Star Rating</h2><p>The legacy rating widget can be reported with your own interface. It needs a rating from 1 to 5 and the star rating consent:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.feedback.recordRatingWidget(id: "WIDGET_ID", rating: 4, email: "user@domain.com", comment: "Nice", userCanBeContacted: true)</code></pre><h1 id="h_01M74QBNFTP3Y1E2R4HW78TTBJ">User Profiles</h1><p>User properties describe the user. They are collected locally and sent with <code>save()</code>, at a session start or update, and before a device ID change:</p><h2 id="h_01M74QBNFVZHVYKB8S2PJ2CF3B">Default User Properties</h2><pre class="wysiwyg-code-block"><code class="language-swift swift">let profile = Countly.shared.userProfile
profile.setProperties([
    "name": "Ada L.",
    "username": "ada",
    "email": "ada@domain.com",
    "organization": "Countly",
    "phone": "+15555555555",
    "gender": "F",
    "byear": 1990,
    "picture": "https://domain.com/ada.png"
])
profile.save()</code></pre><p>On iOS and visionOS, <code>picturePath</code> with a local file path uploads the image.</p><h2 id="h_01M74QBNFW9RZZJYH3BWCBPFWA">Custom User Properties</h2><pre class="wysiwyg-code-block"><code class="language-swift swift">let profile = Countly.shared.userProfile
profile.setProperty("plan", value: "premium")
profile.setProperties(["level": 12, "beta_tester": true])
profile.unsetCustomProperty("old_flag")
profile.save()</code></pre><p>A key that is not a default property is stored as a custom one. To clear a default property, set it to an empty string.</p><h2 id="h_01M74QBNFX21GZMKDFWJ85ERV3">Custom User Property Modifiers</h2><pre class="wysiwyg-code-block"><code class="language-swift swift">let profile = Countly.shared.userProfile
profile.increment("launch_count")
profile.incrementBy("coins", value: 50)
profile.multiply("score", value: 1.5)
profile.max("best_score", value: 980)
profile.min("best_time", value: 42.3)
profile.setOnce("first_seen_screen", value: "home")
profile.push("tags", value: "explorer")
profile.pushUnique("badges", value: "early_bird")
profile.pull("tags", value: "newbie")
profile.save()</code></pre><p><code>clear()</code> drops the changes not saved yet.</p><h2 id="h_01M74QBNFYFCC96QCPCWZ0VYTX">Providing Initial User Properties</h2><p>Properties given at start are sent with the first session:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.providedUserProperties = ["plan": "free", "name": "Ada L."]</code></pre><h2 id="h_01M74QBNFZP6Z87Z58Q4Q60H4T">Orientation Tracking</h2><p>The SDK records the device orientation when it changes. <code>enableOrientationTracking</code> turns it off:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.enableOrientationTracking = false</code></pre><h1 id="h_01M74QBNG0NBS8AT79SBJKK84Q">User Consent</h1><p>With <code>requiresConsent</code>, nothing is collected until the user gives consent for a feature:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.requiresConsent = true</code></pre><h2 id="h_01M74QBNG1ACV0YG2P350V19E9">Feature Names</h2><figure class="wysiwyg-table"><table>
<thead><tr>
<th>Feature</th>
<th>What it covers</th>
</tr></thead>
<tbody>
<tr>
<td><code>.sessions</code></td>
<td>Session tracking</td>
</tr>
<tr>
<td><code>.events</code></td>
<td>Events</td>
</tr>
<tr>
<td><code>.viewTracking</code></td>
<td>Views</td>
</tr>
<tr>
<td><code>.userDetails</code></td>
<td>User properties</td>
</tr>
<tr>
<td><code>.crashReporting</code></td>
<td>Crash reports and handled errors</td>
</tr>
<tr>
<td><code>.pushNotifications</code></td>
<td>Push tokens and push actions</td>
</tr>
<tr>
<td><code>.location</code></td>
<td>Location</td>
</tr>
<tr>
<td><code>.attribution</code></td>
<td>Attribution</td>
</tr>
<tr>
<td><code>.remoteConfig</code></td>
<td>Remote config and A/B testing</td>
</tr>
<tr>
<td><code>.feedback</code></td>
<td>Feedback widgets</td>
</tr>
<tr>
<td><code>.starRating</code></td>
<td>The legacy star rating</td>
</tr>
<tr>
<td><code>.content</code></td>
<td>The content zone</td>
</tr>
<tr>
<td><code>.metrics</code></td>
<td>Device metrics</td>
</tr>
</tbody>
</table></figure><h2 id="h_01M74QBNG23JN8NJHW1KDBV9MG">Setup During Init</h2><pre class="wysiwyg-code-block"><code class="language-swift swift">config.requiresConsent = true
config.consents = [.sessions, .events, .viewTracking]</code></pre><p><code>enableAllConsents</code> gives every consent at start.</p><h2 id="h_01M74QBNG3C3TJ367FFVACMZ7Q">Changing Consent</h2><pre class="wysiwyg-code-block"><code class="language-swift swift">let consent = Countly.shared.consent
consent.giveConsent(for: [.sessions, .events])
consent.cancelConsent(for: .location)
consent.giveAllConsents()
consent.cancelAllConsents()
print(consent.hasConsent(for: .events))</code></pre><p>The consent state is sent to the server only when a call changed something. Withdrawing a consent stops the feature at once: withdrawing views closes every open view, and withdrawing push sends an empty token.</p><h2 id="h_01M74QBNG4CN71SK4A9AV8DTPS">Feature Groups</h2><pre class="wysiwyg-code-block"><code class="language-swift swift">let consent = Countly.shared.consent
consent.createFeatureGroup("analytics", features: [.sessions, .events, .viewTracking])
consent.setConsentFeatureGroup("analytics", given: true)
print(consent.hasConsent(forGroup: "analytics"))</code></pre><div class="callout callout--info"><p>The server can lift or require consent with SDK behavior settings, which wins over the configuration while the settings contain it.</p></div><h1 id="h_01M74QBNG58WA92BJS1VTY1TQD">Security and Privacy</h1><h2 id="h_01M74QBNG6JNHVNJV4ZPZCTS28">Parameter Tamper Protection</h2><p>Set the same salt in Countly (<strong>Management &gt; Applications</strong>, <strong>Salt for checksum</strong>) and in <code>secretSalt</code>. Every request then carries a checksum the server checks:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.secretSalt = "YOUR_SALT"</code></pre><h2 id="h_01M74QBNG7C5F016DW2WT3NXBD">SSL Certificate Pinning</h2><p>Add the certificate of your server to your application bundle and list its file name in <code>pinnedCertificates</code>. Requests to a server whose key matches none of them are refused:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.pinnedCertificates = ["count.ly.cer"]</code></pre><div class="callout callout--warning"><p>While certificates are pinned, the SDK refuses a server URL that is not https.</p></div><h2 id="h_01M74QBNG8C7VRJ5BWHZS2KJRD">Using a Self-Signed Server Certificate</h2><p><code>shouldIgnoreTrustCheck</code> accepts a server certificate the system does not trust. Use it only for testing.</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.shouldIgnoreTrustCheck = true</code></pre><h1 id="h_01M74QBNG9NVD90T1S0SGGPX8B">Other Features and Notes</h1><h2 id="h_01M74QBNGAAHZ1KEZ6TV3XAR42">SDK Config Parameters Explained</h2><p>These are the properties of <code>CountlyConfig</code> you can set before calling <code>start(with:)</code>, grouped by feature. Only <code>appKey</code> and <code>host</code> are mandatory.</p><p><strong>Core</strong></p><ul>
<li data-list-item-id="ea51f7f8c8d0a359081cd93dd17373c63">
<strong>appKey</strong>: Mandatory. The app key of your application in Countly, from <strong>Management &gt; Applications</strong>.</li>
<li data-list-item-id="ee01c6e9421dd755e7e4f6f452944bd4b">
<strong>host</strong>: Mandatory. The URL of your Countly server, starting with <code>https://</code>, or <code>http://</code> when no certificate is pinned.</li>
<li data-list-item-id="ec4510a4738faa34a3ee6fab45b6f846b">
<strong>deviceID</strong> (default generated): A device ID of your own. Without one, the SDK generates one on the first start and keeps it.</li>
<li data-list-item-id="e77d9a03f7fbb144ba97ebced54d0db70">
<strong>features</strong> (default empty): Optional features to switch on: <code>.crashReporting</code> and <code>.pushNotifications</code>.</li>
<li data-list-item-id="ee563935dbfd3993142d6072b0159db5e">
<strong>instanceName</strong> (default not set): The name of a named instance, checked against the name given to <code>Countly.instance(named:)</code>. Leave it unset for the default instance.</li>
<li data-list-item-id="e2f5789ab32201b134b85a20e619ea01b">
<strong>customMetrics</strong> (default empty): Device metrics to override or add, sent with the session start.</li>
<li data-list-item-id="e3b95cf3b2c7baf9822ffb2b537906678">
<strong>sdkName and sdkVersion</strong> (default not set): The name and version a bridge SDK reports in place of this SDK's own.</li>
</ul><p><strong>Sessions and Events</strong></p><ul>
<li data-list-item-id="e33b8c4d95a6a0c0fe4dd275daeafd44a">
<strong>manualSessionHandling</strong> (default <code>false</code>): Leaves beginning, updating, and ending sessions to your application.</li>
<li data-list-item-id="e6a8c8db7f8ab1d9e55362704821ef57e">
<strong>enableManualSessionControlHybridMode</strong> (default <code>false</code>): With manual sessions, the SDK still sends the periodic session updates.</li>
<li data-list-item-id="e4060859429fc1e558b44382be7232327">
<strong>updateSessionPeriod</strong> (default <code>60</code>, <code>20</code> on watchOS): Seconds between session updates and event batches.</li>
<li data-list-item-id="eadbd8b4f2d899faa95b4f7ef0a067537">
<strong>eventSendThreshold</strong> (default <code>100</code>): The number of recorded events that sends a batch before the next session update.</li>
<li data-list-item-id="e2df1f91af1feccd6616e701c87f7c012">
<strong>enableOrientationTracking</strong> (default <code>true</code>): Records the device orientation when it changes.</li>
</ul><p><strong>Views</strong></p><ul>
<li data-list-item-id="eed38b2d8da3e817c3e297b0b7de1818f">
<strong>enableAutomaticViewTracking</strong> (default <code>false</code>): Reports view controllers automatically on iOS, tvOS, and visionOS.</li>
<li data-list-item-id="e70360ff61898a1db07dadf53477268d5">
<strong>automaticViewTrackingExclusionList</strong> (default empty): View names, class names, or superclasses that automatic view tracking skips.</li>
<li data-list-item-id="ea861dbe2d13b9d0a438befe41fcf1361">
<strong>disableSwizzling</strong> (default <code>false</code>): Turns automatic view tracking off for this instance.</li>
<li data-list-item-id="ed220973ed3c5aa8de58b7511a24ba579">
<strong>globalViewSegmentation</strong> (default not set): Segmentation added to every view.</li>
<li data-list-item-id="e33df88c8448102e56745e7680fc429c5">
<strong>disableViewRestartForManualRecording</strong> (default <code>false</code>): Keeps manual views stopped after the application returns from the background.</li>
</ul><p><strong>Device ID and Consent</strong></p><ul>
<li data-list-item-id="ea7bd01c15b1bb1c8361e79685668dfe5">
<strong>temporaryDeviceIDMode</strong> (default <code>false</code>): Starts in temporary device ID mode, which sends nothing until a device ID is set.</li>
<li data-list-item-id="efee013e9e959f510790974c274384e53">
<strong>resetStoredDeviceID</strong> (default <code>false</code>): Drops the stored device ID at start.</li>
<li data-list-item-id="ec1b43b34814a95c85d5d2b548483e61d">
<strong>requiresConsent</strong> (default <code>false</code>): Collects nothing until consent is given for a feature.</li>
<li data-list-item-id="ea6d054100b8e105893174f5ac27716f6">
<strong>consents</strong> (default empty): The features consent is given for at start.</li>
<li data-list-item-id="ef71c466bb2f6e599e8bf0241ce232bfa">
<strong>enableAllConsents</strong> (default <code>false</code>): Gives consent for every feature at start.</li>
</ul><p><strong>Push Notifications</strong></p><ul>
<li data-list-item-id="e58386530e236d7139bed602047c4ec03">
<strong>pushTestMode</strong> (default not set): <code>.development</code> for builds run from Xcode and <code>.testFlightOrAdHoc</code> for TestFlight and ad hoc builds. Leave it unset for App Store builds.</li>
<li data-list-item-id="e5c67d3cb461dd7ebeee4aa751b132c26">
<strong>sendPushTokenAlways</strong> (default <code>false</code>): Sends the token even when the user has not allowed notifications.</li>
<li data-list-item-id="eca9f9557016f821ab29b1f3a559335c1">
<strong>disableAutomaticPushHandling</strong> (default <code>false</code>): Keeps the SDK out of the notification delegates, so you forward the callbacks yourself.</li>
<li data-list-item-id="efdac3740f6235b877a366834c37a8331">
<strong>doNotShowAlertForNotifications</strong> (default <code>false</code>): Shows no banner for a notification that arrives while the application is in the foreground.</li>
<li data-list-item-id="e85eadf7ceaee1d20dfde6bded49444ec">
<strong>launchNotification</strong> (default not set): The user info of the notification that launched a macOS application.</li>
<li data-list-item-id="e1b4498c5f14812adcebc4a64a22c18be">
<strong>pushActionHandler</strong> (default not set): Sees the link of a tapped notification first and can take it over.</li>
<li data-list-item-id="e40e4872295c34d3f45c7c51472d29052">
<strong>pushAllowedLinkSchemes</strong> (default empty): The schemes notification links may open. Empty allows every scheme except the dangerous ones.</li>
</ul><p><strong>Location and User Profiles</strong></p><ul>
<li data-list-item-id="e250253f38a1563b80e028d5dfc548853">
<strong>location, city, isoCountryCode, and ipAddress</strong> (default not set): The user's location, sent with the next session start.</li>
<li data-list-item-id="ec1bdcc390934a03322a7132f8bd43761">
<strong>disableLocation</strong> (default <code>false</code>): Erases the location stored on the server and stops it from being inferred.</li>
<li data-list-item-id="eab28ee10d709743d439d7dc6aeaabca2">
<strong>providedUserProperties</strong> (default not set): User properties applied before the first request leaves the device.</li>
</ul><p><strong>Remote Config</strong></p><ul>
<li data-list-item-id="e1aaa84f376b2ed0e940dd66ebc836944">
<strong>enableRemoteConfigAutomaticTriggers</strong> (default <code>false</code>): Downloads every value at start and after a device ID change.</li>
<li data-list-item-id="ee54b5da4277744885a81385e40c471b7">
<strong>enableRemoteConfigValueCaching</strong> (default <code>false</code>): Keeps the values a later download did not return.</li>
<li data-list-item-id="e02c2f55064e1ae1e839c70d256089aca">
<strong>enrollABOnRCDownload</strong> (default <code>false</code>): Enrolls the user into A/B tests when values are downloaded.</li>
<li data-list-item-id="e9ac30301c9d22d1dbe3e40bb0b9bbe7a">
<strong>remoteConfigRegisterGlobalCallback(_:)</strong>: Registers a callback for every remote config download.</li>
</ul><p><strong>Crashes and Attribution</strong></p><ul>
<li data-list-item-id="e79d199be89ab053c7375ab516a09f4bd">
<strong>crashSegmentation</strong> (default not set): Segmentation added to every crash report.</li>
<li data-list-item-id="e98ffd335497f7ca2d96dd367778a79b8">
<strong>crashes.crashFilterCallback</strong> (default not set): Inspects each crash report before it is sent. Return <code>true</code> to drop it.</li>
<li data-list-item-id="efcb7001009ae8674fc91bb00e35e5b07">
<strong>campaignType and campaignData</strong> (default not set): Direct attribution, sent at start when both are set.</li>
<li data-list-item-id="e0e308f2006ee47054ba7069e652412ea">
<strong>indirectAttribution</strong> (default not set): Advertising identifiers, such as the IDFA, sent at start.</li>
</ul><p><strong>Content</strong></p><ul>
<li data-list-item-id="e6c5d2b1e12c4b05e6961d621cc77d014">
<strong>content.zoneTimerInterval</strong> (default <code>30</code>, at least <code>15</code>): Seconds between content fetches.</li>
<li data-list-item-id="eaf31990520f68c339d76ba9e6f05ba28">
<strong>content.globalContentCallback</strong> (default not set): Told when a content is completed or closed.</li>
<li data-list-item-id="e13ce14d990c51762f3cc87c73c7a7229">
<strong>content.contentURLHandler</strong> (default not set): Handles a link from content first.</li>
<li data-list-item-id="e6ac500cbe72528166a1bde21472083db">
<strong>content.allowedLinkSchemes</strong> (default empty): The schemes links from content and feedback widgets may open. Empty allows every scheme except the dangerous ones.</li>
<li data-list-item-id="e3e7602ebaf19b76c1788ba3860a58977">
<strong>content.webViewDisplayOption</strong> (default <code>.immersive</code>, <code>.safeArea</code> on macOS): Whether content covers the whole screen or stays inside the safe area.</li>
<li data-list-item-id="e6e574e424b0ca048a09629b6231ec2fe">
<strong>content.overlayCornerRadius</strong> (default not set): The corner radius of the overlay. On macOS the window's radius is used when it is not set.</li>
<li data-list-item-id="e14a584007f3b5c4b57ded155430cc16e">
<strong>content.enableContentReloadOnStall</strong> (default <code>false</code>): Loads a content again when it has not finished loading after <code>contentReloadOnStallTimeout</code> milliseconds (<code>1000</code> by default).</li>
<li data-list-item-id="e53829b6d06d36543524b5d84ee1478cb">
<strong>content.disableZoom and content.disableRotation</strong> (default <code>false</code>): Stops the user from zooming content, and keeps a content in the orientation it was shown in.</li>
<li data-list-item-id="e3672fffa42fed2b6f663355763d60a8d">
<strong>content.showWidgetsWithinApp</strong> (default <code>false</code>): On macOS, keeps content and feedback widgets inside the application window.</li>
</ul><p><strong>Networking and Security</strong></p><ul>
<li data-list-item-id="e352d712198b440ef4f0120a249b63df5">
<strong>requestTimeoutDuration</strong> (default <code>30</code>): Seconds before a request times out.</li>
<li data-list-item-id="e9a7d75bd0deb0bb5fa5a2b860e84d220">
<strong>failedRequestCooldown</strong> (default <code>60</code>): Seconds the request queue waits after a failed request.</li>
<li data-list-item-id="ec8beea8d89b8748befe21f73ec939410">
<strong>storedRequestsLimit</strong> (default <code>1000</code>): Requests kept in the queue. Beyond it, the oldest is dropped.</li>
<li data-list-item-id="e733305bdea95a360c435ec497fa890a4">
<strong>requestDropAgeHours</strong> (default <code>0</code>): Drops queued requests older than this many hours. <code>0</code> keeps them.</li>
<li data-list-item-id="eefe28c2827862c4ce4de182c0306c7b7">
<strong>disableGradualRequestCleaner</strong> (default <code>false</code>): Trims a queue over <code>storedRequestsLimit</code> in one step instead of 100 requests at a time.</li>
<li data-list-item-id="ea94240cf4d28d43688f4d80e477faded">
<strong>customNetworkRequestHeaders</strong> (default not set): HTTP headers added to every request.</li>
<li data-list-item-id="e91b859cdb876dae8eb914a24636facb6">
<strong>urlSessionConfiguration</strong> (default <code>.default</code>): The URL session configuration used for every request.</li>
<li data-list-item-id="ef6d3c8eda3c96f4ec4ff4ae883381133">
<strong>secretSalt</strong> (default not set): The salt for the request checksum, the same as in Countly.</li>
<li data-list-item-id="e54106a7f2af78b35c99dc493e5ab0895">
<strong>pinnedCertificates</strong> (default empty): Certificate files bundled with the application. The server's key must match one of them.</li>
<li data-list-item-id="e24c6e2819925a409509b190d551fb97d">
<strong>shouldIgnoreTrustCheck</strong> (default <code>false</code>): Skips the server trust evaluation. Use it only for testing.</li>
<li data-list-item-id="e4ce50968bff960bf294b3ad31866437b">
<strong>disableBackoffMechanism</strong> (default <code>false</code>): Keeps sending at the usual pace when the server answers slowly.</li>
<li data-list-item-id="ee8ea372ee6e4a691f87cb24f4f439a20">
<strong>disableWebView</strong> (default <code>false</code>): Never shows content or feedback widgets.</li>
</ul><p><strong>Logging, Behavior Settings, and Diagnostics</strong></p><ul>
<li data-list-item-id="e1c2c7816b730f2c310e3acf79b17108a">
<strong>enableDebug</strong> (default <code>false</code>): Prints the SDK's log to the console.</li>
<li data-list-item-id="ee29477f73d5415dc389d8d5efbfa3a4d">
<strong>internalLogLevel</strong> (default <code>.debug</code>): The lowest level that is logged.</li>
<li data-list-item-id="ee3a9afcf1fcdfb2fa779452367747b05">
<strong>disableSDKLoggingInProduction</strong> (default <code>false</code>): Keeps console logs off in release builds, even with <code>enableDebug</code> set.</li>
<li data-list-item-id="e272d0720e4d94653d88a2d97dec3cecf">
<strong>loggerDelegate</strong> (default not set): Receives every log line at the configured level.</li>
<li data-list-item-id="ea5c0481f1da516ced653c218d63fc63f">
<strong>sdkBehaviorSettings</strong> (default not set): SDK behavior settings as a JSON string, applied before the first fetch.</li>
<li data-list-item-id="e923192be7f0ba331595dbcb98f9a7ef3">
<strong>disableSDKBehaviorSettingsUpdates</strong> (default <code>false</code>): Stops the SDK from fetching SDK behavior settings.</li>
<li data-list-item-id="e5ea5b7704271847ac4db43f529b1ff55">
<strong>disableHealthCheck</strong> (default <code>false</code>): Turns off the health check sent at start.</li>
<li data-list-item-id="e09e273df79719b69d71b40f689102958">
<strong>experimental.enablePreviousNameRecording and experimental.enableVisibilityTracking</strong> (default <code>false</code>): Experimental segmentation, described in <a href="#h_01M74QBNGP1XWFV6KPHGN9Z7M3">Experimental Features</a>.</li>
</ul><p>The limits on <code>sdkInternalLimits</code> are described in <a href="#h_01M74QBNGM8DTYG4CCVQXXYY9G">SDK Internal Limits</a>.</p><h2 id="h_01M74QBNGBM6Y53JT97T7SXNZD">Changing Host and App Key</h2><p>A running instance can move to another server or app. What belongs to the old app is sent under the old key first:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.setNewHost("https://another.server.ly")
Countly.shared.setNewAppKey("ANOTHER_APP_KEY")</code></pre><p>The request queue can then be brought in line with <code>requestQueue.replaceAllAppKeysInQueueWithCurrentAppKey()</code> or <code>requestQueue.removeDifferentAppKeysFromQueue()</code>.</p><h2 id="h_01M74QBNGCAT2YEE0GVZMWVVZA">Interacting with the Request Queue</h2><pre class="wysiwyg-code-block"><code class="language-swift swift">let queue = Countly.shared.requestQueue
print(queue.count)
queue.attemptToSendStoredRequests()
queue.flushQueues()</code></pre><p><code>flushQueues()</code> deletes every queued request and recorded event.</p><h2 id="h_01M74QBNGDN2C0ZCE9TQXHDFTZ">SDK Behavior Settings</h2><p>SDK behavior settings let you change the SDK's behavior from Countly, such as switching tracking off or changing limits. The SDK fetches them at start and every few hours. To apply settings before the first fetch, pass them as a JSON string, and <code>disableSDKBehaviorSettingsUpdates</code> keeps the SDK from fetching:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.sdkBehaviorSettings = #"{"v":2,"t":0,"c":{"tracking":true}}"#
config.disableSDKBehaviorSettingsUpdates = false</code></pre><h2 id="h_01M74QBNGEXR9GY7VKS3KYV7FF">Backoff Mechanism</h2><p>When the server answers slowly, the SDK waits before sending more, so a busy server is not flooded. <code>disableBackoffMechanism</code> turns this off.</p><h2 id="h_01M74QBNGFF0H87K1E1Q4RBJCQ">Health Checks</h2><p>The SDK sends one health check per launch with counts of its own errors and warnings, which show in Countly under <strong>Management &gt; SDK Manager</strong>. <code>disableHealthCheck</code> turns it off.</p><h2 id="h_01M74QBNGG0MXC33N39KK4XQST">Attribution</h2><p>Report the campaign a user came from:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.attribution.recordDirectAttribution(campaignType: "countly", campaignData: #"{"cid":"CAMPAIGN_ID","cuid":"USER_ID"}"#)
Countly.shared.attribution.recordIndirectAttribution(["idfa": "IDFA_VALUE"])</code></pre><p>Both can be given at start with <code>campaignType</code> and <code>campaignData</code>, and <code>indirectAttribution</code>.</p><h2 id="h_01M74QBNGHM2ZF4WXFG1QWHZWD">Custom Metrics</h2><p>Override or add device metrics sent with the session start:</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.customMetrics = ["_app_version": "2.1.0-beta", "store": "enterprise"]</code></pre><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.recordMetrics(["_carrier": "Example Telecom"])</code></pre><h2 id="h_01M74QBNGJ55B504BJMWZ57P25">Custom HTTP Header Values</h2><pre class="wysiwyg-code-block"><code class="language-swift swift">config.customNetworkRequestHeaders = ["X-Tenant": "acme"]</code></pre><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.addCustomNetworkRequestHeaders(["X-Tenant": "globex"])</code></pre><p>Every request is an HTTP POST. <code>urlSessionConfiguration</code> lets you supply a URL session configuration of your own.</p><h2 id="h_01M74QBNGKW7NAJG2F48AD3YAK">Direct Requests</h2><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.addDirectRequest(["custom_param": "value"])</code></pre><p>Keys the SDK sets itself, such as the device ID and the app version, are dropped.</p><h2 id="h_01M74QBNGM8DTYG4CCVQXXYY9G">SDK Internal Limits</h2><p>The SDK limits the data you record, so that a mistake cannot send large amounts of it to your server. A value over its limit is truncated, and where a count is limited the oldest items are dropped. Set the limits on <code>sdkInternalLimits</code> before start. SDK behavior settings can change them later. You can check the exact parameters these limits affect <a href="https://support.countly.com/hc/en-us/articles/9290669873305#sdk_internal_limits">here</a>.</p><h3 id="h_01M74SV17AVRP26VMQBAQHZWN4">Key Length</h3><p>Limits the length of every key you set, such as event keys, view names, segmentation keys, and user property keys (default: 128 characters):</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.sdkInternalLimits.maxKeyLength = 64</code></pre><h3 id="h_01M74SV17BNA951F3F22YH9JX5">Value Size</h3><p>Limits the length of string values, such as segmentation values and user property values (default: 256 characters). A profile picture URL has its own limit, <code>maxValueSizePicture</code> (default: 4096 characters):</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.sdkInternalLimits.maxValueSize = 128</code></pre><h3 id="h_01M74SV17CRQSERD1QV8WEXNEM">Segmentation Values</h3><p>Limits the number of key-value pairs in one segmentation (default: 100):</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.sdkInternalLimits.maxSegmentationValues = 50</code></pre><h3 id="h_01M74SV17DDW7TBX1V6QKMKPNJ">Breadcrumb Count</h3><p>Limits the number of crash breadcrumbs kept. Recording one more drops the oldest (default: 100):</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.sdkInternalLimits.maxBreadcrumbCount = 50</code></pre><h3 id="h_01M74SV17EAVC1WGS7JM07JX26">Stack Trace Lines Per Thread</h3><p>Limits the number of stack trace lines recorded per thread (default: 30):</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.sdkInternalLimits.maxStackTraceLinesPerThread = 20</code></pre><h3 id="h_01M74SV17FGMHSSGHZQ12ZYVEY">Stack Trace Line Length</h3><p>Limits the characters of each stack trace line and of the crash message (default: 200):</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.sdkInternalLimits.maxStackTraceLineLength = 150</code></pre><h2 id="h_01M74QBNGN3RGHRXHY2A2D8HSC">Suspending and Halting</h2><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.shared.suspend()
Countly.shared.resume()
Countly.shared.halt(clearStorage: false)</code></pre><p><code>suspend()</code> sends what is pending and closes the session, and <code>resume()</code> continues tracking. <code>halt(clearStorage:)</code> stops the instance; with <code>clearStorage: true</code> it erases everything it stored.</p><h2 id="h_01M74QBNGP1XWFV6KPHGN9Z7M3">Experimental Features</h2><p><code>experimental.enablePreviousNameRecording</code> adds the previous view's name to views and the current view's name and the previous event's key to events. <code>experimental.enableVisibilityTracking</code> records whether the application was visible when an event was recorded.</p><pre class="wysiwyg-code-block"><code class="language-swift swift">config.experimental.enablePreviousNameRecording = true
config.experimental.enableVisibilityTracking = true</code></pre>