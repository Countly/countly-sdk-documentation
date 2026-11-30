---
title: "SDK Development Guide > Other Features"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../sdk-development-guide.md
---

## Other Features

### Attribution

Attribution allows attributing installs from specific campaigns.

There are 2 forms of attribution: directAttribution and indirectAttribution.

There should be a way to provide them during init and there should be a way to provide them after init. Values given in the config are recorded at the end of init.

These values are sent in a separate request, which goes into the request queue right away.

This requires "attribution" consent; without it, the calls are ignored.

What the server does with them: the server's attribution feature (campaigns created in the dashboard) counts the install for the campaign, stores the campaign on the user's profile, and sends the campaign's postbacks to ad networks. A user is attributed once; later attributions are ignored unless the server allows reassigning campaigns, which it always does for web apps.

#### Exposed Methods

**Config Methods**

```text
CountlyConfig.setDirectAttribution(campaignType: String, campaignData: String)
```

**Instance Methods**

```text
CountlyInstance.recordDirectAttribution(campaignType: String, campaignData: String)
```

#### Direct Attribution

With this the dev is able to provide 2 String values: "Campaign type" and "Campaign data". The "type" determines for what purpose the attribution data is provided. Depending on the type, the expected data will differ, but usually that will be a string representation of a json object.

There is one type: "countly". That type expects the data to look like following: '{"cid":"[PROVIDED_CAMPAIGN_ID]", "cuid":"[PROVIDED_CAMPAIGN_USER_ID]"}'. The inserted values would be retrieved from install attribution, for example from the install referrer of the store.

The call to record it is recordDirectAttribution (see Exposed Methods); browser SDKs take the campaign ID and the click ID instead (see below).

If the provided type is "countly", the data string is a stringified JSON object that has 2 values: "cid", the Campaign ID, and "cuid", the Campaign user ID (the ID of the user's click on the campaign link).

- An empty type or data, data that is not valid JSON, or a type other than "countly" produces a warning, and nothing is sent.
- The "Campaign ID" value is mandatory. If it has no valid value, the call is ignored with a warning.
- The "Campaign user ID" value is optional and if it is missing or invalid, only the "Campaign ID" value should be sent.

The param for the campaign ID should be added as:

```text
"&campaign_id=[PROVIDED_CAMPAIGN_ID]"
```

The param for the campaign user ID should be added as:

```text
"&campaign_user=[PROVIDED_CAMPAIGN_USER_ID]"
```

The server records the install only for a campaign that exists in the app. When a campaign user ID is sent, it must be the ID of a click the server recorded for that campaign; with an unknown one, the server records nothing. The campaign ID `cly_organic` records an organic install.

The type "_special_test" is reserved for internal tests: its data is sent, URL-encoded, in an `attribution_data` parameter, which the server does not store. New SDKs don't need to offer it.

**Browser SDKs:** a campaign link sends the visitor to the website with `cly_id` (the campaign ID) and `cly_uid` (the click ID) in the page URL. The SDK stores both when the page loads. Its direct attribution call takes the campaign ID and the click ID as arguments, uses the stored values when they are not given, and falls back to `cly_organic` when there is no campaign at all. The site calls it at the moment of the conversion, for example after a sign-up.

#### Indirect Attribution

With this the dev is able to provide a map/dictionary of String to String values. This allows multiple values to be provided.

Common values that would be provided here would be IDFA (for iOS) and AdvertisingId (for Android).

Each usable value will have a predefined key that has to be used. IDFA will need to be provided with the "idfa" key and Advertising ID will need to be provided with the "adid" key. These keys have to be provided by the SDK as "constant" variables or some other convenient way where the developer is not setting the final key manually.

The pseudo code for recording indirect attribution would look something like this:

```text
Map<String, String> attributionValues = new HashMap<>();
attributionValues.put(AttributionIndirectKey.AdvertisingID, getAdvertisingID());
Countly.recordIndirectAttribution(attributionValues);
```

The map/dictionary with valid key-value pairs will then be transformed into a JSON object, which is set to the "aid" param and queued right away.

Each key-value pair should be validated. If the key or value is either null, undefined or empty string, that key-value pair should be removed from the map/dictionary and a warning is logged.

It should not be validated if the provided keys are part of our officially supported ones ("idfa" and "adid" at the time of writing). Just that the keys and their values are legitimate values.

If no valid pair is left after the validation, the call is ignored with a warning.

The call to record this value should be named something similar to "recordIndirectAttribution".

The server stores each value on the user's profile in lowercase, together with its MD5 and SHA-1 hashes, so that ad networks can match their own IDs to the user.

Browser SDKs don't offer indirect attribution, as browsers have no advertising IDs.

The param in the request would look something like:

```text
&aid={"adid":[PROVIDED_ATTRIBUTION_ID], "idfa":[PROVIDED_IDFA_VALUE]}
```

Or:

```text
&aid={"adid":[PROVIDED_ATTRIBUTION_ID]}
```

Or:

```text
&aid={"idfa":[PROVIDED_IDFA_VALUE]}
```

Or:

```text
&aid={"rndid":[SOME_OTHER_ID_VALUE]}
```

### SDK Internal Limits

The SDK limits the size of the data it records, so that a mistake in an app cannot produce oversized requests. The developer can change each limit in the config, for example `CountlyConfig.sdkInternalLimits.setMaxKeyLength(value: int)`, and the server can override it with the SDK Behavior Settings key named next to it.

The SDK should have the following limits:

- "**maxKeyLength**" - 128 chars (server key "lkl")

Limits the maximum size of all string keys.
"Keys" include:
- event names
- view names
- custom trace key name (APM)
- network trace key name (APM)
- custom metric key (APM)
- segmentation key (for all features)
- custom user property
- custom user property keys that are used for property modifiers (mul, push, pull, set, increment, etc)

- "**maxValueSize**" - 256 chars (server key "lvs")

Limits the size of all values in our key-value pairs.
"Value" fields include:
- segmentation value in case of strings (for all features)
- custom user property string value
- user profile named key (username, email, etc) string values. Except the "picture" and "picturePath" fields, which have their own limit, "maxValueSizePicture" (see below)
- custom user property modifier string values. For example, for modifiers like "push," "pull," "setOnce", etc.
- breadcrumb text
- manual feedback widget reporting fields (reported as an event)
- rating widget response (reported as an event)

- "**maxValueSizePicture**" - 4096 chars (no server key)

Limits the user profile's "picture" URL and "picturePath" values, which are often longer than other values. The developer can change it with `setMaxValueSizePicture`; the server can't override it.

- "**maxSegmentationValues**" - 100 developer-supplied entries (server key "lsv")

Max amount of custom (dev-provided) segmentation in:

- Event segmentation

- View segmentation

- Global view segmentation

- Custom (Global) crash segmentation

- Crash segmentation

- Custom APM Metrics

- Custom user properties sent in one profile update

When there are more entries, the SDK keeps entries up to the limit and drops the rest with a warning that names the dropped keys. Where the platform's map type keeps the order in which the entries were added, the first ones are kept.

- "**maxBreadcrumbCount**" - 100 entries (server key "lbc")

Maximum amount of breadcrumbs that can be recorded before the oldest one is deleted

- "**maxStackTraceLinesPerThread**" - default value of 30 (server key "ltlpt")

limits how many stack trace lines would be recorded per thread

- "**maxStackTraceLineLength**" - default value of 200 (server key "ltl")

limits how many characters are allowed per stack trace line. This also limits the crash message length.

Besides these 2 crash limits, there is an internal one that can't be changed: "maxStackTraceThreadCount", at most 50 recorded threads, as a sanity check. Where a stack trace comes as one string, the SDK splits it into lines and applies the limits to each, so a report has at most 50 × 30 = 1,500 lines. The whole stack trace is also capped at 20,000 characters (see Crash Reporting).

No limits are applied to native crash reports, such as PLCrashReporter reports on iOS and native (NDK) crash dumps on Android.

Rules for all limits:

- **Invalid values** - a value below 1 is ignored with a warning. From the config, the default stays; from the server, it counts as a missing setting, so the developer's value (or the default) applies (see SDK Behavior Settings). It is never raised to 1 or used as given.
- **Cutting** - a string over its limit is cut to the limit, and a warning is logged. Values that are not strings (numbers, booleans) are not changed.
- **Order** - limits are applied when the data is recorded, before it is queued. A limit changed later by the server applies to data recorded from then on.
- **Internal data** - the SDK's own keys and values (for example "[CLY]_" event keys and the reserved segmentation of internal events) are not cut, so that the server can read them.

### Backoff Mechanism

The SDK uses a backoff mechanism to pause sending queued requests for a while when the server answers slowly, so that a struggling server gets time to recover instead of receiving more load.

- [Feature Documentation](https://support.countly.com/hc/en-us/articles/9290669873305#h_05JJ9EJ330VBFVZRZEWZYSZT30)

#### Exposed Methods

**Config Methods**

```text
CountlyConfig.disableBackoffMechanism()
```

#### Implementation Details

The backoff mechanism should be applied where the SDK sends the request queue.

It is checked after every request that succeeded, once that request has been removed from the queue. It uses a 3-stage check to determine whether to initiate backoff:

1. **Response Time Check**: the time from sending the request until its whole response arrived is greater than or equal to the accepted timeout (default: 10 seconds). This is the full round trip, including the time the server takes to answer, not only the time to open the connection.
2. **Queue Load Check**: the number of requests still in the queue is less than or equal to the accepted share of the maximum request queue size (default: 50%). A fuller queue means the SDK is behind, so it keeps sending.
3. **Request Age Check**: the request that just succeeded was created no longer ago than the accepted request age (default: 24 hours), measured from its `timestamp` parameter, which is in milliseconds. An older request means the SDK is catching up on a backlog, so it keeps sending.

If all conditions are met, the SDK enters backoff mode and pauses sending queued requests for a defined duration (default: 60 seconds). After that duration, the SDK starts sending the queue again right away.

The current request is still processed and removed from the queue, since a response was received.

While the pause lasts:

- The SDK keeps recording. Events and other data are still recorded and queued; only sending waits.
- Calls that ask the SDK to send the stored requests also wait for the pause to end. Closing by sending is the exception (see Closing the SDK): its last send, like a server SDK's call that waits until the queue is sent before the process ends, goes out right away, so that closing is not delayed.
- The pause is kept only in memory. When the app or the process starts again, sending starts normally.

**Note**: Immediate requests are not subject to the Backoff Mechanism. These are the requests the SDK sends directly instead of through the queue, for example remote config downloads, feedback widget lists, content, and the SDK Behavior Settings fetch.

The backoff mechanism only reacts to slow answers that succeeded. A failed request (a network error, or an answer that is not a success) follows the retry cool-down described in SDK Storage and Requests. It doesn't start a backoff and isn't counted as one.

These parameters are configurable via the SDK Behavior settings for the Backoff Mechanism:

- `bom`: Enable/disable the backoff mechanism (default: true)
- `bom_at`: Accepted timeout in seconds (default: 10)
- `bom_rqp`: Accepted request queue percentage, as a fraction above 0 and at most 1 (default: 0.5). The dashboard shows it as a percentage, for example 50%, and the server sends it as a fraction.
- `bom_ra`: Accepted request age in hours (default: 24)
- `bom_d`: Backoff duration in seconds (default: 60)

`bom_at`, `bom_ra` and `bom_d` are whole numbers of at least 1. A value that is out of range or of the wrong type is ignored with a warning, as if the server had not sent it (see SDK Behavior Settings). In the dashboard, operators can pick a preset (Default, Aggressive, Relaxed) or set the values one by one.

**The developer's choice and the server's setting:** `disableBackoffMechanism()` turns the mechanism off from the start of init, before any server settings have arrived. When the server's settings contain `bom`, that value wins in both directions: `true` turns the mechanism on even if the developer turned it off, and `false` turns it off. When the server's settings don't contain `bom`, the developer's choice applies.

- [SDK Behavior Settings](https://support.countly.com/hc/en-us/articles/9290669873305#h_05JJ9EJ330VBFVZRZEWZYSZT30)

To observe SDK health and how the backoff mechanism is doing, two health check parameters are sent for the backoff mechanism:

- `bom`: how many times a backoff started (each time is one pause)
- `cbom`: the longest series of backoffs that followed each other, with no request in between that was answered in time

Both counters are kept across restarts. Once a health check has been delivered, the amount it reported is subtracted from `bom`, and `cbom` goes back to 0 if it still holds the reported value. Backoffs counted while the health check was on its way are kept for the next one. For more information about SDK Health Checks see [here](../sdk-development-guide.md#health-checks).

For config method **disableBackoffMechanism**

```text
CountlyConfig.disableBackoffMechanism()
```

**Logic:** Disables the backoff mechanism

- After disabling, the mechanism must not work, unless the server's SDK Behavior Settings turn it on with "bom".
- It applies from the start of init, also before any server settings have been received.

### SDK Behavior Settings

SDK Behavior Settings provide a way for the server to configure the SDK. An operator sets them in the SDK Manager of the dashboard. They decide which features are allowed to work, which internal limits are used, how much data is batched and how often it is sent, and which events and user properties are filtered out.

- [Product Documentation](https://support.countly.com/hc/en-us/articles/30459276723353#h_01HZ7RDSRQ1B93E997YXZMNN9Q)

#### Exposed Methods

**Config Methods**

```text
CountlyConfig.setSDKBehaviorSettings(sdkBehaviorSettings: String)
CountlyConfig.disableSDKBehaviorSettingsUpdates()
```

#### Implementation Details

During init, the SDK applies the behavior settings it already has. At the end of init, it fetches the current settings from the server, stores the answer persistently and reconfigures itself.

The settings come in layers, and each layer overrides the ones before it:

```text
SDK's Default < Developer's Config < Provided Behavior Settings < Stored Behavior Settings
```

SBS = SDK Behavior Settings

- **Stored behavior settings** are the last valid answer from the server.
- **Provided behavior settings** (setSDKBehaviorSettings) stand in for a server answer while nothing is stored, for example on the first launch without internet access. Once the server has answered, they are no longer used.
- A setting that is in the answer replaces the developer's value for it, whether that turns something on or off, or raises or lowers a value.
- A setting that is not in the answer, or whose value is invalid, falls back to the developer's config, and without one, to the SDK's default.

| **Init Time Status** | **Initial Behavior** |  |  |
|---|---|---|---|
| Stored SBS | Provided SBS | Offline Mode |  |
| ● |  |  | Uses Stored SBS |
| ● | ● |  | Uses Stored SBS |
| ● |  | ● | Uses Stored SBS |
| ● | ● | ● | Uses Stored SBS |
|  | ● |  | Uses Provided SBS |
|  | ● | ● | Uses Provided SBS |
|  |  | ● | Uses Developer's Config |
|  |  |  | Uses Developer's Config |

After this initial behavior, the SDK fetches the SDK Behavior Settings again to be up to date and stores the answer. If that request fails or the answer is invalid, it keeps using what it has.

**When the SDK fetches the settings:**

- at the end of init;
- every `scui` hours while the SDK runs (default: 4 hours). When `scui` changes, the timer restarts with the new interval;
- when the app comes back to the foreground and `scui` hours have passed since the last fetch;
- when the SDK leaves offline mode;
- after a device ID change, because an answer can carry parts meant for one user (see Networking and Params). After a change without merge, right away. After a change with merge, once the merge request has been sent, because the fetch would otherwise create the new user on the server first (see Remote Config);
- after the server URL or the app key changes (see Changing the Server URL and Changing the App Key).

While offline mode is on (see Device ID Management), the SDK doesn't fetch the settings. The settings themselves never stop the fetch: it still goes out when `networking` or `tracking` is off, because otherwise the server could never turn them back on. It is the only request that ignores the networking setting (see Immediate Requests).

**Applying an answer:**

- Each valid answer replaces the stored one completely; it is never merged with it. An answer with an empty `c` is valid and means that the operator set nothing, so every setting goes back to the developer's config or the default.
- A value of the wrong type, or outside the valid values in the table under Storage, is ignored with a warning, as if the key were missing.
- Keys the SDK doesn't know are ignored, so that a newer server can add settings.
- Changes apply to data recorded from then on. Data that is already queued is not changed.

After fetching the settings, the module must notify dependent components to allow them to reconfigure themselves with the updated settings. The notification mechanism can be implemented as a single function or a callback, allowing features to handle updates themselves. The exact approach depends on SDK design and platform constraints.

When a setting changes while the SDK runs:

- `tracking` off: the SDK records nothing new. Requests already in the queue are still sent.
- `networking` off: the SDK sends nothing except the behavior settings fetch. It keeps recording and queuing, and sends the queue once networking is back on.
- `st` off: a running session ends normally, and no new session begins (see Sessions).
- `ast`, `avt`, `acr`: automatic session tracking, automatic view tracking and automatic crash reporting start or stop as if the developer had configured them that way. With `ast` off, sessions follow the app's own session calls.
- `cr`: the consent requirement turns on or off, which acts like removing or giving consent (see User Consent).
- `lt` off: location tracking stops, and sessions carry an empty location. `lt` on: location tracking works, also when the app turned it off with disableLocation. Without the key, the app's own choice applies (see Recording Location).
- `scui`: the fetch timer restarts with the new interval.
- Limits, queue sizes and intervals: they apply to data recorded from then on (see SDK Internal Limits, SDK Storage and Requests, Content Zone and Backoff Mechanism).

For config method **setSDKBehaviorSettings**:

```text
CountlyConfig.setSDKBehaviorSettings(sdkBehaviorSettings: String)
```

**Valid values**

- A JSON object in the same format as the server's answer (see Networking and Params), for example an answer copied from the server: `{"v":2,"t":1742459739383,"c":{"tracking":true,"lkl":64}}`
- The content triggers ("jt", see [Content Triggers](../sdk-development-guide.md#content-triggers)) can be given the same way, next to "c".
- An empty or invalid value is ignored with a warning, and init continues.

**Logic:** In some cases, the behavior settings may not be applied on the app's first run, or the app might temporarily lack internet connectivity. Therefore, providing the behavior settings through a dedicated configuration function becomes necessary.

- They are used only while no answer from the server is stored, and they are checked like a server answer.
- After the SDK behavior settings are supplied, they are among the first components processed during SDK initialization. Relevant parts of the system are notified of any changes before the rest of the initialization continues.

For config method **disableSDKBehaviorSettingsUpdates**:

```text
CountlyConfig.disableSDKBehaviorSettingsUpdates()
```

**Logic:** By default, SDKs fetch the behavior settings from the server. However, in some cases, network traffic may increase due to unintended factors. This configuration method disables behavior settings requests to help mitigate such issues.

- After SDK behavior settings updates are disabled, only the fetch requests stop.

The SDK still reads the stored behavior settings and the provided behavior settings.

The feature exposes an internal interface, for example ConfigurationProvider, through which the other components read the settings in effect: one getter per key of the settings table under Storage, typed like its values (for example `Boolean getNetworkingEnabled()` for "networking", `Integer getRequestQueueSize()` for "rqs", `Double getBOMRQPercentage()` for "bom_rqp"). The filters are read as one FilterList per category (eb/ew, upb/upw, sb/sw, esb/esw), and the content triggers as sets of keys, view names and user properties (jt, jte, jtv). Getters that only the feature itself uses may stay internal.

Listing Filters are key-value pairs that use either a blacklist or whitelist approach. Blacklist means the listed values are blocked, whitelist means only the listed values are allowed. An empty list is ignored, as if it were missing. If a category has both a non-empty blacklist and a non-empty whitelist, the blacklist applies.

The filters apply only to the app's own data: custom events, their segmentation, and custom user properties. The SDK's internal events (event keys starting with "[CLY]_") and the named user properties (such as name, email or picture) are never filtered. Names are matched exactly, including their case.

The FilterList structure contains:

```text
FilterList {
  filterList: the set/map of filter values
  isWhitelist: boolean - false for blacklist, true for whitelist
}
```

Event Segmentation Filters (esb/esw) are structured as a JSON object where each key is an event name and each value is a JSON array of segmentation keys to filter for that specific event.

Content Triggers (jt) are not one of the settings: they come next to "c" in the answer when the SDK asks for them (see Networking and Params). "jt" is a JSON object that the server fills from the app's journeys and campaigns: "e", a JSON array of keys, "v", a JSON array of view names, and "p", a JSON array of user properties; each array can be absent, and an absent array is an empty one. While the app wants the content zone, when the SDK records something listed, it sends the queued requests right away and then sends a content request (/o/sdk/content), up to 3 content requests in total, 1 second apart. The same trigger does this again only after a gap: 60 seconds for any view, any user property and any error, 10 seconds for anything listed by name. The keys, the rules and the opt-out disableAutoContentTriggers are described in [Content Triggers](../sdk-development-guide.md#content-triggers) under Content Zone.

Journey Trigger Events (jte) is a JSON array of event keys set by hand. Only custom events are affected by this. When one of these events is recorded, the SDK does the same as for content triggers. Journey Trigger Views (jtv) is a JSON array of view names; when the SDK records a view event ("[CLY]_view", when the view starts or when it ends) whose whole name is in the list, it does the same. These two settings are deprecated: the SDK follows them only while it has no content triggers ("jt"), that is with an older server or with disableAutoContentTriggers, and ignores them once an answer has "jt", even an empty one.

Filter Application Logic:

```text
Event filter (eb/ew):
- Applied before recording any custom event. If the event name is filtered out, the event is dropped entirely.
- Whitelist: event is allowed only if its name is in the list
- Blacklist: event is blocked if its name is in the list
- Empty filter list = no filtering (everything allowed)

User property filter (upb/upw):
- Applied before recording any custom user property, including property modifiers. If the property key is filtered out, it is not sent.
- Same whitelist/blacklist logic as event filter

Segmentation filter (sb/sw):
- Applied to the segmentation of every custom event before recording. Filtered keys are removed from segmentation.
- Whitelist: only keys in the list are kept
- Blacklist: keys in the list are removed
- Empty filter list = no filtering

Event segmentation filter (esb/esw):
- Applied per-event. Each event name maps to a set of segmentation keys to filter.
- If no rule exists for a specific event name, all segmentation is allowed for that event.
- Same whitelist/blacklist logic as segmentation filter
```

#### Networking and Params

Behavior settings fetch request has these parameters of its own:

```text
method: this is always "sc"
gzip: "1", only while request compression is on
jt: "1", unless disableAutoContentTriggers is set
```

method parameter is always sent with behavior settings fetch request. With request compression on, the request also carries `gzip=1`, which asks the server to say in the answer whether it reads compressed request bodies (see [Request Compression](../sdk-development-guide.md#request-compression)); the server adds the `gzip` key only when asked, because older SDKs may reject an answer with an extra top-level key. Unless disableAutoContentTriggers is set, the request also carries `jt=1`, which asks the server for the content triggers (see [Content Triggers](../sdk-development-guide.md#content-triggers)); the server adds the `jt` key only when asked, for the same reason. The request also carries the common parameters, such as app_key, device_id, sdk_name and sdk_version (see SDK Storage and Requests), and the checksum when a salt is set (see Security and Privacy).

Behavior settings fetch request is sent to the "/o/sdk" endpoint.

Behavior settings fetch requests are directly sent to the server, they will not be added to the request queue, and the backoff mechanism doesn't hold them back.

```text
# Common way to send
curl --request POST \
  --url 'https://YOUR_SERVER/o/sdk' \
  --data 'method=sc'
```

Response would look like this:

```text
{
  "v": 2,
  "t": 1742459739383,
  "c": {
    "tracking": false,
    "networking": false,
    // ...
  }
}
```

Which are:

v - schema version
t - timestamp of the answer
c - config object (key value pairs)

A valid answer is a JSON object with a numeric `v`, a numeric `t` and an object `c`, which may be empty. The SDK doesn't depend on the value of `v`.

The answer can carry other top-level keys that belong to other features, for example `lg` (see [Log Gathering](../sdk-development-guide.md#log-gathering)), `ct` (see [Connection Test](../sdk-development-guide.md#connection-test)) or `gzip` (see [Request Compression](../sdk-development-guide.md#request-compression)). Such keys are meant for the current user only: they are read from a live answer and never stored. An SDK that doesn't support them ignores them, and it never rejects an answer because of an extra top-level key. The content triggers (`jt`, see [Content Triggers](../sdk-development-guide.md#content-triggers)) are the exception: they are the same for every user of the app, so they are stored with the answer, like `c`.

#### Storage

The newly fetched answer replaces the stored one as long as it is valid. Values are stored in their original format, as received in the answer. The stored answer belongs to the SDK instance, like the rest of its storage.

Here is the full list of settings, with their defaults and valid values:

| **Feature Name** | **Key** | **Default Val** | **Valid Values** |
|---|---|---|---|
| Allow all tracking | tracking | TRUE | true or false |
| Allow sending requests | networking | TRUE | true or false |
| Request queue size | rqs | 1000 requests | whole number, at least 1 |
| Event queue size (or batch) | eqs | 100 events | whole number, at least 1 |
| Session update interval | sui | 60 seconds | whole number, at least 1 |
| Allow session tracking | st | TRUE | true or false |
| Automatic session tracking | ast | TRUE | true or false |
| Allow crash tracking | crt | TRUE | true or false |
| Automatic crash reporting | acr | FALSE | true or false |
| Allow location tracking | lt | TRUE | true or false |
| Allow view tracking | vt | TRUE | true or false |
| Automatic view tracking | avt | FALSE | true or false |
| Key length limit | lkl | 128 chars | whole number, at least 1 |
| Value size limit | lvs | 256 chars | whole number, at least 1 |
| Segmentation values count limit | lsv | 100 key/values | whole number, at least 1 |
| Breadcrumb count limit | lbc | 100 breadcrumbs | whole number, at least 1 |
| Stack trace line count limit | ltlpt | 30 lines | whole number, at least 1 |
| Stack trace line length limit | ltl | 200 chars | whole number, at least 1 |
| Allow custom event tracking | cet | TRUE | true or false |
| Enter Content Zone after init | ecz | FALSE | true or false |
| Content Zone request interval | czi | 30 seconds | whole number, at least 15 |
| Consent required | cr | FALSE | true or false |
| Server config update interval | scui | 4 hours | whole number, at least 1 |
| Allow Refresh Content Zone | rcz | TRUE | true or false |
| Drop old request time | dort | 0 (disabled) | whole number of hours, 0 or more |
| Backoff mechanism enabled | bom | TRUE | true or false |
| Backoff mechanism accepted timeout | bom_at | 10 seconds | whole number, at least 1 |
| Backoff mechanism request queue % | bom_rqp | 0.5 | above 0 and at most 1 |
| Backoff mechanism request age | bom_ra | 24 hours | whole number, at least 1 |
| Backoff mechanism duration | bom_d | 60 seconds | whole number, at least 1 |
| User property cache limit | upcl | 100 | whole number, at least 1 |
| Event blacklist | eb | [] (empty) | JSON array of event names |
| Event whitelist | ew | [] (empty) | JSON array of event names |
| User property blacklist | upb | [] (empty) | JSON array of property keys |
| User property whitelist | upw | [] (empty) | JSON array of property keys |
| Segmentation blacklist | sb | [] (empty) | JSON array of segmentation keys |
| Segmentation whitelist | sw | [] (empty) | JSON array of segmentation keys |
| Event segmentation blacklist | esb | {} (empty) | JSON object: event name to JSON array of segmentation keys |
| Event segmentation whitelist | esw | {} (empty) | JSON object: event name to JSON array of segmentation keys |
| Journey trigger events (deprecated) | jte | [] (empty) | JSON array of event names |
| Journey trigger views (deprecated) | jtv | [] (empty) | JSON array of view names |

The defaults of `ast`, `avt` and `acr` are the SDK's own defaults: automatic sessions on, automatic views and automatic crash reporting off. When the developer configured them differently, the developer's config applies until the server sends the key.

#### Consent

This feature does not need any consent. The SDK fetches and applies the settings even while consent is required and none is given.

### Health Checks

The SDK Health Monitoring feature automatically tracks internal SDK health indicators and reports them to the server once per SDK initialization (in browser SDKs, once per visit). This gives server-side visibility into whether the SDK is operating correctly: whether requests are succeeding, whether the backoff mechanism is being triggered excessively, whether any internal warnings or errors have occurred since the last successful report, how the app and the SDK call the SDK's features (method usage), and which known problems occurred (log codes).

The health check tracking, serialization, deserialization, and request logic should be contained within an independent, self-contained module that can be easily tested in isolation.

#### Exposed Methods

**Config Methods**

```text
CountlyConfig.disableHealthCheck()
```

There are no instance methods for this feature. Health monitoring is fully automatic and does not expose any runtime API to the developer.

#### Implementation Details

For config method **disableHealthCheck**

```text
CountlyConfig.disableHealthCheck()
```

**Logic:** Disables the SDK health check feature entirely.

- No health check request will be sent during SDK initialization.
- The internal health counter object is still created and counters still accumulate, but no report is sent to the server.
- This is a permanent setting for the lifetime of the SDK instance.

For internal behavior **sendHealthCheck**

Triggered automatically after SDK init completes (initFinished lifecycle hook). Browser SDKs send it once per visit instead, see General Information.

**Logic:** Sends a single immediate (out-of-queue) health check request to the /i endpoint.

- Aborted if health check is disabled via config.
- Aborted if offline mode is active. It is then sent when the SDK leaves offline mode.
- Aborted if networking is disabled by the SDK Behavior Settings. The counters wait for the next SDK initialization.
- Aborted if a health check has already been sent in this SDK lifecycle.
- Marks the health check as sent (one-shot flag).
- Prepares device metrics containing only the app version (with metric override support), only while the "metrics" consent allows it (see Device Metrics).
- Prepares the request data: the base request parameters (see Making Requests) and the metrics.
- Takes a snapshot of the health counters and keeps it until the request completes.
- Appends the serialized snapshot as the &hc param.
- Creates a connection processor and reads the current networking-enabled state.
- Sends the request via the immediate request mechanism (not the request queue).
- On a successful answer, by the same rule as for queued requests (a 2xx status and a JSON object with a "result" key):

  - The reported amounts are taken away from the counters (clearSentValues(snapshot)). What was counted while the request was on the way stays for the next health check.
- On a network failure, no answer, a status outside 2xx, or an answer without "result". A 400 "App does not exist", the answer to a wrong app key or salt, is a failure too, so the counters that show the problem are kept:

  - Counters are retained in memory and storage.
  - They will be re-sent on the next SDK initialization.

For internal behavior **counter accumulation**

The health check module should expose the following methods for tracking. These are called by other SDK modules during normal operation:

`logWarning()`

- Increments the warning log counter ("wl") by 1.
- Called whenever the SDK emits an internal warning-level log entry, whether or not logging is enabled. Entries logged before the module exists are counted once it does.

`logError()`

- Increments the error log counter ("el") by 1.
- Called whenever the SDK emits an internal error-level log entry, whether or not logging is enabled. Entries logged before the module exists are counted once it does.

`logFailedNetworkRequest(statusCode: integer, errorResponse: string)`

- Called when the server answers a request from the request queue with a failure. A request that fails without an answer, such as without a connection, changes nothing.
- Records the HTTP status code of a failed request ("sc").

  - Status code must be > 0 and < 1000.
- Records the error response body ("em") as plain text, truncated to 1000 characters if longer.
- Only the most recent failed request is stored; previous values are overwritten.

`logBackoffRequest()`

- Increments the backoff counter ("bom") by 1: one more pause.
- Increments a temporary consecutive backoff run counter by 1, then raises "cbom" to the run counter when the run counter is higher. "cbom" is therefore always up to date, and nothing else has to end a run to update it.
- Records log code w320, and also w321 when the run counter was above 0 before this backoff.
- The run counter is kept in memory only, like the backoff pause: a restart ends the run.
- Called when a request is backed off, excluding immediate requests.

`logConsecutiveBackoffRequest()`

- Resets the temporary consecutive backoff run counter to 0, which ends the run.
- Called when a request completes without backing off. Excludes immediate requests.
- Only a request answered in time ends a run; saving the state does not (see saveState).

`recordUsage(area: string, method: string)`

- Adds 1 to the method usage count ("fu") of the method in its feature area.
- Ignored when the area or the method is empty, and while crash handling stops recording (see crash handling).
- A count stops growing at 65535 until it is reported.
- Called at the public entry point of every method listed under method usage.
- Ignored while consent is required and the feature of the area has no consent, see Consent.

`recordLogCode(code: string, area?: string)`

- Adds 1 to the count of the log code ("lc").
- Ignored when the code is empty, and while crash handling stops recording.
- A code that a public method of a feature area records passes that area, and is then ignored while the area's feature has no consent, like recordUsage.
- A count stops growing at 65535 until it is reported.
- Called next to the log line of the condition, see log codes.

For internal behavior **method usage**

What the app and the SDK call, per feature area. Counted at the public entry point of the method, before server configuration or any other check that may end up ignoring the call, but only while the feature of the area has consent.

**Keys:** `"fu": { "<area>": { "<method>[:a][:d]": <count> } }`

- Area and method names use letters, digits and "_", 1 to 40 characters. The server drops any other key.
- ":a" marks a call the SDK made by itself, for example for automatic session or view tracking. A call the app made carries no modifier.
- ":d" marks a call of a deprecated method. The method part is then the deprecated method's own name, for example "views" / "recordView:d", so the dashboard can name the call to replace.
- When both apply, they are written in this order: ":a:d".

**Areas and methods**

| Area | Method | What is counted |
|---|---|---|
| sessions | begin, update, end | the manual session calls of the app |
| sessions | begin:a, update:a, end:a | the sessions the SDK begins, updates and ends by itself: automatic session tracking, the update timer of the hybrid mode, SDK behavior settings turning automatic sessions on or off |
| events | record | every recordEvent call of the app, once, whichever convenience form it uses. Not counted for the events the SDK records itself (reserved events, content events) and not for the event an ended timed event records |
| events | start, end, cancel | startEvent, endEvent, cancelEvent |
| views | start | startView |
| views | startAuto | startAutoStoppedView |
| views | stop | stopViewWithName, stopViewWithID |
| views | stopAll | stopAllViews |
| views | pause, resume | pauseViewWithID, resumeViewWithID |
| views | start:a | a view automatic view tracking starts |
| crashes | record | every manual exception or error record call |
| crashes | log | a breadcrumb the app records |
| crashes | clear | clearing the breadcrumbs |
| crashes | record:a | an automatically detected crash the SDK reports, see crash handling |

**Rules**

- Only the methods listed here are counted, under the names used here in every SDK. A new area or method is added to this list before an SDK sends it.
- The server pairs the calls that open something with the calls that close it: events start with end and cancel, views start with stop and stopAll, sessions begin with end. Count every closing call the SDK offers, otherwise the dashboard reports work that was started and never ended.
- Count a call once, where the app or the SDK enters the feature. A public method that calls another public method internally counts only the one that was called.

For internal behavior **log codes**

Known problems, counted where the SDK detects them, next to the log line that reports them.

**Keys:** `"lc": { "<code>": <count> }`

- A code is a level letter ("e" error, "w" warning) and three digits, for example "w740". The letter is the level of the log line the condition writes (see Log Levels). The number means the same condition in every SDK. The hundreds group the topic: 1xx init and configuration, 2xx data limits, 3xx network and requests, 4xx consent, 5xx storage, 6xx device ID, 7xx feature misuse, 9xx internal.
- Only a condition that writes a warning or an error, and that a running SDK can report, has a code. Two kinds have none: conditions that stop the SDK from starting, such as a missing or invalid server URL or app key at init, because an SDK that did not start sends no health check; and failed requests, which the health check reports in "sc" and "em".
- Record a code once per occurrence. A drop of several requests or events at once counts each of them.
- Record only the codes listed below. A new condition gets a new number here first. A number is never reused for another condition once a released SDK has sent it.
- A code can carry a detail suffix that names where it fired: "-", an area letter and the two digit position of the method in the area's list, for example "w202-v01" for a value truncated in startView. The lists only ever grow at the end:

  - "s" sessions: 01 begin, 02 update, 03 end
  - "e" events: 01 record, 02 start, 03 end, 04 cancel
  - "v" views: 01 start, 02 startAuto, 03 stop, 04 stopAll, 05 pause, 06 resume
  - "c" crashes: 01 record, 02 log, 03 clear

**Codes**

| Code | Record when |
|---|---|
| w101 | a public method is called before the SDK is initialized, and the call is ignored (browser SDKs queue such calls instead, so they record nothing) |
| e102 | changeServerUrl gets a missing or invalid URL, and the change is ignored. With certificate pinning configured, an "http" URL is invalid too |
| e103 | changeAppKey gets a missing or invalid app key, and the change is ignored |
| w110 | init is called again after the SDK was started, and the call is ignored |
| w120 | a deprecated config option or method is used |
| w121 | a config option or a server setting has an invalid value, which is ignored |
| e130 | push is enabled, but none of the push services the platform supports (for example FCM or HMS) is in the app, so push does not start |
| w201 | a key is longer than the key length limit and is cut |
| w202 | a value is longer than its length limit and is cut |
| w203 | a map has more entries than its limit, and the extra entries are dropped |
| w205 | an error text or a stack trace is longer than its limit and is cut |
| w206 | a segmentation value has an unsupported type and is removed |
| w310 | the request queue is full, and the oldest requests are dropped |
| w320 | a backoff starts, because the server answered slowly |
| w321 | a backoff starts while a run of backoffs is going on, with no request answered in time since the previous one. Counted in addition to w320 |
| w330 | a request is dropped because it is older than the drop age |
| w402 | a consent call names no feature, or a feature the SDK does not know, and the call or that name is ignored |
| e501 | storage is unavailable, or a write fails |
| w502 | a storage fallback is used, for example cookies in a browser |
| e503 | stored data can not be read and is reset, for example a stored health check state that is not valid JSON |
| w504 | a crash report file can not be read, written or deleted |
| w505 | the SDK Behavior Settings turn tracking off, so a call that would record data is ignored |
| w601 | a device ID call gets a missing or invalid ID, and the call is ignored |
| w700 | a call is ignored, or a value in it is not used, because a value is missing or invalid, in a case without a code of its own |
| w701 | an event is recorded with a missing or empty key |
| w710 | a view is started with a missing or empty name |
| w720 | endEvent is called for a key that is not running |
| w721 | cancelEvent is called for a key that is not running |
| w722 | startEvent is called for a key that is already running |
| w730 | a view that does not exist is stopped, paused, resumed or segmented, for example with a view ID from before a device ID change |
| w731 | a paused view is paused again, or a view that is not paused is resumed |
| w740 | a manual session or view call is ignored because the SDK tracks it automatically, for example updateSession in hybrid mode |
| w750 | an event's count is below 1, its duration is negative, or its timestamp is 0 or less, so that value is ignored and its default is used |
| w760 | a manual session call is out of order and ignored: beginSession while a session is running, or updateSession or endSession without one |
| e901 | an unexpected internal error is caught in a public method |

For internal behavior **crash handling**

Reporting an automatically detected crash can run inside a signal handler, where queuing work, taking locks or allocating memory can deadlock the dying app.

**Logic**

- As soon as the crash handler starts reporting an automatically detected crash, recordUsage and recordLogCode do nothing, so the code the crash report runs (truncating its segmentation, queuing the report) never calls into the health check module. Lift this when crash reporting is started again and on halt, since an app can survive a reported crash through a handler of its own.
- The crash itself is counted without the health check module: as a plain number kept with the data the crash report persists anyway (the request queue on iOS), written by the save the crash report makes. On the next start the health check module adds that number to "crashes" / "record:a" and sets it back to 0, see initialization.
- A crash report a separate crash library captured and the SDK processes on the next start (for example PLCrashReporter) is counted with recordUsage("crashes", "record:a") when it is sent.

For internal behavior **saveState / clearSentValues / clearAndSave**

`saveState()`

- Leaves the current backoff run going: "cbom" already holds the longest run (see logBackoffRequest), so a save at any moment, on the update timer too, can not shorten it.
- Serializes all current counter values to a JSON object, the method usage ("MU") and log code ("LC") counts included.
- Persists the JSON string to the platform key-value store.
- Called on platform-specific app lifecycle events (e.g. activity stop, update timer, session end) to survive process death.

`clearSentValues(snapshot)`

- Called after a successful health check server acknowledgement, with the snapshot the request was built from.
- Takes the reported amount away from "el", "wl", "bom", every method usage count and every log code count. A count that reaches 0 is removed.
- Sets "sc" and "em" back to -1 and "" only while they still hold the reported values, so a request that failed after the snapshot is kept.
- Sets "cbom" back to 0 only while it still holds the reported value.
- Persists the remaining counters.

`clearAndSave()`

- Resets all in-memory counter values to their defaults:

  - countLogWarning = 0
  - countLogError = 0
  - statusCode = -1
  - errorMessage = ""
  - countBackoffRequest = 0
  - consecutiveBackoffRequest = 0
  - consecutiveBackoffRequestCounter = 0
  - method usage and log code counts emptied
- Clears the persisted storage entry (sets it to an empty string).
- Called when the stored state is malformed, see initialization.

For internal behavior **initialization and state recovery**

On construction, the health counter reads the persisted state from storage.

**Logic**

- Reads the stored JSON string from the platform key-value store.
- If the string is null or empty, counters start at zero defaults.
- If the string is valid JSON, each counter is restored from the stored values using safe fallback defaults (0 for numbers, -1 for status code, "" for error message). The stored method usage and log code counts are added to what was counted before the stored state could be read. An entry of the wrong type is skipped.
- Adds the automatically detected crashes the previous run counted (see crash handling) to "crashes" / "record:a" and sets that number back to 0.
- If the stored string is malformed (JSON parse failure), counters are reset to zero defaults and the stored state is cleared via clearAndSave().

#### General Information

Health monitoring is on by default, and the developer can turn the request off with `disableHealthCheck()`. sendHealthCheck above describes when the request is sent and when it is skipped: once per SDK initialization, right after init, as an immediate request.

**Browser SDKs:** the SDK starts again on every page load, so a browser SDK sends the health check once per visit instead: when it begins a new session. When the SDK doesn't track sessions, the health check is sent once per page load.

The tracking switch of the SDK Behavior Settings doesn't stop the health check, because it is a diagnostic, not tracking. Only the networking switch stops it.

The feature tracks the following indicators since the last successful health check submission:

- Number of SDK-internal warning log entries
- Number of SDK-internal error log entries
- HTTP status code of the last failed network request
- Error message body of the last failed network request (capped at 1000 characters)
- Number of backoffs: how many times the SDK paused sending because the server answered slowly
- Longest run of backoffs in a row: the most backoffs that followed each other with no request in between that was answered in time
- How often each method of the session, event, view and crash features was called, by the app or by the SDK itself (method usage)
- How often each known problem occurred, as a log code shared by every SDK (log codes)

The health check module must not log at warning or error level, and neither may anything it calls: warning and error logs are counted by the module itself through `logWarning()` and `logError()`, so such a log would count itself, or enter the module again while it is being created.

#### Consent

The SDK Health Monitoring feature does not require a consent of its own. It is an internal SDK diagnostic mechanism and does not track personally identifiable information, and the health check is sent whatever the consent state. Method usage and log codes are counts of SDK calls and conditions only: they never carry event keys, view names, segmentation, values or any other data the app passes.

Knowing which methods an app calls is still tracking information, so method usage follows the consent of each feature. While consent is required, a call of a feature whose consent is not given is not counted, and neither is a log code that the call records. Each area follows the consent of the same name: `sessions`, `events`, `views` and `crashes`. Counting of an area starts when its consent is given and stops when it is withdrawn; what was counted before a withdrawal is still reported. Without required consent, every call is counted.

#### Networking and Params

The health check is an immediate request to the `/i` endpoint. Besides the base request parameters, it carries the `&metrics` param with only the app version (the overridden value when the developer set one, and only with the "metrics" consent, see Device Metrics), and the `&hc` param with the serialized health counters.

```text
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'metrics={"_app_version":"1.0.0"}' \
  --data 'hc={"el":5,"wl":12,"sc":503,"em":"Service Unavailable","bom":3,"cbom":2,"fu":{"sessions":{"begin:a":1,"update:a":4},"views":{"start":4,"stop":4}},"lc":{"w740":2}}'
```

The `&hc` param is a URL-encoded JSON object containing the health counters:

```text
&hc={
  "el":   <number>,   // error log count since last successful health check
  "wl":   <number>,   // warning log count since last successful health check
  "sc":   <number>,   // HTTP status code of last failed network request (-1 if none)
  "em":   <string>,   // error message of last failed network request, as plain text ("" if none)
  "bom":  <number>,   // number of backoffs (pauses) since last successful health check
  "cbom": <number>,   // maximum consecutive backoff request count observed
  "fu":   <object>,   // method usage { "<area>": { "<method>": <number> } }, {} if none
  "lc":   <object>    // log codes { "<code>": <number> }, {} if none
}
```

`fu` and `lc` are sent with every health check of an SDK version that supports them, as `{}` when nothing was counted. Their presence tells the server that the SDK reports them, so an empty list can be shown as nothing to address instead of not reported.

What the server does: it keeps the latest health check on the user's profile and uses the health checks for the health view of the SDK Manager. Like any request, a health check also updates the user's last activity time and app version on the server.

#### Storage

Health check counters are persisted to the platform's key-value store under the key `HEALTH_CHECK`. The stored value is a JSON string containing the current counter snapshot.

The persisted JSON schema is:

```text
{
  "LErr":   <number>,   // error log count
  "LWar":   <number>,   // warning log count
  "RStatC": <number>,   // HTTP status code of last failed request (-1 default)
  "REMsg":  <string>,   // error message of last failed request ("" default)
  "BReq":   <number>,   // number of backoffs (pauses)
  "CBReq":  <number>,   // maximum consecutive backoff count
  "MU":     <object>,   // method usage counts, same shape as "fu"
  "LC":     <object>    // log code counts, same shape as "lc"
}
```

The state is not written after every change, only on app lifecycle events: the update timer, the end of a session, and any platform signal that the app is about to be closed or killed (for example activity stop on Android). It is reduced by what a successful health check reported. If the stored state is missing or empty on SDK startup, counters start at zero defaults. If the stored state is malformed (JSON parse failure), counters are reset to zero defaults and the stored state is cleared. The count of automatically detected crashes is not part of this state: it is written with the data the crash report persists, see crash handling.

### Connection Test

A connection test lets a Countly operator check which parts of the Countly server one user's device can reach. Firewalls, proxies, content blockers and CDN rules sometimes block single paths, so that sessions arrive while feedback widgets or content never load. The operator arms the test for a user in the dashboard; the SDK on that user's device runs it once and reports what it found. Like the health check, it is a diagnostic: it needs no consent, and its probes carry no app data.

#### Arming

- The operator arms a test for one user. The server keeps it armed for 1 hour, and while it is armed, it adds the top-level key `ct` to that user's SDK Behavior Settings answers, next to "c", "v" and "t".
- The SDK reads "ct" only from a live answer and never stores it (see [SDK Behavior Settings](../sdk-development-guide.md#sdk-behavior-settings)). A value of 1, or true, arms the test; 0, false, an empty value or a missing key don't.
- Each delivery runs the test at most once. While a test is running, another delivery is ignored.

#### When the Test Runs

- Right after the behavior settings answer that delivered "ct", on a background thread. It never blocks the app.
- Not while the server's settings turn networking or tracking off: the probes would go around the operator's own switch, and the report could not be queued.
- Not while the app is in the background, where network requests stall. The SDK waits until the app is in the foreground. If the app goes to the background during the test, the SDK drops the results and runs the test again once the app is back.
- For the user it was armed for: the report goes out under the device ID and type that the delivering fetch used. If that user was merged into another one since, the SDK drops the test, because under the merged ID the server rejects the report, and under the old ID it would create that user again.
- Not in offline mode, where no behavior settings are fetched, and not in backend mode.
- Halting the SDK drops a running test and its report.

#### Probes

The test checks a fixed list of rows, in this order. Each row stands for a feature and lists the paths that feature uses:

```text
Row               Paths                                                 2xx required
core              /o/ping                                               yes
core-write        /i                                                    no
sc                no probe: the behavior settings fetch that delivered "ct"
rc                /o/sdk with method=rc                                 no
ab                /o/sdk with method=ab_fetch_variants                  no
feedback          /o/sdk with method=feedback                           no
feedback-widget   /o/surveys/nps/widget, /o/surveys/survey/widget,      no
                  /o/feedback/widget
feedback-submit   /i/feedback/inputs                                    no
content           /o/sdk/content                                        no
feedback-page     /feedback/nps, /feedback/survey, /feedback/rating     no
feedback-assets   /surveys/images/ct-probe.png,                         yes
                  /star-rating/images/ct-probe.png
content-page      /_external/content/                                   no
```

How a probe is sent:

- **API rows** (core to content) are POST requests, like the SDK's own requests (see Using GET or POST). They carry no app data: only the method parameter where the row names one, and `ct=1`. Without an app key and device ID, the server answers without doing any work, and a 4xx answer shows that the request reached Countly.
- **Page and file rows** (feedback-page, feedback-assets, content-page) are GET requests, because they check what a web view loads, and a web view loads pages and files with GET.
- Every probe goes to the server URL in use, with the SDK's custom headers and its certificate or public key pinning, like the SDK's own requests. The SDK doesn't use a cache or cookies for probes and doesn't follow redirects.
- A probe waits at most 10 seconds. The whole test may take the number of probes times 10 seconds, plus 30 seconds. Rows that were not reached in that time are reported as not run.

How a probe is graded:

- No answer: not reached, with the reason "timeout" or "transport error".
- A 2xx status: reached.
- A 3xx status: not reached, with the reason "redirected". Redirects are not followed, so that a captive portal or a login page is not taken for the server.
- A 4xx status other than 403: reached, because Countly itself answered, except in rows that require a 2xx status.
- Any other status: not reached, with the reason "HTTP" and the status, for example "HTTP 403".

A row is reached only when all its paths are. It reports the status and reason of its first failing path (otherwise the status of its first path), the latency summed over its paths, and the number of paths when there is more than one. The "sc" row reports the fetch that delivered "ct": reached, status 200, and the fetch's full round trip as its latency.

**Browser SDKs:** the paths of the page and file rows send no CORS headers, so a browser can't read their answers. The SDK first tries a normal request, then an opaque one ("no-cors"). An opaque answer counts as reached, with the reason "opaque", to show that its status could not be read. Where the environment can't make these requests, the row is reported as skipped: `{"f": "content-page", "sk": "unsupported"}`.

#### Report

When the test is done, the SDK queues one request to `/i` with the base request parameters and the `ct_results` parameter. It goes through the request queue, so that it is not lost when the device goes offline.

```text
ct_results={
  "ts": 1762300000000,                       // when the report was made, in ms
  "sdk": {"name": "java-native-android", "version": "26.8.0"},
  "results": [
    {"f": "core", "ok": true, "st": 200, "ms": 84},
    {"f": "sc", "ok": true, "st": 200, "ms": 130},
    {"f": "feedback-widget", "ok": false, "st": 403, "ms": 210, "e": "HTTP 403", "n": 3},
    {"f": "content-page", "sk": "unsupported"}
  ]
}

f  - row name          ok - reached or not       st - HTTP status, 0 when none
ms - latency in ms     e  - reason, when there is one
n  - number of paths, when more than one         sk - why the row was skipped
```

- A report has at most 32 rows and 8 KB of text, and a reason has at most 256 characters.
- When the report is too long, the SDK first drops the reasons, except "opaque", which is not a detail but tells how certain the row is. Then it drops rows from the end.
- The server accepts the report while the user's test is armed and for 2 hours after it expired, stores it for the operator, and ends the test.

SDKs that wrap a native SDK leave the test to the native SDK.

### Changing the Server URL

This feature adds the ability to change the server URL after the SDK is initialised, for example when an app moves to another server.

The call should be named something similar to "changeServerUrl".

```text
CountlyInstance.changeServerUrl(serverUrl: String)
```

**Valid values**

- The same as the server URL in the config: a non-empty, valid absolute URL with an "http" or "https" scheme (see Initialization). Trailing "/" characters are removed.
- With certificate pinning configured, the URL must use "https".

**Logic**

- An invalid URL is ignored with an error log, and the current URL stays.
- A valid URL overwrites the current URL in memory. It is not stored: the next init uses the URL from the config again.

After the URL is changed, all previously saved events and requests should be sent to the new URL. The request queue keeps no URL of its own: each queued request goes to the server URL that is in use when it is sent. A request that is already on its way when the URL changes finishes at the old URL; if it fails, its retry goes to the new URL.

Everything else that talks to the server also uses the new URL from then on: immediate requests (remote config, feedback widget lists, content, the SDK Behavior Settings fetch and the health check) and the web views the SDK opens after the change (feedback widgets and content).

The other settings stay as they are: the app key, the salt and custom request headers. The new server must know the app key.

Right after a valid change, the SDK catches the new server up, because a different server knows nothing that was sent before:

- it sends the push token again, if it would send the token at all (see Push Notifications);
- it sends the current consent state, while consent is required (see User Consent);
- it fetches the SDK Behavior Settings from the new server; until the answer arrives, the stored settings stay in use;
- if the app downloads remote config automatically, it downloads remote config from the new server.

If the new URL points to the same server, for example under a new domain, this only repeats values the server already has. In offline mode, the fetches are skipped as usual, and the queued requests wait until offline mode ends.

### Changing the App Key

Some apps need to report to another Countly app while they run, for example a white-label app that learns at login which customer it belongs to. The SDK can offer a call for this, named something similar to "changeAppKey".

```text
CountlyInstance.changeAppKey(appKey: String)
```

**Valid values**

- The same as the app key in the config: non-empty, and not a placeholder such as "YOUR_APP_KEY" (see Initialization).

**Logic**

- An invalid app key is ignored with an error log, and the current key stays.
- A key that is the same as the current one is ignored.
- Before switching, the SDK closes what belongs to the old app: it stops the running views, moves pending events into a request, saves pending user profile changes and ends the running session. These requests carry the old app key.
- Then it switches: new requests, immediate requests and the web views the SDK opens after the change use the new key. The key is kept in memory only: the next init uses the key from the config again.
- After switching, it begins a session for the new app if one was running, and automatic view tracking starts a view for the current screen.
- The device ID, consent, the server URL, the salt, custom request headers and running timed events stay as they are.

Requests that are already in the queue keep the app key they were created with, so they still go to the old app (see Storage in SDK Storage and Requests). The app decides with the [queue operations](../sdk-development-guide.md#queue-operations) whether they go to the new app instead (replaceAllAppKeysInQueueWithCurrentAppKey) or are dropped (removeDifferentAppKeysFromQueue).

Right after a valid change, the SDK catches the new app up, as it does after a server URL change, because the new app knows nothing that was sent before:

- it sends the push token again, if it would send the token at all (see Push Notifications);
- it sends the current consent state, while consent is required (see User Consent);
- it fetches the new app's SDK Behavior Settings; until the answer arrives, the stored settings stay in use;
- it deletes the stored remote config values, which belong to the old app, or marks them as cached with value caching, and downloads the new app's values if the app downloads remote config automatically.

In offline mode, the fetches are skipped as usual, and the queued requests wait until offline mode ends.

### Queue Operations

The SDK should provide queue management methods for advanced use cases. They work on what the SDK has stored but not sent yet: the event queue (events not yet packed into a request) and the request queue.

```text
CountlyInstance.flushQueues()
```

**Logic:** Clears both the request queue and event queue. All pending data is discarded. Started timed events are not affected.

- Data that is not queued yet is not affected either: running views, pending user profile changes and the health check counters.
- A request that is already on its way is not stopped.

```text
CountlyInstance.attemptToSendStoredRequests()
```

**Logic:** Packs the events in the event queue into a request and starts sending the request queue right away, without waiting for the next timer tick.

- During a backoff pause, sending waits as usual (see Backoff Mechanism). In offline mode, nothing is sent.

```text
CountlyInstance.replaceAllAppKeysInQueueWithCurrentAppKey()
```

**Logic:** Replaces the app key in all queued requests with the current app key. Useful when the app key changes and old requests should be associated with the new app.

- The checksum is computed when a request is sent (see Security and Privacy), so the changed requests stay valid.

```text
CountlyInstance.removeDifferentAppKeysFromQueue()
```

**Logic:** Removes all queued requests whose app key differs from the current app key. Useful for cleaning up after an app key change.

An app key changes, for example, when a new version of the app is configured with another app key, or when the app calls changeAppKey (see [Changing the App Key](../sdk-development-guide.md#changing-the-app-key)): requests stored before the change still carry the old key. The app decides with these two methods whether that data goes to the new app or is dropped.

```text
CountlyInstance.addDirectRequest(requestParameters: Map<String, String>)
```

**Logic:** Adds a custom request directly to the queue using given key-value pairs. If consent is required and no consents are given, the call is ignored.

- The SDK adds its common parameters and "dr=1", which marks the request as a direct request.
- Keys the SDK sets itself are reserved and removed with a warning: app_key, device_id, t, timestamp, hour, dow, tz, sdk_name, sdk_version, av, old_device_id, rr, dr, checksum and checksum256. Otherwise the request would carry such a key twice.
- An empty map, or one that is empty after the reserved keys are removed, is ignored with a warning.
- The values are sent as given: the SDK's internal limits don't apply to them.
- While the tracking switch of the SDK Behavior Settings is off, the call is ignored, like any other recording.

A direct request always belongs to the current device and app. Sending data for other devices or apps is what Backend Mode is for.

### Offline Mode

Offline mode is described under Device ID Management, in [Offline Mode](../sdk-development-guide.md#offline-mode). The SDK records under a placeholder device ID and sends nothing until it leaves offline mode. It enters offline mode with `enableOfflineMode()`, and leaves it with `disableOfflineMode()`, `setID()` or one of the device ID change methods.

### Markdown Linting

To keep the Markdown files of every SDK (README, CHANGELOG and other documents) formatted the same way, SDK repositories check them with "markdownlint". Every SDK repository has the same ".markdownlint.json" at its root.

#### Installation

You can add the markdownlint command line tool to your project with npm:

`npm install markdownlint-cli --save-dev`

The package named "markdownlint" alone is the library behind the tool. It has no command, so the script under Usage doesn't run with it.

Another way is the markdownlint extension for Visual Studio Code, which reads the same config file.

#### Rules

Markdownlint has multiple rules that can be turned on, off or configured in a file called ".markdownlint.json". This file must be created at the root of the project with the following content. The comments only explain the rules: remove them in the real file, or name the file ".markdownlint.jsonc".

```text
{
    "MD001": true, /*Heading levels should increase one at a time*/
    "MD003": true, /*Use only one heading style in a document*/
    "MD004": true, /*Only one unordered list style should be used*/
    "MD005": true, /*List items should have same indentation at same level*/
    "MD007": { "indent": 2 }, /*Indent level as space*/
    "MD009": false, /*No white space at the end*/
    "MD010": false, /*No hard tab indentation*/
    "MD011": true, /*link syntax should not be reversed like (a)[a.com]*/
    "MD012": { "maximum": 1 }, /*No more than 1 blank line*/
    "MD013": { "line_length": 300 }, /*Max line length*/
    "MD014": false, /*Dollar sign should not be used consecutively for shell commands*/
    "MD018": true, /*There should be a space after heading hash*/
    "MD019": true, /*There should not be multiple spaces after heading hash*/
    "MD020": true, /*Closed atx style heading should have 1 space inside hashes*/
    "MD021": true, /*Closed atx style heading should not have multiple spaces inside hashes*/
    "MD022": false, /*Before and after a heading should be a blank line*/
    "MD023": true, /*Heading should not be indented*/
    "MD024": true, /*No duplicate sibling headings*/
    "MD025": true, /*Only one h1*/
    "MD026": true, /*No punctuation at the end of a heading except '?'*/
    "MD027": true, /*No more than 1 space after blockquote symbol*/
    "MD028": true, /*No separation of blockquotes with a blank line*/
    "MD029": true, /*Ordered list numbers should count up from 0 or 1, or all be 1*/
    "MD030": true, /*Only one space between the list marker and text*/
    "MD031": true, /*Before and after a fenced code block should be a blank line*/
    "MD032": false, /*Before and after a list should be a blank line*/
    "MD033": false, /*No raw HTML*/
    "MD034": false, /*URL should be surrounded with brackets*/
    "MD035": true, /*No inconsistent horizontal rules; ---, *** */
    "MD036": true, /*No emphasis instead of heading*/
    "MD037": true, /*No space between emphasis marker and the text*/
    "MD038": true, /*No space between backtick and text*/
    "MD039": true, /*No space inside link text*/
    "MD040": true, /*Fenced code blocks should have a language declared*/
    "MD041": false, /*First line in a file should be h1*/
    "MD042": true, /*No empty links*/
    "MD043": false, /*Declare a heading structure*/
    "MD044": true, /*Proper names should have the correct capitalization*/
    "MD045": true, /*Images should have alt text*/
    "MD046": true, /*Use indent or code fence alone*/
    "MD047": true, /*Files should end with a single newline character*/
    "MD048": true, /*Code fence style should be uniform*/
    "MD049": true, /*Emphasis style should be consistent*/
    "MD050": true, /*Strong style should be consistent*/
    "MD051": true, /*Link fragments should correspond to a heading*/
    "MD052": true, /*Reference links and images should use a label that is defined*/
    "MD053": true /*Link and image reference definitions should be needed*/
}
```

MD002 and MD006, which older versions of this config listed, no longer exist in markdownlint: MD041 (first line should be a top-level heading) and MD007 (list indentation) replaced them, and the tool ignores the old names.

To exclude certain files from being analyzed, you can create a ".markdownlintignore" at the project root. It uses the same patterns as ".gitignore", and lines starting with "#" are comments:

```text
# exclude the node_modules folder
/node_modules/
```

#### Usage

Then you can add the following text to your npm scripts in your package.json file:

`"lintMD": "markdownlint **/*.md --fix"`

This way you can use the markdown linter with the following code at your project root:

`npm run lintMD`

The "--fix" option corrects what it can by itself and lists the rest.

Instead, if you have only installed the VS Code extension, you can right click on your markdown file and press 'Format Document'. Or, if you want to automatically format when saving or pasting into a Markdown document, configure Visual Studio Code's editor.formatOnSave or editor.formatOnPaste settings like so:

`"[markdown]": { "editor.formatOnSave": true, "editor.formatOnPaste": true },`

### Backend Mode

Backend mode is a special SDK operating mode designed for server-to-server (backend) usage. It allows a single SDK instance to record data on behalf of multiple applications and multiple devices simultaneously. It is meant for server-side tracking: a backend service records analytics on behalf of its users, where no real device context exists. SDKs that run on servers offer it; app and browser SDKs don't.

Backend mode is not a tool for importing historical data from another system. Data import is a different use case with its own requirements, such as sending large batches, and is not covered here.

When backend mode is enabled, the SDK disables most client-oriented features (automatic session tracking, location, consent management, device ID changes, view recording, crash breadcrumbs, etc.) and instead exposes a dedicated interface where every call requires an explicit `device_id` and optionally a separate `app_key`.

> [!WARNING]
> Backend mode and normal (client) mode are mutually exclusive. When backend mode is enabled, all standard SDK calls (events, sessions, views, crashes, location, consent, device ID changes) become no-ops and return immediately. Only the methods exposed through the Backend Mode interface are functional.

The backend mode interface can be extended with additional functions as needed. If a use case requires recording data that is not covered by the current set of methods (e.g. feedback, remote config, or custom endpoints), new methods can be added following the same pattern: accept an explicit `device_id`, optional `app_key` and `timestamp`, build the appropriate request, and add it to the request queue or event pool.

#### Exposed Methods

**Config Methods**

```text
CountlyConfig.enableBackendMode()
CountlyConfig.setMaxRequestQueueSize(maxSize: int)
CountlyConfig.setEventQueueSizeToSend(threshold: int)
CountlyConfig.setBackendModeAppEQSizeToSend(appEQSize: int)
CountlyConfig.setBackendModeServerEQSizeToSend(serverEQSize: int)
```

**Instance Methods (accessed via BackendMode interface)**

```text
BackendMode.RecordEvent(deviceId: String, eventKey: String, segmentations: Map, count: int, sum: double, duration: long, appKey: String, timestamp: long)
BackendMode.RecordUserProperties(deviceId: String, userProperties: Map<String, Object>, appKey: String, timestamp: long)
BackendMode.RecordException(deviceId: String, error: String, stackTrace: String, breadcrumbs: List<String>, customInfo: Map<String, Object>, metrics: Map<String, String>, unhandled: boolean, appKey: String, timestamp: long)
BackendMode.BeginSession(deviceId: String, appKey: String, metrics: Map<String, String>, location: Map<String, String>, timestamp: long)
BackendMode.UpdateSession(deviceId: String, duration: int, appKey: String, timestamp: long)
BackendMode.EndSession(deviceId: String, duration: int, appKey: String, timestamp: long)
BackendMode.StartView(deviceId: String, name: String, segmentations: Map, segment: String, appKey: String, firstView: boolean, timestamp: long)
BackendMode.StopView(deviceId: String, name: String, duration: long, segmentations: Map, segment: String, appKey: String, timestamp: long)
BackendMode.ChangeDeviceIdWithMerge(newDeviceId: String, oldDeviceId: String, appKey: String, timestamp: long)
BackendMode.RecordDirectRequest(deviceId: String, parameters: Map<String, String>, appKey: String, timestamp: long)
```

Every BackendMode method takes the device ID it records for (deviceId, or newDeviceId and oldDeviceId for a merge), which is required and must be a non-empty string. appKey is optional and defaults to the app key given at init; timestamp is optional and defaults to the current time, in milliseconds since the epoch. A call without a required value is ignored with a warning.

#### Implementation Details

For config method **enableBackendMode**

```text
CountlyConfig.enableBackendMode()
```

**Logic:** Enables backend mode for the SDK instance.

- When enabled, the SDK skips loading persisted events, sessions, exceptions, and user details from storage during initialization.
- A dedicated BackendMode module is created after init completes.
- The update timer is started (used to periodically flush the event pool).
- All standard client-side feature calls become no-ops.
- The SDK fetches no SDK Behavior Settings and sends no health check: backend mode can send for many app keys, while those features belong to one app.
- The internal limits apply to the recorded data as in normal mode (see SDK Internal Limits).

For config method **setMaxRequestQueueSize**

```text
CountlyConfig.setMaxRequestQueueSize(maxSize: int)
```

**Valid values:** maxSize must be a positive integer. Default is 1000.

**Logic:** Sets the maximum number of requests the request queue can hold. When the queue is full, the oldest request is dropped (FIFO eviction) to make room for the new one. This prevents unbounded memory growth in long-running backend processes.

For config method **setEventQueueSizeToSend**

```text
CountlyConfig.setEventQueueSizeToSend(threshold: int)
```

**Valid values:** threshold must be a positive integer. Default is 10.

**Logic:** Sets the per-device event queue threshold. When the number of events for a specific device ID reaches this threshold, the events are automatically flushed into a request and added to the request queue. Why it differs from normal mode (one queue, default 100): in backend mode the SDK keeps a separate event queue for every device and app key, and a request can only carry the events of one device. A backend records for many devices at once, so most devices have only a few events at a time; with a threshold of 100 they would wait in memory until the timer fires, and they are lost if the process ends (see Storage). A smaller threshold sends them sooner. The SDK Behavior Settings key "eqs" doesn't apply, because backend mode fetches no behavior settings.

For config method **setBackendModeAppEQSizeToSend**

```text
CountlyConfig.setBackendModeAppEQSizeToSend(appEQSize: int)
```

**Valid values:** appEQSize must be a positive integer. Default is 1000.

**Logic:** Sets the per-app-key event queue size limit. When the total number of events across all device IDs for a single app key reaches this limit, all events for that app key are flushed into requests.

For config method **setBackendModeServerEQSizeToSend**

```text
CountlyConfig.setBackendModeServerEQSizeToSend(serverEQSize: int)
```

**Valid values:** serverEQSize must be a positive integer. Default is 10000.

**Logic:** Sets the global (server-wide) event queue size limit. When the total number of events across all app keys and all device IDs reaches this limit, all events across every app key are flushed into requests.

For instance method **RecordEvent**

```text
BackendMode.RecordEvent(deviceId: String, eventKey: String, segmentations: Map, count: int, sum: double, duration: long, appKey: String, timestamp: long)
```

**Valid values**

- eventKey: required, must not be null or empty
- count: defaults to 1; values below 1 are ignored with a warning, and the default 1 is used (as in Events)
- sum: optional, defaults to null
- duration: optional, defaults to null
- segmentations: optional key-value pairs, values must be bool, int, long, string, double, or float; unlike the general rule (see Conventions), backend mode accepts no arrays

**Logic:** Adds the event to the internal event pool, keyed by device ID and app key. The event is not immediately sent; it is batched and flushed when:

- The per-device event threshold is reached
- The per-app event limit is reached
- The global event limit is reached
- The periodic timer fires (dumps all buffered events)

For instance method **BeginSession**

```text
BackendMode.BeginSession(deviceId: String, appKey: String, metrics: Map<String, String>, location: Map<String, String>, timestamp: long)
```

**Valid values**

- metrics: optional device metrics; if null, internal SDK metrics are used
- location: optional location parameters (country_code, city, location, ip_address)

**Logic:** Creates a begin_session request with &begin_session=1 and the provided or default metrics. If location data is provided, it is added as additional parameters. The request is immediately added to the request queue and an upload is triggered.

For instance method **UpdateSession**

```text
BackendMode.UpdateSession(deviceId: String, duration: int, appKey: String, timestamp: long)
```

**Valid values:** duration: required, a whole number of seconds, at least 1; smaller values are rejected with a log

**Logic:** Creates a session update request with &session_duration=[duration]. Used to signal that the session is still active. The caller is responsible for sending periodic updates (e.g. every 60 seconds).

For instance method **EndSession**

```text
BackendMode.EndSession(deviceId: String, duration: int, appKey: String, timestamp: long)
```

**Valid values:** duration: optional, the session duration in seconds, not negative

**Logic:** Creates an end_session request with &end_session=1 and &session_duration=[duration].

For instance method **RecordUserProperties**

```text
BackendMode.RecordUserProperties(deviceId: String, userProperties: Map<String, Object>, appKey: String, timestamp: long)
```

**Valid values:** userProperties: required, must not be null or empty

**Logic:** Separates properties into predefined keys (name, username, email, organization, phone, gender, byear, picture) and custom keys. Custom keys are placed under a "custom" sub-object. Values must be valid data types (bool, int, long, string, double, float); invalid types are removed with a warning. String values that start with '{' are parsed as JSON objects to support user property modifiers (e.g. $inc, $push). The result is URL-encoded JSON set as the &user_details parameter.

For instance method **RecordException**

```text
BackendMode.RecordException(deviceId: String, error: String, stackTrace: String, breadcrumbs: List<String>, customInfo: Map<String, Object>, metrics: Map<String, String>, unhandled: boolean, appKey: String, timestamp: long)
```

**Valid values**

- error: required, must not be null or empty (used as _name in crash data)
- stackTrace: required, must not be null or empty (used as _error in crash data)
- breadcrumbs: optional, joined with newlines (used as _logs)
- customInfo: optional key-value pairs (used as _custom), invalid data types are removed
- metrics: required, and must contain _os and _app_version. The server accepts a crash only with _error, _app_version and _os (see Crash Reporting). Only predefined crash metric keys are accepted: _os, _os_version, _ram_total, _ram_current, _disk_total, _disk_current, _online, _muted, _resolution, _app_version, _manufacture, _device, _orientation, _run
- unhandled: defaults to false; when true, _nonfatal is set to false

**Logic:** Builds a crash JSON object and sends it as the &crash parameter. The request is immediately added to the queue and an upload is triggered.

For instance method **StartView**

```text
BackendMode.StartView(deviceId: String, name: String, segmentations: Map, segment: String, appKey: String, firstView: boolean, timestamp: long)
```

**Valid values**

- name: required, the view name
- segment: platform or domain identifier; defaults to a platform-specific value if empty
- firstView: if true, adds a "start":"1" segmentation entry
- segmentations: optional additional segmentation

**Logic:** Records a [CLY]_view event with "visit":"1" in the segmentation. The "name" and "segment" values are added to segmentation automatically. If firstView is true, "start":"1" is also added. The event is batched through the event pool (same batching as RecordEvent).

For instance method **StopView**

```text
BackendMode.StopView(deviceId: String, name: String, duration: long, segmentations: Map, segment: String, appKey: String, timestamp: long)
```

**Valid values**

- name: required
- duration: required, must not be negative
- segment: platform or domain identifier
- segmentations: optional

**Logic:** Records a [CLY]_view event with the given duration. Unlike StartView, "visit" is not added and "start" is not added. The duration is passed as the event duration parameter.

For instance method **ChangeDeviceIdWithMerge**

```text
BackendMode.ChangeDeviceIdWithMerge(newDeviceId: String, oldDeviceId: String, appKey: String, timestamp: long)
```

**Valid values**

- newDeviceId: required, must not be null or empty
- oldDeviceId: required, must not be null or empty
- newDeviceId must not equal oldDeviceId

**Logic:** Sends a request with &old_device_id=[oldDeviceId] using newDeviceId as the device_id. The server will merge data from the old device ID into the new one.

For instance method **RecordDirectRequest**

```text
BackendMode.RecordDirectRequest(deviceId: String, parameters: Map<String, String>, appKey: String, timestamp: long)
```

**Valid values:** parameters: required, must not be null or empty

**Logic:** Sends a raw request with the provided key-value pairs added as request parameters, plus &dr=1 to mark it as a direct request. This is a catch-all method for sending arbitrary data to the server that is not covered by other backend mode methods. Keys the SDK sets itself are reserved and removed with a warning, as for addDirectRequest (see Queue Operations).

#### General Information

Backend mode is intended for server-side integrations where the SDK runs without a real device context. A typical use case is a backend service that collects analytics data on behalf of many users/devices and forwards it to the Countly server, for example the server of a web shop that records purchases as they happen.

Key behavioral differences from normal mode:

- No automatic device ID generation. Every call must provide an explicit `device_id`.
- No automatic session management. Sessions must be manually started, updated, and ended via the backend mode interface.
- Multi-app support. Each call can optionally specify an `app_key` that differs from the one provided during initialization. If omitted, the init-time app key is used.
- No persistent storage. Events, sessions, exceptions, and user details are not written to disk. Request queue overflow is handled by dropping the oldest request (FIFO eviction).
- Consent is ignored. Since backend mode is server-side, feature consent checks are bypassed.
- The internal limits apply as in normal mode.
- No SDK Behavior Settings and no health check.
- Standard client-side calls (RecordEvent, RecordView, SessionBegin, SetLocation, ChangeDeviceId, SetConsent, AddCrashBreadCrumb, etc.) become no-ops and log a warning.

#### Networking and Params

All backend mode requests are sent to the `/i` endpoint. Every request includes a base set of parameters regardless of the specific method:

```text
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'app_key=APP_KEY_OF_THE_CALL' \
  --data 'device_id=DEVICE_ID_OF_THE_CALL' \
  --data 't=0' \
  --data 'timestamp=TIME_OF_THE_CALL_MS' \
  --data 'hour=HOUR' \
  --data 'dow=DAY_OF_WEEK' \
  --data 'tz=TIMEZONE_OFFSET' \
  --data 'sdk_name=SDK_NAME' \
  --data 'sdk_version=SDK_VERSION' \
  --data 'av=APP_VERSION'
```

The `&t=0` parameter is always included in backend mode requests. It is the device ID type "developer supplied", because every backend mode call provides its device ID; the server then counts these users as identified. With a salt, each request carries the checksum like any other request (see Security and Privacy). Requests go through the in-memory request queue and are sent one at a time.

Feature-specific parameters are appended to this base. For example, an event request adds:

```text
# on top of the base parameters above
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'events=[{"key":"purchase","count":1,"sum":2.99,"timestamp":1761638400000,"hour":10,"dow":2}]'
```

Session requests append session-specific params:

```text
// Begin session
&begin_session=1&metrics=URL_ENCODED_JSON

// Update session
&session_duration=SECONDS

// End session
&end_session=1&session_duration=SECONDS
```

User properties are sent as:

```text
&user_details=URL_ENCODED_JSON
```

Crash data is sent as:

```text
&crash=URL_ENCODED_JSON
```

Device ID merge requests include:

```text
&old_device_id=URL_ENCODED_OLD_ID
```

Direct requests include:

```text
&dr=1&custom_param1=value1&custom_param2=value2
```

#### Event Batching

In backend mode, events are not sent individually. They are accumulated in a multi-level event pool organized by app key and device ID. Three thresholds control when events are flushed into requests:

- **Per-device threshold** (default 10): When the event count for a specific device ID within an app key reaches this limit, those events are flushed.
- **Per-app threshold** (default 1000): When the total event count across all device IDs for a single app key reaches this limit, all events for that app key are flushed.
- **Global threshold** (default 10000): When the total event count across all app keys and device IDs reaches this limit, all events are flushed.

Additionally, the SDK's update timer triggers a full dump of all buffered events regardless of thresholds.

#### Storage

Backend mode disables persistent storage entirely. Events, sessions, exceptions, user details, and the request queue are held only in memory:

- Events are not saved to disk. They exist in the in-memory event pool until flushed into requests.
- The request queue is not persisted. If the process terminates before requests are sent, queued data is lost.
- User details changes are not written to storage.
- Session state is not persisted. Session files are not loaded during init and not saved during operation.

This design is intentional: backend mode is expected to run in server environments where disk I/O for analytics state is unnecessary and where the process lifecycle is managed externally. The app therefore gives the SDK time to send the queue before the process ends; whatever is still in memory then is lost.
