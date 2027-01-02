---
title: "Unity > View Tracking"
id: 360037813851
url: https://support.countly.com/hc/en-us/articles/360037813851-Unity
section: "SDK Specs"
edited_at: 2026-12-28T10:31:56Z
page: ../unity.md
---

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
