---
title: "iOS, watchOS, tvOS & macOS (23.12.1) > Security and Privacy"
id: 28072779184921
url: https://support.countly.com/hc/en-us/articles/28072779184921-iOS-watchOS-tvOS-macOS-23-12-1
section: "SDK Archive"
edited_at: 2024-01-26T13:03:28Z
page: ../ios-watchos-tvos-macos-23-12-1.md
---

## Security and Privacy

You can specify extra security features on the `CountlyConfig` object:

### Parameter Tamper Protection

You can set the optional `secretSalt` to be used for calculating the checksum of the request data which will be sent with each request using the `&checksum256` field. You will need to set the exact same `secretSalt`on the Countly Server. If the `secretSalt`on the Countly Server is set, all requests would be checked for validity of the `&checksum256`field before being processed.

**Objective-C**

```objectivec
config.secretSalt = @"mysecretsalt";
```

**Swift**

```swift
config.secretSalt = "mysecretsalt"
```

### SSL Certificate Pinning

You can use optional `pinnedCertificates` on the `CountlyConfig` object for specifying bundled certificates to be used for public key pinning. Certificates from your Countly Server must be DER encoded and should have a `.der`, `.cer` or `.crt` extension. They must also be added to your project and be included in the Copy Bundles Resources.

**Objective-C**

```objectivec
config.pinnedCertificates = @[@"mycertificate.cer"];
```

**Swift**

```swift
config.pinnedCertificates = ["mycertificate.cer"]
```

### Using a Self Signed-Server Certificate

You can set the `shouldIgnoreTrustCheck` flag on the`CountlyConfig` object before starting Countly.

This flag is used for ignoring all SSL trust check for pinned certificates by setting server trust as an exception.

It can be used for self-signed certificates and works only for Development environment where `DEBUG` flag is set in target's build settings.

**Objective-C**

```objectivec
config.shouldIgnoreTrustCheck = YES;
```

**Swift**

```swift
config.shouldIgnoreTrustCheck = true
```
