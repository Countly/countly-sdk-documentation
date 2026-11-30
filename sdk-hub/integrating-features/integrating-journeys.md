---
title: "Integrating Journeys"
id: 18995770340380
url: https://support.countly.com/hc/en-us/articles/18995770340380-Integrating-Journeys
section: "Integrating Features"
edited_at: 2026-11-30T13:08:37Z
---

# Integrating Journeys

> [!NOTE]
> This integration guide includes selected snippets from the SDK spec documentation. For more detail, always check the spec documentation of your specific SDK.

Journeys allows you to engage with your users through in-app messages, feedback widgets, or lets you record data on behalf of them without code changes with respect to conditions and triggers you set.

For an overview of Journeys and what you can do with them please check our Journeys Explained quick guide:

- [Journeys Explained](https://support.countly.com/hc/en-us/articles/24680249071900)

SDK integration for the Journeys is quite straight forward. Only parts that would need some extra steps are creating engagement blocks (in-app messages and surveys.)

## Creating Engagement Blocks

To show in-app messages or surveys you need to:

1. **Create a Content**: Journeys > Library > Content Block > New Block. For detailed instructions, refer to the [Content Builder documentation](https://support.countly.com/hc/en-us/articles/17072500159388).
   **OR**
   **Create a survey**: Feedback > Surveys > New Survey. For detailed instructions, refer to the [Surveys documentation](https://support.countly.com/hc/en-us/articles/30243310651289).

   PS: You can skip this step and create content/survey while creating a Journey.
2. **Set up a Journey**: After creating the content block or the survey widget, configure a Journey to define when and how the engagement block will be presented to your users. For more information on creating a journey, refer to the [Journeys documentation](https://support.countly.com/hc/en-us/articles/27463894709660) (Countly 26.01 and earlier) [Journeys documentation](https://support.countly.com/hc/en-us/articles/30646983153948) (Countly 27.0 and later).

## Integrating Journeys in SDKs

Integrating journeys with the SDKs is straightforward and requires just a single line of code for all supported SDKs. Please note that all functions must be called after initializing the SDK; otherwise, the call will not be executed successfully.

This call will retrieve and display the most up-to-date engagement block available for the user. By making this request, the system ensures that the user receives the latest content.

**Android**

```java
Countly.sharedInstance().contents().enterContentZone();
```

**iOS**

```objectivec
[Countly.sharedInstance.content enterContentZone];
```

**Swift**

```swift
Countly.shared.content.enterContentZone()
```

**Web**

```javascript
Countly.content.enterContentZone();
```

**Flutter**

```java
Countly.instance.content.enterContentZone()
```

**React Native**

```javascript
Countly.content.enterContentZone();
```

Web SDK 26.8.0 also passes your site's light or dark theme to content (override it with `content.setTheme`) and can add your own segmentation to every event that content and feedback widgets record (`content.setGlobalContentSegmentation`). See [Content Theme](https://support.countly.com/hc/en-us/articles/360037441932#h_01M4ZQ05C6W7EHRHNPJ01JF5CM) and [Global Content Segmentation](https://support.countly.com/hc/en-us/articles/360037441932#h_01M4ZQ05C5SQGDGGQV26CF74AD).

#### Current Limitations

Engagement blocks may not appear immediately, as content is fetched periodically from the server. This means that there could be a slight delay in displaying the latest messages to users, depending on the fetch interval set for the content.

After a device ID change without merge, call `enterContentZone` again to show content to the new user.

> [!WARNING]
> Frequent manual fetching can increase server load and lead to performance issues.

If you need to achieve an instant fetch, you can manually trigger a content refresh by using the "refresh" function, which will force the SDK to fetch the content immediately, bypassing the timer interval.

**Android**

```java
Countly.sharedInstance().contents().refreshContentZone();
```

**iOS**

```objectivec
[Countly.sharedInstance.content refreshContentZone];
```

**Swift**

```swift
Countly.shared.content.refreshContentZone()
```

**Web**

```javascript
Countly.content.refreshContentZone();
```

**Flutter**

```java
Countly.instance.content.refreshContentZone()
```

**React Native**

```javascript
Countly.content.refreshContentZone();
```

> [!NOTE]
> From version 26.8.1, the Android and iOS SDKs ask for the content of a journey right after the action that triggers it, when your server runs Countly 27.0.1 or later. You do not need to call the refresh function for these triggers. For details, see Content Triggers in the [Android](https://support.countly.com/hc/en-us/articles/360037754031) and [iOS](https://support.countly.com/hc/en-us/articles/360037753511) documentation.

For detailed information on content-related methods, you can refer to the Content Zone section in the [SDKs documentation](https://support.countly.com/hc/en-us/sections/22001374296988) of your respective platform. For understanding the SDK-Server communication related to Journeys you can check this article:

- [How SDKs Work](https://support.countly.com/hc/en-us/articles/21551709869980#h_01K01WFE4CTA2HHTX7F1RA1CY7)

For the full Content Zone reference, check the SDK documentation of your platform:

- [Android](https://support.countly.com/hc/en-us/articles/360037754031#h_01J7191100003PJ0HZHYR8GS5B)
- [Swift](https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNE3VRDTJHVCGCM3GABE)
- [iOS](https://support.countly.com/hc/en-us/articles/360037753511#h_01J7191100003PJ0HZHYR8GS5B)
- [Web](https://support.countly.com/hc/en-us/articles/360037441932#h_01JF7TA0TASABV8RSAX2PWYAZ8)
- [Flutter](https://support.countly.com/hc/en-us/articles/360037944212#h_01JDHWBTSH0SJXE2NKFN1ZX45G)
- [React Native](https://support.countly.com/hc/en-us/articles/360037813231#h_01JJBY6PBD74SVR8X0FZ9BS6QA)

## User Consent

If your app requires GDPR compliance or uses Countly's consent management feature, you must grant the relevant consents for Journeys to function. Engagement blocks rendered as in-app messages require the `content` consent. Engagement blocks rendered as surveys require the `feedback` consent. Without these consents, the SDK will not fetch or display Journey content for the user. The Web SDK has the `content` consent from version 26.8.0.

**Android**

```java
// Give content consent during initialization
config.setConsentEnabled(new String[]{"content", "feedback"});

// Or after initialization
Countly.sharedInstance().consent().giveConsent(new String[]{"content", "feedback"});

// Revoke consent
Countly.sharedInstance().consent().removeConsent(new String[]{"content", "feedback"});
```

**iOS**

```objectivec
// Give content consent during initialization
config.consents = @[CLYConsentContent, CLYConsentFeedback];

// Or after initialization
[Countly.sharedInstance giveConsentForFeatures:@[CLYConsentContent, CLYConsentFeedback]];

// Revoke consent
[Countly.sharedInstance cancelConsentForFeatures:@[CLYConsentContent, CLYConsentFeedback]];
```

**Swift**

```swift
// Give content consent during initialization
config.consents = [.content, .feedback]

// Or after initialization
Countly.shared.consent.giveConsent(for: [.content, .feedback])

// Revoke consent
Countly.shared.consent.cancelConsent(for: [.content, .feedback])
```

**Web**

```javascript
// Give content consent during initialization
Countly.init({ app_key: "APP_KEY", url: "https://YOUR_SERVER", require_consent: true });
Countly.add_consent(["content", "feedback"]);

// Revoke consent
Countly.remove_consent(["content", "feedback"]);
```

**Flutter**

```java
// Give content consent during initialization
config.setConsentEnabled([CountlyConsent.content, CountlyConsent.feedback]);

// Or after initialization
Countly.giveConsent([CountlyConsent.content, CountlyConsent.feedback]);

// Revoke consent
Countly.removeConsent([CountlyConsent.content, CountlyConsent.feedback]);
```

**React Native**

```javascript
// Give content consent during initialization
countlyConfig.giveConsent(["content", "feedback"]);

// Or after initialization
Countly.giveConsent(["content", "feedback"]);

// Revoke consent
Countly.removeConsent(["content", "feedback"]);
```

#### Separating Marketing and Informative In-App Messages

SDK consent acts as a channel-wide gate. When the `content` consent is not granted, no engagement blocks reach the user, including informative ones such as feature announcements or in-product onboarding. To deliver informative in-app messages to every user while reserving marketing messages for opted-in users, grant SDK consent unconditionally and segment journeys on the server through a custom user property.

1. **Grant SDK consent unconditionally.** Regardless of the user's marketing preference, grant the `content` consent (and `feedback` if you use survey-based engagement blocks). This keeps the user eligible to receive any engagement block, whether informative or marketing.
2. **Track the marketing preference as a custom user property.** When the user accepts or declines marketing communications in your app, record that decision as a user property such as `marketing_consent`:

   ```java
   // Android
   Countly.sharedInstance().userProfile().setProperty("marketing_consent", "true");
   Countly.sharedInstance().userProfile().save();
   ```

   Equivalent user-profile methods exist in every Countly SDK. See the User Profile section of the SDK documentation for your platform.
3. **Segment journeys in Countly.** Use `marketing_consent` as a segmentation filter when configuring a journey:

   - **Informative journeys** (feature announcements, onboarding nudges): no filter on `marketing_consent`, so every consented user is reachable.
   - **Marketing journeys** (promotions, cross-sell): filter by `marketing_consent = "true"`, so only opted-in users receive them.

> [!WARNING]
> Set `marketing_consent` explicitly for every user during onboarding, even when the user skips the consent prompt. If the property is never recorded, those users may unintentionally pass through marketing filters depending on how the journey condition is configured.

For the full User Consent reference, check the SDK documentation of your platform:

- [Android](https://support.countly.com/hc/en-us/articles/360037754031#h_01HAVQDM5V1ZB8ECYTH1SPR3Q7)
- [Swift](https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNG0NBS8AT79SBJKK84Q)
- [iOS](https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RSD3G39KNP8ZP9WD69)
- [Web](https://support.countly.com/hc/en-us/articles/360037441932#h_01HABTQ439V9NNDDCW31XG086F)
- [Flutter](https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ77F3QXV695Z9DE6PJ)
- [React Native](https://support.countly.com/hc/en-us/articles/360037813231#h_01HAVQNJQTPBHA4HKBXA3SJG7Z)
