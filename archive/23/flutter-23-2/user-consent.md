---
title: "Flutter (23.2) > User consent"
id: 20143743115801
url: https://support.countly.com/hc/en-us/articles/20143743115801-Flutter-23-2
section: "SDK Archive"
edited_at: 2023-06-29T16:26:15Z
page: ../flutter-23-2.md
---

## User consent

For compatibility with data protection regulations, such as GDPR, the Countly Flutter SDK allows developers to enable/disable any feature at any time depending on user consent. More information about GDPR [can be found here.](https://support.countly.com/hc/en-us/articles/360037997132)

Currently, available features with consent control are as follows:

- sessions - tracking when, how often and how long users use your app.
- events - allow sending events to the server.
- views - allow tracking which views user visits.
- location - allow sending location information.
- crashes - allow tracking crashes, exceptions and errors.
- attribution - allow tracking from which campaign did user come.
- users - allow collecting/providing user information, including custom properties.
- push - allow push notifications
- star-rating - allow sending their rating and feedback
- apm - allow application performance monitoring
- remote-config - allows downloading remote config values from your server

### Setup During Init

By default the requirement for consent is disabled. To enable it, you have to call `setRequiresConsent` with true, before initializing Countly.

```javascript
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setRequiresConsent(true);
```

By default, no consent is given. That means that if no consent is enabled, Countly will not work and no network requests, related to features, will be sent. When the consent status of a feature is changed, that change will be sent to the Countly server.

To give consent during initialization, you have to call `setConsentEnabled`on the config object with an array of consent values.

```javascript
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setConsentEnabled(["location", "sessions", "attribution", "push", "events", "views", "crashes", "users", "push", "star-rating", "apm", "feedback", "remote-config"])
```

The Countly SDK does not persistently store the status of given consents except push notifications. You are expected to handle receiving consent from end-users using proper UIs depending on your app's context. You are also expected to store them either locally or remotely. Following this step, you will need to call the `giveConsentInit` method on each app launch depending on the permissions you managed to get from the end-users.

Ideally you would give consent during initialization.

### Changing Consent

The end-user can change their mind about consents at a later time.

To reflect these changes in the Countly SDK, you can use the `removeConsent` or `giveConsent` methods.

```javascript
//give consent values after init
Countly.giveConsent(["events", "views", "star-rating", "crashes"]);

//remove consent values after init
Countly.removeConsent(["events", "views", "star-rating", "crashes"]);
```

You can also either give or remove consent to all possible SDK features:

```javascript
//give consent to all features
Countly.giveAllConsent();

//remove consent from all features
Countly.removeAllConsent();
```
