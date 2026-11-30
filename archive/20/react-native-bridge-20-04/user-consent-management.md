---
title: "React Native (Bridge) (20.04) > User Consent management"
id: 900003765726
url: https://support.countly.com/hc/en-us/articles/900003765726-React-Native-Bridge-20-04
section: "SDK Archive"
edited_at: 2026-05-19T16:00:54Z
page: ../react-native-bridge-20-04.md
---

## User Consent management

In an effort to be compliant with GDPR and other data privacy regulations, Countly provides ways to toggle different Countly tracking features on/off depending on a user's given consent. To learn more about how Countly manages this issue and what capabilities we provide to our customers, please visit our guide on the [Compliance Hub plugin](https://resources.count.ly/docs/compliance-hub).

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

Since the React Native Bridge SDK employs our IOS and Android SDKs, you may also be interested in reviewing their relevant documentation on this topic ([here](https://resources.count.ly/docs/countly-sdk-for-ios-and-os-x#section-consents) and [here,](https://resources.count.ly/docs/countly-sdk-for-android#section-user-consent-management)respectively).

Next we will go over the methods that are available in this SDK.

| Method | Parameters / Examples | Description |
|---|---|---|
| `setRequiresConsent` | boolean | The requirement for checking consent is disabled by default. To enable it, you will have to call `setRequiresConsent`with `true`before initializing Countly. You may also pass a consent flag as true/false when you call the `Countly.init`. |
| `giveConsentInit` | string array of strings | To add consent for a single feature (string parameter) or a subset of features (array of strings parameter). Use this method for giving consent before initializing.<br><br>**This feature is only supported by the minimum SDK version 20.04.7.** |
| `giveConsent` | string array of strings | To add consent for a single feature (string parameter) or a subset of features (array of strings parameter). Use this method if want to give consent after initializing. |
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

The string values corresponding to the features that will be used in the `giveConsent` or `removeConsent`methods may be found [here](https://resources.count.ly/docs/sdk-development-guide#section-exposing-available-features-for-consent). In addition, please review our platform SDK documents if the feature is applicable or not for that platform.
