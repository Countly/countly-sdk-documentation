---
title: "Flutter > User Consent"
id: 360037944212
url: https://support.countly.com/hc/en-us/articles/360037944212-Flutter
section: "SDK Specs"
edited_at: 2026-12-02T01:37:51Z
page: ../flutter.md
---

## User Consent

For compatibility with data protection regulations, such as GDPR, the Countly Flutter SDK allows developers to enable/disable any feature at any time depending on user consent. More information about GDPR [can be found here.](https://countly.com/blog/importance-of-gdpr)

You can use CountlyConsent interface (e.g `CountlyConsent.sessions`) to reach all possible consent options.
Currently, available features with consent control are as follows:

- sessions - tracking when, how often and how long users use your app.
- events - allow sending events to the server.
- views - allow tracking which views user visits.
- location - allow sending location information.
- crashes - allow tracking crashes, exceptions and errors.
- attribution - allow tracking from which campaign did user come.
- users - allow collecting/providing user information, including custom properties.
- push - allow push notifications
- starRating - allow sending their rating and feedback
- apm - allow application performance monitoring
- remoteConfig - allows downloading remote config values from your server
- content - allow to enter content zone to receive contents from the server.
- feedback - allow showing feedback widgets (NPS, survey and rating widgets).
- metrics - allow sending device metrics, such as the device model and the operating system version.

### Setup During Init

By default the requirement for consent is disabled. To enable it, you have to call `setRequiresConsent` with true, before initializing Countly.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setRequiresConsent(true);
```

By default, no consent is given. That means that if no consent is enabled, Countly will not work and no network requests, related to features, will be sent. When the consent status of a feature is changed, that change will be sent to the Countly server.

To give consent during initialization, you have to call `setConsentEnabled`on the config object with an array of consent values. Or, you can use `giveAllConsents`for all consent values.

```java
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setConsentEnabled([CountlyConsent.location, CountlyConsent.sessions, CountlyConsent.attribution, CountlyConsent.push, CountlyConsent.events, CountlyConsent.views, CountlyConsent.crashes, CountlyConsent.users, CountlyConsent.starRating, CountlyConsent.apm, CountlyConsent.feedback, CountlyConsent.remoteConfig, CountlyConsent.content, CountlyConsent.metrics]);

// or give all consents
config.giveAllConsents();
```

The Countly SDK does not persistently store the status of given consents except push notifications. You are expected to handle receiving consent from end-users using proper UIs depending on your app's context. You are also expected to store them either locally or remotely. Following this step, you will need to call the `giveConsent` method on each app launch depending on the permissions you managed to get from the end-users.

Ideally you would give consent during initialization.

### Changing Consent

The end-user can change their mind about consents at a later time.

To reflect these changes in the Countly SDK, you can use the `removeConsent` or `giveConsent` methods.

```java
//give consent values after init
Countly.giveConsent([CountlyConsent.events, CountlyConsent.views, CountlyConsent.starRating, CountlyConsent.crashes]);

//remove consent values after init
Countly.removeConsent([CountlyConsent.events, CountlyConsent.views, CountlyConsent.starRating, CountlyConsent.crashes]);
```

You can also either give or remove consent to all possible SDK features:

```java
//give consent to all features
Countly.giveAllConsent();

//remove consent from all features
Countly.removeAllConsent();
```
