---
title: "SDK Development Guide > User Consent"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../sdk-development-guide.md
---

## User Consent

### Exposed Methods

**Config Methods**

```text
CountlyConfig.setRequiresConsent(shouldRequireConsent: boolean)
CountlyConfig.setConsentEnabled(featureNames: String[])
CountlyConfig.giveAllConsents()
```

**Instance Methods**

```text
CountlyInstance.giveConsent(featureNames: String[])
CountlyInstance.removeConsent(featureNames: String[])
CountlyInstance.giveConsentAll()
CountlyInstance.removeConsentAll()
boolean CountlyInstance.getConsent(featureName: String)
CountlyInstance.setConsent(featureNames: String[], isConsentGiven: boolean)
CountlyInstance.createFeatureGroup(groupName: String, features: String[])
CountlyInstance.setConsentFeatureGroup(groupName: String, isConsentGiven: boolean)
CountlyInstance.checkAllConsent()
```

### Implementation Details

The valid feature names are listed under Exposing Available Features for Consent.

An SDK offers the names of the features it has: "clicks", "scrolls" and "forms" exist only in browser SDKs, and an SDK without heatmaps, push or APM leaves those names out (see Exposing Available Features for Consent). A name the SDK does not know is ignored with a warning.

For config method **setRequiresConsent**

```text
CountlyConfig.setRequiresConsent(shouldRequireConsent: boolean)
```

**Logic:** Enables consent enforcement for the SDK.

- When true: all features are initialized to consent=false and will not function until explicit consent is given
- When false (default): all getConsent() calls return true silently and the SDK operates without consent checks
- The server can turn the requirement on or off with the SDK Behavior Settings key "cr" (see General Information)

For config methods **setConsentEnabled** and **giveAllConsents**

```text
CountlyConfig.setConsentEnabled(featureNames: String[])
CountlyConfig.giveAllConsents()
```

**Valid values:** featureNames must contain valid feature name strings (see list above)

**Logic:** Provides initial consent during SDK initialization: for the listed features, or for every feature (giveAllConsents).

- Only has an effect when consent is required
- Features not listed start with consent=false
- The resulting consent state is sent to the server once, at the end of init (see Networking and Params)

For instance method **giveConsent**

```text
CountlyInstance.giveConsent(featureNames: String[])
```

**Valid values:** featureNames must contain valid feature name strings; groups are also accepted

**Logic:** Gives consent for one or more features.

- Accepts a single feature name, an array, or variable arguments
- Ignored with a log when consent is not required. Consent given while the requirement is off is not remembered
- Unknown feature names are ignored with a warning
- If consent is already given for a feature, the call is ignored for that feature
- The SDK immediately begins collecting data for the consented features, and the features react (see Feature reactions in General Information)
- If anything changed, a consent update request is queued to notify the server

For instance method **removeConsent**

```text
CountlyInstance.removeConsent(featureNames: String[])
```

**Valid values:** featureNames must contain valid feature name strings; groups are also accepted

**Logic:** Removes consent for one or more features.

- Accepts the same parameter options as giveConsent, and is ignored in the same cases
- If consent was not given for a feature, the call is ignored for that feature
- The SDK immediately stops collecting data for the affected features, and the features react (see Feature reactions in General Information)
- Data collected while consent was given and already queued is still sent; removing consent only stops new collection
- If anything changed, a consent update request is queued to notify the server

For instance methods **giveConsentAll / removeConsentAll**

```text
CountlyInstance.giveConsentAll()
CountlyInstance.removeConsentAll()
```

**Logic:** Convenience methods that give or remove consent for all known features at once.

For instance method **getConsent**

```text
boolean CountlyInstance.getConsent(featureName: String)
```

**Logic:** Returns the current consent status for a single feature.

- Returns true if consent is given, false if not
- Returns true unconditionally if requiresConsent is false
- For a feature group name, returns true only if ALL underlying features have consent

For instance method **setConsent**

```text
CountlyInstance.setConsent(featureNames: String[], isConsentGiven: boolean)
```

**Logic:** Convenience method combining giveConsent and removeConsent.

- Calls giveConsent if isConsentGiven is true, removeConsent if false

For instance methods **createFeatureGroup / setConsentFeatureGroup**

```text
CountlyInstance.createFeatureGroup(groupName: String, features: String[])
CountlyInstance.setConsentFeatureGroup(groupName: String, isConsentGiven: boolean)
```

**Logic:** createFeatureGroup stores a named mapping from groupName to a list of feature names. setConsentFeatureGroup calls giveConsent or removeConsent for all features in the group.

For instance method **checkAllConsent**

```text
CountlyInstance.checkAllConsent()
```

**Logic:** Logs whether consent is required, and the consent state of every feature. A debugging aid; it changes nothing.

Two-phase consent notification:

```text
- consentWillChange() is called BEFORE consent values are updated
- onConsentChanged() is called AFTER consent values are updated
This ordering is critical for modules that must stop activity before consent is removed
(e.g. Views must stop tracking before consent is set to false).
```

SDK Behavior Settings:

```text
cr (consent required) — Boolean
  When the server sends cr=true, the SDK requires consent as if
  setRequiresConsent(true) had been configured locally. When it sends cr=false,
  the SDK lifts the requirement, even if the app set it: every getConsent() call
  returns true. When cr is removed from the settings, the developer's own value
  applies again.
  The change takes effect immediately: turning the requirement on acts like
  removing consent for every feature that has none, and lifting it acts like
  giving consent for every feature.
```

Device ID change without merge: see Silent Consent Removal below. The SDK tells the modules that the change comes from the device ID change, for example with ConsentChangeSource.DeviceIDChangedNotMerged.

### General Information

GDPR compatibility is about dividing the SDK functionality into different features and allowing SDK integrators to ask for consent when using these features. Once consent has been given, the SDK may only send newly collected (after consent is given) data to the server.

The user may change their mind during the app run and opt-out of some features. The SDK must be able to enable or disable features at runtime accordingly.

Consent management in the SDK is done in 2 steps:

- consent has to first be required in the app — otherwise the SDK works as if all consent is given
- if consent is required, it has to explicitly be given for each targeted feature

The config object accepts an initial set of consents at startup. After init, consent can be given or removed at any time using the instance methods. The SDK does not persistently store consent state — the host application is responsible for persisting user choices and re-providing them on each SDK initialization.

Feature grouping allows existing features to be collected into named groups so that consent can be given or removed for the entire group at once:

```text
Countly.createFeatureGroup("activity", ["sessions", "events", "views"]);
Countly.setConsentFeatureGroup("activity", true); // gives consent for all three
```

**Feature reactions:** when consent changes, each feature reacts as its own section describes:

- **sessions** - given while the app is in the foreground with automatic session tracking: a session begins. Removed: the running session ends.
- **events** - removed: running timed events are cleared.
- **views** - removed: all active views are stopped.
- **location** - given: stored location values are sent. Removed: stored values are cleared and a location erase request is sent.
- **crashes** - removed: the breadcrumbs are cleared.
- **users** - removed: pending profile changes are not sent.
- **push** - given: the token is obtained and sent, if permission allows. Removed: an empty token is sent and Countly messages are no longer shown.
- **remote-config** - given: values are downloaded, if automatic triggers are on. Removed: stored values stay.
- **content** - removed: the content zone is exited and displayed content is removed.
- **feedback** - removed: a widget on screen is closed, without a "closed" event (see User Feedback).
- **metrics** - removed: metrics are no longer added to requests (see Device Metrics).
- **apm** - removed: running traces are cancelled.

Common integration flow when requiresConsent = true:

1. Set requiresConsent = true in config — the SDK starts but collects nothing. It still sends a few requests that need no consent: the consent state, the health check, the SDK Behavior Settings fetch, a connection test report when the server arms one, and a location erase request at the end of init. The location erase request may change (see Recording Location).
2. Show your consent UI; persist the user's choices in your app storage.
3. Call giveConsent(featureNames) for the approved features — the SDK activates those features and notifies the server.
4. On every subsequent app launch, re-provide consent from your stored choices.
5. If the user later opts out, call removeConsent(featureNames) — the SDK stops those features and notifies the server.

### Silent Consent Removal

A device ID change without merge removes all consent silently: no consent request goes out (see Device ID Management). Everything the previous user needed was already sent under the old device ID before the switch. So on this removal, the features run only the reactions that change state on the device, and skip the ones that would send something:

- **Run:** timed events are cleared; the breadcrumbs are cleared; stored location values are cleared; a content or feedback widget on screen is closed; running traces are cancelled; Countly push messages are not shown until the "push" consent is given again.
- **Already done before the switch:** the running views were stopped, the session was ended, and pending events and profile changes were sent under the old device ID.
- **Skipped:** the consent request, the location erase request, and the empty push token, which was sent under the old device ID before the switch.

After the switch, each feature starts working for the new user once the app gives its consent again.

### Exposing Available Features for Consent

The SDK should expose all the features it supports for consent in the form of a method, static properties, or constant strings. The developer may check which features are available during development or when creating a consent form UI.

Developers shouldn't have to write the consent feature strings themselves. They should be provided either as constants or even as enums thereby eliminating the need for strings.

The following are the currently available features. Their names are sent with hyphens, not in camelCase: "star-rating", not "starRating", and "remote-config", not "remoteConfig".

- `sessions` - tracking when, how often, and how long users use your app/website
- `events` - allow events to be sent to the server (doesn't apply to other features using event mechanisms)
- `location` - allows location information to be sent. If consent has not been given, the SDK should force send an empty location upon begin_session to prevent the server from determining location via IP addresses
- `views` - allow tracking of which views/pages a user visits
- `scrolls` - allow user scrolls for scroll heatmap to be tracked (browser SDKs)
- `clicks` - allow user clicks for heatmaps as well as link clicks to be tracked (browser SDKs)
- `forms` - allow user's form submissions to be tracked (browser SDKs)
- `crashes` - allow crashes, exceptions, and errors to be tracked
- `attribution` - allows the campaign from which a user came to be tracked
- `users` - allow collecting/providing user information, including custom properties
- `push` - allows push notifications
- `star-rating` - allows their rating and feedback to be sent
- `apm` - allows usage of application performance monitoring features
- `remote-config` - allows downloading of remote configs from the server
- `feedback` - allows showing things like surveys and NPS
- `content` - allows server-driven content (Content Zone) to be fetched and displayed
- `metrics` - allows device and environment metrics to be sent, both on their own (recordMetrics) and inside other requests: session start, remote config fetch and health check (see Device Metrics)

Note that the available features may change depending on the platform.

### Networking and Params

Consent change requests are sent to the standard request endpoint using the common request parameters. They are added to the request queue and processed asynchronously — they are not sent directly like content fetch requests.

The consent state is sent as a single consent parameter containing a JSON object with the full current state of all features — not just the changed ones. Every update is a complete snapshot. Both giving and removing consent can be expressed in a single request.

```text
consent: JSON object — full current state of all features
  Example (decoded): {"sessions":true,"events":true,"views":false,"crashes":true,...}
  All features the SDK has are included as keys with boolean values.
```

Consent changes are sent to the standard /i endpoint.

```text
# Consent given for sessions and events, removed for views
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'consent={"sessions":true,"events":true,"views":false,...}'
```

The request is sent:

- once at the end of init, when consent is required, so that the server knows the starting state;
- after every consent change made by the app;
- after the server URL or the app key changes, while consent is required, because the new server or app doesn't know the state yet (see Changing the Server URL and Changing the App Key).

No consent request is sent while consent is not required, and none for the removal that comes with a device ID change without merge (see Silent Consent Removal).

An SDK may combine consent changes made within about one second into one request, as long as that request carries the final state.

The server keeps the consent state on the user's profile and records every change as a `[CLY]_consent` event, showing which features were given and which were removed.

### Storage

Consent state is not persisted by the SDK across sessions. The host application is responsible for storing the user's consent choices and calling the appropriate consent methods on every SDK initialization.

The SDK only holds consent state in memory during the current session. State is reset when:

- The app restarts and consent is not re-provided
- Device ID changes without merge, all consents are cleared

Exception: Push notification consent may be persisted by the platform's push module (where supported), so that a notification arriving while the app is not running can be handled (see Push Notifications). This is platform-specific and should not be relied upon for other features.
