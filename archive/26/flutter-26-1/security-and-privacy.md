---
title: "Flutter (26.1) > Security and Privacy"
id: 32257913509404
url: https://support.countly.com/hc/en-us/articles/32257913509404-Flutter-26-1
section: "SDK Archive"
edited_at: 2026-12-01T16:18:37Z
page: ../flutter-26-1.md
---

## Security and Privacy

### Parameter Tampering Protection

You can set optional `salt` to be used for calculating checksum of request data, which will be sent with each request using `&checksum` field. You need to set exactly the same `salt` on the Countly server. If `salt` on Countly server is set, all requests would be checked for the validity of `&checksum` field before being processed.

```java
// sending data with salt
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setParameterTamperingProtectionSalt("salt");
```

Make sure not to use salt on the Countly server and not on the SDK side, otherwise, Countly won't accept any incoming requests.

### Using Proguard

The Android side of the SDK does not require specific proguard exclusions and can be fully obfuscated.
