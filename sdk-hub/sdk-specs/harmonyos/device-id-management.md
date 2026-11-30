---
title: "HarmonyOS > Device ID Management"
id: 27089854037276
url: https://support.countly.com/hc/en-us/articles/27089854037276-HarmonyOS
section: "SDK Specs"
edited_at: 2026-05-20T08:48:07Z
page: ../harmonyos.md
---

## Device ID Management

If you do not provide a device ID, the SDK generates one (UUID v4) on first launch and stores it in preferences. You can also supply your own device ID or switch it at runtime.

```typescript
const config = new CountlyConfig(this.context, URL, APP_KEY);
config.deviceId.setId('logged-in-user-42');
```

### Changing the Device ID at Runtime

`setID` is the recommended method: it picks "merge" or "no merge" automatically based on the current ID's source. Use the specialized forms only when you need to force a specific behavior.

```typescript
const deviceId = Countly.sharedInstance().deviceId;

// Recommended: SDK picks the correct merge semantics.
await deviceId.setID('new-user-id');

// Advanced:
await deviceId.changeWithMerge('new-user-id');   // merges old + new profiles on server
await deviceId.changeWithoutMerge('fresh-user'); // treat as new user, clear consent

// Inspect current device ID state:
const id = deviceId.getID();
const type = deviceId.getType();             // DeviceIdType: SDK_GENERATED | DEVELOPER_SUPPLIED | TEMPORARY_ID
const isTemp = deviceId.isTemporaryIdMode();
```

### Offline and Temporary ID Mode

Call `enableTemporaryIdMode` at runtime (also opt in at init via `config.deviceId.enableTemporaryMode()`) to record data locally without sending it. When a real ID is later provided, queued requests are replayed with that ID.

```typescript
await Countly.sharedInstance().deviceId.enableTemporaryIdMode();
// ... user is in onboarding; nothing is sent ...
await Countly.sharedInstance().deviceId.setID('user-1234'); // queued requests flush
```
