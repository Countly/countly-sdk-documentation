---
title: "Unity (24.8) > FAQ"
id: 32872509785116
url: https://support.countly.com/hc/en-us/articles/32872509785116-Unity-24-8
section: "SDK Archive"
edited_at: 2026-12-27T20:14:43Z
page: ../unity-24-8.md
---

## FAQ

### What Information is Collected by the SDK

The following description mentions data that is collected by SDK to perform their functions and implement the required features. Before any of it is sent to the server, it is stored locally. For further information please have a look [here](https://support.countly.com/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HJ5MD0WB97PA9Z04NG2G0AKC).

- When generating a device ID, if no custom ID is provided, the SDK will use:

  - Android: md5 of ANDROID_ID
  - iOS: It will be vendor id and advertising id as a fallback
  - Windows Store Apps: It will be advertising id
  - Windows Standalone: It will be hash from the concatenation of strings taken from computer system hardware classes.
