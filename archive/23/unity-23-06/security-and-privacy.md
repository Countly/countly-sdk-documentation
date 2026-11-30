---
title: "Unity(23.06) > Security and privacy"
id: 26399466138905
url: https://support.countly.com/hc/en-us/articles/26399466138905-Unity-23-06
section: "SDK Archive"
edited_at: 2023-12-14T11:12:29Z
page: ../unity-23-06.md
---

## Security and privacy

### Parameter tamper protection

You may set the optional `salt` to be used for calculating the checksum of requested data which will be sent with each request, using the `&checksum` field. You will need to set exactly the same `salt` on the Countly server. If the `salt` on the Countly server is set, all requests would be checked for the validity of the `&checksum` field before being processed.

```java
configuration.Salt = "salt";
```
