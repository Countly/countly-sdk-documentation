---
title: "Windows > Other Features and Notes > SDK Config Parameters Explained"
id: 360037754691
url: https://support.countly.com/hc/en-us/articles/360037754691-Windows
section: "SDK Specs"
edited_at: 2026-12-01T10:09:44Z
page: ../../windows.md
---

### SDK Config Parameters Explained

To change the Configuration, update the values of parameters in the `CountlyConfig` object. Here are the details of the optional parameters:

**developerProvidedDeviceId -** (Optional, string) Your Device ID. It is an optional parameter. **Example:** f16e5af2-8a2a-4f37-965d-qwer5678ui98.

**consentRequired -** (Optional, bool) This is useful during the app run when the user wants to opt-out of SDK features.

**sessionUpdateInterval -** (Optional, int) Sets the interval (in seconds) after which the application will automatically extend the session. The default value is **60** (seconds).

**ContentZoneTimerInterval -** (Optional, int) Sets the content zone poll interval in seconds. The default value is **30**, and values of 15 or fewer are ignored.

**GlobalContentCallback -** (Optional, Action) A callback invoked every time a shown content item is closed.
