---
title: "SDK Development Guide > Other Features > SDK Behavior Settings"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../../sdk-development-guide.md
---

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
- The content triggers ("jt", see [Content Triggers](../../sdk-development-guide.md#content-triggers)) can be given the same way, next to "c".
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

Content Triggers (jt) are not one of the settings: they come next to "c" in the answer when the SDK asks for them (see Networking and Params). "jt" is a JSON object that the server fills from the app's journeys and campaigns: "e", a JSON array of keys, "v", a JSON array of view names, and "p", a JSON array of user properties; each array can be absent, and an absent array is an empty one. While the app wants the content zone, when the SDK records something listed, it sends the queued requests right away and then sends a content request (/o/sdk/content), up to 3 content requests in total, 1 second apart. The same trigger does this again only after a gap: 60 seconds for any view, any user property and any error, 10 seconds for anything listed by name. The keys, the rules and the opt-out disableAutoContentTriggers are described in [Content Triggers](../../sdk-development-guide.md#content-triggers) under Content Zone.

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

method parameter is always sent with behavior settings fetch request. With request compression on, the request also carries `gzip=1`, which asks the server to say in the answer whether it reads compressed request bodies (see [Request Compression](../../sdk-development-guide.md#request-compression)); the server adds the `gzip` key only when asked, because older SDKs may reject an answer with an extra top-level key. Unless disableAutoContentTriggers is set, the request also carries `jt=1`, which asks the server for the content triggers (see [Content Triggers](../../sdk-development-guide.md#content-triggers)); the server adds the `jt` key only when asked, for the same reason. The request also carries the common parameters, such as app_key, device_id, sdk_name and sdk_version (see SDK Storage and Requests), and the checksum when a salt is set (see Security and Privacy).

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

The answer can carry other top-level keys that belong to other features, for example `lg` (see [Log Gathering](../../sdk-development-guide.md#log-gathering)), `ct` (see [Connection Test](../../sdk-development-guide.md#connection-test)) or `gzip` (see [Request Compression](../../sdk-development-guide.md#request-compression)). Such keys are meant for the current user only: they are read from a live answer and never stored. An SDK that doesn't support them ignores them, and it never rejects an answer because of an extra top-level key. The content triggers (`jt`, see [Content Triggers](../../sdk-development-guide.md#content-triggers)) are the exception: they are the same for every user of the app, so they are stored with the answer, like `c`.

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
