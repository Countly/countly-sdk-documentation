---
title: "NodeJS > User Consent"
id: 360037442892
url: https://support.countly.com/hc/en-us/articles/360037442892-NodeJS
section: "SDK Specs"
edited_at: 2026-12-01T10:14:28Z
page: ../nodejs.md
---

## User Consent

This section describes how to set up GDPR compliant consent management with the Countly NodeJS SDK.

When consent management is enabled, each feature of the SDK works only after consent for it is given. The SDK does not store the consent state, so your app stores the user's choices and gives them to the SDK again at every start.

### Feature Names

The **Countly.features** property lists the features that need consent:

- **sessions**: allows sessions to be tracked
- **events**: allows your events to be sent to the server
- **views**: allows views to be tracked
- **crashes**: allows errors, crashes, and breadcrumbs to be recorded
- **attribution**: allows conversions to be reported
- **users**: allows user details and custom properties to be sent
- **location**: allows the country code, city, and IP address to be sent
- **star-rating**: allows star ratings to be reported
- **apm**: allows performance traces to be recorded
- **feedback**: allows feedback to be reported
- **remote-config**: allows remote config values to be downloaded

### Setup During Init

To enable consent management, pass true to the `require_consent` flag during the SDK initialization. The SDK then tracks nothing until consent for a feature is given. SDK Manager can turn the requirement on or off, as described in the SDK Behavior Settings section.

```javascript
Countly.init({
  app_key: "YOUR-APP-KEY",
  url: "https://your_server_url/",
  require_consent: true
});
```

### Changing Consent

When the user chooses what may be tracked, store their choice and give it to the SDK with `add_consent` at every start. You can pass one feature or an array of features. When the user changes their mind, call `add_consent` or `remove_consent`. The SDK reports both to the server.

```javascript
// give consent for one feature or several
Countly.add_consent("sessions");
Countly.add_consent(["events", "views", "crashes"]);

// remove consent
Countly.remove_consent("events");
```

If you call `begin_session` or `track_view` before the matching consent is given, the SDK keeps the last such call and runs it once the consent is given. A consent change made right before a device ID change or a `flush` call is sent right away, under the device ID of the user who made it.

When the device ID is changed without merging, all given consent is removed, as described in the Extended Device ID Management section.

### Feature Groups

You can group features under your own name with `group_features`, and then give or remove consent for the whole group at once:

```javascript
Countly.group_features({
  activity: ["sessions", "events", "views"],
  info: ["attribution", "users"]
});

// gives consent for sessions, events, and views
Countly.add_consent("activity");
```

### Checking Consent

To check whether consent is given for a feature or a group, call `check_consent`. To check whether any consent is given at all, call `check_any_consent`.

```javascript
var eventsAllowed = Countly.check_consent("events");
var anyAllowed = Countly.check_any_consent();
```
