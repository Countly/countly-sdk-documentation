---
title: "Windows > Other Features and Notes > Request Compression"
id: 360037754691
url: https://support.countly.com/hc/en-us/articles/360037754691-Windows
section: "SDK Specs"
edited_at: 2026-12-01T10:09:44Z
page: ../../windows.md
---

### Request Compression

From version 26.12.0, the SDK can send request bodies gzip-compressed, so that your application uploads less data. Compression is off by default. To turn it on:

```csharp
cc.EnableRequestCompression();
```

The SDK compresses requests only after the SDK behavior settings answer of your server says that the server accepts compressed requests. Older servers keep getting plain requests, so you can turn compression on before you upgrade your server. Because the permission comes with the SDK behavior settings, compression needs the settings updates to be on.

The SDK compresses only request bodies from 1 KB to 1 MB, and only when the compressed body is smaller. Requests that upload a user picture are never compressed. If the server, or a proxy in front of it, does not accept a compressed request, the SDK sends plain requests until the next SDK behavior settings answer allows compression again.
