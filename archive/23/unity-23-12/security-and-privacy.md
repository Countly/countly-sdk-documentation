---
title: "Unity 23.12 > Security and Privacy"
id: 15318025956508
url: https://support.countly.com/hc/en-us/articles/15318025956508-Unity-23-12
section: "SDK Archive"
edited_at: 2024-08-08T12:31:07Z
page: ../unity-23-12.md
---

## Security and Privacy

### Parameter Tamper Protection

You may set the optional `salt` to be used for calculating the checksum of requested data which will be sent with each request, using the `&checksum` field. You will need to set exactly the same `salt` on the Countly server. If the `salt` on the Countly server is set, all requests would be checked for the validity of the `&checksum` field before being processed.

```csharp
CountlyConfiguration configuration = new CountlyConfiguration(appKey, serverUrl)
  .SetParameterTamperingProtectionSalt("Salt");
```
