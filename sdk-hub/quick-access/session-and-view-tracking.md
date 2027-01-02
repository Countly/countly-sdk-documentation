---
title: "Session and View Tracking"
id: 21670583492124
url: https://support.countly.com/hc/en-us/articles/21670583492124-Session-and-View-Tracking
section: "Quick Access"
edited_at: 2026-12-28T08:34:41Z
---

# Session and View Tracking

> [!NOTE]
> This integration guide includes selected snippets from the SDK spec documentation. For more detail, always check the spec documentation of your specific SDK.

A Session is a timeframe that should indicate the screen time of your user and a View is a way to indicate which page or section of your application your user is seeing on your application.

---

### Sessions

Automatic Sessions are when SDK detects the screen time of the user and automatically reports it to your server. Manual Sessions are when you start, update or end a Session as you see fit.

To see where the Session data you send appears in Countly, check the guide below:

- [Users Overview](https://support.countly.com/hc/en-us/articles/4431589003545#h_01HAWAJ8QMNEZJAT1QD8VM2TE4)
- [Active Profiles](https://support.countly.com/hc/en-us/articles/30024164444060)

#### Automatic Sessions

**For Web:**

Call after initialization:

**Asynchronous**

```javascript
Countly.q.push(['track_sessions']);
```

**Synchronous**

```javascript
Countly.track_sessions();
```

**For Android:**

If Application class is provided during init you can omit these step as SDK would automatically start tracking sessions. If not, after the initialization, you'll need to add the following calls to all your activities.

- Call `Countly.sharedInstance().onStart(this)` in onStart, where `this` is a link to the current Activity.
- Call `Countly.sharedInstance().onStop()` in onStop.
- Call `Countly.sharedInstance().onConfigurationChanged(newConfig)` in onConfigurationChanged if you want to track the orientation changes.

**For iOS:**

Automatic Session Tracking is enabled by default.

**For Swift:**

Automatic Session Tracking is enabled by default.

**For Node:**

Not supported.

**For Flutter:**

Automatic Session Tracking is enabled by default.

**For React Native:**

Automatic Session Tracking is enabled by default.

**For Windows:**

Not supported.

**For Unity:**

Automatic Session Tracking is enabled by default.

**For Java:**

Not supported.

**For C++:**

Automatic Session Tracking is enabled by default.

**For GTM:**

Automatic sessions can be enabled from initialization template:

![The Initialize the SDK action of the GTM template with the server URL, the app key, and the tracking options](https://support.countly.com/hc/article_attachments/32879255046940)

**For Dart:**

Not supported.

**For API Call:**

Not applicable.

**For HarmonyOS:**

Automatic Session Tracking is enabled by default.

#### Manual Sessions

**For Web:**

Only use the methods below if you aren’t planning on using the automatic session tracking and set the `use_session_cookie` setting to false during init for more granular control of the session.

SDK will automatically report elapsed session duration with 60 seconds intervals (this can be modified during init with `session_update` config option).

**Asynchronous**

```javascript
Countly.q.push(['begin_session']);
Countly.q.push(['end_session']);
```

**Synchronous**

```javascript
Countly.begin_session();
Countly.end_session();
```

**For Android:**

```java
// during init
config.enableManualSessionControl();

//after init
Countly.sharedInstance().sessions().beginSession();
Countly.sharedInstance().sessions().updateSession();
Countly.sharedInstance().sessions().endSession();
```

**For iOS:**

**Objective-C**

```objectivec
// during init
config.manualSessionHandling = YES;

// after init
[Countly.sharedInstance beginSession];
[Countly.sharedInstance updateSession];
[Countly.sharedInstance endSession];
```

**Swift**

```swift
// during init
config.manualSessionHandling = true

// after init        
Countly.sharedInstance().beginSession()
Countly.sharedInstance().updateSession()
Countly.sharedInstance().endSession()
```

**For Swift:**

```swift
// during init
config.manualSessionHandling = true

// after init
Countly.shared.sessions.beginSession()
Countly.shared.sessions.updateSession()
Countly.shared.sessions.endSession()
```

**For Node:**

```javascript
Countly.begin_session(true);
Countly.session_duration(seconds);
Countly.end_session(seconds);
```

**For Flutter:**

```java
// during init
config.enableManualSessionHandling();

// after init
Countly.instance.sessions.beginSession();
Countly.instance.sessions.updateSession();
Countly.instance.sessions.endSession();
```

**For React Native:**

```javascript
const countlyConfig = new CountlyConfig("SERVER_URL", "APP_KEY");
countlyConfig.enableManualSessionControl();
// Optional hybrid mode:
// countlyConfig.enableManualSessionControlHybridMode();

await Countly.initWithConfig(countlyConfig);

await Countly.sessions.beginSession();
await Countly.sessions.updateSession();
await Countly.sessions.endSession();
```

**For Windows:**

```csharp
Countly.Instance.SessionBegin();
Countly.Instance.SessionEnd();
Countly.Instance.SessionUpdate(elapsedTime);
```

**For Unity:**

Not supported.

**For Java:**

```csharp
Countly.session().begin();
Countly.session().end();
Countly.session().update()
```

**For C++:**

```cpp
# during init
cly::Countly::getInstance().enableManualSessionControl();

# later
cly::Countly::getInstance().beginSession();
cly::Countly::getInstance().updateSession();
cly::Countly::getInstance().endSession();
```

**For GTM:**

Not supported.

**For Dart:**

Not supported.

**For API Call:**

To begin a Session

```bash
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --header 'Accept: application/json' \
  --header 'Content-Type: application/x-www-form-urlencoded' \
  --data 'begin_session=1' \
  --data 'app_key=APP_KEY' \
  --data 'device_id=DEVICE_ID' \
  --data 'timestamp=TIMESTAMP' \
  --data 'hour=HOUR' \
  --data 'dow=DAYOFTHEWEEK' \
  --data 'tz=TIMEZONE'
```

To end a Session

```bash
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --header 'Accept: application/json' \
  --header 'Content-Type: application/x-www-form-urlencoded' \
  --data 'end_session=1' \
  --data 'session_duration=DURATION' \
  --data 'app_key=APP_KEY' \
  --data 'device_id=DEVICE_ID' \
  --data 'timestamp=TIMESTAMP' \
  --data 'hour=HOUR' \
  --data 'dow=DAYOFTHEWEEK' \
  --data 'tz=TIMEZONE'
```

To inform Session duration (for live data)

```bash
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --header 'Accept: application/json' \
  --header 'Content-Type: application/x-www-form-urlencoded' \
  --data 'session_duration=DURATION' \
  --data 'app_key=APP_KEY' \
  --data 'device_id=DEVICE_ID' \
  --data 'timestamp=TIMESTAMP' \
  --data 'hour=HOUR' \
  --data 'dow=DAYOFTHEWEEK' \
  --data 'tz=TIMEZONE'
```

**For HarmonyOS:**

```typescript
// during init
config.sessions.enableManualControl();

// after init
const sessions = Countly.sharedInstance().sessions;
await sessions.beginSession();
await sessions.updateSession();
await sessions.endSession();
```

**For Web, Android, iOS, Swift, Node, Flutter, React Native, Windows, Unity, Java, C++, GTM, HarmonyOS:**

If you want to learn more about the feature integration and settings, have a look at the SDK documentation below:

**For Web:**

- [Sessions](https://support.countly.com/hc/en-us/articles/360037441932#h_01HABTQ437NA2XTXAMAXSQ9MD5)

**For Android:**

- [Sessions](https://support.countly.com/hc/en-us/articles/360037754031#h_01HAVQDM5T14975HJ27TKPN43E)

**For iOS:**

- [Sessions](https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RPNX1XDJN28R04FAW0)

**For Swift:**

- [Sessions](https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNDY72WVJRJNDSZJHRVV)

**For Node:**

- [Sessions](https://support.countly.com/hc/en-us/articles/360037442892#h_01HABTSEDFMAR3E3AT8DGSRZ98)

**For Flutter:**

- [Sessions](https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ5AHF46JK3WQ9Y7M01)

**For React Native:**

- [Sessions](https://support.countly.com/hc/en-us/articles/360037813231#h_01H930GAQ5AHF46JK3WQ9Y7M01)

**For Windows:**

- [Sessions](https://support.countly.com/hc/en-us/articles/360037754691#h_01HABTXQF9T19CW94K1JKR0T4S)

**For Unity:**

- [Sessions](https://support.countly.com/hc/en-us/articles/360037813851#h_01HABTZ315HHZYGQ0HX865WJ5M)

**For Java:**

- [Sessions](https://support.countly.com/hc/en-us/articles/360037813891#h_01HABV0K6C1HY4JZZHKT5A83DD)

**For C++:**

- [Sessions](https://support.countly.com/hc/en-us/articles/4416163384857#h_01HABV267VFHP206YEJ9RMAEDQ)

**For GTM:**

- [Sessions](https://support.countly.com/hc/en-us/articles/26404933988121#h_01HHNRWK1D3WCXZW2H3WQKGX42)

**For HarmonyOS:**

- [Sessions](https://support.countly.com/hc/en-us/articles/27089854037276#h_01HND_SESSIONS)

### Views

Automatic Views are when SDK detects a page change happens and automatically reports this to your server. Manual Views are when you decide a View starts and when it ends (by starting a new View.)

To understand how you can leverage Views in your dashboard, check the guide below:

- [Views](https://support.countly.com/hc/en-us/articles/4431589003545#h_01HAWAJ8QP89XMBYDBPWBPQ14C)
- [Views](https://support.countly.com/hc/en-us/articles/30020293856156)

#### Automatic Views

**For Web:**

Putting this directly after init would record the page SDK was initialized

**Asynchronous**

```javascript
Countly.q.push(['track_pageview']);
```

**Synchronous**

```javascript
Countly.track_pageview();
```

**For Android:**

```java
config.enableAutomaticViewTracking();
```

**For iOS:**

**Objective-C**

```objectivec
config.enableAutomaticViewTracking = YES;
```

**Swift**

```swift
config.enableAutomaticViewTracking = true
```

**For Swift:**

```swift
config.enableAutomaticViewTracking = true
```

**For Node:**

Not supported.

**For Flutter:**

Not supported.

**For React Native:**

```javascript
const countlyConfig = new CountlyConfig("SERVER_URL", "APP_KEY");
countlyConfig.enableAutomaticViewTracking();
// Optional:
countlyConfig.setAutomaticViewTrackingExclusionList(["ModalView"]);

await Countly.initWithConfig(countlyConfig);
```

**For Windows:**

Not supported.

**For Unity:**

Not supported.

**For Java:**

Not supported.

**For C++:**

Not supported.

**For GTM:**

Automatic views can be enabled from initialization template:

![The Initialize the SDK action of the GTM template with the server URL, the app key, and the tracking options](https://support.countly.com/hc/article_attachments/32879255046940)

**For Dart:**

Not supported.

**For HarmonyOS:**

```typescript
config.views.enableAutomaticViewTracking();
```

**For API Call:**

Not supported.

#### Manual Views

**For Web:**

**Asynchronous**

```javascript
Countly.q.push(['track_pageview', "View Name", null, {"custom key":"custom value"}]);
```

**Synchronous**

```javascript
Countly.track_pageview("View Name", null, {"custom key":"custom value"});
```

**For Android:**

```java
Map<String, Object> segmentation = new ConcurrentHashMap<>();
segmentation.put("custom key", "custom value");
    
Countly.sharedInstance().views().startAutoStoppedView("View Name", segmentation);
```

**For iOS:**

**Objective-C**

```objectivec
[Countly.sharedInstance.views startAutoStoppedView:@"View Name" segmentation:@{@"custom key": @"custom value"}];
```

**Swift**

```swift
Countly.sharedInstance().views().startAutoStoppedView("View Name", segmentation: ["custom key": "custom value"])
```

**For Swift:**

```swift
Countly.shared.views.startAutoStoppedView("View Name", segmentation: ["custom key": "custom value"])
```

**For Node:**

```javascript
Countly.track_view("View Name", {"custom key":"custom value"});
```

**For Flutter:**

```java
Map<String, Object> segmentation = {"custom key": "custom value"};

final String? anotherViewID = Countly.instance.views.startAutoStoppedView("View Name", segmentation);
```

**For React Native:**

```javascript
const viewSegmentation = {"custom key": "custom value"};

const autoStoppedViewID = await Countly.views.startAutoStoppedView("View Name", viewSegmentation);

const manualViewID = await Countly.views.startView("Another View", viewSegmentation);
await Countly.views.stopViewWithID(manualViewID);
```

**For Windows:**

```csharp
Countly.Instance.RecordView("View Name");
```

**For Unity:**

```csharp
Dictionary<string, object> viewSegmentation = new Dictionary<string, object>();
viewSegmentation.Add("custom key", "custom value");

Countly.Instance.Views.StartAutoStoppedView("View Name", viewSegmentation);
```

**For Java:**

```java
Map<String, Object> viewSegmentation = new HashMap<>();
viewSegmentation.put("custom key", "custom value");

String viewID = Countly.instance().views().startAutoStoppedView("View Name", viewSegmentation);
```

**For C++:**

```cpp
std::map<std::string, std::string> segmentation = {
  {"custom key", "custom value"} 
};

std::string& viewID = cly::Countly::getInstance().views().openView("View Name", segmentation);
```

**For GTM:**

Not supported.

**For Dart:**

```java
final sdk = Countly.defaultInstance!;

await sdk.views.startAutoStoppedView(
  'View Name',
  segmentation: {'custom key': 'custom value'},
);

await sdk.views.endActiveView();
```

**For HarmonyOS:**

```typescript
const views = Countly.sharedInstance().views;
const viewSegmentation: Record<string, string> = { 'custom key': 'custom value' };

// Auto-stopped (ends when another view starts)
await views.startAutoStoppedView('View Name', viewSegmentation);

// Manual view, end explicitly
const id = await views.startView('Another View', viewSegmentation);
await views.stopViewWithID(id!, viewSegmentation);
// or stop by name:
// await views.stopViewWithName('Another View', viewSegmentation);
```

**For API Call:**

To start a View:

```bash
curl --request POST \
--url "https://YOUR_SERVER/i" \
--header "Accept: application/json" \
--header "Content-Type: application/x-www-form-urlencoded" \
--data "app_key=APP_KEY" \
--data "device_id=DEVICE_ID" \
--data "timestamp=TIMESTAMP" \
--data "hour=HOUR" \
--data "dow=DAYOFTHEWEEK" \
--data "tz=TIMEZONE" \
--data "events=[{\"key\":\"[CLY]_view\",\"count\":1,\"segmentation\":{\"name\":\"VIEW_NAME\",\"visit\":1,\"view\":\"END_POINT\",\"domain\":\"DOMAIN\"},\"timestamp\":TIMESTAMP,\"hour\":HOUR,\"dow\":DAYOFTHEWEEK}]"
```

To end that View:

```bash
curl --request POST \
--url "https://YOUR_SERVER/i" \
--header "Accept: application/json" \
--header "Content-Type: application/x-www-form-urlencoded" \
--data "app_key=APP_KEY" \
--data "device_id=DEVICE_ID" \
--data "timestamp=TIMESTAMP" \
--data "hour=HOUR" \
--data "dow=DAYOFTHEWEEK" \
--data "tz=TIMEZONE" \
--data "events=[{"key":"[CLY]_view","count":1,"dur":DURATION,"segmentation":{"name":"VIEW_NAME"},"timestamp":TIMESTAMP,"hour":HOUR,"dow":DAYOFTHEWEEK}]"
```

**For Web, Android, iOS, Swift, Node, Flutter, React Native, Windows, Unity, Java, C++, GTM, Dart, HarmonyOS:**

If you want to learn more about the feature integration and settings, have a look at the SDK documentation below:

**For Web:**

- [View Tracking](https://support.countly.com/hc/en-us/articles/360037441932#h_01HABTQ437CAD08ESRK6RMJ2FG)

**For Android:**

- [View Tracking](https://support.countly.com/hc/en-us/articles/360037754031#h_01HAVQDM5T4KYTSDG1BQ41WDM1)

**For iOS:**

- [View Tracking](https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RPKXBCWY438V198Q6A)

**For Swift:**

- [View Tracking](https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNEB83HQKFY4Y5HEHYFN)

**For Node:**

- [View Tracking](https://support.countly.com/hc/en-us/articles/360037442892#h_01HABTSEDGBS3Z9EX21HVYSCVS)

**For Flutter:**

- [View Tracking](https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ6R8N0G7CAPDJ60AN0)

**For React Native:**

- [View Tracking](https://support.countly.com/hc/en-us/articles/360037813231#h_01HAVQNJQR7VTSADNK0KZGAE8H)

**For Windows:**

- [View Tracking](https://support.countly.com/hc/en-us/articles/360037754691#h_01HABTXQF9CRMPFGV4SVBTDZ7A)

**For Unity:**

- [View Tracking](https://support.countly.com/hc/en-us/articles/360037813851#h_01HABTZ315E40XEHJHRMQMW0J6)

**For Java:**

- [View Tracking](https://support.countly.com/hc/en-us/articles/360037813891#h_01HD1EJB1JHW9PJSSQDX0YC0TC)

**For C++:**

- [View Tracking](https://support.countly.com/hc/en-us/articles/4416163384857#h_01HABV267VGCPY51JCE4K88RWX)

**For GTM:**

- [View Tracking](https://support.countly.com/hc/en-us/articles/26404933988121#h_01HHNRWK1D3WCXZW2H3WQKGX42)

**For Dart:**

- [View Tracking](https://support.countly.com/hc/en-us/articles/25623697635356#h_01H930GAQ6R8N0G7CAPDJ60AN0)

**For HarmonyOS:**

- [View Tracking](https://support.countly.com/hc/en-us/articles/27089854037276#h_01HND_VIEWS)
