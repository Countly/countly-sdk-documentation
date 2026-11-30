---
title: "Xamarin (Android) > User Consent management"
id: 360037813691
url: https://support.countly.com/hc/en-us/articles/360037813691-Xamarin-Android
section: "SDK Archive"
edited_at: 2026-05-19T10:46:19Z
page: ../xamarin-android.md
---

## User Consent management

> [!WARNING]
> This feature is available from 18.04

To be compliant with GDPR, starting from 18.04, Countly provides ways to toggle different Countly features on/off depending on the given consent.

By default the requirement for consent is disabled. To enable it, you have to call `SetRequiresConsent` with `true`, before initializing Countly.

```csharp
Countly.SharedInstance().SetRequiresConsent(true);
```

By default, no consent is given. That means that if no consent is enabled, Countly will not work and no network requests, related to features, will be sent. When consent status of a feature is changed, that change will be sent to the Countly server.

For all features, except `Push`, consent is not persistent and will have to be set every time before countly Init. Therefore the storage and persistence of given consent fall on the SDK integrator.

Consent for features can be given and revoked at any time, but if it is given after Countly init, some features might work partially.

If consent is removed, but the appropriate function can't be called before the app closes, it should be done at next app start so that any relevant server-side features could be disabled (like reverse geo IP for location)

Feature names in the Android SDK are stored as static fields in the class called `CountlyFeatureNames`.

The current features are: * `sessions` - tracking when, how often and how long users use your app * `events` - allow sending events to the server * `views` - allow tracking which views user visits * `location` - allow sending location information * `crashes` - allow tracking crashes, exceptions and errors * `attribution` - allow tracking from which campaign did user come * `users` - allow collecting/providing user information, including custom properties * `push` - allow push notifications * `starRating` - allow to send their rating and feedback

### Feature groups

Features can be grouped into groups. With this, you can give/remove consent to multiple features in the same call. They can be created using `createFeatureGroup`. Those groups are not persistent and have to be created on every restart.

### Changing consent

There are 3 ways of changing feature consent: * `GiveConsent`/`RemoveConsent` - gives or removes consent to a specific feature.

```csharp
 // give consent to "sessions" feature
Countly.SharedInstance().GiveConsent(new string[] { Countly.CountlyFeatureNames.Sessions });

// remove consent from "sessions" feature
Countly.SharedInstance().RemoveConsent(new string[] { Countly.CountlyFeatureNames.Sessions });
```

- `SetConsent` - set consent to a specific (true/false) value

```csharp
 // give consent to "sessions" feature
Countly.SharedInstance().SetConsent(new string[] {
  Countly.CountlyFeatureNames.Sessions }, true);

// remove consent from "sessions" feature
Countly.SharedInstance().SetConsent(new string[] { Countly.CountlyFeatureNames.Sessions }, false);
```

- `SetConsentFeatureGroup` - set consent for a feature group to a specific (true/false) value

```csharp
 // prepare features that should be added to the group
string[] groupFeatures = new string[] {
  Countly.CountlyFeatureNames.Sessions,
  Countly.CountlyFeatureNames.Location };

string groupName = "featureGroup1";

// give consent to "sessions" feature
Countly.SharedInstance().SetConsentFeatureGroup(groupName, true);

// remove consent from "sessions" feature
Countly.SharedInstance().SetConsentFeatureGroup(groupName, false);
```
