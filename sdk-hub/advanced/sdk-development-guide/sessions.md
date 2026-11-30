---
title: "SDK Development Guide > Sessions"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../sdk-development-guide.md
---

## Sessions

### Exposed Methods

**Config Methods**

```text
CountlyConfig.enableManualSessionControl()
CountlyConfig.enableManualSessionControlHybridMode()
CountlyConfig.setUpdateSessionTimerDelay(delay: int)
```

**Instance Methods**

```text
CountlyInstance.beginSession()
CountlyInstance.updateSession()
CountlyInstance.endSession()
```

### Implementation Details

For config method **enableManualSessionControl**

```text
CountlyConfig.enableManualSessionControl()
```

**Logic:** Enables manual session control. When enabled, the SDK does not automatically handle beginning, updating, and ending sessions. The developer must call beginSession, updateSession, and endSession manually. Server override: the SDK Behavior Settings key "ast" can turn automatic session tracking on (and off). While it is on, the manual session methods are ignored with a warning.

For config method **enableManualSessionControlHybridMode**

```text
CountlyConfig.enableManualSessionControlHybridMode()
```

**Logic:** Enables hybrid manual session control mode. Optional: an SDK may leave it out. In this mode:

- The developer must manually call beginSession and endSession
- Session updates are sent automatically by the SDK, on the update timer
- This only works when manual session control is also enabled
- Calls to updateSession are ignored with a warning in hybrid mode

For instance methods **beginSession / updateSession / endSession**

```text
CountlyInstance.beginSession()
CountlyInstance.updateSession()
CountlyInstance.endSession()
```

**Logic:** These methods only work when manual session control is enabled. If automatic session tracking is active, the calls are ignored with a warning.

`beginSession`

- Requires the "sessions" consent, and session tracking allowed by the SDK Behavior Settings (key "st")
- If a session is already running, the call is ignored with a warning, and the invalid call is counted in the health check (log code w760)
- Saves any pending user profile changes first
- Sends a begin_session request that includes the metrics (with the "metrics" consent, see Device Metrics) and the location data (if set)
- If orientation tracking is enabled, records the current orientation
- Starts measuring the session duration

`updateSession`

- Requires the "sessions" consent, and session tracking allowed by "st"
- If no session is running, the call is ignored with a warning and counted in the health check (log code w760). The server would otherwise start a new session from it.
- Saves any pending user profile changes, then sends session_duration with the seconds elapsed since the last session request
- Ignored in hybrid mode (the SDK sends the updates itself)

`endSession`

- Requires the "sessions" consent. A session that is running when the server turns session tracking off ("st") still ends normally.
- If no session is running, the call is ignored with a warning and counted in the health check (log code w760). The server would otherwise start a new session from it.
- Moves pending events into a request and saves pending user profile changes first, so that they are recorded inside the session
- Sends an end_session request with the seconds elapsed since the last session request
- Resets the "first view" state of view tracking

### General Information

For SDKs to track user sessions, there are 3 kinds of calls:

- begin_session - indicates that a session was just started or the app came to the foreground
- end_session - indicates that the session ended or the app went to the background
- session_duration (update) - indicates that the session is still continuing and records the elapsed time since the last update or begin_session call

SDK sessions can be managed in 2 ways:

- automatically by the SDK - session requests are sent according to the app lifecycle, together with automatic session update requests after periodic timeframes (60 seconds by default). This is the default in app SDKs and browser SDKs.
- manually by the developer - session requests are triggered by the developer, including the periodic update requests. SDKs without an app lifecycle (server-side and command line SDKs) offer only manual sessions.

The SDK measures the session duration with a monotonic clock where the platform has one, so that changes of the device's clock do not distort it. It reports whole seconds and carries the fraction of a second that was not reported over to the next session request.

### Networking and Params

Here is the API documentation for sessions:

- [API Reference](https://api.count.ly/api/core/bulk/ingestion)

**Starting a Session**

The SDK sends the **begin_session=1** param. The same request also contains the metrics parameter (with the "metrics" consent) and, if set, the location parameters.

```text
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'begin_session=1' \
  --data 'metrics={...}'
```

**Session Update**

On every tick of the update timer (60 seconds by default), the session is extended by sending the **session_duration** param with the number of seconds that passed since the previous session request (begin_session or session_duration, whichever was last). It might look something like:

```text
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'session_duration=60'
```

**Ending a Session**

The SDK sends the **end_session=1** param, including the **session_duration** parameter with how many seconds passed since the last session request (begin_session or session_duration, whichever was last). It might look something like this:

```text
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'end_session=1' \
  --data 'session_duration=60'
```

How the server treats these requests:

- It caps each session_duration value at its configured limit (24 hours by default) and turns a negative value into 30 seconds.
- A session_duration or end_session that arrives while the server has no running session for the user starts a new session. That is why the SDK must never send them without a running session.
- A begin_session that arrives while the previous session is still open closes that session first.

Here are a few example requests generated by different session lengths:

**2 min 30 second session**

```text
begin_session=1&metrics={...} // first begin session request
session_duration=60 // first update session request
session_duration=60 // second update session request
end_session=1&session_duration=30 // end session request
```

**30 second session**

```text
begin_session=1&metrics={...} // first begin session request
end_session=1&session_duration=30 // end session request
```

### Storage

Sessions are not stored directly. Their requests are added to the request queue like any other request. A session that was still running when the app was killed is not ended by the SDK; the server closes it when the next begin_session arrives.

### Consent

The feature depends on the "sessions" consent. When the consent is removed, the SDK ends the running session right away. When the consent is given while the app is in the foreground and automatic session tracking is active, the SDK begins a session.

### Automatic Session Tracking

Automatic session tracking is the **default behavior** in app SDKs and browser SDKs. The SDK manages the full session lifecycle (begin, periodic updates, and end) without any explicit calls from the developer. Sessions are tied to the platform's app lifecycle.

#### How It Works

For apps that have a visual component (not command line or server-side tracking), the SDK tracks sessions while the app is visible and in the foreground:

- **Session begins** when the app enters the foreground (first visible screen)
- **Session updates** are sent periodically (every 60 seconds by default) while the app remains in the foreground
- **Session ends** when the app goes to the background (no visible screens remain)

Returning to the foreground after being in the background starts a **new session** (subject to the [session cooldown](../sdk-development-guide.md#session-cooldown) on the server).

#### Lifecycle Integration

The SDK must integrate with the platform's app lifecycle to trigger session events correctly. Regardless of platform, the core principles are:

- Hook into the platform's lifecycle observers to detect foreground/background transitions.
- On platforms where multiple visual components have independent lifecycles, maintain an **internal counter** to track active components. A `begin_session` is sent only on the 0 > 1 transition, and an `end_session` only on 1 > 0. Intermediate transitions must NOT trigger session events.
- Where possible, register lifecycle callbacks automatically during initialization. Otherwise, the developer must forward lifecycle events to the SDK manually.
- While a session is active, send periodic `session_duration` updates every **60 seconds** (configurable, minimum 1 second). Updates report the elapsed seconds since the last session request.

#### Precautions

- Component recreation events (e.g., screen rotation) should NOT trigger session begin/end; the internal counter handles this correctly.
- If the SDK is initialized while the app is already in the foreground, it detects this and sends `begin_session` immediately.
- Unbalanced lifecycle calls (counter going negative) are ignored with an error log.
- Consent withdrawal mid-session ends the session immediately. Consent granted while in the foreground begins one automatically.
- Changing the device ID without merge ends the running session under the old device ID and begins a new one under the new device ID, if the consent allows it: while consent is required, the change removes all consent, and the new session waits until the app gives the "sessions" consent again. With merge, the session continues.
- The SDK Behavior Settings key "ast" can turn automatic session tracking off and on, overriding the developer's choice. When the key "st" turns session tracking off, no new session begins; a session that is already running still ends normally.

#### Browser SDKs

A browser has no app lifecycle in the same sense, and a visit usually spans several page loads. A browser SDK therefore follows these rules:

- Automatic session tracking starts at init, like in apps. A developer who wants to control sessions (for example in a single-page app) enables manual session control.
- A session continues across page loads of the same site. The SDK keeps the session in storage (a session cookie) for a configurable time after the last activity, 30 minutes by default. Leaving a page sends only the elapsed duration, not end_session. If the next page loads within that time, the session continues; otherwise the next page load begins a new session, and the server closes the previous one when that begin_session arrives.
- Session time is counted only while the page is visible and focused, and while the user has been active within a configurable time (20 minutes by default). Mouse, keyboard, scroll or click input resumes the counting.
- Ending a session explicitly, for example on logout, sends a real end_session.

### Manual Session Tracking

With **enableManualSessionControl**, the app makes the session calls itself (see Implementation Details). SDKs without an app lifecycle (server-side and command line SDKs) provide only this mode.

#### Enabling Manual Mode

In manual mode, the SDK sends no session request by itself and doesn't react to app lifecycle events (foreground and background) for sessions: lifecycle callbacks and app state observers trigger no session requests.

#### Hybrid Mode

Hybrid mode (**enableManualSessionControlHybridMode**) is optional. It suits apps that need explicit control over when sessions start and end, but don't want to send the periodic updates themselves.

#### Precautions

In pure manual mode (non-hybrid), the app sends the periodic `updateSession()` calls itself. The recommended interval is 60 seconds, matching the automatic mode default. If the app forgets, the session time between the last update and the end is reported only at the end. Out-of-order calls and the first view reset are described with beginSession, updateSession and endSession above.

### Session Cooldown

In some cases, it is difficult to know for sure if a session has ended, such as with web analytics when a user is leaving the page, and whether they will visit another page or not. This is why the server has a small *cooldown* time of 15 seconds. If the end_session request is sent and then the begin_session request is sent within 15 seconds, it is counted as the same session, and the session duration extends this session instead of being applied to a new one.

This makes it easier to call the end_session on each page unload without worrying about starting a new session if the user visits another page.

If you don't need this behavior, pass the **ignore_cooldown=true** parameter with all the session requests, and the server will not extend the session. Rather, it will always count it as a new session.

The 15-second cooldown is a default value and may be configured on the server, so don't rely on it being 15 seconds.
