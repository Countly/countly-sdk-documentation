---
title: "Flutter (25.1) > Security and Privacy"
id: 19724803205020
url: https://support.countly.com/hc/en-us/articles/19724803205020-Flutter-25-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:31Z
page: ../flutter-25-1.md
---

## Security and Privacy

### Parameter Tampering Protection

You can set optional `salt` to be used for calculating checksum of request data, which will be sent with each request using `&checksum` field. You need to set exactly the same `salt` on the Countly server. If `salt` on Countly server is set, all requests would be checked for the validity of `&checksum` field before being processed.

```dart
// sending data with salt
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setParameterTamperingProtectionSalt("salt");
```

Make sure not to use salt on the Countly server and not on the SDK side, otherwise, Countly won't accept any incoming requests.

### Using Proguard

The Android side of the SDK does not require specific proguard exclusions and can be fully obfuscated.
