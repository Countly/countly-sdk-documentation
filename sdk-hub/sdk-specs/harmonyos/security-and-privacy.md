---
title: "HarmonyOS > Security and Privacy"
id: 27089854037276
url: https://support.countly.com/hc/en-us/articles/27089854037276-HarmonyOS
section: "SDK Specs"
edited_at: 2026-05-20T08:48:07Z
page: ../harmonyos.md
---

## Security and Privacy

To protect against man-in-the-middle tampering, you can configure a SHA-256 salt. Every request gets a `&checksum256=...` appended before sending; the server validates it against the same salt.

```typescript
const config = new CountlyConfig(this.context, URL, APP_KEY);
config.network.setParameterTamperingProtectionSalt('shared-salt-from-server');
```
