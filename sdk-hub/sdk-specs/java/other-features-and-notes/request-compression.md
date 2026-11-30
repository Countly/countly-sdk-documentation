---
title: "Java > Other Features and Notes > Request Compression"
id: 360037813891
url: https://support.countly.com/hc/en-us/articles/360037813891-Java
section: "SDK Specs"
edited_at: 2026-11-30T13:35:26Z
page: ../../java.md
---

### Request Compression

From version 26.12.0, the SDK can send request bodies gzip-compressed, so that your application uploads less data. Compression is off by default. To turn it on:

```java
config.enableRequestCompression();
```

The SDK compresses requests only after the SDK behavior settings answer of your server says that the server accepts compressed requests. Older servers keep getting plain requests, so you can turn compression on before you upgrade your server. Because the permission comes with the SDK behavior settings, compression needs the settings updates to be on, and it does not apply in backend mode.

The SDK compresses only the bodies of HTTP POST requests from 1 KB to 1 MB, and only when the compressed body is smaller. It sends a request with HTTP POST when the request, together with the server URL, is about 1,024 characters or longer, or every request when you force HTTP POST. Requests that upload a profile picture are never compressed.

If the server, or a proxy in front of it, does not accept a compressed request, the SDK sends plain requests until the next SDK behavior settings answer allows compression again, or until the next initialization.
