---
title: "React Native (Bridge) (20.04) > Checking if onStart has been called"
id: 900003765726
url: https://support.countly.com/hc/en-us/articles/900003765726-React-Native-Bridge-20-04
section: "SDK Archive"
edited_at: 2026-05-19T16:00:54Z
page: ../react-native-bridge-20-04.md
---

## Checking if onStart has been called

For some Android applications there might be a use case where the developer would like to check if the Countly SDK onStart function has been called. To do so, they may use the following call:

```javascript
Countly.hasBeenCalledOnStart().then(result => console.log(result)); // true or false
```
