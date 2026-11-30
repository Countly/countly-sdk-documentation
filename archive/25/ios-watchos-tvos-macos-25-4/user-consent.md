---
title: "iOS, watchOS, tvOS & macOS (25.4) > User Consent"
id: 25602113670044
url: https://support.countly.com/hc/en-us/articles/25602113670044-iOS-watchOS-tvOS-macOS-25-4
section: "SDK Archive"
edited_at: 2026-11-03T19:15:27Z
page: ../ios-watchos-tvos-macos-25-4.md
---

## User Consent

For compatibility with data protection regulations, such as GDPR, the Countly iOS SDK allows developers to enable/disable any feature at any time depending on user consent.

More information about GDPR can be found [here](https://medium.com/countly/countly-the-gdpr-how-worlds-leading-mobile-and-web-analytics-platform-can-help-organizations-5015042fab27).

### Feature Names

Currently, available features with consent control are as follows:

```bash
CLYConsentSessions

CLYConsentEvents

CLYConsentUserDetails

CLYConsentCrashReporting

CLYConsentPushNotifications

CLYConsentLocation

CLYConsentViewTracking

CLYConsentAttribution

CLYConsentPerformanceMonitoring

CLYConsentFeedback

CLYConsentRemoteConfig

CLYConsentContent

CLYConsentMetrics
```

### Setup During Init

The requirement for consent is disabled by default. To enable it, you will have to set the `requiresConsent` flag `true` upon initial configuration to utilize consents.

**Objective-C**

```objectivec
config.requiresConsent = YES;
```

**Swift**

```swift
config.requiresConsent = true
```

With this flag set, the Countly iOS SDK will not automatically collect or send any data and will ignore all manual calls. Until explicit consent is given for a feature, it will remain inactive. After consent for a feature is given, it will launch immediately and will remain active.
You can provide specific consents during initialization by using the `consents` array on the `CountlyConfig` object before starting Countly

**Objective-C**

```objectivec
config.consents = @[CLYConsentSessions, CLYConsentEvents];
```

**Swift**

```objectivec
config.consents = [CLYConsentSessions, CLYConsentEvents];
```

Or, if you would like to give consent for all the features during initialization, you can set `enableAllConsents` flag:

You can also change the consents after initializing the SDK.
To give consent for a feature, you can use the `giveConsentForFeature:`method by passing the feature name:

**Objective-C**

```objectivec
[Countly.sharedInstance giveConsentForFeature:CLYConsentSessions];
[Countly.sharedInstance giveConsentForFeature:CLYConsentEvents];
```

**Swift**

```swift
Countly.sharedInstance().giveConsent(forFeature: CLYConsentSessions)
Countly.sharedInstance().giveConsent(forFeature: CLYConsentEvents)
```

Or, you can give consent for more than one feature at a time using the `giveConsentForFeatures:`method or `consents` property on the `CountlyConfig` object, by passing the feature names as an `NSArray`:

**Objective-C**

```objectivec
[Countly.sharedInstance giveConsentForFeatures:@[CLYConsentSessions, CLYConsentEvents];
```

**Swift**

```swift
Countly.sharedInstance().giveConsent(forFeatures: [CLYConsentSessions, CLYConsentEvents])
```

Or, if you would like to give consent for all the features, you can use the `giveAllConsents`convenience method:

**Objective-C**

```objectivec
[Countly.sharedInstance giveAllConsents];
```

**Swift**

```swift
Countly.sharedInstance().giveAllConsents()
```

The Countly iOS SDK does not persistently store the status of given consents. You are expected to handle receiving consent from end-users using proper UIs depending on your app's context. You are also expected to store them either locally or remotely. Following this step, you will need to call the ‘giving consent’ methods on each app launch, right after starting the Countly iOS SDK depending on the permissions you managed to get from the end-users.

If the end-user changes his/her mind about consents at a later time, you will need to reflect this in the Countly iOS SDK using the `cancelConsentForFeature:`method:

**Objective-C**

```objectivec
[Countly.sharedInstance cancelConsentForFeature:CLYConsentSessions];
[Countly.sharedInstance cancelConsentForFeature:CLYConsentEvents];
```

**Swift**

```swift
Countly.sharedInstance().cancelConsent(forFeature: CLYConsentSessions)
Countly.sharedInstance().cancelConsent(forFeature: CLYConsentEvents)
```

Or, you can cancel consent for more than one feature at a time using the `cancelConsentForFeatures:`method by passing the feature names as an `NSArray`:

**Objective-C**

```objectivec
[Countly.sharedInstance cancelConsentForFeatures:@[CLYConsentSessions, CLYConsentEvents];
```

**Swift**

```swift
Countly.sharedInstance().cancelConsent(forFeatures: [CLYConsentSessions, CLYConsentEvents])
```

Or, if you would like to cancel consent for all the features, you can use the `cancelConsentForAllFeatures`convenience method:

**Objective-C**

```objectivec
[Countly.sharedInstance cancelConsentForAllFeatures];
```

**Swift**

```swift
Countly.sharedInstance().cancelConsentForAllFeatures()
```

Once consent for a feature has been cancelled, that feature is stopped immediately and kept inactive from that point onward.

The Countly iOS SDK reports consent changes to the Countly Server, so that the Countly Server can make preparations, or clean-up on the server side as well.
