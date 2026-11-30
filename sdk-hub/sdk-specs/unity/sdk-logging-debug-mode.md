---
title: "Unity > SDK Logging / Debug Mode"
id: 360037813851
url: https://support.countly.com/hc/en-us/articles/360037813851-Unity
section: "SDK Specs"
edited_at: 2026-11-30T13:15:38Z
page: ../unity.md
---

## SDK Logging / Debug Mode

The first thing you should do while integrating our SDK is enabling logging. If logging is enabled, then our SDK will print out debug messages about its internal state and encountered problems.

Call `EnableLogging` on the config object to enable logging:

```csharp
CountlyConfiguration config = new CountlyConfiguration(appKey, serverUrl)
  .EnableLogging();
```

For more information on where to find the SDK logs you can check the documentation [here](https://support.countly.com/hc/en-us/articles/21273428876700#h_01HABSX9KXC5S8Q1NQWDZ33HXC).
