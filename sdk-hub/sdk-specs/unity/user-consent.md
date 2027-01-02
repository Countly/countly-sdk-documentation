---
title: "Unity > User Consent"
id: 360037813851
url: https://support.countly.com/hc/en-us/articles/360037813851-Unity
section: "SDK Specs"
edited_at: 2026-12-28T10:31:56Z
page: ../unity.md
---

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
