---
title: "Flutter (20.04.2) > Parameter tampering protection"
id: 900005264923
url: https://support.countly.com/hc/en-us/articles/900005264923-Flutter-20-04-2
section: "SDK Archive"
edited_at: 2026-05-19T16:04:48Z
page: ../flutter-20-04-2.md
---

## Parameter tampering protection

You can set optional `salt` to be used for calculating checksum of request data, which will be sent with each request using `&checksum` field. You need to set exactly the same `salt` on the Countly server. If `salt` on Countly server is set, all requests would be checked for the validity of `&checksum` field before being processed.

```javascript
// sending data with salt
Countly.enableParameterTamperingProtection("salt");
```

Make sure not to use salt on the Countly server and not on the SDK side, otherwise, Countly won't accept any incoming requests.
