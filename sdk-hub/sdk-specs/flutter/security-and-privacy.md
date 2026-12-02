---
title: "Flutter > Security and Privacy"
id: 360037944212
url: https://support.countly.com/hc/en-us/articles/360037944212-Flutter
section: "SDK Specs"
edited_at: 2026-12-02T01:37:51Z
page: ../flutter.md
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

### Allowed Link Schemes

In Android, the links in content, feedback widgets and push notifications cannot open the `data`, `zip`, `intent`, `file`, `content`, `javascript` and `jar` schemes. To allow only some schemes, list them without `://`. Content and feedback widgets, and push notifications, have their own lists:

```java
// links in content and feedback widgets
config.content.setAllowedIntentSchemes(["https", "myapp"]);
// links in push notifications
config.push.setAllowedIntentSchemes(["https", "myapp"]);
```

The SDK ignores the schemes that are always blocked and the entries that are not URI schemes. A list without a usable scheme is ignored.

### Using Proguard

The Android side of the SDK does not require specific proguard exclusions and can be fully obfuscated.
