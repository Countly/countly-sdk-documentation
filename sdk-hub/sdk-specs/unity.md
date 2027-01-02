---
title: "Unity"
id: 360037813851
url: https://support.countly.com/hc/en-us/articles/360037813851-Unity
section: "SDK Specs"
edited_at: 2026-12-28T10:31:56Z
---

# Unity

This documentation is for the Countly Unity SDK version 26.12.X. The SDK source code repository can be found [here.](https://github.com/Countly/countly-sdk-unity)

The SDK requires the .NET profile to be at least ".NET 4.x" (".NET Framework " or ".NET Standard 2.1" are acceptable targets)

The SDK supports the following platforms: Android, iOS, Windows, UWP, Linux, macOS and WebGL. It is tested with Unity 2020.3, 2021.3, 2022.3, 6.0, 6.3 and 6.5.

To examine the example integrations, please have a look [here.](#example-integrations)

## Adding the SDK to the Project

Download the Unity package from [GitHub](https://github.com/Countly/countly-sdk-unity/releases) and import it into your project.

To import the package (right click on **Assets** => **Import Package** => **Custom Package** => **Path_To_Package**) and leave all the files checked because we need to import all the files in the package.

![The Import Unity Package window with every item of the Countly folder checked, a short note on what each folder is for, and the Import button highlighted](https://support.countly.com/hc/article_attachments/32878207366684)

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

## SDK Integration

### Minimal Setup

Before you can use any functionality, you have to initialize the SDK.

The shortest way to initialize the SDK is with this code snippet:

```csharp
string appKey = "COUNTLY_APP_KEY";
string serverUrl = "COUNTLY_SERVER_URL";

CountlyConfiguration config = new CountlyConfiguration(appKey, serverUrl);
Countly.Instance.Init(config);
```

In the `CountlyConfiguration` object, you provide appKey and your Countly server URL. Please check [here](https://support.countly.com/hc/en-us/articles/900000908046-Getting-started-with-SDKs#h_01HABSX9KX44C9SF48WRPQNCP3) for more information on how to acquire your application key (APP_KEY) and server URL.

> [!NOTE]
> If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from [here](https://support.countly.com/hc/en-us/articles/21273428876700).

### Required App Permissions

If you expect the game to be saved on an SD card or any other type of external storage, set **Write Permission** to 'External (SDCard). This can be found in your Android platform settings under 'Other Settings'.

When configuring your app, make sure that it has permission to access the internet.

### SDK Data Storage

Countly SDK store data that are meant for your app's use only, within an internal storage volume. If your game saves in external storage, SDK will store data within external storage. You may need to add permission to store data on an SD card. Please read the [Required app permissions](#required-app-permissions) section for more information.

SDK uses Preferences to keep track of application and user preferences and store private, primitive data in key-value pairs. Operational data is stored in [iBoxDB](https://www.iboxdb.com/) database file, named 'db3.box'.

The specific path where the database file would be stored is different for different platforms. To determine the specific path where the database is stored, you would look at the value returned by `Application.persistentDataPath`.

Following are the locations of the database file were used in our sample app:

- **Android:** '/storage/emulated/0/Android/data/ly.count.demo/files/db3.box'
- **Linux:** 'home/\<username>/.config/unity3d/Countly/CountlyDotNetSDK/db3.box'
- **Windows:** 'C:/Users/\<username>/AppData/LocalLow/Countly/CountlyDotNetSDK/db3.box'
- **Mac OSX:** '~/Library/Application Support/Countly/CountlyDotNetSDK/db3.box'
- **iOS:** '/var/mobile/Containers/Data/Application/\<random-folder-name>/Documents/db3.box'

### SDK Notes

To access the Countly Global Instance use the following code snippet:

```csharp
Countly.Instance
```

## SDK Logging / Debug Mode

The first thing you should do while integrating our SDK is enabling logging. If logging is enabled, then our SDK will print out debug messages about its internal state and encountered problems.

Call `EnableLogging` on the config object to enable logging:

```csharp
CountlyConfiguration config = new CountlyConfiguration(appKey, serverUrl)
  .EnableLogging();
```

For more information on where to find the SDK logs you can check the documentation [here](https://support.countly.com/hc/en-us/articles/21273428876700#h_01HABSX9KXC5S8Q1NQWDZ33HXC).

### Log Listener

You can receive the log messages of the SDK in your own code, for example to write them to a file. The listener gets every message with its level, also while logging is disabled:

```csharp
config.SetLogListener((message, level) => {
  myLog.Write(level + " " + message);
});
```

The SDK calls the listener from its own calls, and on every thread it works on. The listener should return quickly and must not call the SDK.

## Crash Reporting

The Countly SDK for Unity can collect [Crash Reports](http://resources.count.ly/docs/introduction-to-crash-reporting-and-analytics), which you may examine and resolve later on the server.

In the SDK all crash-related functionalities can be browsed from the returned interface on:

```csharp
Countly.Instance.CrashReports
```

### Automatic Crash Handling

The Unity SDK can automatically report uncaught exceptions/crashes in the application to the Countly server. This feature is enabled by default. In order to, stop reporting uncaught exceptions/crashes automatically, call **DisableAutomaticCrashReporting()**, in the SDK configuration.

The SDK reports the exceptions that Unity logs, on all threads. When the same exception is thrown again and again, for example on every frame, it is reported once per minute.

### Handled Exceptions

You might catch an exception or similar error during your app’s runtime. You may also log these handled exceptions to monitor how and when they are happening. To log exception use the following code snippet:

```csharp
await Countly.Instance.CrashReports.SendCrashReportAsync(ex.Message, ex.StackTrace, null, false);
```

Here is the detail of the parameters:

- **message -** (Mandatory, string) a string that contains a detailed description of the exception.
- **stackTrace -** (Mandatory, string) a string that describes the contents of the call stack.
- **segments -** (Optional, IDictionary\<string, object>) custom key/values to be reported.
- **nonfatal -** (Optional, bool) set false if the error is fatal.

Example:

```csharp
try {
  throw new DivideByZeroException();
} catch (Exception ex) {
  await Countly.Instance.CrashReports.SendCrashReportAsync(ex.Message, ex.StackTrace);
}
```

You can also send a segmentation with an exception.

```csharp
Dictionary<string, object> segmentation = new Dictionary<string, object>();
segmentation.Add("Action", "click");
try {
  throw new DivideByZeroException();
} catch (Exception ex) {
  await Countly.Instance.CrashReports.SendCrashReportAsync(ex.Message, ex.StackTrace, segmentation, true);
}
```

If you have handled an exception and it turns out to be fatal to your app, you may use the following calls:

```csharp
await Countly.Instance.CrashReports.SendCrashReportAsync(ex.Message, ex.StackTrace, null, false);
```

```csharp
Dictionary<string, object> segmentation = new Dictionary<string, object>();
segmentation.Add("Action", "click");
await Countly.Instance.CrashReports.SendCrashReportAsync(ex.Message, ex.StackTrace, segmentation, false);
```

### Crash Breadcrumbs

Throughout your app, you can leave crash breadcrumbs. They are short logs that would describe the previous steps that were taken in your app before the crash. After a crash happens, they will be sent together with the crash report.

The following command adds a crash breadcrumb:

```csharp
Countly.Instance.CrashReports.AddBreadcrumbs("breadcrumb");
```

### Crash Filtering

You can look at every crash before its report is sent, change it, or drop it. For example, you can remove personal data from a report:

```csharp
config.SetGlobalCrashFilterCallback(crash => {
  crash.CrashMetrics.Remove("_device");
  crash.Description = crash.Description.Replace(userName, "[user]");

  // true drops the crash
  return crash.StackTrace.Contains("KnownProblem");
});
```

The callback gets a `CrashData` object with these properties:

- **Description** - (string) the title of the crash, usually the message of the exception.
- **StackTrace** - (string) the stack trace. It is empty when there is none. The report then has the description in its place.
- **CrashSegmentation** - (Dictionary\<string, object>) the segmentation that you gave with the crash.
- **Breadcrumbs** - (List\<string>) the crash breadcrumbs, the oldest first.
- **CrashMetrics** - (Dictionary\<string, object>) the details of the device and the app.
- **Fatal** - (bool) whether the crash ended the app. It is false for an exception that Unity caught, as the app goes on after it.

The callback runs on the main thread. When it throws an exception, the crash is dropped.

### Consent

This feature uses `Crashes` consent. No additional crash logs will be recorded if consent is required and not given.

## Events

An [event](http://resources.count.ly/docs/custom-events) is any type of action that you can send to a Countly instance, e.g. purchases, changed settings, view enabled, and so on, letting you get valuable information about your application.

The Unity SDK helps record as many events as you want (you can set a threshold limit during initialization), and the system will send them automatically to the server once the threshold limit is reached. By default, Countly tracks only up to 100 events. However, this is also configurable.

In the SDK, all event-related functionalities can be browsed from the returned interface on:

```csharp
Countly.Instance.Events
```

There are a couple of values that can be set when recording an event. The main one is the **key** property which would be the identifier/name for that event. For example, in case a user purchased an item in a game, you could create an event with the key 'purchase'.

Optionally there are also other properties that you might want to set:

- **count -** a whole numerical value that marks how many times this event has happened. The default value for that is **1**.
- **sum -** this value would be summed across all events in the dashboard. For example, in-app purchase events sum of purchased items. Its default value is **0**.
- **duration -** used to record and track the duration of events. The default value is **0**.
- **segments -** a value where you can provide custom segmentation for your events to track additional information. It is a key and value map. The accepted data types for the value are "String", "Integer", "Long", "Float", "Double", and "Boolean", as well as arrays and lists containing those types. All other types will be ignored.

### Recording Events

Here is a quick way to record an event:

```csharp
public async Task RecordEventAsync(string key, IDictionary<string, object> segmentation = null, int? count = 1, double? sum = 0, double? duration = null);
```

Based on the example below of an event recording a **purchase**, here is a quick summary of the information for each usage:

- Usage 1: how many times the **purchase** event occurred.
- Usage 2: how many times the **purchase** event occurred + the total amount of those purchases.
- Usage 3: how many times the **purchase** event occurred + from which countries and application versions those purchases were made.
- Usage 4: how many times the **purchase** event occurred + the total amount, both of which are also available, segmented into countries and application versions.
- Usage 5: how many times the **purchase** event occurred + the total amount, both of which are also available, segmented by countries and application versions + the total duration of those events.

**1. Event key and count**

```csharp
await Countly.Instance.Events.RecordEventAsync(key: "purchase", count: 1);
```

**2. Event key, count, and sum**

```csharp
await Countly.Instance.Events.RecordEventAsync(key: "purchase", count: 1, sum: 0.99);
```

**3. Event key and count with segmentation(s)**

```csharp
Dictionary<string, object> segmentation = new Dictionary<string, object>();
segmentation.Add("country", "Germany");
segmentation.Add("app_version", "1.0");

await Countly.Instance.Events.RecordEventAsync(key: "purchase", segmentation: segmentation, count: 1);
```

**4. Event key, count, and sum with segmentation(s)**

```csharp
Dictionary<string, object> segmentation = new Dictionary<string, object>();
segmentation.Add("country", "Germany");
segmentation.Add("app_version", "1.0");

await Countly.Instance.Events.RecordEventAsync(key: "purchase", segmentation: segmentation, count: 1, sum: 0.99);
```

**5. Event key, count, sum, and duration with segmentation(s)**

```csharp
Dictionary<string, object> segmentation = new Dictionary<string, object>();
segmentation.Add("country", "Germany");
segmentation.Add("app_version", "1.0");

await Countly.Instance.Events.RecordEventAsync(key: "purchase", segmentation: segmentation, count: 1, sum: 0.99, duration: 60);
```

These are only a few examples of what you can do with Events. You may go beyond those examples and use country, app_version, game_level, time_of_day, and any other segmentation of your choice that will provide you with valuable insights.

### Timed Events

It's possible to create timed events by defining a start and a stop moment.

```csharp
string eventName = "Some event";

//start some event
Countly.Instance.Events.StartEvent(eventName);
//wait some time

//end the event 
Countly.Instance.Events.EndEvent(eventName);
```

You may also provide additional information when ending an event. In that case you can provide the segmentation, count, or sum values. The default values for those are "null", 1, and 0.

```csharp
string eventName = "Some event";

//start some event
Countly.Instance.Events.StartEvent(eventName);
//wait some time

IDictionary<string, object> segmentation = new Dictionary<string, object>();
segmentation.Add("wall", "orange");

//end the event while also providing segmentation information
Countly.Instance.Events.EndEvent(eventName, segmentation);
```

Here are other options to end timed events:

```csharp
//end the event while providing segmentation information and count
Countly.Instance.Events.EndEvent("timed-event", segmentation, 4);

//end the event while providing segmentation information, count and sum
Countly.Instance.Events.EndEvent("timed-event", segmentation, 4, 10);
```

You may cancel the started timed event in case it is not relevant anymore:

```csharp
//start some event
Countly.Instance.Events.StartEvent(eventName);
//wait some time

//cancel the event
Countly.Instance.Events.CancelEvent(eventName);
```

### Consent

This feature uses `Events` consent. No additional events will be recorded if consent is required and not given.

When consent is removed, all previously started timed events will be canceled.

## Sessions

### Automatic Session Tracking

The Unity SDK handles the session automatically. After calling the **Init** method, the SDK starts the session automatically and extending the session after every 60 seconds. You can set this interval with `SetUpdateSessionTimerDelay` in the configuration, and your server can change it with the SDK Behavior Settings.

The SDK ends the current session whenever the user quits the app or app goes into the background. A session would be started again when the app comes to the foreground.

#### Disable Automatic Session Tracking

You might want to disable automatic session tracking. To do so, use the following code snippet before init call.

```csharp
config.DisableAutomaticSessionTracking();
```

Note that after disabling session tracking, the following things would happen, unless you begin the sessions yourself (see [Manual Sessions](#manual-sessions)):

- Session information would not be recorded
- Device metrics would not be recorded
- On dashboard location map would not be updated and, overview and analytics session related to sessions and users would all be empty

### Manual Sessions

You can control the sessions yourself, for example to have a session only during a match. Automatic session tracking is off then:

```csharp
config.EnableManualSessionControl();
```

After initialization, use these calls:

```csharp
// begins a session
Countly.Instance.Sessions.BeginSession();

// reports the time that passed, for example once per minute
Countly.Instance.Sessions.UpdateSession();

// ends the session
Countly.Instance.Sessions.EndSession();
```

The server only knows the time that was reported. When your app closes, end the session in `OnApplicationQuit`. On phones, the system can also end an app in the background without a word, so call `UpdateSession` when the app goes there (`OnApplicationPause`).

When the device ID is changed without merging, the running session ends, and a new one begins for the next user if no new consent is needed.

#### Hybrid Mode

In the hybrid mode you begin and end the sessions, and the SDK reports the time in between by itself:

```csharp
config.EnableManualSessionControl()
  .EnableManualSessionControlHybridMode();
```

### Consent

This feature requires`Sessions` consent. Sessions and metrics will not be recorded if consent is required and not given.

If consent was given and then is removed, the current session ends.

If consent was removed and then given, and automatic sessions were enabled, a session will automatically be started.

## View Tracking

In the SDK, all view-related functionality can be browsed from the returned interface on:

```csharp
Countly.Instance.Views
```

To review the resulting data from view tracking, open the dashboard and go to `Analytics > Views`. For more information on using view tracking data to its fullest potential, click [here](https://support.countly.com/hc/en-us/articles/4431589003545-Analytics#h_01HAWAJ8QP89XMBYDBPWBPQ14C) (Countly 26.01 and earlier) [here](https://support.countly.com/hc/en-us/articles/30020293856156) (Countly 27.0 and later).

### Automatic Views

The SDK can record every scene as a view with the name of the scene. You can leave out scenes, for example a loading screen:

```csharp
config.EnableAutomaticViewTracking()
  .SetAutomaticViewTrackingExclusions(new[] { "Loading" });
```

A view starts when its scene becomes the active scene, and ends when another scene does. The view before an excluded scene goes on. When you load several scenes at the same time, only the active one counts (`SceneManager.SetActiveScene`).

Calls that start, stop, pause or resume a view are ignored while automatic views are on. You can still add segmentation to the view of a scene.

### Manual View Recording

The SDK provides various ways to track views. You can track a single view at a given time or multiple views according to your needs. Each view has its unique view ID, which can be used to manipulate the view further.

While your app is paused, for example in the background, the running views stop, so that this time does not count. When the app comes back, they start again as new visits. If you start your views yourself then, you can leave them stopped:

```csharp
config.DisableViewRestartForManualRecording();
```

#### Auto Stopped Views

An easy way to track views is by using the auto-stopped views. These views would stop if another view starts. You can start an auto-stopped view with or without segmentation like this:

```csharp
// without segmentation
Countly.Instance.Views.StartAutoStoppedView("View Name");
  
// Or with segmentation
Dictionary<string, object> viewSegmentation = new Dictionary<string, object>();
viewSegmentation.Add("Game", "Space Invaders");
viewSegmentation.Add("HighScore", 999999);
viewSegmentation.Add("Accuracy", 99.99);
viewSegmentation.Add("IsMultiplayer", false);
viewSegmentation.Add("ResponseTime", 0.45f);
viewSegmentation.Add("PlayerID", 2468135790L);

Countly.Instance.Views.StartAutoStoppedView("View Name", viewSegmentation);
```

It would return a string view ID:

```csharp
string id = Countly.Instance.Views.StartAutoStoppedView("View Name");
```

#### Regular Views

Opposed to auto-stopped views, with regular views, you can have multiple of them started simultaneously, and then you can control them independently.

You can start a view that would not close when another view starts like this:

```csharp
Countly.Instance.Views.StartView("View Name");
```

While manually tracking views, you may add your custom segmentation to them like this:

```csharp
Dictionary<string, object> viewSegmentation = new Dictionary<string, object>();
viewSegmentation.Add("Class", "Wizard");
viewSegmentation.Add("Level", 42);
viewSegmentation.Add("ManaPoints", 150.75);
viewSegmentation.Add("HasMagicStaff", true);
viewSegmentation.Add("CastingSpeed", 1.1f);
viewSegmentation.Add("CharacterID", 9988776655L);

Countly.Instance.Views.StartView("View Name", viewSegmentation);
```

These views would also return a string view ID when they are called.

#### Stopping Views

You can stop a view with its name or its view ID. To stop it with its name:

```csharp
Countly.Instance.Views.StopViewWithName("View Name");
```

You can provide a segmentation while doing so:

```csharp
Dictionary<string, object> viewSegmentation = new Dictionary<string, object>();
viewSegmentation.Add("CardName", "Spell Pierce");
viewSegmentation.Add("ManaCost", 1);
viewSegmentation.Add("CardValue", 3.5);
viewSegmentation.Add("IsFoil", false);
viewSegmentation.Add("CardPower", 0.0f);
viewSegmentation.Add("CardID", 9876543210L);

Countly.Instance.Views.StopViewWithName("View Name", viewSegmentation);
```

If multiple views have the same name (they would have different identifiers), but if you try to stop one with that name, the SDK will close the one that started last.

To stop a view with its view ID:

```csharp
Countly.Instance.Views.StopViewWithID("View ID");
```

You can provide a segmentation while doing so:

```csharp
// starting view and recording view id
string id = Countly.Instance.Views.StartAutoStoppedView("View Name");

Dictionary<string, object> viewSegmentation = new Dictionary<string, object>();
viewSegmentation.Add("OpeningName", "Sicilian Defense");
viewSegmentation.Add("ECOCode", "B40");
viewSegmentation.Add("AverageGameDurationInMinutes", 45.5);
viewSegmentation.Add("IsAggressive", true);
viewSegmentation.Add("WinRatePercentage", 54.3f);
viewSegmentation.Add("OpeningID", 123456789L);

Countly.Instance.Views.StopViewWithID(id, viewSegmentation);
```

You can also stop all running views at once with a segmentation:

```csharp
Dictionary<string, object> viewSegmentation = new Dictionary<string, object>();
viewSegmentation.Add("StationName", "Alpha Centauri Base");
viewSegmentation.Add("CrewCount", 120);
viewSegmentation.Add("DistanceFromEarth", 4.37E13);
viewSegmentation.Add("HasArtificialGravity", true);
viewSegmentation.Add("OrbitalPeriod", 365.25f);
viewSegmentation.Add("StationID", 2233445566L);
  
Countly.Instance.Views.StopAllViews(viewSegmentation);
```

#### Pausing and Resuming Views

If you start multiple views simultaneously, pausing some views while others continue might be necessary. You can achieve this by using the unique identifier you get when starting a view.

To pause a view with its ID:

```csharp
Countly.Instance.Views.PauseViewWithID("View ID");
```

To resume a view with its ID:

```csharp
Countly.Instance.Views.ResumeViewWithID("View ID");
```

#### Adding Segmentation to Started Views

You can add segmentation values to a view before it ends. This can be done as often as desired, and the final segmentation sent to the server will be the cumulative sum of all segmentations. However, if a certain segmentation value for a specific key has been updated, the latest value will be used.

To add segmentation to a view using its view ID:

```csharp
string id = Countly.Instance.Views.StartView("View Name");

Dictionary<string, object> viewSegmentation = new Dictionary<string, object>();
viewSegmentation.Add("BookTitle", "Dune");
viewSegmentation.Add("Author", "Frank Herbert");
viewSegmentation.Add("PublicationYear", 1965);
viewSegmentation.Add("NumberofPages", 412);
viewSegmentation.Add("IsScienceFiction", true);
viewSegmentation.Add("AverageRating", 4.35f);
  
Countly.Instance.Views.AddSegmentationToViewWithID(id, viewSegmentation);
```

To add segmentation to a view using its name:

```csharp
string viewName = "View Name";
Countly.Instance.Views.StartView(viewName);
  
Dictionary<string, object> viewSegmentation = new Dictionary<string, object>();
viewSegmentation.Add("FavoritePet", "Unicorn");
viewSegmentation.Add("PetAge", 1);
viewSegmentation.Add("PetMagicLevel", 100.0);
viewSegmentation.Add("IsMythical", true);
viewSegmentation.Add("HeightInMeters", 2.5f);
viewSegmentation.Add("PetID", 1234567890L);
  
Countly.Instance.Views.AddSegmentationToViewWithName(viewName, viewSegmentation);
```

### Global-View Segmentation

You can set a global segmentation to be sent with all views when it ends:

```csharp
Dictionary<string, object> viewSegmentation = new Dictionary<string, object>();
viewSegmentation.Add("DeskPlant", "Cactus");
viewSegmentation.Add("CoffeeMugsOwned", 7);
viewSegmentation.Add("AverageMeetingLength", 1.5);
viewSegmentation.Add("HasOfficeDog", true);
viewSegmentation.Add("DeskHeight", 1.2f);
viewSegmentation.Add("EmployeeID", 1122334455L);

Countly.Instance.Views.SetGlobalViewSegmentation(viewSegmentation);
```

You can update this segmentation any time you want:

```csharp
Dictionary<string, object> viewSegmentation = new Dictionary<string, object>();
viewSegmentation.Add("FavoriteGenre", "Sci-Fi");
viewSegmentation.Add("MoviesWatchedThisMonth", 15);
viewSegmentation.Add("AverageRating", 4.8);
viewSegmentation.Add("HasStreamingSubscription", true);
viewSegmentation.Add("ScreenSize", 55.0f);
viewSegmentation.Add("UserID", 5566778899L);
  
Countly.Instance.Views.UpdateGlobalViewSegmentation(viewSegmentation);
```

### Consent

This feature requires `Views` consent. No additional views will be recorded if consent is required and not given.

When consent is removed, the running views end.

## Device ID Management

A device ID is a unique identifier for your users. You may specify the device ID yourself or allow the SDK to generate it. When providing one yourself, keep in mind that it has to be unique for all users. Some potential sources for such an id may be the users username, email or some other internal ID used by your other systems.

You can provide a device ID during initialization like this:

```csharp
string DeviceId = "UNIQUE_DEVICE_ID";
CountlyConfiguration config = new CountlyConfiguration(appKey, serverUrl)
  .SetDeviceId(DeviceId);
  
Countly.Instance.Init(config);
```

### Changing Device ID

You can change the device ID at any point after the SDK has started by calling `SetId`. This is the default and recommended way to change the device ID; the SDK automatically decides whether to merge the existing data into the new ID or to count it as a new user, based on the current device ID type:

```csharp
Countly.Instance.Device.SetId("New Device Id");
```

This method's effect on the server depends on the type of the device ID currently stored in the SDK at the time you call it:

- If the current ID was **generated by the SDK** (`DeviceIdType.SDKGenerated`), all data recorded under that device ID will be **merged** into the new ID you provide.
- If the current ID was **developer provided** (`DeviceIdType.DeveloperProvided`), the data is **not** merged and a new user is created with the new ID (equivalent to changing the device ID without merge).

> [!NOTE]
> If you need to control the merge behavior manually, use the explicit `ChangeDeviceIdWithMerge` / `ChangeDeviceIdWithoutMerge` calls described in the [Extended Device ID Management](#extended-device-id-management) section.

**NOTE:** The call rejects invalid device ID values. A valid value is not null and is not an empty string. If the provided ID is the same as the current one, the call is ignored.

> [!WARNING]
> If device ID is changed without merging and consent was enabled, all previously given consent will be removed. This means that all features will cease to function until new consent has been given again for that new device ID.

Do note that every time you change your deviceId without a merge, it will be interpreted as a new user. Therefore implementing id management in a bad way could inflate the users count by quite a lot.

### Retrieving Current Device ID

You may want to see what device id Countly is assigning for the specific device. For that, you may use the following calls.

```csharp
string usedId = Countly.Instance.Device.DeviceId;
```

You can get the current device ID type. The id type is an enum with the possible values of:

- SDKGenerated - device ID generated by the SDK
- DeveloperProvided - device ID provided by the host app

```csharp
DeviceIdType type = Countly.Instance.Device.DeviceIdType;
```

### Device ID Generation

If no device ID is provided the first time the SDK is initialized, the SDK will generate a unique device ID. The source of that id is`SystemInfo.deviceUniqueIdentifier`which is a value exposed by Unity. It should be unique for every device.

Here are the underlying mechanisms used to generate that value for some platforms:

**IOS:** on pre-iOS7 devices, it will return a hash of the MAC address. On iOS7 devices, it will be

`UIDevice identifierForVendor` or, if that fails for any reason,

`ASIdentifierManager advertisingIdentifier`

**Android:** `SystemInfo.deviceUniqueIdentifier` returns the md5 of ANDROID_ID. Note that since Android 8.0 (API level 26) ANDROID_ID depends on the app signing key. That means "unsigned" builds (which are by default signed with a debug keystore) will have a different value than signed builds (which are signed with a key provided in the player settings).

**Windows Store Apps:** uses `AdvertisingManager::AdvertisingId`for returning unique device identifiers.

**Windows Standalone**: returns a hash from the concatenation of strings taken from Computer System Hardware Classes. For more information, [click here](https://docs.unity3d.com/ScriptReference/SystemInfo-deviceUniqueIdentifier.html).

### Consent

No consent is required to change device ID.

If device ID is changed without merging and consent was enabled, all previously given consent will be removed. This means that all features will cease to function until new consent has been given again for that new device ID.

## Push Notifications

The Unity SDK uses FCM and APNs as push notification providers for Android and iOS platforms respectively, and it doesn't support the Huawei Push Kit push service.

Push notifications are switched off by default. An Android build contains the FCM dependencies only after you switch push on, as described below.

Note that SDK doesn't support Deep linking, Data only push, and Rich push notifications yet. You can send text push notifications only.

### Integration

**Android**

The Countly server needs an FCM service account file to send notifications through FCM.

To set it up, refer to [Android documentation](https://support.countly.com/hc/en-us/articles/360037754031#h_01HNF9WBDTWYNW05YZ9M5X6HNN) and follow the following steps:

1. In Unity, go to **Player Settings** and open the **Android** tab. In the **Other Settings** section, add the **"COUNTLY_ENABLE_ANDROID_PUSH"** symbol in **Scripting Define Symbols**, then select **Apply**.

   ![The Android tab of the Player settings with COUNTLY_ENABLE_ANDROID_PUSH added to the Scripting Define Symbols list and the Apply button highlighted](https://support.countly.com/hc/article_attachments/32878199801500)
2. Download google-services.json from [Firebase console.](https://console.firebase.google.com/)
3. Create google-services.xml from google-services.json. You can use an online converter [here](https://dandar3.github.io/android/google-services-json-to-xml.html).
4. Put your file google-services.xml in Assets/Countly/Plugins/Android/Notifications.androidlib/res/values (replace if necessary).

On Android 13 and later, the SDK asks the user for the permission to show notifications.

> [!WARNING]
> If you update from version 24.8.2 or earlier, delete the folder Assets/Countly/Plugins/Android/Notifications.

**iOS**

The Countly server needs the APNs Auth Key to send notifications. To get the APNs Auth Key and upload it to the County Server, for further information refer to [iOS Documentation.](https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RQGBSB4VVFJMK2EB8K)

To set up push for iOS, follow the next two steps:

1. In Unity, go to **Player Settings** and open the **iOS** tab. In the **Other Settings** section, add the **"COUNTLY_ENABLE_IOS_PUSH"** symbol in **Scripting Define Symbols**, then select **Apply**.

![The iOS tab of the Player settings with COUNTLY_ENABLE_IOS_PUSH added to the Scripting Define Symbols list and the Apply button highlighted](https://support.countly.com/hc/article_attachments/32878207433500)

2. After exporting the **iOS** project, open the project in **Xcode**, and add **Push Notifications** Capability. For further information regarding iOS app configuring refer to [iOS Documentation.](https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RQD3WBN560GAKTB77T)

### Enabling Push

By default Push Notifications are disabled. To enable push, set Notification mode other than `None` in the Configuration before SDK init call.

Example:

```csharp
CountlyConfiguration configuration = new CountlyConfiguration(appKey, serverUrl)
  .SetNotificationMode(TestMode.AndroidTestToken);
```

Here is an overview of notification modes:

- `None`- it is the default value of notification mode. This mode disables the notification feature.
- `AndroidTestToken` / `iOSTestToken`- during development build, use `AndroidTestToken` and `iOSTestToken` modes for Android and iOS platforms respectively.
- `iOSAdHocToken` - use this for distribution of iOS builds on TestFlight and AdHoc.
- `ProductionToken` - use this mode for the production builds.

### Removing Push and Its Dependencies

You may remove the push dependencies, and add them back later. Don't forget to change notification mode to `None` after removing them.

**Android**

To remove the FCM dependencies from the Android build, remove the **"COUNTLY_ENABLE_ANDROID_PUSH"** symbol from **Scripting Define Symbols** in **Player Settings**.

To add them back, add the symbol again.

**IOS**

The **APN's** dependencies are part of the **SDK.** To remove the **APNs** dependencies, go to the **Assets\Countly\Plugins** folder and delete the **iOS** folder. Remove the **"COUNTLY_ENABLE_IOS_PUSH"** symbol from **Scripting Define Symbols** in **Player Settings.**

To add them back after removing, re-import the Unity package and add back the **"COUNTLY_ENABLE_IOS_PUSH"** symbol.

### Customizing Push Messages

**Android**

To change the sound and icons of the Android notifications, update the sound and icons in the folder Assets/Countly/Plugins/Android/Notifications.androidlib/res.

**Note**: The Notification channel name and description can be updated through the **strings.xml** file located in the **Assets\Countly\Plugins\Android\Notifications.androidlib\res\values** folder.

### Handling Push Callbacks

In order to listen to notification receive and click events, implement `INotificationListener` interface and its members' methods `OnNotificationClicked` and `OnNotificationReceived` into your class.

Example:

```csharp
public class CountlyEntryPoint : MonoBehaviour, INotificationListener
{
  public void OnNotificationReceived(string message)
  {
  
  }
  public void OnNotificationClicked(string message, int index)
  {
  
  }
}
```

There are two ways to register for this class to listen to notification events.

1. You may call `AddNotificationListener(this)` on `CountlyConfiguration` object before the SDK Init call.

Example:

```csharp
private void Awake()
{
  CountlyConfiguration config = new CountlyConfiguration(appKey, serverUrl);
  config.AddNotificationListener(this);
  Countly.Instance.Init(config);
}
```

2. If SDK has been initialized, use the following code snippet to listen to push notification events.

```csharp
Countly.Instance.Notifications.AddListener(this);
```

To stop listening notification receive and click events, call

```csharp
Countly.Instance.Notifications.RemoveListener(this);
```

For more information, check the sample app on [GitHub](http://github.com/countly/countly-sdk-unity).

### Consent

This feature requires`Push` consent. No push notifications will be received if consent is required and not given.

## User Location

While integrating this SDK into your application, you might want to track your user location. You could use this information to better know your app’s user base. There are 4 fields that can be provided:

- Country code (two-letter ISO standard).
- City name (must be set together with the country code).
- Latitude and longitude values separated by a comma, e.g. "56.42345,123.45325".
- Your user’s IP address.

### Setting Location

During init, you can set location info in the configuration:

```csharp
config.SetLocation(countryCode, city, gpsCoordinates, ipAddress);
```

After SDK initialization, this location info will be sent to the server at the start of the user session.

The server uses the IP address only at the start of a session.

Use `Countly.Location.` to disable or set the location at any time after the SDK Init call.

For example:

```csharp
string countryCode = "US";
string city = "Houston";
string latitude = "29.634933";
string longitude = "-95.220255";
string ipAddress = null;

Countly.Instance.Location.SetLocation(countryCode, city, latitude + "," + longitude, ipAddress);
```

When those values are set, a separate request will be created to send them. The server uses a new IP address from the next session on.

If you don't want to set specific fields, set them to null.

### Disabling Location

Users might want to opt-out of location tracking. To do so, you can disable location during init:

```csharp
config.DisableLocation();
```

To disable location after SDK initialization, call:

```csharp
Countly.Instance.Location.DisableLocation();
```

These actions will erase the cached location data from the device and the server.

### Consent

This feature requires`Location` consent. If consent is not given and is required, no location information will be recorded. No reverse geo IP will be performed server side. SDK will behave as if location tracking is disabled.

The location that you set in the configuration waits for this consent. The SDK sends it when the user gives the consent.

If consent was given and then was removed, it will create a request that will clear location information server side.

If device ID is changed without merging while consent is required, the location values on the device are cleared too. Set them again after the new user has given consent.

## Remote Config

Available in the Enterprise Edition, Remote Config allows you to modify how your app functions or looks by requesting key-value pairs from your Countly server. The returned values may be modified based on the user profile. For more details, please see the [Remote Config documentation](https://resources.count.ly/docs/remote-config).

### Downloading Values

There are two ways to download the values: the SDK can do it by itself, or you call it when you need them.

#### Automatic Remote Config Triggers

With automatic triggers, the SDK downloads all values at the end of the initialization, when the remote config consent is given, and after a change of the device ID, the app key or the server URL:

```csharp
config.EnableRemoteConfigAutomaticTriggers();
```

After a device ID change, the stored values are deleted, as they belong to the earlier user. With value caching, they stay until new ones are downloaded. `IsCurrentUsersData` of such a value is false:

```csharp
config.EnableRemoteConfigValueCaching();
```

#### Manual Calls

You can download all values, only some of them, or all except some:

```csharp
// all values, they replace the stored ones
Countly.Instance.RemoteConfigs.DownloadAllKeys((result, error, fullValueUpdate, downloadedValues) => {
  if (result == RequestResult.Success) {
    // the new values can be read now
  }
});

// only these keys, the other stored values stay
Countly.Instance.RemoteConfigs.DownloadSpecificKeys(new[] { "level_speed", "welcome" }, null);

// all keys except these
Countly.Instance.RemoteConfigs.DownloadOmittingKeys(new[] { "welcome" }, null);
```

The callback is optional. It runs on the main thread and gets:

- **result** - `Success`, `NetworkIssue` when the server could not be reached, or `Error`.
- **error** - (string) what went wrong, or null.
- **fullValueUpdate** - (bool) whether all values were downloaded.
- **downloadedValues** - (Dictionary\<string, RCData>) the downloaded values.

`await Countly.Instance.RemoteConfigs.Update()` still works, and does the same as `DownloadAllKeys`.

### Accessing Values

The SDK keeps the downloaded values on the device, also for the next start:

```csharp
// one value
RCData speed = Countly.Instance.RemoteConfigs.GetValue("level_speed");
if (speed.Value != null) {
  long levelSpeed = (long)speed.Value;
}

// all values
Dictionary<string, RCData> all = Countly.Instance.RemoteConfigs.GetValues();
```

`Value` is a `string`, `long`, `double` or `bool`, or a `JObject` or `JArray` for a value with parts. It is null when there is no value for the key.

### Clearing Stored Values

To delete all stored values, call:

```csharp
Countly.Instance.RemoteConfigs.ClearAll();
```

### Global Download Callbacks

You can register callbacks that are called for every download, also for the automatic ones. During configuration:

```csharp
config.RemoteConfigRegisterGlobalCallback((result, error, fullValueUpdate, downloadedValues) => {
  // called after every download
});
```

Or after initialization:

```csharp
RCDownloadCallback callback = (result, error, fullValueUpdate, downloadedValues) => { };

Countly.Instance.RemoteConfigs.RegisterDownloadCallback(callback);
Countly.Instance.RemoteConfigs.RemoveDownloadCallback(callback);
```

### A/B Testing

A download of remote config values does not make a user part of an A/B test. You decide when the user takes part.

#### Enrollment on Download

If everyone who downloads the values also sees what you test, the SDK can enroll the user with every download:

```csharp
config.EnrollABOnRCDownload();
```

#### Enrollment on Access

The user can take part when your app reads a value:

```csharp
RCData color = Countly.Instance.RemoteConfigs.GetValueAndEnroll("button_color");

Dictionary<string, RCData> all = Countly.Instance.RemoteConfigs.GetAllValuesAndEnroll();
```

Every call sends a request to the server, so call it when you use the value, and not in every frame.

#### Enrollment on Action

You can also enroll the user without reading a value:

```csharp
Countly.Instance.RemoteConfigs.EnrollIntoABTestsForKeys(new[] { "button_color" });
```

#### Exiting A/B Tests

To take the user out of the A/B tests again, call:

```csharp
// the A/B tests of these keys
Countly.Instance.RemoteConfigs.ExitABTestsForKeys(new[] { "button_color" });

// all A/B tests
Countly.Instance.RemoteConfigs.ExitABTestsForKeys(null);
```

### Consent

This feature requires`RemoteConfig` consent. If consent is required and not given, no remote config information will be downloaded and stored.

If consent was given and then is removed, the stored values stay, and no new ones are downloaded.

## User Feedback

### Star Rating Dialog

When a user rates your application, you can report it to the Countly server.

Example:

```csharp
await Countly.Instance.StarRating.ReportStarRatingAsync(platform: "android", appVersion: "0.1", rating: 3);
```

All parameters are mandatory.

- **platform -** (string) the name of the platform.
- **appVersion -** (string) the current version of the app.
- **rating -** (int) value from 1 to 5 that will be set as the rating value.

### Consent

If consent is required, recording Star Rating requires`StarRating`consent. If consent is required and not given, recording a Star Rating will not be possible.

## User Profiles

> [!NOTE]
> The User Profiles feature is available in [Countly Enterprise](https://countly.com/enterprise) and built-in [Flex](https://countly.com/flex).

User Profiles is a tool for identifying users, their devices, event timelines, and application crash information. It may contain any information you collect or that is collected automatically by the Countly SDK.

You may send user-related information to Countly and let the Countly Dashboard show and segment this data. You may also send a notification to a group of users. For more information about User Profiles, review [this documentation](https://support.countly.com/hc/en-us/articles/4403281285913-User-Profiles)

### Setting User Properties

In the SDK, the typical workflow involves using the following methods to provide information about the current user:

```csharp
// Provide multiple properties at once within a dictionary
Countly.Instance.UserProfile.SetProperties(Dictionary <string, object> userProperties);

// Provide single user property as key and value
Countly.Instance.UserProfile.SetProperty(string key, object value);
```

These methods allow you to set predefined fields or any custom fields you wish to include. While saving User Profile data by calling `Countly.Instance.UserProfile.Save()` is not mandatory, if required manually saving User Profile data by that call can still be applied. Recorded User Profile data is automatically sent when:

- An event is recorded
- A session update occurs
- The device ID changes
- The app goes to the background

The keys for predefined user data fields are as follows:

| Key | Type | Description |
|---|---|---|
| name | string | User's full name |
| username | string | User's nickname |
| email | string | User's email address |
| organization | string | User's organization name |
| phone | string | User's phone number |
| picture | string | URL to avatar or profile picture of the user |
| gender | string | User's gender as M for male and F for female |
| byear | int | User's year of birth as integer |

Using "" for strings will effectively delete that property.

You may use any key values to store and display on your Countly backend for custom user properties. **Note: Keys with . or $ symbols will have those symbols removed.**

#### Recording Custom Values

Both methods can be used to record custom User Profile data. Example usage would be:

```csharp
// Record the User Profile data by SetProperty method
    Countly.Instance.UserProfile.SetProperty("ExampleKey", "ExampleValue");
    // Send recorded value to the server manually if needed
    Countly.Instance.UserProfile.Save();
        
    // Create a Dictionary for SetProperties method
    Dictionary<string, object> userProperties = new Dictionary<string, object>
    {
      { "ExampleKey2", "ExampleValue2" }
    };
    // Record the User Profile data by SetProperties method
    Countly.Instance.UserProfile.SetProperties(userProperties);
    // Send recorded value to the server manually if needed
    Countly.Instance.UserProfile.Save();
```

#### Recording Predefined Values

In the same way as recording custom User Profile data, both methods can be used again to record predefined User Profile data. Example usage would be:

```csharp
// Record single User Profile data by SetProperty method
    Countly.Instance.UserProfile.SetProperty("name", "Albert Einstein");
    // Send recorded value to the server manually if needed
    Countly.Instance.UserProfile.Save();
    
// Create a Dictionary containing User Profile data
    Dictionary<string, object> userProperties = new Dictionary<string, object>
    {
      { "name", "Albert Einstein" },
      { "username", "albert" },
      { "email", "info@albert.einstein" },
      { "organization", "Theoretical Physics Institute" },
      { "phone", "90 123 456 7890" },
      { "picture", "https://ExamplePictureUrl.org/geniuses/Albert_Einstein.jpg" },
      { "gender", "M" },
      { "byear", 1879 }
    };
    // Record the User Profile data by SetProperties method
    Countly.Instance.UserProfile.SetProperties(userProperties);
    // Send recorded value to the server manually if needed
    Countly.Instance.UserProfile.Save();
```

It's also possible to record custom and predefined data within the same dictionary in a single call. Example usage would be:

```csharp
// Record both custom and predefined values
    Dictionary<string, object> userProperties = new Dictionary<string, object>
    {
      // User values
      { "name", "Marie Curie" },
      { "username", "marie" },
      { "email", "info@marie.curie" },
      { "organization", "Institute of Radium" },
      { "phone", "90 987 654 3210" },
      { "picture", "https://ExamplePictureUrl.org/geniuses/Marie_Curie.jpg" },
      { "gender", "F" },
      { "byear", 1867 },
      // Custom values
      { "fieldOfStudy", "Radioactivity" },
      { "nobelPrizes", new List<string> { "Physics 1903", "Chemistry 1911" } },
      { "discovery", "Polonium and Radium" }
    };
    // Record the values with SetProperties call
    Countly.Instance.UserProfile.SetProperties(userProperties);
    // Send recorded value to the server manually if needed
    Countly.Instance.UserProfile.Save();
```

### Setting User Picture

As mentioned above SDK allows you to set the user's picture URL along with other details using both `SetProperties` and `SetProperty` methods.

Example usage would be:

```csharp
// Set User Picture with SetProperty method
    Countly.Instance.UserProfile.SetProperty("picture", "https://ExamplePictureUrl.org/geniuses/Ada_Lovelace.jpg");
    // Send recorded value to the server manually if needed
    Countly.Instance.UserProfile.Save();

    //Create a dictionary that contains picture URL data
    Dictionary<string, object> userProperties = new Dictionary<string, object>
    {
      { "picture", "https://ExamplePictureUrl.org/geniuses/Alan_Turing.jpg" }
    };
    // Set the user profile picture using the SetProperties method
    Countly.Instance.UserProfile.SetProperties(userProperties);
// Send recorded value to the server manually if needed
    Countly.Instance.UserProfile.Save();
```

### Modifying Data

You may also manipulate your custom data values in different ways, such as incrementing the current value on a server or storing an array of values under the same property.

You will find the list of available manipulations below:

```csharp
// Increment custom property value by 1
Countly.Instance.UserProfile.Increment("used");

// Increment custom property value by provided value
Countly.Instance.UserProfile.IncrementBy("used", 2);

// Save maximal value between existing and provided
Countly.Instance.UserProfile.SaveMax("highscore", 300);

// Save minimal value between existing and provided
Countly.Instance.UserProfile.SaveMin("best_time", 60);
  
// Multiply custom property value by the provided value
Countly.Instance.UserProfile.Multiply("used", 3);

// Removes existing property from the array
Countly.Instance.UserProfile.Pull("type", "remove");

// Insert value to the array, which can have duplicates
Countly.Instance.UserProfile.Push("force", "add");

// Insert value to the array of unique values
Countly.Instance.UserProfile.PushUnique("single", "unique");

// Set value if it does not exist yet
Countly.Instance.UserProfile.SetOnce("tag", "test");

// Send provided values to server
Countly.Instance.UserProfile.Save();
```

Apart from updating a single property in one request, modifying multiple (unique) properties in one request is possible. For example, this enables incrementing HighScore and multiplying BestTime in the same request. Similarly, it's possible to record any number of modified requests and save them all together in one single request instead of multiple requests.

You can change the same property more than once before you save. The SDK combines repeated calls of the same method: increments add up, multiplications multiply, `SaveMax` and `SaveMin` keep the highest and the lowest value, `SetOnce` keeps the first value, and `Push`, `PushUnique` and `Pull` collect all values. If you call different methods for the same property, the SDK sends the changes one after the other, in the order of your calls. If you set a property more than once, the latest value counts.

Example:

```csharp
Countly.Instance.UserProfile.IncrementBy("HighScore", 90);
Countly.Instance.UserProfile.Multiply("BestTime", 20);
Countly.Instance.UserProfile.Save();
```

### Consent

This feature requires`Users`consent. If consent is required and not given, recording user profile information will not be possible.

## User Consent

In an effort to comply with GDPR, starting from 20.11.1, Unity Countly SDK provides ways to toggle different Countly features on/off depending on the given consent.

More information about GDPR can be found [here](https://medium.com/countly/countly-the-gdpr-how-worlds-leading-mobile-and-web-analytics-platform-can-help-organizations-5015042fab27).

### Setup During Init

The requirement for consent is disabled by default. To enable it, you will have to set `RequiresConsent` value `true` before initializing Countly.

```csharp
CountlyConfiguration configuration = new CountlyConfiguration(appKey, serverUrl)
  .EnableLogging()
  .SetNotificationMode(TestMode.AndroidTestToken)
  .SetRequiresConsent(true);
  
Countly.Instance.Init(configuration);
```

By default, when consent is required, no consent is given. If no consent is given, SDK will not work and no network requests related to its features will be sent. When the consent status of a feature is changed, that change will be sent to the Countly server.

Set consent is not persistent and will have to be set each time before Countly init. Therefore, the storage and persistence of the given consent fall on the SDK integrator.

Consent for features may be given and revoked at any time, but if it is given after Countly init, some features may only work in part.

### Feature Names

Feature names in the **Unity SDK,** are stored as **Enum** called `Consents`.

The current features are:

- `Sessions` - tracking when, how often, and how long users use your app
- `Events` - allow sending events to the server
- `Views` - allow the tracking of which views users visit
- `Location` - allow the sending of location information
- `Crashes` - allow the tracking of crashes, exceptions, and errors
- `Users` - allow the collecting/providing of user information, including custom properties
- `Push` - allow push notifications
- `StarRating` - allow their rating and feedback to be sent
- `Clicks` - allow the sending of the clicks for heatmaps
- `Feedback` - allow the sending of the survey and NPS results that you record as events
- `RemoteConfig` - allow downloading remote config values from your server

In case consent is required, you may give consent to features before the SDK Init call. These features consents are not persistent and must be given on every restart.

```csharp
// prepare consents that should be given
Consents[] consents = new Consents[] { Consents.Users, Consents.Location };

// give consents to the features
configuration.GiveConsent(consents);
```

### Changing Consent

After init call, use `Countly.Instance.Consents.` to change consent.

There are 2 ways of changing feature consent:

- `GiveConsent`/`RemoveConsent` - gives or removes consent to a specific feature.

```csharp
// give consent to "sessions" feature
Countly.Instance.Consents.GiveConsent(new Consents[] { Consents.Sessions });

// remove consent from "sessions" feature
Countly.Instance.Consents.RemoveConsent(new Consents[] { Consents.Sessions });
```

- `GiveConsentAll` / `RemoveAllConsent`- gives or removes all consents.

```csharp
// give consent to all features
Countly.Instance.Consents.GiveConsentAll();

// remove consent from all features
Countly.Instance.Consents.RemoveAllConsent();
```

### Feature Groups

Consents may be put into groups. By doing this, you may give/remove consent to multiple features in the same call. Groups may be created using `CreateConsentGroup` call during SDK configuration. Those groups are not persistent and must be created on every restart. During SDK configuration consents to groups may be given by using `GiveConsentToGroup`.

```csharp
// prepare consents that should be added to the group 
Consents[] consents = new Consents[] { Consents.Users, Consents.Location };

// create the Consent group
configuration.CreateConsentGroup("User-Consents", consents);

// give consent to the provide consent group
configuration.GiveConsentToGroup(new string[] { "User-Consents" });
```

After init has been called, use `GiveConsentToGroup` / `RemoveConsentOfGroup` to give or remove consent for a feature group.

Example:

```csharp
// prepare array of groups 
string[] groupName = new string[] { "User-Consents", "Events-Consents" };

// give consent to groups
Countly.Instance.Consents.GiveConsentToGroup(groupName);

// remove consent of groups
Countly.Instance.Consents.RemoveConsentOfGroup(groupName);
```

### Temporary Consent Mode

While consent is required and the user has not decided yet, the SDK ignores what happens in your game. With the temporary consent mode it records the visit in memory instead, and the decision of the user says what happens to it:

```csharp
CountlyConfiguration configuration = new CountlyConfiguration(appKey, serverUrl)
  .SetRequiresConsent(true)
  .EnableTempConsentMode();

Countly.Instance.Init(configuration);
```

When the user decides, make one of these calls:

```csharp
// the user agrees: what was recorded is stored and sent, with its original times
Countly.Instance.Consents.GiveConsentAll();

// the user refuses: what was recorded is deleted, and nothing of it is sent
Countly.Instance.Consents.RemoveAllConsent();
```

Until the decision:

- Nothing that is recorded is sent or stored; only the device ID is stored. When the game is closed without a decision, the recorded data is lost. What an earlier run stored with consent is still sent.
- `CheckConsent` returns false for every feature.
- Remote config, feedback, star rating and push notifications wait for the consent.
- The SDK keeps as many requests as the request queue can hold (1,000 by default). When there are more, it drops the oldest ones.

Things to know:

- Use this option only in a game that asks the user. Your server can require consent too, with the SDK Behavior Settings. Without a decision, the SDK sends nothing and does not ask the server for new settings.
- This mode knows only a decision for all features. Calls for single features or for a consent group, and a list of some features in the configuration, are ignored with a warning in the log. This is also true after the decision.
- The SDK does not store the decision. Save it in your game, and give or remove the consent right after every `Init`, before you change the device ID.
- After a device ID change without merge, the next user has not decided yet. What was recorded for the previous user without a decision is deleted.
- While consent is not required, the option has no effect.
- Data is recorded in memory before the user agrees. Check that the privacy rules for your game allow this.

## Security and Privacy

### Parameter Tamper Protection

You may set the optional `salt` to be used for calculating the checksum of requested data which will be sent with each request, using the `&checksum` field. You will need to set exactly the same `salt` on the Countly server. If the `salt` on the Countly server is set, all requests would be checked for the validity of the `&checksum` field before being processed.

```csharp
CountlyConfiguration configuration = new CountlyConfiguration(appKey, serverUrl)
  .SetParameterTamperingProtectionSalt("Salt");
```

## Other Features and Notes

### SDK Config Parameters Explained

To change the Configuration, update the values of parameters in the "**CountlyConfiguration"** object. These are the methods that lets you set values in your "**CountlyConfiguration**" object:

**SetDeviceId(string deviceId)** - your Device ID. It is an optional parameter. **Example:** f16e5af2-8a2a-4f37-965d-qwer5678ui98.

**SetParameterTamperingProtectionSalt(string salt)** - used to prevent parameter tampering. The default value is **NULL**.

**EnableForcedHttpPost()** - deprecated, it has no effect any more. All requests are sent as HTTP POST.

**SetRequiresConsent(bool enable)** - this is useful during the app run when the user wants to opt-out of SDK features.

**EnableLogging()** - this parameter is useful when you are debugging your application. When set to **true**, it basically turns on Logging.

**SetUpdateSessionTimerDelay(int duration)** - sets the interval (in seconds) after which the application will automatically extend the session, providing the manual session is disabled. This interval is also used to process requests in the queue. The default value is **60** (seconds).

**SetEventQueueSizeToSend(int threshold)** - sets a threshold value that limits the number of events that can be recorded internally by the system before they can all be sent together in one request. Once the threshold limit is reached, the system groups all recorded events and sends them to the server. The default value is **100.**

**SetMaxRequestQueueSize(int limit)** - sets a threshold value that limits the number of requests that can be stored internally by the system. The system processes these requests after every session duration interval has passed. The default value is **1000.**

**SetNotificationMode(TestMode mode)** - when **None**, the SDK disables Push Notifications for the device. Use an **iOS Test Token** or an **Android Test Token** for testing purposes, and in production use a **Production Token.** The SDK uses the supplied mode for sending Push Notifications. The default value is **None.**

**DisableAutomaticCrashReporting()** - turns off Automatic Crash Reporting. When **enabled**, the SDK will catch exceptions and automatically report them to the Countly server. It's enabled by default.

**SetUserProperties(Dictionary\<string, object> userProperties)** - sets user properties (custom or predefined) that will be sent to the server as soon as possible after initialization. See the [User Profiles](#setting-user-properties) section for the list of predefined keys.

**DisableAutoSendUserPropertiesOnSessions()** - by default, recorded user properties are automatically sent together with session requests. Call this to disable that behavior; user properties will then only be sent when you call `Countly.Instance.UserProfile.Save()` or when another request flushes them. The default value is **enabled**.

**SetLogListener(Action\<string, LogLevel> logListener)** - receives the log messages of the SDK. See [Log Listener](#log-listener).

**SetGlobalCrashFilterCallback(GlobalCrashFilterCallback callback)** - changes or drops a crash before its report is sent. See [Crash Filtering](#crash-filtering).

**EnableManualSessionControl()** - lets you begin, update and end the sessions yourself. See [Manual Sessions](#manual-sessions).

**EnableManualSessionControlHybridMode()** - lets the SDK update the sessions that you begin and end. See [Hybrid Mode](#hybrid-mode).

**EnableAutomaticViewTracking()** - records every scene as a view. See [Automatic Views](#automatic-views).

**SetAutomaticViewTrackingExclusions(string[] sceneNames)** - leaves out scenes from the automatic views.

**DisableViewRestartForManualRecording()** - leaves the views stopped when the app comes back from the background.

**EnableRemoteConfigAutomaticTriggers()** - downloads the remote config values automatically. See [Automatic Remote Config Triggers](#automatic-remote-config-triggers).

**EnableRemoteConfigValueCaching()** - keeps the remote config values after a device ID change until new ones are downloaded.

**RemoteConfigRegisterGlobalCallback(RCDownloadCallback callback)** - registers a callback for every remote config download.

**EnrollABOnRCDownload()** - enrolls the user into the A/B tests of the downloaded remote config values.

**EnableTempConsentMode()** - records in memory until the user has decided about the consent. See [Temporary Consent Mode](#temporary-consent-mode).

**SetSDKBehaviorSettings(string sdkBehaviorSettings)** - provides the SDK Behavior Settings that apply until the SDK has the first answer of the server. See [SDK Behavior Settings](#sdk-behavior-settings).

**DisableSDKBehaviorSettingsUpdates()** - turns the requests for the SDK Behavior Settings off.

**DisableHealthCheck()** - turns the health check request off. See [SDK Health Checks](#sdk-health-checks).

**SetRequestTimeoutDuration(int seconds)** - sets how many seconds a request waits for the server. A large request gets more time. The default value is **30**.

**SetFailedRequestCooldown(int seconds)** - sets how many seconds the SDK waits after a failed request before it tries again. The default value is **60**.

**DisableBackoffMechanism()** - turns the pause after a slow answer of the server off. See [Backoff Mechanism](#backoff-mechanism).

**AddCustomNetworkRequestHeaders(Dictionary\<string, string> headers)** - adds HTTP headers to every request. See [Custom HTTP Header Values](#custom-http-header-values).

**EnableRequestCompression()** - compresses large requests. See [Request Compression](#request-compression).

### SDK Behavior Settings

You can control the SDK from your Countly server. Changes that you make on **Utilities > SDK Manager > SDK Behavior Settings****Manage > General > SDKs > Behavior settings** affect the SDK directly, without a new version of your app. For example, you can turn a feature off, change a limit or an interval, or block events by their names.

The SDK asks for the settings at the end of each initialization, and every 4 hours while the app runs. It stores the answer, so the settings apply from the beginning of the next start. They take precedence over the values of your `CountlyConfiguration`. When a setting is removed on the server, your own value applies again. The settings for the content zone have no effect on the Unity SDK.

#### Providing Settings

On the first start, the SDK has no answer of the server yet. If this matters for your app, you can provide the settings yourself, in the format of the server's answer. The SDK uses them until the server has answered once. This example limits the length of a key to 64 characters:

```csharp
config.SetSDKBehaviorSettings("{\"v\":2,\"t\":1742459739383,\"c\":{\"lkl\":64}}");
```

#### Disabling Updates

You can turn the requests for the settings off. Settings that are already stored or provided still apply:

```csharp
config.DisableSDKBehaviorSettingsUpdates();
```

### SDK Health Checks

Once after each initialization, the SDK sends a small health check request to the server. It reports how many warnings and errors the SDK logged, the last request that the server refused, how often the session, event, view and crash methods were called, and which known problems occurred. This helps to find problems of an integration. It contains no data that your app recorded. If you do not want this request, you can disable it:

```csharp
config.DisableHealthCheck();
```

### Custom HTTP Header Values

You can add HTTP headers to every request, for example a token for a proxy:

```csharp
config.AddCustomNetworkRequestHeaders(new Dictionary<string, string> {
  { "X-Token", "first token" }
});
```

You can also change them later. A header with the same name replaces the earlier one, and the value null takes it back:

```csharp
Countly.Instance.AddCustomNetworkRequestHeaders(new Dictionary<string, string> {
  { "X-Token", "next token" }
});
```

A WebGL build can only send them to a server that allows them (CORS).

### Request Compression

The SDK can compress large requests with gzip, which saves mobile data. It does this only when your server supports it (version 27.0.1 and later). The option is off by default:

```csharp
config.EnableRequestCompression();
```

The SDK learns from the answer with the SDK Behavior Settings whether the server supports this, so it does not compress while these updates are disabled.

### Backoff Mechanism

When the server needs 10 seconds or more for an answer, the SDK waits for a minute before it sends more stored requests, so that the server can recover. It keeps recording meanwhile. The mechanism is on by default. To turn it off, call:

```csharp
config.DisableBackoffMechanism();
```

After a request that failed, the SDK waits too, for 60 seconds by default, and then tries the same request again. It tries earlier when the app goes to the background or comes back. You can change this time, and how long a request waits for the server:

```csharp
config.SetFailedRequestCooldown(30)
  .SetRequestTimeoutDuration(20);
```

### Example Integrations

To look at our sample application, download the sample project from [GitHub repo](http://github.com/countly/countly-sdk-unity) and open the scene 'ExampleUsageScene.unity' in the folder 'Assets/Countly/Example/Scenes'. The script 'CountlyEntryPoint.cs' in the folder 'Assets/Countly/Example/Scripts' shows how most of the functionality can be used.

### Checking If the SDK Has Been Initialized

In case you would like to check if init has been called, you may use the following property:

```csharp
Countly.Instance.IsSDKInitialized;
```

### SDK Internal Limits

SDK does have configurable fields to manipulate the internal SDK value and key limits. If values or keys provided by the user, would exceed the limits, they would be truncated. These are the methods that let's you set limits. For further details please have a look [here](https://support.countly.com/hc/en-us/articles/9290669873305#sdk_internal_limits).

#### Key Length

**SetMaxKeyLength(int length) -** maximum size of all string keys. The default value is **128**.

```csharp
CountlyConfiguration configuration = new CountlyConfiguration(appKey, serverUrl)
  .SetMaxKeyLength(120);
```

#### Value Size

**SetMaxValueSize(int size) -** maximum size of all values in our key-value pairs. The default value is **256**.

```csharp
CountlyConfiguration configuration = new CountlyConfiguration(appKey, serverUrl)
  .SetMaxValueSize(240);
```

#### Picture URL Size

**SetMaxValueSizePicture(int size) -** maximum length of the URL of the user's picture. "SetMaxValueSize" does not change it. The default value is **4096**.

```csharp
config.SetMaxValueSizePicture(2048);
```

#### Segmentation Values

**SetMaxSegmentationValues(int values) -** maximum amount of custom (dev provided) segmentation in one event. The default value is **100**.

```csharp
CountlyConfiguration configuration = new CountlyConfiguration(appKey, serverUrl)
  .SetMaxSegmentationValues(35);
```

#### Breadcrumb Count

**SetMaxBreadcrumbCount(int amount)** - maximum amount of breadcrumbs. The default value is **100**.

```csharp
CountlyConfiguration configuration = new CountlyConfiguration(appKey, serverUrl)
  .SetMaxBreadcrumbCount(101);
```

#### Stack Trace Lines Per Thread

**SetMaxStackTraceLinesPerThread(int lines) -** limits how many stack trace lines would be recorded per thread. The default value is **30**.

```csharp
CountlyConfiguration configuration = new CountlyConfiguration(appKey, serverUrl)
  .SetMaxStackTraceLinesPerThread(32);
```

#### Stack Trace Line Length

**SetMaxStackTraceLineLength(int length) -** limits how many characters are allowed per stack trace line, and in the message of a crash. The default value is **200**.

```csharp
CountlyConfiguration configuration = new CountlyConfiguration(appKey, serverUrl)
  .SetMaxStackTraceLineLength(230);
```

### Custom Metrics

In certain situations, such as beginning a session or requesting remote config, the SDK sends device metrics. You have the flexibility to override the sent metrics, such as the operating system for a specific variant, or to provide your own custom metrics by using `SetMetricOverride`.

Example:

```csharp
// overriding default metrics
Dictionary<string, string> overridenMetrics = new Dictionary<string, string>();
overridenMetrics.Add("_os", "CustomOS");
configuration.SetMetricOverride(overridenMetrics);

// providing custom metrics
Dictionary<string, string> customMetric = new Dictionary<string, string>();
customMetric.Add("customMetric", "CustomValue");
configuration.SetMetricOverride(customMetric);
```

For more information about metric keys, you can refer [here](https://support.countly.com/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HABT18WWYQ2QYPZY3GHZBA9B) for a comprehensive list and descriptions of available metrics.

The SDK sends the metrics at the start of each session. You can also send them at any other time, for example after the player changed the language, so that the user profile on the server has the new values:

```csharp
Countly.Instance.RecordMetrics();

// with values that count only for this call
Countly.Instance.RecordMetrics(new Dictionary<string, string> { { "_locale", "de_DE" } });
```

While consent is required, this needs the "Sessions" consent.

### Setting Event Queue Threshold

In SDK configuration, you may limit the number of events that can be recorded internally by the system before they can all be sent together in one request. Example:

```csharp
CountlyConfiguration configuration = new CountlyConfiguration(appKey, serverUrl)
  .SetEventQueueSizeToSend(500);

Countly.Instance.Init(configuration);
```

Once the threshold limit is reached, the system groups all recorded events and sends them to the server.

The SDK never waits for more than 1,000 events.

### Setting Maximum Request Queue Size

When you initialize Countly, you can specify a value for the StoredRequestLimit flag. This flag limits the number of requests that can be stored in the request queue when the Countly server is unavailable or experiencing connection problems.

If the server is down, requests sent to it will be queued on the device. If the number of queued requests becomes excessive, it can cause problems with delivering the requests to the server, and can also take up valuable storage space on the device. To prevent this from happening, the StoredRequestLimit flag limits the number of requests that can be stored in the queue.

If the number of requests in the queue reaches the StoredRequestLimit limit, the oldest requests in the queue will be dropped, and the newest requests will take their place. This ensures that the queue doesn't become too large, and that the most recent requests are prioritized for delivery.

If you do not specify a value for the StoredRequestLimit flag, the default setting of 1,000 will be used.

```csharp
CountlyConfiguration configuration = new CountlyConfiguration(appKey, serverUrl)
  .SetMaxRequestQueueSize(500);
```

You can also drop the requests that could not be sent for a long time. This option takes the age in hours. By default, the SDK keeps every request:

```csharp
config.SetRequestDropAgeHours(72);
```

### Interacting with the Internal Request Queue

The SDK stores its requests and sends them one after the other. You can start sending them right away, also when the last one failed a short time ago:

```csharp
Countly.Instance.AttemptToSendStoredRequests();
```

During the pause after a slow answer of the server, the requests wait until it ends. See [Backoff Mechanism](#backoff-mechanism).

To delete the events and requests that are not sent yet, call:

```csharp
Countly.Instance.FlushQueues();
```

Stored requests keep the app key they were recorded with. After a change of the app key, you can move them to the new app, or drop them:

```csharp
// set the current app key in every stored request
Countly.Instance.ReplaceAllAppKeysInQueueWithCurrentAppKey();

// remove the stored requests of other app keys
Countly.Instance.RemoveDifferentAppKeysFromQueue();
```

### Changing the Server URL and App Key

You can move the SDK to another server, or let it report to another app, after initialization:

```csharp
Countly.Instance.ChangeServerUrl("https://your.new.server.ly");
Countly.Instance.ChangeAppKey("NEW_APP_KEY");
```

After a change of the server URL, all stored and later requests go to the new server. The app key stays the same, so the new server must know it. An invalid URL is ignored.

Before a change of the app key, the SDK closes what belongs to the old app: it stops the running views, queues the recorded events and user profile changes, and ends the running session. Then it removes the remote config values of the old app, and begins a session for the new app if one was running. An empty key or the key in use is ignored.

Both changes are kept in memory only: the next initialization uses the server URL and the app key of the configuration.

### Extended Device ID Management

In most cases, [SetId](#changing-device-id) is enough, as it automatically chooses whether to merge data or count a new user based on the current device ID type. If you need to control that behavior manually, you can use the following two methods directly.

> [!WARNING]
> **Performance risk.** Changing device id with server merging results in huge load on server as it is rewriting all the user history. This should be done only once per user.

**Changing Device ID with Server Merge**

In case your application authenticates users, you might want to change the ID to the one in your backend after he has logged in. This helps you identify a specific user with a specific ID on a device he logs in, and the same scenario can also be used in cases this user logs in using a different way (e.g another tablet, another mobile phone, or web). In this case, any data stored in your Countly server database associated with the current device ID will be transferred (merged) into the user profile with the device id you specified in the following method call:

```csharp
await Countly.Instance.Device.ChangeDeviceIdWithMerge("New Device Id");
```

**Changing Device ID without Server Merge**

You might want to track information about another separate user that starts using your app (changing apps account), or your app enters a state where you no longer can verify the identity of the current user (user logs out). In that case, you can change the current device ID to a new one without merging their data. You would call:

```csharp
await Countly.Instance.Device.ChangeDeviceIdWithoutMerge("New Device Id");
```

Doing it this way, will not merge the previously acquired data with the new id.

## FAQ

### What Information is Collected by the SDK

The following description mentions data that is collected by SDK to perform their functions and implement the required features. Before any of it is sent to the server, it is stored locally. For further information please have a look [here](https://support.countly.com/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HJ5MD0WB97PA9Z04NG2G0AKC).

- When generating a device ID, if no custom ID is provided, the SDK will use:

  - Android: md5 of ANDROID_ID
  - iOS: It will be vendor id and advertising id as a fallback
  - Windows Store Apps: It will be advertising id
  - Windows Standalone: It will be hash from the concatenation of strings taken from computer system hardware classes.
