---
title: "Privacy and Security"
id: 21791284726428
url: https://support.countly.com/hc/en-us/articles/21791284726428-Privacy-and-Security
section: "Quick Access"
edited_at: 2026-12-28T10:31:53Z
---

# Privacy and Security

> [!NOTE]
> This integration guide includes selected snippets from the SDK spec documentation. For more detail, always check the spec documentation of your specific SDK.

SDK privacy and security features helps you prevent data integrity issues and comply with user data privacy concerns. If you want to get user consent before tracking them then with Consents feature you can make SDK collect data only after your users give their consent. With SDKs tampering protection abilities you would also be able to mitigate man-in-the-middle (MitM) and ensure data integrity.

---

### User Consent

**For Web, Android, iOS, Swift, Flutter, Dart, HarmonyOS, React Native, Windows, Unity:**

For consent to work, first you need to enable it during initialization, later you should provide or revoke consent. If this feature is enabled data tracking will only work when consent is given and as SDK does not store consent information it should be given after each init or user change.

**For Web:**

**Asynchronous**

```javascript
// in your Countly init script
Countly.require_consent = true;
      
// to give consent {string|array}
Countly.q.push(['add_consent', feature]);

// to remove consent {string|array}
Countly.q.push(['remove_consent', feature]);
```

**Synchronous**

```javascript
Countly.init({
  app_key: "APP_KEY",
  url: "SERVER_URL",
  require_consent: true // this will enable consent management
});
      
// to give consent {string|array}
Countly.add_consent(feature)

// to remove consent {string|array}
Countly.remove_consent(feature)
```

**For Android:**

```java
// during init
config.setRequiresConsent(true);
  
// give all consents for all features
config.giveAllConsents();

// give consents for the features which specified below
config.setConsentEnabled(String[] featureNames);
  
// give consent for all features
Countly.sharedInstance().consent().giveConsentAll(); // or singular version giveConsent(String[] featureNames)

// remove consent for all features
Countly.sharedInstance().consent().removeConsentAll(); // or singular version removeConsent(String[] featureNames)
```

**For iOS:**

**Objective-C**

```objectivec
// enable during init
config.requiresConsent = YES;

// giving all consent during init
config.enableAllConsents = YES;

// giving partial consent during init
config.consents = @[CLYConsentSessions, CLYConsentEvents];

// giving consent after init
[Countly.sharedInstance giveAllConsents];
[Countly.sharedInstance giveConsentForFeatures:@[CLYConsentSessions, CLYConsentEvents];
[Countly.sharedInstance cancelConsentForFeatures:@[CLYConsentSessions, CLYConsentEvents];
[Countly.sharedInstance cancelConsentForAllFeatures];
```

**Swift**

```swift
// enable during init
config.requiresConsent = true

// giving all consent during init
config.enableAllConsents = true

// giving partial consent during init
config.consents = [CLYConsentSessions, CLYConsentEvents];

// giving consent after init
Countly.sharedInstance().giveAllConsents()
Countly.sharedInstance().giveConsent(forFeatures: [CLYConsentSessions, CLYConsentEvents])
Countly.sharedInstance().cancelConsent(forFeatures: [CLYConsentSessions, CLYConsentEvents])
Countly.sharedInstance().cancelConsentForAllFeatures()
```

**For Swift:**

```swift
// enable during init
config.requiresConsent = true

// give all consent during init
config.enableAllConsents = true

// give partial consent during init
config.consents = [.sessions, .events]

// give or cancel consent after init
Countly.shared.consent.giveAllConsents()
Countly.shared.consent.giveConsent(for: [.sessions, .events])
Countly.shared.consent.cancelConsent(for: [.sessions, .events])
Countly.shared.consent.cancelAllConsents()
```

**For Flutter:**

```java
// enable during init
config.setRequiresConsent(true);

// giving consent during init  
config.setConsentEnabled([CountlyConsent.location, CountlyConsent.sessions, CountlyConsent.attribution, CountlyConsent.push, CountlyConsent.events, CountlyConsent.views, CountlyConsent.crashes, CountlyConsent.users, CountlyConsent.push, CountlyConsent.starRating, CountlyConsent.apm, CountlyConsent.feedback, CountlyConsent.remoteConfig, CountlyConsent.content])

// giving all consent during init
config.giveAllConsents()
  
//give consent values after init
Countly.giveConsent([CountlyConsent.events, CountlyConsent.views, CountlyConsent.starRating, CountlyConsent.crashes]);

//remove consent values after init
Countly.removeConsent([CountlyConsent.events, CountlyConsent.views, CountlyConsent.starRating, CountlyConsent.crashes]);
  
//give consent to all features
Countly.giveAllConsent();

//remove consent from all features
Countly.removeAllConsent();
```

**For Dart:**

```csharp
// during init sdk already requires consent
final config = CountlyConfig(
    appKey: 'APP_KEY',
    serverUrl: 'SERVER_URL',
    startWithUnknownConsent: true, // optional
);

final sdk = await Countly.init(config);

// give consent (for all)
await sdk.consents.giveConsent();

// revoke consent (for all)
await sdk.consents.revokeConsent();
```

**For HarmonyOS:**

```typescript
// during init
config.consent.setRequiresConsent(true);
// optionally start in Unknown Consent Mode (collect locally, hold transport
// until the integrator resolves the unknown state)
config.consent.enableUnknownConsentMode();

// after init — runtime API is binary (all features at once)
const consent = Countly.sharedInstance().consent;
consent.giveConsentAll();
consent.removeConsentAll();
const allGranted: boolean = consent.checkAllConsent();
```

**For React Native:**

```javascript
// enable during init
config.setRequiresConsent(true);

// giving consent during init      
config.giveConsent(["events", "views", "star-rating", "crashes"]);

// To add/remove consent for a single feature (string parameter)
Countly.giveConsent("events");
Countly.removeConsent("events");

// To add/remove consent for a subset of features (array of strings parameters)
Countly.giveConsent(["events", "views", "star-rating", "crashes"]);
Countly.removeConsent(["events", "views", "star-rating", "crashes"]);
  
// To add/remove consent for all available features
Countly.giveAllConsent();
Countly.removeAllConsent();
```

**For Windows:**

```csharp
// enable during init
config.consentRequired = true;

// giving consent during init
Dictionary<ConsentFeatures, bool> consent = new Dictionary<ConsentFeatures, bool>();
consent.Add(ConsentFeatures.Crashes, true);
config.givenConsent = consent;

  
//preparing consent features
Dictionary<ConsentFeatures, bool> consent = new Dictionary<ConsentFeatures, bool>();
consent.Add(ConsentFeatures.Crashes, true);

//changing consent
Countly.Instance.SetConsent(consent);
```

**For Unity:**

```csharp
// enable during init
config.SetRequiresConsent(true);

// giving consent during init
Consents[] consents = new Consents[] { Consents.Users, Consents.Location };
config.GiveConsent(consents);

// give consent to "X" feature
Countly.Instance.Consents.GiveConsent(new Consents[] { Consents.Sessions });

// remove consent from "X" feature
Countly.Instance.Consents.RemoveConsent(new Consents[] { Consents.Sessions });
  
// give consent to all features
Countly.Instance.Consent.GiveConsentAll();

// remove consent from all features
Countly.Instance.Consent.RemoveAllConsent();
```

**For Java, C++:**

Not supported.

**For API Call:**

To send user consent changes to the server:

```bash
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --header 'Accept: application/json' \
  --header 'Content-Type: application/x-www-form-urlencoded' \
  --data 'app_key=APP_KEY' \
  --data 'device_id=DEVICE_ID' \
  --data 'timestamp=TIMESTAMP' \
  --data 'hour=HOUR' \
  --data 'dow=DAYOFTHEWEEK' \
  --data 'consent={"events": true, "scrolls": false, "crashes": true}'
```

You should expect the response to be:

```bash
# 200
{
  "result": "Success"
}
```

**For Web, Android, Flutter, Dart, HarmonyOS, React Native, Windows, Unity, API Call:**

```bash
# All possible consents:
sessions, events, views, scrolls, clicks, forms, crashes, attribution, users, feedback, 
apm, location, push, content, star-rating, remote-config starRating, remoteConfig
```

**For iOS:**

```swift
# All possible consents:
CLYConsentSessions, CLYConsentEvents, CLYConsentUserDetails, CLYConsentCrashReporting, CLYConsentPushNotifications,
CLYConsentLocation, CLYConsentViewTracking, CLYConsentAttribution, CLYConsentPerformanceMonitoring, CLYConsentFeedback,
CLYConsentRemoteConfig, CLYConsentContent
```

**For Swift:**

```swift
// All possible consents:
.sessions, .events, .userDetails, .crashReporting, .pushNotifications, .location, .viewTracking,
.attribution, .feedback, .remoteConfig, .content, .metrics, .starRating
```

**For Web, Android, iOS, Swift, Flutter, Dart, HarmonyOS, React Native, Windows, Unity:**

If you want to learn more about the feature integration and settings, have a look at the SDK documentation below:

**For Web:**

- [User Consent](https://support.countly.com/hc/en-us/articles/360037441932#h_01HABTQ439V9NNDDCW31XG086F)

**For Android:**

- [User Consent](https://support.countly.com/hc/en-us/articles/360037754031#h_01HAVQDM5V1ZB8ECYTH1SPR3Q7)

**For iOS:**

- [User Consent](https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RSD3G39KNP8ZP9WD69)

**For Swift:**

- [User Consent](https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNG0NBS8AT79SBJKK84Q)

**For Flutter:**

- [User Consent](https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ77F3QXV695Z9DE6PJ)

**For Dart:**

- [User Consent](https://support.countly.com/hc/en-us/articles/25623697635356#h_01H930GAQ77F3QXV695Z9DE6PJ)

**For HarmonyOS:**

- [User Consent](https://support.countly.com/hc/en-us/articles/27089854037276#h_01HND_CONSENT)

**For React Native:**

- [User Consent](https://support.countly.com/hc/en-us/articles/360037813231#h_01HAVQNJQTPBHA4HKBXA3SJG7Z)

**For Windows:**

- [User Consent](https://support.countly.com/hc/en-us/articles/360037754691#h_01HABTXQFA0BSMZM04KRSMDVAP)

**For Unity:**

- [User Consent](https://support.countly.com/hc/en-us/articles/360037813851#user-consent-management)

To understand how Countly handles the data you collect, check the guide below:

- [Security, Privacy, and Access FAQ](https://support.countly.com/hc/en-us/articles/360037501372)

### Parameter Tamper Protection

Countly can be configured to use a salt (from **Management > ApplicationsManage > General > Projects** and inside the SDK) to add checksum to SDK requests in order to prevent parameter tampering.

**For Web:**

**Asynchronous**

```javascript
// befor init
Countly.salt = "your_salt";
```

**Synchronous**

```javascript
Countly.init({
  app_key: "APP_KEY",
  url: "SERVER_URL",
  salt: "your_salt"
});
```

**For Android:**

```java
config.setParameterTamperingProtectionSalt("your_salt");
```

**For iOS:**

**Objective-C**

```objectivec
config.secretSalt = @"your_salt";
```

**Swift**

```swift
config.secretSalt = "your_salt"
```

**For Swift:**

```swift
config.secretSalt = "your_salt"
```

**For Flutter:**

```java
config.setParameterTamperingProtectionSalt("your_salt");
```

**For Dart:**

Not supported.

**For HarmonyOS:**

```typescript
config.network.setParameterTamperingProtectionSalt('your_salt');
```

**For React Native:**

```javascript
config.enableParameterTamperingProtection("your_salt");
```

**For Windows:**

```csharp
config.SetParamaterTamperingProtectionSalt("your_salt");
```

**For Unity:**

```csharp
config.SetParameterTamperingProtectionSalt("your_salt");
```

**For Java:**

```java
config.enableParameterTamperingProtection("your_salt");
```

**For C++:**

```cpp
cly::Countly.getInstance().setSalt("your_salt");
```

**For API Call:**

To enable it, you need to generate a salted checksum and attach it to each request. Follow these steps:

1. Form a query string with your request (key=value pairs, joined by &). Do not URL-encode values yet. If any value is URL-encoded, decode them first.
2. Append the salt to the end of the String value you have prepared. And calcuate sha256 hash of it.
3. URL-encode the query string. After that append the calculated hash like this: `&checksum256=CALCULATED_HASH`.
4. Now you can send it either with GET via appending query string to the URL or with POST using `application/x-www-form-urlencoded` and providing the prepared query string as raw body.

To learn where you set the matching salt in Countly, check the guide below:

- [Parameter Tampering Protection](https://support.countly.com/hc/en-us/articles/360037501372#h_01JAFFKYPGJTADZ5V3N6T63EPD)

### SSL Certificate Pinning

**For Web, Flutter, Dart, HarmonyOS, Windows, Unity, C++:**

Not supported.

**For Android:**

```java
//sample certificate for the countly try server
// RSA Public Key encoded in Base64 inside -----BEGIN PUBLIC KEY----- and -----END PUBLIC KEY----- markers.
String[] certificates = new String[] {...};
CountlyConfig countlyConfig = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
countlyConfig.enablePublicKeyPinning(certificates);
Countly.sharedInstance().init(countlyConfig);
```

**For iOS:**

**Objective-C**

```objectivec
config.pinnedCertificates = @[@"mycertificate.cer"];
```

**Swift**

```swift
config.pinnedCertificates = ["mycertificate.cer"]
```

**For Swift:**

```swift
config.pinnedCertificates = ["mycertificate.cer"]
```

**For React Native:**

```javascript
Countly.pinnedCertificates("count.ly.cer");
```

**For Java:**

```java
Config config = new Config(COUNTLY_SERVER_URL, COUNTLY_APP_KEY, sdkStorageRootDirectory)
  .addPublicKeyPin(
    "oIssIjsNsgkqhkiG9s0BAQEFAAsCAs8AMIIBCsgKCAQEtmTk89AsQboS+sMbVoOJ\n"
    + "cXsOz0TWJqNs9M00atZasr//WcNTQvmGps66hWqhYglPFH76CWlsq34aOsHXoHyS\n"
    + "sQIDsQAs\n")
  .addCertificatePin("MIIE6zCCA9OgAwIBAgISBOnD4DLsF/BN6DfX48OHnxJeMA0GCSqGSIb3DQEBCwUA\n"
    + "ihXZ0bqI3D3luTIsKb4ld3Fwzs9E1iajevTNNGrWWqq//1nDU0L5hqbOuoVqoWIJ\n"
    + "AQIBMIIBBAYKKwYBBAHWeQIEAgSB9QSB8gDwAHYAouK/1h7eLy8HoNZObTen3GVD\n"
    + "jYuULqgPlvynDMFMG+mB\n");
            
Countly.instance().init(config);
```

**For API Call:**

Since the setup process for pinning differs between platforms and frameworks, it is recommended to consult platform specific examples.

**For Web, Android, iOS, Swift, Flutter, HarmonyOS, React Native, Windows, Unity, Java, C++:**

If you want to learn more about the feature integration and settings, have a look at the SDK documentation below:

**For Web:**

- [Security and Privacy](https://support.countly.com/hc/en-us/articles/360037441932#h_01HW5T3ZW11W74T71BGP3N4DD2)

**For Android:**

- [Security and Privacy](https://support.countly.com/hc/en-us/articles/360037754031#h_01HAVQDM5VQ3PVAC0AHJ116BCQ)

**For iOS:**

- [Security and Privacy](https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RS0GVN3HY2JNXCJN01)

**For Swift:**

- [Security and Privacy](https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNG58WA92BJS1VTY1TQD)

**For Flutter:**

- [Security and Privacy](https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ8RHCMMEPCJGC36BR7)

**For HarmonyOS:**

- [Security and Privacy](https://support.countly.com/hc/en-us/articles/27089854037276#h_01HND_SECURITY)

**For React Native:**

- [Security and Privacy](https://support.countly.com/hc/en-us/articles/360037813231#h_01HAVQNJQTD0RS47PZ0SX4ZW1X)

**For Windows:**

- [Security and Privacy](https://support.countly.com/hc/en-us/articles/360037754691#h_01KZZGGJWVCGXT49VKT38HFSBD)

**For Unity:**

- [Security and Privacy](https://support.countly.com/hc/en-us/articles/360037813851#h_01HABTZ316AYQFEVA6BEXF711V)

**For Java:**

- [Security and Privacy](https://support.countly.com/hc/en-us/articles/360037813891#h_01HD1H1HNJVYBP0PNP0YSMFZY6)

**For C++:**

- [Security and Privacy](https://support.countly.com/hc/en-us/articles/4416163384857#h_01HABV267WHKGYMQE1YP16C606)
