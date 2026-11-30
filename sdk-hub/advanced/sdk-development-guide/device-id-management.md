---
title: "SDK Development Guide > Device ID Management"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../sdk-development-guide.md
---

## Device ID Management

### Exposed Methods

**Config Methods**

```text
CountlyConfig.setDeviceId(deviceId: String)
CountlyConfig.enableOfflineMode()
CountlyConfig.enableClearStoredDeviceId()
```

**Instance Methods**

```text
CountlyInstance.setID(deviceId: String)
String CountlyInstance.getID()
DeviceIdType CountlyInstance.getType()
CountlyInstance.enableOfflineMode()
CountlyInstance.disableOfflineMode(deviceId: String)
```

**Advanced Instance Methods**

```text
CountlyInstance.changeWithoutMerge(deviceId: String)
CountlyInstance.changeWithMerge(deviceId: String)
```

### Implementation Details

For config method **setDeviceId**

```text
CountlyConfig.setDeviceId(deviceId: String)
```

**Logic:** Sets the device ID to use during SDK initialization.

- If a valid string is provided, the SDK uses it as a DEVELOPER_SUPPLIED device ID
- If null is provided, the SDK generates an SDK_GENERATED UUID
- This only takes effect during init. If a stored device ID already exists (from a previous run), the stored value takes precedence unless the "clear stored device ID" flag is set
- Has no effect if called after SDK initialization

For config method **enableOfflineMode**

```text
CountlyConfig.enableOfflineMode()
```

**Logic:** Starts the SDK in offline mode (see Offline Mode below).

- If a device ID is also provided via setDeviceId, the provided ID takes precedence and offline mode is not entered

For config method **enableClearStoredDeviceId**

```text
CountlyConfig.enableClearStoredDeviceId()
```

**Logic:** Instructs the SDK to clear the persisted device ID during initialization.

1. If a real device ID is stored, the SDK first moves the pending events into a request under that stored ID, so that the previous user's data stays with the previous user. (Requests that are already queued carry their own ID.) If a push token was sent for that ID, it also sends an empty token under it (see Push Notifications).
2. It clears the stored device ID, its type, any cached generated ID (so that a new one is generated) and the session data.
3. It resolves the device ID as on a first init: the ID given in the config, offline mode, or a newly generated ID (see Device ID State Management During Init).
4. Data held in offline mode has no real device ID yet; it is sent under the newly resolved ID.
5. Meant for testing and forced user resets. Leaving it enabled in a released app creates a new user on every app start.

For instance method **setID**

This is the recommended method for changing the device ID at runtime. It automatically determines whether to merge or not based on the current device ID type, so most developers do not need to think about merge semantics.

```text
CountlyInstance.setID(deviceId: String)
```

**Logic:** Sets the device ID, automatically selecting the correct behavior:

- If the current device ID type is DEVELOPER_SUPPLIED or URL_PROVIDED: changes without merge (treats it as a user switch, ends the session, clears consent, starts fresh)
- If the current device ID type is SDK_GENERATED: changes with merge (associates the anonymous profile with the known user)
- If the current device ID type is TEMPORARY_ID (offline mode): leaves offline mode with the new ID
- If the provided ID is the same as the current ID, the call is ignored with a debug log, not a warning: apps often set the same ID at every start

For advanced instance method **changeWithoutMerge**

Advanced; most integrations should use setID() instead. Use this only when you explicitly need to force a non-merge device ID change regardless of the current device ID type.

```text
CountlyInstance.changeWithoutMerge(deviceId: String)
```

**Logic:** Changes the current device ID to the provided one without server-side merge.

- If the provided ID is the same as the current ID, the call is ignored with a debug log
- In offline mode, the call only leaves offline mode with the new ID (see enableOfflineMode); nothing else is reset
- Otherwise, in this order:

  1. Stops all running views and records their end events (see View Tracking), moves pending events into a request and saves pending user profile changes, so that they are recorded under the old ID. If a push token was sent for the old ID, sends an empty token under it (see Push Notifications)
  2. Ends the running session (automatic session tracking)
  3. Removes all consent WITHOUT sending consent-removal requests to the server (the change source is "device ID changed without merge"), so that the new user starts with a clean consent state. The features run only the reactions that change state on the device; reactions that would send something are skipped, because what the old user needed went out in step 1 (see "Silent Consent Removal" in User Consent)
  4. Changes the device ID (type DEVELOPER_SUPPLIED) and stores it
  5. Clears remote config values (or marks them as cached if caching is enabled), the content zone state and all started timed events
  6. Begins a new session with the new device ID, if one was running and the consent allows it. While consent is required, step 3 removed the "sessions" consent, so the session begins once the app gives it again
  7. Fetches the SDK Behavior Settings, triggers the automatic remote config download (if enabled and the consent allows it), starts a view for the current screen with automatic view tracking (see View Tracking), and notifies all modules of the change (the push module then sends the token for the new user, once consent and permission allow it)
- Does NOT send an old_device_id parameter (no merge on the server)

For advanced instance method **changeWithMerge**

Advanced; most integrations should use setID() instead. Use this only when you explicitly need to force a merge regardless of the current device ID type.

```text
CountlyInstance.changeWithMerge(deviceId: String)
```

**Logic:** Changes the current device ID to the provided one with server-side merge.

- If the provided ID is the same as the current ID, the call is ignored with a debug log
- In offline mode, the call only leaves offline mode with the new ID; no merge request is sent
- Otherwise:

  - Changes the device ID (type DEVELOPER_SUPPLIED) and stores it
  - Sends a request with "device_id=\<new>" and "old_device_id=\<old>", which tells the server to merge the old user profile into the new one
  - Does NOT end/restart the session (the session continues with the new ID)
  - Does NOT remove consent (the consent state is preserved)
  - Does NOT stop running views or clear started timed events
  - Deletes the stored remote config values, or marks them as cached with value caching (see Remote Config)
  - Once the merge request has been sent, fetches the SDK Behavior Settings and triggers the automatic remote config download (if enabled). Neither may go out before the merge request: the server would create the new user first, and the merge would then join two users instead of moving one
  - Notifies all modules of the change

For instance method **getID**

```text
String CountlyInstance.getID()
```

**Logic:** Returns the current device ID used by the SDK.

For instance method **getType**

```text
DeviceIdType CountlyInstance.getType()
```

**Logic:** Returns the type of the current device ID. Possible values: DEVELOPER_SUPPLIED, SDK_GENERATED, TEMPORARY_ID (offline mode), URL_PROVIDED (browser SDKs)

For instance method **enableOfflineMode**

Enters offline mode at runtime, for example when the user logs out.

```text
CountlyInstance.enableOfflineMode()
```

**Logic:** Puts the SDK into offline mode (see Offline Mode below).

- It works like changeWithoutMerge to the placeholder ID: pending data is recorded under the current ID, the session ends and consent is removed

For instance method **disableOfflineMode**

Leaves offline mode. The device ID is optional.

```text
CountlyInstance.disableOfflineMode(deviceId: String)
```

**Logic:** Leaves offline mode and sends the queued requests.

- Ignored with a warning when the SDK is not in offline mode.
- With a device ID: works like setID in offline mode, and the ID gets the type DEVELOPER_SUPPLIED.
- Without a device ID (null or empty): the SDK returns to the device ID it had before it entered offline mode, with that ID's type. If offline mode started at init and there is no earlier ID, the SDK generates one (SDK_GENERATED).
- Either way, the placeholder and its type are replaced with that ID and its type in all queued requests, and they are sent. No merge request is sent.
- Consent that was removed when offline mode began at runtime is not given back. While consent is required, the app gives it again.
- The push token is sent for the ID now in use (see Push Notifications).

### General Information

During the first SDK initialization, the SDK must acquire a device ID. It is a string value that identifies the user.

The device ID is either generated by the SDK or provided by the integrator as part of the init configuration. The standard generation algorithm is UUID v4. If on a specific platform there are multiple ways a device ID could be generated, it should be possible to specify which method should be used. A browser SDK also accepts a device ID from the page URL (the `cly_device_id` query parameter), so that a user can be followed from one site or app to another; its type is URL_PROVIDED.

Which of them is used at init is decided by the rule in Device ID State Management During Init.

Whatever value is acquired, it must be stored persistently, except in a memory mode (see Storage). If another value was already acquired before, that one is used, unless the `enableClearStoredDeviceId` config flag is set (see above).

When acquiring a device ID, the SDK takes note of its source (its type), and sends it with every request in the "t" parameter (see Making Requests).

### Device ID State Management During Init

At init, the SDK decides the device ID with one rule:

1. If a real device ID is stored from an earlier run, the SDK uses it, unless the "clear stored device ID" flag is set.
2. Otherwise it takes the first of these that is available: the ID from the page URL (browser SDKs, type URL_PROVIDED), the ID the developer gave in the config, offline mode (enabled in the config, or still active from the previous run unless the clear flag is set), and finally a newly generated ID.

When the SDK takes an ID while offline mode was active from the previous run, it leaves offline mode, and the requests queued under the placeholder get that ID and its type. The rule covers every combination of a stored ID, an ID in the config, offline mode in the config, an ID in the page URL and the clear flag.

### Changing Device ID

In addition to initialization, developers may need to change the device ID while the app is running. For example, when an end-user signs out and another end-user signs in. The SDK must provide a way to change the device ID at any point while the app is running.

This change can be done with or without a server-side merge. If the new and current device ID are exactly the same, the SDK must ignore the call. If an invalid value (empty or null) is provided, the request is ignored with a warning. In offline mode, any change to a real ID only leaves offline mode.

#### Without Merging

Replaces the internally used device ID with the new one and uses it for all new requests, persistently storing it for further sessions. Steps:

1. Stop the running views, add currently recorded, but not queued, events to the request queue, and save pending user profile changes
2. End the current session
3. Remove all consent, without sending consent requests
4. Change the device ID and store it persistently
5. Clear remote config values, the content zone state and all started timed events
6. Begin a new session with the new device ID, if the consent allows it
7. Fetch the SDK Behavior Settings, download remote config when automatic triggers are on, and start a view for the current screen when automatic view tracking is on

#### With Merging

Allows changing a device ID to an internal user ID while merging server-side data from the unauthenticated session. Steps:

1. Temporarily keep the current device ID
2. Change the device ID and store it persistently
3. Use the old_device_id API with the old device ID to merge the data on the server
4. Clear remote config values (or mark them as cached when caching is enabled)
5. After the merge request has been sent, fetch the SDK Behavior Settings and, when automatic triggers are on, download remote config
6. No need to end/restart the current session, stop the running views or clear started timed events

### Retrieving the Current Device ID and Type

There should be a call that returns the currently used device ID (e.g., "getID()") and another that returns the current device ID type (e.g., "getType()").

There are 4 device ID types, sent in the "t" request parameter with the values in brackets:

- DEVELOPER_SUPPLIED (0) - provided by the developer, either during init or by changing the device ID after init
- SDK_GENERATED (1) - generated by the SDK
- TEMPORARY_ID (2) - the SDK is in offline mode
- URL_PROVIDED (3) - taken from the page URL (browser SDKs)

### Offline Mode

In offline mode, the SDK records all data locally but sends nothing to the server until a real device ID is provided. It is useful when the app can't know the user yet, for example before login, and doesn't want an anonymous profile to be created for that time. The SDK enters it with the config option or the instance method enableOfflineMode.

- Requests created in offline mode use the placeholder device ID "CLYTemporaryDeviceID" and the device ID type TEMPORARY_ID. They are queued but not sent.
- Calls that need the server's answer don't run: feedback widgets, remote config downloads, and entering or refreshing the content zone. SDK Behavior Settings fetches and health checks are not sent.
- The SDK leaves offline mode when a real device ID is provided (setID, changeWithoutMerge or changeWithMerge) or when disableOfflineMode is called. It replaces the placeholder with the real ID in all queued requests (it finds `&device_id=<placeholder>` and replaces it with `&device_id=<realId>`, and replaces the device ID type `&t=2` with the type of the real ID), and they are sent. No merge request is sent, because the server never saw the placeholder.
- At every init, when the SDK is not in offline mode, it replaces the placeholder and its type (t=2) with the current device ID and its type in any queued request still carrying them, so that such requests can never block the queue.

Offline mode always records under the placeholder. It is not a way to pause sending while keeping the current device ID.

### Storage

The device ID and its type must be stored persistently using the platform's preferred storage mechanism (e.g., SharedPreferences, UserDefaults, localStorage). In offline mode, the SDK also keeps the device ID and type it had before offline mode, for disableOfflineMode(). On each subsequent initialization, the stored device ID takes precedence over any config-provided value (unless the "clear stored device ID" flag is set).

Any memory mode, where the SDK keeps its data only in memory (for example a browser's storage mode "none", or a build without persistent storage), can't keep the device ID: a device ID that the developer doesn't give is generated again at every init, so every init counts as a new user. Giving the device ID, or changing it once the user is known (setID), is then the developer's responsibility.

The C++ SDK clears the stored device ID at start by default (see Device ID at Start in SDK Specifics).

### Consent

Device ID management itself does not require a specific consent feature group. However, changing the device ID without merge removes all granted consent without sending consent-removal requests to the server. This ensures the new user profile starts with a clean consent state. On this silent removal the features run only their reactions that change state on the device, and skip the ones that would send something (see [Silent Consent Removal](../sdk-development-guide.md#silent-consent-removal)). Changing the device ID with merge preserves the current consent state.
