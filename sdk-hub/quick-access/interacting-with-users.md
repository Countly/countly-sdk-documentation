---
title: "Interacting with Users"
id: 21687198067484
url: https://support.countly.com/hc/en-us/articles/21687198067484-Interacting-with-Users
section: "Quick Access"
edited_at: 2026-11-30T13:34:21Z
---

# Interacting with Users

> [!NOTE]
> This integration guide includes selected snippets from the SDK spec documentation. For more detail, always check the spec documentation of your specific SDK.

Reach and engage your users directly through Countly’s interaction tools. Use Journeys to guide them with various personalized contents, Feedback Widgets to capture insights in real time, and Push Notifications to re-engage them with timely updates and offers. Together, these features help you create meaningful, targeted user experiences that drive engagement and retention.

> [!NOTE]
> The Journeys and Feedback Widgets features are available in [Countly Enterprise](https://count.ly/enterprise-edition) and as an add-on in [Flex](https://countly.com/flex).

---

### Journeys

To understand how you can leverage Journeys in your dashboard, check the guide below:

- [Journeys Explained](https://support.countly.com/hc/en-us/articles/24680249071900)

**For Web, Android, iOS, Swift, Flutter, React Native, API Call:**

To enable the Journeys feature:

**For Web:**

**Asynchronous**

```javascript
Countly.q.push(() => { Countly.content.enterContentZone(); });

// or
Countly.q.push(['content.enterContentZone']);
```

**Synchronous**

```javascript
Countly.content.enterContentZone();
```

If you require consent (`require_consent`), also give the `content` consent. From Web SDK 26.8.0, the content zone waits until it is given:

```javascript
Countly.q.push(['add_consent', 'content']);
```

**For Android:**

```java
Countly.sharedInstance().contents().enterContentZone()
```

**For iOS:**

**Objective-C**

```objectivec
[Countly.sharedInstance.content enterContentZone];
```

**Swift**

```swift
Countly.sharedInstance().content().enterContentZone();
```

**For Swift:**

```swift
Countly.shared.content.enterContentZone()
```

**For Flutter:**

```java
Countly.instance.content.enterContentZone()
```

**For React Native:**

```javascript
Countly.content.enterContentZone()
```

**For Unity:**

Not supported.

**For Java:**

Not supported.

**For API Call:**

```bash
curl --request POST \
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
  --data 'dt=DEVICE_TYPE' #[console, mobile, tablet, smarttv, wearable, embedded, desktop]
```

You should expect the responses to be:

```bash
# 200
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
}
```

**For Web, Android, iOS, Swift, Flutter, React Native:**

If you want to learn more about the feature integration and settings, have a look at the SDK documentation below:

**For Web:**

- [Content Zone](https://support.countly.com/hc/en-us/articles/360037441932#h_01JF7TA0TASABV8RSAX2PWYAZ8)

**For Android:**

- [Content Zone](https://support.countly.com/hc/en-us/articles/360037754031#h_01J7191100003PJ0HZHYR8GS5B)

**For iOS:**

- [Content Zone](https://support.countly.com/hc/en-us/articles/360037753511#h_01J7191100003PJ0HZHYR8GS5B)

**For Swift:**

- [Content Zone](https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNE3VRDTJHVCGCM3GABE)

**For Flutter:**

- [Content Zone](https://support.countly.com/hc/en-us/articles/360037944212#h_01JDHWBTSH0SJXE2NKFN1ZX45G)

**For React Native:**

- [Content Zone](https://support.countly.com/hc/en-us/articles/360037813231#h_01JJBY6PBD74SVR8X0FZ9BS6QA)

### Feedback Widgets

To understand how you can leverage Feedback Widgets in your dashboard, check the guide below:

- [Feedback Overview](https://support.countly.com/hc/en-us/articles/4652903481753)
- [Survey Campaigns](https://support.countly.com/hc/en-us/articles/30537166942620)

**For Web, Android, iOS, Swift, Flutter, React Native, API Call:**

To show a Feedback Widget according to its name, tag, ID or just the type (with no param):

**For Web:**

**Asynchronous**

```javascript
// default no param use to show first available widget
Countly.q.push(() => { Countly.feedback.showNPS(); });
Countly.q.push(() => { Countly.feedback.showSurvey(); });
Countly.q.push(() => { Countly.feedback.showRating(); });
        
// or
Countly.q.push(() => { Countly.feedback.showNPS("nameTagOrID"); });
Countly.q.push(() => { Countly.feedback.showSurvey("nameTagOrID"); });
Countly.q.push(() => { Countly.feedback.showRating("nameTagOrID"); });

// or
Countly.q.push(["feedback.showNPS", "nameTagOrID"]);
Countly.q.push(["feedback.showSurvey", "nameTagOrID"]);
Countly.q.push(["feedback.showRating", "nameTagOrID"]);
```

**Synchronous**

```javascript
// default no param use to show first available widget
Countly.feedback.showNPS();
Countly.feedback.showSurvey();
Countly.feedback.showRating();
        
// or
Countly.feedback.showNPS("nameTagOrID");
Countly.feedback.showSurvey("nameTagOrID");
Countly.feedback.showRating("nameTagOrID");
```

**For Android:**

```java
// easiest way to show first available widget
Countly.sharedInstance().feedback().presentNPS(Context context)
Countly.sharedInstance().feedback().presentRating(Context context)
Countly.sharedInstance().feedback().presentSurvey(Context context)

// or
Countly.sharedInstance().feedback().presentNPS(Context context, String nameIDorTag)
Countly.sharedInstance().feedback().presentRating(Context context, String nameIDorTag)
Countly.sharedInstance().feedback().presentSurvey(Context context, String nameIDorTag)
```

**For iOS:**

**Objective-C**

```objectivec
// easiest way to show first available widget
[Countly.sharedInstance.feedback presentNPS];
[Countly.sharedInstance.feedback presentSurvey];
[Countly.sharedInstance.feedback presentRating];

// or        
[Countly.sharedInstance.feedback presentNPS:@"nameIDorTag"];
[Countly.sharedInstance.feedback presentSurvey:@"nameIDorTag"];
[Countly.sharedInstance.feedback presentRating:@"nameIDorTag"];
```

**Swift**

```swift
// easiest way to show first available widget
Countly.sharedInstance().feedback().presentNPS()
Countly.sharedInstance().feedback().presentSurvey()
Countly.sharedInstance().feedback().presentRating()

// or
Countly.sharedInstance().feedback().presentNPS("nameIDorTag")
Countly.sharedInstance().feedback().presentSurvey("nameIDorTag")
Countly.sharedInstance().feedback().presentRating("nameIDorTag")
```

**For Swift:**

```swift
// show the first available widget
Countly.shared.feedback.presentNPS()
Countly.shared.feedback.presentSurvey()
Countly.shared.feedback.presentRating()

// or show a widget by its name, ID, or tag
Countly.shared.feedback.presentNPS("nameIDorTag")
Countly.shared.feedback.presentSurvey("nameIDorTag")
Countly.shared.feedback.presentRating("nameIDorTag")
```

**For Flutter:**

```java
Countly.instance.feedback.presentNPS([String? nameIDorTag, FeedbackCallback? feedbackCallback])
Countly.instance.feedback.presentRating([String? nameIDorTag, FeedbackCallback? feedbackCallback])
Countly.instance.feedback.presentSurvey([String? nameIDorTag, FeedbackCallback? feedbackCallback])
```

**For React Native:**

```javascript
// easiest way to show first available widget
Countly.feedback.presentNPS();
Countly.feedback.presentSurvey();
Countly.feedback.presentRating();

// or
Countly.feedback.presentNPS("nameTagOrID", () => {
  console.log("Widget shown");
}, () => {
  console.log("Widget closed");
});
Countly.feedback.presentSurvey("nameTagOrID");
Countly.feedback.presentRating("nameTagOrID");
```

**For Unity:**

Not supported.

**For Java:**

In a JavaFX application with the `ly.count.sdk:java-ui` artifact, the SDK can fetch the widget list, pick a widget, and show it in one call. The first parameter is the window the widget belongs to:

```java
CountlyWebView.presentNPS(stage, "nameTagOrID");
CountlyWebView.presentSurvey(stage, "nameTagOrID");
CountlyWebView.presentRating(stage, "nameTagOrID");
```

To show a widget in a web view of your own instead, construct its URL:

```java
String widgetUrl = Countly.instance().feedback().constructFeedbackWidgetUrl(chosenWidget);
```

**For API Call:**

```bash
curl --request POST \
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
  --data 'dow=DAYOFTHEWEEK'
```

You should expect the responses to be:

```bash
# 200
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
}
```

This call fetches all available feedback widgets from the server. The widget to be presented can be filtered from the result array.

To present a feedback widget, you can generate a URL and display it inside a WebView.

```bash
https://YOUR_SERVER/feedback/{WIDGET_TYPE}?widget_id={WIDGET_ID}&device_id={DEVICE_ID}&app_key={APP_KEY}&sdk_version={SDK_VERSION}&sdk_name={SDK_NAME}&platform={PLATFORM}&custom={"tc":1,"rw":1,"xb":1} #platform: [android, ios, web, desktop]
```

More information about feedback widgets can be found [here](https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide#01H821RTQ689TVKC3WBTZ610X7).

**For Web, Android, iOS, Swift, Flutter, React Native, Java:**

If you want to learn more about the feature integration and settings, have a look at the SDK documentation below:

**For Web:**

- [Feedback Widgets](https://support.countly.com/hc/en-us/articles/360037441932#h_01HABTQ438JABXJNTKRC4T9QXV)

**For Android:**

- [Feedback Widgets](https://support.countly.com/hc/en-us/articles/360037754031#01HC29WEYDQWW3351APKG4219Q)

**For iOS:**

- [Feedback Widgets](https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RRN4E332BBZ3TVDDPF)

**For Swift:**

- [Feedback Widgets](https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNFQ163TKXSDX07GAA4G)

**For Flutter:**

- [Feedback Widgets](https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ71TKNV8BD6Q0F4P8H)

**For React Native:**

- [Feedback Widgets](https://support.countly.com/hc/en-us/articles/360037813231#h_01HAVQNJQS2ZB1K5WM9YA34TX9)

**For Java:**

- [Feedback Widgets](https://support.countly.com/hc/en-us/articles/360037813891#01HD3Q7MES8WBFJXDP7CP6E5V2)

### Push Notifications

To understand how you can leverage Push Notifications in your dashboard, check the guide below:

- [Push Notification Introduction](https://support.countly.com/hc/en-us/articles/26412512035484)

**For Web:**

Countly Web SDK 26.8.0 and later supports web push notifications on websites served over HTTPS. Serve a copy of `countly_sw.js` (from the SDK package) on your site, by default at `/countly_sw.js`, and give the SDK the VAPID public key of your app:

**Asynchronous**

```javascript
// in your Countly init script
Countly.push_vapid_public_key = "VAPID_PUBLIC_KEY";

// in the click handler of your "Enable notifications" button, once the SDK has loaded
Countly.enable_push_notifications();
```

**Synchronous**

```javascript
Countly.init({
  app_key: "APP_KEY",
  url: "SERVER_URL",
  push_vapid_public_key: "VAPID_PUBLIC_KEY"
});

// in the click handler of your "Enable notifications" button
Countly.enable_push_notifications();
```

Browsers show the permission prompt only while handling a click or tap, so call `enable_push_notifications` directly in the click handler, not through `Countly.q`.

For Push Notification setup you should check [here](https://support.countly.com/hc/en-us/articles/360037441932#h_01M4ZQ05C809PYFR85MGEMETK9).

**For Android:**

Countly SDK supports FCM and Huawei Push Kit as push notification service providers.

```java
CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this).setProvider(Countly.CountlyMessagingProvider.FCM); // or HMS
CountlyPush.init(countlyConfigPush);
```

For Push Notification setup you should check [here](https://support.countly.com/hc/en-us/articles/360037754031-Android#h_01HAVQDM5TNGS4ZR4109W4S5TK).

**For iOS:**

**Objective-C**

```objectivec
#import "Countly.h"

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
}
```

**Swift**

```swift
func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplicationLaunchOptionsKey: Any]?) -> Bool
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
}
```

For Push Notification setup you should check [here](https://support.countly.com/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS#h_01HAVHW0RQD3WBN560GAKTB77T).

**For Swift:**

```swift
import Countly

let config = CountlyConfig(appKey: "APP_KEY", host: "https://SERVER_URL")
config.features = [.pushNotifications]
// config.pushTestMode = .development
Countly.shared.start(with: config)

// ask for the user's permission, here or later in the app
Countly.shared.push.askForNotificationPermission()
```

For the push notification setup, check [here](https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNEVMYZF3H97C1CFEYEN).

**For Flutter:**

```java
// Set messaging mode to your need before init
Countly.pushTokenType(Countly.messagingMode["TEST"]);

// This method will ask for permission, enables push notification and send push token to countly server
Countly.askForNotificationPermission();

// for handling received notification
Countly.onNotification((String notification) {
  // ...
});
```

For Push Notification setup you should check [here](https://support.countly.com/hc/en-us/articles/360037944212-Flutter#h_01H930GAQ6K5T1NRS29Z3Y8WSY).

**For React Native:**

```javascript
// set messaging mode to your need before init
countlyConfig.setPushTokenType(Countly.messagingMode.DEVELOPMENT);

// after init to ask for permission and enable the feature  
Countly.askForNotificationPermission();
```

For Push Notification setup you should check [here](https://support.countly.com/hc/en-us/articles/360037813231-React-Native-Bridge#01JJ4DBW377XGBDH1A3YZ4AYNJ).

**For Unity:**

```javascript
// set messaging mode for your need before init
.SetNotificationMode(TestMode.AndroidTestToken);
```

For Push Notification setup you should check [here](https://support.countly.com/hc/en-us/articles/360037813851-Unity#h_01HABTZ3157PQZHXH7YT210DJQ).

**For Java:**

Not supported.

**For API Call:**

Push notifications are platform-specific, and not all platforms support them. iOS, Android and web browsers are supported. To use this feature, a platform-specific token must be reported to the server (for web, `web_token` is the browser's push subscription as a URL-encoded JSON string, sent with `token_provider=WEB`):

```bash
curl --request GET \
  --url 'https://YOUR_SERVER/i?token_session=1&{android_token=ANDROID_PUSH_TOKEN or ios_token=IOS_PUSH_TOKEN or web_token=WEB_PUSH_SUBSCRIPTION_JSON&token_provider=WEB}&app_key=APP_KEY&device_id=DEVICE_ID&sdk_name=SDK_NAME&sdk_version=SDK_VERSION&av=APP_VERSION&timestamp=TIMESTAMP&hour=HOUR&dow=DAYOFTHEWEEK&tz=TIMEZONE' \
  --header 'Accept: application/json'
```

You should expect the responses to be:

```bash
# 200
{
  "result": "Success"
}
```

More information about the request calls can be found [here](https://api.count.ly/api/core/bulk/ingestion#push-cly_push_action-and-cly_push_sent) and the feature can be found [here](https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide#01H821RTQ4N0QMR49CM619Z3ZE).
