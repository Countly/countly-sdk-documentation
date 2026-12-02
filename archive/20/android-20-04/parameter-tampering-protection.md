---
title: "Android (20.04) > Parameter Tampering Protection"
id: 900004313263
url: https://support.countly.com/hc/en-us/articles/900004313263-Android-20-04
section: "SDK Archive"
edited_at: 2026-12-01T10:10:32Z
page: ../android-20-04.md
---

## Parameter Tampering Protection

You may set the optional `salt` to be used for calculating the checksum of requested data which will be sent with each request, using the `&checksum` field. You will need to set exactly the same `salt` on the Countly server. If the `salt` on the Countly server is set, all requests would be checked for the validity of the `&checksum` field before being processed.

```java
Countly.sharedInstance().enableParameterTamperingProtection("salt");
```
