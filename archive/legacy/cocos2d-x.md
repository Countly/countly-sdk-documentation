---
title: "Cocos2d-x"
id: 360038883751
url: https://support.countly.com/hc/en-us/articles/360038883751-Cocos2d-x
section: "SDK Archive"
edited_at: 2023-10-01T16:45:11Z
---

<p>Countly SDK includes necessary tools to track your application. In order to integrate SDK to your application, follow these steps.</p>
<p>For both platfforms (iOS &amp; Android), download <a href="http://github.com/countly/countly-sdk-cocos2d-x">Countly Cocos2dx SDK</a>. Then copy "/Classes/CountlySDK “ folder to “/path/to/your_project/Classes/“ folder.</p>
<h1 id="h_01HBP2026TR2851B3WAPJQAE4K">Cocos2d-x SDK integration for iOS</h1>
<ul>
<li>Add “CountlySDK/CountlyiOS” folder in your Xcode project Classes</li>
<li>Select your project in the Project Navigator &amp; select the <strong>Build Phases</strong> tab</li>
<li>Open <strong>Link Binaries With Libraries</strong> expander</li>
<li>Click the + button &amp; select CoreTelephony.framework, select <strong>Optional</strong> (instead of Required)</li>
<li>(optional) Drag and drop the added framework to the <strong>Frameworks</strong> group </li>
</ul>
<h1 id="h_01HBP2026TY1GY8BHAHMQWPSZW">Cocos2d-x SDK integration for Android</h1>
<ul>
<li>Copy "/proj.android/src/org/countly “ folder to “/path/to/your_project/proj.android/src/org" folder</li>
<li>Add following source files’ path to your project’s Android.mk</li>
</ul>
<pre><code class="cplusplus">
LOCAL_SRC_FILES := hellocpp/main.cpp \
../../Classes/CountlySDK/CountlyiOS/CountlyCplus/Countly.cpp \ ../../Classes/CountlySDK/CountlyAndroid/CountlyDeviceInfo.cpp \
../../Classes/CountlySDK/CountlyAndroid/CountlyCrashDetail.cpp \
../../Classes/CountlySDK/CountlyiOS/CountlyCplus/CountlyEvent.cpp \
../../Classes/CountlySDK/CountlyiOS/CountlyCplus/CountlyUtils.cpp \
../../Classes/CountlySDK/CountlyAndroid/CountlyExceptionHandler.cpp \
../../Classes/CountlySDK/CountlyiOS/CountlyCplus/CountlyBackTrace.cpp \
../../Classes/CountlySDK/CountlyiOS/CountlyCplus/CountlyDBManager.cpp \
../../Classes/CountlySDK/CountlyiOS/CountlyCplus/CountlyEventQueue.cpp \
../../Classes/CountlySDK/CountlyiOS/CountlyCplus/CountlyConnection.cpp \
../../Classes/CountlySDK/CountlyiOS/CountlyCplus/CountlyUserDetails.cpp \
../../Classes/CountlySDK/CountlyiOS/CountlyCplus/CountlyDeviceInfoModel.cpp \
../../Classes/CountlySDK/CountlyiOS/CountlyCplus/CountlyConnectionQueue.cpp \
../../Classes/CountlySDK/CountlyiOS/CountlyCplus/ThirdPartyLibs/Sqlite/sqlite3.c
LOCAL_C_INCLUDES := $(LOCAL_PATH)/../../Classes
LOCAL_C_INCLUDES += $(LOCAL_PATH)/../../Classes/CountlySDK/CountlyAndroid
LOCAL_C_INCLUDES += $(LOCAL_PATH)/../../Classes/CountlySDK/CountlyiOS/CountlyCplus</code></pre>
<h1 id="h_01HBP2026TRWD1Z2FWKQG037YE">Initialization</h1>
<p>In your AppDelegate.cpp, #include Countly.h and inside bool AppDelegate::applicationDidFinishLaunching() add following line: Countly::sharedInstance()-&gt;startOnCloudWithAppKey("YOUR_APP_KEY ", “<a href="https://YOUR_API_HOST">https://YOUR_API_HOST");</a></p>
<p>You can get “YOUR_APP_KEY” from County Server. Make sure you use App Key (found under Management -&gt; Applications) and not API Key or App ID. Entering API Key or App ID will not work. </p>
<p>YOUR_API_HOST is the server name that you are going to send data to. This will be <a href="https://try.count.ly">https://try.count.ly</a> if you use Countly Enterprise trial servers, or your server IP if you have installed Countly on your own servers.</p>
<h1 id="h_01HBP2026TE611HQYVX22T4N7X">Setting up custom events</h1>
<p>In all the examples below, we will be recording a purchase event. Here is a quick summary of what information each usage will provide us:</p>
<ul>
<li>Usage 1: how many times purchase event occurred.</li>
<li>Usage 2: how many times purchase event occurred + the total amount of those purchases.</li>
<li>Usage 3: how many times purchase event occurred + which countries &amp; application versions those purchases were made from.</li>
<li>Usage 4: how many times purchase event occurred + the total amount, both of which are also available segmented into countries and application versions. </li>
</ul>
<h2 id="h_01HBP2026TA011CNF2CJKHBRAP">1. Event key and count</h2>
<pre><code class="cplusplus">Countly::sharedInstance()-&gt;recordEvent("purchase");  // Default Count is 1.
Countly::sharedInstance()-&gt;recordEvent("purchase", 1);</code></pre>
<h2 id="h_01HBP2026TWHSRSNKERFYB8XYE">2. Event key, count and sum</h2>
<pre><code class="cplusplus">Countly::sharedInstance()-&gt;recordEvent("purchase", 0.99);  // Default Count is 1.
Countly::sharedInstance()-&gt;recordEvent("purchase", 0.99, 1);</code></pre>
<h2 id="h_01HBP2026T8N9FHX4J7NAB4FHA">3. Event key and count with segmentation(s)</h2>
<pre><code class="cplusplus">Map&lt;std::string, __String*&gt; segmentation;
segmentation.insert("country", __String::create("Germany"));
segmentation.insert("app_version", __String::create("1.0"));
Countly::sharedInstance()-&gt;recordEvent("purchase", segmentation);  // Default Count is 1.
Countly::sharedInstance()-&gt;recordEvent("purchase", segmentation, 1);
</code></pre>
<h2 id="h_01HBP2026T5NRS2MDAKT2QATT4">4. Event key, count and sum with segmentation(s)</h2>
<pre><code class="cplusplus">Map&lt;std::string, __String*&gt; segmentation;
segmentation.insert("country", __String::create("Germany"));
segmentation.insert("app_version", __String::create("1.0"));
Countly::sharedInstance()-&gt;recordEvent("purchase", segmentation, 0.99);  // Default Count is 1.
Countly::sharedInstance()-&gt;recordEvent("purchase", segmentation, 0.99, 1);
</code></pre>
<p>Keep in mind that there is no limit on number of segmentation key/value pairs to use. So, you can extend the above examples and use country, app_version, game_level, time_of_day and any other segmentation that will provide you valuable insights.</p>
<h1 id="h_01HBP2026TR8AVF8M80P2XSTFE">Setting up crash reports</h1>
<p>Cocos2dx SDK can be used for Countly Crash Reporting service in addition to Countly Analytics. If the only thing you need is Countly Analytics, you can skip this section.  For Countly Crash Reporting, you will have to add one more line of Countly code to your application. Inside <code>AppDelegate::applicationDidFinishLaunching()</code>method, just after the line you started Countly, add this line:</p>
<pre><code class="cplusplus">Countly::sharedInstance()-&gt;startCrashReporting()
</code></pre>
<p>The following function enables crash reporting, that will automatically catch uncaught java, objective-c and c++ exceptions. </p>
<h2 id="h_01HBP2026TPD684J5SA613HN3V">Adding a custom key-value segment to crash report</h2>
<p>You can enable crash reporting with a key/value segments to crash report. For example, which specific library or framework version you used in your app, so you can figure out if there is any correlation between specific library or other segment and crash reports. Use following function for this purpose:</p>
<pre><code class="cplusplus">Countly::sharedInstance()-&gt;startCrashReportingWithSegments(Map&lt;string, __String*&gt; segments)
</code></pre>
<p>With this code, Countly Cocos2dx SDK will generate a crash report if your application crashes due to an exception and sends it to Countly Server for further inspection. If a crash report can not be delivered to server (i.e. no internet connection, unavailable server), SDK stores the crash report locally in order to try it again later.</p>
<h2 id="h_01HBP2026T89NWXFFQPM1K0K82">Information sent to Countly servers</h2>
<p>For Cocos2dx, a crash report includes following information in addition to Countly Analytics already provides:</p>
<ul>
<li>Exception Name</li>
<li>Exception Description</li>
<li>Stack Trace</li>
<li>Used RAM</li>
<li>Total RAM</li>
<li>Used Disk</li>
<li>Total Disk</li>
<li>Battery Level</li>
<li>Device Orientation</li>
<li>Connection Type</li>
<li>OpenGL ES Version</li>
<li>JailBrake State</li>
<li>Background State</li>
<li>Time Since Launch</li>
</ul>
<h1 id="h_01HBP2026T8XNGQRNDYW2VH1JW">Setting up User Profiles</h1>
<div class="callout callout--info">
<h3 id="h_01HBP2026THD0FAARCWZ5BZVX6" class="callout__title"> </h3>
<p>This feature is available with Countly Enterprise subscription.</p>
</div>
<p>You can see detailed user information on your Countly Analytics dashboard by recording user details with following method (with user data and custom map):</p>
<pre><code class="cplusplus">Map&lt;std::string, __String*&gt; data;
  data.insert(kCLYUserName, __String::create("John Doe"));
  data.insert(kCLYUserUsername, __String::create("John"));
  data.insert(kCLYUserEmail, __String::create("johndoe@example.com"));
  data.insert(kCLYUserOrganization, __String::create("United Nations"));
  data.insert(kCLYUserPhone, __String::create("+1234567890"));
  data.insert(kCLYUserGender, __String::create("M"));
  data.insert(kCLYUserPicturePath, __String::create("photo.png "));
  data.insert(kCLYUserPicturePath, __String::create("http://example.com/photo.png"));
  data.insert(kCLYUserBirthYear, __String::create("1970"));
  
  Map&lt;std::string, __String*&gt; custom;
  custom.insert("key1", __String::create("Value1"));
  custom.insert("key2", __String::create("Value2"));
  Countly::sharedInstance()-&gt;recordUserDetails(data, custom);</code></pre>
<p>Possible keys for user data are:</p>
<table>
<tbody>
<tr>
<th>Key</th>
<th>Type</th>
<th>Description</th>
</tr>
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
<td>URL to avatar or profile picture of the user</td>
</tr>
<tr>
<td>picturePath</td>
<td>String</td>
<td>Local path to user's avatar or profile picture</td>
</tr>
<tr>
<td>gender</td>
<td>String</td>
<td>User's gender as M for male and F for female</td>
</tr>
<tr>
<td>byear</td>
<td>String</td>
<td>User's year of birth as integer</td>
</tr>
</tbody>
</table>
<p><strong>Note 1.</strong> Using "" for strings or negative number for year will effectively delete property.</p>
<p><strong>Note 2.</strong> For custom user properties, you may use any key values to be stored and displayed on your Countly backend.</p>
<p><strong>Note 3.</strong> Keys with . or $ symbols will have those symbols removed.</p>
<h1 id="h_01HBP2026T30DVPY12R9P457ST">Setting up push notifications for iOS</h1>
<p>We can say that setting up push notifications under Cocos2d-x is very similar to setting up push notifications for iOS, depicted under iOS SDK documentation. For this reason, follow those steps:</p>
<ul>
<li><a href="http://resources.count.ly/docs/countly-sdk-for-ios-and-os-x#section-acquiring-a-certificate-file-from-apple">Acquiring a certificate file from Apple</a></li>
<li><a href="http://resources.count.ly/docs/countly-sdk-for-ios-and-os-x#section-setting-app-in-countly-dashboard">Setting up application in Countly dashboard</a></li>
<li><a href="http://resources.count.ly/docs/countly-sdk-for-ios-and-os-x#section-integrating-countly-push-into-ios-app">Integrating Countly Push into iOS app</a></li>
<li><a href="http://resources.count.ly/docs/countly-sdk-for-ios-and-os-x#section-extra-features">Extra features</a></li>
</ul>
<p>For 3rd step (Integrating Countly Push into iOS app), use "#include "CountlyMessaging.h" instead of "#import "Countly.h".</p>
<h1 id="h_01HBP2026TWXMQ9HQJZVSNZ4Z4">Setting up push notifications for Android</h1>
<ul>
<li>Copy “src/proj.android/src/org/messaging" folder to "/path/to/your_project/proj.android/org"</li>
<li>Modify "Cocos2dxActivity" to "GPCocos2dxActivity" in your project MainActivity (AppActivity) class</li>
<li>Edit AndroidManifest.xml as follows:</li>
</ul>
<pre><code class="xml">&lt;application android:label="@string/app_name" android:icon="@drawable/icon"&gt;
        &lt;meta-data
            android:name="com.google.android.gms.version"
            android:value="@integer/google_play_services_version" /&gt;
&lt;activity
            android:name="org.messaging.countly.sdk.ProxyActivity"
            android:label="@string/app_name"
            android:noHistory="true"
            android:theme="@android:style/Theme.Translucent" /&gt;
        &lt;receiver
            android:name="org.messaging.countly.sdk.CountlyMessaging"
            android:permission="com.google.android.c2dm.permission.SEND" &gt;
            &lt;intent-filter&gt;
                &lt;action android:name="com.google.android.c2dm.intent.RECEIVE" /&gt;
                &lt;category android:name="ly.count.android.api" /&gt;
            &lt;/intent-filter&gt;
        &lt;/receiver&gt;
&lt;service android:name="org.messaging.countly.sdk.CountlyMessagingService" &gt;
            &lt;meta-data
                android:name="broadcast_action"
                android:value="ly.count.android.api.broadcast" /&gt;
        &lt;/service&gt;
&lt;/application&gt;
    &lt;permission android:name="com.count.ly.permission.C2D_MESSAGE"
        android:protectionLevel="signature" /&gt;
    &lt;uses-permission android:name="android.permission.INTERNET"/&gt;
    &lt;uses-permission android:name="com.google.android.c2dm.permission.RECEIVE" /&gt;
    &lt;uses-permission android:name="android.permission.GET_ACCOUNTS" /&gt;         &lt;uses-permission android:name="android.permission.WAKE_LOCK" /&gt;</code></pre>
<p>After this point, refer to Countly Android SDK documentation step by step for following chapters:</p>
<ul>
<li><a href="http://resources.count.ly/docs/countly-sdk-for-android#section-registering-at-google">Registering at Google</a></li>
<li><a href="http://resources.count.ly/docs/countly-sdk-for-android#section-setting-up-the-application-in-countly-dashboard">Setting up the application in Countly Dashboard</a></li>
</ul>
<p>Now we'll integrate Countly push features inside your Android application. For this, in your MainActivity (AppActivity) and inside <code>protected void onCreate(Bundle savedInstanceState)</code>, add the line <code>CountlyMessaging.init(this, AppActivity.class, PROJECT_NUMBER, null);</code>, where PROJECT_NUMBER is Project Number you get from Google Developers Console.</p>
<p>Now, go back to Android push notification document and read the following for <a href="http://resources.count.ly/docs/countly-sdk-for-android#section-automatic-message-handling">automatic message handling</a> and <a href="http://resources.count.ly/docs/countly-sdk-for-android#section-testing">Testing</a>.</p>