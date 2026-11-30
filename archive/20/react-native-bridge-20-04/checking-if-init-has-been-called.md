---
title: "React Native (Bridge) (20.04) > Checking if init has been called"
id: 900003765726
url: https://support.countly.com/hc/en-us/articles/900003765726-React-Native-Bridge-20-04
section: "SDK Archive"
edited_at: 2026-05-19T16:00:54Z
page: ../react-native-bridge-20-04.md
---

## Checking if init has been called

You may use the following function in the event you would like to check if init has been called:

```javascript
Countly.isInitialized().then(result => console.log(result)); // true or false
```
