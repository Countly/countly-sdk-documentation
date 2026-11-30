---
title: "Unity (22.02.0) > User consent"
id: 13578391556121
url: https://support.countly.com/hc/en-us/articles/13578391556121-Unity-22-02-0
section: "SDK Archive"
edited_at: 2026-05-19T16:10:27Z
page: ../unity-22-02-0.md
---

## User consent

In an effort to comply with GDPR, starting from 20.11.1, Unity Countly SDK provides ways to toggle different Countly features on/off depending on the given consent.

### Setup during init

The requirement for consent is disabled by default. To enable it, you will have to set `RequiresConsent` value `true` before initializing Countly.

```
CountlyConfiguration configuration = new CountlyConfiguration {
ServerUrl = "https://try.count.ly/",
AppKey = "YOUR_APP_KEY",
EnableConsoleLogging = true,
NotificationMode = TestMode.AndroidTestToken,
RequiresConsent = true
};

Countly.Instance.Init(configuration);
```

By default, when consent is required, no consent is given. If no consent is given, SDK will not work and no network requests related to its features will be sent. When the consent status of a feature is changed, that change will be sent to the Countly server.

Set consent is not persistent and will have to be set each time before Countly init. Therefore, the storage and persistence of the given consent fall on the SDK integrator.

Consent for features may be given and revoked at any time, but if it is given after Countly init, some features may only work in part.

Feature names in the **Unity SDK,** are stored as **Enum** called `Consents`.

The current features are:

* `Sessions` - tracking when, how often, and how long users use your app

* `Events` - allow sending events to the server

* `Views` - allow the tracking of which views user visits

* `Location` - allow the sending of location information

* `Crashes` - allow the tracking of crashes, exceptions, and errors

* `Users` - allow the collecting/providing of user information, including custom properties

* `Push` - allow push notifications

* `StarRating` - allow their rating and feedback to be sent

* `RemoteConfig` - allow downloading remote config values from your server

In case consent is required, you may give consent to features before the SDK Init call. These features consents are not persistent and must be given on every restart.

```
// prepare consents that should be given
```

```
Consents[] consents = new Consents[] { Consents.Users, Consents.Location;
```

```
// give consents to the features
```

```
configuration.GiveConsent(consents);
```

### Changing consent

After init call, use `Countly.Instance.Consents.` to change consent.

There are 2 ways of changing feature consent:

- `GiveConsent`/`RemoveConsent` - gives or removes consent to a specific feature.

```java
// give consent to "sessions" feature
```

```
Countly.Instance.Consents.GiveConsent(new Consents[] { Consents.Sessions});
```

```java
// remove consent from "sessions" feature
```

```
Countly.Instance.Consents.RemoveConsent(new Consents[] { Consents.Sessions});
```

- `GiveConsentAll` / `RemoveAllConsent`- gives or removes all consents.

```
// Give consent to all features
```

```
Countly.Instance.Consent.GiveConsentAll();
```

```
// Remove consent from all features
```

```
Countly.Instance.Consent.RemoveAllConsent();
```

### Feature groups

Consents may be put into groups. By doing this, you may give/remove consent to multiple features in the same call. Groups may be created using `CreateConsentGroup` call during SDK configuration. Those groups are not persistent and must be created on every restart. During SDK configuration consents to groups may be given by using `GiveConsentToGroup`.

```java
// prepare consents that should be added to the group
```

```java
Consents[] consents = new Consents[] { Consents.Users, Consents.Location;
```

```java
// create the Consent group
```

```java
configuration.CreateConsentGroup("User-Consents", consents);
```

```java
// give consent to the provide consent group
```

```java
configuration.GiveConsentToGroup("User-Consents");
```

After init has been called, use `GiveConsentToGroup` / `RemoveConsentOfGroup` to give or remove consent for a feature group.

Example:

```java
// prepare array of groups
```

```
string[] groupName = new string[]{ "User-Consents", "Events-Consents" };
```

```java
// give consent to groups
```

```
Countly.Instance.Consent.GiveConsentToGroup(groupName);
```

```java
// remove consent of groups
```

```
Countly.Instance.Consent.RemoveConsentOfGroup(groupName);
```
