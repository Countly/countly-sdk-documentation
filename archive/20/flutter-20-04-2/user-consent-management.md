---
title: "Flutter (20.04.2) > User consent management"
id: 900005264923
url: https://support.countly.com/hc/en-us/articles/900005264923-Flutter-20-04-2
section: "SDK Archive"
edited_at: 2026-05-19T16:04:48Z
page: ../flutter-20-04-2.md
---

## User consent management

For compatibility with data protection regulations, such as GDPR, the Countly iOS SDK allows developers to enable/disable any feature at any time depending on user consent.

By default the requirement for consent is disabled. To enable it, you have to call `setRequiresConsent` with true, before initializing Countly.

```javascript
Countly.setRequiresConsent(true);
```

By default no consent is given. That means that if no consent is enabled, Countly will not work and no network requests, related to features, will be sent. When the consent status of a feature is changed, that change will be sent to the Countly server.

The Countly SDK does not persistently store the status of given consents except push notifications. You are expected to handle receiving consent from end-users using proper UIs depending on your app's context. You are also expected to store them either locally or remotely. Following this step, you will need to call the`giveConsent` methods on each app launch, right after`Countly.init` depending on the permissions you managed to get from the end-users.

The ideal location for giving consent is after `Countly.init` and before `Countly.start()`. Consent for features can be given and revoked at any time, but if it is given after`Countly.start()` , some features might work partially.

If consent is removed, but the appropriate function can't be called before the app closes, it should be done at next app start so that any relevant server-side features could be disabled (like reverse geo ip for location)

Currently, available features with consent control are as follows:

- sessions - tracking when, how often and how long users use your app
- events - allow sending custom events to the server
- views - allow tracking which views user visits
- location - allow sending location information
- crashes - allow tracking crashes, exceptions and errors
- attribution - allow tracking from which campaign did user come
- users - allow collecting/providing user information, including custom properties
- push - allow push notifications
- star-rating - allow sending their rating and feedback
- apm - allow application performance monitoring

### Giving consents

To give consent for features, you can use the `giveConsent`method by passing the feature names as an Array:

```javascript
Countly.giveConsent(["events", "views", "star-rating", "crashes"]);
```

### Removing consents

If the end-user changes his/her mind about consents at a later time, you will need to reflect this in the Countly SDK using the `removeConsent`method:

```javascript
Countly.removeConsent(["events", "views", "star-rating", "crashes"]);
```

### Giving all consents

If you would like to give consent for all the features, you can use the `giveAllConsent` method:

```javascript
Countly.giveAllConsent();
```

### Removing all consents

If you would like to remove consent for all the features, you can use the `removeAllConsent` method:

```javascript
Countly.removeAllConsent();
```
