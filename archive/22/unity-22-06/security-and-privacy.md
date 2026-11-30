---
title: "Unity (22.06) > Security and privacy"
id: 23969854903961
url: https://support.countly.com/hc/en-us/articles/23969854903961-Unity-22-06
section: "SDK Archive"
edited_at: 2026-05-19T16:09:54Z
page: ../unity-22-06.md
---

## Security and privacy

### Parameter tamper protection

You may set the optional `salt` to be used for calculating the checksum of requested data which will be sent with each request, using the `&checksum` field. You will need to set exactly the same `salt` on the Countly server. If the `salt` on the Countly server is set, all requests would be checked for the validity of the `&checksum` field before being processed.

```java
configuration.Salt = "salt";
```
