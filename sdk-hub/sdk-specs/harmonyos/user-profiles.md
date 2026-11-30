---
title: "HarmonyOS > User Profiles"
id: 27089854037276
url: https://support.countly.com/hc/en-us/articles/27089854037276-HarmonyOS
section: "SDK Specs"
edited_at: 2026-05-20T08:48:07Z
page: ../harmonyos.md
---

## User Profiles

Attach identity and behavioral data to the device ID. Changes are buffered in memory and flushed when you call `save()`, or automatically before sessions and events.

```typescript
const userProfile = Countly.sharedInstance().userProfile;

userProfile.setProperties({
  name: 'Jane Doe',
  email: 'jane@example.com',
  byear: 1990
});

// Custom properties with modifier semantics:
userProfile.increment('launches');
userProfile.incrementBy('points', 50);
userProfile.multiply('score', 2);
userProfile.saveMax('highScore', 100);
userProfile.saveMin('lowestPing', 42);
userProfile.setOnce('signupDate', '2026-01-01');
userProfile.push('badges', 'gold');
userProfile.pushUnique('tags', 'beta');
userProfile.pull('tags', 'alpha');

await userProfile.save();

// drop any buffered changes without flushing
userProfile.clear();
```
