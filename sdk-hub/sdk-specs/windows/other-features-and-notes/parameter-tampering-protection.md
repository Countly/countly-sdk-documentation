---
title: "Windows > Other Features and Notes > Parameter Tampering Protection"
id: 360037754691
url: https://support.countly.com/hc/en-us/articles/360037754691-Windows
section: "SDK Specs"
edited_at: 2026-12-01T10:09:44Z
page: ../../windows.md
---

### Parameter Tampering Protection

You can provide a salt value which the SDK uses to add a checksum to every request. The server then only accepts requests with a valid checksum, which prevents tampered requests from being recorded.

```csharp
cc.SetParamaterTamperingProtectionSalt("YOUR_SALT");
```

> [!WARNING]
> The same salt must be configured on your Countly server. If the salts do not match, all requests from this SDK instance will be rejected by the server.
