---
title: "Android > User Consent"
id: 360037754031
url: https://support.countly.com/hc/en-us/articles/360037754031-Android
section: "SDK Specs"
edited_at: 2026-11-30T13:15:31Z
page: ../android.md
---

## User Consent

In an effort to comply with GDPR Countly provides ways to toggle different Countly features on/off depending on the given consent.

More information about GDPR can be found [here](https://medium.com/countly/countly-the-gdpr-how-worlds-leading-mobile-and-web-analytics-platform-can-help-organizations-5015042fab27).

### Setup During Init

The requirement for consent is disabled by default. To enable it, you will have to call `setRequiresConsent` with `true` before initializing Countly.

```java
CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.setRequiresConsent(true);
Countly.sharedInstance().init(config);
```

By default, no consent is given. That means that if no consent is enabled, Countly will not work and no network requests related to its features will be sent. When the consent status of a feature is changed, that change will be sent to the Countly server.
With below calls, consents for features will be given while initializing the SDK.

```java
// give all consents for all features
config.giveAllConsents()

// give consents for the features which specified below
config.setConsentEnabled(String[] featureNames)
```

For all features, except `push`, consent is not persistent and will have to be set each time before Countly init. Therefore, the storage and persistence of the given consent falls on the SDK integrator.

Consent for features may be given and revoked at any time, but if it is given after Countly init, some features may only work in part.

If consent is removed, but the appropriate function can't be called before the app closes, it should be done upon the next app start, so that any relevant server-side features may be disabled (such as the reverse geo IP for location).

Feature names in the Android SDK are stored as static fields in the class called `CountlyFeatureNames`.

The current features are:

* `sessions` - tracking when, how often and how long users use your app.

*`events` - allow sending events to the server.

* `views` - allow the tracking of which views user visits.

*`location` - allow the sending of location information.

* `crashes` - allow the tracking of crashes, exceptions, and errors.

*`attribution` - allow tracking of which campaign did the user come from.

* `users` - allow the collecting/providing of user information, including custom properties.

*`push` - allow push notifications.

* `starRating` - allow their rating and feedback to be sent.

*`apm` - allow usage of APM features and collection of APM related. data

* `feedback` - allow to show the survey and nps feedback widgets.

* `remoteConfig` - allow to download remote config values from your server.

* `content` - allow to enter content zone to receive contents from the server.

* `metrics` - allow to send manual metrics data

### Changing Consent

There are 4 ways of changing feature consent:

- `giveConsentAll`/`removeConsentAll`

```java
// give consent for all features
Countly.sharedInstance().consent().giveConsentAll()

// remove consent for all features
Countly.sharedInstance().consent().removeConsentAll()
```

- `giveConsent`/`removeConsent` - gives or removes consent to a specific feature.

```java
// give consent to "sessions" feature
Countly.sharedInstance().consent().giveConsent(new String[]{Countly.CountlyFeatureNames.sessions});

// remove consent from "sessions" feature
Countly.sharedInstance().consent().removeConsent(new String[]{Countly.CountlyFeatureNames.sessions});
```

- `setConsent` - set consent to a specific (true/false) value

```java
// give consent to "sessions" feature
Countly.sharedInstance().consent().setConsent(new String[]{Countly.CountlyFeatureNames.sessions}, true);

// remove consent from "sessions" feature
Countly.sharedInstance().consent().setConsent(new String[]{Countly.CountlyFeatureNames.sessions}, false);
```

- `setConsentFeatureGroup` - set consent for a feature group to a specific (true/false) value

```java
// prepare features that should be added to the group
// features groups need to be created before setting consent for them, see below
String[] groupFeatures = new String[]{ Countly.CountlyFeatureNames.sessions, Countly.CountlyFeatureNames.location };

String groupName = "featureGroup1";

// give consent to "sessions" and "location" feature with a single consent group call
Countly.sharedInstance().consent().setConsentFeatureGroup(groupName, true);

// remove consent from "sessions" and "location" feature with a single consent group call
Countly.sharedInstance().consent().setConsentFeatureGroup(groupName, false);
```

To check whether a feature has consent:

```java
boolean eventsAllowed = Countly.sharedInstance().consent().getConsent(Countly.CountlyFeatureNames.events);
```

To print the consent state of every feature to the SDK log, for example while debugging (logging must be enabled):

```java
Countly.sharedInstance().consent().checkAllConsent();
```

### Feature Groups

Features may be put into groups. By doing this, you may give/remove consent to multiple features in the same call. They may be created using `createFeatureGroup`. Those groups are not persistent and must be created on every restart.

```java
// prepare features that should be added to the group
String[] groupFeatures = new String[]{ Countly.CountlyFeatureNames.sessions, Countly.CountlyFeatureNames.location };

// create the feature group
Countly.sharedInstance().consent().createFeatureGroup("groupName", groupFeatures);
```
