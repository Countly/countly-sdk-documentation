---
title: "Windows > Other Features and Notes > Custom Network Request Headers"
id: 360037754691
url: https://support.countly.com/hc/en-us/articles/360037754691-Windows
section: "SDK Specs"
edited_at: 2026-12-01T10:09:44Z
page: ../../windows.md
---

### Custom Network Request Headers

If your infrastructure requires it, e.g., for an authenticating proxy, you can attach custom header key and value pairs to every request the SDK makes:

```csharp
IDictionary<string, string> headers = new Dictionary<string, string>();
headers.Add("X-Company-Auth", "abc123");

cc.AddCustomNetworkRequestHeaders(headers);
```
