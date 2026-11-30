---
title: "Android SDK (19.02) > User Consent management"
id: 360038842151
url: https://support.countly.com/hc/en-us/articles/360038842151-Android-SDK-19-02
section: "SDK Archive"
edited_at: 2026-05-19T13:49:09Z
page: ../android-sdk-19-02.md
---

## User Consent management

> [!WARNING]
> **This feature is available from 18.04**

To be compliant with GDPR, starting from 18.04, Countly provides ways to toggle different Countly features on/off depending on the given consent.

By default the requirement for consent is disabled. To enable it, you have to call `setRequiresConsent` with `true`, before initializing Countly.

```java
Countly.sharedInstance().setRequiresConsent(true);
Countly.sharedInstance().init(appC, COUNTLY_SERVER_URL, COUNTLY_APP_KEY);
```

By default no consent is given. That means that if no consent is enabled, Countly will not work and no network requests, related to features, will be sent. When consent status of a feature is changed, that change will be sent to the Countly server.

For all features, except `push`, consent is not persistent and will have to be set every time before countly init. Therefore the storage and persistance of given consent falls on the sdk integrator.

Consent for features can be given and revoked at any time, but if it is given after Countly init, some features might work partially.

If consent is removed, but the appropriate function can't be called before the app closes, it should be done at next app start so that any relevant server side features could be disabled (like reverse geo ip for location)

Feature names in the Android SDK are stored as static fields in the class called `CountlyFeatureNames`.

The current features are: * `sessions` - tracking when, how often and how long users use your app * `events` - allow sending custom events to server * `views` - allow tracking which views user visits * `location` - allow sending location information * `crashes` - allow tracking crashes, exceptions and errors * `attribution` - allow tracking from which campaign did user come * `users` - allow collecting/providing user information, including custom properties * `push` - allow push notifications * `starRating` - allow to send their rating and feedback

### Feature groups

Features can be grouped into groups. With this you can give/remove consent to multiple features in the same call. They can be created using `createFeatureGroup`. Those groups are not persistent and have to be created on every restart.

```text
// prepare features that should be added to the group
String[] groupFeatures = new String[]{ Countly.CountlyFeatureNames.sessions, Countly.CountlyFeatureNames.location };

// create the feature group
Countly.sharedInstance().createFeatureGroup("groupName", groupFeatures);
```

### Changing consent

There are 3 ways of changing feature consent: * `giveConsent`/`removeConsent` - gives or removes consent to a specific feature

```text
// give consent to "sessions" feature
Countly.sharedInstance().giveConsent(new String[]{Countly.CountlyFeatureNames.sessions});

// remove consent from "sessions" feature
Countly.sharedInstance().removeConsent(new String[]{Countly.CountlyFeatureNames.sessions});
```

- `setConsent` - set consent to a specific (true/false) value

```text
// give consent to "sessions" feature
Countly.sharedInstance().setConsent(new String[]{Countly.CountlyFeatureNames.sessions}, true);

// remove consent from "sessions" feature
Countly.sharedInstance().setConsent(new String[]{Countly.CountlyFeatureNames.sessions}, false);
```

- `setConsentFeatureGroup` - set consent for a feature group to a specific (true/false) value

```text
// prepare features that should be added to the group
String[] groupFeatures = new String[]{ Countly.CountlyFeatureNames.sessions, Countly.CountlyFeatureNames.location };

String groupName = "featureGroup1";

// give consent to "sessions" feature
Countly.sharedInstance().setConsentFeatureGroup(groupName, true);

// remove consent from "sessions" feature
Countly.sharedInstance().setConsentFeatureGroup(groupName, false);
```
