---
title: "HarmonyOS > Other Features and Notes"
id: 27089854037276
url: https://support.countly.com/hc/en-us/articles/27089854037276-HarmonyOS
section: "SDK Specs"
edited_at: 2026-12-28T10:31:52Z
page: ../harmonyos.md
---

## Other Features and Notes

### Multi-Instance

The SDK supports multiple independent Countly instances in the same process. Each instance has its own storage (segmented by app key), its own device ID, and its own request/event queues. Instances never share mutable state.

```typescript
import { Countly, CountlyConfig } from 'countly-sdk-hos';

const cfgA = new CountlyConfig(this.context, URL_A, APP_KEY_A);
const cfgB = new CountlyConfig(this.context, URL_B, APP_KEY_B);

const a = await Countly.createInstance('analytics', cfgA);
const b = await Countly.createInstance('crash', cfgB);

await a.events.recordEvent('login');
await b.crashes.recordHandledException(new Error('demo'));

// Look up a named instance later, or enumerate every instance that is currently live.
const same = Countly.getInstance('analytics');     // CountlyInstance | undefined
const names = Countly.listInstances();             // string[]
```

Each instance auto-subscribes to `applicationStateChange` independently, so a single fg/bg transition fans out to all of them. Manual control (e.g., tests): `Countly.lifecycleForegroundAll()` / `Countly.lifecycleBackgroundAll()`.

### Custom Network Headers

If you need to proxy requests or attach authentication:

```typescript
const config = new CountlyConfig(this.context, URL, APP_KEY);
config.network.addCustomNetworkRequestHeaders({
  'X-Internal-Token': 'abc123'
});
```

### Tuning Queue and Timing Limits

All of these have sensible defaults: only touch them if your traffic pattern warrants it. Limits also enforced server-side via SDK Behavior Settings will override these locally when fetched.

```typescript
config.network
  .setMaxRequestQueueSize(1000)         // hard cap on pending requests (default 1000)
  .setRequestDropAgeHours(72)           // discard requests older than this on send (default 168h / 7 days)
  .setRequestTimeoutDuration(30)        // per-request HTTP timeout in seconds (default 30)
  .setHttpPostForced(true)              // always POST, never GET, regardless of payload size
  .disableBackoffMechanism();           // disable adaptive backoff on repeated failures
```

### Session Update Interval

Automatic / hybrid sessions emit a `session_duration` heartbeat every 60 seconds by default. Override the cadence at init:

```typescript
config.sessions.setUpdateIntervalSec(30);
```

### Event Queue Threshold

Events are batched in memory; once the threshold is hit the batch is flushed into a single request. Default is 100.

```typescript
config.events.setQueueSizeToSend(50);
```

### Overriding Device Metrics

To override any auto-detected metric (for example, to report a custom device name instead of `productModel`):

```typescript
new CountlyConfig(this.context, URL, APP_KEY)
  .setMetricOverride({
    '_device': 'Custom Device',
    '_os_version': '5.0'
  });
```

### Clearing the Stored Device ID

To force a fresh device ID on next launch (for example for debug/test resets), set the clear flag in config:

```typescript
const config = new CountlyConfig(this.context, URL, APP_KEY);
config.deviceId.enableClearStoredDeviceId();
```

### Offline Mode

Offline mode keeps `enqueue` working but suspends the request processor: telemetry accumulates locally (and persists across restart) until `disableOfflineMode` is called.

```typescript
const c = Countly.sharedInstance();
c.requests.enableOfflineMode();
// ... telemetry accumulates with no network traffic ...
await c.requests.disableOfflineMode();            // resume with current device id
await c.requests.disableOfflineMode('new_user');  // resume and swap device id first
```

You can also start the SDK offline by calling `config.network.enableOfflineMode()`. This is useful when you need a consent decision before any traffic ships.

### Queue Operations

Queue-related operations live under `Countly.sharedInstance().requests` (the `RequestQueueApi` facade, backed by `ModuleRequestQueue`).

```typescript
const c = Countly.sharedInstance();

// Drop both queues (event + request). Timed events are preserved.
await c.requests.flushQueues();

// Custom request injected directly, consent-gated.
await c.requests.addDirectRequest({ 'custom_param': 'value' });

// After an app-key change, either rewrite the previously-queued traffic…
await c.requests.replaceAllAppKeysInQueueWithCurrentAppKey();

// …or drop it.
await c.requests.removeDifferentAppKeysFromQueue();

// One-off /i request with the standard device-metrics bag plus overrides.
await c.requests.recordMetrics({ '_app_version': '1.0.0-demo' });
```

### Changing the Server URL

```typescript
Countly.sharedInstance().setServerURL('https://new.countly.server');
// Validation matches the constructor: http(s) only, no userinfo in authority.
// Queued requests will drain to the new host on the next tick.
```

### SDK Health Check

At init the SDK sends a single immediate report to `/i` containing internal error/warning log counts, the last failed network request, and backoff stats. No consent is required (diagnostic data only: no PII). On a successful ack the counters are cleared and persisted; on failure they are retained for the next launch.

```typescript
// Opt out of the one-shot report. Counters still accumulate internally so
// you can re-enable later (e.g., in a debug build).
config.network.disableHealthCheck();
```

### Server Configuration

Server Configuration is enabled by default. Changes that you make on **Utilities > SDK Manager > SDK Behavior Settings****Manage > General > SDKs > Behavior settings** on your server affect the SDK directly.

In all cases, the configuration may not be applied during the app’s first run. If this is a security sensitive case for the situations, you can provide the server config to the SDK during initialization.

```typescript
// Bootstrap with a known-good config so the SDK has working settings before
// the first server fetch (or on networks where the SBS endpoint is locked
// down). The string must be a JSON envelope with v / t / c keys, like the
// server response format.
config.setSDKBehaviorSettings('{"v":1,"t":1742459739383,"c":{"eqs":50}}');
```

If you want to disable automatic config updates from the server, you can prevent the SDK from making server configuration fetch requests. This is useful if you are trying to reduce network traffic or control request counts.

```typescript
// Disable the periodic + init-time fetch entirely. The SDK still loads any
// persisted settings; it just never refreshes them from the server.
config.disableSDKBehaviorSettingsUpdates();
```

### Experimental Features

Prototype-stage features with no stability guarantee. Exposed under `config.experimental`:

```typescript
config.experimental
  // Tag every event/view with cly_v (1 in foreground, 0 in background).
  .enableVisibilityTracking()
  // Add cly_pen (previous event name) + cly_cvn (current view name) to
  // custom events. Useful for reconstructing user navigation from raw data.
  .enablePreviousNameRecording();
```
