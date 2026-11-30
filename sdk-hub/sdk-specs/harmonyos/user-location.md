---
title: "HarmonyOS > User Location"
id: 27089854037276
url: https://support.countly.com/hc/en-us/articles/27089854037276-HarmonyOS
section: "SDK Specs"
edited_at: 2026-05-20T08:48:07Z
page: ../harmonyos.md
---

## User Location

Location can be provided at init or at any time during runtime. Any of the four fields (country code, city, GPS, IP) may be `null`.

```typescript
const config = new CountlyConfig(this.context, URL, APP_KEY);
config.location.set('US', 'New York', '40.7,-74.0', null);

// later, updating location mid-session:
await Countly.sharedInstance().location.setLocation('DE', 'Berlin', null, null);

// to opt out:
await Countly.sharedInstance().location.disableLocation();
```
