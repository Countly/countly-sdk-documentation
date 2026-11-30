---
title: "Integrating Push Notifications > User Consent"
id: 26328315198620
url: https://support.countly.com/hc/en-us/articles/26328315198620-Integrating-Push-Notifications
section: "Integrating Features"
edited_at: 2026-11-12T08:19:02Z
page: ../integrating-push-notifications.md
---

### User Consent

If your app requires GDPR compliance or uses Countly's consent management feature, you must grant the **push** consent for push notifications to function. Without this consent, the SDK will not send the device token to the server.

**Android**

```java
// Give push consent during initialization
config.setConsentEnabled(new String[]{"push"});

// Or after initialization
Countly.sharedInstance().consent().giveConsent(new String[]{"push"});

// Revoke consent
Countly.sharedInstance().consent().removeConsent(new String[]{"push"});
```

**iOS**

```objectivec
// Give push consent during initialization
config.consents = @[CLYConsentPushNotifications];

// Or after initialization
[Countly.sharedInstance giveConsentForFeature:CLYConsentPushNotifications];

// Revoke consent
[Countly.sharedInstance cancelConsentForFeature:CLYConsentPushNotifications];
```

**Swift**

```swift
// Give push consent during initialization
config.consents = [.pushNotifications]

// Or after initialization
Countly.shared.consent.giveConsent(for: .pushNotifications)

// Revoke consent
Countly.shared.consent.cancelConsent(for: .pushNotifications)
```

**Flutter**

```java
// Give push consent during initialization
config.setConsentEnabled([CountlyConsent.push]);

// Or after initialization
Countly.giveConsent([CountlyConsent.push]);

// Revoke consent
Countly.removeConsent([CountlyConsent.push]);
```

**React Native**

```javascript
// Give push consent during initialization
countlyConfig.giveConsent(["push"]);

// Or after initialization
Countly.giveConsent(["push"]);

// Revoke consent
Countly.removeConsent(["push"]);
```

**Unity**

```csharp
// Give push consent during initialization
configuration.GiveConsent(new Consents[] { Consents.Push });

// Revoke consent
Countly.Instance.Consents.RemoveConsent(new Consents[] { Consents.Push });
```

**Web**

```javascript
// Require consent during initialization
Countly.init({
  app_key: "YOUR_APP_KEY",
  url: "https://YOUR_SERVER",
  require_consent: true
});

// Give push consent
Countly.add_consent("push");

// Revoke consent (also unsubscribes the browser from push notifications)
Countly.remove_consent("push");
```

> [!NOTE]
> The Countly SDK does not persistently store the status of given consents except for push notifications. You are expected to handle receiving consent from end-users using proper UIs depending on your app's context, and call the `giveConsent` method on each app launch depending on the permissions you managed to get from the end-users. The Web SDK does not store any consent, push included: give the consents again on every page load.

#### Separating Marketing and Informative Push Notifications

SDK consent acts as a channel-wide gate. When the `push` consent is not granted, no notifications reach the device, including informative ones such as transaction receipts or service status updates. To deliver informative push to every user while reserving marketing pushes for opted-in users, grant SDK consent unconditionally and segment campaigns on the server through a custom user property.

1. **Grant SDK consent unconditionally.** Regardless of the user's marketing preference, grant the `push` consent shown above. This keeps the device eligible to receive any push notification, whether informative or marketing.
2. **Track the marketing preference as a custom user property.** When the user accepts or declines marketing communications in your app, record that decision as a user property such as `marketing_consent`:

   ```java
   // Android
   Countly.sharedInstance().userProfile().setProperty("marketing_consent", "true");
   Countly.sharedInstance().userProfile().save();
   ```

   Equivalent user-profile methods exist in every Countly SDK. See the User Profile section of the SDK documentation for your platform.
3. **Segment campaigns in Countly.** Use `marketing_consent` as a segmentation filter when creating a push notification:

   - **Informative campaigns** (transactional messages, service updates): no filter on `marketing_consent`, so every push-enabled user is reachable.
   - **Marketing campaigns** (promotions, news): filter by `marketing_consent = "true"`, so only opted-in users receive them.

> [!WARNING]
> Set `marketing_consent` explicitly for every user during onboarding, even when the user skips the consent prompt. If the property is never recorded, those users may unintentionally pass through marketing filters depending on how the dashboard condition is configured.
