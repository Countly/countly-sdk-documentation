---
title: "React Native (Bridge) > User Consent"
id: 360037813231
url: https://support.countly.com/hc/en-us/articles/360037813231-React-Native-Bridge
section: "SDK Specs"
edited_at: 2026-12-02T05:24:20Z
page: ../react-native-bridge.md
---

## User Consent

Being compliant with GDPR and other data privacy regulations, Countly provides ways to toggle different Countly tracking features on or off depending on a user's given consent. For more details, please review the [Compliance Hub plugin](https://support.countly.com/hc/en-us/articles/4404570865433-Utilities#h_01HBC3FWCBVBZDYS0NSSGQN5F0) documentation.

Currently, available features with consent control are as follows:

- sessions - tracking when, how often, and how long users use your app
- events - allows sending events to the server
- views - allows tracking which views user visits
- location - allows sending location information
- crashes - allows tracking crashes, exceptions, and errors
- attribution - allows tracking from which campaign did the user come.
- users - allows collecting and providing user information, including custom properties.
- push - allows push notifications,
- metrics - allows sending separate metrics data
- star-rating - allows sending the results from Rating Feedback widgets.
- feedback - allows showing the results from Survey and NPS® Feedback widgets.
- apm - allows application performance monitoring.
- remote-config - allows downloading remote config values from your server.
- content - allows entering the content zone to receive content from the server.

### Setup During Init

The requirement for consent is disabled by default. To enable it, you will have to call `setRequiresConsent` with `true` during initializing Countly.

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
// Enable consent requirement
countlyConfig.setRequiresConsent(true);
```

By default, no consent is given. That means that if no consent is enabled, Countly will not work and no network requests related to its features will be sent.

To give consent during initialization, you have to call `giveConsent` on the config object with an array of consent values. Or, you can use `giveAllConsents` for all consent values.

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
countlyConfig.setRequiresConsent(true);
countlyConfig.giveConsent(["events", "views", "star-rating", "crashes"]);

// or give all consents
countlyConfig.giveAllConsents();
```

The Countly SDK does not persistently store the status of given consents except push notifications. You are expected to handle receiving consent from end-users using proper UIs depending on your app's context. You are also expected to store them either locally or remotely. Following this step, you will need to call the `giveConsent` method on each app launch depending on the permissions you managed to get from the end-users.

Ideally you would give consent during initialization.

### Changing Consent

The end-user can change their mind about consents at a later time.

To reflect these changes in the Countly SDK, you can use the removeConsent or giveConsent methods.

```javascript
// To add/remove consent for a single feature (string parameter)
Countly.giveConsent("events");
Countly.removeConsent("events");

// To add/remove consent for a subset of features (array of strings parameters)
Countly.giveConsent(["events", "views", "star-rating", "crashes"]);
Countly.removeConsent(["events", "views", "star-rating", "crashes"]);
```

You can also either give or remove consent to all possible SDK features:

```javascript
// To add/remove consent for all available features
Countly.giveAllConsent();
Countly.removeAllConsent();
```
