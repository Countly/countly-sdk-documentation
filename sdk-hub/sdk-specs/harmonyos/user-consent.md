---
title: "HarmonyOS > User Consent"
id: 27089854037276
url: https://support.countly.com/hc/en-us/articles/27089854037276-HarmonyOS
section: "SDK Specs"
edited_at: 2026-05-20T08:48:07Z
page: ../harmonyos.md
---

## User Consent

When consent is required, no feature collects or sends data until the user has explicitly opted in. The runtime consent surface is intentionally binary, the SDK exposes only `giveConsentAll`, `removeConsentAll`, and `checkAllConsent`. Per-feature consent decisions are not user-callable; configure consent up front via `CountlyConfig.consent`. The SDK does not persist consent state, the host app must store the user's choice and re-apply it on every launch.

```typescript
const config = new CountlyConfig(this.context, URL, APP_KEY);
config.consent
  .setRequiresConsent(true)
  .giveAll();   // pre-grant every feature at init

await Countly.initShared(config);

// Runtime: switch every feature on or off in one call.
Countly.sharedInstance().consent.giveConsentAll();
Countly.sharedInstance().consent.removeConsentAll();

// Inspect current state:
const allGranted = Countly.sharedInstance().consent.checkAllConsent();
```

### Unknown Consent Mode

When the user has not yet made a consent decision but you still want the SDK to collect telemetry locally, enable *Unknown Consent Mode* at init. The SDK records sessions, views, events, etc. into the request queue while the queue is paused AND the network transport is silenced, nothing reaches the server until the integrator resolves the unknown state.

```typescript
const config = new CountlyConfig(this.context, URL, APP_KEY);
config.consent.enableUnknownConsentMode();  // implies setRequiresConsent(true)

await Countly.initShared(config);

// ... user makes their decision in your UI ...

// Resolution: pick exactly one. The instance keeps running through both,
// no halt, no separate re-init call for the give path.
//
//   giveConsentAll , "consent given, network calls can start." Unsilences
//                     the transport and resumes the queue; buffered data
//                     drains to the server. SDK continues with full consent.
//
//   removeConsentAll, "consent revoked, erase collected data, keep running
//                      without consent." Wipes the buffered queue, ships a
//                      single revocation consent= snapshot (all features
//                      false), and locks the runtime consent surface.
//                      Subsequent give/removeConsentAll runtime calls log
//                      "consent is set per init" and no-op. To re-enable
//                      consent, just call Countly.initShared(newCfg) again,
//                      initShared detects the lock and replaces the instance
//                      with a fresh one (in-process, no app restart).
Countly.sharedInstance().consent.giveConsentAll();
```

### Stop, Halt, and In-Process Re-Init

The SDK distinguishes between two ways to shut down an instance:

- `instance.stop()`, halt in-memory (drains modules, halts the request queue, deregisters lifecycle observer, cancels timers) but KEEPS persisted storage. The motivating use case is config swap at runtime.
- `instance.halt()`, does everything `stop()` does AND wipes every persisted SDK key (device ID, request queue, server-config cache, health-check counters, user-profile cache, remote-config cache). For "delete my data" flows.

Static fan-outs `Countly.stopAll()` (preserves all storage) and `Countly.haltAll()` (wipes all storage) iterate over the shared instance plus every named instance.

Both are **idempotent** and **per-instance isolated**, stopping or halting one instance does not affect siblings.

**In-process re-init** uses the same `initShared` call you'd use at startup:

```typescript
// initShared is idempotent on a healthy shared.
await Countly.initShared(cfg);     // creates the shared
await Countly.initShared(cfg);     // returns the cached one, no replace

// After UCM revoke / stop / halt, the existing shared is unusable. The
// next initShared call detects that and rebuilds with the new config:
await Countly.sharedInstance().consent.removeConsentAll();
await Countly.initShared(newCfg);  // auto-replaces, fresh instance, new config

// Or explicitly stop first to force a config swap:
await Countly.sharedInstance().stop();
await Countly.initShared(newCfg);  // replaces because the previous was stopped
```

Replacement only touches the shared instance, named instances created via `createInstance` are unaffected. Persisted storage survives the replacement (via `stop()` semantics), so any buffered requests load into the new instance and ship.

### Available Feature Names

Feature names are exported on `CountlyFeature` for diagnostics and for the `onConsentChanged` wire payload, the public consent surface itself is all-or-nothing.

```typescript
import { CountlyFeature, CountlyFeatureNames } from 'countly-sdk-hos';

// CountlyFeature.SESSIONS, .EVENTS, .VIEWS, .CRASHES, .USERS, .LOCATION,
// .PUSH, .STAR_RATING, .REMOTE_CONFIG, .FEEDBACK, .CLICKS, .SCROLLS,
// .CONTENT, .METRICS, .FORMS
// CountlyFeatureNames, string[] of every feature name in wire order.
```
