---
title: "HarmonyOS > Example Integration"
id: 27089854037276
url: https://support.countly.com/hc/en-us/articles/27089854037276-HarmonyOS
section: "SDK Specs"
edited_at: 2026-05-20T08:48:07Z
page: ../harmonyos.md
---

## Example Integration

The following example shows a realistic integration in an `AbilityStage`. Initialising at the stage level avoids the cold-boot timing race documented in [Alternative: UIAbility Initialization](../harmonyos.md#alternative-uiability-initialization):

```typescript
import AbilityStage from '@ohos.app.ability.AbilityStage';
import {
  Countly,
  CountlyConfig,
  CountlyFeature,
  LogLevel
} from 'countly-sdk-hos';

const APP_KEY = 'YOUR_APP_KEY';
const URL = 'https://try.count.ly';

export default class MyAbilityStage extends AbilityStage {
  onCreate(): void {
    const config = new CountlyConfig(this.context, URL, APP_KEY)
      .setAppVersion('1.4.2');

    config.logging
      .enableLogging()
      .setMinLevel(LogLevel.DEBUG);

    config.consent
      .setRequiresConsent(true)
      .giveAll();

    config.crashes
      .enableCrashReporting()
      .setCustomCrashSegmentation({ 'buildType': 'release' });

    config.views
      .enableAutomaticViewTracking()
      .enableAutomaticViewShortNames();

    // onCreate is synchronous-void: fire-and-forget the async init.
    // Lifecycle is auto-wired by the SDK, no onForeground / onBackground
    // overrides are needed in your UIAbility.
    Countly.initShared(config).catch((err) => console.error(`Countly init failed: ${err}`));
  }
}
```

Make sure the AbilityStage is registered at the module level in `entry/src/main/module.json5`:

```json
{
  "module": {
    "srcEntry": "./ets/myabilitystage/MyAbilityStage.ets"
  }
}
```
