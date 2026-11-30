---
title: "React Native (Bridge) (22.06) > User consent"
id: 17931615262745
url: https://support.countly.com/hc/en-us/articles/17931615262745-React-Native-Bridge-22-06
section: "SDK Archive"
edited_at: 2026-05-19T15:56:41Z
page: ../react-native-bridge-22-06.md
---

## User consent

Being compliant with GDPR and other data privacy regulations, Countly provides ways to toggle different Countly tracking features on or off depending on a user's given consent. For more details, please review the [Compliance Hub plugin](https://resources.count.ly/docs/compliance-hub) documentation.

Currently, available features with consent control are as follows:

- sessions - tracking when, how often, and how long users use your app
- events - allows sending events to the server
- views - allows tracking which views user visits
- location - allows sending location information
- crashes - allows tracking crashes, exceptions, and errors
- attribution - allows tracking from which campaign did the user come.
- users - allows collecting and providing user information, including custom properties.
- push - allows push notifications,
- star-rating - allows sending the results from Rating Feedback widgets.
- feedback - allows showing the results from Survey and NPS® Feedback widgets.
- apm - allows application performance monitoring.
- remote-config - allows downloading remote config values from your server.

Since the React Native Bridge SDK employs our iOS and Android SDKs, you may also be interested in reviewing their relevant documentation on this topic ([iOS Consents](https://support.count.ly/hc/en-us/articles/360037753511-iOS-watchOS-tvOS-macOS#user-consent) and [Android Consents](https://support.count.ly/hc/en-us/articles/360037754031-Android-SDK#user-consent)).

Next we will go over the methods that are available in this SDK.

| Method | Parameters / Examples | Description |
|---|---|---|
| `setRequiresConsent` | boolean | The requirement for checking consent is disabled by default. To enable it, you will have to call `setRequiresConsent`with `true`before initializing Countly. You may also pass a consent flag as true or false when you call `init`. |
| `giveConsentInit` | string array of strings | To add consent for a single feature (string parameter) or a subset of features (array of strings parameter). Use this method for giving consent before initializing. |
| `giveConsent` | string array of strings | To add consent for a single feature (string parameter) or a subset of features (array of strings parameter). Use this method for giving consent after initializing. |
| `removeConsent` | string array of strings | To remove consent for a single feature (string parameter) or a subset of features (array of strings parameter). |
| `giveAllConsent` | none | To give consent for all available features. |
| `removeAllConsent` | none | To remove consent for all available features. |

```javascript
// Usage examples

Countly.setRequiresConsent(true);

// for a single feature
Countly.giveConsentInit("events");
Countly.giveConsent("events");
Countly.removeConsent("events");

// for a subset of features
Countly.giveConsentInit(["events", "views", "star-rating", "crashes"]);
Countly.giveConsent(["events", "views", "star-rating", "crashes"]);
Countly.removeConsent(["events", "views", "star-rating", "crashes"]);

// for all available features
Countly.giveAllConsent();
Countly.removeAllConsent();
```

The string values corresponding to the features that will be used in the `giveConsent` or `removeConsent` methods may be found [here](https://support.count.ly/hc/en-us/articles/360037753291-SDK-development-guide#exposing-available-features-for-consent). In addition, please review our platform SDK documents if the feature is applicable or not for that platform.
