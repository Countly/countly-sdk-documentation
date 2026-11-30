---
title: "iOS, watchOS, tvOS & macOS (22.06.0)"
id: 13896615805337
url: https://support.countly.com/hc/en-us/articles/13896615805337-iOS-watchOS-tvOS-macOS-22-06-0
section: "SDK Archive"
edited_at: 2026-06-12T20:39:19Z
---

<p>This document includes necessary information for integrating the Countly iOS SDK into in your iOS / watchOS / tvOS / macOS applications, and applies to version <code>22.06.0</code>.</p><p>To access the documentation for older versions please click <a href="https://support.count.ly/hc/en-us/articles/10017895289625">here</a>.</p><div class="callout callout--info">
<p><strong>Supported System Versions</strong></p>
<p>The Countly iOS SDK supports the minimum <code>Deployment Target</code> <strong>iOS 10.0</strong> (watchOS 4.0, tvOS 10.0, macOS 10.14) , and it requires Xcode 13.0+.</p>
</div><h1 id="h_01HBKC7Y4NRXHZZWZ3NCWZFZSN">Adding the SDK to the project</h1><p>To add the Countly iOS SDK into your project, you can choose one of the following options:</p><p>- Downloading the Countly iOS SDK source files directly from <a href="https://www.github.com/countly/countly-sdk-ios">GitHub</a> and adding all <code>.h</code> and <code>.m</code> files in <code>countly-ios-sdk</code> folder to your project on Xcode</p><p>- Cloning the Countly iOS SDK <a href="https://github.com/Countly/countly-sdk-ios.git">repo</a> as a Git submodule</p><p>- Using <a href="#swift-package-manager-spm">Swift Package Manager (SPM)</a></p><p>- Using <a href="#carthage">Carthage</a></p><p>- Using <a href="#cocoapods">CocoaPods</a></p><h1 id="h_01HBKC7Y4NWDP5GRSBB0HACCA6">SDK Integration</h1><h2 id="h_01HBKC7Y4NAS6E70CR9BTVAVG5">Minimal Setup</h2><p>In your application delegate, import <code>Countly.h</code>, and <span style="font-weight: 400;">add the following lines at the beginning inside</span><code>application:didFinishLaunchingWithOptions:</code></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">#import "Countly.h"

- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary *)launchOptions
{
    CountlyConfig* config = CountlyConfig.new;
    config.appKey = @"YOUR_APP_KEY";
    config.host = @"https://YOUR_COUNTLY_SERVER";
    [Countly.sharedInstance startWithConfig:config];

    // your code
  
    return YES;
}
</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplicationLaunchOptionsKey: Any]?) -&gt; Bool
{
    let config: CountlyConfig = CountlyConfig()
    config.appKey = "YOUR_APP_KEY"
    config.host = "https://YOUR_COUNTLY_SERVER"
    Countly.sharedInstance().start(with: config)
    
    // your code

    return true
}</code></pre></div>
</div><p><strong>Note:</strong> Make sure you start Countly iOS SDK on the main thread.</p><p><span style="font-weight: 400;">Set your app key and host on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object. Make sure to use the </span><strong>App Key</strong><span style="font-weight: 400;"> (under top right cog &gt; Management &gt; Applications), not the API Key or App ID.</span></p><p><span style="font-weight: 400;">If you are using Countly Enterprise trial servers, the </span><code><span style="font-weight: 400;">host</span></code><span style="font-weight: 400;"> should be </span><code><span style="font-weight: 400;">https://try.count.ly</span></code><span style="font-weight: 400;">, </span><code><span style="font-weight: 400;">https://us-try.count.ly</span></code><span style="font-weight: 400;"> or </span><code><span style="font-weight: 400;">https://asia-try.count.ly</span></code><span style="font-weight: 400;">. Stated simply, it should be the domain from which you are accessing your trial dashboard.</span></p><p><span style="font-weight: 400;">You can run your project and see the first session data immediately displayed on your Countly Server dashboard.</span></p><div class="callout callout--info"><p>If you are in doubt about the correctness of your Countly SDK integration you can learn about methods to verify it from <a href="https://support.count.ly/hc/en-us/articles/900000908046-Getting-started-with-SDKs#how-to-validate-your-countly-integration" target="blank">here</a>.</p></div><h2 id="h_01HBKC7Y4PWG6DDCFS5J8RK0NR">Additional Features</h2><p>If you would like to use additional features, such as <strong>PushNotifications</strong>, <strong>CrashReporting,</strong> and <strong>AutoViewTracking,</strong> <span style="font-weight: 400;">you can specify them in the </span><code><span style="font-weight: 400;">features</span></code><span style="font-weight: 400;"> array on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object before you start:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary *)launchOptions
{
    CountlyConfig* config = CountlyConfig.new;
    config.appKey = @"YOUR_APP_KEY";
    config.host = @"https://YOUR_COUNTLY_SERVER";

    //You can specify additional features you want here
    config.features = @[CLYPushNotifications, CLYCrashReporting, CLYAutoViewTracking];

    [Countly.sharedInstance startWithConfig:config];

    // your code

    return YES;
}</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplicationLaunchOptionsKey: Any]?) -&gt; Bool
{
    let config: CountlyConfig = CountlyConfig()
    config.appKey = "YOUR_APP_KEY"
    config.host = "https://YOUR_COUNTLY_SERVER"

    //You can specify additional features you want here
    config.features = [CLYPushNotifications, CLYCrashReporting, CLYAutoViewTracking]

    Countly.sharedInstance().start(with: config)

    // your code

    return true
}</code></pre></div>
</div><p>Available additional features per platform:</p><pre class="wysiwyg-code-block"><code class="language-swift objectivec">iOS
  CLYPushNotifications
  CLYCrashReporting
  CLYAutoViewTracking

watchOS
  CLYCrashReporting

tvOS
  CLYCrashReporting
  CLYAutoViewTracking

macOS
  CLYPushNotifications
  CLYCrashReporting</code></pre><h2 id="h_01HBKC7Y4P7B8YN7Z9D40XW5WF">Debug Mode</h2><p><span style="font-weight: 400;">If you would like to enable the Countly iOS SDK to debug mode, which logs internal info, errors, and warnings into your console, you can set the </span><code><span style="font-weight: 400;">enableDebug</span></code><span style="font-weight: 400;"> flag on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object before starting Countly.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.enableDebug = YES;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.enableDebug = true</code></pre></div>
</div><p>Internal logging works only for Development environment where <code>DEBUG</code> flag is set in target's Build Settings.</p><h3 id="h_01HBKC7Y4P7VWD0W7E148YXAD6">Logger Delegate</h3><p>For receiving the Countly iOS SDK's internal logs even in production builds, you can set <code>loggerDelegate</code> property on the <code>CountlyConfig</code> object. If set, the Countly iOS SDK will forward its internal logs to this delegate object regardless of <code>enableDebug</code> initial config value.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.loggerDelegate = self; //or any other object to act as CountlyLoggerDelegate</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.loggerDelegate = self //or any other object to act as CountlyLoggerDelegate</code></pre></div>
</div><p><code>internalLog:</code> method declared as <code>required</code> in <code>CountlyLoggerDelegate</code> protocol will be called with log <code>NSString</code>.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">// CountlyLoggerDelegate protocol method
- (void)internalLog:(NSString *)log
{

}
</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">// CountlyLoggerDelegate protocol method
func internalLog(_ log: String)
{

}
</code></pre></div>
</div><h2 id="h_01HBKC7Y4PJM9MMXK5DTTF0T8M">Device ID</h2><h3 id="h_01HBKC7Y4P8WXPFWX9VQP2XA4R">Default Device ID</h3><p><span style="font-weight: 400;">On iOS, iPadOS, and tvOS, the default device ID is the Identifier For Vendor (IDFV). On watchOS and macOS, it is a persistently stored random </span><code><span style="font-weight: 400;">NSUUID</span></code><span style="font-weight: 400;"> string.</span></p><p><span style="font-weight: 400;">You can configure the device ID using the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object and helper methods:</span></p><h3 id="h_01HBKC7Y4P0CRMZ5VJ3VPRVD4S">Using a Custom Device ID</h3><p><span style="font-weight: 400;">If you would like to use a custom device ID, you can set the </span><code><span style="font-weight: 400;">deviceID</span></code><span style="font-weight: 400;"> property on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object. If the </span><code><span style="font-weight: 400;">deviceID</span></code><span style="font-weight: 400;"> property is not set explicitly, a </span><a href="https://support.count.ly/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS#default-device-id" target="_self">default device ID</a><span style="font-weight: 400;"> will be used depending on the platform.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.deviceID = @"customDeviceID";  //Optional custom device ID</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.deviceID = "customDeviceID"  //Optional custom device ID</code></pre></div>
</div><p><strong>Note:</strong> <span style="font-weight: 400;">Once set, the device ID will be persistently stored on the device after the first app launch, and the </span><code><span style="font-weight: 400;">deviceID</span></code><span style="font-weight: 400;"> property will be ignored on the following app launches, until the app is deleted and re-installed or a </span><code><span style="font-weight: 400;">resetStoredDeviceID</span></code><span style="font-weight: 400;"> flag is set. For further details, please see the </span><a href="https://support.count.ly/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS#resetting-stored-device-id" target="_self" rel="undefined">Resetting Stored Device ID</a><span style="font-weight: 400;"> section.</span></p><h2 id="h_01HBKC7Y4PTKERBDHD7ARSVV4Q">SDK Data Storage</h2><p>The Countly iOS SDK uses <code>NSUserDefaults</code> and a simple data file named <code>Countly.dat</code> under <code>NSApplicationSupportDirectory</code> (<code>NSCachesDirectory</code> for tvOS).</p><div class="callout callout--info">
<p><strong>Countly Code Generator</strong></p>
<p><a href="https://code.count.ly">The Countly Code Generator</a> can be used to generate Countly iOS SDK code snippets easily and fast. You can provide values for your events, user profiles, or just start with basic integration. It will generate the necessary code for you.</p>
</div><h1 id="h_01HBKC7Y4PVNMMXCK4XHE80B20">Crash Reporting</h1><h2 id="h_01HBKC7Y4PRK3S5V560T33EFAG">Automatic Crash Handling</h2><p><span style="font-weight: 400;">For Countly Crash Reporting, you'll need to specify </span><code><span style="font-weight: 400;">CLYCrashReporting</span></code><span style="font-weight: 400;"> in </span><code><span style="font-weight: 400;">features</span></code><span style="font-weight: 400;"> array on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object before starting Countly.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.features = @[CLYCrashReporting];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.features = [CLYCrashReporting]</code></pre></div>
</div><p><span style="font-weight: 400;">With this feature, the Countly iOS SDK will generate a crash report if your application crashes due to an exception and send it to the Countly Server for further inspection. If a crash report cannot be delivered to the server (e.g. no internet connection, unavailable server) at the time of the crash, the Countly iOS SDK will then store the crash report locally in order to make another attempt at a later time.</span></p><h2 id="h_01HBKC7Y4PQAHJ5FB0XXKH3PXY">Handled Exceptions</h2><p><span style="font-weight: 400;">You can manually record all handled exceptions, except for automatically reported unhandled exceptions and crashes:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">NSException* myException = [NSException exceptionWithName:@"MyException" reason:@"MyReason" userInfo:@{@"key":@"value"}];

[Countly.sharedInstance recordHandledException:myException];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">let myException : NSException = NSException.init(name:NSExceptionName(rawValue: "MyException"), reason:"MyReason", userInfo:["key":"value"])

Countly.sharedInstance().recordHandledException(myException)</code></pre></div>
</div><p><span style="font-weight: 400;">You can also manually pass stack trace at the time of the handled exception:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">NSException* myException = [NSException exceptionWithName:@"MyException" reason:@"MyReason" userInfo:@{@"key":@"value"}];

[Countly.sharedInstance recordHandledException:myException withStackTrace:[NSThread callStackSymbols]];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">let myException : NSException = NSException.init(name:NSExceptionName(rawValue: "MyException"), reason:"MyReason", userInfo:["key":"value"])

Countly.sharedInstance().recordHandledException(myException, withStackTrace: Thread.callStackSymbols)</code></pre></div>
</div><h2 id="h_01HBKC7Y4PZ3N36BFRW0R1GBCQ">Crash Breadcrumbs</h2><p><span style="font-weight: 400;">You can use the </span><code><span style="font-weight: 400;">recordCrashLog:</span></code> <span style="font-weight: 400;">method to receive custom logs with the crash reports. Logs generated by the </span><code><span style="font-weight: 400;">recordCrashLog:</span></code><span style="font-weight: 400;">method are stored in a non-persistent structure and are delivered to the Countly Server only in the case of a crash.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance recordCrashLog:@"This is a custom crash log."];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">Countly.sharedInstance().recordCrashLog("This is a custom crash log.")</code></pre></div>
</div><p>There is a limit for the number of crash logs to be stored on the device. By default it is 100. You can change it using <code><span style="font-weight: 400;">crashLogLimit</span></code><span style="font-weight: 400;"> property on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.crashLogLimit = 500;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.crashLogLimit = 500</code></pre></div>
</div><p>If number of stored crash logs reaches the limit, SDK will start to drop oldest crash log while appending the newest one.</p><h2 id="h_01HBKC7Y4P53CZ3W3JVX4MG5VN">Crash Report Contents</h2><p>A crash report includes the following information:</p><h3 id="h_01HBKC7Y4PCM23FHS5Y6H9NR00">Default Crash Report Information</h3><pre class="wysiwyg-code-block"><code class="language-swift objectivec">- Exception Info:
  * Exception Name
  * Exception Description
  * Stack Trace
  * Binary Images

- Device Static Info:
  * Device Type
  * Device Architecture
  * Resolution
  * Total RAM
  * Total Disk

- Device Dynamic Info:
  * Used RAM
  * Used Disk
  * Battery Level
  * Connection Type
  * Device Orientation

- OS Info:
  * OS Name
  * OS Version
  * OpenGL ES Version
  * Jailbrake State

- App Info:
  * App Version
  * App Build Number
  * Executable Name
  * Time Since App Launch
  * Background State

- Custom Info:
  * Crash logs recorded using `recordCrashLog:` method
  * Crash segmentation specified in `crashSegmentation` property
</code></pre><h3 id="h_01HBKC7Y4PVA0JGR46KWA68M4S">Custom Crash Segmentation</h3><p><span style="font-weight: 400;">If you would like to use custom crash segmentation, you can set the optional </span><code><span style="font-weight: 400;">crashSegmentation</span></code> dictionary on the <code>CountlyConfig</code> <span style="font-weight: 400;">object.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.crashSegmentation = @{@"key":@"value"};</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift objectivect">config.crashSegmentation = ["key":"value"]</code></pre></div>
</div><h2 id="h_01HBKC7Y4PENJQAYE1VG6HQDEK">Crash Filtering</h2><p><span style="font-weight: 400;">You can set the optional </span><code><span style="font-weight: 400;">crashFilter</span></code> regular expression on the <code>CountlyConfig</code> <span style="font-weight: 400;">object</span> for filtering crash reports and preventing them from being sent to Countly Server. If a crash's name, description or any line of stack trace matches the given regular expression, it will not be sent to Countly Server.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.crashFilter = [NSRegularExpression regularExpressionWithPattern:@".*keyword.*" options:NSRegularExpressionCaseInsensitive error:nil];
</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.crashFilter = try! NSRegularExpression(pattern: ".*keyword.*", options: NSRegularExpression.Options.caseInsensitive)</code></pre></div>
</div><h2 id="h_01HBKC7Y4PP9WX7JCMYB36ZA9E">PLCrashReporter</h2><p>As an alternative to Countly iOS SDK's own exception and signal handling mechanism based on <code><span style="font-weight: 400;">NSSetUncaughtExceptionHandler()</span></code> and <code><span style="font-weight: 400;">signal()</span></code> functions, you can optionally use more advanced <a href="https://github.com/microsoft/plcrashreporter" target="_self">PLCrashReporter</a> as well.</p><p>For using PLCrashReporter instead of default crash handling mechanism you can set <code><span style="font-weight: 400;">shouldUsePLCrashReporter</span></code><span style="font-weight: 400;"> flag on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object.</span></p><p>If set, Countly iOS SDK will be using PLCrashReporter dependency for creating crash reports.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.shouldUsePLCrashReporter = YES;</code></pre></div>
<div class="tab is-hidden">
<pre class="wysiwyg-code-block"><code class="language-swift swift">config.shouldUsePLCrashReporter = true</code></pre>
<pre><span style="background-color: #ffffff;"><span style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;"> </span></span></pre>
</div>
</div><p>And PLCrashReporter framework dependency should be added to your project manually from <a href="https://github.com/microsoft/plcrashreporter/releases" target="_self">its GitHub releases page</a> or via CocoaPods using <code>Countly-PL.podspec</code> instead of default <code>Countly.podspec</code>.</p><p>Existence of PLCrashReporter dependency will be checked using <code><span style="font-weight: 400;">__has_include(&lt;CrashReporter/CrashReporter.h&gt;)</span></code><span style="font-weight: 400;"> preprocessor macro.</span></p><p><strong>Note:</strong> PLCrashReporter option is available only for iOS apps.</p><p><strong>Note:</strong> Currently tested and supported PLCrashReporter version is 1.5.1.</p><h3 id="h_01HBKC7Y4PEQE7N9NK4Q5KQHEY">PLCrashReporter Signal Handler Type</h3><p>PLCrashReporter has two different signal handling implementations with different traits:</p><p>1) BSD: <code><span style="font-weight: 400;">PLCrashReporterSignalHandlerTypeBSD</span></code></p><p>2) Mach: <code><span style="font-weight: 400;">PLCrashReporterSignalHandlerTypeMach</span></code></p><p>For more information about PLCrashReporter please see: https://github.com/microsoft/plcrashreporter</p><p>By default, BSD type will be used. For using Mach type signal handler with PLCrashReporter you can set <code>shouldUseMachSignalHandler</code> flag on the <code>CountlyConfig</code> object.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.shouldUseMachSignalHandler = YES;</code></pre></div>
<div class="tab is-hidden">
<pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.shouldUseMachSignalHandler = true</code></pre>
<pre><span style="background-color: #ffffff;"><span style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;"> </span></span></pre>
</div>
</div><h3 id="h_01HBKC7Y4P36320KV1EFG9WX6S">PLCrashReporter Callback Blocks</h3><p>There is a <code><span style="font-weight: 400;">crashOccuredOnPreviousSessionCallback</span></code> block to be executed when the app is launched again following a crash which is detected by PLCrashReporter on the previous session. It has an <code><span style="font-weight: 400;">NSDictionary</span></code> parameter that represents crash report object. If <code><span style="font-weight: 400;">shouldUsePLCrashReporter</span></code> flag is not set on initial config, this block will never be executed. You can set it <span style="font-weight: 400;">on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.crashOccuredOnPreviousSessionCallback = ^(NSDictionary * crashReport)
{
    NSLog(@"crash report: <a href='mailto:%@",'>%@",</a> crashReport);
};</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.crashOccuredOnPreviousSessionCallback =
{
    (crashReport: [AnyHashable: Any]) in
    print("crash report: \(crashReport)")
}</code></pre></div>
</div><p>And there is also another <code><span style="font-weight: 400;">shouldSendCrashReportCallback</span></code> block to be executed to decide whether the crash report detected by PLCrashReporter on the previous session should be sent to Countly Server or not. If not set, crash report will be sent to Countly Server by default. If set, crash report will be sent to Countly Server only if <code><span style="font-weight: 400;">YES</span></code> is returned. It has an <code><span style="font-weight: 400;">NSDictionary</span></code> parameter that represents crash report object. If <code><span style="font-weight: 400;">shouldUsePLCrashReporter</span></code> flag is not set on initial config, this block will never be executed. You can set it <span style="font-weight: 400;">on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.shouldSendCrashReportCallback = ^(NSDictionary * crashReport)
{
    NSLog(@"crash report: <a href='mailto:%@",'>%@",</a> crashReport);
    return YES;    //NO;     
};</code></pre></div>
<div class="tab is-hidden">
<pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.shouldSendCrashReportCallback =
{
    (crashReport: [AnyHashable: Any]) in
    print("crash report: \(crashReport)")
    return true    //false
}</code></pre>
<pre><span style="background-color: #ffffff;"><span style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;"> </span></span></pre>
</div>
</div><h2 id="h_01HBKC7Y4PBKJ9E9N8WBFZMEMF">Symbolication</h2><div class="callout callout--info">
<p><strong>Countly Enterprise Feature</strong></p>
<p>This feature is only available with <a href="https://count.ly/enterprise-edition">Countly Enterprise </a>subscription.</p>
</div><p><span style="font-weight: 400;">Symbolication is the process of converting stack trace memory addresses in crash reports into human-readable, useful information, such as class/method names, file names, and line numbers.</span></p><p>In order to symbolicate memory addresses, the dSYM files for each build need to be uploaded to the Countly Server.</p><h3 id="h_01HBKC7Y4PGAJX3D44K37MZ9MT">Automatic dSYM Uploading</h3><p><span style="font-weight: 400;">For Automatic dSYM Uploading, you can use the </span><code><span style="font-weight: 400;">countly_dsym_uploader</span></code><span style="font-weight: 400;"> script in the Countly iOS SDK.</span></p><p>To do so, go to the <code>Build Phases</code> <span style="font-weight: 400;">section of your app target and click on the plus ( + ) icon on the top left, then choose</span> <code>New Run Script Phase</code>from the list.</p><div class="img-container"><img src="https://count.ly/images/guide/6dcebf7-Screen_Shot_2017-09-11_at_12.23.12.png"></div><p>Then, add the following snippet:</p><pre class="wysiwyg-code-block"><code class="language-shell">COUNTLY_DSYM_UPLOADER=$(/usr/bin/find $SRCROOT -name "countly_dsym_uploader.sh" | head -n 1)
sh "$COUNTLY_DSYM_UPLOADER" "https://YOUR_COUNTLY_SERVER" "YOUR_APP_KEY"</code></pre><p><span style="font-weight: 400;">Next, select the checkbox</span><code>Run script only when installing</code>.</p><div class="img-container"><img src="https://count.ly/images/guide/2e1174c-db851a5-Screen_Shot_2017-09-11_at_12.31.14.png"></div><p><strong>Note:</strong> Do not forget to replace your server and app key.</p><p><span style="font-weight: 400;">By default, Xcode will generate dSYM files for the Release build configuration, and the </span><code><span style="font-weight: 400;">countly_dsym_uploader</span></code><span style="font-weight: 400;"> script will handle the uploading automatically. You can check for the results on the Report Navigator within Xcode. If the dSYM upload has completed successfully, you will see the</span><code><span style="font-weight: 400;">[Countly] dSYM upload successfully completed.</span></code><span style="font-weight: 400;">message.</span></p><div class="img-container"><img src="https://count.ly/images/guide/4ac2acd-update-img.png"></div><p><span style="font-weight: 400;">If there are any errors while uploading the dSYM file, you can also see these error messages in the Report Navigator. Some of the possible error reasons include: the dSYM file not being created due to build configurations, the dSYM file being created at a non-default location, wrong App ID and/or Countly Server address, or network unavailability.</span></p><h3 id="h_01HBKC7Y4PND7X82EEQG3JDG44">Manual dSYM Uploading</h3><p><span style="font-weight: 400;">In case of an error with Automatic dSYM Uploading, or if you would like to upload your dSYM files manually, you can use our guide for Manual dSYM Uploading </span><a href="https://support.count.ly/hc/en-us/articles/360037261472-Crash-symbolication#uploading-the-symbol-file"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;">. You will also need to use Manual dSYM Uploading if Bitcode is enabled while uploading your app to App Store Connect.</span></p><h3 id="h_01HBKC7Y4PR1K8KDT412J7R2R6">Bitcode Enabled Apps</h3><p><span style="font-weight: 400;">If Bitcode is enabled in your project while uploading your app to App Store Connect, Apple re-compiles your app to optimize it for specific devices. When Apple re-compiles your app, a new dSYM file is generated for the new build, and the dSYM file on your machine will not work for symbolication. So, you will need to receive this new dSYM file manually, then upload it to the Countly Server. In order to get the new dSYM file, you can use App Store Connect or Xcode Organizer.</span></p><p><span style="font-weight: 400;">Using App Store Connect: 1. Login to </span><code><span style="font-weight: 400;">App Store Connect</span></code><span style="font-weight: 400;">. 2. Go to the </span><code><span style="font-weight: 400;">Activity</span></code><span style="font-weight: 400;">tab. 3. Select your app's </span><code><span style="font-weight: 400;">Version</span></code><span style="font-weight: 400;"> and </span><code><span style="font-weight: 400;">Build</span></code><span style="font-weight: 400;"> 4. Under </span><code><span style="font-weight: 400;">General Information</span></code><span style="font-weight: 400;"> click on </span><code><span style="font-weight: 400;">Download dSYM</span></code><span style="font-weight: 400;">. 5. If the downloaded file does not have any extension, add </span><code><span style="font-weight: 400;">.zip</span></code><span style="font-weight: 400;"> and unarchive to see its content.</span></p><p><span style="font-weight: 400;">Using Xcode: 1. Open </span><code><span style="font-weight: 400;">Organizer</span></code><span style="font-weight: 400;"> in Xcode. 2. Go to the </span><code><span style="font-weight: 400;">Archives</span></code><span style="font-weight: 400;"> tab. 3. Select your app from the list on the left and select the archive. 4. Click on </span><code><span style="font-weight: 400;">Download dSYMs...</span></code><span style="font-weight: 400;">.</span><span style="font-weight: 400;"> 5. Xcode inserts the downloaded .dSYM files into the selected archive.</span></p><p><span style="font-weight: 400;">For more information regarding downloading dSYM files from Apple, please see Apple's documentation </span><a href="https://help.apple.com/xcode/mac/current/#/devef5928039"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;">.</span></p><p><span style="font-weight: 400;">After you receive your dSYM file from Apple, you can use our Manual dSYM Uploading </span><a href="https://support.count.ly/hc/en-us/articles/360037261472-Crash-symbolication#uploading-the-symbol-file"><span style="font-weight: 400;">guide</span></a><span style="font-weight: 400;">.</span></p><h3 id="h_01HBKC7Y4Q1JJCY7DZ3VRS8EP2">How to Use Symbolication</h3><p><span style="font-weight: 400;">Once your dSYM file has been uploaded to the Countly Server, you can symbolicate your crash reports coming from that build on the </span><code><span style="font-weight: 400;">Crashes</span></code><span style="font-weight: 400;">panel of your Countly Server.</span></p><p><span style="font-weight: 400;">A crash report symbolicated stack trace appears as follows:</span></p><p>Before symbolication:</p><pre class="wysiwyg-code-block"><code class="language-swift objectivec">YourAppName                               0x000000010006e174 YourAppName + 156020
YourAppName                               0x000000010006d060 YourAppName + 151648
YourAppName                               0x000000010006ad34 YourAppName + 142644
</code></pre><p>After symbolication:</p><pre class="wysiwyg-code-block"><code class="language-swift objectivec">-[MHViewController countlyProductionTest] (in YourAppName) (MHViewController.m:620)
-[MHViewController transitionToMahya] (in YourAppName) (MHViewController.m:443)
-[MHViewController textFieldShouldReturn:] (in YourAppName) (MHViewController.m:210)</code></pre><p><span style="font-weight: 400;">For more information about how to use the Symbolication feature on the Countly Server, please see our Symbolication documentation </span><a href="https://resources.count.ly/v1.0/docs/crash-symbolication"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;">.</span></p><h1 id="h_01HBKC7Y4QXQJVMXC00JHGMFN3">Events</h1><p><span style="font-weight: 400;">Here is a quick summary on how to use event recording methods:</span></p><h2 id="h_01HBKC7Y4QM3SDPSN0RX1M9GCM">Recording Events</h2><p><span style="font-weight: 400;">We have recorded an event named </span><strong>purchase</strong><span style="font-weight: 400;"> with different scenarios in the examples below:</span></p><ul><li data-list-item-id="e537aa02812f7676b72561975f7a59e35">
<strong>purchase</strong> event occurred <strong>1</strong> time</li></ul><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance recordEvent:@"purchase"];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">Countly.sharedInstance().recordEvent("purchase")</code></pre></div>
</div><ul><li data-list-item-id="ef936828b2ea2e4b5aeba7fbe8c59ea97">
<strong>purchase</strong> event occurred <strong>3</strong> times</li></ul><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance recordEvent:@"purchase" count:3];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">Countly.sharedInstance().recordEvent("purchase", count:3)</code></pre></div>
</div><ul><li data-list-item-id="eb4f9311e1cc6bc914afd6f000315a482">
<strong>purchase</strong> event occurred <strong>1</strong> times with the total amount of <strong>3.33</strong>
</li></ul><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance recordEvent:@"purchase" sum:3.33];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().recordEvent("purchase", sum:3.33)</code></pre></div>
</div><ul><li data-list-item-id="e5e114edd7ce8d04f1d6c87d722259ed8">
<strong>purchase</strong> event occurred <strong>3</strong> times with the total amount of <strong>9.99</strong>
</li></ul><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance recordEvent:@"purchase" count:3 sum:9.99];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().recordEvent("purchase", count:3, sum:3.33)</code></pre></div>
</div><ul><li data-list-item-id="e3a27725c8f94a57df06b9abe3c2f2b45">
<strong>purchase</strong> event occurred <strong>1</strong> time from <strong>country</strong> : <strong>Germany</strong>, on <strong>app_version</strong> : <strong>1.0</strong>
</li></ul><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">NSDictionary* dict = @{@"country":@"Germany", @"app_version":@"1.0"};

[Countly.sharedInstance recordEvent:@"purchase" segmentation:dict];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">let dict : Dictionary&lt;String, String&gt; = ["country":"Germany", "app_version":"1.0"]

Countly.sharedInstance().recordEvent("purchase", segmentation:dict)</code></pre></div>
</div><ul><li data-list-item-id="e2a40b083892ee0450deb209236d95afb">
<strong>purchase</strong> event occurred <strong>2</strong> times from <strong>country</strong> : <strong>Germany</strong>, on <strong>app_version</strong> : <strong>1.0</strong>
</li></ul><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">NSDictionary* dict = @{@"country":@"Germany", @"app_version":@"1.0"};

[Countly.sharedInstance recordEvent:@"purchase" segmentation:dict count:2];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">let dict : Dictionary&lt;String, String&gt; = ["country":"Germany", "app_version":"1.0"]

Countly.sharedInstance().recordEvent("purchase", segmentation:dict, count:2)</code></pre></div>
</div><ul><li data-list-item-id="eb4b4f4aa0eb74fa4a4afa4686fe1b1ba">
<strong>purchase</strong> event occurred <strong>2</strong> times with the total amount of <strong>6.66</strong>, from <strong>country</strong>: <strong>Germany</strong>, on <strong>app_version</strong> : <strong>1.0</strong>
</li></ul><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">NSDictionary* dict = @{@"country":@"Germany", @"app_version":@"1.0"};

[Countly.sharedInstance recordEvent:@"purchase" segmentation:dict count:2 sum:6.66];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">let dict : Dictionary&lt;String, String&gt; = ["country":"Germany", "app_version":"1.0"]

Countly.sharedInstance().recordEvent("purchase", segmentation:dict, count:2, sum:6.66)</code></pre></div>
</div><h2 id="h_01HBKC7Y4QN0WWREV78EHB74ZP">Timed Events</h2><p><span style="font-weight: 400;">In the examples below, we recorded a timed event called </span><strong>level24</strong><span style="font-weight: 400;"> to track how long it takes to complete:</span></p><ul><li data-list-item-id="e4de2bbed0879cdb7c28f11f232133321">
<strong>level24</strong> started</li></ul><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance startEvent:@"level24"];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().startEvent("level24")</code></pre></div>
</div><ul><li data-list-item-id="ee00ea094f2782d73bd351c009bc88839">
<strong>level24</strong> ended</li></ul><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance endEvent:@"level24"];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().endEvent("level24")</code></pre></div>
</div><p><span style="font-weight: 400;">Additionally, you can provide more information, such as the segmentation, count, and sum while ending an event.</span></p><ul><li data-list-item-id="e90bb4086213668c487f50e8ff90f1d1a">
<strong>level24</strong> ended <em>1</em> time with the total point of <strong>34578</strong>, from <strong>country</strong> : <strong>Germany</strong>, on <strong>app_version</strong> : <strong>1.0</strong>
</li></ul><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">NSDictionary* dict = @{@"country":@"Germany", @"app_version":@"1.0"};

[Countly.sharedInstance endEvent:@"level24" segmentation:dict count:1 sum:34578];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">let dict : Dictionary&lt;String, String&gt; = ["country":"Germany", "app_version":"1.0"]

Countly.sharedInstance().endEvent("level24", segmentation:dict, count:1, sum:34578)</code></pre></div>
</div><p><span style="font-weight: 400;">The duration of the event will be calculated automatically when the </span><code><span style="font-weight: 400;">endEvent</span></code><span style="font-weight: 400;"> method is called.</span></p><p>You can also cancel a started timed event using <code>cancelEvent</code> method:</p><div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div><div class="tabs">
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance cancelEvent:@"level24"];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().cancelEvent("level24")</code></pre></div>
</div><p><span style="font-weight: 400;">Or, if you are measuring the duration of an event yourself, you can record it directly as follows:</span></p><ul><li data-list-item-id="e59911bee48abcfffd31e29e1a8fd4418">
<strong>level24</strong> took 344 seconds to complete:</li></ul><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance recordEvent:@"level24" duration:344];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().recordEvent("level24", duration:344)</code></pre></div>
</div><p><span style="font-weight: 400;">Additionally, you can provide more information such as the segmentation, count, and sum.</span></p><ul><li data-list-item-id="ee582afabce7e5884b2cff1315abfecba">
<strong>level24</strong> took 344 seconds to complete <strong>2</strong> times with the total point of <strong>34578</strong>, from <strong>country</strong> : <strong>Germany</strong>, on <strong>app_version</strong> : <strong>1.0</strong>
</li></ul><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">NSDictionary* dict = @{@"country":@"Germany", @"app_version":@"1.0"};

[Countly.sharedInstance recordEvent:@"level24" segmentation:dict count:2 sum:34578 duration:344];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">let dict : Dictionary&lt;String, String&gt; = ["country":"Germany", "app_version":"1.0"]

Countly.sharedInstance().recordEvent("level24", segmentation:dict, count:2, sum:34578, duration:344)</code></pre></div>
</div><div class="callout callout--warning">
<p><strong>Event Names and Segmentation</strong></p>
<p>Event names must be non-zero length valid <code>NSString</code> and segmentation must be an <code>NSDictionary</code> which <strong>does not contain any custom objects</strong>, as it will be converted to JSON.</p>
</div><h1 id="h_01HBKC7Y4Q462TK2EA6SCM3FAW">Sessions</h1><h2 id="h_01HBKC7Y4Q1NP0HH2AJ7Z1ZK02">Automatic Session Tracking</h2><p><span style="font-weight: 400;">By default, the Countly iOS SDK tracks sessions automatically and sends the </span><code><span style="font-weight: 400;">begin_session</span></code><span style="font-weight: 400;">request upon initialization, the </span><code><span style="font-weight: 400;">end_session</span></code><span style="font-weight: 400;"> request when the app goes to the background, and the </span><code><span style="font-weight: 400;">begin_session</span></code><span style="font-weight: 400;"> request again when the app comes back to the foreground. In addition, the Countly iOS SDK automatically sends a periodical (60 sec by default) update session request while the app is in the foreground.</span></p><h2 id="h_01HBKC7Y4QHCBY22BC687GKJ5Z">Manual Sessions</h2><p><span style="font-weight: 400;">You can set the </span><code><span style="font-weight: 400;">manualSessionHandling</span></code><span style="font-weight: 400;"> flag on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object before starting Countly to handle sessions manually.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.manualSessionHandling = YES;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.manualSessionHandling = true</code></pre></div>
</div><p><span style="font-weight: 400;">If the </span><code><span style="font-weight: 400;">manualSessionHandling</span></code><span style="font-weight: 400;"> flag is set, the Countly iOS SDK does not send the previously mentioned requests automatically, meaning you will need to manually call the </span><code><span style="font-weight: 400;">beginSession</span></code><span style="font-weight: 400;">, </span><code><span style="font-weight: 400;">updateSession</span></code><span style="font-weight: 400;"> and </span><code><span style="font-weight: 400;">endSession</span></code><span style="font-weight: 400;"> methods after you start Countly, depending on your own definition of a session.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance beginSession];
[Countly.sharedInstance updateSession];
[Countly.sharedInstance endSession];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().beginSession()
Countly.sharedInstance().updateSession()
Countly.sharedInstance().endSession()</code></pre></div>
</div><h2 id="h_01HBKC7Y4QSYD4FC78W7VBK25D">Update Session Period</h2><p><span style="font-weight: 400;">You can specify the </span><code><span style="font-weight: 400;">updateSessionPeriod</span></code><span style="font-weight: 400;"> on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object before starting Countly. It is used for session updating and periodically sending queued events to the server. If the </span><code><span style="font-weight: 400;">updateSessionPeriod</span></code><span style="font-weight: 400;"> is not explicitly set, the default setting will be at </span><strong>60 seconds</strong><span style="font-weight: 400;"> for iOS, tvOS &amp; macOS, and </span><strong>20 seconds</strong><span style="font-weight: 400;"> for watchOS.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.updateSessionPeriod = 300;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.updateSessionPeriod = 300</code></pre></div>
</div><h1 id="h_01HBKC7Y4QKZKNJVF98PXNAXXH">View Tracking</h1><h2 id="h_01HBKC7Y4Q03Y7CQMWX5KM5RPW">Automatic Views</h2><p><span style="font-weight: 400;">For Countly Auto View Tracking, you will need to specify </span><code><span style="font-weight: 400;">CLYAutoViewTracking</span></code><span style="font-weight: 400;"> in </span><code><span style="font-weight: 400;">features</span></code> <span style="font-weight: 400;">array on the </span><code>CountlyConfig</code><span style="font-weight: 400;"> object before starting Countly.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.features = @[CLYAutoViewTracking];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.features = [CLYAutoViewTracking]</code></pre></div>
</div><p><span style="font-weight: 400;">After this step, the Countly iOS SDK will automatically track appeared and disappeared views. It simply intercepts the </span><code><span style="font-weight: 400;">viewDidAppear:</span></code><span style="font-weight: 400;"> method of the </span><code><span style="font-weight: 400;">UIViewController</span></code><span style="font-weight: 400;">class and reports which view is displayed with the view's name and duration. If the view controller's </span><code><span style="font-weight: 400;">title</span></code><span style="font-weight: 400;"> property is set, the reported view's name will be the value of the </span><code><span style="font-weight: 400;">title</span></code><span style="font-weight: 400;"> property. Otherwise, it will be the view controller's class name.</span></p><p><span style="font-weight: 400;">You can temporarily enable or disable Auto View Tracking using the </span><code><span style="font-weight: 400;">isAutoViewTrackingActive</span></code><span style="font-weight: 400;"> property.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">Countly.sharedInstance.isAutoViewTrackingActive = NO;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance.isAutoViewTrackingActive = false</code></pre></div>
</div><p><span style="font-weight: 400;">If the Auto View Tracking feature is not enabled upon initial configuration, enabling or disabling this property at a later time will have no effect. It will always be disabled.</span></p><h3 id="h_01HBKC7Y4QPPFWSQ34571EGEEP">Automatic View Exceptions</h3><h4 id="h_01HBKC7Y4QS2D95KDRM0983BGY">Default Exceptions for Automatic View Tracking</h4><p><span style="font-weight: 400;">Following system view controllers will be excluded by default from auto tracking, as they are not visible views but rather structural controllers:</span></p><pre class="wysiwyg-code-block"><code class="language-swift">UINavigationController
UIAlertController
UIPageViewController
UITabBarController
UIReferenceLibraryViewController
UISplitViewController
UIInputViewController
UISearchController
UISearchContainerViewController
UIApplicationRotationFollowingController
MFMailComposeInternalViewController
MFMailComposeInternalViewController
MFMailComposePlaceholderViewController
UIInputWindowController
_UIFallbackPresentationViewController
UIActivityViewController
UIActivityGroupViewController
_UIActivityGroupListViewController
_UIActivityViewControllerContentController
UIKeyboardCandidateRowViewController
UIKeyboardCandidateGridCollectionViewController
UIPrintMoreOptionsTableViewController
UIPrintPanelTableViewController
UIPrintPanelViewController
UIPrintPaperViewController
UIPrintPreviewViewController
UIPrintRangeViewController
UIDocumentMenuViewController
UIDocumentPickerViewController
UIDocumentPickerExtensionViewController
UIInterfaceActionGroupViewController
UISystemInputViewController
UIRecentsInputViewController
UICompatibilityInputViewController
UIInputViewAnimationControllerViewController
UISnapshotModalViewController
UIMultiColumnViewController
UIKeyCommandDiscoverabilityHUDViewController
</code></pre><h4 id="h_01HBKC7Y4QKH51FCKJQDTE8SRM">Custom Exceptions for Automatic View Tracking</h4><p><span style="font-weight: 400;">In addition to these default exceptions, you can manually add your own exception view controllers using the </span><code><span style="font-weight: 400;">addExceptionForAutoViewTracking:</span></code><span style="font-weight: 400;">method by passing the view controller class name or title:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance addExceptionForAutoViewTracking:NSStringFromClass(MyViewController.class)];
//or
[Countly.sharedInstance addExceptionForAutoViewTracking:@"MyViewControllerTitle"];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().addException(forAutoViewTracking:String.init(utf8String: object_getClassName(MyViewController.self))!)

//or

Countly.sharedInstance().addException(forAutoViewTracking:"MyViewControllerTitle")</code></pre></div>
</div><p><span style="font-weight: 400;">Added view controller class name or titles will be ignored by Auto View Tracking and their appearances and disappearances will not be reported. Adding an already added view controller class name or title a second time will have no effect.</span></p><p><span style="font-weight: 400;">Furthermore, you can manually remove added exception view controllers using the </span><code><span style="font-weight: 400;">removeExceptionForAutoViewTracking</span></code><span style="font-weight: 400;"> method by passing the view controller class name or title:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance removeExceptionForAutoViewTracking:NSStringFromClass(MyViewController.class)];
//or
[Countly.sharedInstance removeExceptionForAutoViewTracking:@"MyViewControllerTitle"];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().removeException(forAutoViewTracking:String.init(utf8String: object_getClassName(MyViewController.self))!)

//or

Countly.sharedInstance().removeException(forAutoViewTracking:"MyViewControllerTitle")</code></pre></div>
</div><p>Removing an already removed (or not yet added) view controller class name or title again will have no effect.</p><h4 id="h_01HBKC7Y4QTY4H81S7GP6078NG">Customizing Auto View Tracking View Names</h4><p>You can utilize <code>CountlyAutoViewTrackingName</code> protocol to customize view names used by Auto View Tracking.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">//Make your view controller to conform CountlyAutoViewTrackingName protocol. @interface MyViewController : UIViewController @end //and implement countlyAutoViewTrackingName method to return custom view name to be used by Auto View Tracking. - (NSString *)countlyAutoViewTrackingName { return @"This is overridden custom view name"; }</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">//Make your view controller to conform CountlyAutoViewTrackingName protocol. class MyViewController: UIViewController, CountlyAutoViewTrackingName //and implement countlyAutoViewTrackingName function to return custom view name to be used by Auto View Tracking. func countlyAutoViewTrackingName() -&gt; String { return "This is overridden custom view name" }</code></pre></div>
</div><h2 id="h_01HBKC7Y4QMBPXTBHDNG7A0JEV">Manual View Recording</h2><p><span style="font-weight: 400;">In addition to Auto View Tracking, you can manually record the appearance of a view using the </span><code><span style="font-weight: 400;">recordView:</span></code><span style="font-weight: 400;">method with the view's name:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance recordView:@"MyView"];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().recordView("MyView")</code></pre></div>
</div><p><span style="font-weight: 400;">When you record another view at a later time, the duration of the previous view will be calculated, and the view tracking event will be recorded automatically.</span></p><p><span style="font-weight: 400;">You can also specify the custom segmentation key-value pairs while recording views:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance recordView:@"MyView" segmentation:@{@"key": @"value"}];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().recordView("MyView", segmentation: ["key": "value"])</code></pre></div>
</div><h1 id="h_01HBKC7Y4QZV2Y68F3S5X1KQMR">Device ID Management</h1><h2 id="h_01HBKC7Y4QE33DT4S63871YYS6">Changing Device ID</h2><p><span style="font-weight: 400;">You can use the </span><code><span style="font-weight: 400;">setNewDeviceID:onServer</span></code><span style="font-weight: 400;"> method to change the device ID on runtime </span><strong>after you start Countly</strong><span style="font-weight: 400;">. You can either allow the device to be counted as a new device or merge existing data on the server.</span></p><p>If the<code>onServer</code> bool is set, <span style="font-weight: 400;">the old device ID on the server will be replaced with the new one, and data associated with the old device ID will be merged automatically.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance setNewDeviceID:@"new_device_id" onServer:YES];
//replace and merge on server</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().setNewDeviceID("new_device_id", onServer:true)
//replace and merge on server</code></pre></div>
</div><div class="callout callout--warning">
<p><strong>Consent Reset on Device ID Change</strong></p>
<p><span style="font-weight: 400;">If device ID is changed without merging (</span><code><span style="font-weight: 400;">onServer</span></code><span style="font-weight: 400;"> set to </span><code><span style="font-weight: 400;">NO</span></code><span style="font-weight: 400;">) and </span><code><span style="font-weight: 400;">requiresConsent</span></code><span style="font-weight: 400;"> flag was enabled, all previously given consents will be removed. This means that all features will cease to function until new consent has been given again for the new device ID.</span></p>
</div><p>Otherwise, if <code>onServer</code> bool is <strong>not</strong> set, <span style="font-weight: 400;">the device will be counted as a new device on the server.</span> And given all consents will be cancelled.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance setNewDeviceID:@"new_device_id" onServer:NO];
//no replace and merge on server, device will be counted as new</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().setNewDeviceID("new_device_id", onServer:false)
//no replace and merge on server, device will be counted as new</code></pre></div>
</div><p><strong>Note:</strong> To switch back to the default device ID, you can pass <code>CLYDefaultDeviceID</code>.</p><h2 id="h_01HBKC7Y4QYZVWPJ2056CYNQ9P">Temporary Device ID</h2><p>You can use temporary device ID mode for keeping all requests on hold until the real device ID is set later. It can be enabled by setting <code>deviceID</code> on initial configuration as<code>CLYTemporaryDeviceID</code>:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.deviceID = CLYTemporaryDeviceID;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.deviceID = CLYTemporaryDeviceID</code></pre></div>
</div><p>Or by passing as an argument for <code>deviceID</code> parameter on <code>setNewDeviceID:onServer</code>method any time:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance setNewDeviceID:CLYTemporaryDeviceID onServer:NO];
</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().setNewDeviceID(CLYTemporaryDeviceID, onServer:false)
</code></pre></div>
</div><p><strong>Note:</strong> When passing <code>CLYTemporaryDeviceID</code> for <code>deviceID</code> parameter, argument for <code>onServer</code>parameter does not matter.</p><p>As long as the device ID value is <code>CLYTemporaryDeviceID</code>, the SDK will be in temporary device ID mode and all requests will be on hold, but they will be persistently stored.</p><p>When in temporary device ID mode, method calls for presenting feedback widgets and updating remote config will be ignored.</p><p>Later, when the real device ID is set using <code>setNewDeviceID:onServer</code> method, all requests which have been kept on hold until that point will start with the real device ID:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance setNewDeviceID:@"real_device_id" onServer:NO];
</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().setNewDeviceID("real_device_id", onServer:false)</code></pre></div>
</div><p><strong>Note:</strong> When setting real device ID while the current device ID is <code>CLYTemporaryDeviceID</code>, argument for the <code>onServer</code> parameter does not matter.</p><div class="callout callout--warning">
<p><strong>Consent Reset on Temporary Device ID Mode</strong></p>
<p><span style="font-weight: 400;">If the SDK goes into Temporary Device ID mode and </span><code><span style="font-weight: 400;">requiresConsent</span></code><span style="font-weight: 400;"> flag was enabled, all previously given consents will be removed. Therefore after entering the Temporary Device ID mode, you should reestablish consent again.</span></p>
</div><h2 id="h_01HBKC7Y4QFJ8ECP025W5CRZR4">Retrieving Current Device ID</h2><p>You can use <code>deviceID</code>method to get current device ID:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance deviceID];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().deviceID()</code></pre></div>
</div><p>It can be used for handling data export and/or removal requests as part of your app's data privacy compliance.</p><p>You can use <code>deviceIDType</code> method which returns a <code>CLYDeviceIDType</code> to get current device ID type:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance deviceIDType];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().deviceIDType()</code></pre></div>
</div><p>Device ID type can be one of the following:<br><code>CLYDeviceIDTypeCustom</code> : Custom device ID set by app developer.<br><code>CLYDeviceIDTypeTemporary</code> : Temporary device ID.<br><code>CLYDeviceIDTypeIDFV</code> : Default device ID type used by the SDK on iOS and tvOS.<br><code>CLYDeviceIDTypeNSUUID</code> : Default device ID type used by the SDK on watchOS and macOS.</p><h2 id="h_01HBKC7Y4RF84MA2YA776M0RKX">Resetting Stored Device ID</h2><p><span style="font-weight: 400;">In order to handle device ID changes for logged-in and logged-out users, the device ID specified in the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object of the </span><code><span style="font-weight: 400;">deviceID</span></code><span style="font-weight: 400;"> property (or the default device ID, if not specified) will be persistently stored as well as the device ID passed to the </span><code><span style="font-weight: 400;">setNewDeviceID:onServer</span></code><span style="font-weight: 400;">method at any time upon the first app launch. By this point, until you delete and re-install the app, the Countly iOS SDK will continue to use the stored device ID and ignore the </span><code><span style="font-weight: 400;">deviceID</span></code><span style="font-weight: 400;"> property. So, if you set the </span><code><span style="font-weight: 400;">deviceID</span></code><span style="font-weight: 400;"> property to something different upon future app launches during development, it will have no effect. In this case, you can set the </span><code><span style="font-weight: 400;">resetStoredDeviceID</span></code><span style="font-weight: 400;"> flag on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object in order to reset the stored device ID. This will reset the initially stored device ID and the Countly iOS SDK will work as if it is the first app launch.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.resetStoredDeviceID = YES;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.resetStoredDeviceID = true</code></pre></div>
</div><p><span style="font-weight: 400;">After you start Countly once with the </span><code><span style="font-weight: 400;">resetStoredDeviceID</span></code><span style="font-weight: 400;"> flag while developing, you can remove that line. The </span><code><span style="font-weight: 400;">resetStoredDeviceID</span></code><span style="font-weight: 400;"> flag is not meant for production. It is only for debugging purposes while performing development and not being able to delete and re-install the app.</span></p><h1 id="h_01HBKC7Y4RFVHFEVCGEX3Z8CSE">Push Notifications</h1><h2 id="h_01HBKC7Y4RFTZD6HQ4RA22S228">Setting up APNs Authentication</h2><p><span style="font-weight: 400;"><strong>First, you will need to acquire Push Notification credentials from Apple using one of the following methods:</strong></span></p><p><strong>A)</strong> APNs Auth Key (preferred)<br><strong>B)</strong> Universal (Sandbox + Production) Certificate</p><h3 id="h_01HBKC7Y4RZK0T9PC7MJ2NBZAK">A) Getting an APNs Auth Key</h3><p><span style="font-weight: 400;">APNs Auth Key is the preferred authentication method on APNs for a number of reasons, including less issues faced during configuration and the fact that it can reuse the same connection with multiple apps.</span></p><p><span style="font-weight: 400;">First go to the </span><a href="https://developer.apple.com/account/ios/authkey/create"><span style="font-weight: 400;">Create a New Key</span></a><span style="font-weight: 400;"> section on the Apple Developer website to get an APNs Auth Key.</span></p><div class="img-container"><img src="https://count.ly/images/guide/1df7566-af33314-Screenshot_2017-09-20_14.38.56.png"></div><p>Check the <code>APNs</code> option and create your key.</p><p><span style="font-weight: 400;">Then download your key and store it in a safe place, you won't be able to download it again.</span><br><span style="font-weight: 400;">You'll also need some identifiers to upload a key file to Countly:</span></p><ul>
<li data-list-item-id="e029e556b73996a034cc9f343a2c674c5">
<code>Key ID</code> (filled automatically if you kept the original Auth Key filename, otherwise visible on the key details panel)</li>
<li data-list-item-id="e01156a6b59f7ad6095b68bee3a61f1d6">
<code>Team ID</code> (see <a href="https://developer.apple.com/account/#/membership/">Membership</a> section)</li>
<li data-list-item-id="e66d21b64b3c5fd317e2265e4f4067cbe">
<code>Bundle ID</code> (see <a href="https://developer.apple.com/account/ios/identifier/bundle">App IDs</a> section)</li>
</ul><h3 id="h_01HBKC7Y4RB4BMXERWC0E0GD4E">B) Getting APNs Universal (Sandbox + Production) Certificate</h3><p><span style="font-weight: 400;">Please go to the </span><strong>Certificates</strong><span style="font-weight: 400;"> section on the </span><a href="https://developer.apple.com/account/ios/certificate/"><strong>Certificates, Identifiers &amp; Profiles</strong></a><span style="font-weight: 400;"> page on the Apple Developer website. Click the plus sign and select the </span><strong>Apple Push Notification service SSL (Sandbox &amp; Production)</strong><span style="font-weight: 400;"> type. Follow the instructions. Once you are done, download it and double click to add it to your Keychain.</span></p><div class="img-container"><img src="https://count.ly/images/guide/2248a72-1009cff-push_addcert.png"></div><p><span style="font-weight: 400;">Next, you'll need to export your push certificate into </span><strong>p12</strong><span style="font-weight: 400;"> format. Please open the </span><strong>Keychain Access</strong><span style="font-weight: 400;"> app, select the </span><strong>login</strong><span style="font-weight: 400;"> keychain, and the </span><strong>My Certificates</strong><span style="font-weight: 400;"> category. Search for your app ID and find the certificate starting with the </span><strong>Apple Push Services</strong><span style="font-weight: 400;">. Select both the certificate and its private key as shown in the screenshot below. Right click and choose </span><strong>Export 2 items...</strong><span style="font-weight: 400;"> and save it. You're free to name the p12 file as you wish and to set up a passphrase or leave it empty.</span></p><div class="img-container"><img src="https://count.ly/images/guide/94d763b-push_p12.png"></div><p><span style="font-weight: 400;">Once you’ve downloaded </span><strong>your Auth Key</strong><span style="font-weight: 400;"> or exported </span><strong>your certificate</strong><span style="font-weight: 400;">, you will need to upload it to your Countly Server. Please go to </span><code><span style="font-weight: 400;">Management</span></code><span style="font-weight: 400;"> &gt; </span><code><span style="font-weight: 400;">Applications</span></code><span style="font-weight: 400;"> &gt; </span><code><span style="font-weight: 400;">Your App</span></code><span style="font-weight: 400;">.</span><span style="font-weight: 400;"> Scroll down to <strong>App settings</strong> </span><span style="font-weight: 400;">and upload your Auth Key or exported certificate under the <strong>iOS settings</strong></span><span style="font-weight: 400;"> section.</span></p><div class="img-container"><img src="https://support.countly.com/hc/article_attachments/23535575374745" alt="001.png"></div><p><span style="font-weight: 400;">After filling all the required fields, click the </span><span style="font-weight: 400;"><strong>Save changes </strong></span><span style="font-weight: 400;">button. Countly will check the validity of the credentials by initiating a test connection to the APNs.</span></p><h2 id="h_01HBKC7Y4RZ4V385VA6EPA9NYB">Configuring iOS app</h2><p><span style="font-weight: 400;">Using Countly Push Notifications on iOS apps is pretty straightforward. First, integrate the Countly iOS SDK as usual, if you still have yet to do so.</span></p><p><span style="font-weight: 400;">Then, under the </span><strong>Capabilities</strong><span style="font-weight: 400;"> section of Xcode, enable </span><strong>Push Notifications</strong><span style="font-weight: 400;"> and the </span><strong>Remote notifications Background Mode</strong><span style="font-weight: 400;"> for your target, as shown in the screenshot below:</span></p><div class="img-container"><img src="https://count.ly/images/guide/0359527-push_xcode.png"></div><p><span style="font-weight: 400;">Now, start Countly in the </span><code><span style="font-weight: 400;">application:didFinishLaunchingWithOptions:</span></code><span style="font-weight: 400;">method of your app with the following configuration. Do not forget to specify </span><code><span style="font-weight: 400;">CLYPushNotifications</span></code><span style="font-weight: 400;"> in the </span><code><span style="font-weight: 400;">features</span></code><span style="font-weight: 400;">array on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;">object. Then you'll need to ask for user's permission for push notifications using the Countly </span><code><span style="font-weight: 400;">askForNotificationPermission</span></code><span style="font-weight: 400;"> method at any point in the app. The Countly iOS SDK will automatically handle the rest. No need to call any other method for registering when a device token is generated, or a push notification is received.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">#import "Countly.h"

- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary *)launchOptions
{
    //Start Countly with CLYPushNotifications feature as follows
    CountlyConfig* config = CountlyConfig.new;
    config.appKey = @"YOUR_APP_KEY";
    config.host = @"https://YOUR_COUNTLY_SERVER";
    config.features = @[CLYPushNotifications];
//  config.pushTestMode = CLYPushTestModeDevelopment;
    [Countly.sharedInstance startWithConfig:config];


    //Ask for user's permission for Push Notifications (not necessarily here)
    //You can do this later at any point in the app after starting Countly
    [Countly.sharedInstance askForNotificationPermission];

    // your code

    return YES;
}</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplicationLaunchOptionsKey: Any]?) -&gt; Bool
{
    //Start Countly with CLYPushNotifications feature as follows
    let config: CountlyConfig = CountlyConfig()
    config.appKey = "YOUR_APP_KEY"
    config.host = "https://YOUR_COUNTLY_SERVER"
    config.features = [CLYPushNotifications]
//  config.pushTestMode = CLYPushTestModeDevelopment
    Countly.sharedInstance().start(with: config)

    //Ask for user's permission for Push Notifications (not necessarily here)
    //You can do this later at any point in the app after starting Countly
    Countly.sharedInstance().askForNotificationPermission()

    // your code

    return true
}</code></pre></div>
</div><p><strong>Note:</strong><span style="font-weight: 400;"> Ensure you code-sign your application using the </span><strong>explicit Provisioning Profile</strong><span style="font-weight: 400;"> specific to your </span><strong>app's bundleID</strong><span style="font-weight: 400;"> with an </span><span style="font-weight: 400;">aps-environment</span><span style="font-weight: 400;"> key in it. You can get it from the </span><a href="https://developer.apple.com/account/ios/profile/landing"><strong>iOS Provisioning Profiles</strong></a><span style="font-weight: 400;"> section of the Apple Developer website. Be advised, wildcard (*) profiles or profiles </span><code><span style="font-weight: 400;">aps-environment</span></code><span style="font-weight: 400;"> key do not work with APNs, and the device can not receive a push token.</span></p><p><strong>Note: </strong>Please make sure you <strong>do not set</strong> <code>UNUserNotificationCenter.currentNotificationCenter</code>'s delegate manually, as Countly iOS SDK will be acting as the delegate.</p><p><strong>Note:</strong> <span style="font-weight: 400;">To see how to send push notifications using the Countly Server, please check our</span> <a href="https://resources.count.ly/docs/countly-push-guide">Push Notifications documentation</a>.</p><h2 id="h_01HBKC7Y4RQVR6JXZ9CHWAM38Y">Deep links</h2><p><span style="font-weight: 400;">When you send a push notification with custom actions buttons, you can redirect users to any custom page or view in your app by specifying deep links as custom actions button URLs. To do so, you will first need to create a URL scheme (e.g. : </span><code><span style="font-weight: 400;">myapp://</span></code><span style="font-weight: 400;">) in your project.</span></p><p><span style="font-weight: 400;">To do so, select your app target in Xcode and open the </span><code><span style="font-weight: 400;">Info</span></code><span style="font-weight: 400;"> tab. Then, open the </span><code><span style="font-weight: 400;">URL Types</span></code><span style="font-weight: 400;"> section by clicking the horizontal arrow, and click the plus </span><code><span style="font-weight: 400;">+</span></code><span style="font-weight: 400;"> sign there.</span></p><div class="img-container"><img src="https://count.ly/images/guide/cbf1169-ss_url_types.png"></div><p><span style="font-weight: 400;">Enter an identifier (preferably in reverse domain format) into the </span><code><span style="font-weight: 400;">Identifier</span></code><span style="font-weight: 400;"> field and enter your app's URL scheme (without </span><code><span style="font-weight: 400;">://</span></code><span style="font-weight: 400;">part) into the </span><code><span style="font-weight: 400;">URL Schemes</span></code><span style="font-weight: 400;"> field. Optionally, you can set an </span><code><span style="font-weight: 400;">Icon</span></code><span style="font-weight: 400;">. You can leave the </span><code><span style="font-weight: 400;">Role</span></code><span style="font-weight: 400;"> field as whatever its default value is. When you are done, you can confirm that your new URL scheme has been added to your app's </span><code><span style="font-weight: 400;">Info.plist</span></code><span style="font-weight: 400;"> file. It should look like this:</span></p><div class="img-container"><img src="https://count.ly/images/guide/273fd0d-ss2.png"></div><p><span style="font-weight: 400;">After setting up the URL scheme, you should add the </span><code><span style="font-weight: 400;">application:openURL:options:</span></code><span style="font-weight: 400;"> method to your app delegate:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">- (BOOL)application:(UIApplication *)app openURL:(NSURL *)url options:(NSDictionary&lt;UIApplicationOpenURLOptionsKey, id&gt; *)options
{
    //handle URL here to navigate to custom views

    return YES;
}</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">func application(_ app: UIApplication, open url: URL, options: [UIApplicationOpenURLOptionsKey : Any] = [:]) -&gt; Bool
{
    //handle URL here to navigate to custom views

    return true
}</code></pre></div>
</div><p><span style="font-weight: 400;">If your app's deployment target is lower than iOS9, you should add the </span><code><span style="font-weight: 400;">application:openURL:sourceApplication:annotation:</span></code><span style="font-weight: 400;"> method instead:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">- (BOOL)application:(UIApplication *)application openURL:(NSURL *)url sourceApplication:(nullable NSString *)sourceApplication annotation:(id)annotation
{
    //handle URL here to navigate to custom views

    return YES;
}</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">func application(_ application: UIApplication, open url: URL, sourceApplication: String?, annotation: Any) -&gt; Bool
{
    //handle URL here to navigate to custom views

    return true
}</code></pre></div>
</div><p><span style="font-weight: 400;">Then in this method, you can check the passed </span><code><span style="font-weight: 400;">url</span></code><span style="font-weight: 400;"> for custom view navigation using the</span><code><span style="font-weight: 400;">scheme</span></code><span style="font-weight: 400;"> and </span><code><span style="font-weight: 400;">host</span></code><span style="font-weight: 400;"> properties. For example, if you set the custom action button URLs as </span><code><span style="font-weight: 400;">countly://productA</span></code><span style="font-weight: 400;"> and </span><code><span style="font-weight: 400;">countly://productB</span></code><span style="font-weight: 400;">, you can use something similar to this snippet:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">if ([url.scheme isEqualToString: @"countly"])
{
    if ([url.host isEqualToString: @"productA"])
    {
        // present view controller for Product A;
    }
    else if ([url.host isEqualToString: @"productB"])
    {
        // present view controller for Product B;
    }

   // or you can use host property directly
}</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">if (url.scheme == "countly")
{
    if (url.host == "productA")
    {
        // present view controller for Product A;
    }
    else if (url.host == "productB")
    {
        // present view controller for Product B;
    }

    // or you can use host property directly
}</code></pre></div>
</div><p><span style="font-weight: 400;">When users tap on the custom action buttons, the Countly iOS SDK will open the specified URLs with your app's scheme. Following this, the related method you added to your app's delegate will be called.</span></p><h2 id="h_01HBKC7Y4R7RMQ87YJ1CSY95GG">Rich Media</h2><p><span style="font-weight: 400;">Rich push notifications allow you to send image, video, or audio attachments as well as customized action buttons on iOS10+. You will need to set up the Notification Service Extension to use it.</span></p><p>While the main project file is selected, please click the <code>Editor &gt; Add Target...</code> menu in Xcode, and add a <code>Notification Service Extension</code> target.</p><div class="img-container"><img src="https://count.ly/images/guide/f62249f-screen-1.png"></div><p><span style="font-weight: 400;">Use the </span><code><span style="font-weight: 400;">Product Name</span></code><span style="font-weight: 400;"> field of the Notification Service Extension target as you wish (for example: CountlyNSE) and ensure the </span><code><span style="font-weight: 400;">Team</span></code><span style="font-weight: 400;"> is also selected.</span></p><p><strong>Note:</strong> <span style="font-weight: 400;">If Xcode asks a question about activating the scheme for a newly added Notification Service Extension target, you can select</span> <code>Cancel</code>.</p><div class="img-container"><img src="https://count.ly/images/guide/17d2fec-screen-2.png"></div><p>Under the <code>Build Phases</code> &gt; <code>Compile Sources</code> <span style="font-weight: 400;">section of a newly added extension target, click the</span><code style="font-size: 15px;">+</code> sign.</p><div class="img-container"><img src="https://count.ly/images/guide/1255590-screen-3_arrow.png"></div><p>Select <code>CountlyNotificationService.m</code> from the list.</p><p><strong>Note:</strong> <span style="font-weight: 400;">If you cannot see the </span><code><span style="font-weight: 400;">CountlyNotificationService.m</span></code><span style="font-weight: 400;"> file because you are using CocoaPods or Carthage for integration, please locate it yourself (probably under the </span><code><span style="font-weight: 400;">Pods</span></code><span style="font-weight: 400;"> folder) and add it to your project manually.</span></p><div class="img-container"><img src="https://count.ly/images/guide/2def469-screen_4.png"></div><p>Then find the <code>NotificationService.m</code> file (<code>NotificationService.swift</code> in Swift projects) <span style="font-weight: 400;">in the extension target. It is a default template file added automatically by Xcode. Import </span><code><span style="font-weight: 400;">CountlyNotificationService.h</span></code><span style="font-weight: 400;"> inside this file.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">#import "CountlyNotificationService.h"</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">// No need to import files for Swift projects</code></pre></div>
</div><p><span style="font-weight: 400;">Then add the following line at the end of the </span><code>didReceiveNotificationRequest:withContentHandler:</code> method as shown below:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">- (void)didReceiveNotificationRequest:(UNNotificationRequest *)request withContentHandler:(void (^)(UNNotificationContent * _Nonnull))contentHandler
{
    self.contentHandler = contentHandler;
    self.bestAttemptContent = [request.content mutableCopy];

    //delete existing template code, and add this line
    [CountlyNotificationService didReceiveNotificationRequest:request withContentHandler:contentHandler];
}
</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">override func didReceive(_ request: UNNotificationRequest, withContentHandler contentHandler: @escaping (UNNotificationContent) -&gt; Void)
{
    self.contentHandler = contentHandler
    bestAttemptContent = (request.content.mutableCopy() as? UNMutableNotificationContent)

    //delete existing template code, and add this line
    CountlyNotificationService.didReceive(request, withContentHandler: contentHandler);
}</code></pre></div>
</div><p><strong>Note:</strong> <span style="font-weight: 400;">Please ensure you also configure the </span><code><span style="font-weight: 400;">App Transport Security</span></code><span style="font-weight: 400;"> setting in the extension's </span><code><span style="font-weight: 400;">Info.plist</span></code><span style="font-weight: 400;"> file just as with the main application. Otherwise, media attachments from non-https sources cannot be loaded.</span></p><p><strong>Note:</strong> <span style="font-weight: 400;">Please ensure you check that the </span><code><span style="font-weight: 400;">Deployment Target</span></code><span style="font-weight: 400;"> version of the extension target is </span><code><span style="font-weight: 400;">10</span></code><span style="font-weight: 400;">, not 10.3 (or whatever minor version Xcode set automatically). Otherwise, users running iOS versions lower than the </span><code><span style="font-weight: 400;">Deployment Target</span></code><span style="font-weight: 400;"> value will not be able to get rich push notifications.</span></p><h2 id="h_01HBKC7Y4RJRNTQ5BWJ25AEAAZ">Provisional Permission for Push Notifications (iOS 12+ only)</h2><p><span style="font-weight: 400;">iOS12 has a new feature called Provisional Permission for push notifications, and it is granted by default for all users. Without showing the notification permission dialog and without requiring users to accept anything, it allows you to send notifications to the users.</span></p><p><span style="font-weight: 400;">However, these notifications vary slightly, they do not actually notify the users. There are no alerts, no banners, no sounds, no badges. Nothing informing the users at the moment of notification delivery. Instead, these notifications go directly to the Notification Center and they silently pile up in the list. Only when the user goes to the Notification Center and checks the list does he/she become aware of them.</span></p><p>To utilize Provisional Permission for push notifications (while requesting for notification permission types), you pass a new type, called <code>UNAuthorizationOptionProvisional</code>.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">UNAuthorizationOptions authorizationOptions = UNAuthorizationOptionProvisional;

[Countly.sharedInstance askForNotificationPermissionWithOptions:authorizationOptions completionHandler:^(BOOL granted, NSError *error)
{
    NSLog(@"granted: %d", granted);
    NSLog(@"error: %@", error);
}];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">let authorizationOptions : UNAuthorizationOptions = [.provisional]

Countly.sharedInstance().askForNotificationPermission(options: authorizationOptions, completionHandler:
{ (granted : Bool, error : Error?) in
    print("granted: \(granted)")
    print("error: \(error)")
})</code></pre></div>
</div><p><span style="font-weight: 400;">If this is the only notification permission type for which you ask, there will be no permission dialog and it will be granted by default. Then, later on, the Notification Center users can swipe on these provisional notifications and cancel the provisional permission anytime they please. The notification permission level then changes to the </span><code><span style="font-weight: 400;">UNAuthorizationStatusDenied</span></code><span style="font-weight: 400;"> from the </span><code><span style="font-weight: 400;">UNAuthorizationStatusProvisional</span></code><span style="font-weight: 400;"> state. This functions is a kind of opt-out.</span></p><h2 id="h_01HBKC7Y4RPB8FV54K1Y35VS22">How Push Notifications Work in Countly</h2><p><span style="font-weight: 400;">When a push notification is received, the Countly iOS SDK handles everything automatically.</span></p><p><span style="font-weight: 400;">First, it checks if the notification payload has the Countly specific dictionary (</span><code><span style="font-weight: 400;">c</span></code><span style="font-weight: 400;"> key) and the notification ID inside it (</span><code><span style="font-weight: 400;">i</span></code><span style="font-weight: 400;">key). If the Countly specific dictionary is present, it processes the notification. Otherwise, it does nothing. In both cases, the Countly iOS SDK forwards the notification to the default application delegate implementation for manual handling.</span></p><p><span style="font-weight: 400;">The processing of the notification payload depends on the iOS version, the application’s status (background or foreground) at the time of notification reception, and the notification payload's content.</span></p><p><span style="font-weight: 400;">If there is a media attachment or custom action buttons, the Notification Service Extension handles everything automatically. Users can view these notifications via their device’s 3D Touch or by swiping up on older devices.</span></p><p><span style="font-weight: 400;">When the app is not in the foreground, it waits for the user's interaction (e.g. tapping the actual notification or one of the custom action buttons). After the user's interaction, it automatically records a specific event indicating that that user has opened the push notification. If the user tapped one of the custom action buttons, it also records another specific event with button index segmentation and redirects them to the specified URL for that action.</span></p><p>When the app is in foreground, it uses <code>UNNotificationPresentationOptionAlert</code> mode on iOS10+ to present a default notification banner and it uses the system <code>UIAlertController</code> on older iOS versions and <span style="font-weight: 400;">directly records push-opened events.</span></p><p><span style="font-weight: 400;">You can view the detailed flow in this chart (download the chart for a larger view):</span></p><div class="img-container"><img src="https://count.ly/images/guide/0176050-diagram-3.png"></div><h2 id="h_01HBKC7Y4R801F1TA360XRC45T">Advanced Setup</h2><h3 id="h_01HBKC7Y4RQ72E0PTWQYE85KFM">Test Mode</h3><p>For Development builds (where the project is code signed with an iOS Development Provisioning Profile), you should set <code class="objectivec">pushTestMode</code>as <code class="objectivec">CLYPushTestModeDevelopment</code>on <code>CountlyConfig</code> object.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.pushTestMode = CLYPushTestModeDevelopment;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.pushTestMode = CLYPushTestModeDevelopment</code></pre></div>
</div><p>For TestFlight or AdHoc Distribution builds (where the project is code signed with an iOS Distribution Provisioning Profile), you should set <code class="objectivec">pushTestMode</code>as <code class="objectivec">CLYPushTestModeTestFlightOrAdHoc</code>on <code>CountlyConfig</code> object.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.pushTestMode = CLYPushTestModeTestFlightOrAdHoc;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.pushTestMode = CLYPushTestModeTestFlightOrAdHoc</code></pre></div>
</div><p>So, you can send test push notifications to test devices on Countly Server Create Message screen.</p><p><strong>Note:</strong> For App Store production builds, no need to set <code class="objectivec">pushTestMode</code>on <code>CountlyConfig</code> object at all.</p><h3 id="h_01HBKC7Y4RCH9BXSGBQN12Z6XB">Disabling Alerts Shown by Notifications</h3><p><span style="font-weight: 400;">To disable messages from automatically being shown by the </span><code><span style="font-weight: 400;">CLYPushNotifications</span></code><span style="font-weight: 400;"> feature while the app is in the foreground, you can set the </span><code><span style="font-weight: 400;">doNotShowAlertForNotifications</span></code><span style="font-weight: 400;"> flag on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object. If set, no message will be displayed by using the default system UI in the app, but push-open events will be recorded automatically.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.doNotShowAlertForNotifications = YES;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.doNotShowAlertForNotifications = true</code></pre></div>
</div><h3 id="h_01HBKC7Y4RSBHGE668GTSKENZM">Manually Handling Notifications</h3><p><span style="font-weight: 400;">If you would like to do additional custom work when a push notification is received, all you need to do is implement the default push-related methods in your application delegate (e.g. </span><code><span style="font-weight: 400;">AppDelegate.m</span></code><span style="font-weight: 400;">). After finishing its internal work, the Countly iOS SDK will push forward the related method calls to the default implementations on the application delegate.</span></p><p><span style="font-weight: 400;">Please ensure you </span><strong>do not set </strong><span style="font-weight: 400;">the</span><code><span style="font-weight: 400;">UNUserNotificationCenter.currentNotificationCenter</span></code><span style="font-weight: 400;">'s delegate manually, as the Countly iOS SDK will be acting as the delegate. All you need to do is directly add the</span><code><span style="font-weight: 400;">UNUserNotificationCenterDelegate</span></code><span style="font-weight: 400;"> methods to your application delegate class.</span></p><p><span style="font-weight: 400;">Inside the push notification </span><code><span style="font-weight: 400;">userInfo</span></code><span style="font-weight: 400;">dictionary you can find all the necessary information under the Countly Payload dictionary specified by the </span><code><span style="font-weight: 400;">c</span></code><span style="font-weight: 400;"> (</span><code><span style="font-weight: 400;">kCountlyPNKeyCountlyPayload</span></code><span style="font-weight: 400;">)</span><span style="font-weight: 400;"> key. The array of the custom action buttons is specified by the</span><code><span style="font-weight: 400;">b</span></code><span style="font-weight: 400;"> (</span><code><span style="font-weight: 400;">kCountlyPNKeyButtons</span></code><span style="font-weight: 400;">) key here, and each custom action button's title and action URL is specified by the</span><code><span style="font-weight: 400;">t</span></code><span style="font-weight: 400;"> (</span><code><span style="font-weight: 400;">kCountlyPNKeyActionButtonTitle</span></code><span style="font-weight: 400;">) and </span><code><span style="font-weight: 400;">l</span></code><span style="font-weight: 400;"> (</span><code><span style="font-weight: 400;">kCountlyPNKeyActionButtonURL</span></code><span style="font-weight: 400;">)</span><span style="font-weight: 400;"> keys, respectively. Here is an example of the Countly Push Notification Payload:</span></p><pre class="wysiwyg-code-block"><code class="language-swift json">{
  "aps":
  {
    "alert": "this is notification text",
    //or     {"title": "title string", "body": "message string"}, //if title is set separately
        "sound": "sound_name", //if sound is set
        "badge": 123, //if badge is set
        "content-available": 1, //if data only flag is set
        "mutable-content": 1, //if buttons or media attachment is set
  },

  "c":
  {
    "i": "100001", //notification ID
    "l": "https://example.com/defaultlink", //if default link is set
        "a": "https://rich.media.url.jpg", //if media attachment is  set
    "b": //if buttons is set
    [
      {
        "t": "Custom Action Button Title 1", //button title
        "l": "https://example.com/test1", //button link
      },
      {
        "t": "Custom Action Button Title 2",
        "l": "https://example.com/test2",
      },
    ],
  },

  //any other custom data if set
}</code></pre><p><span style="font-weight: 400;">You can create your own custom UI to display notification messages and custom action buttons according to your needs, along with URLs to redirect users when action is taken. Once users take action by clicking your custom buttons, you will need to manually report this event using this method:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">NSDictionary* userInfo;     // notification dictionary
NSInteger buttonIndex = 1;  // clicked button index
                            // 1 for first action button
                            // 2 for second action button
                            // 0 for default action
[Countly.sharedInstance recordActionForNotification:userInfo clickedButtonIndex:buttonIndex];
</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">let userInfo : Dictionary&lt;String, AnyObject&gt; = Dictionary() // notification dictionary
let buttonIndex : Int = 1  // clicked button index
                           // 1 for first action button
                           // 2 for second action button
                           // 0 for default action

Countly.sharedInstance().recordAction(forNotification:userInfo, clickedButtonIndex:buttonIndex)</code></pre></div>
</div><h3 id="h_01HBKC7Y4R0C991MRYZ7WWRXYH">Always Sending Push Tokens</h3><p><span style="font-weight: 400;">Thanks to iOS’ Remote Notification Background Mode, silent push notifications can be sent to users who have not given notification permission. However, the Countly iOS SDK does not send push tokens to the server by default from users who have not given permission for notifications. You can change this by setting the </span><code><span style="font-weight: 400;">sendPushTokenAlways</span></code><span style="font-weight: 400;"> flag on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object. If set, push tokens from all users, regardless of their notification permission status, will be sent to the Countly Server and these users will be listed as possible recipients on the </span><strong>Create Message</strong><span style="font-weight: 400;"> screen of the Countly Dashboard. Be advised; these users can not be notified by an alert, sound, or badge. This is useful only for sending data via silent notifications.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.sendPushTokenAlways = YES;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.sendPushTokenAlways = true</code></pre></div>
</div><h3 id="h_01HBKC7Y4R1HHA4SFBFNJ1JEAM">Notification Permission with Preferred Types and Callback</h3><p><span style="font-weight: 400;">As asking for users’ permission for push notifications differ by iOS versions, the Countly iOS SDK has a one-liner convenience method, </span><code><span style="font-weight: 400;">askForNotificationPermission</span></code><span style="font-weight: 400;">,</span><span style="font-weight: 400;"> which does this for both iOS10 and older versions. It simply asks for a user's permission for all available notification types. However, if you need to specify which notification types your app will use (alert, badge, sound) or if you need a callback to see a user's response to the permission dialog, you can use the</span><code>askForNotificationPermissionWithOptions:completionHandler:</code> method.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">UNAuthorizationOptions authorizationOptions = UNAuthorizationOptionBadge | UNAuthorizationOptionSound | UNAuthorizationOptionAlert;

[Countly.sharedInstance askForNotificationPermissionWithOptions:authorizationOptions completionHandler:^(BOOL granted, NSError *error)
{
    NSLog(@"granted: %d", granted);
    NSLog(@"error: %@", error);
}];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">let authorizationOptions : UNAuthorizationOptions = [.badge, .alert, .sound]

Countly.sharedInstance().askForNotificationPermission(options: authorizationOptions, completionHandler:
{ (granted : Bool, error : Error?) in
    print("granted: \(granted)")
    print("error: \(error)")
})</code></pre></div>
</div><h3 id="h_01HBKC7Y4RCEAEN2RERP2J2E5K">Custom Alert Sounds</h3><p>The playing of notification sounds is handled by iOS, so all limitations would also be dictated by it. At the time of writing, audio data formats supported by iOS are: Linear PCM, MA4 (IMA/ADPCM), µLaw, aLaw. And that data needs to be packaged in aiff, wav, or caf file formats.</p><p>More information can be found <a href="https://developer.apple.com/library/archive/documentation/NetworkingInternet/Conceptual/RemoteNotificationsPG/SupportingNotificationsinYourApp.html#//apple_ref/doc/uid/TP40008194-CH4-SW1" target="_self">here</a> under "Preparing Custom Alert Sounds" section.</p><p>You have to add that audio file to your application target. If you have added an audio file called "exampleSound.wav" to your project, when sending a push notification, you should enter "exampleSound.wav" inside the "Send sound" field on Countly Server push notifications dashboard.</p><h3 id="h_01HBKC7Y4RZ619ZREQW5YDS2R8">macOS launchNotification</h3><p><code>launchNotification</code> property on initial configuration needs to be set in <code>applicationDidFinishLaunching:</code> method of macOS apps that use <code>CLYPushNotifications</code> feature, in order to handle app launches by push notification click.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.launchNotification = notification;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.launchNotification = notification</code></pre></div>
</div><h1 id="h_01HBKC7Y4R734M0F5VSW1H2AHF">User Location</h1><div class="callout callout--info">
<p><strong>Enterprise Edition Feature</strong></p>
<p>This feature is only available with an <a href="https://count.ly/enterprise-edition">Enterprise Edition</a> subscription.</p>
</div><h2 id="h_01HBKC7Y4RMNQN6WTJXDGZ48PA">Setting Location</h2><p><span style="font-weight: 400;">Countly allows you to send GeoLocation-based push notifications to your users. By default, the Countly Server uses the GeoIP database to deduce a user's location. However, if your app has a better mean of detecting location, you can send this information to the Countly Server by using the initial configuration properties or relevant methods.</span></p><p><span style="font-weight: 400;">Initial configuration properties can be set on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object to be sent upon SDK initialization. These include:</span></p><ul>
<li data-list-item-id="e0dadefdbd810a946450f5bea1801fe84">
<code>location</code>: a CLLocationCoordinate2D struct specifying latitude and longitude</li>
<li data-list-item-id="e2df04db4df2f5a1eee551cbf96181387">
<code>ISOCountryCode</code> an NSString in ISO 3166-1 alpha-2 format country code</li>
<li data-list-item-id="e726b1cef114baaca76b4033ad0c6c363">
<code>city</code> an NSString specifying city name</li>
<li data-list-item-id="ea3bdb11778926bee030ccf9c296b1f31">
<code>IP</code> an NSString specifying an IP address in IPv4 or IPv6 format</li>
</ul><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.location = (CLLocationCoordinate2D){35.6895,139.6917};

config.city = @"Tokyo";

config.ISOCountryCode = @"JP";

config.IP = @"255.255.255.255"</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.location = CLLocationCoordinate2D(latitude:35.6895, longitude: 139.6917)

config.city = "Tokyo"

config.ISOCountryCode = "JP"

config.IP = "255.255.255.255"</code></pre></div>
</div><p><span style="font-weight: 400;">GeoLocation info recording methods can also be called at any time after the Countly iOS SDK has started. Values recorded using these methods will override the values specified upon initial configuration.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance recordLocation:(CLLocationCoordinate2D){35.6895,139.6917}];

[Countly.sharedInstance recordCity:@"Tokyo" andISOCountryCode:@"JP"];

[Countly.sharedInstance recordIP:@"255.255.255.255"];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().recordLocation(CLLocationCoordinate2D(latitude:33.6895, longitude:139.6917))

Countly.sharedInstance().recordCity("Tokyo", andISOCountryCode:"JP")

Countly.sharedInstance().recordIP("255.255.255.255")</code></pre></div>
</div><p><span style="font-weight: 400;">Preferably you should use either location coordinate or city and country code pair.</span></p><h2 id="h_01HBKC7Y4S4JQXZBA1SPRC0S84">Disabling Location</h2><p>GeoLocation info can also be disabled:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance disableLocationInfo];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().disableLocationInfo;</code></pre></div>
</div><p>Once disabled, you can re-enable GeoLocation info by calling the <code>recordLocation:</code> or <code>recordCity:andISOCountryCode:</code> or <code>recordIP:</code> method.</p><h1 id="h_01HBKC7Y4S21761Z2KAAK7HVWP">Remote Config</h1><p><span style="font-weight: 400;">The Remote Config feature allows you to change the behavior and appearance of your applications at any time, without sending an update to the App Store by creating or updating custom key-value pairs on your Countly Server. You can also create conditions to get different values depending on user criteria. For more details, please see the </span><a href="https://resources.count.ly/docs/remote-config"><span style="font-weight: 400;">Remote Config documentation</span></a><span style="font-weight: 400;">.</span></p><h2 id="h_01HBKC7Y4S3D45ZA46762YHR7F">Setting up Remote Config</h2><p><span style="font-weight: 400;">Here is how you can utilize the Remote Config feature in your iOS apps:</span></p><p><span style="font-weight: 400;">First, you will need to enable the Remote Config feature upon initial configuration:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.enableRemoteConfig = YES;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.enableRemoteConfig = true</code></pre></div>
</div><p><span style="font-weight: 400;">The Countly iOS SDK will automatically fetch the Remote Config keys and values from the Countly Server when launched.</span></p><p><span style="font-weight: 400;">You can also set a completion block on the initial configuration object to be informed about the remote config fetching process results, either with success or failure:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.remoteConfigCompletionHandler = ^(NSError * error)
{
    if (!error)
    {
        NSLog(@"Remote Config is ready to use!");
    }
    else
    {
        NSLog(@"There was an error while fetching Remote Config:\n%@", error);
    }
};</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.remoteConfigCompletionHandler =
{ (error : Error?) in
    if (error == nil)
    {
        print("Remote Config is ready to use!")
    }
    else
    {
        print("There was an error while fetching Remote Config:\n\(error!.localizedDescription)")
    }
}</code></pre></div>
</div><p><span style="font-weight: 400;">Once fetched, you can access the Remote Config values using the </span><code><span style="font-weight: 400;">remoteConfigValueForKey</span></code><span style="font-weight: 400;"> method:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">id value = [Countly.sharedInstance remoteConfigValueForKey:@"foo"];

if (value) // if value exists, you can use it as you see fit
{
        NSLog(@"Value %@", [value description]);
}
else //if value does not exist, you can set your default fallback value
{
    value = @"Default Value";
}</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">var value : Any? = Countly.sharedInstance().remoteConfigValue(forKey:"foo")

if (value == nil) //if value does not exist, you can set your default fallback value
{
        value = "default value"
}
else // if value exists, you can use it as you see fit
{
        print("value \(String(describing: value))")
}</code></pre></div>
</div><p><span style="font-weight: 400;">The Remote Config values are stored locally on the device. This means you can access the latest fetched values even while the Countly Server is not reachable. If the Remote Config was never retrieved from the Countly Server before or after the given key was not defined, this method will return as </span><code><span style="font-weight: 400;">nil</span></code><span style="font-weight: 400;">, meaning you can fall back to your desired default value.</span></p><h2 id="h_01HBKC7Y4S634PVWQD9BG8X0ZW">Manual Remote Config</h2><p><span style="font-weight: 400;">You can also trigger the fetching and updating of Remote Config values anytime you would like:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance updateRemoteConfigWithCompletionHandler:^(NSError * error)
{
    if (!error)
    {
        NSLog(@"Remote Config is updated and ready to use!");
    }
    else
    {
        NSLog(@"There is an error while updating Remote Config:\n%@", error);
    }
}];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().updateRemoteConfig
{ (error : Error?) in
    if (error == nil)
    {
        print("Remote Config is updated and ready to use!")
    }
    else
    {
        print("There was an error while fetching Remote Config:\n\(error!.localizedDescription)")
    }
}</code></pre></div>
</div><h2 id="h_01HBKC7Y4SV46DKVWF3X0V9GZN">Filtered Value Update</h2><p><span style="font-weight: 400;">You can also trigger partial updates for the Remote Config values you would like at any time. Adhere to the following in order to only update the values for the keys specified by you:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance updateRemoteConfigOnlyForKeys:@[@"key1", @"key2"] completionHandler:^(NSError * error)
{
    if (!error)
    {
        NSLog(@"Remote Config is updated only for given keys and ready to use!");
    }
    else
    {
        NSLog(@"There is an error while updating Remote Config:\n%@", error);
    }
}];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().updateRemoteConfigOnly(forKeys:["key1","key2"])
{ (error : Error?) in
    if (error == nil)
    {
        print("Remote Config is updated only for given keys ready to use!")
    }
    else
    {
        print("There was an error while fetching Remote Config:\n\(error!.localizedDescription)")
    }
}</code></pre></div>
</div><p><span style="font-weight: 400;">To update the values, except for the keys specified by you, adhere to the following:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance updateRemoteConfigExceptForKeys:@[@"key3", @"key4"] completionHandler:^(NSError * error)
{
    if (!error)
    {
        NSLog(@"Remote Config is updated except for given keys and ready to use !");
    }
    else
    {
        NSLog(@"There is an error while updating Remote Config:\n%@", error);
    }
}];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().updateRemoteConfigExcept(forKeys:["key3","key4"])
{ (error : Error?) in
    if (error == nil)
    {
        print("Remote Config is updated except for given keys ready to use!")
    }
    else
    {
        print("There was an error while fetching Remote Config:\n\(error!.localizedDescription)")
    }
}</code></pre></div>
</div><h1 id="h_01HBKC7Y4SN30ZXSVRVSMZ2PPQ">User Feedback</h1><h2 id="h_01HBKC7Y4SVQ4SJ9YZ06NVSBBP">Ratings</h2><h3 id="h_01HBKC7Y4S0C8M35HQA24ZMDMM">Star Rating dialog</h3><p><span style="font-weight: 400;">Optionally, you can set the Countly iOS SDK to automatically ask users for a 1 to 5-star rating, depending on the app launch count for each version. To do so, you will need to set the </span><code><span style="font-weight: 400;">starRatingSessionCount</span></code><span style="font-weight: 400;"> property on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object. When the total number of sessions reaches the </span><code><span style="font-weight: 400;">starRatingSessionCount</span></code><span style="font-weight: 400;">, an alert view asking for a 1 to 5-star rating will be displayed automatically, once for each new version of the app.</span></p><div class="img-container"><img src="https://count.ly/images/guide/0df53f4-rating-detail-white.png"></div><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.starRatingSessionCount = 10;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.starRatingSessionCount = 10</code></pre></div>
</div><p><span style="font-weight: 400;">If you would like the star-rating dialog to only be displayed once per app lifetime, instead of for each new version, you can set the </span><code><span style="font-weight: 400;">starRatingDisableAskingForEachAppVersion</span></code><span style="font-weight: 400;"> flag on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.starRatingDisableAskingForEachAppVersion = YES;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.starRatingDisableAskingForEachAppVersion = true</code></pre></div>
</div><p><span style="font-weight: 400;">Additionally, you can customize the star-rating dialog message using the </span><code><span style="font-weight: 400;">starRatingMessage</span></code> property on the <code>CountlyConfig</code><span style="font-weight: 400;">object. If you do not explicitly specify this property, the message will read, "</span><em><span style="font-weight: 400;">How would you rate the app?</span></em><span style="font-weight: 400;">" or a corresponding localized version depending on the device language. Currently supported localizations: English, Turkish, Japanese, Chinese, Russian, Czech, Latvian, and Bengali.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.starRatingMessage = @"Please rate our app?";</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.starRatingMessage = "Please rate our app?"
config.starRatingDismissButtonTitle = "No, thanks."</code></pre></div>
</div><p><span style="font-weight: 400;">Additionally, you can set the </span><code><span style="font-weight: 400;">starRatingCompletion</span></code><span style="font-weight: 400;">block property on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;">object to be executed after the star-rating dialog has been automatically shown. The completion block has a single NSInteger parameter that indicates the 1 to 5-star rating given by the user. If the user dismissed the dialog without giving a rating, the value for this rating will be 0, and it will not be reported to the server.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.starRatingCompletion = ^(NSInteger rating)
{
    NSLog(@"rating %d",(int)rating);
};</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.starRatingCompletion = { (rating : Int) in print("rating \(rating)") }</code></pre></div>
</div><p><span style="font-weight: 400;">Additionally, you can use the </span><code><span style="font-weight: 400;">askForStarRating:</span></code><span style="font-weight: 400;"> method to ask for a star rating anytime you would like. It displays the 1 to 5-star rating dialog manually and executes the completion block after the user's action. The completion block takes a single NSInteger parameter that indicates the 1 to 5-star rating given by the user. If the user dismissed the dialog without giving a rating, the value for this rating will be 0, and it will not be reported to the server. Manually asking for a star rating does not affect the automatically requested nature of the star rating.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance askForStarRating:^(NSInteger rating)
{
    NSLog(@"rating %li",(long)rating);
}];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().ask(forStarRating:{ (rating : Int) in print("rating \(rating)") })</code></pre></div>
</div><h3 id="h_01HBKC7Y4SBTQHX17E8KHTN3ME">Rating Widget</h3><p><span style="font-weight: 400;">You can use the Countly iOS SDK to display ratings feedback widgets configured on the Countly Server. For more information on ratings feedback widgets, please visit the </span><a href="https://resources.count.ly/docs/ratings-and-feedback"><span style="font-weight: 400;">Ratings widget documentation</span></a><span style="font-weight: 400;">.</span></p><p><span style="font-weight: 400;">Here is how you can utilize ratings feedback widgets in your iOS apps:</span></p><p><span style="font-weight: 400;">Once you call the </span><code><span style="font-weight: 400;">presentRatingWidgetWithID:completionHandler:</span></code><span style="font-weight: 400;"> method, the ratings feedback widget with the given ID will be displayed in a WKWebView, having been placed in the UIViewController.</span></p><p><span style="font-weight: 400;">First, the availability of the ratings feedback widget will be checked asynchronously. If the ratings feedback widget is available, it will be modally presented. Otherwise, the </span><code><span style="font-weight: 400;">completionHandler</span></code><span style="font-weight: 400;"> will be called with an </span><code><span style="font-weight: 400;">NSError</span></code><span style="font-weight: 400;">. The </span><code><span style="font-weight: 400;">completionHandler</span></code><span style="font-weight: 400;"> will also be called with </span><code><span style="font-weight: 400;">nil</span></code><span style="font-weight: 400;"> when the ratings feedback widget is dismissed by the user.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance presentRatingWidgetWithID:@"RATINGS_FEEDBACK_WIDGET_ID" completionHandler:^(NSError* error)
{
    if (error)
        NSLog(@"Ratings feedback widget presentation failed: \n%@\n%@", error.localizedDescription, error.userInfo);
    else
        NSLog(@"Ratings feedback widget presented successfully");
}];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().presentRatingWidget(withID: "RATINGS_FEEDBACK_WIDGET_ID", completionHandler:
{ (error : Error?) in
    if (error != nil)
    {
        print("Ratings feedback widget presentation failed: \n \(error!.localizedDescription) \n \((error! as NSError).userInfo)")
    }
    else
    {
        print("Ratings feedback widget presented successfully");
    }
})</code></pre></div>
</div><div class="img-container"><img src="https://support.countly.com/hc/article_attachments/23535575376537" alt="002.png"></div><h3 id="h_01HBKC7Y4SXFFHBRV1WVBP672T">Manual Rating Reporting</h3><p>If you wish to construct your own custom UI for displaying ratings widgets, you can manually record the result with the widget ID and other parameters as follows:<br><code>widgetID</code>: ID of the rating widget created on Countly Server<br><code>rating</code>: User's rating<br><code>email</code>: User's e-mail address (optional)<br><code>comment</code>: User's comment (optional)<br><code>userCanBeContacted</code>: User's consent for whether they can be contacted via e-mail or not</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance recordRatingWidgetWithID:@"RATINGS_FEEDBACK_WIDGET_ID" rating:4 email:@"email@example.com" comment:@"Some comment" userCanBeContacted:YES];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().recordRatingWidget(withID: "RATINGS_FEEDBACK_WIDGET_ID", rating: 4, email: "email@example.com", comment: "Some comment", userCanBeContacted: true)</code></pre></div>
</div><p>Calls to this method will be ignored if:<br>- Consent for @c CLYConsentFeedback is not given, while @c requiresConsent flag is set on initial configuration.<br>- <code>widgetID</code> is not a non-zero length valid string.</p><h2 id="h_01HBKC7Y4S5Y3ZK348P8HFAF42">Feedback Widget</h2><p><span style="font-weight: 400;">Here is how you can utilize </span><a href="https://support.count.ly/hc/en-us/articles/900003407386-NPS-Net-Promoter-Score-"><span style="font-weight: 400;">NPS (Net Promoter Score)</span></a><span style="font-weight: 400;"> and </span><a href="https://support.count.ly/hc/en-us/articles/900004337763-Surveys"><span style="font-weight: 400;">survey</span></a><span style="font-weight: 400;"> feedback widgets in your iOS apps:</span> First you need to get the list of all available NPS and survey widgets:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">
[Countly.sharedInstance getFeedbackWidgets:^(NSArray * feedbackWidgets, NSError * error)
{
    if (error)
    {
        NSLog(@"Getting widgets list failed. Error: %@", error);
    }
    else
    {
        NSLog(@"Getting widgets list successfully completed. %@", [feedbackWidgets description]);
    }
}];
    </code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">
Countly.sharedInstance().getFeedbackWidgets
{ (feedbackWidgets: [CountlyFeedbackWidget], error) in
    if (error != nil)
    {
        print("Getting widgets list failed. \n \(error!.localizedDescription) \n \((error! as NSError).userInfo)")
    }
    else
    {
        print("Getting widgets list successfully completed. \(String(describing: feedbackWidgets))")
    }
}
    </code></pre></div>
</div><p>When feedback widgets are fetched successfully, <code>completionHandler</code> will be executed with an array of <code>CountlyFeedbackWidget</code> objects. Otherwise, <code>completionHandler</code> will be executed with an <code>NSError</code>.</p><p>Calls to this method will be ignored and <code>completionHandler</code> will not be executed if:<br>- Consent for <code>CLYConsentFeedback</code> is not given, while <code>requiresConsent</code> flag is set on initial configuration.<br>- Current device ID is <code>CLYTemporaryDeviceID</code>.</p><p>Once you get the list, you can inspect <code>CountlyFeedbackWidget</code> objects in it, by checking their <code>type</code>, <code>ID</code>, and <code>name</code> properties to decide which one to display. And when you decide, you can use <code>present</code> method on <code>CountlyFeedbackWidget</code> object to display it.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">
        CountlyFeedbackWidget * aFeedbackWidget = feedbackWidgets.firstObject; //assuming we want to display the first one in the list
        [aFeedbackWidget present];
    </code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">
        let aFeedbackWidget : CountlyFeedbackWidget? = feedbackWidgets?.first //assuming we want to display the first one in the list
        aFeedbackWidget?.present()
    </code></pre></div>
</div><p>Optionally you can pass appear and dismiss callback blocks:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">
CountlyFeedbackWidget * aFeedbackWidget = feedbackWidgets.firstObject; //assuming we want to display the first one in the list
[aFeedbackWidget presentWithAppearBlock:^
{
    NSLog(@"Appeared!");
}
andDismissBlock:^
{
    NSLog(@"Dismissed!");
}];
    </code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">
let aFeedbackWidget : CountlyFeedbackWidget? = feedbackWidgets?.first //assuming we want to display the first one in the list
aFeedbackWidget?.present(appear:
{
    print("Appeared.")
},
andDismiss:
{
    print("Dismissed.")
})
    </code></pre></div>
</div><h3 id="h_01HBKC7Y4S5TKR6MS3Y8GZ11E2">Manual Reporting</h3><p>Optionally you can fetch feedback widget data and create your own UI using:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">
CountlyFeedbackWidget * aFeedbackWidget = feedbackWidgets.firstObject; //assuming we want to display the first one in the list
[aFeedbackWidget getWidgetData:^(NSDictionary * widgetData, NSError * error)
{
    if (error)
    {
        NSLog(@"Getting widget data failed. Error: %@", error);
    }
    else
    {
        NSLog(@"Getting widget data successfully completed. %@", [widgetData description]);
    }
}];
    </code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">
let aFeedbackWidget : CountlyFeedbackWidget? = feedbackWidgets?.first //assuming we want to display the first one in the list
aFeedbackWidget?.getData
{ (widgetData: [AnyHashable: Any]?, error: Error?) in
    if (error != nil)
    {
        print("Getting widget data failed. Error \(error.debugDescription)")
    }
    else
    {
        print("Getting widget data successfully completed. \(String(describing: widgetData))")
    }
}    </code></pre></div>
</div><p>And once you are done with your custom feedback widget UI you can record the result:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">
[aFeedbackWidget recordResult:resultDictionary];
// or
[aFeedbackWidget recordResult:nil]; // if user dismissed the feedback widget without completing it
    </code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">
aFeedbackWidget.recordResult(resultDictionary)
// or
aFeedbackWidget.recordResult(nil) // if user dismissed the feedback widget without completing it
</code></pre></div>
</div><p>For more information regarding how to structure the result dictionary, you would look <a href="https://support.countly.com/hc/en-us/articles/900004340186" target="_self">here</a>.</p><h1 id="h_01HBKC7Y4S4QJQAGXBEPADNM0S">User Profiles</h1><div class="callout callout--info">
<p><strong>Enterprise Edition Feature</strong></p>
<p>This feature is only available with an <a href="https://count.ly/enterprise-edition">Enterprise Edition</a> subscription.</p>
</div><p><span style="font-weight: 400;">You can see detailed user information under the User Profiles section of the Countly Dashboard by recording user properties.</span></p><h2 id="h_01HBKC7Y4S10KG7G6YPS4XGCXY">Default User Properties</h2><p><span style="font-weight: 400;">You can record default user detail properties by adhering to the following:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">//default properties
Countly.user.name = @"John Doe";
Countly.user.username = @"johndoe";
Countly.user.email = @"john@doe.com";
Countly.user.birthYear = @1970;
Countly.user.organization = @"United Nations";
Countly.user.gender = @"M";
Countly.user.phone = @"+0123456789";

//profile photo
Countly.user.pictureURL = @"https://s12.postimg.org/qji0724gd/988a10da33b57631caa7ee8e2b5a9036.jpg";
//or local image on the device
Countly.user.pictureLocalPath = localImagePath;

//save
[Countly.user save];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">//default properties
Countly.user().name = "John Doe" as CountlyUserDetailsNullableString
Countly.user().username = "johndoe" as CountlyUserDetailsNullableString
Countly.user().email = "john@doe.com" as CountlyUserDetailsNullableString
Countly.user().birthYear = 1970 as CountlyUserDetailsNullableNumber
Countly.user().organization = "United Nations" as CountlyUserDetailsNullableString
Countly.user().gender = "M" as CountlyUserDetailsNullableString
Countly.user().phone = "+0123456789" as CountlyUserDetailsNullableString

//profile photo
Countly.user().pictureURL = "https://s12.postimg.org/qji0724gd/988a10da33b57631caa7ee8e2b5a9036.jpg" as CountlyUserDetailsNullableString
//or local image on the device
Countly.user().pictureLocalPath = localImagePath as CountlyUserDetailsNullableString

//save
Countly.user().save()</code></pre></div>
</div><p><strong>Note:</strong> <span style="font-weight: 400;">Local images specified on the </span><code><span style="font-weight: 400;">pictureLocalPath</span></code><span style="font-weight: 400;"> property will not be persisted exclusively. If a request fails and is retried later, the local image is expected to still be present on the exact same path. Otherwise, the upload will be aborted.</span></p><h2 id="h_01HBKC7Y4SBDY76KBK48FYKHAZ">Custom User Properties</h2><p><span style="font-weight: 400;">You can record custom user detail properties by adhering to the following:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">//custom properties
Countly.user.custom = @{@"testkey1": @"testvalue1", @"testkey2": @"testvalue2"};

//save
[Countly.user save];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">//custom properties
Countly.user().custom = ["testkey1": "testvalue1", "testkey2": "testvalue2"] as CountlyUserDetailsNullableDictionary

//save
Countly.user().save()</code></pre></div>
</div><h2 id="h_01HBKC7Y4SNW47V1K9SH6BXRJW">Custom User Property Modifiers</h2><p><span style="font-weight: 400;">Also, you can use custom user property modifiers, such as the following:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.user set:@"key101" value:@"value101"];
[Countly.user setOnce:@"key101" value:@"value101"];
[Countly.user unSet:@"key101"];

[Countly.user increment:@"key102"];
[Countly.user incrementBy:@"key102" value:5];
[Countly.user multiply:@"key102" value:2];

[Countly.user max:@"key102" value:30];
[Countly.user min:@"key102" value:20];

[Countly.user push:@"key103" value:@"singlevalue"];
[Countly.user push:@"key103" values:@[@"a",@"b",@"c",@"d"]];
[Countly.user pull:@"key103" value:@"b"];
[Countly.user pull:@"key103" values:@[@"a",@"d"]];

[Countly.user pushUnique:@"key104" value:@"uniqueValue"];
[Countly.user pushUnique:@"key104" values:@[@"uniqueValue2",@"uniqueValue3"]];

//save
[Countly.user save];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.user().set("key101", value:"value101")
Countly.user().setOnce("key101", value:"value101")
Countly.user().unSet("key101")

Countly.user().increment("key102")
Countly.user().increment(by:"key102", value:5)
Countly.user().multiply("key102", value:2)

Countly.user().max("key102", value:30)
Countly.user().min("key102", value:20)

Countly.user().push("key103", value:"singlevalue")
Countly.user().push("key103", values:["a","b","c","d"])
Countly.user().pull("key103", value:"b")
Countly.user().pull("key103", values:["a","d"])

Countly.user().pushUnique("key104", value:"uniqueValue")
Countly.user().pushUnique("key104", values:["uniqueValue2","uniqueValue3"])

//save
Countly.user().save()</code></pre></div>
</div><p><strong>Note:</strong>Once saved, all properties on <code>Countly.user</code> will be cleared.</p><p><strong>Note:</strong>You can start setting user properties even before starting the Countly iOS SDK. They will be saved automatically when the SDK is started.</p><h2 id="h_01HBKC7Y4SPRECWQGF7APSVDWP">Orientation Tracking</h2><p><span style="font-weight: 400;">You can set the </span><code><span style="font-weight: 400;">enableOrientationTracking</span></code><span style="font-weight: 400;"> flag on the</span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object before starting Countly. This flag is used for enabling automatic user interface orientation tracking. If set, user interface orientation tracking feature will be enabled and an event will be sent whenever user interface orientation changes. Orientation event will not be sent if consent for </span><code><span style="font-weight: 400;">CLYConsentUserDetails</span></code><span style="font-weight: 400;"> is not given while </span><code><span style="font-weight: 400;">requiresConsent</span></code><span style="font-weight: 400;"> flag is set on initial configuration. Automatic user interface orientation tracking is enabled by default. For disabling it, please set this flag to </span><code><span style="font-weight: 400;">NO.</span></code></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.enableOrientationTracking = YES;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.enableOrientationTracking = true</code></pre></div>
</div><h1 id="h_01HBKC7Y4S1QC6RDHSJYEVEG1G">Application Performance Monitoring</h1><p>Performance Monitoring feature allows you to analyze your application's performance on various aspects. For more details please see <a href="https://support.count.ly/hc/en-us/articles/900000819806-Performance-monitoring" target="_self">Performance Monitoring documentation</a>.</p><p>Here is how you can utilize Performance Monitoring feature in your iOS apps:</p><p>First, you need to enable Performance Monitoring feature on the initial configuration:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.enablePerformanceMonitoring = YES;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.enablePerformanceMonitoring = true</code></pre></div>
</div><p>With this, Countly iOS SDK will start measuring some performance traces automatically. Those include app start time, app foreground time, app background time. Additionally, custom traces and network traces can be manually recorded.</p><h2 id="h_01HBKC7Y4SE1Q85BK4WWC8CAD3">App Start Time</h2><p>For the app start time to be recorded, you need to call <code>appLoadingFinished</code> method.</p><p>It calculates and records the app launch time for performance monitoring.<br>It should be called when the app is loaded and it successfully displayed its first user-facing view. E.g. <code>viewDidAppear:</code> method of the root view controller or whatever place is suitable for the app's flow. Time passed since the app has started to launch will be automatically calculated and recorded for performance monitoring. App launch time can be recorded only once per app launch. So, the second and following calls to this method will be ignored.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance appLoadingFinished];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly..sharedInstance().appLoadingFinished()</code></pre></div>
</div><h2 id="h_01HBKC7Y4S3SAGXQBQ7DF48YA0">Manual Network Traces</h2><p>You can record manual network traces using the<code>recordNetworkTrace:requestPayloadSize:responsePayloadSize:responseStatusCode:startTime:endTime:</code> method.</p><p>A network trace is a collection of measured information about a network request.<br>When a network request is completed, a network trace can be recorded manually to be analyzed in the Performance Monitoring feature later with the following parameters:</p><p>- <code>traceName</code>: A non-zero length valid string<br>- <code>requestPayloadSize</code>: Size of the request's payload in bytes<br>- <code>responsePayloadSize</code>: Size of the received response's payload in bytes<br>- <code>responseStatusCode</code>: HTTP status code of the received response<br>- <code>startTime</code>: UNIX time stamp in milliseconds for the starting time of the request<br>- <code>endTime</code>: UNIX time stamp in milliseconds for the ending time of the request</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance recordNetworkTrace:@"/test/endpoint" requestPayloadSize:3445 responsePayloadSize:1290 responseStatusCode:200 startTime:1593418666954 endTime:1593418667384];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift">Countly.sharedInstance().recordNetworkTrace("/test/api", requestPayloadSize:3445, responsePayloadSize:1290, responseStatusCode:200, startTime:1593418666954, endTime:1593418667384)</code></pre></div>
</div><h2 id="h_01HBKC7Y4SKXPVCVPWEBA2SABN">Custom Traces</h2><p>You can also measure any operation you want and record it using custom traces. First, you need to start a trace by using the <code class="objectivec">startCustomTrace</code> method:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance startCustomTrace:@"unzipping_saved_files"];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift">Countly.sharedInstance().startCustomTrace("unzipping_saved_files")</code></pre></div>
</div><p>Then you can end it using the <code class="objectivec">endCustomTrace:metrics:</code>method, optionally passing any metrics as key-value pairs:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance endCustomTrace:@"unzipping_saved_files" metrics:@{@"total_file_size": @1655700}];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift">Countly.sharedInstance().startCustomTrace("unzipping_saved_files", metrics:["total_file_size": 1655700])</code></pre></div>
</div><p>The duration of the custom trace will be automatically calculated on ending. Trace names should be non-zero length valid strings. Trying to start a custom trace with the already started name will have no effect. Trying to end a custom trace with already ended (or not yet started) name will have no effect.</p><p>You can also cancel any custom trace you started, using <code class="objectivec">cancelCustomTrace:</code>method:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance cancelCustomTrace:@"unzipping_saved_files"];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift">Countly.sharedInstance().cancelCustomTrace("unzipping_saved_files")</code></pre></div>
</div><p>Additionally, if you need you can cancel all custom traces you started, using the <code class="objectivec">clearAllCustomTraces</code>method:</p><div class="tabs"><div class="tabs-menu">
<div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance clearAllCustomTraces];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift">Countly.sharedInstance().clearAllCustomTraces()</code></pre></div>
</div>
<p><strong>Note:</strong> All previously started custom traces are automatically cleaned when:<br>- Consent for <code>CLYConsentPerformanceMonitoring</code> is canceled.<br>- A new app key is set using the <code>setNewAppKey:</code> method.</p>
</div></div><h1 id="h_01HBKC7Y4S09CRAGN1XYE72V1G">User Consent</h1><p><span style="font-weight: 400;">For compatibility with data protection regulations, such as GDPR, the Countly iOS SDK allows developers to enable/disable any feature at any time depending on user consent. Currently, available features with consent control are as follows:</span></p><pre class="wysiwyg-code-block"><code class="language-swift">CLYConsentSessions

CLYConsentEvents

CLYConsentUserDetails

CLYConsentCrashReporting

CLYConsentPushNotifications

CLYConsentLocation

CLYConsentViewTracking

CLYConsentAttribution

CLYConsentPerformanceMonitoring

CLYConsentFeedback

CLYConsentRemoteConfig</code></pre><p><span style="font-weight: 400;">You should set the </span><code><span style="font-weight: 400;">requiresConsent</span></code><span style="font-weight: 400;"> flag upon initial configuration to utilize consents.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.requiresConsent = YES;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.requiresConsent = true</code></pre></div>
</div><p><span style="font-weight: 400;">With this flag set, the Countly iOS SDK will not automatically collect or send any data and will ignore all manual calls. Until explicit consent is given for a feature, it will remain inactive. After consent for a feature is given, it will launch immediately and remain active from that time onward.</span></p><p><span style="font-weight: 400;">To give consent for a feature, you can use the </span><code><span style="font-weight: 400;">giveConsentForFeature:</span></code><span style="font-weight: 400;">method by passing the feature name:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance giveConsentForFeature:CLYConsentSessions];
[Countly.sharedInstance giveConsentForFeature:CLYConsentEvents];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().giveConsent(forFeature: CLYConsentSessions)
Countly.sharedInstance().giveConsent(forFeature: CLYConsentEvents)</code></pre></div>
</div><p>Or, you can give consent for more than one feature at a time using the <code>giveConsentForFeatures:</code>method or <code>consents</code> property on the <code>CountlyConfig</code> object, by passing the feature names as an <code>NSArray</code>:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance giveConsentForFeatures:@[CLYConsentSessions, CLYConsentEvents];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().giveConsent(forFeatures: [CLYConsentSessions, CLYConsentEvents])</code></pre></div>
</div><p>Or, if you would like to give consent for all the features, you can use the <code>giveConsentForAllFeatures</code>convenience method:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance giveConsentForAllFeatures];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().giveConsentForAllFeatures()</code></pre></div>
</div><p><span style="font-weight: 400;">The Countly iOS SDK does not persistently store the status of given consents. You are expected to handle receiving consent from end-users using proper UIs depending on your app's context. You are also expected to store them either locally or remotely. Following this step, you will need to call the ‘giving consent’ methods on each app launch, right after starting the Countly iOS SDK depending on the permissions you managed to get from the end-users.</span></p><p><span style="font-weight: 400;">If the end-user changes his/her mind about consents at a later time, you will need to reflect this in the Countly iOS SDK using the </span><code><span style="font-weight: 400;">cancelConsentForFeature:</span></code><span style="font-weight: 400;">method:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance cancelConsentForFeature:CLYConsentSessions];
[Countly.sharedInstance cancelConsentForFeature:CLYConsentEvents];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().cancelConsent(forFeature: CLYConsentSessions)
Countly.sharedInstance().cancelConsent(forFeature: CLYConsentEvents)</code></pre></div>
</div><p>Or, you can cancel consent for more than one feature at a time using the <code>cancelConsentForFeatures:</code>method by passing the feature names as an <code>NSArray</code>:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance cancelConsentForFeatures:@[CLYConsentSessions, CLYConsentEvents];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().cancelConsent(forFeatures: [CLYConsentSessions, CLYConsentEvents])</code></pre></div>
</div><p><span style="font-weight: 400;">Or, if you would like to cancel consent for all the features, you can use the </span><code><span style="font-weight: 400;">cancelConsentForAllFeatures</span></code><span style="font-weight: 400;">convenience method:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance cancelConsentForAllFeatures];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().cancelConsentForAllFeatures()</code></pre></div>
</div><p><span style="font-weight: 400;">Once consent for a feature has been cancelled, that feature is stopped immediately and kept inactive from that point onward.</span></p><p><span style="font-weight: 400;">The Countly iOS SDK reports consent changes to the Countly Server, so that the Countly Server can make preparations, or clean-up on the server side as well.</span></p><h1 id="h_01HBKC7Y4TPF041S6CGN9RYSR6">Security and Privacy</h1><p><span style="font-weight: 400;">You can specify extra security features on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object:</span></p><h2 id="h_01HBKC7Y4T1KX63B0G82JR86E5">Parameter Tamper Protection</h2><p><span style="font-weight: 400;">You can set the optional </span><code><span style="font-weight: 400;">secretSalt</span></code><span style="font-weight: 400;"> to be used for calculating the checksum of the request data which will be sent with each request using the </span><code><span style="font-weight: 400;">&amp;checksum256</span></code><span style="font-weight: 400;"> field. You will need to set the exact same </span><code><span style="font-weight: 400;">secretSalt</span></code><span style="font-weight: 400;">on the Countly Server. If the </span><code><span style="font-weight: 400;">secretSalt</span></code><span style="font-weight: 400;">on the Countly Server is set, all requests would be checked for validity of the </span><code><span style="font-weight: 400;">&amp;checksum256</span></code><span style="font-weight: 400;">field before being processed.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.secretSalt = @"mysecretsalt";</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.secretSalt = "mysecretsalt"</code></pre></div>
</div><h2 id="h_01HBKC7Y4TFDDTPFSSWVRP14EB">SSL Certificate Pinning</h2><p><span style="font-weight: 400;">You can use optional </span><code><span style="font-weight: 400;">pinnedCertificates</span></code><span style="font-weight: 400;"> on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object for specifying bundled certificates to be used for public key pinning. Certificates from your Countly Server must be DER encoded and should have a </span><code><span style="font-weight: 400;">.der</span></code><span style="font-weight: 400;">, </span><code><span style="font-weight: 400;">.cer</span></code><span style="font-weight: 400;"> or </span><code><span style="font-weight: 400;">.crt</span></code><span style="font-weight: 400;"> extension. They must also be added to your project and be included in the Copy Bundles Resources.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.pinnedCertificates = @[@"mycertificate.cer"];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.pinnedCertificates = ["mycertificate.cer"]</code></pre></div>
</div><h2 id="h_01HBKC7Y4T2927KJH161MS3MRZ">Using a Self Signed-Server Certificate</h2><p><span style="font-weight: 400;">You can set the </span><code><span style="font-weight: 400;">shouldIgnoreTrustCheck</span></code><span style="font-weight: 400;"> flag on the</span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object before starting Countly.</span></p><p>This flag is used for ignoring all SSL trust check for pinned certificates by setting server trust as an exception.</p><p>It can be used for self-signed certificates and works only for Development environment where <code>DEBUG</code> flag is set in target's build settings.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.shouldIgnoreTrustCheck = YES;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.shouldIgnoreTrustCheck = true</code></pre></div>
</div><h1 id="h_01HBKC7Y4T27VBJJY3RMW508FJ">Other Features and Notes</h1><h2 id="h_01HBKC7Y4T2A31BQBN1SW05RBQ">Changing Host and App Key</h2><h3 id="h_01HBKC7Y4TTM3EZ721T8127C89">App Key</h3><h4 id="h_01HBKC7Y4T4G8ZDEV1YX1NWQ13">Changing App Key</h4><p>You can configure the current app key after you started the SDK using <code>setNewAppKey:</code>method:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance setNewAppKey:@"NewAppKey"];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().setNewAppKey("NewAppKey")</code></pre></div>
</div><p>The new app key will be used for all the new requests after setting it. Requests already queued previously will keep using the old app key. Before switching to new app key, this method suspends the SDK and resumes it immediately after. The new app key needs to be a non-zero length string, otherwise the method call is ignored. <code>recordPushNotificationToken</code> and <code>updateRemoteConfigWithCompletionHandler:</code> methods may need to be manually called again after the app key change.</p><h4 id="h_01HBKC7Y4TJH5V3F89MBWPGD7A">Replacing App Keys in Queue</h4><p>You can replace different app keys in the request queue with the current app key using <code>replaceAllAppKeysInQueueWithCurrentAppKey</code>method:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance replaceAllAppKeysInQueueWithCurrentAppKey];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().replaceAllAppKeysInQueueWithCurrentAppKey()</code></pre></div>
</div><p>In request queue, if there are any request whose app key is different than the current app key, these requests' app key will be replaced with the current app key.</p><h4 id="h_01HBKC7Y4TJV5DGCSPBMETP1VA">Removing App Keys from Queue</h4><p>You can remove requests whose app key is different than the current app key in the request queue using <code>removeDifferentAppKeysFromQueue</code>method:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance removeDifferentAppKeysFromQueue];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().removeDifferentAppKeysFromQueue()</code></pre></div>
</div><h3 id="h_01HBKC7Y4T8NRZJKE5590G1Z2B">Host</h3><h4 id="h_01HBKC7Y4T3JX93X8Y7YRY5JCN">Changing Host</h4><p>You can configure the host even after you started the SDK using <code>setNewHost:</code>method:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance setNewHost:@"https://example.com"];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().setNewHost("https://example.com")</code></pre></div>
</div><p>Requests that are already queued before changing the host will also be using the new host. The new host needs to be a non-zero length string, otherwise it is ignored. <code>recordPushNotificationToken</code> and <code>updateRemoteConfigWithCompletionHandler:</code> methods may need to be manually called again after the host change.</p><p><span style="font-weight: 400;">You can further specify your optional settings on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;">:</span></p><h2 id="h_01HBKC7Y4TNG59R33NVG7G575S">Event Send Threshold</h2><p><span style="font-weight: 400;">You can specify the </span><code><span style="font-weight: 400;">eventSendThreshold</span></code><span style="font-weight: 400;"> on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object before starting Countly. It is used to send </span><strong>events</strong><span style="font-weight: 400;"> requests to the server when the number of recorded events reaches the threshold without waiting for the next update session request. If the </span><code><span style="font-weight: 400;">eventSendThreshold</span></code><span style="font-weight: 400;"> is not explicitly set, the default setting will be at </span><strong>10</strong><span style="font-weight: 400;"> for iOS, tvOS &amp; macOS, and </span><strong>3</strong><span style="font-weight: 400;"> for watchOS.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.eventSendThreshold = 5;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.eventSendThreshold = 5</code></pre></div>
</div><h2 id="h_01HBKC7Y4TJAPJB4P63VTBJZHB">Stored Requests Limit</h2><p><span style="font-weight: 400;">You can specify the </span><code><span style="font-weight: 400;">storedRequestsLimit</span></code><span style="font-weight: 400;"> on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object before starting Countly. It is used to limit the number of requests stored when there is a Countly Server connection problem. If your Countly Server is down, queued requests can reach excessive numbers, causing delivery problems to the server and requests stored on the device. To prevent this from happening, the Countly iOS SDK will only store requests up to the </span><code><span style="font-weight: 400;">storedRequestsLimit</span></code><span style="font-weight: 400;">. If the number of stored requests reaches the </span><code><span style="font-weight: 400;">storedRequestsLimit</span></code><span style="font-weight: 400;">, the Countly iOS SDK will start to drop the oldest requests, storing the newest ones in their place. If the </span><code><span style="font-weight: 400;">storedRequestsLimit</span></code><span style="font-weight: 400;"> is not explicitly set, the default setting will be at </span><strong>1,000</strong><span style="font-weight: 400;">.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.storedRequestsLimit = 5000;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.storedRequestsLimit = 5000</code></pre></div>
</div><h2 id="h_01HBKC7Y4TT2C98PQSZ382M9TR">Maximum Key Length</h2><p><span style="font-weight: 400;">You can specify the </span><code><span style="font-weight: 400;">maxKeyLength</span></code><span style="font-weight: 400;"> on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object before starting Countly.</span></p><p>It is used to limit the length of keys for event names, view names, APM network trace names, APM custom trace names, APM custom trace metric keys, segmentation keys, custom metric keys and custom user property keys.</p><p>Keys longer than this limit will be truncated. If not set, it will be 128 chars by default.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.maxKeyLength = 24;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.maxKeyLength = 24</code></pre></div>
</div><h2 id="h_01HBKC7Y4TWJZMW8AG5YKTE4SN">Maximum Value Length</h2><p><span style="font-weight: 400;">You can specify the </span><code><span style="font-weight: 400;">maxValueLength</span></code><span style="font-weight: 400;"> on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object before starting Countly.</span></p><p>It is used to limit the length of values for segmentation values, APM custom trace metric values, custom crash logs, custom metric values and custom user property values.</p><p>Values longer than this limit will be truncated. If not set, it will be 256 chars by default.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.maxValueLength = 24;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.maxValueLength = 24</code></pre></div>
</div><h2 id="h_01HBKC7Y4TDJSJ4H5CZVZMR4GC">Maximum Segmentation Values</h2><p><span style="font-weight: 400;">You can specify the </span><code><span style="font-weight: 400;">maxSegmentationValues</span></code><span style="font-weight: 400;"> on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object before starting Countly.</span></p><p>It is used to limit the number of key-value pairs in segmentations. If there are more key-value pairs than this limit, some of them will be removed. As obviously there is no order among the keys of an NSDictionary, it is not defined which ones will be removed. If not set, it will be 30 by default.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.maxSegmentationValues = 10;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.maxSegmentationValues = 10</code></pre></div>
</div><h2 id="h_01HBKC7Y4T587Y6221BYRBJ8G4">Always using the POST method</h2><p><span style="font-weight: 400;">You can set the </span><code><span style="font-weight: 400;">alwaysUsePOST</span></code><span style="font-weight: 400;"> flag on the</span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object before starting Countly. This flag is used for sending all requests using the HTTP POST method, regardless of their data size. If set, all requests will be sent using the HTTP POST method. Otherwise, only the requests with a file upload or data size of more than 2,048 bytes will be sent using the HTTP POST method.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.alwaysUsePOST = YES;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.alwaysUsePOST = true</code></pre></div>
</div><h2 id="h_01HBKC7Y4TE5VD56Q1DCDZ4KJD">Custom URLSessionConfiguration</h2><p>For additional networking settings, you can optionally set a custom <code><span style="font-weight: 400;">URLSessionConfiguration</span></code> <span style="font-weight: 400;">on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object,</span> to be used with all requests sent to Countly Server.</p><p>If <code><span style="font-weight: 400;">URLSessionConfiguration</span></code><span style="font-weight: 400;"> is </span>not set, <code><span style="font-weight: 400;">NSURLSessionConfiguration</span></code><span style="font-weight: 400;">'s </span><code><span style="font-weight: 400;">defaultSessionConfiguration</span></code> will be used by default.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.URLSessionConfiguration = NSURLSessionConfiguration.ephemeralSessionConfiguration;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift">config.URLSessionConfiguration = URLSessionConfiguration.ephemeral</code></pre></div>
</div><p>In addition to the initial configuration, you can also change URLSessionConfiguration later using:</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance setNewURLSessionConfiguration:newURLSessionConfiguration];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift">Countly.sharedInstance().setNewURLSessionConfiguration(newURLSessionConfiguration)</code></pre></div>
</div><h2 id="h_01HBKC7Y4TJ0SRSJFYBV798369">Custom Metrics</h2><p>For overriding default metrics or adding extra ones that are sent with <code><span style="font-weight: 400;">begin_session</span></code> requests, you can use <code><span style="font-weight: 400;">customMetrics</span></code><span style="font-weight: 400;">dictionary on the </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object.</span></p><p>Custom metrics should be an <code><span style="font-weight: 400;">NSDictionary</span></code>, with keys and values are both <code><span style="font-weight: 400;">NSString</span></code> 's only.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.customMetrics = @{@"key": @"value"};</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.customMetrics = ["key": "value"];</code></pre></div>
</div><div class="tabs-menu">
<p>For overriding default metrics, keys should be one of the <code><span style="font-weight: 400;">CLYMetricKey</span></code> 's:</p>
<pre class="wysiwyg-code-block"><code class="language-swift">CLYMetricKeyDevice
CLYMetricKeyOS
CLYMetricKeyOSVersion
CLYMetricKeyAppVersion
CLYMetricKeyCarrier
CLYMetricKeyResolution
CLYMetricKeyDensity
CLYMetricKeyLocale
CLYMetricKeyHasWatch
CLYMetricKeyInstalledWatchApp</code></pre>
</div><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.customMetrics = @{CLYMetricKeyAppVersion: @"1.2.3"};</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.customMetrics = [CLYMetricKeyAppVersion: "1.2.3"];</code></pre></div>
</div><h2 id="h_01HBKC7Y4TGBYFW7VHA7J08NMC">Attribution</h2><h3 id="h_01HBKC7Y4TEY2WCS70KYPQBQRP">IDFA Attribution</h3><p><span style="font-weight: 400;">You can use </span><code><span style="font-weight: 400;">attributionID</span></code><span style="font-weight: 400;"> property on </span><code><span style="font-weight: 400;">CountlyConfig</span></code><span style="font-weight: 400;"> object to specify IDFA for campaign attribution before starting the SDK. If set, it will be sent with every </span><code><span style="font-weight: 400;">begin_session</span></code><span style="font-weight: 400;"> request.</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.attributionID = @"IDFA_VALUE_YOU_GET_FROM_THE_SYSTEM";</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.attributionID = "IDFA_VALUE_YOU_GET_FROM_THE_SYSTEM"</code></pre></div>
</div><p>You can also use <code><span style="font-weight: 400;">recordAttributionID:</span></code><span style="font-weight: 400;"> method to specify it later:</span></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance recordAttributionID:@"IDFA_VALUE_YOU_GET_FROM_THE_SYSTEM"];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().recordAttributionID("IDFA_VALUE_YOU_GET_FROM_THE_SYSTEM")</code></pre></div>
</div><p>This method overrides <code><span style="font-weight: 400;">attributionID</span></code> property specified on initial configuration, and sends an immediate request.</p><p>For obtaining IDFA please see: <a href="https://developer.apple.com/documentation/adsupport/asidentifiermanager/1614151-advertisingidentifier?language=objc">https://developer.apple.com/documentation/adsupport/asidentifiermanager/1614151-advertisingidentifier?language=objc</a></p><p>And for App Tracking Transparency permission required on iOS 14.5+ please see: <a href="https://developer.apple.com/documentation/apptrackingtransparency?language=objc">https://developer.apple.com/documentation/apptrackingtransparency?language=objc</a></p><h3 id="h_01HBKC7Y4TKA9BHDVK62XCG6NH">Direct Attribution</h3><p>You can record direct attribution with campaign type and data.<br>Currently supported campaign types are <code>countly</code> and <code>_special_test</code>.<br>Campaign data has to be JSON string in <code>{"cid":"CAMPAIGN_ID", "cuid":"CAMPAIGN_USER_ID"}</code> format.<br>Calls to this method will be ignored if consent for <code>CLYConsentAttribution</code> is not given, while <code>requiresConsent</code> flag is set on initial configuration.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">NSString* campaignData = @"{\"keyA\":\"valueA\",\"keyB\":\"valueB\"}";
[Countly.sharedInstance recordDirectAttributionWithCampaignType:@"countly" andCampaignData:campaignData];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">let campaignData = "{\"keyA\":\"valueA\",\"keyB\":\"valueB\"}"
Countly.sharedInstance().recordDirectAttribution(withCampaignType: "countly", andCampaignData: campaignData)</code></pre></div>
</div><h3 id="h_01HBKC7Y4TKGKS6218XRYGRV63">Indirect Attribution</h3><p>You can record indirect attribution with given key-value pairs.<br>Keys could be a predefined <code>CLYAttributionKeyIDFA</code> or <code>CLYAttributionKeyADID</code> or any non-zero length valid string.<br>Calls to this method will be ignored if consent for <code>CLYConsentAttribution</code> is not given, while <code>requiresConsent</code> flag is set on initial configuration.</p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance recordIndirectAttribution:@{CLYAttributionKeyADID: @"value", @"key1": @"value1", @"key2": @"value2"}];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().recordIndirectAttribution([CLYAttributionKey.ADID.rawValue: "value", "key1": "value1", "key2": "value2"])</code></pre></div>
</div><h2 id="h_01HBKC7Y4V62XY8Z596WFD21PH">watchOS Integration</h2><p><span style="font-weight: 400;">Just like iPhones and iPads, collecting and analyzing usage statistics and analytics data from an Apple Watch is the key for offering a better experience. Fortunately, the Countly iOS SDK has watchOS support. Here you can find out how to use the Countly iOS SDK in your watchOS apps:</span></p><p><strong>1.</strong> <span style="font-weight: 400;">First, open a new or your existing Xcode project and add a new target by clicking the + icon at the bottom of the Projects and Targets List. (You can skip to the step 4 if your project already has a Watch App, or you can visit </span><a href="https://apple.co/1PnD1uT"><span style="font-weight: 400;">https://apple.co/1PnD1uT</span></a><span style="font-weight: 400;"> for more information)</span></p><p><strong>2.</strong> <span style="font-weight: 400;">Select the target template WatchKit App under the watchOS &gt; Application section. Do not choose the WatchKit App for watchOS 1. In order to keep things simple, do not include the Notification scene, Glance scene, or Complication.</span></p><p><strong>3.</strong> <span style="font-weight: 400;">If Xcode asks whether you would like to activate the WatchKit App scheme, click Activate.</span></p><p><strong>4.</strong> <span style="font-weight: 400;">Now it is time to add the Countly iOS SDK to your project. After cloning the Countly iOS SDK anywhere you would like, Drag&amp;Drop </span><code><span style="font-weight: 400;">.h</span></code><span style="font-weight: 400;"> and </span><code><span style="font-weight: 400;">.m</span></code><span style="font-weight: 400;"> files in </span><code><span style="font-weight: 400;">countly-sdk-ios</span></code><span style="font-weight: 400;"> folder into your Xcode project, and in the following dialog, please ensure the iPhone app target and </span><strong>WatchKit Extension</strong><span style="font-weight: 400;"> target (not WatchKit App) have been selected as well as the </span><strong>Copy items if needed</strong><span style="font-weight: 400;"> checkbox.</span></p><div class="img-container"><img src="https://count.ly/images/guide/SvLcZmJTQPKXYWtkXdLn_hcHj93L.png"></div><p><strong>5.</strong> Import <code>Countly.h</code> into <code>ExtensionDelegate.m</code></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">#import "Countly.h"</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">// No need to import files for Swift projects</code></pre></div>
</div><p><strong>6.</strong> Add the Countly starting code into the <code>applicationDidFinishLaunching</code> method of<code>ExtensionDelegate.m</code></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">CountlyConfig* config = CountlyConfig.new;
config.appKey = @"YOUR_APP_KEY";
config.host = @"https://YOUR_COUNTLY_SERVER";
[Countly.sharedInstance startWithConfig:config];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">let config: CountlyConfig = CountlyConfig()
config.appKey = "YOUR_APP_KEY"
config.host = "https://YOUR_COUNTLY_SERVER"
Countly.sharedInstance().start(with: config)</code></pre></div>
</div><p><strong>7.</strong> Add suspend code into the <code>applicationWillResignActive</code> method of <code>ExtensionDelegate.m</code></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance suspend];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().suspend()</code></pre></div>
</div><p><strong>8.</strong> Add resume code into the <code>applicationDidBecomeActive</code> method of <code>ExtensionDelegate.m</code></p><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">[Countly.sharedInstance resume];</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">Countly.sharedInstance().resume()</code></pre></div>
</div><p><strong>9.</strong> <span style="font-weight: 400;">After adding these three lines of code into the related extension delegate methods, try building the project. Everything should be OK now. If you run the watchOS app, you can see the session on your Countly dashboard.</span></p><p><span style="font-weight: 400;">Now you are ready to track your watchOS app with Countly.</span></p><p><span style="font-weight: 400;">By the way, the session concept on watchOS is slightly different than the one on the iOS, as watchOS apps are intended for brief user interaction. So, there are two values you might need to adjust depending on your watch apps’ use cases.</span></p><ul>
<li data-list-item-id="ee823c1993298da816f2de00b40d77085">
<span style="font-weight: 400;">The first value is </span><code><span style="font-weight: 400;">updateSessionPeriod</span></code><span style="font-weight: 400;">. Its default value is </span><strong>20</strong><span style="font-weight: 400;"> seconds for watchOS and </span><strong>60</strong><span style="font-weight: 400;"> seconds for iOS. This value determines how often session updating requests will be sent to the server while the app is in use.</span>
</li>
<li data-list-item-id="e56f574ce9e133c2d56794de132a96d83">
<span style="font-weight: 400;">The second value is </span><code><span style="font-weight: 400;">eventSendThreshold</span></code><span style="font-weight: 400;">, which is </span><strong>3</strong><span style="font-weight: 400;"> for watchOS and </span><strong>10</strong><span style="font-weight: 400;"> for iOS by default. The Countly iOS SDK waits for the number of recorded unique events to reach this threshold to deliver them to the server until the next session updating kicks in. Considering the fact that Apple Watch is designed to be used for short sessions, these values generally seem appropriate. However, you can change them depending on your watchOS app’s scenario.</span>
</li>
</ul><div class="tabs">
<div class="tabs-menu">
<span class="tabs-link is-active">Objective-C</span> <span class="tabs-link">Swift</span>
</div>
<div class="tab"><pre class="wysiwyg-code-block"><code class="language-swift objectivec">config.updateSessionPeriod = 15;
config.eventSendThreshold = 1;</code></pre></div>
<div class="tab is-hidden"><pre class="wysiwyg-code-block"><code class="language-swift swift">config.updateSessionPeriod = 15
config.eventSendThreshold = 1</code></pre></div>
</div><h2 id="h_01HBKC7Y4VE93468CZWQZ42ZR5">Automatic Reference Counting (ARC)</h2><p><span style="font-weight: 400;">The Countly iOS SDK uses Automatic Reference Counting (ARC). If you are integrating the Countly iOS SDK into a non-ARC project, you should add the</span><code><span style="font-weight: 400;">-fobjc-arc</span></code><span style="font-weight: 400;"> compiler flag to all Countly iOS SDK implementation (</span><code><span style="font-weight: 400;">*.m</span></code><span style="font-weight: 400;">) files found under </span><code><span style="font-weight: 400;">Target</span></code><span style="font-weight: 400;"> &gt; </span><code><span style="font-weight: 400;">Build Phases</span></code><span style="font-weight: 400;"> &gt; </span><code><span style="font-weight: 400;">Compile Sources</span></code><span style="font-weight: 400;">.</span></p><h2 id="h_01HBKC7Y4V160K77PFR2Z7BFBJ">App Transport Security (ATS)</h2><p><span style="font-weight: 400;">With </span><strong>App Transport Security</strong><span style="font-weight: 400;"> introduced in iOS 9, connections to non-HTTPS servers which does not meet some requirements will fail with the following error: </span><code><span style="font-weight: 400;">Error: Error Domain=NSURLErrorDomain Code=-1022 "The resource could not be loaded because the App Transport Security policy requires the use of a secure connection."</span></code><span style="font-weight: 400;">. You can see details of the requirements </span><a href="https://developer.apple.com/library/prerelease/ios/releasenotes/General/WhatsNewIniOS/Articles/iOS9.html#//apple_ref/doc/uid/TP40016198-SW14"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;">. If your Countly Server instance does not meet these requirements, you can need to add the </span><code><span style="font-weight: 400;">NSAppTransportSecurity</span></code><span style="font-weight: 400;"> key into your targets' </span><code><span style="font-weight: 400;">Info.plist</span></code><span style="font-weight: 400;"> files, with </span><code><span style="font-weight: 400;">NSAllowsArbitraryLoads</span></code><span style="font-weight: 400;"> or </span><code><span style="font-weight: 400;">NSExceptionDomains</span></code><span style="font-weight: 400;"> as the value, to communicate with your Countly Server.</span></p><h2 id="h_01HBKC7Y4VMMMQKZEG5GHEQ9MD">Swift Projects</h2><p><span style="font-weight: 400;">For using Countly on Swift based projects, please ensure your Bridging Header File is configured properly for each target. Then import the </span><code><span style="font-weight: 400;">Countly.h</span></code><span style="font-weight: 400;"> file into the Bridging Header file, after which you can seamlessly use the Countly methods in your Swift projects.</span></p><p><span style="font-weight: 400;">For Notification Service Extension targets, import </span><code><span style="font-weight: 400;">CountlyNotificationService.h</span></code><span style="font-weight: 400;"> into the Bridging Header file.</span></p><p><span style="font-weight: 400;">You can view more details on how to create a Bridging Header file </span><a href="https://developer.apple.com/library/content/documentation/Swift/Conceptual/BuildingCocoaApps/MixandMatch.html#//apple_ref/doc/uid/TP40014216-CH10-ID126"><span style="font-weight: 400;">here</span></a><span style="font-weight: 400;">.</span></p><h2 id="h_01HBKC7Y4VQJPSASCN7WXJG46X">Updating the Countly iOS SDK</h2><p><span style="font-weight: 400;">Before upgrading to a new version of the Countly iOS SDK, do not forget to remove the existing files from your project first. Then, while adding the new Countly iOS SDK files again, please ensure you have chosen the targets correctly and select the "Copy items if needed" checkbox.</span></p><h2 id="h_01HBKC7Y4VB67D9DBRCV0VB6ZY">CocoaPods</h2><div class="callout callout--warning">
<p><strong>CocoaPods Support</strong></p>
<p>While the Countly iOS SDK supports integration via CocoaPods, we can not be able to help you with issues stemming from the CocoaPods itself, especially for some advanced use-cases.</p>
</div><p><span style="font-weight: 400;">You can integrate the Countly iOS SDK using CocoaPods. For more information, please see the </span><a href="https://cocoapods.org/pods/Countly"><span style="font-weight: 400;">Countly CocoaPods page</span></a><span style="font-weight: 400;">. Please ensure you have the latest version of CocoaPods and your local spec repo is updated. For Notification Service Extension targets, please ensure your Podfile uses something similar to the following sub specs:</span></p><pre class="wysiwyg-code-block"><code class="language-swift ruby">target 'MyMainApp' do
  platform :ios,'10.0'
  pod 'Countly'
end

target 'CountlyNSE' do
  platform :ios,'10.0'
  pod 'Countly/NotificationService'
end</code></pre><p>For Swift projects with Notification Service Extension, please see: <a href="https://github.com/Countly/countly-sample-ios/issues/13#issuecomment-408652426">https://github.com/Countly/countly-sample-ios/issues/13#issuecomment-408652426</a></p><p><span style="font-weight: 400;">For Crash Reporting automatic dSYM uploading, please manually add the </span><a href="https://github.com/Countly/countly-sdk-ios/blob/master/countly_dsym_uploader.sh"><span style="font-weight: 400;">dSYM uploader script</span></a><span style="font-weight: 400;"> to your project.</span></p><h2 id="h_01HBKC7Y4VWJV4GD4PCXAF6AHQ">Carthage</h2><p><span style="font-weight: 400;">You can integrate the Countly iOS SDK using Carthage, just add the following to your project's Cartfile:</span></p><pre class="wysiwyg-code-block"><code class="language-swift text">github "Countly/countly-sdk-ios"</code></pre><h2 id="h_01HBKC7Y4VDMJPDV5CE5N7S508">Swift Package Manager (SPM)</h2><p><span style="font-weight: 400;">You can integrate the Countly iOS SDK using Swift Package Manager (SPM) using https://github.com/Countly/countly-sdk-ios.git repository URL.</span></p><h1 class="anchor-heading" id="frequently-asked-questions" tabindex="-1">FAQ</h1><p>This section highlights the most frequently asked questions and any troubleshooting queries you may face while integrating the Countly iOS SDK into your iOS, watchOS, tvOS, or macOS applications.</p><h2 id="h_01HBKC7Y4VB7QTBJ2JRFYYSP6H"><span style="color: #000000;">What platforms does Countly iOS SDK support?</span></h2><p><span style="color: #000000;">Even though its official name is Countly iOS SDK, it supports all Apple platforms (macOS, tvOS, and watchOS), in addition to iOS. You can use the same SDK for all kinds of projects with different sets of features available for each platform. You can also see how to integrate it into your projects by </span><a href="https://github.com/Countly/countly-sample-ios"><span style="color: #000000;">checking our sample apps here</span></a><span style="color: #000000;">.</span></p><h2 id="h_01HBKC7Y4VYX62VRD88B8WJ94K"><span style="color: #000000;">Which features are available for each platform?</span></h2><p><span style="color: #000000;">In addition to Analytics, Events, and User Profiles features, Countly iOS SDK has Push Notifications, Crash Reporting, Auto View Tracking, Remote Config, and Star-Rating features. Availability of these features for platforms are as follows:</span></p><ul>
<li class="wysiwyg-list-color" style="--wysiwyg-list-marker-color: #000000;" data-list-item-id="e15d53938802b54a98ab3e45f03ec3bad">
<span style="color: #000000;">iOS</span><br><span style="color: #000000;"><code>Analytics</code>, <code>Custom Events</code>, <code>User Profiles</code>, <code>Push Notifications</code>, <code>Crash Reporting</code>, <code>Auto View Tracking</code>, <code>Star-Rating</code>, <code>Remote Config</code>, </span>
</li>
<li class="wysiwyg-list-color" style="--wysiwyg-list-marker-color: #000000;" data-list-item-id="e0225c66e9b423e94f16f035f0455f199">
<span style="color: #000000;">macOS</span><br><span style="color: #000000;"><code>Analytics</code>, <code>Custom Events</code>, <code>User Profiles</code>, <code>Push Notifications</code>,<code>Crash Reporting</code>, <code>Remote Config</code>, </span>
</li>
<li class="wysiwyg-list-color" style="--wysiwyg-list-marker-color: #000000;" data-list-item-id="e4d82624f846866f738bf23020a399e57">
<span style="color: #000000;">tvOS</span><br><span style="color: #000000;"><code>Analytics</code>, <code>Custom Events</code>, <code>User Profiles</code>, <code>Auto View Tracking</code>,<code>Crash Reporting</code>, <code>Remote Config</code>, </span>
</li>
<li class="wysiwyg-list-color" style="--wysiwyg-list-marker-color: #000000;" data-list-item-id="e6191331bdb8dfd9484b773becb7eb02f">
<span style="color: #000000;">watchOS</span><br><span style="color: #000000;"><code>Analytics</code>, <code>Custom Events</code>, <code>User Profiles</code>, <code>Crash Reporting</code>,<code>Remote Config</code>, </span>
</li>
</ul><h2 id="h_01HBKC7Y4VN335J3JWM7WCWS2R"><span style="color: #000000;">Can I integrate Countly iOS SDK using CocoaPods?</span></h2><p><span style="color: #000000;">We keep our <code>Countly.podspec</code> file up-to-date, so you can integrate Countly iOS SDK using CocoaPods. But, please make sure you </span><a href="https://support.count.ly/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS#cocoapods"><span style="color: #000000;">read our notes</span></a><span style="color: #000000;"> to avoid issues.</span></p><h2 id="h_01HBKC7Y4V2PA4WVMZQX2PT7ZS"><span style="color: #000000;">How can I tell which Countly iOS SDK version I am using?</span></h2><p><span style="color: #000000;">You can check for <code>kCountlySDKVersion</code> constant in Countly iOS SDK source. It is defined as <code>NSString* const kCountlySDKVersion = @"18.08";</code></span></p><h2 id="h_01HBKC7Y4VTKKM5DFAMDK4BMX4"><span style="color: #000000;">What is the difference between Default Properties and Custom Properties of User Profiles?</span></h2><p><span style="color: #000000;">User Profiles <em>(only available in Enterprise Edition)</em> has two kinds of properties: Default Properties and Custom Properties.</span></p><p><span style="color: #000000;">Default Properties are predefined fields like <code>name</code>, <code>username</code>, <code>email</code>, <code>birth year</code>, <code>organization</code>, <code>gender</code>, <code>phone number</code> and <code>profile picture</code>. They are displayed in their own place in User Profiles section. You can set them using default properties on <code>Countly.user</code> singleton ( Ex: <code>Countly.user.email = @"john@doe.com";</code> ) and record them using <code>[Countly.user save];</code> method.</span></p><p><span style="color: #000000;">Custom Properties are custom defined key-value pairs. You can set them using <code>Countly.user.custom</code> dictionary ( Ex: <code>Countly.user.custom = @{@"testkey1":@"testvalue1", @"testkey2":@"testvalue2"};</code> ) and record them using <code>[Countly.user save];</code> method as well.</span></p><p><span style="color: #000000;">In addition to this, you can use Custom Property Modifiers to set, unset or modify Custom Properties and record your changes using <code>[Countly.user save];</code> method again.</span></p><p><span style="color: #000000;">For details please see </span><a href="https://support.count.ly/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS#user-profiles"><span style="color: #000000;">User Profiles documentation</span></a><span style="color: #000000;">.</span></p><h2 id="h_01HBKC7Y4V810ZB3CPYTY03W8N"><span style="color: #000000;">How can I handle logged in and logged out users?</span></h2><p><span style="color: #000000;">When a user logs in on your app and you have a uniquely identifiable string for that user (like user ID or email address), you can use it instead of device ID to track all info afterwards, without losing all the data generated by that user so far. You can use <code>setNewDeviceID:onServer</code> method ( Ex: <code>[Countly.sharedInstance setNewDeviceID:@"user123@example.com" onServer:YES];</code> ). This will replace previously used device ID on device, and merge all existing data on server.</span></p><h2 id="h_01HBKC7Y4VJ23BSYMQH9ZRJGG1"><span style="color: #000000;">Why are events not displayed on Countly Server dashboard?</span></h2><p><span style="color: #000000;">Events are queued but not sent to server until next <code>updateSessionPeriod</code> (60 seconds by default) or <code>eventSendThreshold</code> (10 by default) is reached. So, a little delay may be expecting in displaying events on Countly Server dashboard, while still seeing session data immediately.</span></p><p><span style="color: #000000;">In addition to this, Countly iOS SDK sends previously stored requests, if any, followed by a <code>begin_session</code> request, when it starts. If your app records any events meanwhile, these events will be queued and sent to server when all previously queued requests are successfully completed.</span></p><h2 id="h_01HBKC7Y4VFAMSPCY7KNY0RH0B"><span style="color: #000000;">Is it possible to use Countly iOS SDK with another crash SDK?</span></h2><p><span style="color: #000000;">In iOS there can only be one uncaught exception handler. Even though it is possible to save the previous handler and pass the uncaught exception to the previous handler as well, it is not safe to assume that it will work in all cases. We can't know how other SDKs are implemented or whether iOS will give enough time for the all the handlers to do their work before terminating the app, hence, we advise to use Countly as the only crash handler.</span></p><h2 id="h_01HBKC7Y4VZJVZT6YB5BS4RYMZ"><span style="color: #000000;">Why are my test crashes not reported?</span></h2><p><span style="color: #000000;">If you are running your app with Xcode debugger attached while forcing a test crash, Countly iOS SDK cannot handle the crash as debugger will be intercepting. Please make sure you run your app without Xcode debugger attached.</span></p><h2 id="h_01HBKC7Y4VWN8TDYGT00YXG32A"><span style="color: #000000;">How can I manually record push notification custom button actions?</span></h2><p><span style="color: #000000;">If you have set <code>doNotShowAlertForNotifications</code> flag on initial configuration object to handle push notifications manually, you can create your own custom UI to show notification message and action buttons. For this, just implement <code>- (void) application:(UIApplication *)application didReceiveRemoteNotification:(NSDictionary *)userInfo fetchCompletionHandler:(void (^)(UIBackgroundFetchResult))completionHandler</code> method in your application's delegate. For details of handling notification manually, please see </span><a href="https://support.count.ly/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS#manually-handling-notifications"><span style="color: #000000;">Handling Notifications Manually</span></a><span style="color: #000000;"> section.</span></p><h2 id="h_01HBKC7Y4VZV1H2E792CP0HXWT"><span style="color: #000000;">How can I get rid of compiler warning "No rule to process file"?</span></h2><p><span style="color: #000000;">If you get <code>Warning: no rule to process file '../countly-sdk-ios/README.md' of type net.daringfireball.markdown for architecture arm64</code> in Xcode, it means <code>README.md</code> (and/or <code>CHANGELOG.md</code>) file is added to <code>Build Phases &gt; Compile Sources</code> in your target. Please remove <code>README.md</code> from <code>Compile Sources</code> list.</span></p><h2 id="h_01HBKC7Y4V4Z6C5K13YCXASG4V"><span style="color: #000000;">How is Countly affected by Apple's App Tracking Transparency changes?</span></h2><p><span style="color: #000000;">As Countly is not and has never been doing any tracking, it is not affected by Apple's App Tracking Transparency changes.</span></p><p><span style="color: #000000;">Definition of "tracking" by Apple's User Privacy and Data Use guidelines:</span></p><p><span style="color: #000000;">“Tracking” refers to linking data collected from your app about a particular end-user or device, such as a user ID, device ID, or profile, with Third-Party Data for targeted advertising or advertising measurement purposes, or sharing data collected from your app about a particular end-user or device with a data broker.</span></p><p><span style="color: #000000;">For further information please see </span><a href="https://developer.apple.com/app-store/app-privacy-details/"><span style="color: #000000;">App Privact Details section on Apple Developer website.</span></a></p><h2 id="h_01HBKC7Y4VHAT9V3RF25JYY01Z"><span style="color: #000000;">What is the average data size of a Countly iOS SDK request sent to Countly Server?</span></h2><p><span style="color: #000000;">While there are several types of requests that Countly iOS SDK sends to Countly Server, the most common ones are:</span></p><ul><li class="wysiwyg-list-color" style="--wysiwyg-list-marker-color: #000000;" data-list-item-id="ebe3f22c53535fc608b5619d23bb43ddf">
<span style="color: #000000;">Begin Session Request: It is sent on every app launch (and session start after coming back from the background), and it includes basic metrics.</span><br><span style="color: #000000;">An example Begin Session request (<code>498 bytes</code>) :</span>
</li></ul><pre class="wysiwyg-code-block"><code class="language-swift">http://mycountlyserver.com/i?app_key=0000000000000000000000000000000000000000
&amp;device_id=00000000-0000-0000-0000-000000000000
&amp;timestamp=1534402860000&amp;hour=16&amp;dow=5&amp;tz=540
&amp;sdk_version=18.08&amp;sdk_name=objc-native-ios
&amp;begin_session=1
&amp;metrics=%7B%22_device%22%3A%22iPhone9%2C1%22%2C%22_os%22%3A%22iOS%22%2C%22_os_version%22%3A%2211.4.1%22%2C%22_locale%22%3A%22en_JP%22%2C%22_density%22%3A%22%402x%22%2C%22_resolution%22%3A%22750x1334%22%2C%22_app_version%22%3A%221.0%22%2C%20%22_carrier%22%3A%22NTT%22%7D
</code></pre><ul><li class="wysiwyg-list-color" style="--wysiwyg-list-marker-color: #000000;" data-list-item-id="e3e7560037dcb51d6d6f027e91d664014">
<span style="color: #000000;">Update Session Request: It is sent every 60 seconds by default, but it depends on Countly iOS SDK initial configuration.</span><br><span style="color: #000000;">An example Update Session request (<code>233 bytes</code>) :</span>
</li></ul><pre class="wysiwyg-code-block"><code class="language-swift">http://mycountlyserver.com/i?app_key=0000000000000000000000000000000000000000
&amp;device_id=00000000-0000-0000-0000-000000000000
&amp;timestamp=1534402920000&amp;hour=16&amp;dow=5&amp;tz=540
&amp;sdk_version=18.08&amp;sdk_name=objc-native-ios
&amp;session_duration=60
</code></pre><ul><li class="wysiwyg-list-color" style="--wysiwyg-list-marker-color: #000000;" data-list-item-id="e49f671075585a48ead06532017ce4fbc">
<span style="color: #000000;">End Session Request: It is sent at the end of a session, when the app goes to background or terminates.</span><br><span style="color: #000000;">An example End Session request (<code>247 bytes</code>) :</span>
</li></ul><pre class="wysiwyg-code-block"><code class="language-swift">http://mycountlyserver.com/i?app_key=0000000000000000000000000000000000000000
&amp;device_id=00000000-0000-0000-0000-000000000000
&amp;timestamp=1534402956000&amp;hour=16&amp;dow=5&amp;tz=540
&amp;sdk_version=18.08&amp;sdk_name=objc-native-ios
&amp;session_duration=36
&amp;end_session=1
</code></pre><ul><li class="wysiwyg-list-color" style="--wysiwyg-list-marker-color: #000000;" data-list-item-id="e5c7f838b9a9c24ad492914db8e467866"><span style="color: #000000;">Other Requests For Events, User Details, Push Notifications, Crash Reporting, View Tracking, Feedbacks, Consents, and some other features: Countly iOS SDK sends various requests with various data sizes. Frequency and size of these requests depend on Countly iOS SDK initial configuration and your app's use cases, as well as the end user.</span></li></ul><h2 id="h_01HBKC7Y4V7W54TEHHE0ZE0MC6"><span style="color: #000000;">What data metrics are collected by Countly iOS SDK?</span></h2><p><span style="color: #000000;">Countly iOS SDK collects following metrics by default:</span></p><ul>
<li class="wysiwyg-list-color" style="--wysiwyg-list-marker-color: #000000;" data-list-item-id="e49b52471b642b34a7571bce93832a2cc"><span style="color: #000000;">Device Model</span></li>
<li class="wysiwyg-list-color" style="--wysiwyg-list-marker-color: #000000;" data-list-item-id="e0d4880953ed71a73230e1732c3a25607"><span style="color: #000000;">Screen Resolution</span></li>
<li class="wysiwyg-list-color" style="--wysiwyg-list-marker-color: #000000;" data-list-item-id="e3b5f2a94f634d96e624df0e5ac8fafbf"><span style="color: #000000;">Screen Density</span></li>
<li class="wysiwyg-list-color" style="--wysiwyg-list-marker-color: #000000;" data-list-item-id="ecce94552269d68d78b985ce6828654a3"><span style="color: #000000;">OS Name</span></li>
<li class="wysiwyg-list-color" style="--wysiwyg-list-marker-color: #000000;" data-list-item-id="eb8dc7396173b8b0da15d51b7d8b6ecf0"><span style="color: #000000;">OS Version</span></li>
<li class="wysiwyg-list-color" style="--wysiwyg-list-marker-color: #000000;" data-list-item-id="eda57e109dd2f8578f7e1943aa622ff21"><span style="color: #000000;">App Version</span></li>
<li class="wysiwyg-list-color" style="--wysiwyg-list-marker-color: #000000;" data-list-item-id="e6b1059e70cfb640f14a64ef6802a4aa1"><span style="color: #000000;">Locale Identifier</span></li>
<li class="wysiwyg-list-color" style="--wysiwyg-list-marker-color: #000000;" data-list-item-id="e03b05fba4e5c70bed5a43183cfb5eced"><span style="color: #000000;">Carrier</span></li>
</ul><p><span style="color: #000000;">Further, if Apple Watch feature is enabled: - Paired Apple Watch Presence - watchOS App Install Status</span></p><h2 id="h_01HBKC7Y4VV6ZC48399M94MA2N"><span style="color: #000000;">Why are push notification action events not reported?</span></h2><p><span style="color: #000000;">Notification action event is recorded when a user interacts with the notification and system calls <code class="c-mrkdwn__code" data-stringify-type="code">didReceiveNotificationResponse:</code> method.</span></p><div class="c-message_kit__gutter"><div class="c-message_kit__gutter__right" data-qa="message_content"><div class="c-message_kit__blocks c-message_kit__blocks--rich_text"><div class="c-message__message_blocks c-message__message_blocks--rich_text"><div class="p-block_kit_renderer" data-qa="block-kit-renderer"><div class="p-block_kit_renderer__block_wrapper p-block_kit_renderer__block_wrapper--first"><div class="p-rich_text_block" dir="auto"><div class="p-rich_text_section"><span style="color: #000000;">If you tap on the notification, but still do not get any action events, please check for the following possible problem points:</span></div></div></div></div></div></div></div></div><div class="c-virtual_list__item" id="threads_view_C1R2Y3A6R-1587640571.043600-1587729500.048800" data-qa="virtual-list-item"><div class="p-threads_view__default_background"><div class="c-message_kit__background c-message_kit__background--hovered c-message_kit__message c-message_kit__thread_message p-threads_view_reply" data-qa="message_container" data-qa-unprocessed="false" data-qa-placeholder="false"><div class="c-message_kit__hover c-message_kit__hover--hovered" data-qa-hover="true"><div class="c-message_kit__actions c-message_kit__actions--default"><div class="c-message_kit__gutter"><div class="c-message_kit__gutter__right" data-qa="message_content"><div class="c-message_kit__blocks c-message_kit__blocks--rich_text"><div class="c-message__message_blocks c-message__message_blocks--rich_text"><div class="p-block_kit_renderer" data-qa="block-kit-renderer"><div class="p-block_kit_renderer__block_wrapper p-block_kit_renderer__block_wrapper--first"><div class="p-rich_text_block" dir="auto">
<div class="p-rich_text_section"></div>
<ol>
<li class="p-rich_text_section wysiwyg-list-color" style="--wysiwyg-list-marker-color: #000000;" data-list-item-id="e239b8135dd4241e4af0167f664a0a4ca"><span style="color: #000000;">You are setting <code class="c-mrkdwn__code" data-stringify-type="code">UNUserNotificationCenter.currentNotificationCenter</code>'s delegate manually at some point, so Countly iOS SDK can not handle the notification</span></li>
<li class="p-rich_text_section wysiwyg-list-color" style="--wysiwyg-list-marker-color: #000000;" data-list-item-id="e6acef505cfe13f309ba877b4eca86415"><span style="color: #000000;"><code class="c-mrkdwn__code" data-stringify-type="code">requiresConsent</code> flag is enabled on initial config, but consent for Push Notifications feature is not granted (Note that this has nothing to do with iOS notification permission)</span></li>
<li class="p-rich_text_section wysiwyg-list-color" style="--wysiwyg-list-marker-color: #000000;" data-list-item-id="e71376d9c8af7e5ee084898cfc4dca67e"><span style="color: #000000;">Notification is not coming from Countly and it does not have any value for<span style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;"> </span><code class="c-mrkdwn__code" style="color: #000000; font-size: 15px;" data-stringify-type="code">kCountlyPNKeyNotificationID = @"i"</code><span style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">  key in it</span></span></li>
</ol>
</div></div></div></div></div></div></div></div></div></div></div></div>