---
title: "HarmonyOS > Remote Config"
id: 27089854037276
url: https://support.countly.com/hc/en-us/articles/27089854037276-HarmonyOS
section: "SDK Specs"
edited_at: 2026-05-20T08:48:07Z
page: ../harmonyos.md
---

## Remote Config

Fetch server-side configuration values and read them out by key. The SDK uses the modern `method=rc` API (the legacy `method=fetch_remote_config` endpoint is **not** exposed). Downloaded values are cached in memory and persisted so they survive SDK restart.

```typescript
import { RCData, RCDownloadCallback, RequestResult } from 'countly-sdk-hos';

const rc = Countly.sharedInstance().remoteConfig;

// Full download, replaces the whole cache.
await rc.downloadAllKeys((result, error, fullValueUpdate, downloaded) => {
  if (result !== RequestResult.Success) {
    console.warn(`RC failed: ${error}`);
    return;
  }
  // `downloaded` is a Record<string, RCData> of the just-fetched values.
});

// Partial downloads (merge into the existing cache).
await rc.downloadSpecificKeys(['hero_variant', 'checkout_discount'], null);
await rc.downloadOmittingKeys(['legacy_flag'], null);

// Read values.
const entry: RCData | null = rc.getValue('hero_variant');
if (entry && entry.isCurrentUsersData) {
  applyVariant(entry.value);
}
const all: Record<string, RCData> = rc.getValues();

// Register a global callback so every download flows through one listener.
const rcListener: RCDownloadCallback = (result, error, fullValueUpdate, values) => {
  console.info(`RC update, full=${fullValueUpdate} keys=${Object.keys(values).length}`);
};
rc.registerDownloadCallback(rcListener);

// Detach the listener later (the SDK matches by reference).
rc.removeDownloadCallback(rcListener);

// Clear the persisted + in-memory cache (e.g., on user logout).
await rc.clearAllRemoteConfig();
```

Optional init-time flags (set on `config.remoteConfig`):

```typescript
// Auto-enroll users in A/B testing on every download (sends oi=1 instead of oi=0).
config.remoteConfig.enrollABonDownload();

// Fire downloadAllKeys automatically on: init (if not temp-id), exit-temp-id,
// device-ID change, and remote-config consent grant. Without this flag the
// integrator calls downloadAllKeys() manually.
config.remoteConfig.enableAutomaticTriggers();

// On device-ID change, preserve values instead of wiping, they stay in the
// cache with isCurrentUsersData=false until the next successful download.
config.remoteConfig.enableValueCaching();

// Global callback, fires on every download (including partial).
config.remoteConfig.registerGlobalCallback((result, error, full, values) => { /* ... */ });
```

### A/B Testing

Enroll / exit users in A/B tests. The SDK sends `/o/sdk?method=ab` (enroll) or `method=ab_exit` (exit). All of these require `remote-config` consent and are skipped in temporary-device-id mode.

```typescript
const rc = Countly.sharedInstance().remoteConfig;

await rc.enrollIntoABTestsForKeys(['hero_variant', 'checkout_discount']);
await rc.exitABTestsForKeys(['hero_variant']);
await rc.exitABTestsForKeys(null);   // null / empty = exit all

// Fetch + enroll in one call.
const entry: RCData | null = await rc.getValueAndEnroll('hero_variant');
const all: Record<string, RCData> = await rc.getAllValuesAndEnroll();
```

Not implemented (developer-tooling paths for A/B test design): `testingDownloadVariantInformation`, `testingGetAllVariants`, `testingGetAllExperimentInfo`, `testingEnrollIntoVariant`. These are for the dashboard A/B designer, not production runtime.
