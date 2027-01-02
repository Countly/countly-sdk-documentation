---
title: "Integrate an SDK"
id: 21624628336028
url: https://support.countly.com/hc/en-us/articles/21624628336028-Integrate-an-SDK
section: "Quick Access"
edited_at: 2026-12-29T12:01:03Z
---

# Integrate an SDK

> [!NOTE]
> This integration guide includes selected snippets from the SDK spec documentation. For more detail, always check the spec documentation of your specific SDK.
>
> If an AI coding agent writes your code, give it the Countly SDK skill first. See [Integrating with an AI Coding Agent](https://support.countly.com/hc/en-us/articles/900000908046#h_01M97Q82ZDFHCQH54PDN7MYPSM).

Select an SDK:

---

### Adding SDK to Your Project

**For Web:**

To track your web pages (SPA, MPA or mobile applications that consist of HTML5 views) and browser extensions, you can use Countly Web SDK. Countly can run with all browsers that supports ECMAScript 5.

Use one of these methods to add it to your project. The CDN and the package managers give you the latest version:

**CDN**

```bash
# latest non minified
cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.js

# latest minified
cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.min.js
      
# 26.8.1 non minified
cdn.jsdelivr.net/npm/countly-sdk-web@26.8.1/lib/countly.js

# 26.8.1 minified (JSDelivr or Cloudflare)
cdn.jsdelivr.net/npm/countly-sdk-web@26.8.1/lib/countly.min.js 
# or
cdnjs.cloudflare.com/ajax/libs/countly-sdk-web/26.8.1/countly.min.js
```

**npm**

```bash
npm install countly-sdk-web
```

**yarn**

```bash
yarn add countly-sdk-web
```

**From Server**

> [!WARNING]
> The copy on your Countly Server may not be the latest version. It comes with your server release and changes only when you upgrade the server.

```bash
https://yourcountlydomain/sdk/web/countly.min.js
```

**Github**

```bash
countly.min.js
```

**For Android:**

To track your mobile Android applications you can use Countly Android SDK. Countly Android SDK requires a minimum Android version of 5.0 (API Level 21).

Add the Countly Maven repository to the `dependencyResolutionManagement` block of your `settings.gradle` file:

```java
dependencyResolutionManagement {
  repositories {
    google()
    mavenCentral()
    maven {
      url = 'https://maven.countly.com'
      content { includeGroupByRegex 'ly\\.count\\..*' }
    }
  }
}
```

Then add the Countly SDK dependency to your app's `build.gradle` file:

```java
dependencies {
  implementation 'ly.count.android:sdk:26.8.1'
}
```

Versions up to 26.1.6 are also available on Maven Central. For the Kotlin DSL and more details, see the [Android SDK documentation](https://support.countly.com/hc/en-us/articles/360037754031#h_01HAVQDM5SZRDX323EDDTNNMEF).

Additionally, ensure `INTERNET` and `ACCESS_NETWORK_STATE` permissions are set in your manifest file:

```java
<uses-permission android:name="android.permission.INTERNET"/>
<uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
```

**For iOS:**

Countly iOS SDK supports minimum `Deployment Target` **iOS 15.0** (watchOS 9.0, tvOS 15.0, macOS 12.0, visionOS 1.0). Swift Package Manager requires Xcode 15.0+, the other methods Xcode 13.0+.

Use one of these methods to add it to your project, you can use `master` branch to get latest updates easily or you can lock version to latest `26.8.1`:

**SPM**

```bash
# XCode > File > Add Packages and target the master branch or exact version
https://github.com/Countly/countly-sdk-ios.git
```

**CocoaPods**

```bash
# in Podfile, target master branch or exact version
# CocoaPods support is obsolete, so 26.1.0 is the last version published to CocoaPods
# the Git source below also gets the newer versions; to target master branch remove the :tag parameter
countly = { :git => 'https://github.com/Countly/countly-sdk-ios.git', :tag => '26.8.1' }

target 'MyApp' do
  pod 'Countly', countly
end
# pod install
```

**Carthage**

```bash
# in Cartfile, target master branch or exact version
# to target master branch remove "==" and version
github "Countly/countly-sdk-ios" == 26.8.1
```

**Github**

```bash
git submodule add https://github.com/Countly/countly-sdk-ios
# and to target exact version do steps below
cd countly-sdk-ios
git checkout 26.8.1
```

**For Swift:**

The Countly Swift SDK supports iOS and iPadOS 15.0, tvOS 15.0, watchOS 9.0, macOS 12.0, and visionOS 1.0 or later, through Swift Package Manager.

In Xcode, go to **File > Add Package Dependencies** and enter `https://github.com/Countly/countly-sdk-swift.git`, or add the package to your `Package.swift`:

```swift
.package(url: "https://github.com/Countly/countly-sdk-swift.git", from: "26.8.0")
```

**For Node:**

For server-side tracking you can use Countly NodeJS. It runs with the following Node.js versions and up:

| Node Versions |  |  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|
| ^26 | ^24 | ^22 | ^20 | ^18 | ^16 | ^14 | ^12 | ^10.12 |

Use one of these methods to add it to your project:

**npm**

```bash
npm install countly-sdk-nodejs
```

**yarn**

```bash
yarn add countly-sdk-nodejs
```

**For Flutter:**

For your Flutter applications running on Android, iOS and web you can use Countly Flutter SDK. It uses Web, Android and iOS Countly SDKs underneath so same minimum platform limitations apply. It also requires Flutter 3.16 or newer and Dart 3.2 or newer.

Add this to your project's `pubspec.yaml` file:

```yaml
dependencies:
  countly_flutter: ^26.8.0
```

Next to download the SDK:

```bash
flutter pub get
```

On Android, the SDK adds the Countly Maven repository (`https://maven.countly.com`), where the Countly Android SDK is published, to your build. If your app declares its repositories in `settings.gradle`, add the repository there yourself, as described in the [Flutter SDK documentation](https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ59MD94NK0NP68GNGT).

**For Dart:**

For pure Dart applications (CLI, server-side and other non-Flutter runtimes), use Countly Dart Core SDK.

Add this to your project's `pubspec.yaml` file:

```yaml
dependencies:
  countly_sdk_dart_core: ^26.1.0
```

Next to download the SDK:

```bash
dart pub get
```

**For React Native:**

For your React Native applications running on Android and iOS you can use Countly React Native SDK. It uses Android and iOS Countly SDKs underneath so same minimum platform limitations apply. It supports React Native 0.65 and newer, and its pod needs iOS 15.0 or newer.

Add it to your project with npm:

```bash
npm install --save countly-sdk-react-native-bridge@latest
```

For iOS, then run `pod install` in the `ios` folder of your project.

On Android, the SDK adds the Countly Maven repository (`https://maven.countly.com`), where the Countly Android SDK is published, to your build. If your app declares its repositories in `settings.gradle`, add the repository there yourself, as described in the [React Native SDK documentation](https://support.countly.com/hc/en-us/articles/360037813231#h_01HAVQNJQQY6AYCGY7TW5TR2GC).

**For HarmonyOS:**

To track your HarmonyOS NEXT applications you can use the Countly HarmonyOS SDK. The SDK requires a minimum HarmonyOS NEXT version of 5.0 (API Level 12), is written in ArkTS strict mode, and supports the Stage Model only.

The SDK is distributed as a prebuilt `.har` attached to each [GitHub Release](https://github.com/Countly/countly-sdk-hos/releases). Drop the file into your application module (for example `entry/libs/`) and reference it from your module-level `oh-package.json5`:

```json
{
  "dependencies": {
    "countly-sdk-hos": "file:./libs/countly-sdk-hos-26.1.0.har"
  }
}
```

Run `ohpm install` (or sync from DevEco Studio), then import in ArkTS:

```typescript
import { Countly, CountlyConfig } from 'countly-sdk-hos';
```

Additionally, ensure `ohos.permission.INTERNET` and `ohos.permission.GET_NETWORK_INFO` permissions are declared in your `module.json5`:

```json
{
  "module": {
    "requestPermissions": [
      { "name": "ohos.permission.INTERNET" },
      { "name": "ohos.permission.GET_NETWORK_INFO" }
    ]
  }
}
```

**For Windows:**

For your .NET applications you can use Countly Windows SDK. For included and compatible target framework list you can check [here](https://www.nuget.org/packages/Countly/).

To install the package, you can use either the NuGet Package Manager or the Package Manager Console. When you install a package, NuGet records the dependency, either in your project file or a `packages.config` file (depending on the project format).

1. In Solution Explorer, right-click **References** and choose **Manage NuGet Packages**.![image-NuGet-packages.png](https://support.countly.com/hc/article_attachments/21654551307420)
2. Choose "nuget.org" as the **Package source**, select the **Browse** tab, search for **Countly**, select that package in the list, and select **Install**:

   ![The NuGet Package Manager with Countly in the search field on the Browse tab, the package selected, and the Install button](https://support.countly.com/hc/article_attachments/32879287120028)
3. Accept any license prompts.

Or install it from the Package Manager Console:

```bash
Install-Package Countly -Version 26.12.0
```

To display feedback widgets and content in desktop applications, also add the optional `Countly.UI.WebView2` package. For details, see the [Windows SDK documentation](https://support.countly.com/hc/en-us/articles/360037754691#h_01KZZGGJWS52871J82XN17EX84).

**For Unity:**

For your Unity projects you can use Countly Unity SDK. SDK requires the .NET profile to be at least ".NET 4.x" (".NET Framework " or ".NET Standard 2.1" are acceptable targets.)

It is validated against the following platforms: Android, iOS, Windows, UWP, Linux, and Mac OSX. The SDK is also validated against the following LTS versions: 2020.X, 2021.X, 2022.X, and 2023.X.

Download the `unitypackage` from [GitHub](https://github.com/Countly/countly-sdk-unity/releases) and import it into your project.

To import the package (right click on **Assets** => **Import Package** => **Custom Package** => **Path_To_Package**) and leave all the files checked because we need to import all the files in the package.

![The Import Unity Package window with every item of the Countly folder checked, a short note on what each folder is for, and the Import button highlighted](https://support.countly.com/hc/article_attachments/32879294072348)

This SDK uses the **Newtonsoft Json** package internally and it is required for the SDK to work.

Since Unity version 2020 this package is added to your project automatically by Unity. For versions before that, (2018 and 2019) you have to install this package in the project manually.

To check whether your project has the package:

1. Go to **Window > Package Manager**. In Unity 6.1 and later, go to **Window > Package Management > Package Manager**.
2. Show the packages that are **In Project**, and look for **Newtonsoft Json**.

If it is not in the list, open the `Packages/manifest.json` file of your project. Add this line as the first entry of `"dependencies"`, and save the file:

```json
"com.unity.nuget.newtonsoft-json": "3.0.2",
```

Unity then installs the package, and it appears in the Package Manager.

**For Java:**

For server-side tracking and for your Java projects you can use Countly Java SDK. Minimum supported target version is Java 8.

Add the Countly Maven repository to the `dependencyResolutionManagement` block of your `settings.gradle` file, and keep `mavenCentral()`:

```java
dependencyResolutionManagement {
  repositories {
    mavenCentral()
    maven {
      url = 'https://maven.countly.com'
      content { includeGroupByRegex 'ly\\.count\\..*' }
    }
  }
}
```

Then add the Countly SDK dependency to your `build.gradle` file:

```java
dependencies {
  implementation "ly.count.sdk:java:26.12.0"
}
```

Or, for Maven, add the repository and the dependency to your `pom.xml` file:

```xml
<repositories>
  <repository>
    <id>countly</id>
    <url>https://maven.countly.com</url>
  </repository>
</repositories>

<dependency>
  <groupId>ly.count.sdk</groupId>
  <artifactId>java</artifactId>
  <version>26.12.0</version>
</dependency>
```

Versions up to 26.8.0 are also available on Maven Central. For the Kotlin DSL, the JavaFX UI artifact, and more details, see the [Java SDK documentation](https://support.countly.com/hc/en-us/articles/360037813891#h_01HABV0K6BZ251ANK02RZK3Z5H).

**For C++:**

Countly C++ SDK has been designed to work with very few dependencies in order to run on most platforms. To build this SDK, you need:

- C++ compiler with C++14 support
- libcurl (with openssl) and its headers if you are on *nix
- cmake >= 3.13

First, clone the repository with its submodules:

```bash
git clone --recursive https://github.com/Countly/countly-sdk-cpp
# if needed:
# git submodule update --init --recursive
```

If you want to use SQLite to store session data persistently, build sqlite:

```text
# assuming we are on project root
cd vendor/sqlite
cmake -D BUILD_SHARED_LIBS=ON -B build . # out of source build, we don't like clutter :)
# we define `BUILD_SHARED_LIBS` because sqlite's cmake file compiles statically by default for some reason
cd build
make # you might want to add something like -j8 to parallelize the build process
```

The cmake build flow is pretty straightforward:

```text
# assuming we are on project root again
ccmake -B build . # this will launch a TUI, configure the build as you see fit
cd build
make
```

In case you would also need to install the built library, check for more information [here](https://support.countly.com/hc/en-us/articles/4416163384857#h_01HABV267WA5KC2F54SAK5YC1F).

Build with the option `COUNTLY_BUILD_TESTS` and `COUNTLY_BUILD_SAMPLE`**ON** to build executables to run the tests and the sample app. Also set the `COUNTLY_USE_SQLITE`**ON** to use SQLite in your project.

```text
cmake -DCOUNTLY_BUILD_SAMPLE=ON -DCOUNTLY_BUILD_TESTS=ON -DCOUNTLY_USE_SQLITE=ON -B build . # or do it interactively with cmake
cd build
make ./countly-tests   # run unit test
make ./countly-sample  # run sample app
```

**For GTM:**

For your Google Tag Manager projects you can use Countly GTM SDK.

You can reach the Countly SDK template in your Google Tag Manager container through:

```text
Workspace > Tags > New > Tag Configuration > Community Template Gallery > Countly Analytics
```

Another method to get the SDK template is to add it manually after downloading it from the Git repo [here](https://github.com/Countly/countly-sdk-gtm). You can either download it as a zip file and extract its content:

```text
Code > Download ZIP
```

or you can clone the repo and reach files directly:

```bash
git clone https://github.com/Countly/countly-sdk-gtm.git
```

After you should import the `template.tpl` file you have downloaded to your container through:

```text
Workspace > Templates > New > Import
```

Now it should be available at:

```text
Workspace > Tags > New > Tag Configuration > Countly Analytics
```

**For API Call:**

If none of our SDK offerings is suitible for your projects you can still feed data to your server with custom API calls. In this method you will not need any installation. You can directly read other Quick Access documents to see how to send data.

### Initializing the SDK

**For Web, Android, iOS, Swift, Node, Flutter, Dart, React Native, HarmonyOS, Windows, Unity, Java, C++, GTM:**

> [!NOTE]
> Below you would need to replace `APP_KEY` and `SERVER_URL` values. Please check [here](https://support.countly.com/hc/en-us/articles/900000908046-Getting-Started-with-SDKs#h_01HABSX9KX44C9SF48WRPQNCP3) for more information on how to acquire them.

**For Web:**

When embedding directly into your website you can use Countly Web SDK synchronously or asynchronously. Asynchronous usage would work without blocking content loading. This would also allow you to use Countly while the Countly script has not yet been loaded. This can be done by pushing function calls into the **Countly.q** queue, which SDK will execute after it is initialized. If you are using a framework then sync method is preferred. With the HTML (Recommended) loader, call the SDK methods directly, as in the Synchronous examples of the other Quick Access guides: the **Countly.q** queue belongs to the HTML (Async) snippet.

**HTML (Recommended)**

```javascript
<script type='text/javascript'>
  (function(l,t){function y(c){return function(){p.push([c].concat(Array.prototype.slice.call(arguments,0)));return d}}function u(c,a,e){e=y(e||a);e.__isCountlyStub=!0;c[a]=e}function z(c){if(!v&&!m){m=!0;var a=t.createElement("script");a.type="text/javascript";a.async=!0;a.src=c;a.crossOrigin="anonymous";a.onload=function(){v=!0;m=!1;var h=l.Countly;h&&"function"===typeof h.init&&h.init(w||{});h=l.Countly;var x=p.slice();p=[];for(var q=0;q<x.length;q++){var b=x[q],f=h,A=b.slice(1);b=b[0].split(".");
  for(var r=0;r<b.length-1;r++)f=f&&f[b[r]];b=b[b.length-1];b=f&&f[b];"function"!==typeof b||b.__isCountlyStub||b.apply(f,A||[])}};a.onerror=function(){m=!1;console.error("Countly loader failed to load SDK from:",c)};var e=t.getElementsByTagName("script")[0];e.parentNode.insertBefore(a,e)}}var d=l.Countly||(l.Countly={}),p=[],m=!1,v=!1,w=null;d.__clyBootstrap={version:"1.0.0",name:"countly-unified-loader"};for(var n="track_sessions track_pageview track_performance add_event user_details track_errors track_forms track_clicks track_scrolls track_links recordError change_id set_id uploadUserProfilePicture add_consent remove_consent group_features opt_in opt_out begin_session end_session session_duration start_event end_event track_view add_log log_error report_trace enable_offline_mode disable_offline_mode attempt_to_send_stored_requests fetch_remote_config enrollUserToAb recordDirectAttribution collect_from_forms collect_from_facebook get_available_feedback_widgets getFeedbackWidgetData present_feedback_widget reportFeedbackWidgetManually recordRatingWidgetWithID content.enterContentZone content.refreshContentZone content.exitContentZone content.setGlobalContentSegmentation content.setTheme feedback.showNPS feedback.showSurvey feedback.showRating userData.set userData.set_once userData.increment userData.increment_by userData.multiply userData.max userData.min userData.push userData.push_unique userData.pull userData.unset userData.save enable_push_notifications disable_push_notifications record_push_action set_push_notification_listener".split(" "),
  k=0;k<n.length;k++){var g=n[k].split(".");2===g.length?(d[g[0]]=d[g[0]]||{},u(d[g[0]],g[1],n[k])):u(d,g[0],n[k])}d.init=function(c,a){"object"===typeof c&&(a=c||{},c=a.app_key);a=a||{};c&&(a.app_key=c);for(var e in a)Object.prototype.hasOwnProperty.call(a,e)&&(d[e]=a[e]);"YOUR_APP_KEY"!==d.app_key&&"https://your.server.ly"!==d.url||console.warn("Please do not use default set of app key and server url");w=a;z(d.sdk_url||"https://cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.min.js");return d}})(window,
  document);

  Countly.init("YOUR_APP_KEY", {
    url: "https://YOUR_SERVER_URL",
  });
</script>
```

**Frameworks**

```javascript
import Countly from "countly-sdk-web";

window.Countly = Countly;
Countly.init({
  app_key: "APP_KEY",
  url: "SERVER_URL"
});
```

**HTML (Async)**

```javascript
<!--inside <head></head>-->
<script type='text/javascript'>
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
</script>
```

**HTML (Sync)**

```javascript
<!--inside <head></head>-->
<script type='text/javascript' src='https://cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.min.js'></script>
<script type='text/javascript'>

Countly.init({
  app_key: "APP_KEY",
  url: "SERVER_URL"
});
</script>
```

**For Android:**

Before you can use any functionality, you have to initialize the SDK. That can be done either in your `Application` subclass (strongly recommended), or from your main activity `onCreate` method.

The shortest way to init the SDK is with this call:

```java
Countly.sharedInstance().init(new CountlyConfig(this, APP_KEY, SERVER_URL));
```

**For iOS:**

In your application delegate, import `Countly.h`, and add the following lines at the beginning inside `application:didFinishLaunchingWithOptions:`

**Objective-C**

```objectivec
#import "Countly.h"

- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary *)launchOptions
{
  CountlyConfig* config = CountlyConfig.new;
  config.appKey = @"APP_KEY";
  config.host = @"SERVER_URL";
  [Countly.sharedInstance startWithConfig:config];

  // your code

  return YES;
}
```

**Swift**

```swift
func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplicationLaunchOptionsKey: Any]?) -> Bool
{
  let config: CountlyConfig = CountlyConfig()
  config.appKey = "APP_KEY"
  config.host = "SERVER_URL"
  Countly.sharedInstance().start(with: config)
  
  // your code

  return true
}
```

**Note:** Make sure you start Countly iOS SDK on the main thread.

**For Swift:**

Import `Countly` and start the SDK as early as possible, on the main thread, for example in `application(_:didFinishLaunchingWithOptions:)` or in the initializer of your SwiftUI `App`:

```swift
import Countly

let config = CountlyConfig(appKey: "APP_KEY", host: "SERVER_URL")
Countly.shared.start(with: config)
```

**For Node:**

Import and initialize the SDK:

```javascript
var Countly = require('countly-sdk-nodejs');

Countly.init({
  app_key: "APP_KEY",
  url: "SERVER_URL"
});
```

**For Flutter:**

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);

Countly.initWithConfig(config).then((value){
  // handle extra SDK logic if needed
});
```

**For Dart:**

```java
import 'package:countly_sdk_dart_core/countly_sdk_dart_core.dart';

final config = CountlyConfig(
    appKey: 'APP_KEY',
    serverUrl: 'SERVER_URL',
);

final sdk = await Countly.init(config);
await sdk.consents.giveConsent();
```

**For React Native:**

Your main app component's `componentDidMount`method may be a good place for initialization:

```javascript
import Countly from 'countly-sdk-react-native-bridge';
import CountlyConfig from 'countly-sdk-react-native-bridge/CountlyConfig';

const countlyConfig = new CountlyConfig("SERVER_URL", "APP_KEY");
await Countly.initWithConfig(countlyConfig);
```

**For HarmonyOS:**

Before you can use any functionality, you have to initialize the SDK. That can be done either in your `AbilityStage` subclass (strongly recommended), or from your main `UIAbility`'s `onCreate` method.

The shortest way to init the SDK is with this call:

```typescript
await Countly.initShared(new CountlyConfig(this.context, SERVER_URL, APP_KEY));
```

**For Windows:**

The shortest way to initialize the SDK is with this call:

```csharp
CountlyConfig cc = new CountlyConfig();
cc.serverUrl = "SERVER_URL";
cc.appKey = "APP_KEY";

Countly.Instance.Init(cc);
```

**For Unity:**

The shortest way to initialize the SDK is with this code snippet:

```csharp
string appKey = "APP_KEY";
string serverUrl = "SERVER_URL";

CountlyConfiguration config = new CountlyConfiguration(appKey, serverUrl);
Countly.Instance.Init(config);
```

**For Java:**

The shortest way to initialize the SDK is with this code snippet:

```java
File targetFolder = new File("d:\\__COUNTLY\\java\\");

Config config = new Config("SERVER_URL", "APP_KEY", targetFolder);
Countly.instance().init(config);
```

**For C++:**

The shortest way to initialize the SDK is with this code snippet:

```text
cly::Countly& countly = cly::Countly::getInstance();
countly.start("APP_KEY", "SERVER_URL", 443, true);
```

**For GTM:**

The first thing you should be doing with the SDK template is to initialize the SDK as soon as possible on your web page by selecting a proper trigger. `Initialization` trigger is a good candidate for this. For SDK initialization the template offers the action `Initialize the SDK` in the drop down menu:

![The Initialize the SDK action of the GTM template with the server URL, the app key, and the tracking options](https://support.countly.com/hc/article_attachments/32879293971356)

**For API Call:**

In this method you will not need to initialize an SDK. You can directly read other Quick Access documents to see how to send data.

> [!NOTE]
> You can check our REST API reference from [here](https://api.count.ly/api/core/bulk/ingestion) for a headstart before reading other documentation.

**For Web, Android, iOS, Swift, Node, Flutter, Dart, React Native, HarmonyOS, Windows, Unity, Java, C++, GTM:**

> [!NOTE]
> If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from [here](https://support.countly.com/hc/en-us/articles/21273428876700-How-to-Validate-Your-Countly-SDK-Integration).

If you want to learn more about the feature integration and settings, have a look at the SDK documentation below:

**For Web:**

- [SDK Integration](https://support.countly.com/hc/en-us/articles/360037441932#h_01HABTQ436ACJV96Q5P2MMNGWZ)

**For Android:**

- [SDK Integration](https://support.countly.com/hc/en-us/articles/360037754031#h_01HAVQDM5SZRDX323EDDTNNMEF)

**For iOS:**

- [SDK Integration](https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RNNZT7742WNX46GS1R)

**For Swift:**

- [SDK Integration](https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBND86PE8FFTH23WNSRPK)

**For Node:**

- [SDK Integration](https://support.countly.com/hc/en-us/articles/360037442892#h_01HABTSEDFXYDEN0QDRY7DEVR7)

**For Flutter:**

- [SDK Integration](https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ59MD94NK0NP68GNGT)

**For Dart:**

- [SDK Integration](https://support.countly.com/hc/en-us/articles/25623697635356#h_01H930GAQ59MD94NK0NP68GNGT)

**For React Native:**

- [SDK Integration](https://support.countly.com/hc/en-us/articles/360037813231#h_01HAVQNJQQY6AYCGY7TW5TR2GC)

**For HarmonyOS:**

- [SDK Integration](https://support.countly.com/hc/en-us/articles/27089854037276#h_01HND_ADDSDK)

**For Windows:**

- [SDK Integration](https://support.countly.com/hc/en-us/articles/360037754691#h_01HABTXQF7822Y2MQ0PHE8ARYH)

**For Unity:**

- [SDK Integration](https://support.countly.com/hc/en-us/articles/360037813851#h_01HABTZ314WVHKW01D3RTT1RYX)

**For Java:**

- [SDK Integration](https://support.countly.com/hc/en-us/articles/360037813891#h_01HABV0K6BZ251ANK02RZK3Z5H)

**For C++:**

- [SDK Integration](https://support.countly.com/hc/en-us/articles/4416163384857#AddingTheSdkToTheProject)

**For GTM:**

- [SDK Integration](https://support.countly.com/hc/en-us/articles/26404933988121#h_01HABTQ436ACJV96Q5P2MMNGWZ)
