---
title: "Java > User Consent"
id: 360037813891
url: https://support.countly.com/hc/en-us/articles/360037813891-Java
section: "SDK Specs"
edited_at: 2026-11-30T13:35:26Z
page: ../java.md
---

## User Consent

If your application has to ask its users for consent before it records their data, make the SDK require consent during initialization. While consent is required, a feature runs only after its consent is given, and a consent counts only for the features you enabled with `enableFeatures`:

```java
Config config = new Config("http://YOUR.SERVER.COM", "YOUR_APP_KEY", targetFolder)
  .enableFeatures(Config.Feature.Events, Config.Feature.Sessions, Config.Feature.Views)
  .setRequiresConsent(true);

Countly.instance().init(config);
```

To give consent for one or more features after initialization:

```java
Countly.onConsent(Config.Feature.Events, Config.Feature.Sessions);
```

To remove the consent of one or more features:

```java
Countly.onConsentRemoval(Config.Feature.Views);
```

Removing a consent stops only the features you name. The other features keep running with their queued data.

### Checking Whether a Feature Runs

From version 26.12.0, the feature interfaces of `Countly.instance()` (`events()`, `views()`, `crashes()`, `location()`, `userProfile()`, `remoteConfig()`, `feedback()`, `content()`, and `deviceId()`) never return `null`. Before initialization, while the consent of a feature is not given, or when a feature is not enabled, they return an interface that ignores calls until the feature runs, and passes an error to the callbacks of the calls it ignores. An interface you keep sends its calls to the feature once it runs.

To check whether a feature runs:

```java
boolean eventsRun = Countly.isTracking(Config.Feature.Events);
```
