---
title: "HarmonyOS > SDK Integration"
id: 27089854037276
url: https://support.countly.com/hc/en-us/articles/27089854037276-HarmonyOS
section: "SDK Specs"
edited_at: 2026-05-20T08:48:07Z
page: ../harmonyos.md
---

## SDK Integration

Before you can use any functionality, you have to initialize the SDK. The **recommended** place to do this is in an `AbilityStage`. Initialising from `UIAbility.onCreate` also works (covered [below](../harmonyos.md#alternative-uiability-initialization)) but has a cold-boot timing caveat.

### Recommended: AbilityStage Initialization

`AbilityStage.onCreate` runs **once per HAP module process, before any UIAbility is created**. Initialising the SDK there means the internal `applicationStateChange` and `abilityLifecycle` subscriptions are registered ahead of every platform foreground transition: the very first session and auto-view on cold boot are captured cleanly.

Create `entry/src/main/ets/myabilitystage/MyAbilityStage.ets`:

```typescript
import AbilityStage from '@ohos.app.ability.AbilityStage';
import { Countly, CountlyConfig } from 'countly-sdk-hos';

export default class MyAbilityStage extends AbilityStage {
  onCreate(): void {
    const config = new CountlyConfig(
      this.context,          // common.Context (AbilityStageContext here)
      'https://YOUR_SERVER', // your Countly server URL
      'YOUR_APP_KEY'         // your app key from the dashboard
    );
    // onCreate is a synchronous void hook, fire-and-forget the async init.
    Countly.initShared(config).catch((err) => console.error(`Countly init failed: ${err}`));
  }
}
```

Wire the AbilityStage at the module level in `entry/src/main/module.json5` (this is what tells the platform to load `MyAbilityStage` instead of the default no-op stage):

```json
{
  "module": {
    "srcEntry": "./ets/myabilitystage/MyAbilityStage.ets"
  }
}
```

With this in place, your `EntryAbility` carries no SDK code: no `Countly.initShared` call, no `onForeground` or `onBackground` overrides.

> [!NOTE]
> **AbilityStageContext vs UIAbilityContext.** The context passed into `CountlyConfig` from an `AbilityStage` is an `AbilityStageContext`. Sessions, views, events, crashes, user profiles, and storage all work fine off it. The external-URL-opener path used by Content and Feedback overlays needs `startAbility` which is only on `UIAbilityContext`. If you re-enable those modules, call `setExternalUrlOpener(...)` from a UIAbility's `onForeground`.

### Alternative: UIAbility Initialization

If you would rather not add an `AbilityStage`, you can initialize the SDK from `EntryAbility.onCreate` instead. The SDK still works end-to-end, but be aware that the platform's first foreground transition may fire before the long async `init()` chain (storage + device-id resolve + module inits + Server Behavior Settings fetch) resolves. In that race the very first session and auto-view of a cold launch may be missed; subsequent foreground/background cycles are unaffected.

```typescript
import UIAbility from '@ohos.app.ability.UIAbility';
import { Countly, CountlyConfig } from 'countly-sdk-hos';

export default class EntryAbility extends UIAbility {
  async onCreate(want, launchParam): Promise<void> {
    const config = new CountlyConfig(this.context, 'https://YOUR_SERVER', 'YOUR_APP_KEY');
    await Countly.initShared(config);
  }
}
```

The call is asynchronous because HarmonyOS `@ohos.data.preferences` initialization is asynchronous. Make sure you `await` it before calling any other SDK method.

The `CountlyConfig` builder exposes fluent setters for every init-time option. To configure the SDK, chain them on the config object and pass the result to `initShared`.

> [!NOTE]
> If you are in doubt about the correctness of your Countly SDK integration, enable logging and inspect the `hilog` output to confirm each request is recorded.

### Lifecycle Callbacks

The SDK auto-subscribes to HarmonyOS's `applicationStateChange` and `abilityLifecycle` events during `initShared` / `createInstance`, so foreground / background transitions drive sessions, views, and the event queue without any UIAbility wiring on your side. With AbilityStage initialization (recommended, see [above](../harmonyos.md#recommended-abilitystage-initialization)), the subscriptions are in place before the first UIAbility is created: every transition, including the cold-boot one, reaches the SDK.

```typescript
import AbilityStage from '@ohos.app.ability.AbilityStage';
import { Countly, CountlyConfig } from 'countly-sdk-hos';

export default class MyAbilityStage extends AbilityStage {
  onCreate(): void {
    const config = new CountlyConfig(this.context, URL, APP_KEY);
    Countly.initShared(config).catch((err) => console.error(`Countly init failed: ${err}`));
    // No onForeground / onBackground overrides needed in any UIAbility.
  }
}
```

Each `CountlyInstance` owns its own subscription, so multi-instance setups (one shared + one or more named) all receive the same fg/bg events independently. Halt deregisters that instance's observer cleanly.

**Manual override.** Tests and non-standard ability hosts (services, app extensions) can drive lifecycle directly: `Countly.lifecycleForegroundAll()` / `Countly.lifecycleBackgroundAll()` still exist and are the same code path the auto-subscription uses internally.

If multiple UIAbilities run concurrently (multi-window), the SDK uses an internal foreground counter so a `begin_session` is only sent on the `0 → 1` transition and an `end_session` only on `1 → 0`. Rapid rotations and configuration changes do not trigger phantom sessions.

### Required App Permissions

The SDK needs access to the network. Add the following permission to your `module.json5`:

```json
{
  "module": {
    "requestPermissions": [
      { "name": "ohos.permission.INTERNET" },
      { "name": "ohos.permission.GET_NETWORK_INFO" }
    ]
  }
}
```
