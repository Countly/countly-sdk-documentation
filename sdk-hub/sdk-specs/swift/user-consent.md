---
title: "Swift > User Consent"
id: 31734326636572
url: https://support.countly.com/hc/en-us/articles/31734326636572-Swift
section: "SDK Specs"
edited_at: 2026-11-30T13:08:52Z
page: ../swift.md
---

## User Consent

With `requiresConsent`, nothing is collected until the user gives consent for a feature:

```swift
config.requiresConsent = true
```

### Feature Names

| Feature | What it covers |
|---|---|
| `.sessions` | Session tracking |
| `.events` | Events |
| `.viewTracking` | Views |
| `.userDetails` | User properties |
| `.crashReporting` | Crash reports and handled errors |
| `.pushNotifications` | Push tokens and push actions |
| `.location` | Location |
| `.attribution` | Attribution |
| `.remoteConfig` | Remote config and A/B testing |
| `.feedback` | Feedback widgets |
| `.starRating` | The legacy star rating |
| `.content` | The content zone |
| `.metrics` | Device metrics |

### Setup During Init

```swift
config.requiresConsent = true
config.consents = [.sessions, .events, .viewTracking]
```

`enableAllConsents` gives every consent at start.

### Changing Consent

```swift
let consent = Countly.shared.consent
consent.giveConsent(for: [.sessions, .events])
consent.cancelConsent(for: .location)
consent.giveAllConsents()
consent.cancelAllConsents()
print(consent.hasConsent(for: .events))
```

The consent state is sent to the server only when a call changed something. Withdrawing a consent stops the feature at once: withdrawing views closes every open view, and withdrawing push sends an empty token.

### Feature Groups

```swift
let consent = Countly.shared.consent
consent.createFeatureGroup("analytics", features: [.sessions, .events, .viewTracking])
consent.setConsentFeatureGroup("analytics", given: true)
print(consent.hasConsent(forGroup: "analytics"))
```

> [!NOTE]
> The server can lift or require consent with SDK behavior settings, which wins over the configuration while the settings contain it.
