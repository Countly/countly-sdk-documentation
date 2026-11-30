---
title: "React Native (Bridge) (20.04) > Enabling/disabling logging"
id: 900003765726
url: https://support.countly.com/hc/en-us/articles/900003765726-React-Native-Bridge-20-04
section: "SDK Archive"
edited_at: 2026-05-19T16:00:54Z
page: ../react-native-bridge-20-04.md
---

## Enabling/disabling logging

If logging is enabled, our SDK will then print out debug messages regarding its internal state and problems encountered. Logging is disabled by default. Enabling it during development is also advised. Enabling it before init is recommended so you may see the initialization process logs.

```javascript
Countly.enableLogging();
 Countly.init(...);
 ...
 // to disable it again later 
 Countly.disableLogging();
```
