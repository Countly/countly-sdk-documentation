---
title: "Windows > Other Features and Notes > SDK Health Checks"
id: 360037754691
url: https://support.countly.com/hc/en-us/articles/360037754691-Windows
section: "SDK Specs"
edited_at: 2026-12-01T10:09:44Z
page: ../../windows.md
---

### SDK Health Checks

Once per initialization, right after the SDK behavior settings are fetched, the SDK sends a small health check request to the server. It reports the internal warning and error log counts, the status of the last failed request, how often the session, event, view, and crash methods were called, and which known problems occurred, which helps diagnosing integration problems. While consent is required, the calls and problems of a feature are counted only while that feature has consent. The health check is not sent in backend mode. If you do not want this request to be sent, you can disable it:

```csharp
cc.DisableHealthCheck();
```
