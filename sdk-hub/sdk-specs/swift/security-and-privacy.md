---
title: "Swift > Security and Privacy"
id: 31734326636572
url: https://support.countly.com/hc/en-us/articles/31734326636572-Swift
section: "SDK Specs"
edited_at: 2026-11-30T13:08:52Z
page: ../swift.md
---

## Security and Privacy

### Parameter Tamper Protection

Set the same salt in Countly (**Management > Applications**, **Salt for checksum**) and in `secretSalt`. Every request then carries a checksum the server checks:

```swift
config.secretSalt = "YOUR_SALT"
```

### SSL Certificate Pinning

Add the certificate of your server to your application bundle and list its file name in `pinnedCertificates`. Requests to a server whose key matches none of them are refused:

```swift
config.pinnedCertificates = ["count.ly.cer"]
```

> [!WARNING]
> While certificates are pinned, the SDK refuses a server URL that is not https.

### Using a Self-Signed Server Certificate

`shouldIgnoreTrustCheck` accepts a server certificate the system does not trust. Use it only for testing.

```swift
config.shouldIgnoreTrustCheck = true
```
