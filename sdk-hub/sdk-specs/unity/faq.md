---
title: "Unity > FAQ"
id: 360037813851
url: https://support.countly.com/hc/en-us/articles/360037813851-Unity
section: "SDK Specs"
edited_at: 2026-11-30T13:15:38Z
page: ../unity.md
---

## FAQ

### What Information is Collected by the SDK

The following description mentions data that is collected by SDK to perform their functions and implement the required features. Before any of it is sent to the server, it is stored locally. For further information please have a look [here](https://support.countly.com/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HJ5MD0WB97PA9Z04NG2G0AKC).

- When generating a device ID, if no custom ID is provided, the SDK will use:

  - Android: md5 of ANDROID_ID
  - iOS: It will be vendor id and advertising id as a fallback
  - Windows Store Apps: It will be advertising id
  - Windows Standalone: It will be hash from the concatenation of strings taken from computer system hardware classes.
